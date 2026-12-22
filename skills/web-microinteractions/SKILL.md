---
name: web-microinteractions
description: Adds 13 small motion details to an existing web UI without changing its design - button press, sliding tab indicator, number counter, expanding cards, magnetic buttons, mouse spotlight, icon morphing, expanding buttons, slide direction, animated sorting, drag and drop, interruptible animations and animated undo - with working CSS and JavaScript. Use when the user says "make it feel premium", "add microinteractions", "motion design", "the UI feels cheap or static", "animate tabs/cards/list sorting", "magnetic button", "spotlight hover", "animated undo" or "polish the animations".
model: sonnet
---

# Web microinteractions

Source: https://www.instagram.com/reel/DgsEoveSQFd/ (shiv.remastered, posted 2026-12-08, 83 s, labelled "Part 1")

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Keep layout, colours and features the same and change only how the interface moves [Reel]. Apply to an app or site that already looks fine but swaps states instantly. Fix layout, contrast and loading speed first [Added].

Related: `../ux-animation-20-principles/SKILL.md` covers when to animate, durations and easing. This file covers specific components [Added].

## 2. Playbook

### The 13 patterns [Reel]

Values in the last column were printed on screen. "-" means the Reel gave none.

| # | Time | Pattern | Behaviour to build | On-screen value |
|---|---|---|---|---|
| 1 | 00:08 | Button press | Shrinks slightly on press, springs back on release | scale 1.00 to 0.96 |
| 2 | 00:13 | Tab indicator | One highlight slides to the new tab | position + width animate together |
| 3 | 00:18 | Number counter | Old value counts to the new one | `font-variant-numeric: tabular-nums` |
| 4 | 00:21 | Expanding cards | Card grows from its current place | - |
| 5 | 00:27 | Magnetic buttons | Button leans toward the pointer inside a larger zone | max offset 10px, desktop only |
| 6 | 00:31 | Mouse spotlight | Soft light follows the pointer across a card | - |
| 7 | 00:35 | Icon morphing | Menu bars rotate into a close icon | rotate ±45°, 300ms |
| 8 | 00:39 | Expanding buttons | Icon button reveals its label when needed | hover + `:focus-visible` |
| 9 | 00:43 | Slide direction | Forward enters from the right, back from the left | - |
| 10 | 00:49 | Animated sorting | Each row travels to its new position | - |
| 11 | 00:54 | Drag and drop | Other items make room during the drag | - |
| 12 | 00:58 | Interruptible animations | A new click redirects the motion immediately | retargets from current state |
| 13 | 01:04 | Animated undo | Deleted item leaves; undo returns it to the same slot | "Task deleted / Undo" toast |

### Steps [Added]

1. List the UI's state changes (press, tab, value, open/close, reorder, delete). Pick only the patterns that match one. Do not add all 13 by default.
2. Check for an existing motion library or motion tokens and use those. Otherwise use the code below; it has no dependencies.
3. Build in this order: 1, 2, 12, 10, 13, then the rest. Patterns 5 and 6 are decoration, so do them last or skip them.
4. Use CSS transitions for two-state changes. They retarget from the current value when interrupted; `@keyframes` animations restart.
5. Animate `transform` and `opacity` where possible. Pattern 2 animates `width`, which is acceptable for one small element.
6. Add the reduced-motion rule, then run section 4.

### CSS [Added]

```css
:root { --ease: cubic-bezier(.2, .8, .2, 1); --spring: cubic-bezier(.34, 1.56, .64, 1); }

/* 1 press: fast in, springy out */
.btn { transition: scale .25s var(--spring); }
.btn:active { scale: .96; transition-duration: .08s; }

/* 2 tabs: --x and --w are set by moveIndicator() */
.tabs { position: relative; }
.tabs::before {
  content: ""; position: absolute; inset-block: 4px; left: 0;
  width: var(--w); translate: var(--x) 0; border-radius: 8px; background: #fff;
  transition: translate .25s var(--ease), width .25s var(--ease);
}
.tabs > button { position: relative; } /* keeps labels above the highlight */

/* 3 counter */
.stat { font-variant-numeric: tabular-nums; }

/* 4 expanding card: height grows in place */
.card-body { display: grid; grid-template-rows: 0fr; transition: grid-template-rows .3s var(--ease); }
.card-body > * { overflow: hidden; min-height: 0; visibility: hidden; transition: visibility .3s; }
.card[data-open] .card-body { grid-template-rows: 1fr; }
.card[data-open] .card-body > * { visibility: visible; }

/* 5 magnetic: offset is set by magnetic() */
.magnetic { transition: translate .2s var(--ease); }

/* 6 spotlight: --mx and --my come from pointermove */
.spot { position: relative; }
.spot::after {
  content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
  background: radial-gradient(180px at var(--mx, 50%) var(--my, 50%), rgb(255 255 255 / .16), transparent);
  opacity: 0; transition: opacity .2s;
}
@media (hover: hover) { .spot:hover::after { opacity: 1; } }

/* 7 menu to close: three 4px bars, 12px apart */
.bar { transition: transform .3s var(--ease), opacity .15s; }
[aria-expanded="true"] .bar:nth-child(1) { transform: translateY(12px) rotate(45deg); }
[aria-expanded="true"] .bar:nth-child(2) { opacity: 0; }
[aria-expanded="true"] .bar:nth-child(3) { transform: translateY(-12px) rotate(-45deg); }

/* 8 expanding button: also give it an aria-label */
.expand .label { display: inline-block; max-width: 0; overflow: hidden; white-space: nowrap; opacity: 0;
  transition: max-width .25s var(--ease), opacity .15s; }
.expand:is(:hover, :focus-visible) .label { max-width: 12ch; opacity: 1; }

/* 9 set data-dir="back" on the container before swapping steps */
.step { animation: step-in .25s var(--ease); }
[data-dir="back"] .step { --from: -24px; }
@keyframes step-in { from { translate: var(--from, 24px) 0; opacity: 0; } }

@media (prefers-reduced-motion: reduce) {
  *, ::before, ::after { transition-duration: .01ms !important; animation-duration: .01ms !important; }
}
```

### JavaScript [Added]

`flip()` covers patterns 10, 11 and 13 and is interruptible (12): it starts from the element's current on-screen position.

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)');

// Call mutate() to change the DOM; survivors glide from where they are on screen now.
function flip(items, mutate, duration = 250) {
  const first = new Map([...items].map(el => [el, el.getBoundingClientRect()]));
  mutate();
  for (const [el, a] of first) {
    el.getAnimations().forEach(x => x.id === 'flip' && x.cancel());
    if (reduce.matches || !el.isConnected) continue;
    const b = el.getBoundingClientRect();
    const dx = a.left - b.left, dy = a.top - b.top;
    if (dx || dy) el.animate(
      [{ transform: `translate(${dx}px, ${dy}px)` }, { transform: 'none' }],
      { id: 'flip', duration, easing: 'cubic-bezier(.2, .8, .2, 1)' });
  }
}

const counters = new WeakMap(); // el -> { value, raf }
function countTo(el, to, format = n => Math.round(n).toLocaleString(), ms = 600) {
  const s = counters.get(el) ?? { value: to };
  counters.set(el, s);
  cancelAnimationFrame(s.raf);
  const from = s.value, t0 = performance.now();
  const step = now => {
    const p = reduce.matches ? 1 : Math.min(1, Math.max(0, (now - t0) / ms));
    s.value = p === 1 ? to : from + (to - from) * (1 - (1 - p) ** 3);
    el.textContent = format(s.value);
    if (p < 1) s.raf = requestAnimationFrame(step);
  };
  step(t0);
}

function moveIndicator(bar, tab) {
  bar.style.setProperty('--x', tab.offsetLeft + 'px');
  bar.style.setProperty('--w', tab.offsetWidth + 'px');
}

function magnetic(zone, button, max = 10) {
  if (reduce.matches || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  zone.addEventListener('pointermove', e => {
    const r = zone.getBoundingClientRect(); // the zone never moves, so no flicker loop
    const x = ((e.clientX - r.left) / r.width * 2 - 1) * max;
    const y = ((e.clientY - r.top) / r.height * 2 - 1) * max;
    button.style.translate = `${x}px ${y}px`;
  });
  zone.addEventListener('pointerleave', () => { button.style.translate = ''; });
}
```

Usage:

```js
moveIndicator(tabs, clickedTab);                                   // 2: on click, on load, on resize
countTo(revenueEl, 8920, n => '$' + Math.round(n).toLocaleString()); // 3: first call sets the value without animating
flip(tbody.rows, () => tbody.append(...sortedRows));               // 10
flip(list.children, () => overItem.before(dragged));               // 11: each time the drag crosses an item
card.addEventListener('pointermove', e => {                        // 6
  const r = card.getBoundingClientRect();
  card.style.setProperty('--mx', e.clientX - r.left + 'px');
  card.style.setProperty('--my', e.clientY - r.top + 'px');
});

// 13: remember the next sibling so undo restores the exact slot
const next = item.nextElementSibling;
flip(list.children, () => item.remove());
undoButton.onclick = () => flip(list.children, () => list.insertBefore(item, next?.isConnected ? next : null));
```

In React, keep stable `key`s and let the project's motion library handle layout animation instead of mutating the DOM with `flip()`.

## 3. Tool breakdown

The Reel names no library, framework or tool. The code above uses CSS transitions and the Web Animations API.

**Advice to qualify:**

- **"Fixes a cheap-looking site."** Overstated. Motion clarifies state changes; it does not repair weak layout or slow loading.
- **Number counter.** Showing invented in-between values is wrong for balances, prices at checkout or live metrics people act on. Use it for summaries, keep it under about 600 ms, and do not put `aria-live` on the ticking element.
- **Expanding buttons.** Hiding a label costs clarity, and touch users have no hover. Keep the label visible for primary actions and on touch.
- **Magnetic buttons.** Listen on a fixed zone, not on the moving button, or the hover can flicker.
- **Drag and drop.** WCAG 2.2 SC 2.5.7 (AA) needs a non-drag alternative such as Move up / Move down buttons. The Reel omits this.
- **Reduced motion.** Never mentioned in the Reel. Treat it as required.

## 4. Verification checklist

- [ ] Screenshots before and after match in every resting state
- [ ] Clicking tabs, menus and sort headers rapidly never causes a jump or a queue
- [ ] With reduced motion on, every feature works and nothing slides or springs
- [ ] Keyboard focus reveals expanding labels, and focus rings remain visible
- [ ] Lists can be reordered without dragging
- [ ] Undo restores the item to its original index, including first and last
- [ ] The tab indicator is right after a resize and after web fonts load
- [ ] A performance recording shows no long tasks during the animations

## 5. Gaps and unclear items

- Only four numbers are given: 0.96 scale, 10px offset, ±45° and 300ms. No spring settings, easing curves or other durations.
- No source code is shown. All code here is [Added]. The JavaScript helpers were run in headless Edge (with the frame timer and media queries simulated); the CSS and usage lines were not run.
- Part 2 is announced but is not covered here.
- No frames were unreadable.

## 6. Timestamped notes

Summarized, not transcribed.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | A site can look fine yet move poorly | Same dashboard twice, "without" and "with" motion |
| 00:03 | Thirteen small animations, design unchanged | Numbered list of all 13 |
| 00:08 | Button press | "Save changes" with a live scale readout |
| 00:13 | Tab indicator | Highlight mid-slide with a trail |
| 00:18 | Number counter | $2,450 to $8,920, ticking in the "with" version |
| 00:21 | Expanding cards | Project card grows into a task list |
| 00:27 | Magnetic buttons | "Upgrade plan" inside a dashed zone, lean 0 to 10px |
| 00:31 | Mouse spotlight | Whole card lightens versus a local glow |
| 00:35 | Icon morphing | Menu to close, instant versus rotated |
| 00:39 | Expanding buttons | Plus icon opens to "New project"; Tab key shown |
| 00:43 | Slide direction | Three-step wizard with direction arrows |
| 00:49 | Animated sorting | Table sorted by Done, one row highlighted |
| 00:54 | Drag and drop | Items shift while "Release notes" is dragged |
| 00:58 | Interruptible animations | Position graphs, square jumps versus smooth curves |
| 01:04 | Animated undo | Row deleted, toast with Undo, row returns |
| 01:12 | Same design and features, better feel | Dashboards compared again |
| 01:16 | Save the list; part two follows | Full list of 13 |
