---
name: cloudflare-security-audit-skill
description: Runs a pre-launch security audit of your own codebase with Cloudflare's open source security-audit skill for coding agents, then triages, fixes and re-checks the findings, starting with missing authentication on API routes. Use when the user says "bug hunting", "security audit this codebase", "find vulnerabilities in my app", "is my vibe-coded app safe to launch", "security-audit-skill", "Cloudflare security skill", "pre-launch security check" or "my users endpoint has no auth".
model: sonnet
---

# Security audit with Cloudflare's skill

Source: https://www.instagram.com/reel/De9bqWtoARc/ (waitwhatdidyoudo, posted 2026-10-26, 63 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable. Tool facts marked [Added] come from the project README as read on 2026-12-22.

Related: `../vibe-coded-app-prelaunch-risk-audit/SKILL.md` is a broader pre-launch checklist from another Reel.

## 1. Objective and when to apply

The agent that wrote the code is a poor judge of it, so use separate agents to hunt for holes and to disprove each other's findings before launch [Reel]. Apply to a repository the user owns or is authorized to test. This is source code review, not permission to probe live third-party systems [Added].

## 2. Playbook

### What the Reel shows [Reel]

1. A live `GET /api/users` returns every user with no authentication. The cause is a handler with `// TODO: auth` that returns `db.users.all()`.
2. Install the skill with one command (00:34):

   ```bash
   npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit
   ```

3. Point the agent at the repository and say `security audit this codebase` (caption).
4. The skill maps the app, sends hunters after each input, then has a different agent try to disprove every finding.
5. Read the result by status: confirmed, needs validation, rejected. The example shows 4, 2 and 7.
6. Patch the live, critical one first.
7. Run it again, and before every launch. One run finds about half of what repeated runs find.

### If data is leaking right now [Added]

The Reel audits first and patches second. Reverse that:

1. Disable the route or block it at the edge immediately. Get the user's approval if this affects production.
2. Keep access logs, deploy history and a copy of the vulnerable code. Do not delete evidence.
3. Fix, deploy and confirm that an anonymous request gets 401.
4. Rotate any credential or token the endpoint returned.
5. Tell the user that exposed personal data may carry legal notification deadlines and needs a qualified person's decision.
6. Then run the full audit.

### Run the audit [Added]

1. **Check scope and cost with the user.** The README reports about $17-51 and 1-2.5 hours for a medium repository at `medium` effort, and 20-40 minutes for a small one. Ask before starting.
2. **Isolate it.** Use a container or VM: repository mounted read-only, one writable output folder, no home directory, network limited to the model provider.
3. **Install.** The README now documents clone and copy, not the Reel's `npx` line. Read `SKILL.md` and the scripts before installing, and note the commit used.

   ```bash
   git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill
   mkdir -p ~/.claude/skills
   cp -rL ~/src/security-audit-skill/skills/security-audit ~/.claude/skills/security-audit
   ```

   That is the Claude Code folder; Codex uses `~/.codex/skills/`. Needs Node.js 18+ and git. Start a new session and check that `security-audit` is listed.
4. **Pick the workflow by wording:**

   | Goal | Say | Notes |
   |---|---|---|
   | Whole app before launch | `security audit this codebase` | Now the default "full audit" |
   | One branch or PR | `security review of this branch against main` | Fast, single read-only pass |
   | Threat model only | `write a threat model file for this repository` | Writes `THREAT-MODEL.md` |
   | The process in the Reel | Ask for the six-phase audit by name | Slower and dearer; see section 3 |

5. **Write output outside the repository** and keep it private. It lists unfixed holes.
6. **Triage.** Open the cited code for each finding. Confirm that an attacker can reach it, and drop it if a guard exists elsewhere.
7. **Fix in this order:** exposed now, then high impact, then the rest. Fix the shared cause (for example a default-deny auth middleware) rather than one route at a time, and search for the same mistake elsewhere.
8. **Add a regression test per confirmed finding** that fails before the fix.
9. **Run again** for code that matters. Runs find different defects, so merge the results.

### Fix for the example hole [Added]

Express-style sketch. Use the project's own auth layer if it has one.

```ts
app.use('/api', requireAuth);                       // default deny: every API route needs a session

app.get('/api/users', requireRole('admin'), async (req, res) => {
  const limit = Math.min(Math.max(Number(req.query.limit) || 50, 1), 100);
  const users = await db.users.list({ limit, after: req.query.after });
  res.json(users.map(({ id, name }) => ({ id, name })));   // allow-list fields, never the raw row
});
```

Test four cases: no session gives 401, a normal user gives 403, an admin gets only allowed fields, and user A cannot read user B's record on the by-id route.

## 3. Tool breakdown

| Tool | What it does | Watch out for |
|---|---|---|
| `cloudflare/security-audit-skill` | MIT-licensed skill that directs a coding agent and sub-agents through a source review | Uses paid model tokens; findings are leads, not proof |
| `npx skills add` | Third-party installer that copies skills from a repository | Runs downloaded code; no longer in this project's README. Not tested here |

**Claims checked:**

- **Real and MIT-licensed:** confirmed.
- **"One run finds about half":** confirmed. The README says the same.
- **"Started their own bug-hunting system":** supported. Cloudflare describes the repository as the starting point its larger harness grew from.
- **The six phases are out of date as the default.** Cloudflare released a rebuilt version on 2026-12-09, after this Reel. Six-phase is now optional. The README says it cost several times more and found fewer known defects in their tests.
- **"Free"** covers the skill, not the model usage.
- **"15k this week"** (GitHub stars): not verified; sources disagree widely.
- **Noise:** the README says about half of medium and low findings were noise or overstated, while most high ones held up.
- **A clean report is not proof of safety.** It does not replace dependency updates, secret scanning, backups or, for sensitive data, a human penetration test.

## 4. Verification checklist

- [ ] The user owns the code or has permission to test it, and approved the cost
- [ ] Any live exposure was contained before the audit began
- [ ] The audit ran isolated, with no production secrets in reach
- [ ] Each reported finding was checked against the code by hand
- [ ] Every API route has an explicit auth decision, and public ones are listed on purpose
- [ ] Each fix has a test that failed before and passes now
- [ ] Important code had at least two runs
- [ ] Reports are outside the repository or ignored by git

## 5. Gaps and unclear items

- The phase list is partly hidden behind the character. Readable: 1 Reconnaissance, 2 Coverage-led hunting, 3 Candidate validation. Items 4, 5 and 6 are cut off: [unclear at 00:39-00:44]. The README's six phases end with structured output, independent record verification and reporting [Added].
- The creator's "exact prompts" are offered by DM and are not included.
- The video is an animated story. The request counts, IP addresses and findings are illustrative, not a real audit.
- No fix is shown, only the instruction to patch.

## 6. Timestamped notes

Summarized, not transcribed.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Someone is downloading the whole user table | `GET /api/users`, no auth, 200 OK, rising request count |
| 00:07 | App has been live six hours; the endpoint never checks the caller | `api.ts` with `// TODO: auth` highlighted |
| 00:14 | The agent was only told to make it work | Characters talking |
| 00:19 | Lock it down and find the rest; self-review is weak | Characters talking |
| 00:26 | Cloudflare released its audit skill for free | Repository card: cloudflare / security-audit-skill, MIT |
| 00:34 | One-line install | Terminal with the `npx skills add` command |
| 00:36 | How it works: map, hunt, disprove | Phase checklist for "my-app", partly hidden |
| 00:46 | Four confirmed, one of them live | Findings: 4 confirmed, 2 needs validation, 7 rejected |
| 00:50 | Patch the live one first | Characters talking |
| 00:53 | One run finds about half, so repeat | Characters talking |
| 00:58 | Run it before every launch | Characters talking |
