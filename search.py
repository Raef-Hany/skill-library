#!/usr/bin/env python3
"""Find the skills that match a task.

    python search.py "the task in one plain English sentence"
    python search.py --top 8 "..."

Needs only Python 3.8 or later: no packages, network or setup. The index updates itself when files in
skills/ change.
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys
from array import array
from base64 import b64decode, b64encode
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from operator import mul
from pathlib import Path

from embed import SIZE, Embedder

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.json"
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "  # required by the bge model


def load_skills():
    skills = []
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8-sig")
        match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
        found = match and re.search(r"^description:[ \t]*(\S.*(?:\n[ \t]+.*)*)", match[1], re.M)
        if not found:
            print(f"skipped {path}: no frontmatter description", file=sys.stderr)
            continue
        description = re.sub(r"\s+", " ", re.sub(r"^[>|][+-]?\s*\n", "", found[1])).strip(" '")
        skills.append({
            "name": path.parent.name,
            "path": path,
            "description": description,
            "body": match[2],
            "hash": hashlib.sha256(text.encode()).hexdigest(),
        })
    return skills


def passages(skill):
    """The skill's text at four levels of detail: whole description, trigger phrases, features, body lines."""
    description = skill["description"]
    body = re.sub(r"```.*?```", "", skill["body"], flags=re.S)
    lines = [re.sub(r"[*`|]", " ", line).strip(" -#") for line in body.splitlines() if re.search(r"\w", line)]
    return [
        [f"{skill['name'].replace('-', ' ')}: {description}"],
        re.findall(r'"([^"]+)"', description),
        [p.strip() for p in re.split(r",| and | - ", description.split("Use when")[0]) if len(p.strip()) > 6],
        [line for line in lines if len(line) > 25],
    ]


@lru_cache(maxsize=None)
def embedder():
    return Embedder()


def embed_small(text):
    """The vector in one byte per value; the search corrects for the length this changes."""
    vector = embedder()(text)
    top = max(map(abs, vector))
    return array("b", [round(x / top * 127) for x in vector]).tobytes()


def embed_all(texts):
    try:
        with ProcessPoolExecutor(min(8, os.cpu_count() or 1)) as pool:
            return b"".join(pool.map(embed_small, texts))
    except (OSError, NotImplementedError):  # some sandboxes forbid worker processes
        return b"".join(map(embed_small, texts))


def load_index(skills):
    """Each skill's vectors, embedding only the skills whose file changed."""
    try:
        old = json.loads(INDEX.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        old = {}  # missing or damaged: rebuild it
    current = {s["name"]: s["hash"] for s in skills}
    index = {name: entry for name, entry in old.items() if entry["hash"] == current.get(name)}
    changed = [s for s in skills if s["name"] not in index]
    for number, skill in enumerate(changed, 1):
        print(f"Indexing {skill['name']} ({number} of {len(changed)})", file=sys.stderr)
        vectors = embed_all(sum(passages(skill), []))
        index[skill["name"]] = {"hash": skill["hash"], "vectors": b64encode(vectors).decode()}
        save_index(index)  # after every skill, so an interrupted run keeps its progress
    if not changed and index.keys() != old.keys():
        save_index(index)
    return {name: array("b", b64decode(entry["vectors"])) for name, entry in index.items()}


def save_index(index):
    partial = INDEX.with_name(f"index.{os.getpid()}.json")
    try:
        # One line per skill keeps version control changes and merges small.
        partial.write_bytes(json.dumps(index, indent=0, sort_keys=True).encode() + b"\n")
        os.replace(partial, INDEX)
    except OSError as error:
        print(f"could not save the index ({error}); using it for this run only", file=sys.stderr)


def search(query, skills, top=5):
    """The best matching skills, best first.

    A skill's score is its best cosine similarity at each level of detail, averaged over the levels.
    shortcut: compares with every vector, fine up to about a thousand skills; then use a vector database.
    """
    index = load_index(skills)
    query = embedder()(QUERY_PREFIX + query)
    scores = {}
    for skill in skills:
        vectors, best, start = index[skill["name"]], [], 0
        for level in passages(skill):
            similarities = []
            for _ in level:
                vector = vectors[start:start + SIZE]
                similarities.append(sum(map(mul, query, vector)) / math.sqrt(sum(map(mul, vector, vector))))
                start += SIZE
            if level:
                best.append(max(similarities))
        scores[skill["name"]] = sum(best) / len(best)
    return sorted(skills, key=lambda s: -scores[s["name"]])[:top]


def main():
    parser = argparse.ArgumentParser(description="Find the skills that match a task.")
    parser.add_argument("task", nargs="+", help="the task in one plain English sentence")
    parser.add_argument("--top", type=int, default=5, help="how many skills to show (default 5)")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    skills = load_skills()
    if not skills:
        sys.exit(f"no skills found in {ROOT / 'skills'}")
    # No scores shown: unrelated tasks score about as high as real matches, so a number would mislead.
    print("Candidates, best guess first. Read the descriptions and use one only if it fits the task.\n")
    for number, skill in enumerate(search(" ".join(args.task), skills, args.top), 1):
        print(f"{number}. {skill['name']}\n   {skill['path']}\n   {skill['description']}\n")


if __name__ == "__main__":
    main()
