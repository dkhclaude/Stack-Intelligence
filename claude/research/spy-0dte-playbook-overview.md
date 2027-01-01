# SPY 0DTE Momentum Playbook: Project Overview

*Written 2026-12-14. Results run through 2026-12-11.*

This is a self-contained summary for an outside reviewer. Account numbers, email addresses, alert channels and other private details have been left out.

---

## 1. What this project is

An AI agent (Claude, running in Anthropic's cloud) trades **SPY same-day-expiry (0DTE) options** with no one watching. It trades a small Robinhood cash account set aside for agent trading, referred to here as ••0560, which was worth about **$1,156 on 2026-12-11**.

The owner, Kevin, writes the rules. The agent follows them, keeps a journal of every decision, and runs a daily review. Only Kevin changes the dollar risk amounts.

**Hard constraints (never broken):**
- Only the agent-trading account. Kevin's other brokerage account is never touched.
- **Long single-leg calls and puts only.** No spreads, no selling options, no stock, no margin, nothing held overnight.
- One trader at a time. No parallel sessions placing orders.
- Every entry, exit and stop move sends Kevin a phone notification. Otherwise the agent stays silent.

---

## 2. Daily schedule (Pacific time, weekdays)

| Time | What happens |
|---|---|
| 06:20 | A long-lived "supervisor" session starts a fresh **trader** session for the day. It checks at 06:36 that the trader is running and replaces it once if it isn't. |
| 06:30–06:45 | **Morning read.** Quote SPY, QQQ, SMH, NVDA, AMD, AVGO, TSLA, MU and IWM, and check news on big gappers. No direction is decided in advance. |
| 06:45–10:15 | **Scanning window.** Checks every 2 minutes, and every 1 minute while a position is open. Each check reads every 1-minute bar since the previous check, so a signal that fired between checks is still caught. |
| 10:15 | No new entries after this. |
| 10:30 | Exit open trades unless the trend is still expanding. |
| 12:30 | **Must be flat.** |
| 13:23 | A **review** session grades each trade, writes lessons, and may make at most one evidence-backed rule change. |
| 13:45 | A **handoff** session emails a read-only daily summary to a family member. It never touches orders. |

Each job runs as its own short-lived session so that context and cost stay small. The 2-minute check interval was chosen to keep cost down: 1-minute checks cost about $10 per weekday.

---

## 3. Entry rules

### 3.1 Confluence score (0–6)

Each factor scores 1 point, judged at the trigger bar:

| # | Factor | Point if… |
|---|---|---|
| 1 | Trend | SPY is on the trade's side of VWAP **and** the 5-minute chart makes higher highs (calls) or lower lows (puts). |
| 2 | Structure | A clean flag, tight range or VWAP reclaim **with a clear invalidation level**. |
| 3 | Key level | A break of the session high/low, the prior-day high/low, or a $5 round number. |
| 4 | Breadth | QQQ **and** SMH confirm the direction. |
| 5 | Volume | The trigger bar's volume is at least 1.5× the average of the prior 10 bars. |
| 6 | Time | Entry between 06:45 and 09:00 PT. |

### 3.2 Setups

- **Bull flag (calls):** SPY above VWAP, coiling in a range under $1.00 wide for 15–25 minutes near the session high, then a 1-minute close through the range. The **bear flag** with puts is the mirror image.
- **Gap and go:** in the first hour, SPY reclaims the prior-day high and holds above VWAP.
- **Trend days:** when SPY is above VWAP with 5-minute higher highs (or the mirror), trade only with the trend.
- **No chase:** skip the entry if SPY is already **more than $0.60 past the trigger bar's close**. This was raised from $0.40 on 12-02.

### 3.3 Contract choice

- A 0DTE SPY option 3–4 strikes out of the money, **delta about 0.18–0.25**, premium about $0.35–0.45.
- If the stop doesn't fit the risk budget, **skip the trade**. Never drop to a lower-delta contract to make it fit.
- The order is a limit at the ask. If it isn't filled within 20–30 seconds, cancel it and confirm the cancel.

---

## 4. Sizing and risk

### 4.1 Risk tiers (maximum dollars at risk per trade)

| Score | Tier | Max risk |
|---|---|---|
| 0–2 | none | no trade |
| 3 | T1 | $10 |
| 4 | T2 | $15 |
| 5 | T3 | $25 |
| 6 | T4 | $35 |

### 4.2 Stop and contract count

- The stop is a **structural** level on SPY: below the flag range or below VWAP, mirrored for puts.
- It is converted to an option price with delta:
  `option_stop = entry_premium − delta × |SPY entry − SPY stop|` (floor $0.01)
- Risk per contract = `(entry_premium − option_stop) × 100`.
- Contracts = `floor(tier cap ÷ risk per contract)`. **If that is 0, skip the trade.**
- Never use a tight fixed-percentage stop on a low-delta contract. On 11-09, a 22% stop on a 0.09-delta contract was hit by a 45-cent wiggle.

### 4.3 Account-level limits

- **Daily loss limit:** $40 + 50% of the day's realized profit, capped at $75. Trading stops once it is hit, or when the next trade's risk could breach it.
- **Losing streak:** after 2 straight losses, the next trade is capped at T1 ($10) whatever its score. The streak carries across days.
- **At most 30% of the account** in one trade's premium.
- **One open position** at a time.

---

## 5. Exit engine (stops only move up)

A protective stop-market order goes in right after every fill. The stop is raised on a ladder based on the option's **peak** mark (gain = peak mark ÷ entry − 1):

| Peak gain | Stop moves to |
|---|---|
| +20% | entry −10%: most of the risk is cut, but a normal pullback has room |
| +35% | breakeven |
| +50% | lock +25% |
| +80% | lock +40% |
| +100% or more | trail at 75% of the peak mark, raised in steps of at least $0.03 |

- **Scale out:** with 2 or more contracts, sell half at +50% and trail the rest.
- **Early take-profit:** once the peak is +35% or more, exit on any of these:
  - 2 lower 1-minute highs after a session high;
  - a 5-minute close through the 9-EMA;
  - the option giving back 25% of its peak gain within 3 minutes.
- **Broker mechanics:** Robinhood allows only one closing order per contract, so every stop move is *cancel → confirm the cancel → place the new stop*. If a stop move is rejected because the price is already through it, that counts as a stop hit and the position is closed.

*Recent change (Kevin, effective 12-08): this step used to be "+20% → breakeven". On 12-02 and 12-03 it closed two trades at exactly $0 after they peaked at +27% and pulled back normally. The two-step version (entry −10%, then breakeven at +35%) gives winners more room. The trade-off is that a +27% peak that really fades now loses about $3 instead of $0.*

---

## 6. Software

- **`engine.py`** is deterministic Python for the score, sizing and stop ladder (`next_stop(entry, peak_mark, current_stop)`). The agent calls it for every decision instead of doing the math in its head. It has 27 unit tests.
- **`config.json`** holds all the numbers: tiers, ladder, trail, limits and time windows.
- **`notify.py`** sends the phone notifications and logs each one to the journal.
- **Prompts** cover the trader, supervisor, review and handoff sessions. A written spec is the source of truth, and the prompts and config follow it.
- **Journals:** one JSONL file per day records every check, skip with its reason, fill, stop move and exit, plus a `lessons.md` file with graded reviews.

---

## 7. Version history

| Period | Version | What happened |
|---|---|---|
| 11-10 → 11-20 | v1–v7 | The original system plus small tweaks. **+$437 net** on 18 exits (10 wins). |
| 11-23 → 12-01 | v8–v10 | Added QQQ as a second underlying, capital-scaled tiers, a daily streak reset, a structural-close exit and paper "shadow" tests. **−$180** on 12 exits (0 wins). |
| 12-01 | **v11** | Kevin reverted everything to **v1 word for word**: "It's time to go back to the very first system of inception." |
| 12-01 → now | v11 + amendments | 2-minute checks (to cut cost); chase limit $0.60; staged breakeven (§5). |

Lesson so far: every extra rule added during the hot streak made results worse. The simple v1 rules did best.

---

## 8. Results (realized P&L from the journals, ••0560)

| Date | Trades | P&L | Notes |
|---|---|---|---|
| 11-10 | 2 | +$51 | v1, 2 wins |
| 11-11 | 3 | +$37 | |
| 11-12 | 1 | +$20 | |
| 11-13 | 0 | $0 | |
| 11-16 | 0 | $0 | |
| 11-17 | 2 | +$164 | biggest day, one win +$166 |
| 11-18 | 0 | $0 | |
| 11-19 | 1 | +$105 | |
| 11-20 | 3 | +$60 | |
| 11-23 | 2 | −$22 | v8 starts |
| 11-24 | 0 | $0 | |
| 11-25 | 0 | $0 | |
| 11-27 | 2 | −$30 | |
| 11-30 | 1 | −$18 | |
| 12-01 | 3 | −$44 | score-5 breakouts kept failing |
| 12-02 | 4 | −$3 | v11 day 1; the old +20% breakeven step scratched a +27% peak |
| 12-03 | 1 | $0 | breakeven scratch after a +27% peak |
| 12-04 | 0 | $0 | |
| 12-07 | 1 | −$9 | |
| 12-08 | 1 | −$9 | first day of the staged breakeven |
| 12-09 | 1 | +$21 | early take-profit on a give-back |
| 12-10 | 1 | +$26 | early take-profit after a +68% peak |
| 12-11 | 3 | +$20 | one +$53 winner rode the ladder to the 75% trail |

**Totals:**
- Since inception (11-10 → 12-11): about **+$369**.
- v11 only (12-02 → 12-11): **+$46** over 8 trading days.
- Account value about **$1,156** at the 12-11 close.

---

## 9. Open questions for a reviewer

1. **Score-5 breakouts on choppy days** lost 6 of 6 times around 12-01. Should there be a chop filter, such as a narrow opening range or VWAP crossed several times? The daily review held off until there are more v11 days of data.
2. **Staged breakeven:** is entry −10% at +20%, then breakeven at +35%, the right balance for 0.20-delta 0DTE options? Or should the stop step be keyed to SPY structure instead of option premium?
3. **Check frequency:** 2-minute checks miss fast spikes (on 12-02 a +44% peak fully reversed between checks). Is there a cheaper way to catch spikes, such as resting broker alerts, than checking every minute?
4. **Sample size:** with 1–3 trades a day, how many days are needed before a rule change is statistically meaningful?
5. **Early take-profit vs. trail:** the 12-09 and 12-10 winners exited early on give-back signals (+$21 and +$26), while 12-11's winner trailed to +$53. Are the early-exit triggers leaving money on the table?
