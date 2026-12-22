"""Turns text into vectors with the bundled bge-small-en-v1.5 model, using only the standard library.

A matrix row is packed into one big integer with a 32-bit lane per value. Python multiplies and adds big
integers in C, so scaling a whole row is one operation and a query takes seconds instead of minutes.
"""
import json
import math
import sys
import unicodedata
from array import array
from operator import add, mul
from pathlib import Path

MODEL = Path(__file__).resolve().parent / "model"
SIZE, LAYERS, HEADS, MAX_TOKENS = 384, 12, 12, 512


class Matrix:
    """Multiplies vectors by a quantized weight matrix."""

    def __init__(self, raw, zero_point, scales):
        self.scales, self.zero_point, width = scales, zero_point, len(scales)
        lanes = bytearray(4 * len(raw))
        lanes[::4] = raw
        step = 4 * width
        self.rows = [int.from_bytes(lanes[i:i + step], "little") for i in range(0, len(lanes), step)]
        self.bias = int.from_bytes(b"\0\0\0\x80" * width, "little")  # keeps every lane positive
        self.limit = (2**31 - 1) // (255 * len(self.rows))  # largest input that cannot overflow a lane

    def __call__(self, vector):
        scale = max(map(abs, vector)) / self.limit or 1.0
        whole = [round(x / scale) for x in vector]
        total = sum(map(mul, whole, self.rows), self.bias)
        lanes = array("I", total.to_bytes(4 * len(self.scales), "little"))
        offset = 2**31 + self.zero_point * sum(whole)
        return [(lane - offset) * scale * s for lane, s in zip(lanes, self.scales)]


class Embedder:
    def __init__(self):
        if sys.byteorder != "little":
            raise RuntimeError("the model needs a little-endian computer")
        data = memoryview((MODEL / "weights.bin").read_bytes())
        start = bytes(data[:100_000]).index(b"\n")
        self.header, self.data = json.loads(bytes(data[:start])), data[start + 1:]
        self.vocabulary = json.loads((MODEL / "tokenizer.json").read_text(encoding="utf-8"))["model"]["vocab"]
        self.layers = [self.layer(str(i)) for i in range(LAYERS)]
        self.first_norm = self.norm("embeddings.LayerNorm")

    def tensor(self, name):
        kind, start, size = self.header[name][:3]
        return array(kind, bytes(self.data[start:start + size]))

    def matrix(self, name, bias):
        kind, start, size, zero_point = self.header[name]
        multiply = Matrix(self.data[start:start + size], zero_point, self.tensor(name + ".scale"))
        bias = self.tensor(bias + ".bias")
        return lambda vector: list(map(add, multiply(vector), bias))

    def norm(self, name):
        weight, bias = self.tensor(name + ".weight"), self.tensor(name + ".bias")

        def apply(vector):
            mean = sum(vector) / SIZE
            centred = [x - mean for x in vector]
            deviation = math.sqrt(sum(map(mul, centred, centred)) / SIZE + 1e-12)
            return [x / deviation * w + b for x, w, b in zip(centred, weight, bias)]
        return apply

    def layer(self, i):
        prefix = f"encoder.layer.{i}."
        query, key, value = (
            self.matrix(f"{i}.{n}", f"{prefix}attention.self.{n}") for n in ("query", "key", "value"))
        attention_output = self.matrix(f"{i}.attention_output", prefix + "attention.output.dense")
        attention_norm = self.norm(prefix + "attention.output.LayerNorm")
        up = self.matrix(f"{i}.up", prefix + "intermediate.dense")
        down = self.matrix(f"{i}.down", prefix + "output.dense")
        output_norm = self.norm(prefix + "output.LayerNorm")
        width = SIZE // HEADS
        root = math.sqrt(width)

        def attend(states):
            result = [[] for _ in states]
            queries, keys, values = ([f(s) for s in states] for f in (query, key, value))
            for start in range(0, SIZE, width):
                part = slice(start, start + width)
                head_keys, columns = [k[part] for k in keys], list(zip(*(v[part] for v in values)))
                for q, out in zip(queries, result):
                    q = q[part]
                    scores = [sum(map(mul, q, k)) / root for k in head_keys]
                    top = max(scores)
                    weights = [math.exp(s - top) for s in scores]
                    total = sum(weights)
                    out.extend(sum(map(mul, weights, column)) / total for column in columns)
            return result

        def apply(states):
            attended = [attention_norm(list(map(add, s, attention_output(a)))) for s, a in zip(states, attend(states))]
            result = []
            for s in attended:
                hidden = [x * 0.5 * (1 + math.erf(x / math.sqrt(2))) for x in up(s)]  # GELU
                result.append(output_norm(list(map(add, s, down(hidden)))))
            return result
        return apply

    def tokens(self, text):
        """BERT's uncased WordPiece tokenizer."""
        spaced = []
        for char in text:
            category = unicodedata.category(char)
            if char in "\t\n\r" or category == "Zs":
                spaced.append(" ")
            elif category[0] != "C" and char != "\ufffd":
                spaced.append(f" {char} " if is_cjk(ord(char)) else char)
        text = "".join(c for c in unicodedata.normalize("NFD", "".join(spaced)) if unicodedata.category(c) != "Mn")
        text = "".join(f" {c} " if is_punctuation(c) else c for c in text.lower())
        ids = []
        for word in text.split():
            pieces, start = [], 0
            while start < len(word) <= 100:
                prefix = "##" if start else ""
                end = next((e for e in range(len(word), start, -1) if prefix + word[start:e] in self.vocabulary), None)
                if end is None:
                    break
                pieces.append(self.vocabulary[prefix + word[start:end]])
                start = end
            ids += pieces if start == len(word) else [self.vocabulary["[UNK]"]]
        return [self.vocabulary["[CLS]"], *ids[:MAX_TOKENS - 2], self.vocabulary["[SEP]"]]

    def embedding(self, name, row):
        start, zero_point = self.header[name][1] + row * SIZE, self.header[name][3]
        scale = self.tensor(name + ".scale")[0]
        return [(x - zero_point) * scale for x in self.data[start:start + SIZE]]

    def __call__(self, text):
        """The text's vector, scaled to length 1."""
        kind = self.embedding("embeddings.token_type", 0)
        states = [
            self.first_norm([a + b + c for a, b, c in zip(
                self.embedding("embeddings.word", token), self.embedding("embeddings.position", place), kind)])
            for place, token in enumerate(self.tokens(text))
        ]
        for layer in self.layers:
            states = layer(states)
        length = math.sqrt(sum(map(mul, states[0], states[0])))
        return [x / length for x in states[0]]


def is_cjk(code):
    return (0x4E00 <= code <= 0x9FFF or 0x3400 <= code <= 0x4DBF or 0x20000 <= code <= 0x2CEAF
            or 0xF900 <= code <= 0xFAFF or 0x2F800 <= code <= 0x2FA1F)


def is_punctuation(char):
    return "!" <= char <= "/" or ":" <= char <= "@" or "[" <= char <= "`" or "{" <= char <= "~" \
        or unicodedata.category(char)[0] == "P"
