---
name: website-skills-designer-animator-library
description: Organizes website-building skills for Claude into three jobs - designer (type, colour, self-review), animator (scroll text, parallax, 3D) and library (ready-made animated components such as ThreeUI) - and gives an order for using them from a reference site, with tested scroll-animation CSS and licence checks. Use when the user says "which skills do I need for a website", "make it not look like AI slop", "purple gradient site", "scroll animation", "parallax", "words appear on scroll", "3D hero", "ThreeUI", "Details.so" or "premium looking website".
model: sonnet
---

# Website skills: designer, animator, library

Source: https://www.instagram.com/reel/DgsdT4dtrJt/ (joanna.stoffregen, posted 2026-12-08, 58 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Give Claude design rules, motion rules and ready-made parts before it builds a marketing site. Apply to landing pages, portfolios and brand sites. Skip the animator and library for dashboards, forms and other work tools [Added].

**The Reel is thin.** It is titled "9 Claude skills" but never names one of them; the list is sent to people who comment. What it does give is the three-part structure, two sites, and a tip about references. The skill choices below are [Added] and are not the creator's nine.

## 2. Playbook

### The structure [Reel]

| Time | Kind | What it is for |
|---|---|---|
| 00:11 | Designer | Fonts and colours that fit the brand; checks its own page on desktop and phone |
| 00:24 | Animator | Words that appear on scroll, parallax, real-time 3D that follows the mouse |
| 00:38 | Library | Pick a finished animation and let Claude add it; `threeui.com` on screen |
| 00:47 | Before you start | Show Claude a site you love; `details.so` on screen |

### Step 1 - Start from a reference

1. Ask the user for 1-3 sites or screenshots they like **[Reel]**.
2. Write down what to borrow: type contrast, spacing, colour, image style, pace of motion **[Added]**.
3. Do not copy another site's text, images, logo, code or exact layout **[Added]**.

Details.so is a paid reference library with an MCP server. Command from its site **[Added]**:

```bash
claude mcp add details --scope user --transport http https://api.details.so/mcp
```

Sign in through `/mcp`. It needs a paid plan, from $9 a month when checked on 2026-12-22. Free screenshots work too.

### Step 2 - Name the generic look to avoid

The Reel's made-up "AI slop" pages share these traits, read from the frames **[Reel]**:

- Dark purple or blue gradient with a centred headline and two pill buttons
- Vague lines about building faster and scaling
- Rows of three identical cards with emoji icons
- A row of grey company names, "Loved by 10,000+ teams", short generic quotes
- The same sections in the same order on every site

Tell Claude to avoid these, and to use only true claims. Invented logos, quotes and customer counts are a legal risk, not just a style problem **[Added]**.

### Step 3 - Pick one skill per job [Added]

| Job | Option | Notes |
|---|---|---|
| Designer | `frontend-design` from `anthropics/skills` | See `../most-installed-claude-skills/SKILL.md` |
| Designer | Taste Skill or Impeccable | Install and conflicts are in `../claude-website-design-stack/SKILL.md` |
| Animator | `greensock/gsap-skills`, official GSAP skills, MIT | Teaches correct GSAP, ScrollTrigger, React cleanup. GSAP itself has its own licence |
| Animator | Emil Kowalski's skills | Better for small interface motion than scroll scenes |
| Library | ThreeUI Community, MIT | Three.js scenes and heroes. Details in section 3 |
| Library | 21st.dev | See `../claude-design-plugins/SKILL.md` |

```bash
npx skills add https://github.com/greensock/gsap-skills
```

Ask before installing, and read each skill first: it is third-party text the agent will obey. One per job is enough. More skills means more conflicting rules.

### Step 4 - Build in this order [Added]

1. Real content and one clear action for the visitor.
2. Static page: type, colour, layout. Get approval here, before any motion.
3. One main moment, such as a 3D hero **or** a scroll text section. Not all of them.
4. Small motion for the rest. See `../web-microinteractions/SKILL.md`.
5. Check at 390, 768, 1280 and 1440 px in a real browser and fix what you see.

### Step 5 - Scroll effects without a library [Added]

Two of the Reel's three effects need only CSS. Checked in Chromium on 2026-12-22. Without support, or with reduced motion on, the page shows normal static content.

```css
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    /* wrap each word in a span */
    .reveal span { animation: word-in linear both; animation-timeline: view(); animation-range: cover 10% cover 40%; }
    /* parent needs overflow: hidden, image about 120% of its height */
    .parallax img { animation: drift linear both; animation-timeline: view(); }
  }
}
@keyframes word-in { from { opacity: .2; } }
@keyframes drift { from { transform: translateY(-8%); } to { transform: translateY(8%); } }
```

`animation-timeline` must come after the `animation` shorthand, which resets it. Words on the same line light up together; add a slightly later `animation-range` per word for a reading effect.

For real-time 3D, use Three.js or a library part, and:

- load it after the main text, with a still image first
- pause it when it is off screen or the tab is hidden
- give phones and reduced-motion users the still image
- keep headings and buttons as real HTML, not drawn in the canvas

### Step 6 - Add a library part safely [Added]

1. Check that the part is free or paid, and read its licence, fonts and models included.
2. Copy only what is needed, then change colours, type and content to match the site.
3. Record the source and licence in the repo.
4. Measure page weight and speed before and after.

### Ready prompt [Added]

Written for this skill; the creator's starting prompt is not shown.

```text
Build a [page type] for [business]. Visitors should [one action].
References are in design/refs/. Tell me in 5 lines what you will borrow: type, colour, layout,
images, motion. Do not copy their text, images or exact layout.
Avoid: purple gradients, a centred hero with two pills, rows of three emoji cards, vague slogans.
Use only facts I give you. Mark anything missing as [NEEDS INPUT]; invent no reviews or numbers.
First build it with no animation and show me 390 px and 1440 px screenshots.
After I approve, add one main motion moment plus small feedback. Support reduced motion and keyboard.
```

## 3. Tool breakdown

| Tool | What it is [Added] | Watch out for |
|---|---|---|
| ThreeUI | Three.js and WebGL parts, credited in the caption to Meng To. Repo [Added]: `MengTo/threeui`, npm `@designcodeio/threeui` | Most items in the Reel's frames carry a PRO badge. Pro was $199 a year or $299 lifetime on 2026-12-22, and its MCP is Pro only |
| Details.so | Searchable examples of heroes, footers and transitions | MCP needs a paid plan and uses monthly credits. Inspiration, not permission to copy |
| Scrolltide | Source of the statue page, "Heliotrope" | A template seller. That template was not verified |
| Slider Revolution | Source of the parallax demo; its own text says WordPress slider | A plugin product, not a Claude skill |

**Claims to treat with care**

- **"Same prompt, now you get this" is not a real test.** The "after" page is `casamomo.at`, a site the caption credits to its own makers. The "before" page is made up for the video. Nothing on screen is shown being built by Claude.
- **"Claude can build websites like these"** is likewise shown with other people's sites and templates.
- **"More than 5K"** is a feeling, not a price comparison.
- **"Copy, don't rebuild"** is fine for licensed library parts only.
- **"It checks its own page"** depends on browser access. A design skill alone cannot see the page.
- **More motion is not better.** Heavy scroll and 3D effects can hurt speed, accessibility and sales pages.

## 4. Verification checklist

- [ ] The user approved the references, the static design and each install
- [ ] None of the generic traits from step 2 remain
- [ ] Every claim, logo and quote is real
- [ ] One main motion moment, not several
- [ ] The page reads fully with JavaScript, WebGL or motion switched off
- [ ] Reduced-motion mode was tested
- [ ] 3D loads after the main text and pauses off screen
- [ ] Licences of copied parts, fonts, images and models are recorded
- [ ] Checked at phone and desktop sizes, with no sideways scroll

## 5. Gaps and unclear items

- The nine skills, the creator's list of inspiration sites and the starting prompt are **not shown**.
- [unclear at 00:04-00:06] Small body text and quotes on the four made-up sites. The large lines are readable.
- [unclear at 00:40-00:46] Tags and some sidebar names in the ThreeUI catalogue.
- No code, install command or build process appears.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Claude can make sites like these | Four sites: patch, ASO Runway, era.world, Heliotrope |
| 00:03 | Without skills you get this | Four made-up sites and an "AI slop" bin |
| 00:05 | Ten years of building products | To-do list being ticked |
| 00:10 | Three kinds of skills | Designer, animator, library |
| 00:12 | First kind makes Claude a designer | `premotio.com`, `agrumeafarm.it` |
| 00:15 | Same request, different result | Made-up `lumina-ai.com`, then `casamomo.at` |
| 00:18 | Fits the brand and checks itself | "Desktop, Phone" ticks |
| 00:24 | Second kind is an animator | `era.world` |
| 00:28 | Scroll text, parallax, statue that follows the mouse | `santalarch.com`, `sliderrevolution.com`, Heliotrope |
| 00:33 | Makes a site feel expensive | `100yearsmonet.com`, Agrumea Farm, "$5,000+" |
| 00:38 | Third kind is a ready-made library | `threeui.com` catalogue |
| 00:46 | Show Claude a site you love first | `details.so` |
| 00:52 | Comment to get the nine skills | Search box typing WEBSITE |
