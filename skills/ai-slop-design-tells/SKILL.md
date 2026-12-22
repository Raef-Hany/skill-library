---
name: ai-slop-design-tells
description: Finds and fixes 20 visual and copy habits that make a web page look AI-generated - arrow buttons, interpuncts, eyebrow labels, cream backgrounds, one italic headline word, sparkle icons, cards everywhere, numbered sections, pulsing dots, hero glows, Instrument Serif, left borders, three icon cards, pills, invented stats, staccato copy, scroll fades and dithering - with replacements, a ready prompt and an in-browser audit script. Use when the user says "AI slop", "does this look AI-generated", "unslop this page", "remove AI tells", "make it look less generic", "it looks like every other Claude site" or "review this landing page for AI patterns".
model: sonnet
---

# AI slop design tells

Source: https://www.instagram.com/reel/Dg_klyMI7AY/ (jonahwest.ai, posted 2026-12-16, 25 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

Related: `../fix-ai-slop-ui-component-kits/SKILL.md` covers replacement components. `../design-polish-checklist/SKILL.md` covers finishing details (alignment, focus rings, svh); run that one last.

## 1. Objective and when to apply

Spot 20 defaults that image and code models reach for, then remove the ones that carry no meaning. The caption's key point: no single item is bad, the pile-up is the problem [Reel]. Apply to landing pages and marketing sites. Do not strip a pattern that belongs to the brand or does a real job [Added].

## 2. Playbook

### The 20 tells

Tell and on-screen note are [Reel]. "Keep only if" and "Otherwise" are [Added]; the Reel gives no fixes.

| # | Time | Tell | On-screen note | Keep only if | Otherwise |
|---|---|---|---|---|---|
| 1 | 00:00 | Arrows on every button | Claude uses →, GPT uses ↗ | It leaves the site or goes to a next step | Plain label |
| 2 | 00:02 | Little dots between words | "They're called interpuncts" | Compact metadata in a dense UI | Commas, a list or separate lines |
| 3 | 00:03 | Overused eyebrows | On 93% of AI pages | It names a category the heading does not | Delete it |
| 4 | 00:04 | Cream backgrounds | Often `#F4F1EA` | It is a brand colour | A neutral or brand-tinted surface |
| 5 | 00:05 | One italic word in the headline | On half of AI sites | The word needs real emphasis | One style for the whole headline |
| 6 | 00:07 | Sparkle icons | On non-AI buttons too | The control really runs AI | An icon for the action, or none |
| 7 | 00:08 | Everything in a card | Gemini's favourite | Each item is a separate, clickable object | Spacing, headings, rules |
| 8 | 00:09 | The word "quiet" | Claude loves it | It is about sound | Say what the product does |
| 9 | 00:10 | Numbered sections | On 17% of AI pages | Order matters | Unnumbered headings |
| 10 | 00:11 | Pulsing green dots | Every page is "live" | It shows live status from real data | Remove it, or static text |
| 11 | 00:12 | Blurry glows behind the hero | Light with no source | Never needed | Real product image or a flat surface |
| 12 | 00:14 | Instrument Serif | AI's go-to serif | It is the brand typeface | The project's own font |
| 13 | 00:15 | Coloured left borders | Claude's callout look | Real warnings in docs | Indent, heading or background |
| 14 | 00:16 | Three icon cards in a row | The most common tell | There are three equal, short facts | Screenshots, a table, uneven sections |
| 15 | 00:17 | Pills above the headline | Says "New" or "v2.4" | It links to a current announcement | Delete it |
| 16 | 00:19 | The word "real" | Every model | It contrasts with something fake | Name the concrete thing |
| 17 | 00:20 | Made-up stats | Never measured | You can cite the source | Remove. Never invent a replacement |
| 18 | 00:21 | Two-word sentences | GPT's favourite | A single deliberate line | Full sentences with a subject and detail |
| 19 | 00:22 | Sections fading on scroll | Slide up, fade in, repeat | The motion explains something | Render content immediately |
| 20 | 00:23 | Dithering | Dots only | It is the art direction | The original image |

### Steps [Added]

1. Find the brand rules: tokens, fonts, logo, any style guide. Items the brand specifies are exempt. List them.
2. Take screenshots at 375 and 1440 px. Run the audit script below in the page.
3. Mark each of the 20 as absent, justified (say why) or unjustified. Judge 6, 7, 11, 14, 17 and 20 by eye.
4. Fix number 17 first. An invented statistic is a false claim, not a style issue. Ask the user for a source or delete it.
5. Then delete before you replace: eyebrows, pills, glows, dots, arrows and sparkles usually need nothing in their place.
6. Rewrite copy (8, 16, 18) with facts from the product. If facts are missing, ask. Do not fill the gap.
7. Change layout (7, 14, 9) last. Let the content decide: a comparison becomes a table, a process a sequence, a feature a screenshot.
8. Do not swap one fashionable default for another, such as cream for purple gradients or one trendy font for the next.
9. Rerun the script and report the table with before and after counts.

### Prompt [Added]

```text
Review this page for generic AI design habits. Keep the brand's own fonts, colours and
components, and keep all true content.

Remove each of these unless it does a job you can name: arrows or sparkles on buttons,
dots between words, small caps labels and pills above headings, a cream background,
one italic word in a headline, a card around every block, 01/02/03 numbering, pulsing
status dots, blurred glows, coloured left borders, a row of three icon cards, fade-in
on scroll, dithered images.

Copy: replace vague words such as "quiet" and "real" and strings of two-word sentences
with specific statements. List every number and testimonial with its source. If there is
no source, remove it and tell me. Never invent a replacement.

Report each item as absent, kept (with the reason) or removed (with the file).
```

### Audit script [Added]

Run in the page, then inspect `slop`. Each value is a count or a list to review, not a verdict.

```js
const all = [...document.querySelectorAll('body, body *')].filter(e => e.getClientRects().length);
const css = e => getComputedStyle(e);
const ownText = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('').trim();
const copy = document.body.innerText;
const rgb = c => (c.match(/[\d.]+/g) ?? []).map(Number);
const isCream = c => {
  const [r, g, b, a = 1] = rgb(c);
  return a > 0.5 && r > 225 && r >= g && g > b && r - b >= 6 && r - b <= 40;
};
const buttons = all.filter(e => e.matches('button, a[role=button], [class*=btn], [class*=button]'));
const headings = all.filter(e => e.matches('h1, h2, h3'));
const slop = {
  arrowButtons: buttons.filter(b => /[→↗➔⟶›]/.test(b.innerText)),                 // 1 text arrows only
  interpuncts: (copy.match(/\s[·•]\s/g) ?? []).length,                               // 2
  labelsAboveHeadings: headings.map(h => h.previousElementSibling).filter(p =>       // 3 and 15
    p && !p.matches('h1, h2, h3') && p.innerText?.trim() && p.innerText.trim().length < 40 && parseFloat(css(p).fontSize) <= 16),
  creamSurfaces: all.filter(e => isCream(css(e).backgroundColor)),                   // 4
  italicInHeading: headings.flatMap(h => [...h.querySelectorAll('*')]).filter(e =>   // 5
    css(e).fontStyle === 'italic' && css(e.parentElement).fontStyle !== 'italic'),
  numbered: all.filter(e => /^0\d[.)]?$/.test(ownText(e))),                          // 9
  endlessMotion: all.filter(e => css(e).animationIterationCount.includes('infinite') && css(e).animationName !== 'none'), // 10
  bigBlurs: all.filter(e => parseFloat(css(e).filter.match(/blur\(([\d.]+)/)?.[1] ?? 0) >= 24),                           // 11
  instrumentSerif: all.filter(e => ownText(e) && /instrument serif/i.test(css(e).fontFamily.split(',')[0])),              // 12
  leftBorders: all.filter(e => parseFloat(css(e).borderLeftWidth) >= 2 && !parseFloat(css(e).borderRightWidth)),          // 13
  wordQuietOrReal: copy.match(/\b(quiet(ly)?|real)\b/gi) ?? [],                      // 8 and 16
  numbersToSource: copy.match(/\b\d[\d.,]*\s?(%|\+|x\b|[MBK]\+?)/g) ?? [],           // 17
  twoWordSentences: copy.match(/(?<=^|[.!?]\s+)[A-Z][\w'’]*\s[\w'’]+[.!?](?=\s|$)/gm) ?? [], // 18
  hiddenUntilScroll: all.filter(e => css(e).opacity === '0' && e.innerText?.trim()), // 19 run before scrolling
};
```

## 3. Tool breakdown

The Reel recommends no tool. It names Claude, GPT and Gemini only as the source of certain habits.

**Claims to qualify:**

- **The percentages (93%, "half", 17%) have no source** on screen or in the caption, and a web search did not find one. Do not quote them.
- **Which model likes what** is the creator's impression. Defaults change with every model version.
- **"AI slop" is not proof of AI.** People used every one of these patterns first. Do not accuse an author on this basis.
- **"The most common tell"** is on the three icon cards, while eyebrows carry the 93% label. The Reel does not reconcile the two.
- **Instrument Serif, cream and dithering** are legitimate choices. The problem is choosing them by default.
- **Fading on scroll** also has practical costs: blank areas if the script fails, and motion that must respect `prefers-reduced-motion`.

## 4. Verification checklist

- [ ] Every number and quote on the page has a source the user confirmed
- [ ] Each remaining tell has a written reason
- [ ] No "live" indicator is hard-coded
- [ ] All content is visible with JavaScript off and before scrolling
- [ ] Headings still make sense after eyebrows and numbers are gone
- [ ] Brand fonts and colours are unchanged
- [ ] Before and after screenshots at 375 and 1440 px were compared, and the page is not merely emptier

## 5. Gaps and unclear items

- The Reel lists problems only. It shows no fixed version of any example.
- The audit script was tested in headless Edge on one page with the tells and one without. It cannot see SVG arrows or sparkles, card overuse, dithering, or glows made with gradients.
- The audio transcript misheard items 5, 12 and 20; the on-screen list was used.
- No list item was unreadable. Small body text inside the example cards at 00:08 is too compressed to matter and was not transcribed.

## 6. Timestamped notes

Summarized, not transcribed. A numbered list fills in while one example card is shown per item.

| Time | Item | Example shown |
|---|---|---|
| 00:00 | Arrows | Two hero buttons, both with arrows |
| 00:02 | Interpuncts | Platform list separated by dots |
| 00:03 | Eyebrows | "THE GAP" above a headline |
| 00:04 | Cream | Coffee brand hero |
| 00:05 | Italic word | Headline with its last word turned italic and lime |
| 00:07 | Sparkles | "Start for free" with a sparkle icon |
| 00:08 | Cards | Dark developer-tool feature grid |
| 00:09 | "Quiet" | Serif headline using the word |
| 00:10 | Numbering | 01 and 02 on process cards |
| 00:11 | Green dot | Status pill reading "nominal" |
| 00:12 | Glow | Green haze appearing behind a hero |
| 00:14 | Instrument Serif | Several headlines in the same face |
| 00:15 | Left border | Quote with a thin red bar |
| 00:16 | Three cards | Three icon features side by side |
| 00:17 | Pill | "v2.4" badge appearing above a headline |
| 00:19 | "Real" | Word underlined in a headline |
| 00:20 | Stats | An uptime figure and a monthly volume |
| 00:21 | Two-word sentences | A headline made of two of them |
| 00:22 | Scroll fade | Cards sliding into view |
| 00:23 | Dithering | Dotted black, white and red image |
| 00:24 | Asks viewers to follow and add missing items | Completed list |
