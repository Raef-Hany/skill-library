# Skill library

A library of skills that a coding agent searches by meaning, so it finds the right one for the task even
when the wording is different.

**Coding agents: read [AGENTS.md](AGENTS.md) and follow it.**

## Use it

Give your agent this folder or repository link and say:

> Use this skill library for my tasks. Start with its AGENTS.md.

There is nothing to set up. The search model and index are included, and the search runs offline on plain
Python 3.8 or later with no packages to install. If a computer has no Python, the agent reads the skill
descriptions and chooses from those.

To have Claude Code use the library in every project without being told, clone it to
`~/.claude/skills/skill-library`.

## How it works

`search.py` turns the task into a vector with a small language model that runs on your computer. It compares
that vector with every skill at four levels: the whole description, the trigger phrases, each feature and
each line of the text. It shortlists five skills, and the agent reads their descriptions and chooses.

`index.json` is the vector database. It is a plain file, so there is no server or API key, and your tasks
never leave your computer.

## Add a skill

Add `skills/<name>/SKILL.md`. The index updates itself. See [AGENTS.md](AGENTS.md#adding-a-skill).

## Credits

The skills summarize public Instagram posts, and each file links to its source. The search model is
`bge-small-en-v1.5` by BAAI (MIT, see [model/](model/README.md)).

## Licence

MIT, see [LICENSE](LICENSE). It covers this repository's own code and text. The original posts belong to their
creators, and the tools the skills mention have their own licences.
