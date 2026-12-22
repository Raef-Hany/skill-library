---
name: vibe-coded-app-prelaunch-risk-audit
description: Audits an AI-built app before launch for five costly mistakes - uncapped hosting bills, inaccessible pages, Supabase tables without row-level security, marketing texts without consent, and functions that call themselves. Gives searches, SQL, tests and fixes for each. Use when the user says "is my app safe to launch", "pre-launch check", "vibe-coded app audit", "surprise cloud bill", "Netlify bill", "RLS off", "is my Supabase exposed", "accessibility lawsuit", "text my waitlist", "TCPA" or "runaway function".
model: sonnet
---

# Pre-launch risk audit for vibe-coded apps

Source: https://www.instagram.com/reel/Dg5PSE-TD1p/ (noobie_ai, posted 2026-12-13, 86 s)

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Find the mistakes that can cost real money or leak user data before the app goes public. The Reel names five and gives one takeaway: cap spending and lock down data before you ship. **[Reel]** The checks and fixes below are **[Added]**, because the Reel offers its prompt only as a PDF for commenters and never shows it.

Run it before launch, before a marketing push, and after adding a paid service or a table. Audit only projects the user owns or may test. This is not legal advice.

## 2. Playbook

Work in this order: data exposure first, then runaway cost, then messaging, then accessibility. Report first; change dashboards, policies or production data only with the user's approval.

### A. Row-level security (Reel step 3)

Risk shown: RLS is off on a Supabase users table, so the public key in the site's JavaScript can read every row. **[Reel]**

1. List tables and policies. Read-only:

   ```sql
   select schemaname, tablename, rowsecurity
   from pg_tables where schemaname = 'public' order by rowsecurity, tablename;

   select tablename, policyname, roles, cmd, qual, with_check
   from pg_policies where schemaname = 'public';
   ```

2. Flag `rowsecurity = false`, any policy with `qual` or `with_check` equal to `true` on private data, and any policy open to `anon` or `public`.
3. Search the code and the built bundle for `service_role` and `sb_secret_`. These bypass RLS and must stay on the server. If one was ever shipped or committed, rotate it.
4. Fix in a migration. Adapt this to each table; turning RLS on without policies blocks the app's own API reads:

   ```sql
   alter table public.profiles enable row level security;
   revoke all on public.profiles from anon, authenticated;
   grant select, update on public.profiles to authenticated;

   create policy "read own profile" on public.profiles
     for select to authenticated using ((select auth.uid()) = user_id);
   create policy "update own profile" on public.profiles
     for update to authenticated
     using ((select auth.uid()) = user_id)
     with check ((select auth.uid()) = user_id);
   ```

   RLS limits rows, not columns. If the table holds `role`, `is_admin`, plan or credit fields, users could change their own. Grant only safe columns instead, for example `grant update (display_name, avatar_url) on public.profiles to authenticated;`

5. Check views too. They bypass RLS by default; on Postgres 15+ use `with (security_invoker = true)`.
6. Test in staging with two test accounts. A signed-out request and user B must both fail to read or change user A's row. An empty result proves nothing if the table is empty, so add a known row first.

### B. Functions that call themselves (Reel step 5)

Risk shown: `fn()` calls `fn()` without end, and a budget alert does not stop it. **[Reel]**

1. Search for loops: a function requesting its own URL, a database trigger writing to the table it watches, a storage trigger writing to its own bucket, a queue consumer re-queuing its own message, two functions calling each other, retries without a limit.
2. Add a stop condition: pass a depth counter and refuse above a small number, skip events already processed (store the event ID), and limit retries with backoff.
3. Set low platform limits: maximum instances, concurrency, timeout and memory.
4. Add an off switch, such as an environment flag checked at the start of the function.
5. Test locally or in an emulator with a counter. Never test recursion against a billed project.

### C. Hosting bill from a traffic spike (Reel step 1)

Risk shown: a static site hit by a traffic flood received a $104,500 bandwidth invoice. **[Reel]**

1. List every metered service: hosting, functions, database, storage, AI APIs, email, SMS.
2. For each, record from its dashboard: plan, what happens at the limit (pause or charge), spending cap, auto-recharge setting. Ask the user for screenshots if you have no access.
3. Prefer a hard cap or a pause where downtime is acceptable. Otherwise set a cap the user can afford.
4. Reduce exposure: compress images and video, move large files off metered bandwidth, set cache headers, put a CDN or firewall in front, rate-limit API routes, require sign-in and per-user quotas for AI calls.
5. Set alerts as well, but list them as warnings, not limits.

### D. Texting the waitlist (Reel step 4)

Risk shown: a launch text to 10,000 people without written consent, priced at $500 each, or $5,000,000. **[Reel]**

1. Search the code for SMS providers (Twilio, MessageBird, Vonage, Amazon SNS) and for scheduled or bulk sends.
2. Check the sign-up form. Marketing texts need their own unticked consent box that names the sender and says texts are marketing. An email address or phone number alone is not that consent.
3. Store proof for each number: exact wording, time, form version, phone number.
4. Block sends in code when the proof is missing. Honor STOP and other clear opt-outs, and keep a suppression list.
5. No proof? Do not send. Email people instead if email rules allow it, and ask them to opt in to texts.
6. Send the plan to a lawyer before any bulk campaign.

### E. Accessibility (Reel step 2)

Risk shown: the site cannot be used by keyboard and its images have no alt text. **[Reel]**

1. Run axe or Lighthouse on every page template. Automated tools catch only some problems.
2. Unplug the mouse: reach and use everything with Tab, Shift+Tab, Enter, Space, Escape and arrow keys. Focus must be visible and never trapped.
3. Replace clickable `div` elements with `button` or `a`. Label every input.
4. Write alt text for images that carry information. Keep `alt=""` for purely decorative ones; never leave the attribute out.
5. Check contrast, 200% zoom, form errors and video captions. Aim for WCAG 2.2 AA.
6. Do not rely on an accessibility overlay widget as the fix.

### Audit prompt

This is an original prompt, not the creator's. **[Added]**

```text
Audit this repository before launch. Do not change anything yet.
Check: (1) tables, views and policies that expose private rows, and secret keys in client code;
(2) functions, triggers, queues or retries that can loop; (3) metered services with no hard limit;
(4) SMS sends that do not check stored written consent and opt-outs;
(5) keyboard access, labels, alt text and contrast.
For each finding give: severity, file and line or the query used, how it fails, the smallest fix,
and how to test the fix. Mark anything you cannot see, such as dashboard settings, as
"needs the owner to check". Do not guess. Finish with the items that should block launch.
```

## 3. Tool breakdown

| Claim in the Reel | What was found | Verdict |
|---|---|---|
| Static site billed $104,500 on Netlify | Real, February 2024. The full bill was later waived after public attention | True, but outcome omitted |
| Netlify bills per gigabyte | Now uses credits: bandwidth costs 20 credits per GB. Free sites pause when credits run out; auto-recharge is off by default on paid plans | Partly outdated; older or enterprise plans may differ |
| Thousands of accessibility suits a year, mostly smaller companies | UsableNet counted 5,114 US digital cases in 2025; 64% against companies under $25 million revenue | Supported; vendor data |
| 1 in 10 vibe-coded apps has RLS off | A March 2025 scan found inadequate RLS in 170 of 1,645 (10.3%) Lovable projects, CVE-2025-48757 | Overgeneralized: one platform, one date |
| $500 per text under federal law | 47 U.S.C. 227(b)(3): $500 per violation, up to $1,500 if willful or knowing | Amount right, liability not automatic |
| A startup woke up to a $72,000 bill | Milkie Way, 2020, Firebase and Cloud Run; reportedly waived by Google as a one-time response | True, but outcome omitted |
| Budget alerts do not stop anything | Correct for alerts. Google Cloud now also has spend caps for some services, including Cloud Run | True, but caps now exist |

**Flagged as risky or incomplete**

- **Do not count on a waiver.** Both famous bills were forgiven at the company's discretion.
- **Spend caps are not exact.** Google says enforcement is not instant and overage is still charged. Set the cap below the real limit.
- **Disabling Google Cloud billing automatically is drastic.** Services stop and resources can be deleted. Use it only for disposable projects.
- **The public key is not the leak.** Supabase's anon or publishable key is meant for browsers. Missing RLS or loose policies are the fault.
- **Supabase defaults have changed.** Dashboard-created tables have RLS on. New projects since May 30, 2026, and existing ones since October 30, 2026, no longer expose new `public` tables to the API without a grant. Older tables keep their grants, so check them.
- **The $5,000,000 figure is a worst-case multiplication.** US federal liability depends on how texts are sent, consent and the court. Under the statute, an autodialer uses a random or sequential number generator. Courts also disagree on whether texts count under the do-not-call part. State laws and other countries have their own rules.
- **`alt=""` is shown as a failure.** It is correct for decorative images.

Related: `../vibe-coding-project-docs-system/SKILL.md` for recording limits and rollback steps in the repository.

## 4. Verification checklist

- [ ] Every exposed table has RLS on and policies reviewed one by one
- [ ] Signed-out and wrong-user requests fail against a table with known rows
- [ ] No secret or `service_role` key is in client code, the bundle or git history
- [ ] Views respect RLS or are not exposed
- [ ] Every trigger, queue and self-request has a stop condition and a retry limit
- [ ] Maximum instances and timeouts are set
- [ ] Each metered service has a written answer to "what happens at the limit?"
- [ ] Auto-recharge is off or capped at an amount the user accepted
- [ ] No text can be sent without stored consent, and STOP works
- [ ] All main tasks work by keyboard, with visible focus
- [ ] Informative images have alt text; decorative ones have `alt=""`
- [ ] Items the agent could not see are listed for the owner

## 5. Gaps and unclear items

- No unreadable text in the frames.
- The creator's prompt and PDF are never shown, so they are not reproduced here.
- The Reel does not name the startup, the source of "1 in 10", or the law behind the $500 figure. The matches in section 3 are **[Added]**.
- The FCC published a further rule on consumer control of robocalls on October 26, 2026. Its effect on text consent and opt-outs was not verified; check the current 47 CFR 64.1200.
- Fixes are named but not demonstrated.

## 6. Timestamped notes

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00-00:04 | An app builder panics about a huge bill | Invoice notification for $104,500.00 |
| 00:05-00:26 | A static site is cheap until it is flooded with traffic; one got a six-figure invoice | Step 1 of 5: "STATIC = $0?", traffic x10,000, per-GB billing |
| 00:26-00:33 | No keyboard use and no alt text invites a lawsuit, often against small firms | Step 2 of 5: keyboard and `alt=""` marked as failing |
| 00:33-00:51 | RLS is off, so the public key can read the user table | Step 3 of 5: Supabase users table, RLS off, "1 in 10 apps" |
| 00:52-01:00 | Waitlist was texted without written consent | Step 4 of 5: 10,000 messages, $500 each |
| 01:00-01:03 | The total could reach millions | $5,000,000 |
| 01:03-01:14 | A self-calling function ran up a bill, and alerts did not stop it | Step 5 of 5: `fn() → fn() → fn()`, $72,000 |
| 01:14-01:25 | Comment for a PDF with a prompt covering all five | "5 FIXES · 1 PROMPT", "not legal advice" |
