---
name: human-writing-skill-from-wikipedia
description: Builds a reusable Claude skill that removes common AI-writing tells from captions, posts and emails, using Wikipedia's "Signs of AI writing" page as the source and skill-creator to package it. Includes a rewritten prompt, a ready SKILL.md draft and a test plan. Use when the user says "make this sound human", "stop writing like AI", "remove the AI tone", "humanize my captions", "human-writing skill", "signs of AI writing", "my emails sound like ChatGPT" or asks for the same in Arabic.
model: sonnet
---

# Build a human-writing skill from Wikipedia's AI-writing signs

Source: https://www.instagram.com/reel/Dg24tDuxnds/ (aiwithmagdy, posted 2026-12-12, 39 s, Egyptian Arabic)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Telling Claude "make this look human" gives weak results because it names no concrete fault. Instead, turn a documented list of AI-writing signs into a skill that loads whenever Claude writes a caption, post or email. **[Reel]**

Apply when the user writes often and keeps removing the same phrases by hand. For one short text, paste the rules from step 4 into the chat instead. **[Added]**

Do not use it to hide AI use where disclosure is required (coursework, journals, some employers and clients). **[Added]**

## 2. Playbook

### Step 1. Collect the signs

1. Open Claude and ask it to go to Wikipedia, get the page "Signs of AI writing", and write out every sign in it. **[Reel]** (the on-screen prompt is one Arabic sentence; this is its meaning in English)
2. Use this fuller prompt. **[Added]**

   ```text
   Read https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing to the end.
   The page is long. If your fetch tool stops partway, continue from the offset it gives you
   until nothing is left, and tell me which sections you could not read.
   Return a table: sign, short example in your own words, what to write instead,
   and whether it applies to captions, posts and emails or only to Wikipedia editing.
   Keep the page's sections on ineffective and historical indicators separate.
   ```

3. Check that the answer covers the sections near the end, "Ineffective indicators" and "Historical indicators". If they are missing, the page was only partly read. **[Added]**

### Step 2. Filter the list **[Added]**

- Keep writing signs: stock vocabulary, "not X but Y", forced threes, vague attributions, inflated importance, bold everywhere, emoji in headings, leftover chatbot phrases.
- Drop signs that only concern Wikipedia: wikitext markup, citation templates, edit summaries, draft submissions.
- Do not turn weak signs into bans. The page itself says clean grammar, formal wording and transition words alone prove little.

### Step 3. Package it as a skill

1. In the same chat, run `/skill-creator` and ask it to make a skill from everything found. **[Reel]**
2. If `/skill-creator` does not exist, install Anthropic's skill-creator or create the file from step 4 by hand. In Claude Code, plugin skills are called as `/plugin-name:skill-name`, so the command may be longer than the one shown. **[Added]**
3. In Claude Code, save to `~/.claude/skills/human-writing/SKILL.md` (all projects on this machine) or `.claude/skills/human-writing/SKILL.md` (this repository). **[Added]**

### Step 4. SKILL.md draft

The Reel shows a file `human-writing / SKILL.md` with `name: human-writing`, a one-line description (use it for every caption, post or email), and three bans: stock words, the "not X, it's Y" frame, and triads plus "hope this is useful". **[Reel]** The version below is a fuller rewrite. **[Added]**

```markdown
---
name: human-writing
description: Writing rules for any caption, post, email, reply or announcement the user will publish or send. Use whenever the user asks to write, rewrite, shorten or polish such a text, in English or Arabic, even if they do not mention tone. Triggers include "write a caption", "draft an email", "launch post", "اكتب كابشن", "اكتب بوست", "اكتب ايميل".
---

# Human writing

## Before writing
- Find the one thing the reader must know or do. Put it first.
- List the real facts available: names, numbers, dates, prices. If the text needs a fact
  you do not have, ask or leave a visible [placeholder]. Never invent one.
- If voice samples exist in samples.md, match their sentence length and vocabulary.

## Avoid
- "It's not X, it's Y" and its variants, unless a real misconception is being corrected.
- Groups of three by habit. Use as many items as there are.
- Stock words and hype that would fit any product.
- Claims of importance with no evidence; "experts say" with no name.
- Openers such as "let's dive in" and closers such as "hope this is useful".
- Bold on ordinary phrases, emoji in headings, a list where one sentence is enough.
- In Arabic, the literal translation of any pattern above.

## Do
- Use plain verbs: is, has, does.
- Prefer one specific detail to two adjectives.
- Stop when the point is made. No summary line.

## Check before replying
Reread once. Fix every hit from the Avoid list, confirm no fact changed, return only the text.
```

### Step 5. Add the user's voice **[Added]**

Removing tells does not add personality. Ask for 5-10 texts the user wrote unaided and save them as `samples.md` beside `SKILL.md`. Remove private details first.

### Step 6. Test **[Added]**

1. Start a fresh session so the build chat does not influence the result.
2. Ask for a caption, a post and an email without naming the skill. Confirm that it loaded each time.
3. Ask for something unrelated, such as a code fix. It should not load.
4. If it does not load, check that `---` is the first line, that the YAML is valid, that `/skills` lists it, and that the description uses the words the user really types.
5. Compare each text with one written without the skill. The user picks the better one; do not use an AI-detector score.

## 3. Tool breakdown

| Tool | Role | Watch out for |
|---|---|---|
| Wikipedia "Signs of AI writing" **[Reel]** | Source list. URL **[Added]**: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing | An advice page from WikiProject AI Cleanup, not an article or policy. Written for Wikipedia editors, and it changes over time |
| `/skill-creator` **[Reel]** | Turns the findings into a skill | Anthropic's skill; must be available in the app being used |
| Skill auto-loading **[Reel]** | Applies the rules without being asked | Claude decides from the description, so it is likely, not guaranteed |
| ElevenLabs | Named in the caption as the video's voice | Not part of the method |

**Flagged claims**

- **"AI score" 98% before, 3% after.** These are animated graphics. No detector is named and no test is shown, so do not promise a score. The Wikipedia page says detectors have real error rates.
- **"Claude reads the whole page."** Not automatic. The page is about 256,000 characters, and the fetch tool used to check it returned it in three parts of up to 100,000.
- **Signs are clues, not proof.** People write this way too. Do not use the list to accuse someone.
- **Some signs are dated.** The page now files em dash overuse under historical indicators.

Related: `../most-installed-claude-skills/SKILL.md` covers vetting skills before installing them.

## 4. Verification checklist

- [ ] The page was read to the end, or unread sections are listed
- [ ] Wikipedia-only signs were removed from the skill
- [ ] `SKILL.md` starts with `---` and has a valid `name` and `description`
- [ ] The description names the text types and the user's real trigger phrases
- [ ] The skill loaded in a fresh session for a caption, a post and an email
- [ ] It stayed out of an unrelated task
- [ ] No fact, number or name was invented or changed in the test texts
- [ ] The user preferred the new texts to the old ones
- [ ] No AI-detector score is quoted as proof

## 5. Gaps and unclear items

- No unreadable text that affects the method. Example labels blur during a transition at 00:28, and the skill file remains readable.
- The Wikipedia URL is never shown in full; only the page title appears.
- The Reel does not show the full generated skill, only a short card.
- It does not say which Claude app or plan is used, or that web access must be on.
- The full steps are said to be at the link in the bio, which was not opened.

## 6. Timestamped notes

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00-00:03 | Stop asking Claude to make text look human | "make it human" dial with a STOP stamp; a generic sample post |
| 00:03-00:04 | It will still read as AI | AI score graphic, 98% in the header |
| 00:05-00:10 | Open Claude and ask for the Wikipedia page and every sign on it | Step 1 of 2, prompt being typed |
| 00:11-00:15 | Claude pulls out what gives AI posts away | Card with six signs: stock words, "not X, it's Y", threes, "hope this is useful", bold everywhere, symbols in headings |
| 00:15-00:19 | Examples: sentence construction and the X/Y frame | Sentence blocks, then the pattern itself |
| 00:20-00:25 | In the same chat, call skill-creator on the findings | Step 2 of 2, `/skill-creator` prompt |
| 00:26-00:29 | The skill then runs by itself when you ask for writing | `human-writing / SKILL.md` card and an "auto" toggle |
| 00:30-00:33 | Captions, posts and emails lose the AI look | Before and after samples, the after versions short and specific |
| 00:33-00:34 | As if written by hand | AI score graphic, 3% in the header |
| 00:34-00:38 | Follow, comment, link in bio | Call to action |
