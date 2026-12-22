---
name: ux-animation-20-principles
description: Applies 20 UX and UI animation principles (squash and stretch, anticipation, staging, easing, timing, arcs, Fitts's, Hick's, Miller's, Doherty, Postel's, Jakob's, frequency of use) as concrete code rules with durations, easing curves, hit areas and reduced-motion handling. Use when the user says "add animation", "make it feel better", "UI polish", "micro-interactions", "motion design", "animation feels slow", "easing", "UX review" or "laws of UX".
model: sonnet
---

# 20 principles of UX and animation

Source: https://www.instagram.com/reel/DfphRvFBx54/ (charles.unemployed, posted 2026-11-12, 32 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Review or build an interface so that motion explains what happened and controls are quick to use. Apply when adding animation, fixing a UI that feels slow or stiff, or doing a UX pass.

The Reel names 20 principles with a before/after demo for most. It shows no code. All code here is [Added].

## 2. Playbook

### Step 1 - Decide whether to animate at all

Start with number 20, because it can cancel the rest. More use means less animation **[Reel]**. Thresholds from Emil Kowalski's public skill, whom the caption credits for this idea **[Added]**:

| How often the user sees it | Do |
|---|---|
| 100+ times a day, or triggered from the keyboard | No animation |
| Tens of times a day | Remove or cut to a minimum |
| Occasionally | Standard animation |
| Rare or first time | Room for delight |

### Step 2 - Fix usability before motion (13-19)

| # | Principle | Rule and demo [Reel] | How to apply [Added] |
|---|---|---|---|
| 13 | Fitts's law | Bigger, closer targets are faster to hit | Put the main action near where the pointer or thumb already is |
| 14 | Bigger hit areas | The clickable area can exceed the visible icon; 24x24 vs 44x44 | Extend with padding or a pseudo-element. WCAG 2.2 AA minimum is 24x24 CSS px, with exceptions; 44x44 is the enhanced level |
| 15 | Hick's law | More choices, slower decisions; 16 options vs 4 | Show the common few, put the rest behind search or "More". Do not hide what people need |
| 16 | Miller's law | People hold about 7 items, so chunk; card and phone numbers in groups | Group digits visually, keep the stored value clean, and accept paste |
| 17 | Doherty threshold | Respond within 400 ms; 2,000 ms vs 100 ms | Show pressed or pending state at once. Use optimistic UI only if you can roll back |
| 18 | Postel's law | Accept messy input, return clean output; a date typed as "15 jan" | Parse, then show the result for confirmation. Never guess an ambiguous date such as 01/02 |
| 19 | Jakob's law | People expect your app to work like others; shop logo left, cart top right | Use familiar positions and native controls |

### Step 3 - Add motion (1-12)

| # | Principle | Rule and demo [Reel] | How to apply [Added] |
|---|---|---|---|
| 1 | Squash and stretch | Things squash on impact and stretch in motion, giving weight; dock icons | Keep it subtle, a few percent of scale |
| 2 | Anticipation | Small pull back before a big move; paper plane | Only for rare, expressive moments. It adds delay |
| 3 | Staging | One thing at a time; one card lifts, others dim | Dim or hold still everything that is not the subject |
| 4 | Pose to pose | Set key poses, let the browser fill in; 0, 250, 500 ms | CSS keyframes or a transition between two states |
| 5 | Follow through | Parts settle after the main body stops; payment toast | Stagger contents 30-80 ms after the container |
| 6 | Slow in, slow out | Never constant speed; linear vs ease-in-out | See the easing table below |
| 7 | Arcs | Curves, not straight lines; item flying to cart | Animate X and Y with different easing, or use `offset-path` |
| 8 | Secondary action | A small flourish that supports the main one; "Saved" with a sparkle | Must not delay or cover the main feedback |
| 9 | Timing | Keep UI under 300 ms; tooltip 500 ms vs 150 ms | See the duration table below |
| 10 | Exaggeration | Push past real so it lands; wrong-password field | Short shake plus text. Never rely on motion or colour alone |
| 11 | Solid drawing in 3D | Give flat things depth; card flip, `perspective: 700px` | `perspective` on the parent, `transform-style: preserve-3d` on the card |
| 12 | Appeal | The sum of details done with care; plain vs styled download | A final review, not a separate effect |

### Durations and easing [Added]

Values from Emil Kowalski's public `emil-design-eng` skill:

| Element | Duration |
|---|---|
| Button press | 100-160 ms |
| Tooltip, small popover | 125-200 ms |
| Dropdown, select | 150-250 ms |
| Modal, drawer | 200-500 ms |
| Exit | Shorter than enter |

| Movement | Easing |
|---|---|
| Entering or leaving | ease-out |
| Moving between two on-screen positions | ease-in-out |
| Hover or colour | ease |
| Spinner, progress | linear |

### Base CSS [Added]

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
}

.button { transition: transform 140ms var(--ease-out); }
.button:active { transform: scale(0.97); }

.popover {
  transition: opacity 180ms var(--ease-out), transform 180ms var(--ease-out);
}
.popover[data-state="closed"] { opacity: 0; transform: scale(0.96); }

/* 14: larger hit area, same visual size */
.icon-button { position: relative; width: 24px; height: 24px; }
.icon-button::after { content: ""; position: absolute; inset: -10px; }

/* 11: card flip */
.card-scene { perspective: 700px; }
.card { transform-style: preserve-3d; transition: transform 400ms var(--ease-in-out); }
.card.is-flipped { transform: rotateY(180deg); }
.card-face { position: absolute; inset: 0; backface-visibility: hidden; }
.card-back { transform: rotateY(180deg); }

@media (prefers-reduced-motion: reduce) {
  .button, .popover, .card { transition-property: opacity; }
  .button:active, .popover[data-state="closed"] { transform: none; }
}
```

- Animate `transform` and `opacity`. Avoid `transition: all`, width, height, top and left.
- Do not start a pop-in from `scale(0)`. Start near 0.95 with opacity 0.
- Prefer transitions over keyframes for anything a user can interrupt.
- Check that enlarged hit areas do not overlap.

### Step 4 - Audit an existing UI [Added]

1. Search the code for `transition`, `animation`, `@keyframes` and motion-library calls.
2. For each, record trigger, frequency, duration, easing, properties and reduced-motion handling.
3. Remove what fails step 1. Then fix durations, easing and properties.
4. Report as a table: file and line, principle number, before, after, reason.

## 3. Tool breakdown

The Reel uses no tools. Its caption credits these sources:

| Source | What it is | Note |
|---|---|---|
| userinterface.wiki | Raphael Salaja's UI reference | Its site links to a skill. Directories list `npx skills add raphaelsalaja/userinterface-wiki`; not verified against the repo |
| The Illusion of Life | Disney animation book, origin of the 12 animation principles | Written for film, not interfaces |
| Laws of UX | Jon Yablonski's collection | Source of the named laws |
| Emil Kowalski | Frequency-of-use rule | Public repo [Added]: `emilkowalski/skills`, MIT |

**Advice to treat with care**

- **Under 300 ms** is a good default, not a law. The Reel's pose-to-pose demo runs 500 ms, and large drawers or rare moments can go longer.
- **ease-in-out** in demo 6 suits movement across the screen. For things that appear or disappear, ease-out usually feels faster.
- **"About 7 things"** is looser than it sounds. Later research (Cowan, 2001) puts working memory nearer 4 chunks. It is no reason to cap menus at 7.
- **400 ms** is about system response. It does not mean animations should last 400 ms.
- **Principles 1, 2, 8 and 10** easily become noise. One expressive moment per flow is plenty.
- The Reel says nothing about **reduced motion**. Large movement can make some people unwell, so handle it every time.

## 4. Verification checklist

- [ ] Frequent and keyboard-triggered actions have no animation
- [ ] UI transitions are under 300 ms, or the exception is explained
- [ ] Enter and exit use ease-out, and exit is shorter
- [ ] Only `transform` and `opacity` are animated
- [ ] Animations can be interrupted without jumping
- [ ] `prefers-reduced-motion` was tested, not just written
- [ ] Hit areas are at least 24x24 CSS px, ideally 44x44 on touch, with no overlap
- [ ] Every action gives visible feedback well within 400 ms
- [ ] Errors are shown in text, not only by shake or colour
- [ ] Checked on a slow device or with CPU throttling

## 5. Gaps and unclear items

- Nothing was unreadable. The full list is on screen by 00:25 and the caption defines all 20.
- The skill the creator offers for commenting "motion" is not shown. This file is not that skill.
- The demos are moving clips seen here as still frames, so exact curves and distances are unknown.
- Only four demos show motion numbers: 0/250/500 ms, 500 vs 150 ms, `perspective: 700px`, and 2,000 vs 100 ms.

## 6. Timestamped notes

Summary in my own words. The speaker reads out the principle names while a timer runs.

| Time | Principles | Key frame |
|---|---|---|
| 00:00 | 1 | Dock icons, rigid vs squash |
| 00:02 | 2-3 | Paper plane; card grid with one card lifted |
| 00:05 | 4-5 | Key-pose timeline; payment notification |
| 00:07 | 6 | Dot on a track, linear vs ease-in-out |
| 00:09 | 7-8 | Path to a cart; "Saved" button with sparkle |
| 00:11 | 9 | Tooltip at 500 ms vs 150 ms |
| 00:13 | 10 | Wrong-password field |
| 00:15 | 11 | Payment card, no perspective vs 700px |
| 00:17 | 12-13 | Download button; small far close icon vs large near button |
| 00:19 | 14-15 | Heart icon hit area; 16 vs 4 food choices |
| 00:21 | 16-17 | Grouped digits; 2,000 ms vs 100 ms save |
| 00:23 | 18-19 | Forgiving date field; familiar shop layout |
| 00:25 | 20 | Command menu, animated vs instant |
| 00:27 | - | Timer stops at 26.89 s; offers a skill to people who comment |
