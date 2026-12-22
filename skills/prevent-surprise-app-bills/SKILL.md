---
name: prevent-surprise-app-bills
description: Audits an app you own for 10 ways abuse can run up a huge bill - AI calls in a loop, giant prompts, repeat free trials, fake accounts, huge uploads, credit race conditions, invite spam, bandwidth drain, stolen AI endpoints and SMS code flooding - and adds the missing limits with SQL examples and safe tests. Use when the user says "rate limit my app", "protect my AI endpoint", "someone could abuse this", "spend cap", "free trial abuse", "fake signups", "SMS pumping", "credits race condition", "before I launch my vibe-coded app" or "why is my API bill so high".
model: sonnet
---

# Prevent surprise app bills

Source: https://www.instagram.com/reel/Df8eQtUu7Pa/ (ryannaghib, posted 2026-11-20, 27 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Put a limit on every action that costs the owner money. Apply before launch, or after a strange bill, to any app with AI features, free credits, uploads, email, SMS or public media.

This skill is for defending your own app. The Reel says the same: the speaker will not do these things, but someone else will. Test only your own app, with small numbers.

## 2. Playbook

### The 10 holes and their fixes [Reel]

Fixes are the ones on screen, reworded. Costs are the Reel's own estimates.

| # | Time | Abuse | Fix on screen | Reel's cost |
|---|---|---|---|---|
| 1 | 00:02 | AI endpoint called in a loop all night | Rate limit per user plus a daily spend cap | $389 (28,800 calls x $0.0135) |
| 2 | 00:04 | A whole book pasted into the chat | Cap message length | $180 (500 messages x $0.36) |
| 3 | 00:06 | A new free trial every day | One trial per card or device | $240 (no sum shown) |
| 4 | 00:08 | 10,000 fake accounts | Bot check at sign-up; credits only after email is verified | $2,000 (50,000 images x $0.04) |
| 5 | 00:10 | 5 GB profile picture | Size limit; resize on upload | $45 (100 views x 5 GB x $0.09) |
| 6 | 00:12 | "Generate" fired 100 times at once | Take the credit before generating | $4 (100 images, 1 credit charged) |
| 7 | 00:14 | Invite button used to spam 10,000 people | Daily invite limit per user | $15, and the email account suspended |
| 8 | 00:17 | Demo video downloaded a million times | Serve from a CDN; set spend alerts | $1,800 (20 TB x $0.09/GB) |
| 9 | 00:19 | Another site uses your AI endpoint | Check login and origin on every AI call | $1,350 (100,000 calls a month) |
| 10 | 00:22 | 10,000 login codes requested | Limit codes per phone number and per IP | $125 (10,000 texts) |

The on-screen total is $6,148.

### Step 1 - Map what costs money [Added]

Search the code for every call to a paid service: AI, image or video generation, email, SMS, storage, bandwidth, maps, search. For each, note the route, who can call it, what limits exist, and the worst cost of one call. Report this table before changing code.

### Step 2 - Set provider limits [Added]

This is the backstop for everything you miss, so do it first. The user must do it in each dashboard.

- Set a hard monthly limit where the provider offers one. In the Claude Console, organization and workspace spend limits stop requests when reached.
- Elsewhere set alerts at 25, 50 and 80% of budget.
- **An alert is not a cap.** AWS says billing data updates at least once a day, so a budget email can arrive long after the spend.
- Use separate keys for development and production, and keep all keys on the server.

### Step 3 - Guard every AI call [Added] (1, 2, 6, 9)

Run these checks on the server, in this order:

1. Require a logged-in user. No session, no call.
2. Apply a rate limit per user and per IP. Keep the counter in a shared store; memory in one serverless instance does not count the others.
3. Reject input over the token or character limit. Also set the maximum output length, and trim old chat history, which is billed again on each turn.
4. Reserve the credit and the budget in one atomic statement. Then call the model.
5. If the call fails, refund once, using the request ID so a retry cannot refund twice.

```sql
-- 6: one statement, so 100 parallel requests cannot all pass. No row returned = refuse.
UPDATE accounts SET credits = credits - 1
WHERE id = $1 AND credits >= 1
RETURNING credits;

-- 1: daily cap per user. Needs PRIMARY KEY (user_id, day). No row returned = refuse.
INSERT INTO ai_usage (user_id, day, cents)
SELECT $1::bigint, CURRENT_DATE, $2::int WHERE $2::int <= $3::int
ON CONFLICT (user_id, day) DO UPDATE
SET cents = ai_usage.cents + excluded.cents
WHERE ai_usage.cents + excluded.cents <= $3::int
RETURNING cents;
```

`$2` is the highest likely cost of this call and `$3` is the daily cap. Correct the figure with real usage afterwards. The logic was checked in SQLite; run it on your own PostgreSQL before relying on it. Add the same kind of cap for the whole app, because many accounts can each stay under a personal limit.

### Step 4 - Guard sign-up and trials [Added] (3, 4, 10)

- **Fake accounts:** use a bot check such as Cloudflare Turnstile and validate its token on the server. The widget alone protects nothing. Grant credits after the email is verified.
- **Trials:** store "trial used" against the payment method's fingerprint. Treat `me+1@` and `me+2@` as a warning sign, not proof. Device checks can block families and shared offices, and may need a privacy notice, so give people a way to appeal.
- **Login codes:** limit by phone number, IP and total per hour, with a growing wait between sends. Allow only countries you serve. Turn on the provider's fraud protection, for example Twilio Verify Fraud Guard. Prefer an authenticator app, passkey or email where possible.

### Step 5 - Guard uploads, email and media [Added] (5, 7, 8)

- **Uploads:** enforce the size on the server or in the signed upload rule, not only in the browser. Check the real file type, resize to what the page shows, and serve the small copy.
- **Invites:** limit per user per day, and per recipient. Stop when bounces or complaints rise. Do not let users write free text into mail from your domain.
- **Media:** use a CDN with long cache times, compress the video, and add rate rules. Do not send large files through your app server.

### Step 6 - Test it safely [Added]

On localhost or staging, with mocked paid services:

1. Set a limit of 3. Send 5 requests and expect 2 refusals with status 429.
2. Give a test account 1 credit and send 10 parallel requests. Expect exactly 1 success.
3. Send input one character over the limit, and a file one byte over. Expect refusal before any paid call.
4. Call the AI route with no session, and with a session but a fake `Origin`. Expect the first to fail.

Do not run load tests against production, or against any service you do not own.

### Ready prompt [Added]

```text
Audit this app for ways a user or bot could make me pay a large bill. Do not change code yet.
List every route that triggers a paid service, who can call it, its current limits, and the worst
cost per call and per day. Check: loops, very long input, repeat trials, fake accounts, large
uploads, parallel requests that spend one credit many times, invite spam, bandwidth, use of my AI
route by other sites, and SMS codes. Rank by cost, then propose the smallest server-side fix for
each. After I approve, add the fixes with tests that use mocks, never real paid calls.
```

## 3. Tool breakdown

The Reel names no products. These were checked for this skill **[Added]**:

| Item | Use | Watch out for |
|---|---|---|
| Rate limiter (framework, gateway or Redis) | 1, 9, 10 | IP limits alone are weak; attackers change IP and offices share one |
| Cloudflare Turnstile | 4 | Server validation is required |
| Stripe Radar | 3 | Has free-trial abuse features; availability by account was not verified |
| Twilio Verify Fraud Guard | 10 | Blocks suspicious number prefixes; keep your own limits too |
| OWASP API4:2023 | Checklist | Recommends size limits, rate limits, throttling of codes, and provider spending limits |

**Advice to correct or treat with care**

- **9, "check origin", does not stop the attack shown.** The demo calls from another *server*, which can send any `Origin` header it likes. Login plus per-user limits is the real protection. Origin checks only help against other websites running in a browser.
- **8, a CDN is not a cap.** Many CDNs also bill per GB, and alerts only tell you afterwards.
- **6 needs an atomic update.** "Check the balance, then subtract" as two steps still lets parallel requests through.
- **7 shows a small bill but large harm.** Losing your email account also stops password resets and receipts.
- **The prices are examples.** $0.09/GB matches a common AWS first-tier rate, after a free allowance. $0.0083 matches Twilio's US list price; the rest of the $125 is carrier fees. AI prices vary by model.
- **$6,148 mixes one night, one month and one year**, so it is not a monthly forecast. Real abuse can cost far more or nothing.

## 4. Verification checklist

- [ ] Every paid call appears in the cost table
- [ ] Each provider has a hard limit, or an alert plus a tested way to switch the feature off
- [ ] No secret key reaches the browser or the repo
- [ ] AI routes refuse requests without a session
- [ ] Parallel requests cannot spend one credit twice
- [ ] Input, output and upload limits are enforced on the server
- [ ] Credits arrive only after email verification
- [ ] SMS has number, IP, country and total limits
- [ ] Refused requests cost nothing and show a clear message
- [ ] Normal users on a shared network are not blocked

## 5. Gaps and unclear items

- No unreadable text. Code panels overlap for a moment at 00:06, 00:08 and 00:12, but each is clear a second later.
- The Reel gives no basis for the $240 trial figure or the $15 invite figure.
- It shows one-line fixes only: no limits, code or products.
- It does not cover leaked API keys, webhooks, database costs or background jobs that loop.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Running total |
|---|---|---|
| 00:00 | You just built an app with AI | $0 |
| 00:02 | Loop the AI all night | $389 |
| 00:04 | Paste a book into the chat | $569 |
| 00:06 | Start a trial every day | $809 |
| 00:08 | Create 10,000 accounts | $2,809 |
| 00:10 | Upload a 5 GB avatar | $2,854 |
| 00:12 | Press generate 100 times at once | $2,858 |
| 00:14 | Spam through the invite button | $2,873 |
| 00:17 | Download the demo video a million times | $4,673 |
| 00:19 | Use your chat endpoint in another app | $6,023 |
| 00:22 | Request 10,000 login codes | $6,148 |
| 00:24 | Says he will not do this, but bad actors will | $6,148 |
