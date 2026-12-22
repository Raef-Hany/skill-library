---
name: vibe-coding-project-docs-system
description: Sets up a small set of project control files (constraints, architecture, decisions, handover, checklist, rollback and others) so AI coding agents stay within scope and keep context between sessions. Use when the user says "set up my repo for AI coding", "vibe coding template", "project docs for Claude Code or Cursor", "AI keeps breaking my code", "Claude forgets context between chats", "create CONSTRAINTS.md" or starts a new AI-assisted project.
model: sonnet
---

# Project docs system for AI-assisted coding

Source: https://www.instagram.com/p/DgfK0lboBme/ (anuragtech.ai, posted 2026-12-12, single image)

Markers: **[Post]** = shown in the image or caption. **[Added]** = not in the post.

## 1. Objective and when to apply

Give coding agents written boundaries, a map of the system and a memory that survives a new chat. Apply at project start, or when an agent keeps editing the wrong files, adding packages or losing context. The post lists file names and one-line purposes only; the templates are offered in exchange for a comment.

## 2. Playbook

### The 15 files [Post], with a recommendation [Added]

| # | File | Purpose | Recommendation |
|---|---|---|---|
| 1 | `CONSTRAINTS.md` | Files, dependencies and logic the AI must not touch | Core |
| 2 | `ARCHITECTURE.md` | Map of stack, DB schemas, components | Core |
| 3 | `DECISIONS.md` | Why a library or pattern was chosen | Core |
| 4 | `FLOW.md` | How user data moves through APIs, auth and state | Merge into ARCHITECTURE |
| 5 | `CLAUDE.md` (image reads "AG/Codex/ CLAUDE.md") | Styling, conventions, AI instructions | Core |
| 6 | `HANDOVER.md` | Current context for a fresh session | Core |
| 7 | `CHECKLIST.md` | Checks that prove code works before approval | Core |
| 8 | `BUGS.md` | Log of hallucinations, regressions, fixes | Use the issue tracker if there is one |
| 9 | `ROADMAP.md` | Small tasks, one feature per prompt | Use the issue tracker if there is one |
| 10 | `ROLLBACK.md` | Git revert recipes | Useful once deployed |
| 11 | `DEPENDENCIES.md` | Approved packages | Merge into CONSTRAINTS |
| 12 | `DIFFS.md` | Approved changes and commit hashes | Skip, `git log` does this |
| 13 | `ENV.template.md` | Explanation of each secret and API key | Prefer `.env.example` with comments |
| 14 | `MODELS.md` | Which model built which subsystem | Skip unless an audit needs it |
| 15 | `MENTAL-MODEL.md` | Plain-English system logic | Merge into ARCHITECTURE |

### Workflow [Added]

1. **Inspect the repo first.** Read existing docs, the manifest, the schema and CI. Never overwrite an existing file; propose edits.
2. **Create the six core files** only. Add others when a real need appears.
3. **Fill them from evidence.** Write what the code shows. Mark anything unknown as `TODO: confirm with owner`.
4. **Link them from `CLAUDE.md`.** Agents do not automatically read arbitrary files, so state when to read each one.
5. **Enforce the critical rules in tooling.** Markdown is guidance, not a lock. Use permission deny rules, hooks, branch protection, a lockfile and CI.
6. **Update as you work.** Rewrite `HANDOVER.md` at the end of each session; append to `DECISIONS.md` when a choice is made.

### Starter templates [Added]

These are original, not the creator's templates.

```markdown
<!-- CLAUDE.md -->
# Project
One-line purpose. Stack: ...
Commands: install `...`, test `...`, lint `...`, typecheck `...`

Before editing, read CONSTRAINTS.md. For structural work, read ARCHITECTURE.md.
At session start, read HANDOVER.md. Before calling work done, run CHECKLIST.md.
One feature per task. Ask before adding a dependency.
```

```markdown
<!-- CONSTRAINTS.md -->
## Never edit without approval
- path/ - reason
## Never change without approval
- public API, DB schema, auth, payments
## Approved dependencies
- package - what it is for
```

```markdown
<!-- ARCHITECTURE.md -->
## Components
- name - responsibility - path
## Data flow
request -> auth -> service -> database -> response
## Data model
- table - key fields - owner component
```

```markdown
<!-- DECISIONS.md -->
## YYYY-MM-DD: title
Context / Decision / Alternatives rejected / Consequences
```

```markdown
<!-- HANDOVER.md -->
Updated: YYYY-MM-DD
Done / In progress / Next step / Known problems / Commands to resume
```

```markdown
<!-- CHECKLIST.md -->
- [ ] Tests, lint and typecheck pass (paste output)
- [ ] The changed behavior was exercised, including one failure case
- [ ] Diff contains only in-scope files
- [ ] No secrets, no unapproved dependencies
```

Rollback, for a shared branch:

```bash
git log --oneline -10
git revert <commit-hash>
```

`git revert` does not undo database migrations or external side effects; plan those separately.

## 3. Tool breakdown

- The image shows VS Code, GitHub, Claude and ChatGPT logos; the caption names Cursor, Claude Code and Copilot. No tool is demonstrated.
- `CLAUDE.md` is loaded automatically by Claude Code. Codex and several other agents use `AGENTS.md`. The other file names have no special meaning to any tool.
- **Overstated:** the caption says the files lock in hard rules. An agent can still ignore a Markdown file, so step 5 matters.
- **Risky if misread:** environment docs must explain variables, never contain real values.
- **Costly:** 15 files drift out of date, and stale docs mislead agents more than missing ones.

## 4. Verification checklist

- [ ] No existing file was overwritten
- [ ] Every statement in the docs matches the code or is marked TODO
- [ ] Commands in `CLAUDE.md` were run and work
- [ ] `CLAUDE.md` says when to read each other file
- [ ] Critical constraints are also enforced by permissions, hooks or CI
- [ ] No secrets appear in any file

## 5. Gaps and unclear items

- File contents are not shown.
- The label "AG/Codex/ CLAUDE.md" is ambiguous; it probably means one agent-instruction file per tool.
- There is no evidence that all 15 files help, or guidance on maintaining them.
- No text was unreadable.

## 6. Image notes

A single image with no audio or timestamps: a title, the 15 numbered files with one-line purposes, four tool logos, and a request to comment for the template. The caption adds that unconstrained agents drift from specs, add unneeded npm packages and break working routes.
