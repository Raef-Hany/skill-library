---
name: claude-code-plugins-top-5
description: Chooses, vets and installs five Claude Code plugins or tools - Ponytail (less code), Unslop (UI redesign), Elephant-Goldfish Model (design and code review), Agent Reach (web and social reading) and Claude Code Setup (automation recommendations). Use when the user says "which Claude Code plugins should I install", "make Claude Code better", "reduce Claude usage", "my UI looks AI-generated", "stop AI writing buggy code", "recommend hooks or skills for this repo" or names one of these plugins.
model: sonnet
---

# Claude Code plugins: the five shown

Source: https://www.instagram.com/p/DgkT91bE1ul/ (agenticbypunit, posted 2026-12-05, 7-slide image carousel)

Markers: **[Post]** = shown in the carousel. **[Added]** = not in the post; from web searches on 2026-12-22. Install commands were not run.

## 1. Objective and when to apply

Match a user's problem to one plugin, vet it, install only that one, and measure whether it helped. The post promises 25 plugins but shows 5; the rest are offered in exchange for a comment.

## 2. Playbook

### Plugin map [Post]

| Slide | Plugin | What the post says it is for |
|---|---|---|
| 2 | Ponytail | Trims output; claims usage falls by more than 50% with no accuracy loss |
| 3 | Unslop | Turns plain vibe-coded screens into polished designs |
| 4 | Elephant Goldfish (Google) | Prevents buggy code; claims Google engineers use it daily |
| 5 | Agent Reach | Free scraping, including LinkedIn, Instagram, X and Reddit |
| 6 | Claude Code Setup | Official Anthropic plugin that scans a codebase and recommends hooks, skills, sub-agents and MCP servers |

### Workflow [Added]

1. **Start with Claude Code Setup.** It is described as read-only, so it is the lowest-risk first step.
2. **Name the problem**, then pick one plugin from the map. Do not install all five: each adds instructions to the context, and their rules can conflict.
3. **Vet before installing.** Open the repo and check owner, license, recent commits, hooks and scripts. Plugins can run code on the machine.
4. **Ask the user to approve the install**, then run the command from the repo's current README.
5. **Start a new session** and confirm the plugin loaded.
6. **Test on one real task** with and without the plugin. Compare cost, diff size and test results.
7. **Uninstall it** if there is no clear gain.

### Install commands [Added]

The post shows no commands. Confirm each against the repo first.

```text
# Ponytail (repo: DietrichGebert/ponytail)
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail

# Elephant-Goldfish Model (repo: google/elephant-goldfish-model)
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm

# Claude Code Setup (Anthropic's official marketplace)
/plugin install claude-code-setup@claude-plugins-official

# Unslop, probable match only (repo: heydamir/unslop)
claude plugin install unslop --marketplace heydamir/unslop
```

Agent Reach is a Python command-line tool rather than a normal plugin. Follow the README at `Panniantong/agent-reach`.

## 3. Tool breakdown

| Tool | What it actually does [Added] | Flags |
|---|---|---|
| Ponytail | Instructions that push the agent toward the smallest complete change | **Claim overstated.** The project's own benchmark reports about -26% cost and -45% tokens. JetBrains' 80 paired tasks measured about -10% cost and -15% code |
| Unslop | A skill that redesigns AI-looking interfaces | **Ambiguous name.** Several unrelated projects are called Unslop; the post gives no repo |
| Elephant-Goldfish Model | One full-context session designs; fresh subagents with no prior context review | The repo says it is **not an officially supported Google product**. Reviews use extra quota. Daily use by Google engineers is not verified |
| Agent Reach | Lets agents read and search social platforms | **Highest risk.** Login-backed sites need your session cookies, which grant full account access. This can break platform terms and risk a ban |
| Claude Code Setup | Read-only analysis through a skill named `claude-automation-recommender` | Prefer the claude.com listing; third-party copies exist |

- "10x better" has no evidence behind it.
- "Free" covers the plugin only, not the model usage it causes.
- The Unslop "after" mockup includes a customer count and well-known company logos. Never add invented social proof to a real site.
- For Agent Reach, prefer official APIs, never paste cookies into chat, and do not collect personal data.

## 4. Verification checklist

- [ ] One problem was named and one plugin chosen for it
- [ ] Repo owner matches the intended project, not a fork or namesake
- [ ] Hooks and scripts were read before installing
- [ ] The user approved the install
- [ ] A before/after comparison was made on a real task
- [ ] No session cookies or tokens were shared

## 5. Gaps and unclear items

- 20 of the 25 plugins are never named.
- No repo URLs, commands or versions are shown.
- Which Unslop project is meant cannot be determined from the slides.
- No text was unreadable.

## 6. Slide notes

The post has no audio or timestamps. Notes are summarized.

| Slide | Content |
|---|---|
| 1 | Title card promising 25 plugins; GitHub and Claude logos |
| 2 | Ponytail; mock terminal showing an install and a 50%+ usage drop |
| 3 | Unslop; before and after landing-page mockups |
| 4 | Elephant Goldfish; mock diff that adds a missing `await` and an empty-array fallback |
| 5 | Agent Reach; LinkedIn, Instagram, X and Reddit icons |
| 6 | Claude Code Setup; checklist of hooks, skills, sub-agents, MCP servers |
| 7 | Says 20 more exist and asks for a comment to receive them |
