---
name: speed-up-slow-web-app
description: Makes a slow web app faster with five fixes - remove N+1 queries, index the columns used for search and sort, cache data that rarely changes, lazy-load images below the fold, and use optimistic UI - with a measure-first workflow, one ready prompt per fix, SQL and React examples, and the risks of each. Use when the user says "my app is slow", "make it faster", "N+1 query", "too many database calls", "add indexes", "add caching", "lazy load images", "optimistic UI", "page takes seconds to load" or "vibe-coded app feels laggy".
model: sonnet
---

# Speed up a slow web app

Source: https://www.instagram.com/reel/DgvLm20yh81/ (deepakautomates, posted 2026-12-09, 35 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Find why pages and clicks are slow, then apply only the fixes that match the cause. Apply to a database-backed web app that works but feels slow.

The Reel gives five one-line prompts and no code or method. The measuring steps, code and warnings here are [Added].

## 2. Playbook

### The five fixes [Reel]

| # | Time | Prompt on screen | Demo on screen |
|---|---|---|---|
| 1 | 00:07 | "Find and fix every N+1 query." | `/orders` page making about 100 calls to a PostgreSQL logo |
| 2 | 00:14 | "Add indexes to the columns you search and sort by." | `email` and `created_at` marked INDEXED; 1,200 ms to 118 ms |
| 3 | 00:17 | "Cache the data that rarely changes." | Redis logo; settings and menus as examples |
| 4 | 00:21 | "Lazy-load every image below the fold." | Phone screen with a "fold" line |
| 5 | 00:27 | "Optimistic UI: update the screen before the server answers." | Like count goes 41 to 42 at 0 ms; server answers at 340 ms |

### Step 0 - Measure first [Added]

1. Ask which page or click is slow. Record its time before touching code.
2. Split the time: server response, database, images and scripts. Use the browser Network panel and the ORM's query log.
3. On PostgreSQL with `pg_stat_statements` enabled, list the costliest queries:

```sql
SELECT calls, mean_exec_time, total_exec_time, query
FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 20;
```

4. Match the cause to a fix:

| What you see | Fix |
|---|---|
| Same query repeated with different IDs in one request | 1 |
| One slow query scanning a large table | 2 |
| Same unchanged result fetched on every request | 3 |
| Many or heavy image downloads on first load | 4 |
| Server is reasonably quick but a click feels dead | 5 |
| Large JavaScript bundle, slow third-party API, cold starts | None of the five. Fix that directly |

### Step 1 - N+1 queries [Added]

An N+1 is one query for a list, then one more per row. Load the related rows together:

```sql
-- instead of one query per order
SELECT * FROM order_items WHERE order_id = ANY($1);
```

Or use the ORM's own feature: `include` (Prisma, Rails `includes`), `select_related` / `prefetch_related` (Django), `with` (Laravel, Drizzle). Also paginate; a single query that returns 50,000 rows is still slow.

Add a test that counts queries for the page, so it does not come back.

### Step 2 - Indexes [Added]

1. Run `EXPLAIN (ANALYZE, BUFFERS)` on the slow query with realistic data. `ANALYZE` really executes it, so use it on `SELECT` only.
2. Index the filter column first, then the sort column:

```sql
CREATE INDEX CONCURRENTLY orders_user_created_idx ON orders (user_id, created_at DESC);
```

3. Run `EXPLAIN` again. If the index is unused, remove it.

- A plain `CREATE INDEX` blocks writes until it finishes. `CONCURRENTLY` does not, but it cannot run inside a transaction, and many migration tools open one by default.
- If a concurrent build fails, it leaves an `INVALID` index. Drop it and retry.
- A normal B-tree index does not help `LIKE '%word%'`. Use full-text search or `pg_trgm`.
- Every index slows writes. Do not index every column.

### Step 3 - Cache [Added]

1. Pick data that is read often, changes rarely, and can be a little old.
2. Use the simplest layer: HTTP `Cache-Control` or the framework's cache first. Add Redis only when several servers must share the cache.
3. Set an expiry, and clear the entry when the data is edited.
4. **Put the user or tenant ID in the key of anything personal**, and never let a CDN store it publicly. A shared key can show one user's data to another.
5. Do not cache permissions, balances or stock without agreeing how stale they may be.

### Step 4 - Images [Added]

```html
<!-- top of page: load now -->
<img src="hero.avif" width="1200" height="600" fetchpriority="high" alt="...">
<!-- below the fold -->
<img src="card.avif" width="400" height="300" loading="lazy" alt="...">
```

- Do not lazy-load images in the first screen, above all the largest one. It delays LCP.
- Always set `width` and `height`, or the page jumps as images arrive.
- Resize and compress too. Lazy-loading a 5 MB photo only postpones the problem.

### Step 5 - Optimistic UI [Added]

React 19 example. If `onLike` throws, React shows the old value again:

```jsx
const [shown, setShown] = useOptimistic(liked);

function handleClick() {
  setError(null);
  startTransition(async () => {
    setShown(true);
    try { await onLike(); }               // parent sets `liked` on success
    catch { setError("Could not save. Try again."); }
  });
}
```

- Use it for small actions that rarely fail and can be undone: like, star, rename, reorder, tick.
- **Do not use it** for payments, bookings, sending messages, permanent deletes, or anything where showing false success does harm. Show a pending state there.
- Handle double clicks, and make the server request safe to repeat.

### Ready prompt [Added]

Written for this skill; it is not the creator's prompt.

```text
[PAGE OR ACTION] is slow. Do not change code yet.
1. Measure it and show where the time goes: database, server, images, JavaScript.
2. List the causes in order of time lost, with file and line. Check for N+1 queries, missing
   indexes, repeated reads of unchanged data, eager images below the fold, and clicks that
   wait for the server with no feedback.
3. Propose the smallest fix for the top cause, with its risk. Wait for my approval before any
   migration, cache or new dependency.
4. Apply one fix at a time, then show before and after numbers from the same test.
Never cache one user's data under a shared key. Never use optimistic UI for payments or deletes.
```

## 3. Tool breakdown

| Item | What it is | Watch out for |
|---|---|---|
| PostgreSQL (logo only) | The database in the demo | The five ideas work for other databases; the SQL here is PostgreSQL |
| Redis (logo only) | In-memory store often used as a shared cache | Another service to run and secure. Many small apps do not need it |
| `loading="lazy"` | Built-in browser feature | No library needed |
| `useOptimistic` | React 19 hook | Must be called inside a transition or form action |

**Claims to treat with care**

- **"Feels instant" and 8.2 s to 0.3 s** are graphics, not a measured test. So are 1,200 to 118 ms and 340 ms.
- **"Not because of Claude"** is an opinion. Generated code does often contain N+1 queries; the fix is to ask and to check.
- **"The one almost nobody uses"** is not supported. Optimistic UI is common, and React has a hook for it.
- **Optimistic UI makes nothing faster.** It hides the wait, and can hide failures.
- **"Every" N+1 and "every" image** is too broad. Fix what the measurements show.

## 4. Verification checklist

- [ ] Before and after times come from the same page, data size and device
- [ ] Query count for the page is fixed, not growing with the number of rows
- [ ] `EXPLAIN` shows each new index being used, and none is `INVALID`
- [ ] Two different users never see each other's cached data
- [ ] Editing cached data shows the new value within the agreed time
- [ ] The first-screen image is not lazy, and nothing jumps during load
- [ ] With the server forced to fail, the optimistic change reverts and an error appears
- [ ] Tests, typecheck and lint pass

## 5. Gaps and unclear items

- No unreadable text. The list is blurred on purpose at 00:06, but each prompt is readable later.
- The Reel offers "copy-paste ready" prompts to people who comment. It is unknown whether they are longer than the one-liners on screen.
- It never says to measure, and shows no code, framework or risks.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | The app is slow because speed was never requested | Claude logo, 8.2s timer, "not Claude" |
| 00:03 | Same point | Prompt "build me a booking app" |
| 00:05 | Five prompts will fix it | Blurred list of five, 0.3s |
| 00:07 | Fix N+1 queries; one page can make 100 calls | `/orders` to PostgreSQL, counter at 98 |
| 00:14 | Index searched and sorted columns | Table with two indexed columns, 118 ms |
| 00:17 | Cache settings and menus | Redis logo labelled CACHE |
| 00:21 | Lazy-load images below the fold | Phone with fold line |
| 00:24 | Fifth is rarely used: optimistic UI | Like button, 0 ms vs 340 ms |
| 00:32 | Asks for a comment to receive the prompts | Mock comment and message |
