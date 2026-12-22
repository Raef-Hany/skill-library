---
name: deslop-ui-redesign-passes
description: Redesigns an AI-looking dashboard or mobile screen in a fixed order of passes - spacing, colour, icons, type and copy, then structure - using the exact before and after values shown in three designer breakdowns (8 pt grid, near-black canvas with inner glow, 1.6 px line icons, Geist or Jakarta type). Use when the user says "AI slop", "unslop this", "make it look like a senior designer made it", "fix my vibe-coded dashboard", "redesign this app screen", "too many gradients and emojis" or "before and after redesign".
model: sonnet
---

# De-slop a UI in ordered passes

Source: https://www.instagram.com/reel/DfGCFq_KBl7/ (griffinwooldridge1, posted 2026-10-29, 36 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Turn an existing AI-looking screen into a calm, consistent one by changing one property at a time. The Reel itself is commentary on a trend and teaches no method; the useful part is the annotated redesigns playing on screen, which this file records.

Apply to a screen that works but looks generic: purple gradients, emoji icons, glows, uneven gaps, loud copy. Related: `../claude-design-plugins/SKILL.md` covers installing Unslop, the skill announced in this Reel; `../design-polish-checklist/SKILL.md` is the final check afterwards [Added].

## 2. Playbook

### Pass order

| Order | Runner app [Reel] | Dashboard [Reel] | Study app [Reel] |
|---|---|---|---|
| 1 | Spacing | Spacing, then corner radius | Spacing |
| 2 | Color | Color | Colour |
| 3 | Icons | Icons | Symbols |
| 4 | Type (copy changes with it) | Type and copy | Type |
| 5 | - | Chart and card artwork | Structure |

All three start with spacing and leave type until after colour and icons.

### Values shown: runner app, 00:01-00:05 [Reel]

| Pass | Element | Before | After |
|---|---|---|---|
| 01 Spacing, "8 pt grid" | Side margin | 10px | 20px |
| | Vertical gaps | 13, 26, 9, about 30, about 82px | 16px throughout |
| 02 Color, "gradients to inner glow" | Background | `#2E1065` | `#060607` |
| | Distance, Pace, Heart rate cards | Full gradients | Plum, Cobalt, Ember glow |
| | Weekly goal, Start button | Full gradients | Glass 7%, Glass 10% |
| 03 Icons, "emoji to 1.6 px line" | Card and tab icons | Emoji | 1.6px stroke; about 16px and 20px |
| 04 Type, "Arial Bold to Geist" | Title | Arial Bold 25 | Geist 30 / 500 |
| | Distance | Arial Bold 44 | Dot matrix, 7px |
| | Pace | Arial Bold 34 | Geist 36 / 300 |
| | Heart rate | Arial Bold 34 | Ring + Geist 28 |
| | Weekly goal | Arial Bold 15 | Geist 14.5 / 500 |

### Values shown: dashboard, 00:08-00:15 [Reel]

| Pass | Before | After |
|---|---|---|
| Spacing: above search / below search | 26 / 44px | 16 / 24px |
| Spacing: active row / plan row height | 46 / 38px | 36 / 32px |
| Spacing: gap between nav groups | 30px | 18px |
| Spacing: card inner padding | 13px | 20px |
| Radius (no numbers shown) | Large, pill-like search | Smaller and more consistent |
| Color | Purple gradients and glows | Near-black neutrals, green kept for positive change |
| Icons | Emoji, uneven labels | Line icons, 16px inset, 10px icon-to-label gap; plans get coloured dots |
| Copy | "EmberAI PRO", "Search anything...", "Welcome back, Damir!", "+12%!!" | "Ember", "Search", "October 2026", "+12% vs last month" |
| Counts | Gradient pills | Plain grey monospaced numbers |
| Chart | Weekly bars, no scale | Line per plan with labelled axes |

### Values shown: study app, 00:25-00:31 [Reel]

| Panel | Values |
|---|---|
| Spacing | Gap 24, Gutter 20, Padding 22, Filler 20, Width 107, Radius 28 (pt) |
| Colour | Canvas near-black, Shadow 0%, Button black, Quests yellow |
| Symbols | Tabs, Actions and Chip become solid icons; the fox emoji becomes a drawn mascot, "Nib" |
| Type | Font Jakarta, Title 28, Heading 36, Body 18 (pt) |
| Structure | Streaks section added; Tab bar changes from solid to "Glass" |

"Filler" marks the point where two chips and an "AI-powered study plan" line are deleted, leaving a 20 pt gap. "Width" is the Start button shrinking from full width to 107 pt.

### Steps [Added]

1. **Record the start.** Screenshot at 375 and 1440 px. List every distinct gap, radius, font size and colour in use. Commit or branch.
2. **Agree the direction.** State one sentence on the product's character and one accent colour. Reuse existing tokens. Wait for approval if the look will change noticeably.
3. **Spacing.** Reduce gaps to a short scale (4, 8, 12, 16, 20, 24, 32). One side margin per screen and one gap between sibling cards. Give repeated rows one height.
4. **Radius.** One radius per component size, with nested corners concentric (`../css-details-10-rules/SKILL.md`, rule 1).
5. **Colour.** Neutral canvas and surfaces first, then one accent. Keep colour for meaning. Remove glows and gradient text.
6. **Icons.** Replace emoji with one line-icon set, one stroke width, in a fixed-width slot so labels align.
7. **Copy.** Remove exclamation marks, filler lines and greetings. Give each change a comparison period. Do not invent facts or numbers.
8. **Type.** One family with a mono companion for data, three or four sizes, `tabular-nums` for figures.
9. **Structure last.** Delete filler before adding anything. Ask before adding sections or changing a chart's type or data.
10. **Compare.** Screenshot again at the same sizes after each pass, then run section 4.

### CSS starting point [Added]

The Reel names "glow" and "glass" but shows no code. These are approximations.

```css
:root { --canvas: #060607; --text: #f4f4f5; --muted: #a1a1aa; --gap: 16px; --margin: 20px; }
.screen { background: var(--canvas); color: var(--text); padding-inline: var(--margin); display: grid; gap: var(--gap); }
.card { border: 1px solid rgb(255 255 255 / .1); border-radius: 24px; padding: 20px; background: rgb(255 255 255 / .07); }
.card.glow { background: radial-gradient(120% 90% at 50% 110%, var(--glow), transparent 70%), #0b0b0d; }
.plum { --glow: #8a2a7c; } .cobalt { --glow: #3b3fd1; } .ember { --glow: #c2401f; }
.nav-row { display: grid; grid-template-columns: 16px 1fr auto; gap: 10px; align-items: center; height: 36px; }
.nav-row svg { width: 16px; stroke-width: 2.4; } /* 1.6px on screen for a 24-unit icon drawn at 16px */
.num { font-variant-numeric: tabular-nums; }
```

### Prompt [Added]

```text
Redesign [SCREEN] in separate passes, one commit each: spacing, radius, colour, icons, copy,
type, structure. Do not start a pass before the previous one is finished.
Before editing, list the current gaps, radii, sizes and colours, and propose a direction in
three lines. Wait for my reply.
Keep every feature, label meaning and data value. Do not add sections, change chart types or
invent numbers without asking. Reuse the project's tokens and icon set.
Meet WCAG AA contrast. Give icon-only controls an accessible name.
After each pass, show before and after screenshots at 375 and 1440px.
```

## 3. Tool breakdown

| Item | What it is | Watch out for |
|---|---|---|
| Unslop, by @heydamir | The Reel says it is coming "in a few days"; it has since been released at `github.com/heydamir/unslop` [Added]. Its nine passes: spacing, color, icons, copy, type, layout, details, visuals, motion | CC BY 4.0, so credit is required if you share it. Install steps are in `../claude-design-plugins/SKILL.md`. Several unrelated projects share the name |
| Geist | Vercel's open-source sans and mono family | Popular enough to be its own cliché; use the brand's font if there is one |
| Jakarta | Probably Plus Jakarta Sans; the panel says only "Jakarta" | Same caution |

**Advice to qualify:**

- **"Exact steps" overstates it.** The dashboard clip shows results of each pass, not prompts, tools or settings.
- **The "8 pt grid" is not strict.** The runner app ends on a 20px margin and a 14.5px font; the dashboard uses 10 and 18px. Consistency matters more than the multiple.
- **Dark with a coloured glow is also a common AI look.** Copy the process, not the palette.
- **The redesigns change content.** A weekly bar chart becomes monthly lines, a greeting becomes a date, and a Streaks section appears. On a real product those are product decisions.
- **Accessibility losses to avoid:** tab labels disappear in the runner app, grey-on-black text looks low in contrast, weight 300 is thin, and from 00:30 the glass tab bar covers a quest row.

## 4. Verification checklist

- [ ] Gaps, radii, type sizes and icon strokes each come from a short list
- [ ] Every number, label and chart still shows the same data as before
- [ ] No emoji used as an icon, no gradient text, no doubled exclamation marks
- [ ] Text contrast is at least 4.5:1, and 3:1 for large text and controls
- [ ] Icon-only buttons and tabs have accessible names; touch targets are at least 44px on mobile
- [ ] Floating bars do not cover readable content at the end of a scroll
- [ ] Side-by-side screenshots exist for each pass

## 5. Gaps and unclear items

- The spoken track gives no technique. Every value above was read from the screen.
- The runner app and study app are shown without naming their designers.
- The dashboard is cropped on the right, so its other cards and pass labels are not visible.
- Pixel labels animate as elements move, so "about 30" and "about 82" are approximate starting values. The 16 and 20px icon sizes are the last values seen before the label faded.
- The view counter (1,403,812) and the "over a million views" claim were not verified.
- The CSS was rendered in headless Edge only.
- No frames were unreadable.

## 6. Timestamped notes

Summarized, not transcribed.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Designers are posting before/afters of AI-made UI | Runner app redesigned in four labelled passes |
| 00:06 | Credits Damir Sokolovsky's post on X with starting it | Post titled "Unslopping a vibecoded dashboard" |
| 00:09 | He showed a dashboard being rebuilt step by step | Spacing, radius, colour, icons, then type and chart |
| 00:15 | Over a million views from people wanting better AI design | View counter, then a Claude logo |
| 00:22 | He plans to release a skill with his principles | Follow-up post announcing it |
| 00:25 | Others have posted similar app and web redesigns | Study app with Spacing, Colour, Symbols, Type and Structure panels |
| 00:31 | Asks viewers to follow | No new content |
