---
name: ux-animation-19-terms
description: Applies 19 UX and animation terms to an interface, with full detail on the ones the 20-principles skill does not cover - origin awareness, staggering, rubber banding, Von Restorff effect, interruptible motion and the peak-end rule - including CSS and JavaScript. Use when the user says "menu should grow from the button", "stagger the list", "rubber band scroll", "overscroll bounce", "make one option stand out", "highlight a pricing plan", "cancel mid-animation", "success screen", "confetti" or "peak-end rule".
model: sonnet
---

# 19 UX and animation terms

Source: https://www.instagram.com/reel/Df7ehKURrLy/ (bendoescareer, posted 2026-11-19, 21 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Use shared names for interface behaviour so a request like "make it origin-aware" leads to a specific change. Apply when polishing menus, lists, pricing pages and finish screens.

Thirteen of the 19 terms are already covered in `../ux-animation-20-principles/SKILL.md`, with durations, easing and hit-area rules. This file details the six that are not, and lists the rest briefly. The Reel shows before/after demos but no code.

## 2. Playbook

### Step 1 - Check frequency first

The Reel's rule for number 18 is to skip the animation if people do the action about 50 times a day **[Reel]**. Its demo is archiving mail with the E key: the row simply disappears. Apply this before adding anything below.

### Step 2 - The six new terms

| # | Term | Rule and demo [Reel] | Use it for [Added] |
|---|---|---|---|
| 2 | Origin awareness | Things grow from what was tapped, not from their own centre; a "+" menu in a chat box | Menus, popovers, tooltips. Keep modals centred, since they belong to the whole page |
| 3 | Staggering | Items arrive one after another; five notifications | First load of a short list. Not for every filter, sort or scroll |
| 5 | Rubber banding | Pull past the end, it stretches, then springs back; photo library | Custom drawers, sheets and carousels |
| 13 | Von Restorff effect | The different one gets noticed; one plan of three is highlighted | One main action or plan per screen |
| 15 | Interruptible motion | A tap mid-animation reverses it; a share sheet | Anything that opens, closes or drags |
| 19 | Peak-end rule | People remember the best moment and the ending; confetti when a deploy is ready | Finish screens of rare, meaningful tasks |

**2. Origin awareness [Added]**

```js
// Call after the menu is in the page but before it animates in, while it is unscaled.
function setOrigin(trigger, menu) {
  const t = trigger.getBoundingClientRect(), m = menu.getBoundingClientRect();
  menu.style.transformOrigin =
    `${t.left + t.width / 2 - m.left}px ${t.top + t.height / 2 - m.top}px`;
}
```

Component libraries often provide this. Radix sets `--radix-popover-content-transform-origin` (and similar names per component); Base UI sets `--transform-origin`. Use those in `transform-origin` instead of the function.

**3. Staggering [Added]**

```css
/* set --i to 0, 1, 2... on each child */
.stagger > * {
  animation: rise 250ms cubic-bezier(.23, 1, .32, 1) both;
  animation-delay: calc(min(var(--i), 6) * 40ms);  /* later items never wait longer than 240ms */
}
@keyframes rise { from { opacity: 0; transform: translateY(8px); } }
@media (prefers-reduced-motion: reduce) { .stagger > * { animation: none; } }
```

Items must be usable at once. Do not make people wait for the last one.

**5. Rubber banding [Added]**

Native scrolling on iOS and macOS already does this, so do not rebuild it for normal pages. For a custom draggable element:

```js
// over = pixels dragged past the edge, size = element height or width
const rubber = (over, size, k = 0.55) =>
  Math.sign(over) * (1 - 1 / (Math.abs(over) * k / size + 1)) * size;
```

With `size` 800, dragging 50, 200 and 1,000 px past the edge moves the element about 27, 97 and 326 px. The 0.55 constant is a widely shared approximation of iOS, not an official value. On release, animate back to 0 with a spring or a 200-300 ms ease-out.

**13. Von Restorff effect [Added]**

1. Choose one item. If two things stand out, neither does.
2. Change more than colour: add a label, size or border, so it works for colour-blind people.
3. Keep the other options readable. The Reel's demo dims them; do not go below WCAG contrast.
4. A label such as "Most popular" must be true. Do not use emphasis to hide the cheaper plan or the cancel button.

**15. Interruptible motion [Added]**

- Use CSS transitions rather than `@keyframes`; a transition continues from where it is, a keyframe animation restarts.
- Never disable the control or ignore taps while something animates.
- For drag and reorder, see the `flip()` helper in `../web-microinteractions/SKILL.md`.

**19. Peak-end rule [Added]**

1. Find the last screen of the main tasks: paid, published, deployed, booked.
2. State the result plainly, then give the next step: view, share, or download the receipt.
3. Keep celebration for rare wins, under about 2 seconds, never blocking the buttons.
4. Fix the worst moment too. Errors, waiting and cancelling are also peaks. Confetti does not repair a painful form.

### Step 3 - The other 13 terms

| # | Term | Demo or number on screen [Reel] |
|---|---|---|
| 1 | Exaggeration | Wrong passcode shakes the whole lock and turns red |
| 4 | Squash and stretch | Day/Week/Month/Year pill stretches, then lands |
| 6 | Doherty threshold | Answer in under 400 ms; search results as you type |
| 7 | Anticipation | Card pulls back before flying off |
| 8 | Fitts's law | Large play button near the cursor vs a small far one |
| 9 | Slow in, slow out | Toggle that slows at both ends |
| 10 | Hick's law | Share sheet with 12 apps vs 3 |
| 11 | Follow-through | Contents settle after the phone's top "island" opens |
| 12 | Arcs | Menu item swings out rather than sliding straight |
| 14 | Timing | Keep under 300 ms; counters read 627 ms vs 160 ms |
| 16 | Secondary action | Like button heart bursts into dots |
| 17 | Solid drawing | Album cover tilts toward the cursor |
| 18 | Frequency of use | About 50 times a day: no animation |

For how to build these, open `../ux-animation-20-principles/SKILL.md`.

### Step 4 - Apply to an existing UI [Added]

1. List menus, lists, drag areas, choice screens and finish screens, with file and line.
2. For each, name the term that is missing and propose one change.
3. Remove motion from frequent and keyboard actions first. Then add at most one expressive effect per flow.
4. Report before, after and reason in a table.

## 3. Tool breakdown

The Reel shows no tools. It says a skill that teaches Claude these terms is linked in the creator's profile. The profile shows `useamoeba.com and 2 more`. The skill's name and link are not shown, and a search did not find it, so it is **not verified**. This file is not that skill.

**Advice to treat with care**

- **"50 times a day"** is a rule of thumb. The other skill quotes a stricter source: none at 100+, minimal at tens.
- **Under 300 ms** suits menus and buttons. Large sheets can take longer.
- **Straight lines are often right.** Arcs suit items that fly or fan out, not menus and panels.
- **Fewer choices** must not mean hidden choices. A 3-app share sheet needs a "More" button; the demo frames show none.
- **Anticipation and follow-through add time.** Keep them out of frequent actions.
- The Reel does not mention **reduced motion**, keyboard use or screen readers. Handle them every time.

## 4. Verification checklist

- [ ] Menus grow from their trigger, including when they flip above or to the left
- [ ] The last staggered item starts within about 250 ms, and items respond during the animation
- [ ] Normal page scrolling was left to the browser
- [ ] Only one item stands out per screen, and not by colour alone
- [ ] Dimmed options still pass contrast
- [ ] Opening and closing quickly many times causes no jump or stuck state
- [ ] Finish screens state the result and the next step without waiting for the effect
- [ ] `prefers-reduced-motion` was tested
- [ ] Frequent and keyboard actions have no animation

## 5. Gaps and unclear items

- No unreadable text. The caption defines all 19 terms.
- The demos are moving clips seen as still frames, so exact curves, delays and distances are unknown.
- The 627 and 160 ms counters were read from one frame and may still have been running.

## 6. Timestamped notes

Summary in my own words. The speaker reads the terms aloud while a timer runs.

| Time | Terms | Key frame |
|---|---|---|
| 00:00 | 1 | Passcode screen |
| 00:01 | 2 | Chat box menu, centre vs button |
| 00:02 | 3 | Notification stack |
| 00:03 | 4 | Step counter with period switch |
| 00:05 | 5-6 | Photo library; "trips" search |
| 00:07 | 7-8 | Yosemite card; play button |
| 00:08 | 9-10 | Toggle; share sheet |
| 00:10 | 11-12 | Phone island; fan-out menu |
| 00:12 | 13-14 | Three plans; account menu with ms counters |
| 00:14 | 15-16 | Share sheet reversed; like button |
| 00:16 | 17-18 | Album cover; mail archive with E |
| 00:18 | 19 | Deploy card with confetti; timer stops at 18.73 |
| 00:19 | - | Points to a skill in the profile |
