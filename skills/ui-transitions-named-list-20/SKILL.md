---
name: ui-transitions-named-list-20
description: Adds any of 20 named UI transitions that coding agents rarely add unasked - 3D tilt, number pop-in, text swap, confetti, gooey plus menu, icon swap, success check, avatar and card-stack hover, error shake, input clear, skeleton reveal, text reveal, shimmer text, dropdown morph, toast, like button, link arrow and checkbox - with the detail that makes each one work and copy-ready CSS and JavaScript. Use when the user says "add transitions", "3D tilt card", "gooey menu", "confetti on publish", "skeleton loader", "shimmer text", "animate the like button", "toast animation", "error shake", "draw the checkmark" or "transitions.dev".
model: sonnet
---

# 20 named UI transitions

Source: https://www.instagram.com/reel/Dg0WMxQxsHx/ (charles.unemployed, posted 2026-12-11, 26 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

Related: `../high-craft-ui-transitions/SKILL.md` (ten different component builds from another Reel), `../web-microinteractions/SKILL.md` (tabs, counters, sorting, drag, undo) and `../ux-animation-20-principles/SKILL.md` (motion theory).

## 1. Objective and when to apply

Request transitions by name, together with the one detail that separates a crafted version from a basic one [Reel]. Apply where a UI already works and a specific state change feels abrupt. The Reel is a visual list with no code or numbers; everything needed to build the items is [Added].

## 2. Playbook

### The 20 transitions

Name and detail are [Reel]. "Use for" is [Added].

| # | Time | Transition | Detail pointed out on screen | Use for |
|---|---|---|---|---|
| 1 | 00:00 | 3D tilt | Glare follows the cursor | One showcase card |
| 2 | 00:01 | Number pop-in | Digits are staggered | A value that just changed |
| 3 | 00:02 | Text state swap | Soft blur | "Processing" to "Completed" |
| 4 | 00:04 | Confetti burst | Pieces land on the button | Rare milestones |
| 5 | 00:05 | Gooey plus reveal | Liquid stretch | A small create menu |
| 6 | 00:07 | Icon swap | Scale and blur | Play and pause, copy and copied |
| 7 | 00:08 | Success check | Heavy blur | Finished payment or upload |
| 8 | 00:09 | Avatar group hover | Neighbours lift too | Member lists |
| 9 | 00:10 | Card stack hover | Spring overshoot | Photo or file stacks |
| 10 | 00:12 | Error state shake | The last shake is smaller | Rejected form field |
| 11 | 00:13 | Input clear with dissolve | Shadow under each word | Search fields |
| 12 | 00:15 | Skeleton loader and reveal | Blurred cross-fade | Content with a known shape |
| 13 | 00:17 | Text reveal | Second line trails | A greeting or heading |
| 14 | 00:18 | Shimmer text | Soft-edged sweep | "Searching the web" status |
| 15 | 00:19 | Organic shimmer | Edge glow | Image being generated |
| 16 | 00:20 | Dropdown menu morph | Grows from the button | Action menus |
| 17 | 00:22 | Toast open/close | Leaves faster than it arrives | Save confirmations |
| 18 | 00:23 | Like button | Scattered particles | Reactions |
| 19 | 00:24 | Learn more hover | The arrow opens up | Text links |
| 20 | 00:26 | Checkbox check | The check draws itself | Settings, to-dos |

### Steps [Added]

1. List the state changes in the UI and match each to one row. Two to four transitions per screen is plenty.
2. Use the project's motion library and tokens if it has them. Otherwise paste only the parts you need below.
3. Prefer the functional ones (3, 6, 7, 10, 12, 16, 17, 20). Treat 1, 4, 5, 9, 15 and 18 as decoration.
4. Wire each to real state: show success after the server confirms, not on click.
5. Keep the base element native (`button`, `input type="checkbox"`), so it works without the animation.
6. Test reduced motion, keyboard use and fast repeated clicks.

### Ready-made alternative

The caption credits Jakub Antalik as inspiration [Reel]. He publishes Transitions.dev, a CSS transition collection and agent skill that includes several of these [Added]: https://github.com/jakubantalik/transitions.dev. Its README lists `npx skills add Jakubantalik/transitions.dev`. Some items, including confetti, need a login for the paid tier, and the licence forbids redistributing the library as a competing one. The code below was written for this file, not copied from it.

### CSS [Added]

```css
:root { --out: cubic-bezier(.2, .8, .2, 1); --spring: cubic-bezier(.34, 1.56, .64, 1); }

/* 1 tilt: variables come from tilt() */
.tilt { position: relative; transform: perspective(800px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); transition: transform .2s var(--out); }
.tilt::after { content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none; opacity: 0; transition: opacity .2s;
  background: radial-gradient(160px at var(--mx, 50%) var(--my, 50%), rgb(255 255 255 / .35), transparent); }
@media (hover: hover) { .tilt:hover::after { opacity: 1; } }

/* 2 and 13: popDigits() adds the spans; .reveal children are the text lines */
.pop span, .reveal > * { animation: rise .4s var(--out) both; animation-delay: calc(var(--i, 0) * 60ms); }
.pop span { display: inline-block; font-variant-numeric: tabular-nums; }
.reveal > :nth-child(2) { --i: 2; }
@keyframes rise { from { opacity: 0; translate: 0 .4em; filter: blur(6px); } }

/* 5 gooey: blobs sit in the filtered layer, real buttons on top */
.goo { position: relative; width: 56px; height: 56px; }
.goo-layer { position: absolute; inset: 0; filter: url(#goo); }
.goo :is(i, button) { position: absolute; inset: 0; border: 0; border-radius: 50%; transition: translate .45s var(--spring), visibility .45s; }
.goo i { background: #111; }
.goo button { z-index: 1; background: none; color: #fff; }
.goo .item { visibility: hidden; }
.goo[data-open] .item { visibility: visible; }
.goo[data-open] :is(i, button):nth-child(2) { translate: -76px -44px; }
.goo[data-open] :is(i, button):nth-child(3) { translate: 0 -88px; }
.goo[data-open] :is(i, button):nth-child(4) { translate: 76px -44px; }

/* 6 icon swap: two icons stacked in one button */
.swap { display: inline-grid; }
.swap > * { grid-area: 1 / 1; transition: opacity .2s, scale .2s var(--out), filter .2s; }
.swap[aria-pressed="false"] > :last-child, .swap[aria-pressed="true"] > :first-child { opacity: 0; scale: .5; filter: blur(4px); }

/* 7 and 20: draw a stroke; the path needs pathLength="1" */
.success { animation: focus-in .45s var(--spring); }
.success path { stroke-dasharray: 1; animation: draw .3s .2s ease-out both; }
@keyframes focus-in { from { opacity: 0; scale: .6; filter: blur(16px); } }
@keyframes draw { from { stroke-dashoffset: 1; } }
.box { position: relative; }
.box input { position: absolute; opacity: 0; }
.box svg { width: 24px; border: 2px solid #767676; border-radius: 6px; fill: none; stroke: #fff; stroke-width: 3; transition: background-color .15s; }
.box path { stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset .2s ease-out; }
.box input:checked + svg { background: #111; border-color: #111; }
.box input:checked + svg path { stroke-dashoffset: 0; }
.box input:focus-visible + svg { outline: 2px solid; outline-offset: 2px; }

/* 8 avatars: the next two on each side lift less */
.avatars > * { transition: translate .3s var(--spring); }
.avatars > :hover { translate: 0 -12px; }
.avatars > :hover + *, .avatars > :has(+ :hover) { translate: 0 -7px; }
.avatars > :hover + * + *, .avatars > :has(+ * + :hover) { translate: 0 -3px; }

/* 9 card stack: three children, the last is on top */
.stack { display: grid; }
.stack > * { grid-area: 1 / 1; transition: transform .45s var(--spring); }
.stack > :last-child { z-index: 1; }
.stack > :first-child { transform: rotate(-5deg); }
.stack > :nth-child(2) { transform: rotate(5deg); }
.stack:is(:hover, :focus-within) > :first-child { transform: translateX(-55%) rotate(-10deg); }
.stack:is(:hover, :focus-within) > :nth-child(2) { transform: translateX(55%) rotate(10deg); }

/* 10 shake: amplitude decays */
.shake { animation: shake .4s ease-in-out; }
@keyframes shake { 15% { translate: -8px; } 35% { translate: 8px; } 55% { translate: -6px; } 75% { translate: 4px; } 90% { translate: -2px; } }

/* 11 the ghost words are created by clearInput() */
.ghost { position: absolute; pointer-events: none; white-space: pre; }
.ghost span { display: inline-block; animation: sink .4s calc(var(--i) * 40ms) ease-in both; }
@keyframes sink { to { opacity: 0; translate: 0 1em; filter: blur(6px); text-shadow: 0 .5em .4em rgb(0 0 0 / .5); } }

/* 12 skeleton: both layers share one grid cell, so the size never jumps */
.load { display: grid; }
.load > * { grid-area: 1 / 1; transition: opacity .35s, filter .35s, visibility .35s; }
.load[aria-busy="true"] > .content, .load[aria-busy="false"] > .skeleton { opacity: 0; filter: blur(8px); visibility: hidden; }

/* 14 shimmer text */
.shimmer { color: transparent; background: linear-gradient(100deg, #6b6b6b 40%, #111 50%, #6b6b6b 60%) 100% 0 / 250% 100%; background-clip: text; animation: sweep 1.8s linear infinite; }
@keyframes sweep { to { background-position: 0 0; } }

/* 15 organic shimmer: colour drifts behind, brighter along the edge */
.organic { position: relative; overflow: hidden; border-radius: 24px; background: #ebebeb; }
.organic::before { content: ""; position: absolute; inset: -50%; filter: blur(28px); animation: drift 3s ease-in-out infinite;
  background: radial-gradient(circle at 30% 30%, #9fd0f5, transparent 30%), radial-gradient(circle at 70% 35%, #f7b98f, transparent 28%), radial-gradient(circle at 40% 70%, #86e3a8, transparent 30%); }
.organic::after { content: ""; position: absolute; inset: 3px; border-radius: 21px; background: rgb(235 235 235 / .6); filter: blur(6px); }
@keyframes drift { from { transform: translate(-30%, -30%); } to { transform: translate(30%, 30%); } }

/* 16 menu morph: opens out of its bottom-right 48px button */
.morph { filter: drop-shadow(0 8px 20px rgb(0 0 0 / .15)); }
.morph-menu { background: #fff; clip-path: inset(calc(100% - 48px) 0 0 calc(100% - 48px) round 24px); visibility: hidden;
  transition: clip-path .35s var(--out), visibility .35s; }
.morph[data-open] .morph-menu { clip-path: inset(0 round 20px); visibility: visible; }

/* 17 toast: 350ms in, 150ms out */
.toast { opacity: 0; translate: 0 16px; visibility: hidden; transition: all .15s ease-in; }
.toast[data-open] { opacity: 1; translate: 0; visibility: visible; transition: all .35s var(--out); }

/* 18 like: particles come from like() */
.like { position: relative; }
.like svg { fill: none; stroke: currentColor; }
.like[aria-pressed="true"] svg { fill: #e6004c; stroke: #e6004c; animation: focus-in .3s var(--spring); }
.dot { position: absolute; width: 6px; height: 6px; border-radius: 50%; background: #e6004c; pointer-events: none; }

/* 19 arrow: two strokes that move right and open wider */
.more .chev { display: inline-block; position: relative; width: 14px; height: 14px; margin-left: 8px; transition: translate .25s var(--out); }
.more .chev::before, .more .chev::after { content: ""; position: absolute; right: 0; top: 6px; width: 10px; height: 2px; border-radius: 2px; background: currentColor; transform-origin: right; transition: rotate .25s var(--out); }
.more .chev::before { rotate: 45deg; }
.more .chev::after { rotate: -45deg; }
.more:is(:hover, :focus-visible) .chev { translate: 5px; }
.more:is(:hover, :focus-visible) .chev::before { rotate: 62deg; }
.more:is(:hover, :focus-visible) .chev::after { rotate: -62deg; }

@media (prefers-reduced-motion: reduce) {
  *, ::before, ::after { animation: none !important; transition: none !important; }
  .shimmer { color: #555; background: none; }
}
```

The gooey filter and markup (5):

```html
<svg width="0" height="0" aria-hidden="true"><filter id="goo">
  <feGaussianBlur in="SourceGraphic" stdDeviation="8"/>
  <feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9"/>
</filter></svg>
<div class="goo">
  <button aria-label="Create" aria-expanded="false">+</button>
  <button class="item" aria-label="File">F</button><button class="item" aria-label="Image">I</button><button class="item" aria-label="Folder">D</button>
  <div class="goo-layer" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
</div>
```

### JavaScript [Added]

```js
const calm = matchMedia('(prefers-reduced-motion: reduce)');

function tilt(card, max = 8) {                                     // 1
  if (calm.matches || !matchMedia('(hover: hover)').matches) return;
  const zone = card.parentElement;                                 // the parent does not tilt, so no jitter
  zone.addEventListener('pointermove', e => {
    const r = zone.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    const vars = { '--rx': `${(0.5 - y) * 2 * max}deg`, '--ry': `${(x - 0.5) * 2 * max}deg`, '--mx': `${x * 100}%`, '--my': `${y * 100}%` };
    for (const k in vars) card.style.setProperty(k, vars[k]);
  });
  zone.addEventListener('pointerleave', () => ['--rx', '--ry'].forEach(k => card.style.removeProperty(k)));
}

function popDigits(el, text) {                                     // 2
  el.classList.add('pop');
  el.setAttribute('role', 'img');                                  // read as one value, not per digit
  el.setAttribute('aria-label', text);
  el.replaceChildren(...[...text].map((ch, i) => {
    const s = document.createElement('span');
    s.textContent = ch;
    s.style.setProperty('--i', i);
    return s;
  }));
}

function swapText(el, text) {                                      // 3
  el.textContent = text;
  if (calm.matches) return;
  el.animate([{ opacity: 0, filter: 'blur(6px)', translate: '0 4px' }, { opacity: 1, filter: 'blur(0)', translate: '0 0' }],
    { duration: 250, easing: 'ease-out' });
}

function confetti(button, count = 60) {                            // 4
  if (calm.matches) return;
  const r = button.getBoundingClientRect();
  const colors = ['#e6004c', '#f2a900', '#16a34a', '#2563eb', '#7c3aed'];
  for (let i = 0; i < count; i++) {
    const bit = document.createElement('i');
    const x = r.left - 150 + Math.random() * (r.width + 300);
    const lands = x > r.left + 8 && x < r.right - 8;               // these stop on the button's top edge
    bit.style.cssText = `position:fixed;left:${x}px;top:0;width:8px;height:6px;pointer-events:none;z-index:99;background:${colors[i % 5]}`;
    document.body.append(bit);
    const y = lands ? r.top - 5 : innerHeight + 20;
    const spin = Math.random() * 720;
    bit.animate([
      { transform: 'translateY(-20px)', opacity: 1, easing: 'ease-in' },
      { transform: `translateY(${y}px) rotate(${spin}deg)`, opacity: 1, offset: 0.7 },
      { transform: `translateY(${y}px) rotate(${spin}deg)`, opacity: 0 },
    ], { duration: 1400 + Math.random() * 600, fill: 'forwards' }).finished.finally(() => bit.remove());
  }
}

function toggleOpen(root, button) {                                // 5 and 16
  const open = root.toggleAttribute('data-open');
  button.setAttribute('aria-expanded', open);
}

function clearInput(input) {                                       // 11: the input's parent needs position: relative
  const words = input.value.split(/(?<=\s)/);
  const style = getComputedStyle(input);
  input.value = '';
  input.dispatchEvent(new Event('input', { bubbles: true }));
  input.focus();
  if (calm.matches) return;
  const ghost = document.createElement('div');
  ghost.className = 'ghost';
  ghost.setAttribute('aria-hidden', 'true');
  ghost.style.cssText = `font:${style.font};left:${input.offsetLeft + parseFloat(style.paddingLeft)}px;top:${input.offsetTop + parseFloat(style.paddingTop)}px`;
  words.forEach((w, i) => { const s = document.createElement('span'); s.textContent = w; s.style.setProperty('--i', i); ghost.append(s); });
  input.after(ghost);
  setTimeout(() => ghost.remove(), 400 + words.length * 40);
}

function like(button) {                                            // 18
  const on = button.getAttribute('aria-pressed') !== 'true';
  button.setAttribute('aria-pressed', on);
  if (!on || calm.matches) return;
  const box = button.getBoundingClientRect(), icon = button.querySelector('svg').getBoundingClientRect();
  for (let i = 0; i < 7; i++) {
    const dot = document.createElement('i');
    dot.className = 'dot';
    dot.style.left = `${icon.left - box.left - button.clientLeft + icon.width / 2 - 3}px`;
    dot.style.top = `${icon.top - box.top - button.clientTop + icon.height / 2 - 3}px`;
    button.append(dot);
    const a = Math.random() * 2 * Math.PI, d = 18 + Math.random() * 14; // random, so it looks scattered
    dot.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${Math.cos(a) * d}px, ${Math.sin(a) * d}px) scale(.3)`, opacity: 0 }],
      { duration: 500, easing: 'ease-out' }).finished.finally(() => dot.remove());
  }
}

function shake(field) {                                            // 10: restarts on each failed submit
  field.classList.remove('shake');
  void field.offsetWidth;
  field.classList.add('shake');
}
```

## 3. Tool breakdown

The Reel shows no library and names no tool. Jakub Antalik appears only as a caption credit.

**Advice to qualify:**

- **"AI won't do these unless you ask"** is a slogan. The useful part is naming the detail in the request.
- **Error shake** needs a text message and `aria-invalid="true"` too. Motion alone tells many users nothing.
- **Toasts** should use `role="status"`, stay long enough to read and never hold the only copy of an error or Undo.
- **Shimmer and skeletons** suit waits of roughly one second or more. For faster responses they only add flicker.
- **Animated blur** is costly on large areas and weak phones. Keep it to small elements.
- **Tilt, avatar lift and fan-out** depend on hover. Touch users must not miss information because of it.
- **Confetti** wears out quickly. Do not attach it to a routine action.

## 4. Verification checklist

- [ ] Each transition is tied to a real state change, and success appears only after confirmation
- [ ] Reduced motion removes the movement and keeps every state readable
- [ ] Menus open, close and are reachable by keyboard; closed items cannot receive focus
- [ ] Ten fast clicks leave no stuck state and no leftover `.dot`, `.ghost` or confetti elements
- [ ] The skeleton has the same size as the loaded content
- [ ] A toast leaves faster than it enters
- [ ] Nothing important is available on hover only
- [ ] A performance recording on a mid-range phone shows no long tasks

## 5. Gaps and unclear items

- No code, durations, easing or library names are shown. All values here are [Added] starting points.
- Number 11's effect lasts a few frames: blurred word shapes appear at the bottom edge of the field. The build above is an interpretation.
- The audio transcript misheard items 3, 5 and 17; the on-screen list was used.
- No frames were unreadable. The JavaScript helpers and main end states were tested in headless Edge. Hover effects, tilt and the feel of the motion were not.

## 6. Timestamped notes

Summarized, not transcribed. The list fills in as each demo plays.

| Time | Item | Demo |
|---|---|---|
| 00:00 | 3D tilt | Black payment card leaning toward the pointer |
| 00:01 | Number pop-in | 65.78 changes to 77.05 |
| 00:02 | Text swap | "Transaction completed" fades in |
| 00:04 | Confetti | "Publish" button with pieces resting on its top edge |
| 00:05 | Gooey reveal | Plus button splits into file, image and folder |
| 00:07 | Icon swap | Play becomes pause |
| 00:08 | Success check | Green badge with a white check |
| 00:09 | Avatar hover | First avatar raised, next ones raised less |
| 00:10 | Card stack | Three photos fan out |
| 00:12 | Error shake | Email field turns red with a message |
| 00:13 | Input clear | Search text dissolves, placeholder returns |
| 00:15 | Skeleton | Profile row sharpens from a blur |
| 00:17 | Text reveal | Greeting, then a smaller second line |
| 00:18 | Shimmer text | "Searching the web" |
| 00:19 | Organic shimmer | Gray tile with moving pastel colour |
| 00:20 | Dropdown morph | Plus button grows into a three-item menu |
| 00:22 | Toast | "Changes saved" pill |
| 00:23 | Like | Heart fills pink with small dots around it |
| 00:24 | Learn more | Chevron moves right and widens |
| 00:26 | Checkbox | "Notify me" gets checked |
