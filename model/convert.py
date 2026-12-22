"""Rebuilds weights.bin from the original ONNX file. Only needed to check or replace the model.

    python model/convert.py model_quantized.onnx

weights.bin is one line of JSON describing the tensors, then their raw bytes. The
weights keep their values; signed ones are stored with 128 added.
"""
import json
import sys
from pathlib import Path


def varint(data, i):
    """The protobuf integer at position i, and the position after it."""
    value = shift = 0
    while True:
        value |= (data[i] & 127) << shift
        shift += 7
        i += 1
        if data[i - 1] < 128:
            return value, i


def fields(data):
    """(field number, value) pairs of a protobuf message."""
    i = 0
    while i < len(data):
        key, i = varint(data, i)
        if key & 7 == 0:
            value, i = varint(data, i)
        else:
            size = {1: 8, 5: 4}.get(key & 7)
            if size is None:
                size, i = varint(data, i)
            value = data[i:i + size]
            i += size
        yield key >> 3, value


def packed(data):
    i = 0
    while i < len(data):
        value, i = varint(data, i)
        yield value


def tensors(path):
    """name -> type, raw bytes, floats and integers of every weight in the model."""
    graph = next(v for k, v in fields(memoryview(Path(path).read_bytes())) if k == 7)
    result = {}
    for number, value in fields(graph):
        if number == 5:
            found = {}
            for k, v in fields(value):
                found.setdefault(k, []).append(v)
            result[bytes(found[8][0]).decode()] = {
                "type": found[2][0],
                "raw": b"".join(map(bytes, found.get(9, []))),
                "floats": b"".join(map(bytes, found.get(4, []))),
                "integers": [x for v in found.get(5, []) for x in ([v] if isinstance(v, int) else packed(v))],
            }
    return result


def main():
    source = tensors(sys.argv[1])
    header, blob = {}, bytearray()

    def add(name, kind, data, *extra):
        header[name] = [kind, len(blob), len(data), *extra]
        blob.extend(data)

    def add_quantized(name, original):
        raw, zeros = source[original + "_quantized"]["raw"], source[original + "_zero_point"]["integers"]
        zero_point = zeros[0] if zeros else 0
        assert not any(z != zero_point for z in zeros), "expected one zero point per tensor"
        if source[original + "_quantized"]["type"] == 3:  # signed: flipping the top bit adds 128
            assert zero_point == 0, "expected symmetric weights"
            raw, zero_point = raw.translate(bytes(i ^ 128 for i in range(256))), 128
        add(name, "B", raw, zero_point)
        add(name + ".scale", "f", source[original + "_scale"]["floats"])

    for name, tensor in source.items():
        if tensor["type"] == 1 and not name.endswith("_scale"):
            add(name, "f", tensor["raw"])
    for name in ("word", "position", "token_type"):
        add_quantized(f"embeddings.{name}", f"embeddings.{name}_embeddings.weight")
    # The matrices have generated names, but come in this order in every layer.
    matrices = [n[:-10] for n in source if n.startswith("onnx::MatMul") and n.endswith("_quantized")]
    kinds = ["query", "key", "value", "attention_output", "up", "down"]
    assert len(matrices) == 12 * len(kinds)
    for i, name in enumerate(matrices):
        add_quantized(f"{i // len(kinds)}.{kinds[i % len(kinds)]}", name)
    Path(__file__).with_name("weights.bin").write_bytes(json.dumps(header).encode() + b"\n" + blob)


if __name__ == "__main__":
    main()
