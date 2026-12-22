---
name: claude-day-trading-skills
description: Evaluates and safely tries AI trading tools, mainly the free day-trader-skill pack of 11 Claude skills (chart scanner, news monitor, entry timer, exit planner, risk manager, position sizing, broker orders, price alerts, earnings, congress trades, trade simulation), with a repo safety review, paper trading setup, risk limits, fair result tracking and the evidence on day trading losses. Use when the user says "trading bot", "can Claude trade stocks for me", "day trading skill", "automate my trades", "backtest a strategy", "paper trading", "connect Alpaca", "stop loss and position size", "can AI make me rich" or "is this trading result real".
model: sonnet
---

# Claude day trading skills: test them without fooling yourself

Source: https://www.instagram.com/reel/Dg010MQu_uK/ (laeshaai, posted 2026-12-11, 38 s)

Markers: **[Reel]** = shown or said in the video or caption. **[Added]** = not in the video; from the tool's public repository on 2026-12-22 or supplied so the skill is usable.

## 1. Objective and when to apply

Review a trading tool, try it with pretend money, and judge its results honestly. Apply when the user wants to try the pack in the Reel, build a similar tool, or check a claimed trading profit.

**Limits for the agent.** These are not negotiable [Added]:
- Do not tell the user what to buy or sell, or how much of their money to risk. This is education and software work, not financial advice.
- Do not place, approve or change a real-money order. The user does that in their broker's own app.
- Do not switch a paper account to live, and never ask for or read broker keys or passwords.

## 2. Playbook

### What the Reel shows [Reel]

- The pack `Jakeschincariol/day-trader-skill`, free, with 11 skills. Install by pasting `https://github.com/Jakeschincariol/day-trader-skill` into Claude Code and saying "install skill".
- An example plan: buy TSLA at 364.18, stop 358.32, target 370.04.
- The creator's own test: $50 budget, $2 maximum loss per trade, $37.50 maximum per position, three trading days, everything sold by 3:55 PM.
- Result: $50.00 to $52.86 (+$2.86, +5.7%) from 6 trades, 4 wins and 2 losses. The creator ticks "inconclusive".

| Command | Job |
|---|---|
| `/trader-scanner` | Finds chart setups |
| `/trader-news` | Watches headlines |
| `/trader-entry` | Says when a setup triggers |
| `/trader-exit` | Sets stop and target before entry |
| `/trader-timemachine` | Simulates the rest of the day |
| `/trader-budget` | Works out position size |
| `/trader-risk` | Passes or blocks each order against your limits |
| `/trader-broker` | Prepares and sends approved orders |
| `/trader-alerts` | Price and closing-time alerts |
| `/trader-analyst` | Summarises earnings reports |
| `/trader-pelosi` | Reads public trade disclosures from Congress |

### Step 1 - Tell the user the odds first [Added]

- A [Brazilian study](https://ideas.repec.org/p/fgv/eesptd/525.html) concluded that it is virtually impossible to day trade for a living. Of almost 1,600 day traders followed for a year, about [3% made money](https://www.cnbc.com/2020/11/20/attention-robinhood-power-users-most-day-traders-lose-money.html).
- In Taiwan, day traders as a group lost money after fees in [every year from 1992 to 2006](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf).
- The pack's own README says most people who day trade lose money.

If the user needs this money, or hopes to replace an income or recover a loss, say plainly that this is the wrong tool.

### Step 2 - Review the pack before installing [Added]

What a read of the public repository found on 2026-12-22. Its code was not run:

| Check | Finding |
|---|---|
| Licence, activity | MIT. One commit, 2026-10-20, and 94 open issues and pull requests. No sign of maintenance since |
| Dependencies | Python standard library only; tests included |
| Network | Yahoo Finance, Stooq, SEC, Nasdaq Trader and the House Clerk. No other hosts found in a text search |
| Broker access | The scripts never contact a broker. Orders go through a separate connector (Alpaca or Interactive Brokers) |
| Defaults | Paper trading on. Options, margin and short selling off |
| Order approval | Needs a risk check pass, a typed yes for that one order, and the tool permission prompt |

Repeat this review, because the repository can change:

1. Read every `SKILL.md` and script. Look for new hosts, shell commands, access to keys, and any instruction to skip approval.
2. Pin the commit you reviewed. Do not auto-update.
3. Install only after the user agrees. Leave `/trader-broker` out at first; the others work without it.
4. The SEC tools ask for a name and email to send to the SEC. Let the user decide.

General checks for any skill are in [most-installed-claude-skills](../most-installed-claude-skills/SKILL.md).

### Step 3 - Write the rules before any trade [Added]

The user fills these in, not the agent:

```text
Setup I am testing, in words precise enough for someone else to repeat:
Pretend account size:            Max loss per trade:
Max loss per day:                Max trades per day:
Exit time each day:
Number of trades before I judge it (at least 100):
Result that means I stop:
```

The arithmetic the tools use:

```text
risk per share   = entry - stop
shares           = max loss per trade / risk per share, rounded down
break-even wins  = risk / (risk + reward)
```

For the plan in the Reel, risk and reward are both 5.86 a share, so it must win more than 50% of the time **before** costs just to break even.

### Step 4 - Test on past data, then on paper [Added]

1. **Backtest.** Use only information available at that moment. Include spread, slippage and fees. Keep the latest part of the data untouched for one final check. Count how many variations were tried; the best of 50 will look good by luck.
2. **Read the Time Machine correctly.** It runs 10,000 random sessions built from the stock's own recent 5-minute bars. It does not show "every possible outcome", and it cannot foresee news or halts. For the Reel's TSLA example, the README reports 29.4% target first, 25.5% stop first and 45.1% neither, and calls it close to a coin flip.
3. **Paper trade.** Alpaca's connector uses a paper account by default (`ALPACA_PAPER_TRADE` is true). The user creates **paper** keys and types them into the config file, never into chat. Set tools that place, change or cancel orders to "Needs approval", and block options, crypto and close-all tools.
4. Confirm in the broker's dashboard that the account is the paper one.
5. Paper results are usually kinder than real ones, because fills are simulated.

### Step 5 - Keep a fair record [Added]

Log every trade, including skipped and failed ones: time, setup, planned and actual price, fees, result, and any rule broken. Then compare:

- Profit after all costs, and the largest fall from a peak
- The same money in a broad index fund over the same days
- Average win against average loss, not only the win rate

**Why the Reel's result proves nothing:** a fair coin gives 4 or more wins in 6 about 34% of the time. Six trades over three days cannot separate skill from luck.

### Step 6 - If the user wants to use real money [Added]

That is the user's decision, and they carry it out. Before they do, point out:

- **Whole shares.** The pack's stop-and-target (bracket) orders need whole shares, so a $50 account cannot use them on a $364 stock.
- **Stops can fail to hold the price.** In a fast move or a gap, the sale may happen well below the stop.
- **US rules changed.** FINRA replaced the $25,000 pattern-day-trader minimum on June 4, 2026, with a phase-in to October 20, 2027 ([Notice 26-10](https://www.finra.org/rules-guidance/notices/26-10)). A broker may still apply the old rule. Other countries differ.
- **Taxes.** Frequent trades can create short-term gains and wash sales in the US. A tax professional can advise.
- **Never run orders unattended**, and never set an order tool to "Always allow".

### Ready prompt [Added]

```text
Help me evaluate the trading tool at [REPO]. Do not install or run it yet.
1. Read every skill file and script. List the hosts it contacts, the keys it needs, and
   every path that could lead to an order.
2. Tell me what stops an order from being placed without my approval.
3. Help me write my test rules, then set it up for paper trading only.
4. Keep a log of every trade after costs, and compare it with an index fund.
Do not recommend trades, place real orders, or ask for my keys.
```

## 3. Tool breakdown

| Item | What it is | Watch out for |
|---|---|---|
| `day-trader-skill` | The 11-skill pack | New, one commit, one author. Stars (11.1k in the Reel) show interest, not safety or profit |
| [Alpaca MCP server](https://github.com/alpacahq/alpaca-mcp-server) [Added] | The broker's official connector | One setting separates paper from live |
| Interactive Brokers connector [Added] | Drafts orders for approval in the broker's app, according to the pack | Not verified here |
| Yahoo Finance data [Added] | Free price source used by the pack | Unofficial; can be late, wrong or cut off |

**Claims to treat with care**

- **"Make trades automatically"** does not match the pack. It asks for approval on every order, and that is a good thing.
- **"Replays every possible outcome"** is wrong. It is a random simulation.
- **"Can Claude make you rich?"** Nothing in the Reel supports a yes, and its own verdict is inconclusive.

## 4. Verification checklist

- [ ] The user has seen the loss statistics and knows this is not advice
- [ ] Every script was read, and the reviewed commit is pinned
- [ ] The account is confirmed as paper in the broker's own dashboard
- [ ] No key appears in the chat, the repository or the logs
- [ ] An order without approval was tried on paper and did not go through
- [ ] The rules were written before the first trade and not changed midway
- [ ] Results include costs, every trade, and an index fund comparison
- [ ] The number of trades planned in Step 3 was reached before any conclusion

## 5. Gaps and unclear items

- No unreadable text was needed for this skill.
- The Reel does not say whether the $50 test used real or paper money, which broker was used, what was traded, or whether fees are included.
- It includes a clip from another creator who hands the tool $500. No result for that is shown.
- The caption offers "tools" to people who comment. It is unknown whether that is more than the repository link.

## 6. Timestamped notes

Summary in my own words, not a transcript.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | Will test with $50; another creator's clip starts with $500 | "Can Claude make you rich?" |
| 00:06 | Claude can now place trades | `/trader-entry TSLA` with entry, stop and target |
| 00:10 | A free pack of 11 skills | Repository card, MIT |
| 00:16 | Paste the link and say "install skill" | Install output, then the list of 11 |
| 00:21 | One skill simulates a trade before you risk money | Time Machine, TSLA, 10,000 replays |
| 00:27 | Sets up the $50 test for three days | Budget and loss limits |
| 00:33 | Results; will continue for a week | $50.00 to $52.86, 6 trades, "inconclusive" ticked |
