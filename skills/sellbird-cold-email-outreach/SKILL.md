---
name: sellbird-cold-email-outreach
description: Sets up and supervises Sellbird, an open-source outreach agent that runs on a Claude or ChatGPT plan, to find businesses, draft personal cold emails and hold them for human approval. Includes a compliance gate, a claim check and a draft-quality rubric. Use when the user says "get customers", "find leads", "cold email", "outreach agent", "Sellbird", "Harvey outreach", "test a startup idea with real prospects" or "why do my cold emails sound like AI".
model: sonnet
---

# Get first customers with Sellbird cold email

Source: https://www.instagram.com/reel/DhOgK5Kg65z/ (laeshaai, posted 2026-12-21, 39 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable. Facts about Sellbird marked [Added] come from its README and docs, read 2026-12-22.

## 1. Objective and when to apply

Take a product and an ideal customer, produce a small list of matching businesses, and draft one personal email per contact that a human approves before it is sent.

Apply for B2B offers with a clear niche (the Reel uses a marketing agency for local plumbers). Do not apply to consumers, bought lists, or countries where the user has not checked the consent rules.

**The Reel does not prove this gets customers.** It ends with "Inconclusive" ticked, after a few minutes of running and no sent emails shown.

## 2. Playbook

### Step 0 - Gate before installing [Added]

Ask the user for these. Stop if any answer is missing.

1. Which country are the recipients in? See the rules in section 3.
2. Is there a separate sending domain? Never use the main company domain.
3. What postal address goes in the footer?
4. Does the user approve installing a third-party tool that reads and sends from a mailbox?

### Step 1 - Install

The repo on screen is `ethanplusai/sellbird` **[Reel]**. Commands from its README **[Added]**:

```bash
git clone https://github.com/ethanplusai/sellbird.git
cd sellbird
claude
```

Needs Python 3.11+, a signed-in Claude Pro/Max CLI or the Codex CLI on a ChatGPT plan, and a sending mailbox.

### Step 2 - Set up by conversation [Reel]

1. In Claude Code, inside `~/sellbird`, type `set up Sellbird for me`.
2. Answer the two questions shown: "What do you sell?" and "Who is your ideal customer?"
3. Be narrow on the second one. On-screen examples pair one trade with one city: dentists in Denver, plumbers in Austin, TX.
4. Check that the setup summary says the mailbox is connected and **approval mode is on**.

### Step 3 - Prepare the mailbox [Added]

1. Set `compliance.postal_address` in `sellbird.yaml`. Keep the default opt-out line.
2. Configure SPF, DKIM and DMARC on the sending domain.
3. Warm up for 2-4 weeks. The Reel skips this entirely.
4. Run `sellbird warmup` and continue only when it reports READY.

### Step 4 - Run and watch

1. Start with `sellbird run` **[Reel]**.
2. Open the dashboard at `127.0.0.1:5555` **[Reel]**. `sellbird dashboard` prints the private sign-in link **[Added]**.
3. Read the counters: businesses found, people found, emails written, waiting on you **[Reel]**.

### Step 5 - Review every draft

Each draft shows a "Why this person" note, then the email, then **Approve / Ask Claude / Edit** **[Reel]**. Apply this rubric **[Added]**, built on the Reel's own critique:

| Check | Pass | Fail |
|---|---|---|
| Specific opener | One fact about this business only (the Reel tags this line "Personal") | Could be sent to anyone |
| Fact is true | Reviewer opened the source and saw it | Review count, search rank or "I searched..." not confirmed |
| No filler | Plain statement of the offer | Vague lines about elevating a brand's online presence (the Reel tags this "Sounds like AI") |
| One ask | One small, easy question | Several links or a hard sell |
| Honest sender | Real name, real company, opt-out present | Implied relationship or fake reply subject |

Rewrite prompt for a failing draft **[Added]**:

```text
Rewrite this cold email in under 90 words.
Open with one fact about this business that I can check, and give me its source URL separately.
Remove every sentence that would still be true for a different company.
Say what we do in one plain sentence. End with one yes/no question.
Do not claim I searched, visited or used anything unless the source shows it.
```

### Step 6 - Send small, then judge [Added]

1. Start at 10-20 emails per day per inbox and add about 5 per day. The default `max_daily_sends: 50` is a ceiling.
2. Stop and clean the list if bounces pass about 3%.
3. Review at 3 days and 1 week (the Reel's own checkpoints **[Reel]**): delivered, bounced, replies, positive replies, opt-outs, calls booked.
4. Kill switch: `sellbird sending pause`.

An agent must never approve drafts or turn on autopilot by itself. Those are the user's decisions.

## 3. Tool breakdown

| Tool | What it does | Watch out for |
|---|---|---|
| Sellbird (formerly Harvey) | Finds companies and decision makers, verifies addresses, drafts, sends, handles replies. AGPL-3.0, Python | Reads and sends from a real mailbox. Hosting a modified version triggers AGPL source-sharing duties |
| Claude Code / Claude plan | Does the thinking, no API key needed **[Reel]** | Uses the plan's quota |
| OpenStreetMap | Default free source of businesses | Coverage is uneven |
| Google Workspace, Microsoft 365 or SMTP | Sending mailbox | Paid, about $7/month for Workspace |
| Reoon, Hunter, DataForSEO, TrulyInbox | Address check, contact lookup, paid leads, warmup | Optional paid add-ons. The README says its TrulyInbox links are affiliate links |

**Claims to correct**

- "Completely free": the software is free. A Claude or ChatGPT plan, a mailbox and a sending domain are not.
- "24/7": discovery can run any time, but sending follows the recipient's office hours (default 08:00-17:00 on weekdays).
- "Only job is to get you customers": it gets drafts and conversations. No customer is shown.

**Law, not legal advice**

- US: CAN-SPAM has no B2B exception. It needs honest headers and subject, ad disclosure, a postal address and a working opt-out honored within 10 business days. Penalties run up to $53,088 per email.
- EU and UK: a legitimate-interest basis, relevance to the person's role, and an easy way to object. UK sole traders need consent.
- Germany: prior consent is required even for business email.
- Canada (CASL): depends on consent or how the address was published.

## 4. Verification checklist

- [ ] Recipient country and its consent rules were checked first
- [ ] A separate sending domain has SPF, DKIM and DMARC, and `sellbird warmup` reports READY
- [ ] Postal address and opt-out line appear in a test email
- [ ] Approval mode is on and autopilot is off
- [ ] Every factual claim in every approved draft was opened and confirmed
- [ ] No sentence in the draft fits a different company equally well
- [ ] Results are reported as real counts, including zero

## 5. Gaps and unclear items

- [unclear at 00:07] A `git clone` command is cut off after `https://gith`. The full command above comes from the README.
- The Reel skips warmup, DNS records, sending limits, cost and law.
- The draft on screen quotes a review count and a search position. The Reel does not show where they came from.
- The dashboard is dated "Saturday, December 20", but that date is a Sunday in 2026. The panels look like recreated graphics, so do not treat their numbers as evidence.
- The recipient address and sender name are blurred on purpose.
- The promised 3-day and 1-week results are not in this Reel.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Introduces an agent meant to win customers around the clock | `ethanplusai/sellbird`, a map of dental clinics |
| 00:04 | Names the tool, says it is free and open source | Repo page, AGPL-3.0, pipeline from finding companies to handling replies |
| 00:08 | Found the repo | About panel, `sellbird.ai`, 12.0k stars |
| 00:09 | You give it an offer and an ideal customer | Two setup questions with a dental example |
| 00:12 | Will test it on a new idea | Card: "Pipeline", a marketing agency for local plumbers |
| 00:16 | Loads the repo in Claude Code | `set up Sellbird for me`, then a summary ending in `sellbird run` |
| 00:19 | It has a dashboard | `127.0.0.1:5555` |
| 00:21 | First results after a few minutes | 18 businesses, 6 people, 4 emails written, 4 awaiting approval |
| 00:23 | Claude writes an email per contact | "Why" note, draft, approve buttons |
| 00:27 | Structure is good, but part of it reads as AI | Lines tagged "Personal" and "Sounds like AI" |
| 00:35 | Will report back after 3 days and 1 week | "Inconclusive" ticked |
