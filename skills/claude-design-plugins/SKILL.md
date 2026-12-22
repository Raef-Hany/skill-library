---
name: claude-design-plugins
description: Compares five design tools for AI coding agents - Hallmark, Astryx, Hairline, 21st.dev MCP and Unslop - and says which one to use for a new page, a React design system, line-art animation, ready-made components or cleaning up an AI-looking UI, with install commands and limits. Use when the user says "make Claude design better websites", "design plugins for Claude", "anti AI slop design skill", "Hallmark or Unslop", "21st.dev MCP", "Meta design system", "interactive line animation" or "redesign my vibe coded site".
model: sonnet
---

# Claude design plugins

Source: https://www.instagram.com/reel/DgkWfsxOCfk/ (li.on.ai, posted 2026-12-05, 39 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Choose the one design aid that fits the task, install it with the user's approval, and check the result. The Reel lists five tools and shows one install command. It does not demonstrate any of them inside Claude.

Related: `../claude-website-design-stack/SKILL.md` (other design skills plus a screenshot loop) and `../design-polish-checklist/SKILL.md` (final checks) [Added].

## 2. Playbook

### The five tools [Reel]

| # | Time | Tool | On screen | Pitch |
|---|---|---|---|---|
| 1 | 00:04 | Hallmark | `usehallmark.com`, 65.1k stars, MIT | 50 design themes |
| 2 | 00:11 | Astryx | `astryx.atmeta.com`, `meta/astryx`, "Currently in Beta", React 19+ and StyleX | Meta's design system, used in 13,000+ apps |
| 3 | 00:18 | Hairline | `lucasmarkes/hairline` | Ten rules behind cursor-reactive line animations |
| 4 | 00:22 | 21st.dev MCP | `21st.dev`, `21st.dev/mcp` | 10,000+ React/Tailwind components, plus templates |
| 5 | 00:29 | Unslop | `heydamir/unslop`, CC-BY-4.0 | Finds AI design tells and reworks the UI in nine passes |

Command shown at 00:04 [Reel]:

```bash
npx skills add nutlope/hallmark -g
```

Unslop's nine passes at 00:34 [Reel]: Spacing, Color, Icons, Copy, Type, Layout, Details, Visuals, Motion.

### Choose one [Added]

| Situation | Use | Do not use when |
|---|---|---|
| New landing page with no brand yet | Hallmark | A brand or design system already exists |
| New React 19 app that needs many consistent components | Astryx | Not on React, or a beta dependency is unacceptable |
| One interactive line illustration | Hairline | You need general page animation |
| One ready-made React/Tailwind component | 21st.dev MCP | The project already has an equivalent component |
| Existing UI that looks AI-made | Unslop | The screen is already well designed |

Do not run Hallmark, Astryx and Unslop on the same screen. Each imposes its own visual direction. A reasonable pair is one base (Hallmark or Astryx) plus Hairline or 21st.dev for a single element.

### Steps [Added]

1. Read the project's framework, React version, styling method and existing tokens.
2. Pick one tool from the table and tell the user why.
3. Read the tool's repo and licence. Ask the user before installing, and prefer project scope over global.
4. Commit or back up first, because Hallmark redesigns and Unslop edit existing files.
5. Give the tool a brief: product, audience, main action, and what must not change.
6. Work on one page, review it, then extend to others.
7. Run section 4.

### Install and use [Added]

From the projects' own pages, checked 2026-12-22. None were run.

**Hallmark** (Node 18+)

```bash
npx skills add nutlope/hallmark --agent claude-code     # project scope; add -g for all projects
```

- `/hallmark <prompt>` builds, `/hallmark audit <path>` reports only, `/hallmark redesign <path>` rebuilds while keeping content.
- Start with `audit` on existing work. Its browser checks need Chrome and `puppeteer-core`.

**Astryx** (React 19+)

```bash
npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
npm install -D @astryxdesign/cli
npx @astryxdesign/cli init     # also writes agent guidance to AGENTS.md / CLAUDE.md; review that diff
```

**Hairline**

```bash
npx skills add lucasmarkes/hairline      # agent skills: /hairline-create <idea>, /hairline-adopt <svg>
npm i @lucasmarkes/hairline              # or only the ready-made figures (ESM; React entry needs React 18+)
```

Its ten rules, summarized from the repo: stable hit areas; stagger by distance; limit the extremes; emphasize with stroke only; compose the resting state; hide what is behind; animate only while needed; ease discrete changes and spring continuous ones; round corners; keep words outside the figure.

**21st.dev MCP** (account and API key required)

```bash
npx @21st-dev/cli@latest init --client claude     # prints the config; --write saves it
```

The user must create the key at `21st.dev/mcp` and enter it themselves. Keep it out of the repo and out of chat.

**Unslop**

```bash
claude plugin install unslop --marketplace heydamir/unslop --scope local
```

`/unslop <target>` audits, proposes a direction and waits for a reply before editing. Image generation is optional, uses paid services, and asks before each generation.

## 3. Tool breakdown

| Tool | What it really is | Watch out for |
|---|---|---|
| Hallmark | Design skill with 50 themes and a linter (MIT) | A theme is a starting point; popular themes will look alike across sites |
| Astryx | React component library, themes and CLI (MIT) | Beta; adds a large dependency; its repo mentions no MCP server |
| Hairline | 33 pointer-reactive figures plus two agent skills (MIT) | Narrow use: isometric line art |
| 21st.dev MCP | Hosted component search and generation service | Free plan allows 2 code retrievals a day; Builder starts at $6/month billed yearly |
| Unslop | Audit-and-fix design skill | CC BY 4.0 requires attribution if you share or adapt the skill itself |

**Claims to correct:**

- **"Five free plugins" is loose.** Hallmark and Unslop install as Claude Code plugins. Hairline is a package with skills, Astryx is an npm design system, and 21st.dev is an MCP service with paid tiers.
- **"All five links are in the caption" is false** for the caption as downloaded. It has no links and asks for a comment to receive a guide.
- **"Nothing will ever look vibe-coded again" is marketing.** Results still need review.
- **Star and component counts change.** The Reel showed 65.1k stars for Hallmark; the repo showed 72.0k on 2026-12-22. Astryx's site said "over 190 components" on screen, while its README says 150+.
- **The Unslop example changes more than style.** Between 00:33 and 00:36 a weekly bar chart becomes a monthly line chart. Check that a redesign keeps your data and its meaning.
- "13,000 apps" is Meta's own figure and was not independently verified.

## 4. Verification checklist

- [ ] Only one tool sets the overall visual direction
- [ ] The user approved the install, scope and any API key or paid use
- [ ] Existing content, data, chart meaning, links, forms and analytics are unchanged
- [ ] The page was checked at 375, 768 and 1440 px
- [ ] Contrast, visible focus and reduced motion were checked
- [ ] The build, typecheck and tests pass, and the bundle size change is acceptable
- [ ] No API key appears in committed files
- [ ] Licences were recorded for any copied components or images

## 5. Gaps and unclear items

- Only Hallmark's install command appears. The caption promises the others, plus exact prompts, by DM.
- The Reel never says when to prefer one tool or whether they conflict.
- Example sites are shown without the prompts that made them.
- Hairline's rules page is visible at 00:19 for rules 01 and 02 only. The rest come from the repo.
- [unclear at 00:06] Hallmark's commit messages are cut off on the left.
- [unclear at 00:13] The text beside the "13,000 apps" card is cut off on the right.
- Every tool name, URL and command shown was readable.

## 6. Timestamped notes

Summarized, not transcribed.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Five free add-ons improve Claude's web design | Sample sites and five logos |
| 00:04 | Hallmark: popular, 50 themes | Site with install command, GitHub star count, `/themes/dusk` demo |
| 00:11 | Astryx: Meta's internal design system | Home page, repo header, 13,000 apps, component samples |
| 00:18 | Hairline: ten rules for line animations | Repo header, rules file, two isometric figures |
| 00:22 | 21st.dev MCP: large component library | Home page, repo description, templates |
| 00:29 | Unslop: detects and fixes AI design tells | Purple dashboard measured, nine passes, dark redesign |
| 00:36 | Says links are in the caption, asks for a follow | Five logos ticked |
