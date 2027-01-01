---
playbook: SPY 0DTE Momentum Playbook
version: 14
effective: 2026-12-30
owner: Kevin
status: active
---

# SPY 0DTE Momentum Playbook (v14 = v13 + capital scaling restored)

This is the source of truth. The skill at `.claude/skills/spy-0dte-playbook/SKILL.md`
always loads the newest `spy-0dte-playbook-v*.md` in this folder. If they disagree,
this doc wins. The daily review may change at most one rule per day by writing
`v<N+1>` (never edit an older version in place) and adding a changelog entry.

Machine-readable numbers live in `claude/trading/spy0dte/config.json`. Keep it in sync
with this doc when a version bump changes a number.

## 1. Account and instruments

- Robinhood **agentic account only** (nickname "MCP", cash account). Never touch any other account.
- **Long single-leg calls and puts only.** No spreads, no short options, no equity, no margin.
- One trader only: no parallel agents placing orders.

## 2. Confluence score (Kevin's framework)

1 point per factor, scored at the trigger bar:

| # | Factor | Point if... |
|---|--------|-------------|
| 1 | Trend | Price on the trade's side of VWAP **and** 5-minute higher highs (calls) / lower lows (puts). Pass `side`, `price` and `vwap` to the engine: it removes the point when price is on the wrong side of VWAP (it never adds it) |
| 2 | Structure | Clean flag, tight range or VWAP reclaim **with a clear invalidation level** |
| 3 | Key level | Break of session high/low, prior-day high/low, or a $5 round number |
| 4 | Breadth | QQQ **and** SMH confirm the direction (for a single name: its sector ETF) |
| 5 | Volume | Trigger bar volume >= 1.5x the average of the prior 10 bars |
| 6 | Time | Entry between 06:45 and 09:00 PT (derived by the engine from the entry time, `now_pt`; never hand-scored) |

## 3. Tiers (max dollar risk per trade)

| Score | Tier | Max risk |
|-------|------|----------|
| 0-2 | none | no trade |
| 3 | T1 | $10 |
| 4 | T2 | $15 |
| 5 | T3 | $25 |
| 6 | T4 | $35 |

These are the **base** amounts, set when the account was **$896.45**. **Capital scaling (restored in v14,
Kevin 2026-12-29):** each trading day the tier caps and the daily loss limit's base and cap (Section 4) are
multiplied by `day_account / 896.45` and floored to whole dollars (`python3 engine.py tiers '{}'` prints today's
values). At $1,099.59 (factor 1.2266) that is T1 $12 / T2 $18 / T3 $30 / T4 $42, daily loss $49 + 50% of profit,
capped at $91. **End of each trading day:** read `get_portfolio` total_value after flat and set
`capital_scaling.day_account` and `set_on` in `config.json` (commit with the journal).
**Only Kevin changes the base amounts or the scaling rule.** The daily review may not change either.

## 4. Account-level limits

- **Daily loss limit** = $40 + 50% of the day's realized profit, capped at **$75** (base amounts; both are
  capital-scaled daily, see Section 3).
  Stop trading for the day once realized P&L <= -limit, or when the next trade's max
  risk would push the day past it.
- **After 2 straight losses**, the next trade is capped at T1 regardless of score.
- **Never risk more than 30% of the account** (portfolio value) on one trade.
- Log each entry's score, factors and tier, and include them in the fill message.

## 5. Morning read (06:30-06:45 PT)

1. Quote SPY, QQQ, SMH, NVDA, AMD, AVGO, TSLA, MU, IWM. Check news on any big gapper (|gap| >= 2%).
2. Wait 10-15 minutes. Do not pre-commit to a direction.
3. Trend day = SPY above VWAP with 5-minute higher highs (or the mirror for a down day).
   On a trend day, trade with the trend only.

## 6. Entries

- **Bull flag (calls):** SPY above VWAP, coiling in a range under $1.00 for 15-25 minutes
  near the session high. Buy a 0DTE call 3-4 strikes OTM (delta ~0.18-0.25, premium ~$0.35-0.45).
  Mirror for a bear flag with puts.
- **Gap and go:** in the first hour, SPY reclaims the prior-day high and holds above VWAP.
- **Single-name puts (e.g. NVDA):** only when the name is below its VWAP **and** its sector is
  red on the 5-minute chart. Never short a laggard while its sector rips. Skip if IV > 150%
  after a news gap.
- **No chase:** skip the entry if SPY is more than **$0.60** past the trigger bar's close (Kevin, 2026-12-02;
  the trader prompt used $0.40 before).

## 7. Stops and sizing

- Stop = a **structural** level (below the flag range, or below VWAP).
- Convert to an option price: `option_stop = entry_premium - delta * |entry_underlying - stop_underlying|`
  (floor at $0.01).
- Risk per contract = `(entry_premium - option_stop) * 100`.
- Contracts = floor(tier cap / risk per contract). **If that is 0, skip the trade.**
- Also respect the 30%-of-account rule (total premium at risk = entry premium x 100 x contracts).
- Never use a tight fixed-% stop on a low-delta contract.
  *2026-11-09: a 22% stop on a 0.09-delta contract was stopped out by a 45-cent wiggle.*

## 8. Exit engine (stops only move up)

- With 2+ contracts (T3/T4): sell half at +50%, trail the rest.
- Stop ladder on the option mark (gain = mark / entry - 1, using the peak mark):
  - peak +20% -> stop to entry -10% (Kevin, 2026-12-07)
  - peak +35% -> stop to breakeven (Kevin, 2026-12-07; was +20% from 12-02, v1 used +30%)
  - peak +50% -> stop locks +25%
  - peak +80% -> stop locks +40%
  - peak +100% or more -> trail at 75% of peak mark, raised in steps of >= $0.03
- Once the peak is +35% or more, take profit early on any of: 2 lower 1-minute highs after a session high; a 5-minute close
  below the 9-EMA (above, for puts); the option giving back 25% of its peak gain within 3 minutes.
- Robinhood allows one close order per contract: **cancel, confirm the cancel, then place the new stop.**
- Out by 10:30 PT unless the trend is still expanding. **Flat by 12:30 PT.**

## 9. Monitoring

- Check every 2 minutes, including near a breakout; every 1 minute only while a position is open (Kevin, 2026-12-01,
  to cut usage cost; he will decide when to return to 1-minute checks).
  Use `send_later` to wake the session between turns.
- Message Kevin on every fill, exit or stop move via NTFY. Stay silent otherwise.

## 10. Daily improvement

Scheduled task "SPY playbook daily review" (weekdays 13:23 PT) grades each trade, logs lessons in
`claude/research/journal/spy-0dte/lessons.md`, and makes **at most one** evidence-backed rule change
per day as a new version of this doc. It never changes tier dollar amounts.

## Changelog

- **v14 (2026-12-29, Kevin): capital scaling restored.** Kevin: "It's time to place larger trades that reflect
  the true current account size starting tomorrow." The v8 rule returns unchanged (base $10/$15/$25/$35 and
  $40/$75 at $896.45, scaled daily by closing account value, floored to whole dollars). Effective 2026-12-30:
  $12/$18/$30/$42, daily loss $49/$91. Nothing else changes.

- **v13 (2026-12-22, daily review):** the engine checks the VWAP half of the Trend factor. With `side`, `price`
  (SPY at entry) and `vwap` passed to `score`/`size`, Trend is forced off when price is on the wrong side of VWAP.
  It never adds the point. Evidence: 2026-12-22 trade 3 (SPY 729C 3x @ 0.23, 08:43 PT) was logged 6/6 T4 with
  "trend". SPY was ~726.9, under session VWAP ~727.23 (from 5-minute bars), and below the session's lower highs (728.79).
  Correct score at most 5/6 T3 ($25): 2 contracts at $10 = $20 risk instead of 3 at $30, so the loss was $30
  instead of $20. No other rule changes.

- **v12 (2026-12-18, daily review):** the Time factor is computed by the engine from the entry time
  (`now_pt` in `score`/`size`) and overrides any hand-entered value. Evidence: 2026-12-17 trade 4 (SPY 719C,
  fill 09:09:51 PT) was logged 6/6 T4 with "time" scored after the 09:00 cutoff. Correct score 5/6 T3 ($25):
  1 contract at $14 risk instead of 2 at $28, so the loss was $28 instead of $14. No other rule changes.

- **v11 amendments (Kevin, 2026-12-01/02), applied in place:** checks every 2 minutes (1 minute with an open
  position) to cut cost; no-chase limit $0.60; breakeven step at peak +20% instead of +30%, "until we start locking
  in profits again" (12-01 trade 1 peaked at +20% and still lost $23). Kevin decides when any of these change back.
  12-07 (from 12-08): Kevin, "I don't want winners to get stopped out at breakeven on a normal pullback." The +20%
  step now moves the stop to entry -10%; breakeven waits for peak +35%; the early take-profit triggers apply only
  once the peak is +35%. Evidence: on 12-02 and 12-03 the +20% breakeven step scratched trades that peaked at +27%.

- **v11 (2026-12-01, Kevin): full revert to v1.** Kevin: "It's time to go back to the very first system of inception."
  Evidence: v1-v7 (2026-11-10 to 11-20) netted +$437 on 18 exits (10 wins). v8-v10 (11-23 to 12-01) netted -$180
  on 12 exits (0 wins). This text is v1 word for word. Everything added in v2-v10 is removed:
  - QQQ (SPY only again, 1 open position);
  - the 1DTE shadow twins and the low-delta paper test;
  - the structural-close exit;
  - capital scaling (tiers are the flat $10/$15/$25/$35 again);
  - the daily reset of the 2-loss streak;
  - the v2-v4 and v10 exit tweaks.
  Safety mechanics in the trader prompt are kept because they are Robinhood mechanics, not strategy:
  cancel/confirm before each new stop, and treating a rejected stop move as a stop hit.

- **v1 (2026-11-09):** Initial version from Kevin's playbook. Includes the 2026-11-09 lesson on fixed-% stops on low-delta contracts.
