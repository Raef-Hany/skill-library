---
name: css-details-10-rules
description: Applies ten small CSS rules that make a UI look finished - concentric corner radius, alpha borders, OKLCH palettes, OKLCH gradients, icon stroke matched to text weight, masked carousel edges, blurred icon swaps, lighter surfaces in dark mode, dynamic viewport height and multiply blending for product photos - with code, a rules block for CLAUDE.md or AGENTS.md, and an audit script. Use when the user says "nested border radius", "border looks wrong on colour", "gradient looks grey", "OKLCH palette", "icons look too thin", "fade carousel edges", "dark mode depth", "100vh bug on iPhone", "white box around product image" or "CSS tricks for my agent rules".
model: sonnet
---

# Ten CSS detail rules

Source: https://www.instagram.com/reel/Dg-ey_0Rjlm/ (charles.unemployed, posted 2026-12-15, 45 s)

Markers: **[Reel]** = shown or said in the video or its caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Give a coding agent ten default CSS rules for every interface it generates [Reel]. Apply when building or reviewing UI, or paste the rules block into a project's rules file. Related: `../design-polish-checklist/SKILL.md` is a separate 17-point finishing pass from the same channel [Added].

## 2. Playbook

### The ten rules [Reel]

| # | Time | Rule | Before on screen | After on screen |
|---|---|---|---|---|
| 1 | 00:00 | Concentric radius: inner = outer - padding | `.inner { border-radius: 48px }` | `calc(48px - 18px)` |
| 2 | 00:05 | Alpha borders | `border-color: #e4e4e7` | `rgb(0 0 0 / 0.12)` |
| 3 | 00:11 | OKLCH palettes | `hsl(var(--h) 90% 50%)` | `oklch(76% var(--c) var(--h))` |
| 4 | 00:16 | OKLCH gradients | `linear-gradient(90deg, #2563eb, #f59e0b)` | `linear-gradient(90deg in oklch, #2563eb, #f59e0b)` |
| 5 | 00:21 | Matched icon weight | `svg { stroke-width: 1 }` | `stroke-width: 2.6` |
| 6 | 00:25 | Masked edges | `mask: none` | `linear-gradient(90deg, #0000, #000 15% 85%, #0000)` |
| 7 | 00:27 | Blurred icon swaps | `.out { opacity: 0 }` | `.out { opacity: 0; filter: blur(4px) }` |
| 8 | 00:31 | Dark mode depth: higher = lighter | `.menu { background: #141417 }` | `.menu { background: #2d2d33 }` |
| 9 | 00:35 | Dynamic viewport | `.hero { height: 100vh }` | `height: 100dvh` |
| 10 | 00:39 | Multiply blending | `img { mix-blend-mode: normal }` | `mix-blend-mode: multiply` |

### Steps [Added]

1. Find the project's tokens, theme switch and icon library. Change shared tokens before individual components.
2. Search for candidates: `100vh`, `hsl(`, `linear-gradient(`, `stroke-width` or `strokeWidth`, borders with a hex colour, and overflow-x scrollers.
3. Apply only the rules that match something. Do not add gradients, carousels or blur to use a rule.
4. Run the audit script for rule 1 and check the rest by screenshot in light and dark mode.
5. Report rule, file and before/after.

### Rules block for CLAUDE.md or AGENTS.md [Added]

The caption offers its own version to paste. This is a rewrite covering the same ten points, with the limits from section 3 built in.

```text
UI defaults. Existing design tokens win over these.
- Nested corners: inner radius = outer radius - gap between them, never below 0.
- Decorative borders: translucent black in light mode, translucent white in dark mode.
  Input outlines need 3:1 contrast, so use a solid token there.
- Build new palettes in OKLCH. Check text contrast separately.
- Gradients between different hues: add "in oklch"; use "in oklab" if an unwanted hue appears.
- Icon stroke: match the stem thickness of the text beside it.
- Horizontal scrollers: fade an edge only when more content lies past it.
- Icon swaps: fade and blur (4px) the outgoing icon. No blur with reduced motion.
- Dark mode: page darkest, cards lighter, menus lightest.
- Full-height app screens: 100dvh. Heroes: 100svh. Always min-height for text content.
- White-background product photos on a light surface: mix-blend-mode: multiply.
```

### CSS [Added]

```css
:root { --line: rgb(0 0 0 / .12); --page: #fff; --card: #fff; --menu: #fff; }
[data-theme="dark"] {
  --line: rgb(255 255 255 / .14);                                  /* 2: black alpha vanishes on dark */
  --page: oklch(15% .006 286); --card: oklch(22% .008 286); --menu: oklch(30% .011 286); /* 8 */
}

.outer { --r: 48px; --pad: 18px; border-radius: var(--r); padding: var(--pad); }
.inner { border-radius: max(0px, calc(var(--r) - var(--pad))); }   /* 1: add border width to --pad if there is one */
.card { background: var(--card); border: 1px solid var(--line); }  /* 2 */
.swatch { background: oklch(76% var(--c, .12) var(--h)); }         /* 3 */

.banner { /* 4: first line is the fallback */
  background: linear-gradient(90deg, #2563eb, #f59e0b);
  background: linear-gradient(90deg in oklch, #2563eb, #f59e0b);
}

.nav svg { width: 20px; stroke-width: 2; }                         /* 5: see formula */

.scroller { /* 6: each edge fades only when there is more to scroll to */
  --l: #000; --r: #000; overflow-x: auto;
  mask: linear-gradient(90deg, var(--l), #000 15% 85%, var(--r));
}
.scroller.more-left { --l: #0000; }
.scroller.more-right { --r: #0000; }

.swap { display: inline-grid; }
.swap > * { grid-area: 1 / 1; transition: opacity .2s, filter .2s; } /* 7 */
.swap > .out { opacity: 0; filter: blur(4px); }
@media (prefers-reduced-motion: reduce) { .swap > * { transition: none; } }

.hero { min-height: 100vh; min-height: 100svh; }                   /* 9 */
.app-shell { height: 100vh; height: 100dvh; }                      /* 9 */

.product { background: var(--tile, #ece5c8); isolation: isolate; } /* 10: keep this tile light in dark mode */
.product img { mix-blend-mode: multiply; }
```

```js
// 6: keeps the scroller's edge classes in step with its position (left-to-right pages)
function fadeEdges(el) {
  const update = () => {
    el.classList.toggle('more-left', el.scrollLeft > 1);
    el.classList.toggle('more-right', el.scrollLeft + el.clientWidth < el.scrollWidth - 1);
  };
  el.addEventListener('scroll', update, { passive: true });
  new ResizeObserver(update).observe(el);
  update();
}
```

**Icon stroke formula (rule 5):** `stroke-width = text stem in px x viewBox size / rendered icon size`. The Reel's numbers fit it: a 3.9 px stem and `2.6` on a 24-unit icon imply an icon drawn at 36 px. That is a magnified example, so do not copy `2.6` blindly; it is heavy for most 20 px icons beside regular text.

### Audit script for rule 1 [Added]

Run in the page. It lists rounded children sitting in a rounded parent's top-left corner whose radius is off by more than 1 px.

```js
const radius = el => parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0;
const mismatched = [...document.querySelectorAll('body *')].flatMap(el => {
  const outer = el.parentElement, a = el.getBoundingClientRect(), b = outer.getBoundingClientRect();
  const gap = a.top - b.top, R = radius(outer), r = radius(el);
  if (!R || !r || gap < 1 || gap >= R || Math.abs(gap - (a.left - b.left)) > 1) return [];
  return Math.abs(r - (R - gap)) > 1 ? [{ el, now: r, expected: R - gap }] : [];
});
console.table(mismatched);
```

Pills and circles (`999px`, `50%`) are false positives. Ignore them.

## 3. Tool breakdown

No tools, repos or URLs are shown; every rule is plain CSS. `in oklch` inside gradients works from Chrome and Edge 111, Safari 16.2 and Firefox 127, and became Baseline Widely Available on 2026-12-11. Older browsers drop the whole declaration, hence the fallback line.

**Advice to qualify:**

- **Rule 2 on dark or saturated surfaces.** Black at 12% almost disappears on the Reel's own blue card. Use white alpha there.
- **Rule 3 evens out perceived lightness only.** Equal OKLCH lightness does not guarantee equal WCAG contrast, and not every hue can reach the same chroma, so set `--c` per hue.
- **Rule 4 can introduce new hues.** Blue to orange passes through magenta (midpoint `#df57a9` on screen). These two hues are almost opposite, so a small colour change can flip the route through green. Fix the direction with `in oklch increasing hue`, or use `in oklab` for a calmer blend.
- **Rule 6 as shown fades both ends all the time**, so the first card looks cut off before scrolling. The code above avoids that. A mask also clips focus rings.
- **Rule 9: "Safari gets 100vh wrong" is loose.** `vh` is defined against the large viewport, and mobile Chrome behaves the same way. `dvh` also changes size as the toolbar moves, which can shift content. The same channel recommended `svh` over `dvh` three days earlier (`../design-polish-checklist/SKILL.md`, rule 15). Use `svh` for heroes and `dvh` for app shells.
- **Rule 10 fails on dark surfaces**, where the product turns nearly black, and it tints white products. Off-white JPEG backgrounds leave a faint box. A transparent WebP or PNG is the reliable fix.

## 4. Verification checklist

- [ ] `mismatched` is empty, or each entry is a pill or circle
- [ ] Borders are visible on every surface in both themes; input outlines meet 3:1
- [ ] Text on palette colours and gradients meets 4.5:1 at its worst point
- [ ] Gradients show no unwanted hue
- [ ] Scroller edges are solid at the start and end, and focus rings are not clipped
- [ ] In dark mode, page, card and menu are distinguishable without shadows
- [ ] On a real phone, the hero's button is visible before scrolling
- [ ] Product photos look right on their tile in both themes

## 5. Gaps and unclear items

- The Reel gives one value per rule and no exceptions; the limits above are [Added].
- The card and page hex values for rule 8 are not shown, only lightness: page 15%, card 22%, menu 30%.
- Checked by calculation: `#141417` is OKLCH lightness 19% and `#2d2d33` is 30%, as displayed.
- The CSS and both scripts were run in headless Edge only, not on a phone or in Safari or Firefox.
- No frames were unreadable.

## 6. Timestamped notes

Summarized, not transcribed. Each rule has a before/after card and a line of CSS.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Nested corners should not share a radius | Photo card; corner gap 25px versus the 18px sides, then 18px all round |
| 00:05 | Solid borders clash; translucent ones blend | Profile card on white, cream, blue and sunset |
| 00:11 | HSL lightness does not match perception | Six swatches with a jagged lightness line, then a flat one at 76% |
| 00:16 | Fix grey mid-gradients | Playlist banner, midpoint `#8d807b` then `#df57a9` |
| 00:21 | Match icon stroke to font weight | Nav menu, stroke 1.5px versus 3.9px text, then both 3.9px |
| 00:25 | Fade carousel edges | Album row sliced at the edges, then faded |
| 00:27 | Blur icons as they swap | Copy button paused mid-swap |
| 00:31 | Use lighter surfaces for depth in dark mode | Project list and menu at 19%, then 15/22/30% |
| 00:35 | Use dvh on mobile | Booking button hidden under the toolbar, then visible |
| 00:39 | Multiply hides white photo backgrounds | Vase, candle and bottle on a cream tile |
| 00:44 | Asks viewers to follow | Full list of ten |
