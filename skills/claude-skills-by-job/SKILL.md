---
name: claude-skills-by-job
description: Picks one skill or plugin for Claude Code from a list of 30, sorted by job - writing code, research, saving tokens, design, writing and video - with verified repos, what each really does, overlaps, risks and how to trim an overloaded skill list. Use when the user says "which Claude skills do I need", "too many skills installed", "Claude is slow since I added skills", "clean up my skills", "skill for research", "save tokens in Claude Code", or compares names such as Superpowers, ECC, gstack, GSD, BMAD, Graphify, Caveman, Headroom, OpenMontage or Humanizer.
model: sonnet
---

# Claude skills by job

Source: https://www.instagram.com/reel/Dg-jJe6IPs4/ (noobie_ai, posted 2026-12-15, 74 s, "AI Maxxing EP 20")

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; checked 2026-12-22 against the projects' READMEs, GitHub's API and the Claude Code docs. No command was run.

## 1. Objective and when to apply

Choose by job, add one skill at a time, and remove what does not earn its place. The Reel is a list of 30 names with short labels. It shows no repo, command or demo.

Related: [most-installed-claude-skills](../most-installed-claude-skills/SKILL.md) (vetting steps, HyperFrames, Matt Pocock's grill-me), [claude-code-plugins-top-5](../claude-code-plugins-top-5/SKILL.md) (Ponytail, Agent Reach), [claude-website-design-stack](../claude-website-design-stack/SKILL.md) (Taste, Impeccable).

## 2. Playbook

### Steps

The plan on screen at 01:06 is: pick one aisle, then add one skill at a time [Reel]. The detail is [Added].

1. **Measure first.** Ask the user to run `/skill-doctor` (what each skill costs and how often it is used), `/doctor` and `/context`.
2. **Trim before adding.** Agree with the user on what to turn off. In `/skills`, `Space` cycles a skill's state: on, name only, user-invocable only, off. Plugin skills are managed in `/plugin`. Do not delete anything without approval.
3. **Pick one aisle** from the job the user does most, then one entry from the tables below.
4. **Vet it.** Read `SKILL.md`, hooks and scripts. Check owner, licence and recent activity.
5. **Ask the user to approve** the exact source, scope and any login or data access it needs.
6. **Install that one**, project scope if possible, and restart or run `/reload-skills`.
7. **Compare** one real task with and without it. Keep it only if the result is better. Then consider a second.

### Aisle 1 - Writing code (00:12-00:21)

Name and label are [Reel]. Repo, install and notes are [Added], here and in the next four tables.

| Skill | Label on screen | Repo | Install in Claude Code | Note |
|---|---|---|---|---|
| Superpowers | Plans and tests before it codes | `obra/superpowers` | `/plugin install superpowers@claude-plugins-official` | A whole development method, not one skill |
| Matt Pocock's skills | Skills for real engineers | `mattpocock/skills` | `claude plugin install mattpocock-skills@claude-plugins-official` | A set; choose what you need |
| ECC | A huge pack of skills and agents | `affaan-m/ECC` | `/plugin marketplace add https://github.com/affaan-m/ECC`, then `/plugin install ecc@ecc` | Also adds commands and hooks. Its README warns against also running the manual install |
| Karpathy Skills | One file that fixes bad habits | `multica-ai/andrej-karpathy-skills` | See README | Derived from Karpathy's remarks, not published by him. No licence detected; last push 2026-04-20 |
| Ponytail | Writes way less code | `DietrichGebert/ponytail` | `/plugin marketplace add DietrichGebert/ponytail`, then `/plugin install ponytail@ponytail` | Savings figures are its own benchmark |
| Agent Skills | How senior engineers ship | `addyosmani/agent-skills` | `npx skills add addyosmani/agent-skills --skill code-review-and-quality` | 26 skills; `--skill` takes one |

### Aisle 2 - Research (00:22-00:30)

| Skill | Label on screen | Repo | Install in Claude Code | Note |
|---|---|---|---|---|
| Graphify | Turns a codebase into a map | `Graphify-Labs/graphify` | `uv tool install graphifyy`, then `graphify install` | The package name has a double "y" |
| Agent Reach | Reads the whole web for you | `Panniantong/Agent-Reach` | Follow its `docs/install.md` | Reuses site logins on your machine; see section 3 |
| Understand Anything | A guided tour of any codebase | `KnowifyLab/Understand-Anything` | `/plugin marketplace add KnowifyLab/Understand-Anything`, then `/plugin install understand-anything` | Overlaps with Graphify |
| Last 30 Days | What people said this month | `mvanhorn/last30days-skill` | `/plugin marketplace add mvanhorn/last30days-skill`, then `/plugin install last30days` | Some sources need keys or a login |
| Career Ops | Finds jobs, tailors your CV | `career-ops-hq/career-ops` | `npx @santifer/career-ops init` | A job-search project. It drafts; you submit |
| Rea | Takes apart any app | `morluto/rea` (best match) | `npx rea-agents setup` | Reverse engineering. Only for software you own or may examine |

### Aisle 3 - Burning tokens (00:31-00:40)

| Skill | Label on screen | Repo | Install in Claude Code | Note |
|---|---|---|---|---|
| gstack | A full startup team in Claude | `garrytan/gstack` | `/plugin marketplace add garrytan/gstack`, `/plugin install gstack@gstack`, then `/gstack:gstack-setup` | A workflow, not a token saver. Second-model reviews can send code to Codex; on by default |
| Caveman | Talks short, saves tokens | `JuliusBrussee/caveman` | `/plugin marketplace add JuliusBrussee/caveman`, then `/plugin install caveman@caveman` | Shorter replies, plus an optional proxy |
| Claude-Mem | Remembers past sessions | `thedotmack/claude-mem` | `npx claude-mem install` | Stores sessions in `~/.claude-mem`. Usage analytics on by default; `npx claude-mem telemetry disable` |
| Headroom | Frees up your context | `headroomlabs-ai/headroom` | `uv tool install --python 3.13 "headroom-ai[all]"`, then `headroom wrap claude` | Compresses tool output before the model sees it |
| GSD | Plans and builds step by step | `open-gsd/gsd-core` | `npx @opengsd/gsd-core@latest` | The original `gsd-build/get-shit-done` is archived |
| BMAD Method | An agile team inside Claude | `bmad-code-org/BMAD-METHOD` | `npx bmad-method install -m method -t claude-code -y` | A full agile process; heavy for small tasks |

### Aisle 4 - Design (00:41-00:50)

| Skill | Label on screen | Repo | Install in Claude Code | Note |
|---|---|---|---|---|
| UI UX Pro Max | Real UI design knowledge | `nextlevelbuilder/ui-ux-pro-max-skill` | `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill`, then `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill` | Searchable design reference |
| Taste | Stops generic-looking sites | `Leonxlnx/taste-skill` | `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend` | Art direction for new pages |
| Archify | Ideas as live diagrams | `tt-a1i/archify` | `npx -y skills@latest add https://archify.si --skill archify --agent claude-code --copy` (adapted from its README) | Interactive diagrams |
| Impeccable | Design words for your agent | `pbakaus/impeccable` | `npx impeccable install` | Also has a rule-based checker: `npx impeccable detect src/` |
| PPT Master | Real decks from your docs | `hugohe3/ppt-master` | `/plugin marketplace add hugohe3/ppt-master`, then `/plugin install ppt-master@ppt-master` | Needs Python 3.10-3.14 and its `requirements.txt` |
| Diagram Design | Magazine-style diagrams | `cathrynlavery/diagram-design` | `/plugin marketplace add cathrynlavery/diagram-design`, then `/plugin install diagram-design@diagram-design` | Static HTML and SVG; overlaps with Archify |

### Aisle 5 - Writing and video (00:51-01:00)

| Skill | Label on screen | Repo | Install in Claude Code | Note |
|---|---|---|---|---|
| Anthropic Skills | Official skills from Anthropic | `anthropics/skills` | `/plugin marketplace add anthropics/skills`, then `/plugin install document-skills@anthropic-agent-skills` | Mostly documents and examples, not video. Described as demonstration material |
| OpenMontage | A video studio for your AI | `OpenMontageInc/OpenMontage` | Clone and set up; see README | Full application under AGPL-3.0; some tools need API keys |
| HyperFrames | Turns web code into videos | `heygen-com/hyperframes` | See the related skill above | HTML to MP4 |
| Humanizer | Takes the AI feel out of writing | `blader/humanizer` | `npx skills add blader/humanizer` | Edits style. Recheck facts, and follow any AI-disclosure rules |
| I Have ADHD | Answer first, no rambling | `ayghri/i-have-adhd` | See its `INSTALL.md` | A reply format for anyone; not medical advice |
| Marketing Skills | SEO, copy and growth | `coreyhaines31/marketingskills` | `npx skills add coreyhaines31/marketingskills --skill cro copywriting` | A pack; `--list` shows all |

### Quick picks [Added]

| Problem | Start with |
|---|---|
| Agent codes before understanding the task | Superpowers, or one planning skill from Matt Pocock |
| Too much code | Ponytail |
| New, unfamiliar repo | Graphify or Understand Anything, not both |
| Long replies | Caveman or I Have ADHD |
| Large logs and tool output | Headroom |
| Re-explaining the project every session | A short `CLAUDE.md` first, then Claude-Mem |
| Generic-looking page | Taste for new work, Impeccable for reviewing existing work |

## 3. Tool breakdown

**Claims to correct:**

- **"More skills make Claude slower"** is simplified. According to the Claude Code docs, only names and descriptions load at the start, and that listing is budgeted at 1% of the context window. When it overflows, the descriptions of the least-used skills are dropped, so the likelier symptom is that Claude **stops picking the right skill**. The "Claude speed" bar in the Reel is a graphic, not a measurement.
- **"30 is plenty" / "30 that work"** has no stated test or criteria. Several entries are packs, so installing all 30 adds far more than 30 skills. The Reel itself advises against installing them all.
- **Aisle 3 mixes two things.** Caveman and Headroom reduce tokens directly. gstack, GSD and BMAD are development processes with planning and review steps, which can use *more* tokens. Claude-Mem adds saved context to new sessions.
- **Token savings vary.** Headroom's README reports 21-57% fewer input tokens on four agent scenarios and little on prose. Caveman's README cites a JetBrains test with 8.5% fewer output tokens on 86 coding tasks. Measure on your own work.

**Conflicts:** use only one of Superpowers, GSD, BMAD and gstack, because each wants to run the whole process. Ponytail, Karpathy Skills, Caveman and I Have ADHD all change the agent's default behaviour; stacking them makes it hard to tell which one helped.

**Access and safety:**

- **Agent Reach** can use your logged-in accounts. Its README recommends a secondary account because platforms may restrict accounts used for automation. Follow each site's terms and do not collect personal data. The PyPI package named `agent-reach` is a different project.
- **Rea** is limited by licences and law. Do not use it to copy a commercial product or bypass protection.
- **Claude-Mem, Headroom and gstack** see session or code content. Check their privacy settings before using them on client work.
- **Career Ops** handles a CV. Review every generated claim before submitting.

## 4. Verification checklist

- [ ] The current skill list was measured before anything was added
- [ ] One aisle and one skill were chosen for a stated problem
- [ ] The repo owner matches the table, and `SKILL.md`, hooks and scripts were read
- [ ] The user approved the source, scope, logins and data access
- [ ] Only one process framework is active
- [ ] The new skill appears in `/skills` or `/plugin` and triggers on a normal request
- [ ] A real task was compared with and without it, and unhelpful skills were turned off

## 5. Gaps and unclear items

- The Reel gives names only. Every repo here was matched by name and label. "Rea" and "Agent Skills" are the least certain, because the names are short or generic.
- The full guide is offered only to people who comment, so its contents are unknown.
- No selection criteria, versions, prices or test results are given.
- No frames were unreadable. The transcript misheard several names (for example "Ria" for Rea and "Carpathie" for Karpathy); the table uses the on-screen spelling.

## 6. Timestamped notes

Summarized, not transcribed. An animated character talks with a robot in a shop.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Installed everything, and Claude got slower | Cart counter reaches "140 skills", speed bar low |
| 00:08 | Thirty are enough, sorted by job | "Thirty that work", "pick your aisle" |
| 00:12 | Coding | Aisle 1, six cards |
| 00:22 | Research | Aisle 2, six cards |
| 00:31 | Running out of tokens | Aisle 3 "Burning Tokens", six cards |
| 00:41 | Design | Aisle 4, six cards |
| 00:51 | Writing and video | Aisle 5, six cards |
| 01:01 | Taking all 30 repeats the problem | "Slow again" stamp |
| 01:06 | One aisle, one skill at a time | Three-step plan |
| 01:09 | Comment to receive the guide | "Full guide" stamp |
