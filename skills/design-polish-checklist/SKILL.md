---
name: design-polish-checklist
description: Runs a 17-point visual polish pass on a website before publishing so it does not look AI-generated or "vibe coded" - alignment, meta tags and preview image, frame rate, consistent hues, button wrapping, eased gradients, slashed zeros, group opacity, focus rings, sideways scroll, thin text, svh, tinted shadows and hanging quotes - with a ready prompt, CSS and an in-browser audit script. Use when the user says "polish my site", "it looks vibe coded", "it looks AI generated", "design prompt for Claude", "final design review", "pre-launch design check" or "fix the small details".
model: sonnet
---

# Design polish checklist

Source: https://www.instagram.com/reel/Dg2mDu4Rx75/ (charles.unemployed, posted 2026-12-12, 40 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Give a coding agent 17 specific finishing rules before a site is published [Reel]. Apply when the layout and content are settled. This is a finishing pass, not a redesign or a full accessibility audit [Added].

Related: `../claude-website-design-stack/SKILL.md` for building the site first, `../web-microinteractions/SKILL.md` for motion [Added].

## 2. Playbook

### The 17 rules

Rule and reason are [Reel], reworded from the on-screen labels. "How" is [Added].

| # | Time | Rule | Reason shown | How |
|---|---|---|---|---|
| 1 | 00:04 | Fewer alignment lines | One stray edge looks wrong | Put logo, heading, list and button on 1-2 shared left edges |
| 2 | 00:05 | Meta tags + preview image | Search and chat previews show them | Replace framework defaults; add title, description, `og:image` |
| 3 | 00:06 | 24 fps or more | Lower looks choppy | Aim for 60; see section 3 |
| 4 | 00:09 | All shades the same hue | Mixed grays are a common AI tell | Build neutrals from one hue, varying lightness |
| 5 | 00:10 | Buttons on one line | Long labels break on small phones | Shorten the label or stack the buttons, then `nowrap` |
| 6 | 00:12 | Eased gradients | Straight fades leave a hard line | Use multi-stop easing (CSS below) |
| 7 | 00:14 | Slashed zeros in code | 0 and O get confused | `font-variant-numeric: slashed-zero` for codes and IDs |
| 8 | 00:15 | Fade overlaps as a group | Separate fades reveal overlaps | Put `opacity` on the parent, not each child |
| 9 | 00:18 | Highlights stick out | Otherwise the active row shifts sideways | Pad the highlight outward so its text stays aligned |
| 10 | 00:19 | Use my design system | Keep the meaning, change the shade | Map success and error colours to the project's palette |
| 11 | 00:21 | Keep the focus ring | Keyboard users lose their place | Style `:focus-visible`; never only `outline: none` |
| 12 | 00:22 | Nothing scrolls sideways | The page wiggles on phones | Wrap long URLs, constrain media |
| 13 | 00:24 | No thin small text | Thin strokes vanish at small sizes | Weight 400 or more below about 18px |
| 14 | 00:26 | Urgency in words | Not everyone sees red | "Past due" plus an icon, not just red text |
| 15 | 00:28 | Full screens in svh | Hiding the address bar moves nothing | `100svh` instead of `100dvh` or `100vh` |
| 16 | 00:31 | Tint shadows on colour | Gray shadows look dirty | Use a darker version of the background's hue |
| 17 | 00:32 | Hang the quote marks | Every line starts on one edge | Pull the opening quote into the margin |

### Steps [Added]

1. Find the project's tokens, fonts and components first. Rule 10 overrides any new value you would invent.
2. Capture screenshots at 375, 768 and 1440 px wide.
3. Run the audit script below in the page at 375 px and fix what it returns.
4. Review rules 1, 4, 6, 8-10, 14, 16 and 17 by eye from the screenshots.
5. Make the smallest edits, preferably in shared tokens or components rather than per page.
6. Retake the screenshots and report rule, file changed and before/after. Mark rules that do not apply as "n/a".

### Prompt [Added]

The creator offers the original prompt by DM. This is a rewrite covering the same 17 points, not their text.

```text
Do a finishing pass on this site. Do not redesign it or change its content structure.
Reuse the existing design tokens and components, and tell me if one is missing.

Layout: align content to as few left edges as possible. Let highlighted rows extend past
their text so the text does not move. Hang opening quote marks outside the text edge.
No horizontal page scroll at 320px or wider.
Colour: derive all neutrals from one hue. Tint shadows to match the surface below them.
Ease gradient fades. Fade overlapping elements as one group.
Type: no weight below 400 on small text. Use slashed zeros in codes. Button labels stay
on one line; shorten or stack them if they do not fit.
Accessibility: keep a visible focus ring. State urgency in words, never by colour alone.
Technical: use svh for full-height sections. Set a real title, description and social
preview image on every page. Keep animations smooth, targeting 60 fps.

Check at 375, 768 and 1440px. Report each rule as pass, fixed (with file) or not applicable.
```

### CSS [Added]

```css
:root { /* 4: one hue, only lightness and slight chroma vary */
  --h: 255;
  --gray-1: oklch(98% .005 var(--h)); --gray-5: oklch(60% .015 var(--h)); --gray-9: oklch(22% .02 var(--h));
}
.btn { white-space: nowrap; }                                   /* 5 */
.scrim { /* 6: solid colour, eased mask */
  background: #000;
  mask-image: linear-gradient(to bottom, rgb(0 0 0 / 1) 0%, rgb(0 0 0 / .738) 19%, rgb(0 0 0 / .541) 34%,
    rgb(0 0 0 / .382) 47%, rgb(0 0 0 / .278) 56.5%, rgb(0 0 0 / .194) 65%, rgb(0 0 0 / .126) 73%,
    rgb(0 0 0 / .075) 80.2%, rgb(0 0 0 / .042) 86.1%, rgb(0 0 0 / .021) 91%, rgb(0 0 0 / .008) 95.2%, rgb(0 0 0 / 0) 100%);
}
code, .code { font-variant-numeric: slashed-zero; }             /* 7: only if the font has the feature */
.avatars.is-faded { opacity: .5; }                              /* 8: parent, not each avatar */
.nav-item { margin-inline: -12px; padding-inline: 12px; }       /* 9: parent needs 12px of room */
:focus-visible { outline: 2px solid var(--focus, currentColor); outline-offset: 2px; } /* 11 */
.prose { overflow-wrap: anywhere; }                             /* 12 */
img, video { max-width: 100%; height: auto; }                   /* 12 */
.hero { min-height: 100vh; min-height: 100svh; }                /* 15: vh is the fallback */
.on-color { box-shadow: 0 12px 24px oklch(from var(--surface) calc(l - .25) c h / .4); } /* 16 */
blockquote { hanging-punctuation: first; }                      /* 17: Safari only, partial */
@supports not (hanging-punctuation: first) { blockquote { text-indent: -.45em; } } /* tune per font */
```

```html
<title>Page name - Site name</title>
<meta name="description" content="One specific sentence about this page.">
<meta property="og:title" content="Page name">
<meta property="og:description" content="Same promise, short.">
<meta property="og:image" content="https://example.com/og/page.png"> <!-- absolute URL, 1200x630 -->
<meta name="twitter:card" content="summary_large_image">
```

### Audit script for rules 5, 12 and 13 [Added]

Run in the page, then inspect `audit`.

```js
const vw = document.documentElement.clientWidth;
const boxes = [...document.querySelectorAll('body *')]
  .map(el => ({ el, r: el.getBoundingClientRect() }))
  .filter(({ r }) => r.width && r.height);
const audit = {
  pageScrollsSideways: document.documentElement.scrollWidth > vw,
  tooWide: boxes.filter(({ r }) => r.right > vw + 1).map(({ el }) => el),
  wrappedButtons: [...document.querySelectorAll('button, a[role=button], .btn')].filter(b => {
    const range = document.createRange();
    range.selectNodeContents(b);
    const tops = [...range.getClientRects()].filter(r => r.width).map(r => r.top);
    return tops.length && Math.max(...tops) - Math.min(...tops) > parseFloat(getComputedStyle(b).fontSize) / 2;
  }),
  thinSmallText: boxes.map(({ el }) => el).filter(el => {
    const s = getComputedStyle(el);
    return el.innerText?.trim() && +s.fontWeight < 400 && parseFloat(s.fontSize) < 18;
  }),
};
```

An element listed in `tooWide` is fine if it sits inside its own scrolling container. Fix the element that overflows; do not hide it with `overflow-x: hidden` on `body`.

## 3. Tool breakdown

The Reel uses Claude as the coding agent and mentions the creator's own "polish skill", available only by commenting. Its contents were not shown, so nothing here is verified against it.

**Advice to qualify:**

- **24 fps is a low bar.** The Reel's own example compares 10 with 60 fps. Interface motion should target the display's refresh rate, usually 60 Hz.
- **Never wrapping button text** can cause clipping with translations or 200% zoom. Shorten or stack first; allow wrapping if text would otherwise be cut off.
- **`svh`** leaves a strip below the section once the address bar hides. That is expected. `dvh` resizes while scrolling, which is the jump the Reel shows.
- **`hanging-punctuation`** has only partial support in Safari and none in Chrome or Firefox, so the `text-indent` fallback does most of the work.
- **Slashed zero** depends on the font. Many monospaced fonts already have one.
- **"Make no mistakes"** (said near the end as a joke) does nothing useful. Checks and screenshots do.

## 4. Verification checklist

- [ ] `audit.pageScrollsSideways` is false at 320, 375 and 768 px
- [ ] `audit.wrappedButtons` and `audit.thinSmallText` are empty or each exception is explained
- [ ] Tabbing through the page always shows where focus is
- [ ] Every status still makes sense in grayscale
- [ ] No page has a framework default title, and the preview image URL loads
- [ ] Success and error colours come from the project's tokens
- [ ] A performance recording of the main animation stays near 60 fps
- [ ] Before and after screenshots show no unintended layout change

## 5. Gaps and unclear items

- The Reel gives rules, not code or thresholds, apart from 24 fps and `svh`. Sizes, weights and CSS here are [Added].
- The full prompt and polish skill are gated behind a comment, so they are not included.
- The audio transcript misheard rule 1 as "viewer" alignment lines. The screen says "Fewer".
- [unclear at 00:23] The example link in the phone mock-up is cut off. It is only demo content.
- The audit script was run in headless Edge; the CSS was not.

## 6. Timestamped notes

Summarized, not transcribed. Each rule has a before/after card.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Asks Claude for a site that does not look vibe coded | Title and an empty list of 17 |
| 00:04 | Alignment lines | App card, six guide lines reduced to two |
| 00:05 | Meta tags and preview | "Create Next App" result versus a real hotel listing |
| 00:06 | Frame rate | Menu at 10 fps versus 60 fps |
| 00:09 | One hue for shades | Blue-gray text and button on a tan background |
| 00:10 | Button text | "Start free trial" wrapping on a phone |
| 00:12 | Eased gradient | Header fade over a landscape |
| 00:14 | Slashed zeros | Access code with 0 and O |
| 00:15 | Group fade | Overlapping avatars |
| 00:18 | Highlight overhang | Sidebar with Inbox active |
| 00:19 | Design system | Payment sent and card declined, recoloured |
| 00:21 | Focus ring | Form fields with a Tab key |
| 00:22 | Sideways scroll | Long URL on a phone |
| 00:24 | Thin fonts | "Free shipping", Thin versus Regular |
| 00:26 | Urgency | "Due Aug 9" in red versus "Past due" with an icon |
| 00:28 | svh | `100dvh` versus `100svh` as the address bar hides |
| 00:31 | Tinted shadow | White card on orange |
| 00:32 | Hanging quotes | Large quotation aligned to one edge |
| 00:37 | Asks for a comment to receive the skill | No new rule |
