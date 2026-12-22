---
name: ai-seo-11-concepts
description: Explains 11 AI SEO concepts (query fan-outs, schema, outbound links, entity stacking, non-branded mentions, citation seed sites, semantic content networks, passage optimization, semantic triples, third-party listicles, press syndication) and turns each into a check a coding agent can run on a site, with weak or risky tactics flagged. Use when the user says "AI SEO", "GEO", "AEO", "get cited by ChatGPT", "show up in AI Overviews", "Perplexity citations", "entity SEO", "schema for AI" or "AI visibility audit".
model: sonnet
---

# AI SEO: 11 concepts turned into an audit

Source: https://www.instagram.com/reel/DhOJu5khesi/ (ryandoesaiseo, posted 2026-12-21, 31 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Audit a site and its off-site presence for the things AI answers tend to draw on, then produce a ranked fix list.

The Reel is thin: a quiz naming 11 terms, each with one small diagram. It shows no method, data or results. The definitions below are [Reel]; all the actions are [Added].

For tool choice (Search Console, Bing Webmaster Tools and so on), use the separate skill `seo-tools-and-audits`.

## 2. Playbook

### The 11 concepts [Reel]

| # | Time | Term | Meaning on the card |
|---|---|---|---|
| 1 | 00:05 | Query fan-outs | One prompt becomes many searches |
| 2 | 00:07 | Schema optimization | JSON-LD that labels the page for machines |
| 3 | 00:08 | OBLs (outbound links) | Link out to trusted sources: studies, government data, experts |
| 4 | 00:09 | Entity stacking | Same facts on the website, Google profile, LinkedIn and directories |
| 5 | 00:11 | Non-branded mentions | Being named when the question does not include your brand |
| 6 | 00:12 | Citation seed sites | The sources AI keeps citing in your niche: Reddit, industry blogs, review and news sites |
| 7 | 00:14 | Semantic content networks | Pillar page, cluster pages and internal links |
| 8 | 00:16 | Passage optimization | One passage gives one answer |
| 9 | 00:18 | Semantic triples | Subject, predicate, object |
| 10 | 00:20 | Third-party listicles | Being on other sites' best-of lists |
| 11 | 00:21 | Press syndication | One release republished on many news sites |

### Audit workflow [Added]

Work in this order. On-site fixes first, because the user controls them.

**A. Measure the start point (5, 6)**
1. Write 10-20 buyer questions that do not name the brand.
2. Have the user run each in the AI products their customers use, or run them where you have access. Record date, product, brands named and URLs cited. Repeat each at least 3 times, because answers vary.
3. Count the cited domains. The ones that repeat are this niche's seed sites.

**B. Map the fan-out (1, 7)**
1. For each question, list likely sub-questions: price, reviews, comparisons, location, alternatives, risks. The Reel's example splits "best realtor in austin?" into top lists, reviews, awards, luxury agents and Reddit.
2. Map each to an existing page. Mark it covered, weak or missing.
3. Fix weak pages before creating new ones. Merge pages that answer the same thing.
4. Link cluster pages to the pillar and back with descriptive anchors. Crawl for orphan pages.

**C. Make answers easy to lift (3, 8, 9)**
1. Put a direct answer of 1-3 sentences under the heading that asks the question.
2. State key facts as plain sentences with a named subject: "[Company] offers [service] in [place]", not "we do it all".
3. Check that the sentence still makes sense out of context.
4. Give every statistic a link to its primary source. Remove claims with no source.
5. Confirm the content is in the server-rendered HTML, not only drawn by JavaScript.

**D. Make the entity consistent (2, 4)**
1. Build one fact sheet: legal name, address, phone, URL, description, founding year, profile URLs.
2. Compare it to each public profile and list mismatches for the user to fix.
3. Add Organization JSON-LD whose values match the visible page.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "COMPANY",
  "url": "https://example.com",
  "knowsAbout": ["TOPIC"],
  "sameAs": ["https://www.linkedin.com/company/EXAMPLE"]
}
</script>
```

The Reel's card shows `@type`, `name`, `knowsAbout` and `sameAs`. The rest is [Added].

**E. Earn mentions (6, 10, 11)**
1. For each seed site, record how a business legitimately gets included: editorial pitch, verified customer reviews, expert comment.
2. Pitch real evidence such as original data or a customer result.
3. Use a press release only for real news, and aim for journalists writing their own story.

**F. Report.** Table: concept, evidence, URL, fix, effort, confidence. Repeat step A after 4-8 weeks.

## 3. Tool breakdown

No tools are named. This table rates the tactics [Added], checked 2026-12-22.

| Tactic | Verdict | Why |
|---|---|---|
| Query fan-out | Real | Google documents it for its AI features |
| Schema | Useful, oversold | Google says no special schema is needed for its AI features. It still helps with rich results |
| Outbound links | Good practice | Helps readers verify. Not a proven ranking lever |
| Entity consistency | Good practice | "Entity stacking" is marketing jargon. Mass directory submission adds little |
| Non-branded mentions | A goal, not a tactic | Use it as the metric |
| Passage optimization | Partly | Clear answers help readers. Google says you do not need to chunk content or write in a special style for AI |
| Semantic triples | Just clear sentences | Do not write robotic text |
| Third-party listicles | Risky if faked | Analysts link early-2026 visibility drops to self-promotional "best" lists. One study of AI Overviews found that the brand behind such a list was left out of the recommendation 69% of the time |
| Press syndication | Weak | BuzzStream's analysis of 4 million citations put syndicated releases at about 0.04%. Studies vary, and some come from vendors |

**Do not do these**
- Buy list placements, reviews or Reddit posts, or use sock-puppet accounts. Google says seeking inauthentic mentions does not help, and most platforms ban it.
- Publish an "independent" list that ranks yourself first without disclosure.
- Mark up facts in schema that are not on the page.
- Promise a client a citation. Nobody controls the answers.

The advice above about Google does not automatically apply to ChatGPT, Perplexity or Claude, which publish less about source selection.

## 4. Verification checklist

- [ ] Baseline answers were recorded with date, product and cited URLs, 3+ runs each
- [ ] Every fan-out question maps to one page or a noted gap
- [ ] Each target page answers its question near the top, in server-rendered HTML
- [ ] JSON-LD parses, passes a schema validator and matches visible text
- [ ] Name, address, phone and URL match across all profiles
- [ ] Every statistic links to a source that contains it
- [ ] No paid, fake or undisclosed mentions were proposed
- [ ] Weak tactics are labelled as weak in the report

## 5. Gaps and unclear items

- Nothing was unreadable. The OBL card falls between the saved frames, so it was read from the video at 00:08.5.
- The Reel offers no evidence that any of the 11 improves AI visibility, and does not rank them.
- "AI reads it" on the schema card is a claim, not a demonstration.
- The cards run to "13 / 11" because the last two are a scorecard and a follow prompt.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Challenges viewers on whether they know AI SEO | Title: "Do You Really Know AI SEO?" |
| 00:05 | Terms 1-3 | Fan-out tree, JSON-LD block, page linking to three sources |
| 00:09 | Terms 4-6 | Stacked profiles, a sample AI answer, four source types feeding an answer |
| 00:14 | Terms 7-9 | Pillar diagram, highlighted passage, three-part triple |
| 00:20 | Terms 10-11 | Top-5 list, release going to six news sites |
| 00:22 | Asks how many you knew | Checklist of all 11 |
| 00:27 | Asks for a follow | "Follow For More" card |
