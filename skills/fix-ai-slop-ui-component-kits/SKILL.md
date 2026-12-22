---
name: fix-ai-slop-ui-component-kits
description: Replaces generic one-prompt AI interfaces with real component kits - Base UI for unstyled accessible parts, shadcn/ui for a themed starting point, Aceternity UI for decorative marketing pieces - plus the No Slop UI review skill. Covers which kit to pick, setup commands, theming and a rebuild workflow. Use when the user says "fix my AI slop UI", "my app looks AI-generated", "which component library", "Base UI or shadcn", "add shadcn", "Aceternity", "no slop UI" or "stop inventing HTML components".
model: sonnet
---

# Fix AI slop UI with component kits

Source: https://www.instagram.com/reel/Dg7kIn3Ss8G/ (sourcetms, posted 2026-12-14, 78 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Give the agent proven components to assemble instead of letting it invent markup and styling from one prompt. **[Reel]** Apply to a React project whose screens look generic, behave inconsistently, or rebuild menus and dialogs by hand. **[Added]**

If the project already has a design system or component library, use that. Do not add a second one. **[Added]**

## 2. Playbook

### Step 1. Pick the layer

| Need | Use | Source |
|---|---|---|
| Full control of the look, with behavior handled | Base UI (unstyled) | **[Reel]** |
| A styled starting point to theme | shadcn/ui | **[Reel]** |
| Decorative effects for a marketing page | Aceternity UI | **[Reel]** |
| Review of an existing screen | No Slop UI skill | **[Reel]** |

Default for a new React app: shadcn/ui alone. New shadcn projects already use Base UI underneath (default since July 2026), so installing both by hand is rarely needed. **[Added]**

### Step 2. Audit before changing anything **[Added]**

1. Read `package.json`, `components.json` and the global CSS. Note the framework, Tailwind version and existing components.
2. Screenshot each target screen at 390 px and 1280 px wide.
3. For each screen, write the one question its user needs answered and whether the answer is visible without scrolling.
4. List hand-built dialogs, menus, selects, tabs and tooltips. These are the replacements with the most value.

### Step 3a. shadcn/ui

Commands **[Added]**, from the official docs (the install command in the video is unreadable):

```bash
npx shadcn@latest init            # existing project
npx shadcn@latest init -t next    # new Next.js project
npx shadcn@latest add button dialog combobox
```

- Add `-b radix` to `init` only if the project must stay on Radix.
- Components are copied into the repository. Review the diff and own the code.
- Change the theme before building screens: colors, radius, font and spacing. Untouched defaults look generic too.

### Step 3b. Base UI directly

```bash
npm i @base-ui/react
```

Setup shown in the docs: **[Reel]**

```tsx
// root layout
<body><div className="root">{children}</div></body>
```

```css
.root { isolation: isolate; }   /* popups stack above page content */
body { position: relative; }    /* iOS 26+ Safari backdrops */
```

- On iOS 26+ Safari, backdrops need `position: absolute` rather than `fixed`. **[Reel]**
- Compose from parts, for example `Popover.Root`, `Trigger`, `Portal`, `Positioner`, `Popup`, `Title`, `Description`, `Close`. **[Reel]**
- For long option lists, prefer Combobox to Select. Give every control an accessible name. **[Reel]**
- Give the agent the docs: each page has "View as Markdown", and the site has an `llms.txt`. **[Reel]**
- **Define tokens first.** Base UI ships no visual styling. Set 4-6 spacing steps, 2 radii, a type scale and named colors, then style against them. **[Added]**

### Step 3c. Aceternity UI, sparingly

Add the registry to `components.json` **[Added]**, from the official CLI docs:

```json
{ "registries": { "@aceternity": "https://ui.aceternity.com/registry/{name}.json" } }
```

```bash
npx shadcn@latest search @aceternity -q "hero"
npx shadcn@latest view @aceternity/COMPONENT    # read it first
npx shadcn@latest add @aceternity/COMPONENT
```

Rules **[Added]**:

- Marketing pages only, at most one strong effect per page. Keep it out of dashboards and forms.
- Support `prefers-reduced-motion` and check text contrast over the effect.
- Measure performance before and after. Shaders and scroll effects are costly on phones.
- Some items are paid. Do not copy paid code without a license.

### Step 4. Rebuild one screen

This prompt is a rewrite: it covers the requirements shown on the No Slop UI site, plus a component rule. **[Added]**

```text
Screen: [path]. The user's main question on this screen: [question].
1. Open the current screen and say where the answer is and how long it takes to find.
2. Keep everything that already works, including filters and shortcuts.
3. Make the smallest change that puts the answer in view at 1280 x 800.
4. At 390 x 820, keep the key facts of each item together and move the rest behind a tap.
5. Use only components from [kit] and tokens from [file]. No new colors, gradients or shadows.
6. Write separate messages for loading, empty and failed states.
7. Show before and after screenshots at both sizes with the same data.
```

The site's example turns a purple hero, stat cards and a card grid into a plain table with status, owner, age and notes. **[Reel]** Copy the reasoning, not the look: a table suits comparison, not every screen. **[Added]**

### Step 5. Optional: install the No Slop UI skill

Shown on the site; requires Node.js 22.20 or newer: **[Reel]**

```bash
npx skills@1.10.1 add https://github.com/LeoStehlik/no-slop-ui --skill no-slop-ui
```

This downloads and runs third-party tooling and adds instructions your agent will follow. Read the repository's `SKILL.md` first and get the user's approval. **[Added]**

## 3. Tool breakdown

| Tool | What it is | Watch out for |
|---|---|---|
| No Slop UI, https://no-slop-ui.dev | MIT-licensed design-review skill for Claude Code, Codex and others | The Reel calls it a "UI kit". It is a rule set with no components |
| Base UI, https://base-ui.com | Unstyled React components in one tree-shakable package | You supply every style |
| shadcn/ui, https://ui.shadcn.com | Component code copied into your project by a CLI | You maintain the copies; default theme is widely recognized |
| Aceternity UI, https://ui.aceternity.com | React, Tailwind CSS and Motion effects, blocks and templates; shadcn compatible | Free and paid items are mixed; effects can hurt speed and accessibility |

**Flagged claims**

- **"Unstyled, with standardized spacing and fonts" (00:25-00:35) contradicts itself.** Base UI's docs say you supply the styles. Consistent spacing and fonts come from your tokens or from shadcn/ui.
- **shadcn/ui "on top of Next.js" is too narrow.** Its CLI also has templates for Vite, TanStack Start, React Router, Astro and Laravel.
- **"Liquid glass from Apple" (01:00) means the style.** Aceternity is a third party. Glass effects are also on the No Slop UI skill's list of things to block, so the Reel's own tools disagree here.
- **"Most slop is lazy systems engineering" is an opinion.** Kits fix component quality; they do not decide what a screen should show.
- The caption spells it "Acernity UI". The correct name is Aceternity UI.
- The Hacker News figures (203 points, 133 comments) are a snapshot, not evidence of quality.

Related: `../claude-design-plugins/SKILL.md` (Hallmark, 21st.dev, Unslop), `../claude-website-design-stack/SKILL.md` (screenshot loop), `../design-polish-checklist/SKILL.md` (final pass).

## 4. Verification checklist

- [ ] Only one base component library is in the project
- [ ] Spacing, radius, type and color tokens exist and screens use them
- [ ] The default theme was changed on purpose
- [ ] Hand-built dialogs, menus and selects were replaced or have a stated reason to stay
- [ ] Each screen's main question is answered in view at 1280 x 800
- [ ] Nothing overlaps or scrolls sideways at 390 px
- [ ] Keyboard works: Tab, Enter, Escape, arrow keys, visible focus
- [ ] Loading, empty and error states are distinct
- [ ] Existing filters and actions still work
- [ ] Reduced motion is respected, and any added effect was measured on a phone profile
- [ ] Typecheck, lint, tests and build pass

## 5. Gaps and unclear items

- `[unclear at 00:53]` The shadcn combobox page's tabs and install command are blurred. The commands above come from the official docs, not the video.
- Some Aceternity cards carry a star badge; the Reel does not explain it. It may mark paid items (not verified).
- No component is installed or used on screen, so no before and after by the creator exists. The comparison shown belongs to the No Slop UI site.
- The "list" offered for a comment was not requested or seen.
- Aceternity prices and license terms were not verified on the official site.

## 6. Timestamped notes

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00-00:06 | Poor AI interfaces come from lazy engineering | Hacker News search for "slop", with the No Slop UI post on top |
| 00:06-00:14 | That site breaks down what slop looks like | no-slop-ui.dev with before, split and after views |
| 00:14-00:21 | The answer is component kits | Site prompt, comparison and install sections |
| 00:21-00:30 | Base UI offers ready, unstyled components | base-ui.com quick start and component list |
| 00:30-00:44 | AI rearranges good parts instead of inventing HTML | Setup code, component anatomy, usage notes |
| 00:44-00:54 | shadcn/ui for something more styled | ui.shadcn.com home, docs and combobox page |
| 00:54-01:06 | Aceternity UI goes further, with glass and hero designs | ui.aceternity.com home and component cards |
| 01:06-01:11 | Raise fidelity to match how custom you want it | More cards: shaders, parallax, logo clouds |
| 01:11-01:18 | Comment to receive the list | Call to action |
