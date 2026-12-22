---
name: system-design-7-levels
description: Plans how an app's architecture should grow from one server to millions of users in seven levels - one server, separate database, load balancer, cache, queue so slow jobs like emails and photo resizing run in the background, CDN, then read replicas and shards - with the signal that justifies each level, what to do before it, the failure it introduces, and a design-review and interview outline. Use when the user says "system design", "how do I scale this", "will this handle a million users", "design the architecture", "do I need Redis", "add a load balancer", "add a job queue", "run this in the background", "should I shard the database", "read replicas", "scalable backend", "system design interview" or "are we over-engineering this".
model: sonnet
---

# System design in seven levels

Source: https://www.instagram.com/reel/DgaIagGM6ju/ (_devoops, posted 2026-12-01, 116 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

Choose the simplest architecture that carries the load the app really has, and know what to add next. Apply when designing a new backend, when a running system hits a limit, or when preparing for a system design interview.

The Reel explains the seven levels and one rule: start simple, and add a level only when something breaks. The signals, preparation steps and failure modes here are [Added].

If the app is only slow, start with [speed-up-slow-web-app](../speed-up-slow-web-app/SKILL.md). Bad queries are more often the cause than a missing component.

## 2. Playbook

### The seven levels [Reel]

| Level | Time | Add | Problem it solves | What breaks next |
|---|---|---|---|---|
| 1 | 00:14 | One server for code, database and files | Getting started | Code and database compete for one CPU |
| 2 | 00:25 | Separate machine for the database | That competition | One app server can only answer so many people |
| 3 | 00:31 | Load balancer in front of several app copies (five in the demo) | Too many requests for one server | All copies hit the same database |
| 4 | 00:41 | Cache in memory, such as Redis | The same popular answers fetched again and again | Slow jobs still hold up requests |
| 5 | 00:55 | Queue and a background worker | Slow jobs such as emails and photo resizing | Distant users wait for images |
| 6 | 01:06 | CDN | Images crossing an ocean | The database runs out of room |
| 7 | 01:20 | Replicas for reads, then shards that split the data | One database machine is not enough | - |

**The rule [Reel, 01:42]:** do not build all seven on day one. Build the simplest system that works.

**The order is not fixed [Added].** Each level answers a different problem, so take the one your measurements point to. A photo site may need the CDN and queue long before a second app server. Many apps never need level 7.

### Step 1 - Write down the requirements [Added]

Ask the user, or state an assumption for each:

1. What must the system do? List the three to five main actions.
2. Users per day, and requests per second at the peak. Rough method: daily requests / 86,400, times 5 to 10 for the peak.
3. Reads compared with writes, and data growth per month.
4. How slow is too slow, how much downtime is acceptable, and how much recent data may be lost in a crash?
5. Which data must always be exact (money, stock, permissions), and which may be a few seconds old (feeds, counts)?
6. Budget, and who will run it at night.

Example: 100,000 daily users x 20 requests = 2 million a day, or about 23 per second, and 120 to 230 at the peak. That is often within reach of a small setup, so check by load testing before adding parts.

### Step 2 - Find the current level and the real limit [Added]

Draw what exists today. Then measure under realistic load: CPU, memory, disk, slowest queries, connection count, and response time at the 95th percentile.

| What you measure | Do this first | Then consider |
|---|---|---|
| App and database compete for CPU or memory | Fix slow queries; use a bigger machine | Level 2 |
| App servers are busy, database is calm | Profile the code | Level 3 |
| Database is busy with the same reads | Indexes, N+1 fixes | Level 4 |
| Requests wait for email, files, AI calls or other services | Set timeouts | Level 5 |
| Static files are slow for distant users | Compress and resize them | Level 6 |
| Database is busy with varied reads | Indexes, cache, bigger machine | Level 7, replicas |
| Writes or data size exceed the largest sensible machine | Archive old data, partition tables | Level 7, shards |

### Step 3 - Add one level, with its safeguards [Added]

**Level 1, one server.** Set up automatic backups and restore one as a test. Add monitoring and an alert. The Reel mentions none of these, and they matter before any scaling does.

**Level 2, separate database.** A managed database is usually the sensible choice, because it brings backups and failover. Keep it off the public internet, in the same region as the app, and use a connection pool.

**Level 3, load balancer.**
- The app copies must be **stateless**. Move sessions to a shared store or signed cookies, and uploads to object storage, or users will be logged out and files will vanish at random.
- Balancers do not know which copy is "free". They use a rule such as round robin or least connections, plus health checks.
- Total database connections = copies x pool size. Check that against the database's limit.
- Run scheduled jobs once, not once per copy.
- Use a managed or redundant balancer, or it becomes the new single point of failure.

**Level 4, cache.**
- Read from the cache; on a miss, read the database and store the answer with an expiry time.
- Clear or update the entry when the data changes. Decide how old each item may be.
- Put the user or tenant ID in the key of anything personal.
- Many misses at once can flood the database when a popular entry expires. Let one request rebuild it, and vary expiry times slightly.
- The app must still work, more slowly, when the cache is down.

**Level 5, queue.**
- Most queues can deliver a job twice, so make jobs safe to repeat, for example with a unique job key.
- Retry with growing delays, and move jobs that keep failing to a dead-letter queue that someone checks.
- If a job must follow a database write, save the job in the same transaction (the outbox pattern), or a crash between the two loses it.
- "Done" on screen means "accepted". Show a pending state when the result matters.
- Alert on the age of the oldest job. A queue table in the existing database is often enough to begin with.

**Level 6, CDN.**
- Put a version or hash in file names and cache them for a long time. A changed file gets a new name.
- Never cache personal pages publicly. Check the `Cache-Control` header on signed-in responses.
- A CDN is cheap and easy to add, so it is often worth having early.

**Level 7, replicas.** Copies lag behind the main database. After a user saves something, read it from the main database, or their change seems to disappear. Replicas do not add write capacity, and **they are not backups**: a wrong delete is copied too.

**Level 7, shards.** This is the hardest step to undo. Exhaust the other options first.
- Choose a key that keeps one customer's data together and spreads the load, such as tenant or user ID.
- Splitting by first letter (A-M and N-Z in the Reel) is easy to picture but uneven. Hashing the key usually spreads data better.
- Queries, joins, unique rules and transactions across shards become hard. Plan how you will move data when you add a shard.
- A database with sharding built in may be safer than building it yourself.

### Step 4 - Record the decision [Added]

```text
Current level and measured limit: ...
Chosen change: ...            Rejected, and why: ...
New failure it introduces: ... How we notice: ...  How we undo it: ...
Number that would trigger the next change: ...
```

### Ready prompt [Added]

```text
Review the architecture of this app. Do not change code yet.
1. Draw the current components and how a request flows through them.
2. List the peak load, data size and growth. Mark each number measured or assumed.
3. Name the first thing that will fail as load grows, with evidence.
4. Propose the smallest change that fixes it, its cost, the new failure it adds, and how to undo it.
5. List what we should NOT build yet, and the number that would change that.
Ask before adding any service, migration or paid resource.
```

### Interview outline [Added]

Requirements, rough numbers, data model and API, simple design first, find the bottleneck, add one level at a time with its trade-off, then failures and monitoring. Drawing all seven boxes at once, without a reason for each, is the mistake the Reel warns about.

## 3. Tool breakdown

| Item in the Reel | What it is | Watch out for |
|---|---|---|
| PostgreSQL (`db-01` label) | Relational database | A good default; one machine goes a long way |
| NGINX (logo on the balancer) | Web server and load balancer | A cloud provider's balancer saves running your own |
| Redis | In-memory store used as a cache | Set a memory limit and an eviction policy |
| Queue and worker (no product named) | Holds jobs for later | Choose one your framework supports |
| Cloudflare (logo on the CDN card) | CDN; "330 cities" on screen | City count not verified, and it changes |

**Claims to treat with care**

- **"Memory answers in under a millisecond"** holds for the lookup. A network trip adds to it. The 0.4 ms and 45 ms on screen are illustrations, as are the CPU and load percentages.
- **The cache "saves most apps"** is an opinion. A missing index is a cheaper fix and should be checked first.
- **"No single machine holds everything"** does not mean nothing can fail. Each shard still needs its own replica and backups.

## 4. Verification checklist

- [ ] Every component answers a measured limit or a stated requirement
- [ ] Peak load was tested, and the numbers are written down
- [ ] A backup was restored successfully
- [ ] Stopping any one app copy does not log users out or lose files
- [ ] With the cache off, the app still works
- [ ] Running the same job twice does no harm, and failed jobs are visible
- [ ] Signed-in pages are not cached publicly
- [ ] A user sees their own change right after saving it
- [ ] Alerts exist for errors, slow responses, disk space and queue age
- [ ] The next trigger number is recorded, and nothing beyond it was built

## 5. Gaps and unclear items

- No unreadable text. Counters on screen are animated, so only settled values are used here.
- The image time after adding the CDN was still counting down (121 ms at 01:19) when the scene changed, so its final value is not known.
- The Reel gives no user numbers for each level, and does not cover backups, monitoring, security, cost or how the parts fail.
- It promises a follow-up that designs Netflix with these parts. That video is not covered here.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Seven levels; each part solves what the last design could not | One server, then dashed boxes for the parts to come |
| 00:14 | Level 1: everything on one machine, until CPU runs short | `htop` card: node 50%, postgres 48%, CPU 98% |
| 00:25 | Level 2: database gets its own machine | Server linked to a database |
| 00:31 | Level 3: five copies behind one balancer | NGINX box, five servers, DB load 98% |
| 00:41 | Level 4: keep popular answers in memory | Many `GET /home` requests; Redis 0.4 ms, database 45 ms |
| 00:55 | Level 5: hand slow jobs to a worker | Email taking 3.2 s, then "Done!" while the worker continues |
| 01:06 | Level 6: copies of images near the user | Virginia to Tokyo, 11,000 km, 180 ms; then 330 CDN cities |
| 01:20 | Level 7: storage full, so replicas, then shards | Storage 100%; replicas for reads; users A-M and N-Z |
| 01:37 | Recap of the parts | Full diagram |
| 01:42 | Do not build it all at the start | All parts fade except one server |
| 01:51 | Follow for the Netflix design | Channel card |
