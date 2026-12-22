---
name: ui-before-after-tips
description: Fixes ten common UI moments with before/after rules - success pulse with a drawn check, shared-element expand, icon crossfade with blur, rubber-band drag limits, masked reveal, dimmed modal background, no animation on frequent actions, Fitts's law, Hick's law and optimistic responses under 400 ms - with tested vanilla CSS and JavaScript. Use when the user says "UI/UX tips", "make the save button feel better", "expand a card into a detail view", "layoutId", "crossfade icons", "copy to check icon", "rubber band scroll", "reveal with a mask", "optimistic UI" or "optimistic like button".
model: sonnet
---

# UI before/after tips

Source: https://www.instagram.com/reel/DgOXXIOtR2O/ (theecommguy, posted 2026-11-27, 50 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Replace abrupt state changes with ones that show what happened, and remove friction from choices and targets. Apply to a working UI that feels abrupt, slow or cluttered.

The Reel shows a before/after clip for each tip and no code. All code here is [Added]. It overlaps with two other skills: [ux-animation-20-principles](../ux-animation-20-principles/SKILL.md) (durations, easing, laws of UX) and [web-microinteractions](../web-microinteractions/SKILL.md) (tabs, sorting, drag and drop).

## 2. Playbook

### The tips [Reel]

| # | Time | Tip | Before | After |
|---|---|---|---|---|
| 1 | 00:00 | Pulse to confirm success | "Save" swaps instantly to green "Saved" | Check mark draws itself while the button pulses |
| 2 | 00:05 | Expand the same element | Small card replaced by a separate large card | The same card grows; label reads "shared layoutId" |
| 3 | 00:09 | Crossfade icons with scale + blur | Copy icon hard-swaps to a check | Icons crossfade with blur, so it reads as a morph |
| 4 | 00:15 | Rubber-band past bounds | List stops dead at the edge | List follows with resistance, then springs back |
| 5 | 00:20 | Reveal with masks, not only fades | Image and heading fade in | Image is uncovered by a moving edge |
| 6 | 00:24 | Stage the focus | Dialog over a full-colour grid | Everything behind the dialog dims and blurs |
| 7 | 00:29 | Frequency of use | Command-menu highlight slides on every arrow key | Highlight jumps instantly |
| 8 | 00:33 | Fitts's law | Tiny close icon in the far corner | Large "Got it" button near the pointer |
| 9 | 00:38 | Hick's law | Menu with eight actions | Menu with three actions |
| 10 | 00:43 | Doherty threshold | Like shows a spinner until the server answers | Heart and count change at once; target under 400 ms |

The Reel's own numbering differs; see section 5.

### Steps [Added]

1. List the UI's state changes, dialogs, menus and async actions. Match each to a tip. Skip tips with no match.
2. Fix 7-10 first. They remove delay and effort; 1-6 only improve how a change looks.
3. For 9, check usage data or ask before removing menu items. Move rare actions under "More" instead of deleting them, and separate destructive ones.
4. Use the project's motion library if it has one. In React with Motion, tip 2 is the same `layoutId` on both elements. Otherwise use the code below.
5. Add the reduced-motion rule, then run section 4.

### CSS [Added]

```css
:root { --ease: cubic-bezier(.2, .8, .2, 1); }

/* 1 confirm: the check's path needs pathLength="1" */
.save .check path { stroke-dasharray: 1; stroke-dashoffset: 1; }
.save[data-state="saved"] { background: #15803d; animation: pulse .35s var(--ease); }
.save[data-state="saved"] .check path { stroke-dashoffset: 0; transition: stroke-dashoffset .25s .1s ease-out; }
@keyframes pulse { 40% { scale: 1.06; } }

/* 3 two stacked icons; set data-on on the wrapper */
.swap { display: inline-grid; }
.swap > * { grid-area: 1 / 1; transition: opacity .2s, scale .2s, filter .2s; }
.swap[data-on="false"] > :last-child,
.swap[data-on="true"] > :first-child { opacity: 0; scale: .5; filter: blur(4px); }

/* 5 uncovers from the bottom edge up */
.reveal { animation: wipe .6s var(--ease) backwards; }
@keyframes wipe { from { clip-path: inset(100% 0 0 0); } to { clip-path: inset(0); } }

/* 6 open with dialog.showModal(), which also blocks the page behind */
dialog::backdrop { background: rgb(0 0 0 / .45); backdrop-filter: blur(4px); }

@media (prefers-reduced-motion: reduce) {
  .save, .reveal { animation: none !important; }
  .save .check path, .swap > * { transition: none !important; }
}
```

### JavaScript [Added]

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)');

// 2: swap() hides `from` and shows `to`; the browser animates between their boxes
function morph(from, to, swap) {
  if (!document.startViewTransition || reduce.matches) return swap();
  from.style.viewTransitionName = 'morph';
  const t = document.startViewTransition(() => {
    from.style.viewTransitionName = '';
    swap();
    to.style.viewTransitionName = 'morph';
  });
  return t.finished.finally(() => { to.style.viewTransitionName = ''; });
}

// 4: the further past the edge, the less it follows; never exceeds `size`
function rubberBand(over, size, c = 0.55) {
  const d = Math.abs(over);
  return Math.sign(over) * (d * c * size) / (size + c * d);
}

function rubberDrag(el, min, max) {
  const clamp = y => Math.min(max, Math.max(min, y));
  let pos = 0, start = null;
  const put = (y, ms) => {
    el.style.transition = ms ? `translate ${ms}ms cubic-bezier(.2, .8, .2, 1)` : 'none';
    el.style.translate = `0 ${y}px`;
  };
  el.style.touchAction = 'none';
  el.addEventListener('pointerdown', e => { start = e.clientY - pos; el.setPointerCapture(e.pointerId); });
  el.addEventListener('pointermove', e => {
    if (start === null) return;
    pos = e.clientY - start;
    const edge = clamp(pos);
    put(edge + rubberBand(pos - edge, el.parentElement.clientHeight), 0);
  });
  const end = () => {
    if (start === null) return;
    start = null;
    put(pos = clamp(pos), reduce.matches ? 0 : 300);
  };
  el.addEventListener('pointerup', end);
  el.addEventListener('pointercancel', end);
}

// 10: paint first, send second, roll back on failure
async function optimisticToggle(btn, countEl, save, onError) {
  if (btn.dataset.pending) return;
  const was = btn.getAttribute('aria-pressed') === 'true', count = Number(countEl.textContent);
  const paint = (on, n) => { btn.setAttribute('aria-pressed', on); countEl.textContent = n; };
  btn.dataset.pending = '1';
  paint(!was, count + (was ? -1 : 1));
  try { await save(!was); }
  catch (err) { paint(was, count); onError(err); }
  finally { delete btn.dataset.pending; }
}
```

Markup: tip 3 is `<span class="swap" data-on="false">` around a copy icon and a check icon. For tips 1 and 3, also announce the result in a `role="status"` element, because a colour or icon change is silent to screen readers.

## 3. Tool breakdown

The Reel names no tools. The label on tip 2, "shared layoutId", is a prop of the Motion library for React (formerly Framer Motion).

| Used in the code | Note |
|---|---|
| View Transitions API (tip 2) | MDN lists same-document transitions as Baseline 2025, newly available. Older browsers get the plain swap |
| `showModal()` (tip 6) | Handles focus and Esc. A styled `div` overlay does not |
| `rubberBand()` (tip 4) | A commonly used damping formula; 0.55 is a tuning value, not from the Reel |

**Advice to qualify:**

- **"Under 400 ms or it feels broken"** overstates it. The figure is usually traced to a 1982 IBM report on response time and productivity, but I could not confirm that the report states a 400 ms cutoff. Treat it as a target for *feedback*, not proof the work has finished.
- **Optimistic updates** suit likes, toggles and reorders. Do not use them for payments, bookings or deletes, where showing success too early misleads.
- **Rubber-banding** is already built into scrolling on Apple platforms. Add it only to custom drag surfaces, never by replacing native page scroll.
- **"Cut the menu"** helps only if the removed items are rarely used. Hiding a needed action costs more time than reading a longer list.
- **A large "Got it" button** is right for a notice. Do not make the option that benefits the business big and the way out tiny.
- **Masked reveals and blur** are decoration. Do not delay the page's main content behind them, and check blur on a slow phone.
- **Reduced motion** is never mentioned. Handle it every time.

## 4. Verification checklist

- [ ] Every async action shows feedback well within 400 ms with the network throttled
- [ ] A forced server error restores the old state and tells the user
- [ ] Double-clicking the like button sends one request and the count stays right
- [ ] Arrow keys in menus move the highlight with no animation
- [ ] Dragging past a limit slows down, and releasing returns to the limit
- [ ] The expanded card closes back to its origin, and focus returns to it
- [ ] The dialog closes with Esc and the page behind cannot be clicked
- [ ] With reduced motion on, every state change still works

## 5. Gaps and unclear items

- **The tenth tip is withheld.** The Reel's list numbers "Frequency of use" as 7 (on screen at 00:31), later replaces it with "Fitts law" as 7, and ends with "10) Comment tips for #10". So ten tips are shown, and the gated one would be an eleventh. Its content is unknown.
- The demo clips carry labels 11 to 20, which suggests they come from a longer set. Clips 1 to 10 are not shown.
- No durations, easing or code are given; 400 ms is the only number.
- The code was run in headless Edge, except the `morph()` animation itself, which was checked only for its end state.
- No frames were unreadable. The transcript misheard "hard" as "heart" in tips 3 and 4.

## 6. Timestamped notes

Summarized, not transcribed.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Let people feel that a save worked | Two Save buttons, clip label 11 |
| 00:05 | Grow the element so the eye keeps track of it | "Project brief" card, label 12 |
| 00:09 | A blur hides the swap between icons | Copy and check icons, label 13 |
| 00:15 | Resistance feels better than a hard stop | Phone list pulled down, label 14 |
| 00:20 | A wipe makes a stronger entrance than a fade | "New summer flavours" card, label 15 |
| 00:24 | Dim what is not the subject | "Rename project" dialog, label 16 |
| 00:29 | Often-used actions should animate less | Command menu with arrow keys, label 17 |
| 00:33 | Large and close beats small and far | "Welcome back" card, label 18 |
| 00:38 | Each extra option slows a decision | Eight versus three menu items, label 19 |
| 00:43 | Respond in under 400 ms | Like count 128 to 129, label 20 |
| 00:48 | Asks viewers to save and to comment for #10 | Final list of nine named tips |
