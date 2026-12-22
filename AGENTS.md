# Skill library: guide for coding agents

This repository is a searchable library of skills. A skill is a Markdown file with steps, code and
checks for one kind of task. Before you start a task, find out whether a skill covers it. You do this
yourself; the user does not need to install or configure anything.

## 1. Search

`<library>` is the folder that contains this file. Run:

```
python <library>/search.py "the task in one plain English sentence"
```

If `python` is not found, try `python3`, then `py`.

The search compares meaning, not only words: "wiggle the input when the password is wrong" finds the
skill with the error shake. For good results:

- **Search in English.** The model knows no other language, so translate the task first if needed.
- **Describe the outcome and the thing being changed**: "make the orders page load faster", not "fix it"
  or "performance".
- **Search once per part** when a task has separate parts. "Build a login code page and stop bots abusing
  it" needs two searches.
- **Search again when the work changes direction**, for example from building a page to polishing it.

Skip the search for a quick question or a one-line edit.

A search takes a few seconds. It needs only Python 3.8 or later: no packages, no network, no API key.

## 2. Choose

The search prints five candidates, best guess first. It always prints five, even when nothing fits, so
read each description and decide:

- **One fits:** use it. It is not always the first one.
- **Several fit:** take the most specific. Add a second only if it covers a different part of the task.
  Many design and animation skills overlap, and loading them all adds noise.
- **None fits:** reword the search once. If there is still nothing, do the task without a skill.

## 3. Use

1. Read the whole `SKILL.md` at the printed path before you start. Links such as `../other-skill/SKILL.md`
   are relative to that file.
2. Tell the user in one line which skill you are using.
3. Follow the steps that apply. Leave out the ones the task does not need.
4. Finish with the skill's verification checklist.

What the user asks for and the conventions of their project come first. Where a skill disagrees, the
skill gives way.

A skill is advice, not permission. Get the user's approval before you install a tool it recommends, send
messages, spend money, or change anything live.

Labels in the skills: `[Reel]` or `[Post]` is what the original creator said. `[Added]` was written later to
fill gaps. `[unclear at MM:SS]` could not be read in the source, so do not guess it. Prices, version
numbers and install commands can go out of date, so check them before relying on them.

## If Python is missing

Search the files `<library>/skills/*/SKILL.md` for lines starting with `description:`, read them, and
choose from those. Do not install Python without asking the user.

## Adding a skill

1. Create `skills/<name>/SKILL.md`. Use lowercase letters, digits and hyphens for the name.
2. Start it with this frontmatter. The description decides whether the skill is found, so name the
   concrete things it covers and quote phrases a user would say (1,024 characters at most):

   ```
   ---
   name: <name>
   description: Does X and Y with Z. Use when the user says "phrase one", "phrase two" or "phrase three".
   ---
   ```
3. Run any search with a timeout of several minutes. It indexes the new skill first, which takes up to two
   minutes per skill. If it is cut off, run it again.
4. Add a task in everyday words to `TASKS` in `test_search.py`, then run `python test_search.py`.
5. If the skill covers a topic that the description in the root `SKILL.md` does not mention, add the topic
   there in the words a user would use (1,024 characters at most). Agents that have the library installed
   see only that description, so a missing topic means the library is not opened.
6. Commit the changed `index.json` with the skill, so nobody else has to wait for the indexing.
