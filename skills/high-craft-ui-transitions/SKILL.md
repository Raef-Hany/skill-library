---
name: high-craft-ui-transitions
description: Builds ten detailed component transitions that AI coding agents rarely add unprompted - toggle squash, hold to confirm, magnetic button with label parallax, tab pill glide, skeleton handoff, button to progress bar, origin-aware menu, search expand, velocity tilt on a slider bubble and a liquid heart - with tested vanilla CSS and JavaScript plus a reusable prompt. Use when the user says "high craft transitions", "toggle animation", "hold to delete", "skeleton loading transition", "button turns into progress bar", "menu should grow from the button", "expanding search", "slider tooltip tilt", "liquid like button" or "make the components feel crafted".
model: sonnet
---

# High-craft UI transitions

Source: https://www.instagram.com/reel/Dg_YniKNg2k/ (theecommguy, posted 2026-12-16, 48 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Name the exact behaviour wanted, because the Reel's point is that AI tools do not add these unless asked. Apply to single components in a UI that already works. For press states, sorting, drag and drop and undo use [web-microinteractions](../web-microinteractions/SKILL.md); for deciding whether to animate at all use [ux-animation-20-principles](../ux-animation-20-principles/SKILL.md).

## 2. Playbook

### The ten transitions [Reel]

The last column is measured from video frames, so treat it as approximate.

| # | Time | Transition | Behaviour | Seen in the demo |
|---|---|---|---|---|
| 1 | 00:00 | Toggle squash | Knob stretches while sliding, lands round | Knob about 1.5x wide mid-slide, about 0.4 s |
| 2 | 00:04 | Hold to confirm | Fill grows while held, drains if released early | "Hold to delete", about 1.4 s to fill, then solid red |
| 3 | 00:09 | Magnetic button | Button leans to the cursor, label leans further | Label moves about 1.5x as far as the button |
| 4 | 00:13 | Tab pill glide | Leading edge moves first, trailing edge catches up | Pill spans two tabs mid-move, about 0.4 s |
| 5 | 00:18 | Skeleton handoff | The shimmer reveals the content, no hard swap | Image, title, then text, as the shimmer passes |
| 6 | 00:23 | Button to progress | Button becomes the bar, then a button again | "Upload", 0-100%, "Open file" |
| 7 | 00:27 | Origin-aware menu | Menu grows from the button that opened it | Scales from the top-right corner, slight overshoot |
| 8 | 00:32 | Search expand | Icon unrolls into a field and slides aside | Field widens both ways, small overshoot |
| 9 | 00:37 | Velocity tilt | Value bubble swings with drag speed | Tilts back up to about 40°, overshoots, settles |
| 10 | 00:41 | Liquid heart | Fills like a glass, sloshes, settles | Wavy surface rises in about 0.6 s |

### Steps [Added]

1. Pick only the transitions whose component exists in the project. One or two per screen is plenty.
2. Reuse the project's component and motion library. The code below has no dependencies.
3. Build the working, accessible component first, then add the motion.
4. Add the reduced-motion rule, then run section 4.

### Prompt [Added]

```text
Add these transitions to the existing components. Do not change layout, colours or behaviour.
- Toggle: the knob stretches while it slides and is round again at rest.
- Delete: hold to confirm, with a fill that drains if released early. Add a normal confirm
  dialog for keyboard and screen-reader users.
- Tabs: the pill's leading edge moves first and the trailing edge catches up.
- Loading: one shimmer sweep uncovers the real content; no hard swap, no layout shift.
- Upload: the button becomes the progress bar, driven by real progress, then a button again.
- Menus: scale from the corner nearest the button that opened them.
Skip any item with no matching component. Support prefers-reduced-motion.
Every transition must survive being interrupted halfway.
```

### CSS [Added]

```css
:root { --ease: cubic-bezier(.2, .8, .2, 1); --spring: cubic-bezier(.34, 1.4, .64, 1);
  --trail: cubic-bezier(.6, 0, .2, 1); } /* slow start, for the edge that follows */

/* 1 checkbox with role="switch": the two edges travel at different speeds */
.toggle { appearance: none; position: relative; width: 52px; height: 28px; border-radius: 14px;
  background: #d4d4d8; transition: background .25s; }
.toggle::before { content: ""; position: absolute; inset: 3px 27px 3px 3px; border-radius: 11px; background: #fff;
  transition: left .25s ease-out, right .3s var(--trail); }
.toggle:checked { background: #22a755; }
.toggle:checked::before { left: 27px; right: 3px; transition: left .3s var(--trail), right .25s ease-out; }

/* 2 slow fill, quick drain; --hold is set by holdToConfirm() */
.hold { position: relative; isolation: isolate; overflow: hidden; touch-action: manipulation; user-select: none; }
.hold::before { content: ""; position: absolute; inset: 0; z-index: -1; background: #fca5a5;
  transform: scaleX(0); transform-origin: left; transition: transform .3s var(--ease); }
.hold[data-holding]::before { transform: scaleX(1); transition: transform var(--hold) linear; }

/* 4 --l, --r and data-dir are set by glideTo() */
.pill-tabs { position: relative; isolation: isolate; }
.pill-tabs::before { content: ""; position: absolute; z-index: -1; inset-block: 4px; left: var(--l); right: var(--r);
  border-radius: 99px; background: #fff; transition: left .2s var(--ease), right .2s var(--ease); }
.pill-tabs[data-dir="fwd"]::before { transition: left .4s var(--trail), right .2s var(--ease); }
.pill-tabs[data-dir="back"]::before { transition: left .2s var(--ease), right .4s var(--trail); }

/* 5 .handoff holds .skeleton and .content, same size, stacked */
.handoff { display: grid; }
.handoff > * { grid-area: 1 / 1; mask-size: 250% 100%; mask-repeat: no-repeat; mask-position: 100% 0; }
.handoff > .content { mask-image: linear-gradient(100deg, #000 40%, transparent 60%); }
.handoff > .skeleton { mask-image: linear-gradient(100deg, transparent 40%, #000 60%); pointer-events: none; }
.handoff[data-loaded] > * { mask-position: 0 0; transition: mask-position .7s var(--ease); }

/* 6 */
.upload { position: relative; width: 160px; height: 48px; border-radius: 24px; background: #111; overflow: hidden;
  transition: width .35s var(--ease), height .35s var(--ease), background .2s; }
.upload > button { width: 100%; height: 100%; border: 0; background: none; color: #fff; }
.upload > [role="progressbar"] { position: absolute; inset: 0; background: #111; visibility: hidden;
  transform: scaleX(var(--p, 0)); transform-origin: left; }
.upload[data-state="busy"] { width: 320px; height: 10px; background: #e4e4e7; }
.upload[data-state="busy"] > button { visibility: hidden; }
.upload[data-state="busy"] > [role="progressbar"] { visibility: visible; }

/* 7 popover menu; the origin is the corner nearest the trigger */
.menu { transform-origin: top right; opacity: 0; scale: .7;
  transition: scale .25s var(--spring), opacity .12s, display .25s allow-discrete, overlay .25s allow-discrete; }
.menu:popover-open { opacity: 1; scale: 1; }
@starting-style { .menu:popover-open { opacity: 0; scale: .7; } }

/* 8 a <label> with an icon and an <input>: clicking the icon focuses the field */
.search { display: inline-flex; align-items: center; gap: 12px; box-sizing: border-box; width: 44px; height: 44px;
  padding-inline: 12px; border-radius: 22px; overflow: hidden; transition: width .35s var(--spring); }
.search > svg { flex: none; width: 20px; height: 20px; }
.search > input { flex: 1; min-width: 0; border: 0; outline: 0; background: none; font-size: 16px; }
.search:is(:focus-within, :has(input:not(:placeholder-shown))) { width: min(320px, 100%); }
.search:focus-within { outline: 2px solid; outline-offset: 2px; }

/* 9 */
.bubble { transform-origin: 50% 100%; }

/* 10 */
.heart .wave { translate: 0 24px; transition: translate .6s ease-out; }
.heart[aria-pressed="true"] { color: #e11d48; }
.heart[aria-pressed="true"] .wave { translate: 0 -5px; animation: slosh .5s linear 2; }
@keyframes slosh { to { transform: translateX(24px); } }

@media (prefers-reduced-motion: reduce) {
  .toggle::before, .pill-tabs::before, .handoff > *, .upload, .menu, .search, .heart .wave {
    transition: none !important; animation: none !important; }
}
```

The hold fill stays on under reduced motion because it shows how long to keep holding.

### Markup for 6, 8 and 10 [Added]

```html
<div class="upload"><button type="button">Upload</button>
  <div role="progressbar" aria-label="Upload" aria-valuemin="0" aria-valuemax="100"></div></div>

<label class="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
  <circle cx="11" cy="11" r="7"/><path d="m16 16 5 5"/></svg>
  <input type="search" placeholder="Search products" aria-label="Search products"></label>

<button class="heart" type="button" aria-pressed="false" aria-label="Like"><svg viewBox="0 0 24 24" width="48" aria-hidden="true">
  <clipPath id="heart-shape"><path d="M12 21C5 15.5 2 12 2 8a5 5 0 0 1 10-1 5 5 0 0 1 10 1c0 4-3 7.5-10 13Z"/></clipPath>
  <g clip-path="url(#heart-shape)"><path class="wave" fill="currentColor" d="M-24 2q6-4 12 0t12 0 12 0 12 0V32H-24Z"/></g>
  <path fill="none" stroke="currentColor" stroke-width="1.5" d="M12 21C5 15.5 2 12 2 8a5 5 0 0 1 10-1 5 5 0 0 1 10 1c0 4-3 7.5-10 13Z"/>
</svg></button>
```

If several hearts share a page, give each `clipPath` its own id.

### JavaScript [Added]

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)');

// 2: onConfirm runs only after a full hold; askFirst() opens a normal confirm dialog
function holdToConfirm(btn, onConfirm, askFirst, ms = 1400) {
  let timer;
  btn.style.setProperty('--hold', ms + 'ms');
  const stop = () => { clearTimeout(timer); timer = undefined; btn.removeAttribute('data-holding'); };
  const start = () => {
    if (timer) return;
    btn.setAttribute('data-holding', '');
    timer = setTimeout(() => { stop(); onConfirm(); }, ms);
  };
  btn.addEventListener('pointerdown', e => { if (e.button === 0) start(); });
  for (const type of ['pointerup', 'pointerleave', 'pointercancel', 'blur']) btn.addEventListener(type, stop);
  btn.addEventListener('contextmenu', e => e.preventDefault()); // long press on touch
  btn.addEventListener('click', e => { if (e.detail === 0) askFirst(); }); // keyboard or assistive tech
}

// 4: call on click, on load and on resize
function glideTo(bar, tab) {
  const left = tab.offsetLeft, right = bar.clientWidth - left - tab.offsetWidth;
  bar.dataset.dir = left >= (parseFloat(bar.style.getPropertyValue('--l')) || 0) ? 'fwd' : 'back';
  bar.style.setProperty('--l', left + 'px');
  bar.style.setProperty('--r', right + 'px');
}

// 6: feed set() from real progress events
function progressButton(box) {
  const button = box.querySelector('button'), bar = box.querySelector('[role="progressbar"]');
  let hadFocus = false;
  const set = pct => { box.style.setProperty('--p', pct / 100); bar.setAttribute('aria-valuenow', Math.round(pct)); };
  return {
    set,
    start() { hadFocus = document.activeElement === button; set(0); box.dataset.state = 'busy'; },
    finish(label) { button.textContent = label; box.dataset.state = 'idle'; if (hadFocus) button.focus(); },
  };
}

// 9: a damped spring; it chases an angle set by speed, so it overshoots and settles by itself
function velocityTilt(range, bubble, max = 40) {
  const pos = () => (range.valueAsNumber - range.min) / (range.max - range.min) * range.clientWidth;
  let last = pos(), prev, angle = 0, spin = 0, raf = 0;
  const tick = now => {
    const dt = Math.min(32, now - prev || 16) / 1000, x = pos(), speed = (x - last) / dt;
    prev = now; last = x;
    const target = Math.max(-max, Math.min(max, speed * -0.05));
    spin += ((target - angle) * 300 - spin * 18) * dt;
    angle += spin * dt;
    const moving = Math.abs(speed) + Math.abs(spin) + Math.abs(angle) > 0.5;
    if (!moving) { angle = spin = 0; prev = undefined; }
    bubble.style.rotate = angle.toFixed(1) + 'deg';
    raf = moving ? requestAnimationFrame(tick) : 0;
  };
  range.addEventListener('input', () => {
    if (reduce.matches) last = pos();
    else if (!raf) raf = requestAnimationFrame(tick);
  });
}
```

- **3:** use `magnetic()` from [web-microinteractions](../web-microinteractions/SKILL.md) twice: `magnetic(zone, button, 10); magnetic(zone, label, 5);`. The label sits inside the button, so its offset adds up to 1.5x.
- **5:** set `aria-busy="true"` on `.handoff` and `inert` on `.content` until loaded. Then remove both and add `data-loaded`. Animate the skeleton's own shimmer as usual.
- **7:** Radix UI exposes the right origin, for example `var(--radix-dropdown-menu-content-transform-origin)`. With other positioning code, change `transform-origin` whenever the menu flips.
- **10:** toggle `aria-pressed` in the click handler.

## 3. Tool breakdown

The Reel names no library, framework or tool, and shows no code or prompt.

**Advice to qualify:**

- **"AI won't give you these unless you ask"** is a fair rule of thumb, not a tested claim. Naming the behaviour precisely is the useful part.
- **"Safer deletes"** is only partly true. Holding prevents accidental clicks, but it is hard to discover and difficult for some people with motor impairments. Offer undo where possible, plus the dialog route in the code.
- **Toggle, tabs and search** animate `left`, `right` or `width`, which triggers layout. That is acceptable for one small element, not for long lists.
- **Fake progress** is worse than a spinner. Use an indeterminate state if real progress is unknown.
- **Search expand** hides a key feature behind an icon. If search is a main task, as in most shops, keep the field open.
- **Velocity tilt and liquid heart** are decoration. Keep them off frequently used or serious controls, and keep the bubble's number readable.
- **Reduced motion** is not mentioned in the Reel. Treat it as required.

## 4. Verification checklist

- [ ] Clicking the toggle or tabs rapidly never leaves a stretched knob or pill
- [ ] Releasing the delete button early never deletes, and Enter opens the confirm dialog
- [ ] Content and skeleton have the same size, so nothing shifts on load
- [ ] The progress bar follows real progress, and a failed upload returns to a usable button
- [ ] Menus near each screen edge grow from their own button
- [ ] The search field keeps its text when it loses focus, and shows a focus ring
- [ ] The bubble returns to exactly 0° after a fast drag
- [ ] With reduced motion on, everything still works
- [ ] Tested on Chrome, Safari and Firefox; `@starting-style` and `overlay` support was not verified here

## 5. Gaps and unclear items

- No durations, easing, springs or code are given. Every number is a frame measurement or [Added].
- Item 4 is written "Tap pill glide" in the video and "Tab pill glide" in the caption. The demo shows tabs, so the caption is right.
- The demo in 5 crossfades block by block as the shimmer passes. The code uses one soft diagonal wipe, which looks similar but is not identical.
- The demo search field grows from its centre. The code grows in the direction the layout allows.
- The CSS and JavaScript were run in headless Edge for behaviour and end states. How the motion feels was not judged.
- No frames were unreadable.

## 6. Timestamped notes

Summarized, not transcribed. The speaker reads the ten items while a list fills in.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Toggle knob stretches, then is round again | Gray toggle turns green |
| 00:04 | Early release cancels a delete | "Hold to delete" half filled, then solid red |
| 00:09 | Button leans, label leans more | "Get started" near the cursor |
| 00:13 | Front edge leads, back edge follows | Day, Week, Month, Year pill |
| 00:18 | Shimmer turns into content | Skeleton card becomes a lamp article |
| 00:23 | Button turns into a bar and back | "Upload", 77%, "Open file" |
| 00:27 | Menu grows from its trigger | Three-dot button with five actions |
| 00:32 | Icon opens into a search field | "Search products" with a shortcut hint |
| 00:37 | Bubble swings with drag speed | Slider bubble tilted at 48 |
| 00:41 | Heart fills and settles | Outline heart, then red |
| 00:45 | Asks viewers to save the video | Complete list of ten |
