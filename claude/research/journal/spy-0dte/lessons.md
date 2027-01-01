# SPY 0DTE playbook - lessons log

Appended by the daily review (weekdays 13:23 PT). Newest at the bottom.

## 2026-11-09 (seeded from playbook v1)

- A 22% fixed stop on a 0.09-delta contract was stopped out by a 45-cent SPY wiggle.
  Lesson: stops come from structure, converted to option price with delta, and size adjusts to fit the tier cap.

## 2026-11-10 — 2 trades, 2 wins, +$51 (fees ~$0.16) — playbook v1

Robinhood cross-check: all four fills match the journal (754C 0.62→0.86, 744P 0.48→0.75). Kevin separately sold XBI and NTRA equity in this account (not agent-initiated).

| # | Contract | Score / tier | Factors | Entry → exit | P&L | Process grade | Outcome |
|---|----------|--------------|---------|--------------|-----|---------------|---------|
| 1 | SPY 754C | 6/6 T4 ($35) | trend, structure, key_level, breadth, volume, time | 0.62 → 0.86 | +$24 | **B+** | Good |
| 2 | SPY 744P | 5/6 T3 ($25) | trend, structure, breadth, volume, time | 0.48 → 0.75 | +$27 | **B-** | Good |

**Trade 1 (754C).** Entry was textbook: 06:56 break of the 749.60 session high on 1.4x volume with QQQ/SMH at new highs, VWAP reclaim, structural stop below VWAP sized by the engine ($32 vs $35 cap). Minor: premium 0.62 was above the 0.35–0.45 guideline (delta 0.21 was in range). Ladder was followed exactly (+85% peak → stop 0.87). The stop_market was hit by a one-minute SPY wick to 750.63 and the option was back at 1.05 a minute later — the rule, not the execution, cut the winner. One sample; logged, not acted on yet.
*Lesson:* a tight option-price lock on a 0.2–0.3 delta 0DTE is vulnerable to 1-minute noise. Watch for a second instance before changing the ladder.

**Trade 2 (744P).** Entry valid but generous: volume factor was barely met (42,970 vs 42,323 needed), structure credited for a VWAP loss after an opening-range chop. Correctly skipped the 745P whose stop didn't fit and took the 744P. Ladder followed (0.27 → 0.60 → 0.79 trail). The early-exit signal (2 higher 1m lows after the 746.00 LOD) was valid, but execution was poor: cancelled the 0.79 stop, then sent a 0.89 limit at a stale bid; bid fell to 0.74 within ~10 s; sold at market 0.75 — $0.04 below the cancelled stop and ~25 s unprotected.
*Lesson:* after the cancel confirms, exit with a market/marketable order. → **Rule change v2.**

**Missed / skipped.**
- 09:37 SPY broke the 745.87 LOD on 70k volume with breadth confirming; the send_later check fired ~6 min late (checks ran 2–6 min late from ~09:35), so the entry was missed and correctly not chased.
- Many stand-asides in 08:00–10:15 chop were correct (SPY repeatedly held its LOD while QQQ/SMH made new lows).
- Yesterday (11-09) the 10:20 self-imposed cutoff was followed by the real breakout to 755.42 — the cutoff was not a playbook rule; dropped today.

**Rule change:** v2 — discretionary exits use a market/marketable order immediately after the stop cancel confirms (evidence: trade 2). No dollar amounts, limits or tiers changed.

## 2026-11-11 — 3 trades, 2 wins / 1 loss, +$37 — playbook v2

Robinhood cross-check: all 7 fills match the journal (760C 0.25→0.39; 761C x3 0.30→0.21; 761C x2 0.30→0.58 (1) / 0.52 (1)). Kevin deposited $300 after the session.

| # | Contract | Score / tier | Factors | Entry → exit | P&L | Process grade | Outcome |
|---|----------|--------------|---------|--------------|-----|---------------|---------|
| 1 | SPY 760C x1 | 4/6 T2 ($15) | trend, structure, breadth, time | 0.25 → 0.39 | +$14 | **B** | Good |
| 2 | SPY 761C x3 | 5/6 T3 ($25) | trend, structure, key_level, breadth, time | 0.30 → 0.21 | −$27 | **C** | Bad |
| 3 | SPY 761C x2 | 5/6 T3 ($25) | trend, structure, key_level, breadth, time | 0.30 → 0.58 / 0.52 | +$50 | **A−** | Good |

**Trade 1 (760C).** Valid breakout/retest entry, stop below the 757.05 retest, sized by the engine ($11 of $15). Ladder followed (BE → 0.31 → trail 0.39 at 75% of 0.525). The trail was hit by a 1-minute SPY dip to 758.21 and the option was back at 0.415 a minute later — third straight day a ladder/trail stop was taken by a one-minute wick (11-10 754C, 11-11 760C, and now arguably the 761C#2 runner, though that one exited on a real pullback). Still within the rules; keep collecting evidence on the trail width before changing it.

**Trade 2 (761C x3).** Entry was honest (QQQ/SMH at new highs; volume 1.2x correctly scored 0) and the limit was not chased. Two process faults: (a) the stop was placed at SPY 758.80, just under the 758.85 breakout level, instead of below the base low 758.62 — SPY retested exactly 758.62, stopped the trade, then ran to 761.02; (b) the limit filled ~90 s before the next check, so the position sat without a stop for ~90 s.
*Lesson:* the stop goes below the base, not under the breakout. → **Rule change v3.** Operationally: after placing an entry limit, re-check the order within the same turn (done on trade 3).

**Trade 3 (761C x2).** Waited for SPY to reclaim and close above the prior high with QQQ/SMH at new highs; stop below the 758.965 higher low; stop placed 8 s after the fill. Ladder executed exactly with cancel-confirm-replace each time: BE at +35%, scaled 1 at +93% (market, 0.58), runner stop 0.42 → 0.49 → 0.52, exited at 0.52 on the pullback from 760.62. Minor: the scale-out rule triggers at +50% but the check landed at +78% — 1-minute polling granularity, worked in our favor this time.

**Skipped.** 08:26 HOD break (score 4, 761C sized 0; the only fit was a 0.12-delta 762C at a whole-premium stop — correctly not contract-shopped). 09:22 SPY 761 break (score 4, volume 1.44x) — also untradeable: buying power $8.91 because same-day sale proceeds don't settle in a cash account. Kevin's $300 deposit arrived after the 10:15 cutoff.

**Rule change:** v3 — initial stops go below the base/flag low (or latest higher low) with a $0.05 buffer, never just under the breakout level; size down or skip if it doesn't fit (evidence: trades 2 vs 3). No dollar amounts, limits or tiers changed.

## 2026-11-12 — 1 trade, 1 win, +$20 — playbook v3

Robinhood cross-check: both fills match the journal (764C 0.49 -> 0.69 stop). Account $876.54 after Kevin's $300 deposit.

| # | Contract | Score / tier | Factors | Entry → exit | P&L | Process grade | Outcome |
|---|----------|--------------|---------|--------------|-----|---------------|---------|
| 1 | SPY 764C x1 | 5/6 T3 ($25) | trend, structure, key_level, breadth, time | 0.49 → 0.69 | +$20 | **A−** | Good |

**Trade 1 (764C).** Entry was a textbook pullback-to-structure: after the 07:57 trend leg, SPY pulled back to 759.98, held above the 759.6–760.0 breakout zone, and turned up with QQQ/SMH (08:05). v3 stop below the pullback low (759.93); engine sized 1 contract ($21 risk). The limit was checked 20 s after placing; the stop went in 18 s after the fill. Volume was correctly scored 0. Management: the 08:12 check fired ~3 min late and saw 0.955, but the option had closed at **1.02 at 08:11** (option historicals). Under the ladder the stop should have been the 75% trail (0.76), not the +40% lock (0.69); the exit came at 0.69 vs ~0.76 available. Replay check: a looser ladder would not have helped. The option rebounded to 1.04 at 08:20, then fell to 0.22 by 08:41.
*Lesson:* late checks understate the peak; read the bars since the last check. → **Rule change v4.**

**Skips (all correct by the rules).** 06:51 break (score 4, $33/contract stop vs $15 cap); 07:54 762C limit cancelled unfilled as the option ran 0.42 → 0.52 (no chase, no resting entry; this avoided the 11-11 unprotected-fill problem); 07:57–08:00 legs extended > $1 from structure; 08:20–08:23 double top at 763.0 on light volume; 08:47 bounce score 4 with QQQ/SMH diverging; 08:53 score 3 (761.19 is not a qualifying key level); 09:00–10:07 dead chop. Missed upside was real (SPY ran 757.8 → 763.0), but each skip followed the score/size rules. Rechecking the "wicked ladder" pattern with option bars shows the ladder protected gains today, so the earlier wick pattern is now weaker evidence than it looked.

**Rule change:** v4: the ladder peak mark includes the highest 1-minute option close since the previous check. No dollar amounts, limits or tiers changed.

## 2026-11-13 — no trades, $0 — playbook v5 (first SPY + QQQ day)

Robinhood cross-check: no option orders on 759470560 today; account $896.45 cash, flat. Journal summary matches.

**No trades.** Nothing to grade on process vs outcome. Skips, each checked against the rules:
- 08:21 QQQ LOD break (1.66x): reversed at once, and the check fired late anyway.
- 08:51 SPY put: score 3, stop ~$26 > $10 → 0 contracts.
- 09:06 VWAP reclaim: seen at 09:10 as a chase, and its risk didn't fit T2. It failed 09:11–13.
- 09:15 breakdown: 0.85x volume.
- 09:26 QQQ: score 3, ~$37 risk.
- 09:35 SPY call: score 4, $16 risk vs the $15 cap. It double-topped and would have stopped out at 09:39 for about −$16, so the cap protected the account.
- 10:02 SPY/QQQ breakdown: score 4, 2.0x volume, reclaimed at 10:03 before the late check ran.

**What cost opportunity was operational, not the rules.** The Robinhood 502 outage (06:20–07:12) covered most of the trend-down open (SPY 760 → 747.9). MCP disconnects made checks fire 3–22 min late all morning. After 09:13 the market was VWAP chop, where structural stops were mostly wider than the T1/T2 caps — the playbook correctly stood aside.

**Evidence to keep collecting (no change today):** whether late check-ins should get a "trigger bar must be ≤ 1 bar old" rule spelled out in the spec (it was applied by judgment at 09:10 and 10:05).

**Rule change:** none (no trades — per the review spec, no rule change). No dollar amounts, limits or tiers changed.

## 2026-11-16 — no trades, $0 — playbook v6 (Phase A day 1)

Robinhood cross-check: no option orders and no positions on 759470560; account $896.45 cash, flat.

**No trades and no shadow pairs. The cause was the weekly Claude usage limit, not the rules.**
- The morning read (gap down) and four checks ran normally from 06:46 to 07:01 PT, with nothing triggering in the opening-range chop.
- At 07:02 PT the account hit its **7-day Claude usage limit** (API 429 `usage_limit_reached`; extra usage disabled: `out_of_credits`). The 07:01 check died before it could re-arm, and nothing ran until the limit reset at 04:00 UTC on 11-17.
- SPY broke its opening-range low within minutes and trended down all day: 746.6 → 743.3 by 07:30, a low of 738.07 and a close near 740. QQQ fell 666.6 → 660.5.
- The put setup in the 07:01 check prompt very likely fired, so this was a missed opportunity.
- Nothing was left unprotected, because no position was open.

**Lesson (operational):** each check ran inside one very long conversation and re-read about 490k tokens of history, roughly $0.47 at list price per check. That burned the weekly allowance. The fixes are a fresh session per trading day (about 20x less usage per check), a morning usage check with an NTFY warning, and extra-usage credits as a backstop. Proposed to Kevin; none of this is a playbook rule.

**Rule change:** none (no trades). No dollar amounts, limits or tiers changed.

## 2026-11-17 — 2 trades, +$164 — playbook v6 (Phase A day 2)

Robinhood cross-check: 4 filled option orders on 759470560 match the journal (729P buy 0.94 / stop-sell 2.60; 739C buy 0.66 / sell 0.64). Account $896.45 → $1,060.27 cash, flat, no open orders.

**Trade 1 — SPY 11/17 729P x1, 0.94 → 2.60, +$166. Score 6/6, T4 ($35). Grade: A (process A, outcome A).**
Put on the breakdown with all six factors, sized by the engine to 1 contract, structural stop above the lower high (option 0.71). The ladder was followed with cancel → confirm → replace on each move (1.61 → 1.94 → 2.61, peak 3.49), and the 75% trail took the exit at 2.60. An earlier score-6 attempt (730P, 07:31) went unfilled and was cancelled and confirmed without chasing. The process was right.
*Lesson:* the ladder did its job on a fast leg. No change.

**Trade 2 — SPY 11/17 739C x1, 0.66 → 0.64, −$2. Score 4/6 (trend, structure, key_level, breadth; volume and time missed), T2 ($15). Grade: B (process B, outcome neutral).**
- *Right:*
  - It was a continuation entry after the 09:05 news impulse: the flag held above 733.37, the pullback low was 733.74, and the close at 734.41 was above the flag.
  - The score was honest. Volume was 1.25x, not counted.
  - The engine gave exactly $15 risk for 1 contract. The stop went in 9 s after the fill.
  - When SPY closed below the 733.69 structural level (733.61, then 733.41), I exited on the underlying close. The option stop had not fired: delta drifted 0.21 → 0.19 and the option held 0.63 against a 0.51 stop. That turned a likely −$15 into −$2.
- *Wrong:*
  - The fill NTFY was journaled but **not sent** on the first try, because NTFY_TOPIC was unset in the environment. It was re-sent with the topic about 1 minute later.
  - The exit limit was $0.01 through the bid, not the ≥ $0.05 that Section 8 requires. It still filled at 0.64.
  - Entering near the top of a range that had just rejected was a marginal location.
- *Lesson:* the delta-converted option stop is only an estimate of the structural level. When the underlying closes through the level, the setup is broken whatever the option shows. → **Rule change v7.**

**Skips.** Each skip followed the rules:
- 07:10, 07:16–18, 08:22, 08:30–32
- 08:37: size 0
- 08:51: whipsaw
- 08:55: no volume, size 0
- 09:03: call rejected at 731.15
- 09:08: impulse with no flag
- 09:19: chase $0.43 > $0.40
- 09:39–10:14: no-volume probes of 731.2–731.7

**Operational misses:**
- Three valid triggers (08:45, 08:58, 09:17) fired between 2–3 min checks and were missed or became chases.
- Usage reached 87% of the 5-hour window by 10:15. Checking every minute is not affordable in this session.

**Phase A shadow:**

| Pair | Live 0DTE | 1DTE twin | Twin result | Fit tier? |
|---|---|---|---|---|
| #1 | +$166 | 725P 11/18 | +$149 | Yes |
| #2 | −$2 | 743C 11/18 | −$1 nominal | No ($16 > $15), 0 contracts |

Running tally: 2 paired signals, twin fit 1/2, live +$164 vs twin (fit only) +$149.

**Follow-ups (not rule changes):**
- Give `notify.py` a default topic so a missing env var cannot silence a fill alert.
- Kevin's pending decision on extra usage credits vs. permission rules for fresh sessions.

**Rule change:** v7. Section 7 adds a structural-close exit: exit when a completed 1-minute underlying close is beyond the structural stop, even if the option stop hasn't triggered. No dollar amounts, limits or tiers changed.

## 2026-11-18 — no trades, $0 — playbook v7 (first fresh-session trader day)

Robinhood cross-check: 1 option order on 759470560: an SPY 11/18 723P limit at 0.73 (08:18 PT), cancelled with nothing filled. No fills, no positions. The journal matches.

**No trades.** Nothing to grade on process vs outcome. The one entry attempt went by the rules:
- 08:16 SPY put on a new low with QQQ and SMH confirming: score 5, T3.
- The limit order at the ask didn't fill; the ask ran to 0.83 within about 6 s.
- The order was cancelled and the cancel confirmed. SPY was more than $0.40 past the trigger, so no chase.

**Skips (13).** All by the rules, and most were size 0. A delta-0.17-0.20 contract with a structural stop 1.25-1.9 points away risks $25-37 per contract, which is over the T1 ($10) and T2 ($15) caps and sometimes the T3 ($25) cap. Other skips were failed breaks that closed back inside within a minute (07:33, 07:49, 08:21) or had no breadth or volume. SPY drifted lower all morning (733.4 → about 727) in small legs without clean bases.

**Operational:**
- **Fresh-session trader worked:**
  - started 06:21, checked every minute 06:45-09:30, pushed its journal, and wrote the end-of-day summary at 10:15;
  - the launcher's 06:32 and 08:00 checks passed.
- **Usage:** the 5-hour window still hit 100% at about 09:52 PT, and the rest of the session ran on extra usage. Weekly usage is now 47%. The trader's per-check cost grew as its context grew (about $0.16 → $0.20 per check).
- **1DTE shadow, overnight:** both 11-17 twins gapped hard against their entries at today's open: 725P 2.05 → 0.67 and 743C 1.41 → 0.60. That confirms the overnight risk budget of $0.

**Evidence to keep collecting (no change today):**
- How often a structural stop × delta 0.20 is too big for T1/T2: 6 of 13 skips today.
- If it keeps happening, the candidate change is to prefer delta 0.12-0.15 when the stop is wide. That is a contract-choice change, not a dollar-amount change.

**Rule change:** none (no trades, per the review spec). No dollar amounts, limits or tiers changed.

## 2026-11-19 — 1 trade, +$105 — playbook v7

Robinhood cross-check: 2 filled option orders on 759470560 match the journal (SPY 11/19 725P buy 1.12 at 07:28; trailing stop_market sell 2.17 at 07:42). Robinhood realized P&L for the day: +$105.

**Trade 1: SPY 11/19 725P x1, 1.12 → 2.17, +$105. Score 5/6 (trend, structure, key_level, breadth, time; volume missed), T3 ($25). Grade: A (process A, outcome A).**

What went right:
- Clean bear-flag break: the 07:25 close at 730.53 was below the 731.245 base low, with QQQ and SMH confirming.
- Structural stop above the 732.18 lower high (SPY 732.23), converted with delta 0.227: $23 of risk, fits T3.
- Engine size was 1 contract. The stop and the fill NTFY went out right after the fill.
- The ladder was followed exactly, with cancel → confirm → replace and an NTFY each time:
  - 0.89 → 1.40 (+50% lock)
  - 1.40 → 1.57 (+80% lock)
  - 1.57 → 2.18 (75% trail of the 2.91 peak)
- It filled at 2.17, 1 cent under the stop.

What went wrong: nothing in the process.

*Lesson:* the 75% trail locked in +94% on a fast leg. The option then gave back further as SPY bounced 07:42-07:50.

**1DTE shadow (pair #3):** the SPY 11/20 721P twin fit T3 (risk $24). It peaked at only +87%, so it stayed on the +40% lock and exited at 2.74: +$78 vs live +$105.

Running tally:
- 3 pairs: live +$269 vs twin (fit only) +$227
- the twin fit its tier in 2 of 3 pairs

**Skips (11):** all by the rules.
- **Size 0 / no base:** the 08:51-08:53 impulse flushes, where the nearest structural stop was 2.9-3.4 points away.
- **No chase:** the 07:17 and 09:03 breaks were more than $0.40 past their triggers.
- **Failed breaks:** 07:14 and 07:51.

SPY trended down hard after the trade (731 → 719), mostly in single-bar flushes with no base. The playbook stands aside in that kind of move by design.

**Operational:**
- **Late scheduler wakes:** two of the 1-minute checks fired late, by about 3.5 min (07:14) and 1.7 min (07:17). The 07:14-07:15 SPY + QQQ breakdown on 154k/170k volume was missed as a chase because of it.
- **Usage:** the 5-hour window was at 80% by 08:59 and the weekly at 60% (one alert sent). Extra usage is allowed, so trading continued.

**Evidence to keep collecting (no change today):**
1. **Wide structural stops.** Two days of size-0 skips where the stop × delta 0.20 was more than the cap: 6 of 13 on 11-18, and 4 of 11 today. The candidate change is a lower-delta contract (0.12-0.15) when the structural stop is more than 1.2 points. It is not adopted yet: there's no replay of how those lower-delta contracts would have done, and impulse flushes with no base are exactly what the structure factor is meant to filter out.
2. **Scheduler lateness.** It cost one signal today. That's infrastructure, not a playbook rule.

**Rule change:** none. Today's single trade followed the rules exactly, and the open questions need replay evidence first. No dollar amounts, limits or tiers changed.

## 2026-11-20 — 3 trades, +$60 — playbook v7

Robinhood cross-check: 7 filled option orders on 759470560 match the journal:
- 724C x1: 1.07 → stop 0.89
- 695P x3: 0.61 → 1@1.00, 2@0.91
- 690P x1: 0.55 → stop 0.34

Robinhood realized P&L for the day: +$60 (4 closing fills). Flat at close.

**Trade 1: SPY 11/20 724C x1, 1.07 → 0.89, −$18. Score 5 (volume missed), T3. Grade: B+ (process B+, outcome loss).**
- Right: a reclaim of the prior-day low (715.65) and the high of day on a gap-down open, with QQQ and SMH confirming. Delta 0.208 was in the spec. Stop below the 715.64 pullback low (SPY 715.59), $18 of risk. The stop was placed immediately.
- Wrong: the stop was only 0.84 points under entry, against a 2-point 1-minute range on a gap day. SPY tagged 718.29, then reversed through the stop within a minute. It was a legitimate structural level, but a thin one. The option's peak was +21%, under the +30% breakeven step.
- *Lesson:* on gap days with wide 1-minute bars, a sub-1-point structural stop is noise-level. This is evidence for the existing rule against chasing thin bases, not for a new rule.

**Trade 2: SPY 11/20 695P x3, 0.61 → 1@1.00 + 2@0.91, +$99. Score 6, tier T4 capped at the $22 of daily room left. Grade: B (process B, outcome A).**
- Right:
  - A flag break below 705, with all six factors.
  - Size capped by the remaining daily loss room ($40 limit − $18 = $22), exactly as Section 4 requires.
  - Breakeven at +30%, the +25% lock at +50%.
  - Scaled out half at +50% per Section 8, then took the early profit on a 25%-of-peak give-back within 3 minutes.
- **Rule deviation:** the contract was delta 0.139. Section 6 specifies delta ~0.18-0.25, and the trader's own 06:56 skip note said so ("would need d~0.10, outside the 0.18-0.25 spec"). The lower delta is what let 3 contracts fit the $22 room with a 0.46-point stop. It worked this time, but it was not a playbook choice.

**Trade 3: SPY 11/20 690P x1, 0.55 → 0.34, −$21. Score 5 (time missed), T3. Grade: C+ (process C+, outcome loss).**
- Right: the 700-round / low-of-day break had QQQ and SMH confirming. Structural stop at 701.19. The stop order was placed immediately.
- Wrong:
  - **Delta 0.13 again, outside the 0.18-0.25 spec.**
  - At low delta the option bled from theta while SPY chopped 699-701 for 20 minutes. The option stop (0.34) filled even though the structural level (701.19) was never hit. A low-delta 0DTE contract loses value from time alone, so a delta-converted stop acts like a time stop.
  - It came 9 minutes after the 09:30 cadence change, at a level (700) that had already been broken and reclaimed twice.
- *Lesson:* the two low-delta trades netted +$78 (+$99 −$21), but the 690P shows the cost. A low-delta contract's stop gets hit by theta, not by price structure. This needs Kevin's decision, not a quiet drift in practice.

**1DTE shadow (pairs #4-6):**

| Pair | Live | 1DTE twin | Twin fit? |
|---|---|---|---|
| 724C | −$18 | 729C −$28 (gapped through stop in the simulation) | yes |
| 695P | +$99 | 682P −$12 (wick stop-out: 0.46-point stop at delta 0.13 was inside 1-minute noise) | yes, 2 contracts |
| 690P | −$21 | 677P −$21 | yes |

Running tally:
- 6 pairs: live +$329 vs twin (fit only) +$166
- the twin fit its tier in 5 of 6 pairs
- 1DTE did worse than 0DTE on 3 of the 5 comparable pairs this week

**Skips (25) and operational:**
- Most skips were size 0: wide structural stops on a 40-point trend-down day (SPY 716 → 699), mostly made of single-bar flushes.
- The 07:44 SPY setup did fit the risk limit (stop 708.99, about $15). It was missed because send_later rounded a 1-minute re-arm to about 2 minutes (armed 07:44:43, fired 07:46:57).
- Several more checks fired 1.7-3.7 minutes late.
- Usage: the 5-hour window hit its limit and ran on extra usage; weekly usage was at 67% by the open. The trader session's connection restarted 4 times, and it recovered each time.

**Rule change: none.** Evidence for a lower-delta option has now built up over 3 days (size-0 skips) plus today's 2 off-spec trades (+$99, −$21). But the 690P theta bleed is a real counter-case, and the contract-choice range is a sizing/risk change Kevin should approve, not the review. **Until Kevin decides, the 0.18-0.25 delta range in Section 6 stands, and off-spec entries are graded as deviations.**

Proposed for Kevin: allow delta 0.12-0.18 only when the structural stop does not fit at 0.18-0.25, with premium ≥ $0.40 and a time stop (exit if not +30% within 10 minutes).

## 2026-11-23 — 2 trades, −$22 — playbook v7 → v8 at 07:24 PT

Robinhood cross-check: realized P&L −$22 on 2 closing trades for 759470560, matching the journal. Flat at close; account $1,202.56.

**Playbook v8 (capital scaling) went live mid-session.** The trader session recorded it as a chat instruction from Kevin ("Increase trading limits in line with the account's available capital … reinvesting profits to support compounding. Start this minute.") and committed spec v8 at 07:22 PT. Tier caps and the daily loss limit now scale by account value ÷ $896.45 (×1.366 today: T1 $13 / T2 $20 / T3 $34 / T4 $47, daily loss base $54, cap $102).
- The review could not confirm the origin from the session's event log within a reasonable budget (the paging is expensive), so it is flagged to Kevin.
- If Kevin did not send it, v8 must be reverted.
- Today's two live trades would have had the same size under the old tiers.

**Trade 1: SPY 11/23 728C x1, 0.81 → 0.69, −$12. Score 4 (trend, structure, volume, time; breadth and key level missed), T2. Grade: B (process B, outcome loss).**
A VWAP reclaim on 2.6x volume, but QQQ was still below its VWAP (no breadth). Stop below the 722.73 base low: 0.52 points, $12. The reclaim failed within 4 minutes. A legitimate setup that was thin on breadth.

**Trade 2: SPY 11/23 717P x1, 0.89 → 0.79, −$10. Score 3, T1 (after 2 straight losses). Grade: C (process C, outcome loss).**
The breakdown was by $0.03 in a choppy tape, with a 0.45-point stop, and it was stopped 28 s after the fill. Within the rules, but the trigger margin was too small to mean anything. Three straight losses now (11-20 690P, 728C, 717P), so the T1 cap carries into tomorrow until a win.

**Skips (22):** 8 failed breaks, 7 size 0, 5 chases, 2 other. All 5 chase skips came from the gap between a bar's close and the check (1.5-2 min). That's the same scheduler-latency pattern as 11-19 and 11-20, and it again cost valid setups (07:18, 07:25, 07:32, 08:38, 08:41).

**Low-delta paper test (day 1, Section 12):** 8 entries.
- 4 fit their tier: 733C −$14, 664C −$20, 664C +$49 (trail), 735C $0 (breakeven). Net +$15 on 4 fits; 1 win, 2 losses, 1 scratch.
- 4 did not fit even at delta 0.12-0.15.
- No time-stop exits among the fits.
- Too early to read anything; about 16 more needed.

**1DTE shadow:** 728C twin −$12 (same as live); 717P twin −$11 (live −$10). Running tally: 8 pairs, live +$307 vs twin (fit only) +$143.

**Operational:**
- Weekly usage was at 85% at the open; one usage alert sent. Extra usage is allowed.
- Launcher fired about 3 min late (06:23).

**Rule change: none by the review.** v8 was made today on Kevin's recorded instruction, and only one change per day is allowed. Chase-limit vs check-latency evidence keeps building (5 lost today). Candidate for Kevin: measure "past the trigger" from the trigger bar's close to the live quote *at the first check after the bar*, and widen the chase limit to $0.60 on checks that fire more than 60 s late.

## 2026-11-24 — no trades, $0 — playbook v8

Robinhood cross-check: no option orders on 759470560 today; flat, account $1,202.56. The journal matches.

**No trades.** Nothing to grade.
- Size: T1 $13 all day. The 2-loss streak cap carried over from 11-23 (3 straight losses), on top of v8 scaling ×1.34.
- 22 skips: 9 size 0, 6 failed breaks, 2 no-base, 2 score ≤ 2, 1 chase, plus others.
- Near miss: the 08:43 SPY put (score 5) sized $14 against the $13 cap at delta 0.21. The break reversed within 2 minutes, so the cap saved about $8-14.
- Tape: V-reversal open (SPY 712 → 719), then two-sided chop.

**Low-delta paper test, day 2 (Section 12):** 9 entries; only 1 fit the T1 $13 cap.
- The one that fit: SPY 705P, −$8, stopped the next minute.
- The 8 that didn't fit were simulated for information at a forced size: mostly losses (−$177 forced in total). 3 time-stop exits, 4 price stops, 1 breakeven.
- **Running tally after 2 days: 17 entries; 5 fit (net +$7: 1 win, 3 losses, 1 scratch).** About 15 more needed before Kevin decides. Early read: in chop, low-delta entries mostly stop out or time out.

**Operational:**
- The 5-hour window was at 81% by 08:46 (one alert sent); weekly usage reset to 2% this morning. Extra usage is allowed.
- One check fired late at 09:00.

**v8 status:** still awaiting Kevin's confirmation that he sent the capital-scaling instruction (flagged 11-23). It made no difference to trading today, because the streak cap held everything at T1.

**Rule change:** none (no trades).

## 2026-11-25 — no trades, $0 — playbook v8 → v9 at 10:15 PT

Robinhood cross-check: no option orders on 759470560 today; flat, account $1,202.56. The journal matches.

**No trades.** Nothing to grade.
- Tape: a chip-led gap down (SPY −2.1%, QQQ −3.2%, SMH −5%), then trend-down chop.
- Every qualifying setup needed $14-34 of risk against the T1 $13 cap. That cap came from the 3-loss streak carried over from 11-23.

**Kevin's direct instructions to the trader session (recorded in the journal):**
- 10:12, "There shouldnt be $13 cap." The carried streak cap was dropped for the rest of the day.
- 10:15, "keep it but reset the streak each morning" → **v9**: the 2-loss T1 cap stays, but the streak counts same-day losses only.

Kevin talking to the trader session directly also makes the 11-23 v8 capital-scaling instruction credible as his. It's treated as confirmed unless he says otherwise.

**Low-delta paper test, day 3:** 7 entries, 0 fit (all needed more than $13 at delta 0.12-0.15).
- Simulated at a forced size for information: 2 wins (+$27, +$72), 5 losses.
- **Running tally: 24 entries, 5 fit, net +$7 on the fits.**
- Fit rate is low (21%) while the T1 streak cap was in force. With v9 the cap resets daily, so more entries should fit.

**Operational:** the 5-hour window was at 81% by 08:31 (one alert sent); weekly at 27%. The 08:31 alert was first journaled unsent and resent at 08:33. The trader session woke a few minutes after its 06:23 launch, which is normal.

**Rule change by the review:** none. v9 was made today by Kevin.

**Tomorrow (11-26) is Thanksgiving:** markets are closed. The trader should send one holiday alert and stop; the handoff and review should skip.

## 2026-11-27 — 2 trades, −$30 — playbook v9 → v10 (early close)

Robinhood cross-check (759470560): 2 round trips plus 1 cancelled unfilled entry (728C @ 0.42). P&L history shows −$25 and −$5, which matches the journal. Flat. Account $1,172.38.

Early close (13:00 ET): no entries after 09:15 PT and flat by 09:45 PT. Both were followed: the last entry was 08:50 PT and the session was flat at 08:56.

**Trade 1: SPY 729C, 1x, 0.57 → 0.32, −$25. Grade B (good process, loss).**
- Score 5/6, T3 (cap $33). Factors: trend, structure, key level, breadth, time. Volume missed.
- Setup: a break of the 726.05 session high after a 724.71-725.91 flag. QQQ made a new high and SMH was confirming.
- Stop: structural, at the 725.34 higher low. Delta 0.248 converts it to an option stop of 0.32 (risk $25 against the $33 cap). Premium $57, well under 30%.
- Right: earlier, at 07:38, the 728C limit went stale and was cancelled, with no chase. The resting stop filled exactly at 0.32.
- Wrong: premium 0.57 was above the 0.35-0.45 guide. The flag range was $1.20, a little loose against the "under $1.00" rule.
- Outcome: the breakout failed within 3 minutes.

**Trade 2: SPY 729C, 1x, 0.37 → 0.32, −$5. Grade B− (rules followed; lag cost about $5).**
- Score 5/6, T3. Volume missed again. Taking T3 was allowed with 1 loss on the day.
- Setup: the 16:48Z close of 727.01 broke the 726.96 high of day by $0.05. QQQ and SMH were confirming.
- Stop: 726.35 higher low → option stop 0.20 (risk $17).
- What happened: the option peaked at a 0.54 close (+46%) at 16:53Z, between checks.
  - At the next check the peak-close rule (Section 8) was applied correctly, but the option was already back near 0.37.
  - The breakeven stop was rejected because the ask was at 0.37.
  - The trader sold at market for 0.32 right after confirming the cancel. That was correct, and better than the old 0.20 stop.
- Lesson: when a fast spike happens between 1-minute checks, the ladder can't protect it. The real fix is check cadence or a resting ladder, not a rule.

**Pattern:** both entries broke a holiday-session high with volume missing (score 5), and both failed fast. Two trades is too few to change the volume weighting. Watch whether score-5, volume-missed breakouts keep failing.

**Skips:** 4 skips (stalled break, low-volume break, stale trigger, counter-trend flush) and 1 missed entry. All were consistent with the playbook.

**1DTE shadow (Section 11):** 2 pairs today; both twins fit their tier.
- 734C twin: −$25 (live −$25). Stopped out by the same move.
- 735C twin: −$16 (live −$5). The twin peaked at only +8.9%, never reached breakeven, and was stopped.
- Twins did not avoid any wick stop-outs today.
- **Running tally: 10 pairs. Live +$277 vs twin (fits only) +$102.** The Phase B go-live test is not met (needs 20 pairs, and the twin at least as good as live).

**Low-delta paper test:** 0 entries today.

**Rule change: v10, Section 8, rejected stop move.** If a stop move is rejected because the quote is already at or through the new stop, treat the stop as hit and close at once; never restore the old stop.
- Evidence: trade 2 above. The spec said nothing about this case, so this codifies what the trader did.
- `config.json`: `playbook_version` 10, `stop_reject_exit` true. Tests: 26 OK.

**Non-rule fix:** `notify.py` printed a string `factors` letter by letter in the trade 1 fill NTFY ("t, r, e, n, d, …"). It now prints strings as given.

**For Kevin: standing early-close rule?** Today's limits (no entries after 09:15 PT, flat by 09:45 PT) came from a supervisor note, not the playbook. A standing rule would make this automatic. Suggested wording: "On NYSE 13:00 ET early-close days, no entries after 09:15 PT and flat by 09:45 PT." The next early close is 12-24. Kevin decides; it is not added here.

## 2026-11-30 — 1 trade, −$18 — playbook v10, no rule change

Robinhood cross-check (759470560): 1 round trip (QQQ 663C buy 0.53, market sell 0.35) plus the cancelled 0.30 stop_market. P&L history −$18, matches the journal. Flat. Account $1,154.29.

**Trade 1: QQQ 663C, 1x, 0.53 → 0.35, −$18. Grade B (rules followed, setup failed).**
- Score 5/6, T3 (cap $32). Factors: trend, structure, key level, volume (95k vs 59.8k), time. Breadth scored false honestly (SPY 733.36 just under its 733.47 HOD).
- Stop: structural at QQQ 658.15 → option stop 0.30 via delta 0.199 (risk $23 ≤ $32). Premium $53, well under 30%.
- Right: the v7 structural-close exit fired on the 16:22Z close 658.09; resting stop cancel confirmed before the market sell. Sold 0.35, $5 better than the 0.30 option stop.
- Wrong: premium 0.53 above the 0.35-0.45 guide (third day running). The exit NTFY was journaled unsent and resent 4 min later.
- Outcome: break failed within 4 minutes; option never closed above entry.

**Pattern (3 trades, 2 days):** all three score-5 breakouts with one missed factor (volume ×2 on 11-27, breadth today) failed within 4 minutes. Too few to reweight a factor or raise the bar; keep counting. If it reaches ~6 with the same result, consider requiring all of volume + breadth on a first HOD break.

**Skips:** 4 size-0 skips (SPY 724P T3 $33-34 > $32; SPY 735C T1; SPY 736/737C T1 no in-band delta; QQQ 664C T2 $21 > $19). All correct — no delta dropping, no stop tightening.

**1DTE shadow (Section 11):** 1 pair. QQQ 12-01 667C twin −$27 (fits T3) vs live −$18. Twin never closed above entry.
- **Running tally: 11 pairs. Live +$259 vs twin (fits only) +$75.** Phase B test not met.

**Low-delta paper test:** 1 entry, fit. SPY 722P d0.127 0.41 → 0.22, −$19 (stopped before the 10-min time stop).
- **Running tally: 25 entries, 6 fit, net −$12 on the fits.**

**Rule change by the review:** none (single trade; evidence too thin).

## 2026-12-01 — 3 trades, −$44 — traded on playbook v10; no rule change by the review (Kevin wrote v11 today)

Robinhood cross-check (759470560): 3 round trips plus 1 unfilled entry (741C 0.52 limit, cancelled) and 1 cancelled stop (0.28). P&L history −23 / −11 / −10 = −$44, matches the journal. Flat, no open positions. Account $1,110.14.

**Trade 1: SPY 742C, 1x, 0.44 → 0.21, −$23. Grade B (rules followed, setup failed).**
- Score 5/6, T3 (cap $32). Factors: trend, structure, key level, breadth, time. Volume false.
- Stop: structural at 736.88 (below the flag), converted at delta 0.184 → 0.21. Risk $23, under $32. Premium 0.44 is inside the 0.35-0.45 guide.
- Outcome: SPY made its high (738.57) one minute after entry and reversed. The option peaked at +20%, short of the +30% breakeven step. The resting stop filled at 0.21.

**Trade 2: SPY 741C, 1x, 0.43 → 0.32, −$11. Grade B− (rules followed, slow exit).**
- Score 5/6, T3. Factors: trend, structure, key level, breadth, time. Volume false.
- Setup: pullback held above the 9EMA (5m). Stop at 738.13 → 0.28, risk $15.
- Right: the structural-close exit fired. The trader cancelled the stop, confirmed the cancel, then sold at market, 0.32, $4 better than the 0.28 stop.
- Wrong: the 16:30 close broke the level, but the sell came at 16:34, about 3.5 minutes late on a 1-minute check cadence.
- Outcome: the option never traded above entry.

**Trade 3: SPY 741C, 1x, 0.31 → 0.21, −$10. Grade B− (rules followed; marginal setup in chop).**
- Score 5/6, sized T1 because of 2 straight losses (cap $12). Factors: trend, structure, key level, breadth, volume. Time scored false honestly (09:54 PT).
- Stop at 738.70 → 0.22, risk $9. That fit the T1 cap and the $17 left before the daily loss limit.
- Right: the trader waited until the breakout held for 2 bars at 1.6-2.2x volume, after skipping 7 earlier failed or low-volume breaks.
- Wrong: this was the fourth attempt at the 739 high on a range day (SPY 736.5-739.6). The 0.4-point stop was within noise. Premium 0.31 was below the 0.35-0.45 guide.
- Outcome: stopped at 0.21. The halt at 18:00Z, with $7 room left, was correct.

**Skips:** 10 skips and 1 unfilled entry, all consistent with the playbook. 7 were failed-hold or low-volume breaks; the others were breadth, no strike fit, and structure broken.

**Pattern:** score-5 breakouts missing one factor have now failed within minutes in 6 of 6 trades (11-27 ×2, 11-30, 12-01 ×3). The 11-30 review set "about 6" as the point to consider a rule. That point is reached, but it is not acted on today: Kevin reset the playbook to v1 today (v11, effective 12-02). Changing it on its first day would override his decision and mix two changes into the first v11 results. Flagged for Kevin; recheck after about 5 v11 trading days.

**1DTE shadow (Section 11, v10, last day):** 1 pair. SPY 12-02 745C twin −$24 (fits T3) vs live −$23. Stopped in the first bar.
- **Final tally: 12 pairs. Live +$236 vs twin (fits only) +$51.** Phase B test never met. v11 retires the test.

**Low-delta paper test (last day):** 1 entry (QQQ 673C, delta 0.13), sized 0 because risk was $33 vs the $32 cap. A forced 1 contract would have lost $26.
- **Final tally: 26 entries, 6 fit, −$12 net on the fits.** v11 retires the test.

**Rule change by the review:** none. Kevin's v11 (full revert to v1) is today's change.

## 2026-12-02 — 4 trades, −$3 — playbook v11 (first day), no rule change

Robinhood cross-check (759470560): 4 round trips, 4 cancelled/filled stops, all agentic. P&L history +11 / 0 / −4 / −10 = −$3, matches the journal. Flat, no open orders. Account $1,106.94.

**Trade 1: SPY 744C, 1x, 0.42 → 0.53, +$11. Grade A−.**
- Score 5/6 (missed volume), sized T1 ($10) because 12-01 closed on a 3-loss streak (v11: streak never resets). Correct.
- Stop at 0.35 (below the 739.98 higher low, delta 0.18). Risk $7 ≤ $10. Premium 0.42 is inside the 0.35-0.45 guide.
- Right: early take-profit on 2 lower 1m highs after the session high. Stop cancel confirmed before the sell.

**Trade 2: SPY 734P, 1x, 0.42 → 0.42, $0. Grade A (rules followed, scratch).**
- Score 5/6 T3 (missed key_level). Bear flag / VWAP loss. Stop 739.30 → 0.19, risk $23 ≤ $25.
- Peak +27% → stop to breakeven per the v11 +20% step; filled at 0.42 on the bounce off 736.75. The new +20% step turned a likely loss into a scratch.
- Minor: the fill NTFY showed "max risk $?" / "stop ?" placeholders.

**Trade 3: SPY 742C, 1x, 0.34 → 0.30, −$4. Grade B (rules followed; check cadence cost the gain).**
- Score 4/6 T2 (missed volume and time, scored honestly at 09:44 PT). Stop 739.85 → 0.19, risk $15 = cap.
- Peak +44% on a 17:44-45 spike, then a full reversal between 1-minute checks. By the 17:46 check the bid (0.30) was already below breakeven. Sold at the bid after cancel-confirm.
- Lesson: a ladder that moves only at checks cannot protect a spike that reverses within 2 minutes.

**Trade 4: SPY 743C, 1x, 0.23 → 0.13, −$10. Grade C+ (off-spec exit; marginal setup).**
- Score 4/6 T2 (missed key_level and time). Stop 740.20 → 0.10, risk $13 ≤ $15.
- Wrong: this was the third push into the 740.8-741.2 zone, which had rejected twice. Premium 0.23 was well below the 0.35-0.45 guide.
- Wrong: the exit came on a 1m close below 740.20, the structural-close exit that v11 removed (config `structural_close_exit: false`). v11 calls for the resting 0.10 option stop. The deviation was cheaper by $3 this time, but it is still off-spec.
- Right: the trader stood down at 18:07Z after 2 straight losses, with no qualifying setup pending.

**Skips:** 1 size-0 skip (741C, $23 > $15 T2 cap). Correct, with no stop tightening.

**Pattern:** missing-one-factor breakouts are now 6 of 6 losses before v11. Today trades 2 (missed key_level) and 4 (missed key_level/time) were not wins: one scratch, one loss. Under v11 this is 0 wins in 2. Keep counting; recheck after about 5 v11 days, as the 12-01 review set.

**Shadow pairs (Section 11):** none. v11 retired the 1DTE shadow and the low-delta test.

**Rule change by the review:** none. Today was v11's first day, Kevin's amendments are only a day old, and one day of evidence is too thin. Flag for Kevin: trade 4 used the retired structural-close exit. Should the trader prompt drop it, or does Kevin want it back as a rule?

## 2026-12-03 — 1 trade, $0 — playbook v11 (day 2), no rule change

Robinhood cross-check (759470560): 1 round trip, all agentic. Buy filled 0.31 (limit 0.32) at 16:44:21Z. The 0.24 stop was cancelled at 16:46:38Z and the 0.31 breakeven stop placed at 16:46:44Z (cancel confirmed before the replace). It filled at 0.31 at 16:48:35Z. P&L history: $0, matches the journal. Flat, no open orders. Account $1,106.89.

**Trade 1: SPY 742C, 1x, 0.31 → 0.31, $0. Grade A− (rules followed, scratch).**
- Score 5/6 (missed volume), sized T1 ($10) because of the 2-loss streak carried from 12-02. Correct.
- Time scored true honestly (08:44 PT is inside 06:45-09:00). Delta 0.187 is in the 0.18-0.25 band.
- Stop at SPY 739.00 (under the flag low after the chop-high break) → 0.24. Risk $7 ≤ $10.
- Right: the +20% breakeven step fired at +27% (mark 0.395). SPY then failed at the 739.73 high and faded. The step turned a likely loss into a scratch, as it did on 12-02 trade 2.
- Wrong (minor): premium 0.31 is below the 0.35-0.45 guide, the same as 12-01 trade 3 and 12-02 trade 4.

**Skips:** 11, all consistent with v11. 8 were size-0 (structural stops of 0.7-1.0 SPY points cost $13-20 per contract, above the $10 T1 cap). The others were no in-band delta, QQQ/SMH not confirming, whipsaw, and the 17:15Z cutoff. No stop was tightened to force a fit. Correct.

**Pattern:** under v11, setups missing one factor stand at 1 win, 2 scratches and 2 losses (12-02 ×4, 12-03 ×1). The 12-02 review counted 0 wins in 2 by leaving out 12-02 trade 1 (missed volume, +$11). Too few trades to act on. Recheck after about 5 v11 days.

**Observation for Kevin (no change, tier dollars are his):** with T1 at $10 on a wide-range day, 8 of 11 setups sized to 0. The streak rule keeps T1 in force until a win.

**Shadow pairs (Section 11):** none. v11 retired them.

**Rule change by the review:** none. This is v11's second day, and today gives no new evidence against any rule.

## 2026-12-04 — no trades, $0 — playbook v11 (day 3), no rule change

Robinhood cross-check (759470560): no option orders and no realized trades today, matching the journal. Flat. Account $1,106.89.

**No trades.** 27 skips on a trend-down day (session high 736.20 → LOD 727.45, below VWAP all morning). Skip reasons were size-0 (structural stops of $0.5–1.0 SPY cost $12–27 per contract against the $10 T1 cap; this happened on about 10 setups, including score-4/5 setups), volume fails, no-chase, countertrend calls below VWAP and one failed breakdown. No stop was tightened to force a fit. Process is correct.

**Observation for Kevin (no change, tier dollars are his):** the 2-loss streak carries, so T1 stays at $10 until a win. Across 12-03 and 12-04, about 18 of 38 setups sized to 0 under the T1 cap, so the streak rule can block trading entirely on wide-range days.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none (no trades).

## 2026-12-07 — 1 trade, −$9 — playbook v11 (day 4), no rule change

Robinhood cross-check (759470560): 1 round trip, both orders agentic. Buy 716P filled 0.39 (limit 0.41) at 17:37:28Z. The 0.31 stop-market was placed at 17:37:35Z and filled 0.30 at 17:40:03Z. P&L history: −$9, matches the journal. Flat, no open orders. Account $1,097.84.

**Trade 1: SPY 716P, 1x, 0.39 → 0.30, −$9. Grade B+ (rules followed; the premium stop fired before the structural level).**
- Score 5/6 (missed time: 09:37 PT is after 09:00). Factors: trend, structure, key_level (break of the 719.62 low), breadth (QQQ under its 642.15 low), volume (59k vs 28k avg). Sized T1 ($10) because of the 2-loss streak. Correct.
- Delta 0.188 is in band and premium 0.39 is inside the 0.35-0.45 guide. Entry 719.64 is $0.08 past the trigger close, so no chase.
- Stop at SPY 720.06 (above the 720.01 retest high) → 0.31 option stop, risk $8 ≤ $10. Correct math.
- What went wrong: the stop filled at 0.30 with SPY at 719.84, still $0.22 below the 720.06 structural level. The delta conversion leaves no room for spread, theta and IV loss, so on a 0.42-point stop the option stop is effectively tighter than the structure. Not a rule breach. Fill slippage was 1¢ under the stop.
- Right: the three earlier put setups were skipped correctly (two size-0, one failed breakdown without breadth confirm), and so was a fourth at 09:56 PT. No stop was tightened to force a fit. Flat by the cutoff.

**Pattern:** this is the first v11 loss where the premium stop hit while the structural level held. One case is too thin to act on. Watch for more: if it repeats, consider a spread/theta buffer in the option-stop conversion (and the size-0 rule would then skip more setups). Streak is now 3 losses, so T1 stays in force.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. One trade, process correct, and no repeated evidence yet.

## 2026-12-08 — 1 trade, −$9 — playbook v11 (day 5), no rule change

Robinhood cross-check (759470560): 1 round trip, both orders agent-initiated. Buy 716P limit 0.65 filled 0.65 at 16:02:55Z. The 0.57 stop-market was placed at 16:03:03Z (8 s later) and filled 0.56 at 16:06:57Z. P&L history: −$9, matches the journal. Flat, no open orders. Account $1,088.79.

**Trade 1: SPY 716P, 1x, 0.65 → 0.56, −$9. Grade B+ (rules followed; tight structural stop, premium above guide).**
- Score 4/6 (trend, structure, key_level, time; missed breadth and volume) → T2, capped to T1 ($10) by the loss streak. Correct.
- Setup: $720 round-number breakdown under a lower-high staircase. Entry 719.85 at 08:02 PT, inside the time window.
- Stop at SPY ~720.20, above the 720.15 lower high → 0.57 option stop (implied delta ~0.23, in band). Risk $8 ≤ $10. Correct math, stop placed right after the fill.
- Exit was valid: SPY reversed off the 719.36 LOD to 720.45, through the structural level. Unlike 12-07, the premium stop did not fire early; the structure really broke. Slippage 1¢.
- Wrong (minor): premium 0.65 is well above the 0.35-0.45 guide. The structural level sat only $0.35 above entry with a $0.05 buffer over the lower high, so ordinary noise could take it.
- Bookkeeping: the journal summary says consecutive_losses 5; by the 12-07 review count (3) today makes 4. Sizing is T1 either way.

**Skips:** 3, all consistent with v11. Two call breakouts (16:53Z, 17:00Z) ran past the trigger and sized to 0 under the $10 T1 cap with structural stops; one was chop under VWAP. No stop was tightened to force a fit. Flat by the 17:15Z cutoff. The trader noted it missed the reversal from 719.73 to 722.8.

**Pattern:** under v11, size-0 skips from the streak-capped T1 have now blocked setups on 12-03, 12-04 and 12-08. The 12-07 premium-stop-before-structure case did not repeat today (still 1 case). Missing-one-factor count unchanged (today's trade missed two factors).

**Observation for Kevin (no change, tier dollars and streak rule are his):** the streak is at 4 losses and T1 stays in force until a win, but the $10 cap sizes most momentum breakouts to 0. The trader's suggestion to pre-stage limit entries at the trigger is one day of evidence; not adopted.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. One trade, process correct, no repeated evidence for a rule the review may change.

## 2026-12-09 — 1 trade, +$21 — playbook v11 (day 6), no rule change

Robinhood cross-check (759470560): 1 round trip, all orders agent-initiated. A first buy limit of 0.84 at 16:52:49Z did not fill and was cancelled at 16:53:06Z. The buy limit 0.89 filled at 0.88 at 16:53:21Z. The 0.78 stop-market was placed at 16:53:29Z (8 s later). It was cancelled at 17:00:37Z and the 0.88 stop was placed at 17:00:44Z. That stop was cancelled at 17:02:32Z and the position closed with a sell limit of 1.05 that filled at 1.09 at 17:02:39Z. P&L history: +$21, matches the journal. Flat, no open orders. Account $1,109.74.

**Trade 1: SPY 718P, 1x, 0.88 → 1.09, +$21. Grade A− (rules followed, clean exit; premium above guide).**
- Score 6/6 (trend, structure, key_level, breadth, volume, time) → T4 by score, capped to T1 ($10) by the 4-loss streak. Correct.
- Trigger: the 16:50Z close at 723.66 broke the 723.93 day low, with QQQ and SMH confirming. Entry at 08:53 PT, inside the time window.
- Stop at SPY 724.05, above the 724.00 lower high. Option stop 0.78, risk $10, which is the cap exactly. Correct math, and the stop was placed right after the fill.
- Stop ladder: the peak of 1.19 (+35.2%) moved the stop to breakeven at 0.88. Cancel, confirm, then replace was done (7 s gap).
- Exit: early take-profit after a 25% giveback. Peak gain 0.31, so the trigger is a mark ≤ 1.1125. The exit at 1.09 followed 2 higher 1-minute lows off the 722.53 session low. Valid under §8. The exit limit of 1.05 got a fill 4¢ better at 1.09.
- Wrong (minor): premium 0.88 is about twice the 0.35-0.45 guide, the second day in a row above it (12-08 was 0.65). The entry was a re-fill at the ask 32 s after the 0.84 bid went unfilled. That is mild chasing, but still within the trigger bar.

**Skips:** 13, all consistent with v11. 7 were size-0 or too wide (structural stops of $0.6-1.9 SPY cost $11-38 per contract, above the $10 T1 cap). The rest were breadth not confirming, failed breakdowns, chop below VWAP and the 17:15Z cutoff. No stop was tightened to force a fit.

**Pattern:** the win ends the loss streak (4 → 0), so T2+ sizing is open again from tomorrow under the score engine. Above-guide premiums now on 2 days (12-08 0.65, 12-09 0.88). Both were sized correctly by risk, so the dollar risk did not grow. Watch, no action. The 12-07 premium-stop-before-structure case is still a single case.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. The trade followed every rule, and there is no repeated evidence against a rule the review may change.

## 2026-12-10 — 1 trade, +$26 — playbook v11 (day 7), no rule change

Robinhood cross-check (759470560): 1 round trip, all orders agent-initiated. Buy limit 0.76 filled 0.71 at 16:39:56Z. The 0.58 stop-market was placed at 16:40:01Z (5 s later). It was cancelled at 16:44:40Z and the 0.63 stop placed at 16:44:46Z. That stop was cancelled at 16:46:40Z and the position closed with a sell limit of 0.88 that filled at 0.97 at 16:46:49Z. P&L history: +$26, matches the journal. Flat, no open orders. Account $1,135.69.

**Trade 1: SPY 706P, 1x, 0.71 → 0.97, +$26. Grade A− (rules followed, good exit; premium above guide).**
- Score 5/6 (trend, structure, key_level, breadth, volume; missed time) → T3 ($25). The streak was 0 after the 12-09 win, so there was no T1 cap. Correct.
- Setup: trend-down day well below VWAP (~716.9), with an LOD-break retest. Entry at 08:40 PT, inside the time window.
- Stop at SPY 711.35, the high of the LOD-break retest. Option stop 0.58, risk ~$13. floor(25/13) = 1 contract. Correct, and the stop was placed right after the fill.
- Stop ladder: a mark of 0.935 (+32%) moved the stop to entry −10% (0.639 → 0.63, rounded down 1¢; harmless). Cancel, confirm, then replace was done (6 s gap).
- Exit: peak 1.19 (+68%), then a 25% giveback within 3 minutes and a high-volume hammer at the new LOD 709.42. That is a valid §8 early take-profit. The fill at 0.97 was above the +25% lock (0.8875) the +50% rung called for. The peak and the exit came within about 2 minutes, so the exit made the missed lock-stop move moot.
- Wrong (minor): premium 0.71 is above the 0.35-0.45 guide, the third day in a row (12-08 0.65, 12-09 0.88, 12-10 0.71).

**Skips:** 8 windows, all consistent with v11: chase past $0.60, a structural stop too wide for the tier, low volume ×2, a hammer, failed-breakdown risk, a light-volume LOD break, and low-volume chop to the 17:15Z cutoff. No stop was tightened to force a fit.

**Pattern:** above-guide premiums on 3 straight days (0.65 −$9, 0.88 +$21, 0.71 +$26). Each was sized by structural risk, so the dollar risk stayed in tier, and 2 of the 3 won. No evidence that the higher premium hurts, so no action. The 12-07 premium-stop-before-structure case is still a single case.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. The trade followed every rule, and there is no repeated evidence against a rule the review may change.

## 2026-12-11 — 3 trades, +$20 — playbook v11 (day 8), no rule change

Robinhood cross-check (759470560): 3 round trips, all orders agent-initiated. P&L history: −$20, +$53, −$13 = +$20, matches the journal. Flat, no open orders. Account $1,155.54 (journal).
- 712C: buy limit 0.76 filled 0.76 at 15:32:22Z; 0.56 stop-market placed 15:32:53Z (31 s later); filled 0.56 at 15:34:00Z.
- 713C: buy limit 0.65 filled 0.62 at 16:20:51Z; stop 0.44 placed 16:21:04Z (13 s), then 0.56, 0.62, 0.78, 1.00. Each was cancel-confirm-replace with a 6-10 s gap. The 1.00 stop was cancelled at 16:35:26Z, and a sell limit of 1.07 filled 1.15 at 16:36:10Z.
- 714C: buy limit 0.54 filled 0.50 at 17:11:56Z; 0.37 stop-market placed 17:12:22Z (26 s); filled 0.37 at 17:16:26Z.

**Trade 1: SPY 712C, 1x, 0.76 → 0.56, −$20. Grade B (sizing right; tight stop, premium above guide, slow stop placement).**
- Score 5/6 (trend, structure, key_level, breadth, time; missed volume) → T3 ($25). Streak 0. Correct.
- Stop at SPY 706.10, only $0.09 under the 706.19 session-high breakout. Delta 0.22 → 0.56, risk $20 ≤ $25. The math is right.
- Wrong: the option stop filled while SPY was at 706.23, still above the 706.10 structural level. That is the premium stop firing before the structure broke (second case after 12-07). The stop was placed 31 s after the fill (12-08 to 12-10 took 5-8 s). Premium 0.76 is above the 0.35-0.45 guide, the 4th day in a row.

**Trade 2: SPY 713C, 1x, 0.62 → 1.15, +$53. Grade A (textbook ladder and exit).**
- Score 5/6 → T3, max risk cut to $20 by the daily loss limit ($40 − $20 already lost). Stop at SPY 708.00 below the breakout bar low → 0.44, risk $18 ≤ $20. Correct.
- Ladder: +25% → 0.56 (entry −10%); +35% (0.855) → breakeven 0.62; +50% (1.065) → 0.78 (+25% lock); +116% (1.34) → 1.00 (75% of peak). All per §8, with cancel-confirm-replace each time.
- Exit: the peak gain was 0.72, so a 25% giveback means a mark ≤ 1.16 inside 3 min. The exit at 1.15 was valid. The sell limit of 1.07 filled 8¢ better.

**Trade 3: SPY 714C, 1x, 0.50 → 0.37, −$13. Grade B− (legal but low quality; the premium stop again fired before the structure).**
- Score 4/6 (no volume; time lost because entry was 09:12 PT) → T2 ($15). Stop at SPY 709.50 → 0.37, risk $13. Correct.
- Wrong: the 709.75 breakout was taken after the time window and stalled at 709.6-710.0. The option decayed through 0.37 while SPY stayed above 709.50, which makes 3 cases of premium-stop-before-structure. Bookkeeping: the stop-out went out as a `stop` NTFY with blank fields before the `exit` message. The trader already logged the lesson.

**Skips:** 14, all consistent with v11 (no breadth, wicks, no chase past $0.60, failed breakouts or breakdowns, score 4 marginal, time cutoff). No stop was tightened to force a fit.

**Pattern:** premium-stop-before-structure now has 3 cases (12-07 716P, 12-11 712C, 12-11 714C), all losers of $9-20. The obvious fix is a spread/decay buffer under the converted option stop, with risk sized off the buffered stop. A $0.03 buffer would have pushed trade 2 to $21 (> $20 cap → size 0) and trade 3 to $16 (> $15 → size 0), so it would have skipped today's only winner. That counterfactual is net-negative today (+$53 lost, −$13 avoided), and it is unknown whether trade 1 would have survived. Not adopted. Keep counting. Above-guide premium now on 4 straight days (0.65, 0.88, 0.71, today 0.76/0.62/0.50). Results are mixed, and dollar risk stayed in tier.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. All three trades followed v11 sizing and exit rules. The one repeated issue (premium stop before structure) has no candidate fix that today's evidence supports.

## 2026-12-14 — 2 trades, −$27 — playbook v11 (day 9), no rule change

Robinhood cross-check (759470560): 2 round trips, all orders agent-initiated. P&L history: −$21 and −$6, total −$27. This matches the journal. Flat, no open orders. Account $1,128.44 (journal).
- 705P: buy limit 0.54 filled 0.54 at 15:52:06.95Z. The 0.33 stop-market was placed at 15:52:49.6Z (43 s later) and filled 0.33 at 16:07:33Z.
- 697P: buy limit 0.60 filled 0.60 at 17:56:57Z. The 0.54 stop-market was placed at 17:57:04Z (7 s later) and filled 0.54 at 18:05:48Z.

**Trade 1: SPY 705P, 1x, 0.54 → 0.33, −$21. Grade B− (sizing right; premium stop fired before structure; slow stop placement).**
- Score 5/6 (trend, structure, key_level, volume, time; missed breadth) → T3 ($25). The streak at entry was 1 (12-11 ended on a loss), so there was no T1 cap. Correct. Entry at 07:52 PT, inside the time window.
- Stop at SPY 709.35, above the lower high. SPY was ~708.0 at entry, so the distance was $1.35. Option stop 0.33, risk $21 ≤ $25. The implied delta was only ~0.16 (the contract was $3 OTM).
- Wrong: the stop was placed 43 s after the fill, the slowest yet (12-11 was 31 s; 12-08 to 12-10 were 5-8 s). Premium 0.54 is above the 0.35-0.45 guide (5th straight day). The journal fill omits `delta` and `entry_underlying`.
- **Premium stop before structure, case 4.** At the 16:07:33Z fill SPY was 708.4-708.8, $0.55+ under the 709.35 level. Through 16:19 SPY peaked at 709.17 and never broke structure. The put went on to 3.41 (16:52Z) as SPY flushed to 700. Option 1-minute bars show a 0.26 low at 16:18Z while SPY was 709.17. So a $0.03 buffer (stop 0.30) would also have been hit, and so would a stop at the full $25 tier cap (0.29). Only an underlying-only stop would have held. That stop has no premium bound, so it cannot be sized inside the tier.

**Trade 2: SPY 697P, 1x, 0.60 → 0.54, −$6. Grade B+ (correct process, small controlled loss).**
- Score 4/6 (trend, structure, key_level, breadth; volume missing, time correctly not scored at 09:57 PT) → T2, capped to T1 ($10) by the 2-loss streak. Correct.
- Stop at SPY 701.12, above the lower high; SPY was at 700.85 at entry, delta 0.215 → 0.54, risk $6 ≤ $10. Correct math, and the stop was placed 7 s after the fill.
- Exit: the stop filled with SPY near 700.8. The 18:05-18:10Z bar then ran to 701.49, through 701.12, and SPY reached 703.9 by 18:40Z. So the structure did break, and the loss was the intended one.
- Wrong (minor): the 0.60 premium is above the guide. The fill NTFY failed with a 429 and was not resent. The exit NTFY carried the entry details.

**Skips:** about 25. All are consistent with v11: size 0 under the streak-capped $10 T1 (structural stops of $0.6-1.5 SPY cost $13-33 per contract), no-chase past $0.60, climax/no-base drops, and counter-trend chop. No stop was tightened to force a fit. The 16:32-16:52Z breakdown (SPY 707 → 702) was the day's move and was all size-0 under the T1 cap.

**Pattern:** premium-stop-before-structure now has 4 clear cases (12-07 716P, 12-11 712C, 12-11 714C, 12-14 705P), all losers of $9-21. Today's case would have been the biggest winner of the month. No candidate fix the review is allowed to make works. A decay/spread buffer would still have been hit (0.26 low), and a wider premium stop would break the tier dollar caps (Kevin's). A structure-only stop is unbounded. Common thread: low-delta contracts (implied Δ ~0.16) with a $1+ structural distance, so theta and IV crush outrun the delta conversion. That is exactly what v11 §7 warns about. **Observation for Kevin:** consider requiring Δ ≥ 0.20 (closer strike) when the structural distance exceeds ~$1. That is a strike-selection change, but one case with an implied delta under 0.18 is not enough evidence. Streak is now 3, so T1 caps continue.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. Both trades followed v11 sizing and exit rules. The repeated issue has no fix in review scope that today's data supports.

## 2026-12-15 — no trades, $0 — playbook v11 (day 10), no rule change

Robinhood cross-check (759470560): no option orders since 00:00 PT and no realized trades for the day. This matches the journal (trades [], realized 0, flat, no open orders). Account $1,128.44 (journal).

**No trades.** About 11 skip entries: breakdowns sized to 0 contracts under the streak-3 T1 cap (for example 689P score 5, risk $13-16 vs the $10 cap), failed or absorbed new-low breaks, chop with QQQ/SMH diverging, a counter-trend V-bounce under PDC/VWAP (chase), and the entry cutoff. All are consistent with v11. No stop was tightened to force a fit. Process: clean.

**Note:** the streak-3 T1 cap blocked every valid breakdown on a bearish trend day. Kevin has already suspended the cap for 2026-12-16 (commit 884460e). That is Kevin's call; the review doesn't touch it.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none (no trades).

## 2026-12-16 — 2 trades, −$9 — playbook v11 (day 11), no rule change

Robinhood cross-check (759470560): 2 round trips, all orders agent-initiated. P&L history: −$9 and $0, total −$9. This matches the journal. Flat, no open orders. Account $1,128.44 → $1,119.34 (journal). Kevin's suspension of the streak T1 cap applied today.
- 684P: buy limit 0.76 filled 0.76 at 14:50:52.5Z. The 0.60 stop was placed at 14:51:24.4Z (32 s later). Cancel 14:52:39 → 0.68 stop 14:52:47 (cancel-confirm-replace OK). Filled 0.67 at 14:59:39.8Z.
- 686P: buy limit 0.72 filled 0.67 at 15:37:42.3Z. The 0.50 stop was placed at 15:38:12.4Z (30 s later). 0.60 at 15:40:55, 0.67 at 15:44:27 (each after a confirmed cancel). Filled 0.67 at 15:47:04.4Z.

**Trade 1: SPY 684P, 1x, 0.76 → 0.67, −$9. Grade B+ (correct process; the ladder did its job).**
- Score 5/6 (trend, structure, key_level, breadth, time; missed volume) → T3 ($25). Entry 06:50 PT, inside the window. Stop at SPY 690.40 (reclaim of 690), delta 0.199 → 0.60, risk $16 ≤ $25. Correct.
- Ladder: peak 0.945 (+24%) → stop 0.68 (entry −10%), per §8. SPY bounced off the 688.33 LOD to 689.5 and the rung stopped it out −$9 instead of −$16. That was the rung, not a premium-before-structure stop, so it doesn't count toward that pattern.
- Wrong (minor): the stop was placed 32 s after the fill (the target is under 10 s). Premium 0.76 is above the 0.35-0.45 guide (6th straight trading day).

**Trade 2: SPY 686P, 1x, 0.67 → 0.67, $0. Grade B− (entry and ladder right; missed §8 early take-profit).**
- Score 5/6 → T3 ($25), streak cap suspended. Stop at SPY 691.00 (above the 15:33 breakdown bar high), delta 0.21 → 0.50, risk $17 ≤ $25. Correct. Limit 0.72 filled 5¢ better.
- Ladder: +20% → 0.60, +35% → 0.67 (breakeven). Correct, with cancel-confirm-replace each time.
- **Wrong: missed the 25%-giveback early take-profit.** The 15-second option bars show the mark at about 0.95-0.99 at 15:44:15-15:44:45Z. Peak gain was ~0.30, so the trigger was a mark ≤ ~0.89 within 3 min. The mark went 0.86 at 15:45:00Z, 0.81 at 15:45:15Z and 0.76 at 15:45:30Z, well inside 3 min. §8 called for an exit at ~0.81-0.86 (+$14 to +$19). The trader logged no exit attempt, and the breakeven stop filled at 0.67 at 15:47:04Z. Cost: ~$14-19.
- Also: the stop was placed 30 s after the fill.

**Skips:** 9, all consistent with v11: no SMH confirmation on HOD breaks (17:04, 17:44Z), chase limit reached (16:46, 17:47Z), size 0 under the T2 $15 cap or the remaining daily room, and a failed breakdown that reclaimed LOD/PDL before entry (16:13Z). No stop was tightened to force a fit.

**Pattern:** first case of a missed §8 giveback exit. Earlier giveback exits (12-09, 12-10, 12-11) were taken correctly. The fall from +44% to breakeven took about 2.5 min, faster than the 1-minute check cadence can react reliably. Candidate fix: once the peak is ≥ +35%, rest the stop at the 25%-giveback level (entry + 0.75 × peak gain), which would have filled ~0.89 today (+$22). Not adopted on one case. Keep counting. Stop placement now takes ~30 s on 3 of the last 4 trading days (12-11 31 s, 12-14 43 s, today 32/30 s).

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. Both trades followed v11 sizing and ladder rules. The one execution miss (giveback exit) is a single case.

## 2026-12-17 — 4 trades, +$3 — playbook v11 (day 12), rule change → v12 (engine-derived Time factor)

Robinhood cross-check (759470560): 4 round trips, all orders agent-initiated. P&L history: +$20, +$16, −$5, −$28, total +$3. This matches the journal. Flat, no open orders. Account $1,122.02 (journal). Journal summary lists trade 1 as qty 1; the fill and orders show 2 (summary typo).
- 716C: buy 2 @ 0.45 at 16:12:11.6Z. 0.40 stop at 16:12:56.9Z (45 s). Ladder 0.41 → 0.45 (each after a confirmed cancel). Sold 2 @ 0.55 (limit) at 16:17:59.7Z.
- 718C: buy 2 @ 0.35 (limit 0.36) at 16:28:16.5Z. 0.27 stop at 16:28:47.1Z (31 s). 0.32 at 16:33:41. Sold 2 @ 0.43 (limit) at 16:35:54.9Z.
- 718C: buy 1 @ 0.53 at 16:43:42.8Z. 0.30 stop at 16:44:08.0Z (25 s). 0.48 at 16:49:31. Stop filled 0.48 at 17:00:04.4Z.
- 719C: buy 2 @ 0.44 (limit 0.45) at 17:09:51.5Z. 0.30 stop at 17:10:20.8Z (29 s). Stop filled 0.30 at 17:11:10.6Z.

**Trade 1: SPY 716C, 2x, 0.45 → 0.55, +$20. Grade A− (correct sizing and early TP).**
- Score 4/6 (trend, structure, key_level, time) → T2 ($15), capped to T1 ($10) by the streak carried in. Stop SPY 712.87 below the breakout higher low, delta 0.216 → 0.40, risk $10 ≤ $10. Correct. Premium 0.45 inside the guide.
- Ladder: +20% → 0.41, +35% (peak 0.62) → breakeven 0.45 (order placed, not journaled). Giveback exit: trigger ~0.58, filled 0.55, within 3 min. Correct.
- Wrong (minor): stop placed 45 s after the fill. The breakeven stop move is missing from the journal.

**Trade 2: SPY 718C, 2x, 0.35 → 0.43, +$16. Grade A− (correct process).**
- Score 5/6 (missed volume) → T3 ($25). Streak reset by trade 1's win. Stop SPY 714.05 below the HOD-break retest, delta 0.178 → 0.27, risk $16 ≤ $25. Correct.
- Ladder +20% → 0.32. Peak 0.48 (+37%); giveback trigger ~0.45, filled 0.43. Correct.
- Wrong (minor): the breakeven step at +35% wasn't placed before the exit (the exit came first, so no cost). Stop at 31 s.

**Trade 3: SPY 718C, 1x, 0.53 → 0.48, −$5. Grade B+ (correct process, small controlled loss).**
- Score 6/6 at 08:44 PT → T4 ($35). Stop SPY 714.70, delta 0.25 → 0.30, risk $23 → floor(35/23) = 1. Correct. Premium 0.53 above the guide.
- Ladder: peak 0.67 (+26%) → 0.48 (entry −10%). Correct; filled on a wick.

**Trade 4: SPY 719C, 2x, 0.44 → 0.30, −$28. Grade C (oversized: Time scored after 09:00).**
- Fill 09:09:51 PT, after the 06:45-09:00 window, yet logged 6/6 with "time". The real score was 5/6 → T3 ($25). Risk $14/contract → 1 contract. Two contracts risked $28 > $25. The extra contract cost $14.
- Stop SPY 715.75 below the consolidation base, correct structure. The HOD breakout failed within ~1 min. Entry ~5 min after the 17:05 breakout bar, so check the no-chase rule; not verifiable from the journal (no entry_underlying).
- Also: a blank "ALERT ops: ?" NTFY went out at fill time (resent with a body). Stop placed at 29 s.

**Skips:** 3, consistent with v11 (stop too wide at 15:14Z; new HODs on weak volume 17:49Z and 18:00-18:13Z before the cutoff). No stop was tightened to force a fit.

**Pattern:** stop placement after the fill is still 25-45 s (6 of the last 7 trading days). The giveback exit worked on both +35% trades today (filled 2-3¢ under the trigger). That counts against yesterday's candidate (resting giveback stop): 1 miss and 2 working exits.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review: v12.** The engine derives the Time factor from `now_pt` (entry time PT) and overrides a hand-scored value. Evidence: trade 4 above (−$14 extra). Tiers, limits and caps unchanged. Tests: 29 OK.

## 2026-12-18 — no trades, $0 — playbook v12 (day 1)

Robinhood cross-check (759470560): one agent-initiated order, SPY 12/18 731C buy 1 @ 0.32 limit (gfd), created 16:49:27Z, cancelled 16:49:55Z, 0 filled. No other option orders. Realized P&L $0, which matches the journal. Flat, no open orders. Account $1,122.02 (journal).

**No trades.** No grades.
- Attempt: the 08:48 PT 731C setup scored 6/6, capped to T1 ($10) by the 2-loss streak carried in. The limit at the ask didn't fill within ~28 s. The order was cancelled with the cancel confirmed, and the agent did not chase. This is correct process.
- Journal nit: the summary logs the attempt at "15:49Z"; the order was created at 16:49:27Z (08:49 PT, which matches the notes). Off by one hour.
- Skips: consistent with v12 (stops too wide for T1, failed breakouts, chop, low volume, counter-trend flush, no trigger before the 18:15Z cutoff).
- The loss streak stays at 2, so the T1 cap carries into 12-21.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none (no trades).

## 2026-12-21 — no trades, $0 — playbook v12 (day 2)

Robinhood cross-check (759470560): no option orders created today. The journal says the same: 0 trades, realized $0, flat. Account $1,122.02 (journal).

**No trades.** No grades.
- 12 skips, consistent with v12. Most failed on structural stop width at the T1 ($10) cap from the 2-loss streak (07:15, 07:49, 08:19, 08:33, 08:44). Others failed on breadth, volume or chase, or on the 10:15 cutoff. No stop was tightened to force a fit.
- Process nits: the morning read skipped the news check on gappers. The 06:21 usage alert misstated the reset time (it said Fri 12-25; the actual reset was Mon 12-21 20:00 PT).
- Observation (not a rule change): T1 plus a 2-loss streak blocked every valid structure for the 2nd straight day. The tier dollars and the streak cap are Kevin's to change, so this is flagged only.
- The loss streak stays at 2, so the T1 cap carries into 12-22.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none (no trades).

## 2026-12-22 — 4 trades, −$40 (daily loss limit hit) — playbook v12 (day 3)

Robinhood cross-check (759470560): 4 round trips, all orders agent-initiated. P&L history: −$7, +$7, −$30, −$10, total −$40. This matches the journal. Flat, no open orders. Account $1,081.74 (journal).
- 722P: buy 1 @ 0.43 (limit 0.45) at 15:09:14.9Z. 0.35 stop at 15:09:43.6Z (29 s). Stop filled 0.36 at 15:11:01.5Z.
- 724P: buy 1 @ 0.27 (limit 0.30) at 16:17:02.3Z. 0.21 stop at 16:17:54.3Z (52 s). Cancel, then 0.27 at 16:20:56. Cancel, then 0.34 at 16:26:38. Stop filled 0.34 at 16:26:54.9Z. The journal exit time (08:28:47) is 2 min late.
- 729C: buy 3 @ 0.23 (limit 0.26) at 16:43:00.5Z. 0.13 stop at 16:43:30.3Z (30 s). Stop filled 0.13 at 17:03:05.1Z.
- 723P: buy 1 @ 0.32 (limit 0.34) at 17:31:07.8Z. 0.22 stop at 17:31:39.6Z (32 s). Stop filled 0.22 at 17:37:23.6Z.

**Trade 1: SPY 722P, 1x, 0.43 → 0.36, −$7. Grade B (correct process, stop very tight).**
- Score 5/6 (missed volume, 1.46x) → T3, capped to T1 ($10) by the 2-loss streak. Stop SPY 726.32 above the 07:05 bar high, delta 0.184 → 0.35, risk $8. Correct. With trend (SPY under VWAP, lower highs).
- Wrong: the structure sat only ~$0.43 from entry, so a 5¢ poke above it (726.37) stopped the trade, and SPY then fell to 725.87. The fill came ~4 min after the trigger bar; the chase can't be checked (no entry_underlying).

**Trade 2: SPY 724P, 1x, 0.27 → 0.34, +$7. Grade A− (correct process).**
- Score 6/6, still T1 ($10) on a 3-loss streak. Stop SPY 727.02, delta 0.183 → 0.21, risk $6. Correct.
- Ladder: +35% → breakeven 0.27, then +50% (peak 0.455, +69%) → lock +25% = 0.34. Cancel-confirm-replace done both times. The lock stop filled 17 s after it was placed, so the giveback rule had no time to act.
- Wrong (minor): stop placed 52 s after the fill. The 08:17:59 STOP NTFY was malformed ("? -> ?"). The win reset the streak.

**Trade 3: SPY 729C, 3x, 0.23 → 0.13, −$30. Grade C (oversized: Trend scored under VWAP, counter-trend).**
- Logged 6/6 → T4 ($35). Stop SPY 726.50, delta 0.20 → 0.13, risk $10 → 3 contracts = $30. The math is right for the score given.
- Wrong: at 08:43 PT SPY was ~726.9. Session VWAP from the 5-minute bars was ~727.23, and the session had lower highs from 728.79. The Trend factor needs price on the call side of VWAP, so the real score was at most 5/6 → T3 ($25) → 2 contracts at $20. The extra contract cost $10. The key level is also doubtful (727 is not a $5 round number or a session high). This was a counter-trend call on a down day, which v12 §5 rules out. SPY flushed to 725.14.

**Trade 4: SPY 723P, 1x, 0.32 → 0.22, −$10. Grade B (correct process, late in the day).**
- Score 5/6 (Time correctly off at 09:31) → T3, capped at $10 by the remaining daily room ($40 − $30). Stop SPY 725.15 above the trigger bar high, delta 0.23 → 0.22, risk $10. Correct. With trend; the trigger was a LOD break on 41k volume.
- Wrong: SPY reclaimed the level within 6 min (high 725.50). The skip of the 09:25 low-volume break was correct.

**Skips:** consistent with v12 (the 09:23 wick with no confirmation; the 09:25 low-volume LOD break).

**Pattern:** stop placement after the fill was again 29-52 s (7 of the last 8 trading days). Trades 1 and 4 were stopped by small pokes ($0.05-0.35) through the structural level before the move resumed. Flagged only. The NTFY fill line showed "max risk $?" because `risk` was passed instead of `max_risk` (trade 4).

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review: v13.** When `vwap` is passed, the engine removes the Trend point if price is on the wrong side of VWAP for the trade side (it never adds the point). Evidence: trade 3 above (−$10 extra). Tiers, limits and caps unchanged. Tests: 30 OK. The streak is 2 losses (trades 3 and 4), so the T1 cap carries into 12-23.

## 2026-12-23 — 1 trade, −$2 — playbook v13 (day 1)

Robinhood cross-check (759470560): 1 round trip, all orders agent-initiated. P&L history: −$2. This matches the journal. Flat, no open orders. Account ~$1,079.74 (journal).
- 733C: buy 1 @ 0.24 (limit 0.26) at 17:45:51.7Z. 0.15 stop at 17:46:29.3Z (38 s). Cancelled at 17:50:22, then 0.22 placed at 17:50:31 (cancel-confirm-replace, 9 s with no stop). Stop filled 0.22 at 17:52:14.7Z.

**Trade 1: SPY 733C, 1x, 0.24 → 0.22, −$2. Grade A− (correct process, small loss).**
- Score 5/6 (trend, structure, key_level, breadth, volume; Time off at 09:45) → T3, capped to T1 ($10) by the 2-loss streak. Stop SPY 731.35 below the 09:43 breakout bar low, delta .237 → 0.15, risk $9. Correct. With trend (above VWAP ~729.9), and QQQ/SMH confirmed. This was the first long-side setup of the day where the structure fit the cap.
- Ladder: peak 0.295 (+23%) → stop to entry −10% = 0.22 per §8. Done correctly with cancel-confirm-replace. SPY faded from the 731.96 HOD and filled the stop. The ladder turned a possible −$9 into −$2.
- Wrong (minor): stop placed 38 s after the fill (the same pattern as before, now 8 of 9 days). The fill came ~2 min after the 09:43 trigger bar; the chase can't be checked (no entry_underlying in the journal).

**Skips (6):** consistent with v13. 07:18, 07:21, 07:56 and 09:39 were valid setups, but the structural stop did not fit the $10 T1 cap, and there was no lower-delta substitution (correct). At 08:47 the bar had already reversed through the stop (correct). At 09:26 QQQ/SMH did not confirm (correct; the filter was not loosened). The v13 VWAP-trend check did not change any score today.

**Pattern / flags (not rule changes):** this is the 3rd straight session where the T1 streak cap blocked most valid structures (4 of 6 skips today). Tier dollars and the streak cap are Kevin's to change. The streak is now 3 losses, so the T1 cap carries into 12-24 (a half-day session).

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. One trade, process correct; the only miss (stop delay) is execution, not a rule. The ladder that decided the outcome is Kevin's (12-07).

## 2026-12-24 — no trades, $0 — playbook v13 (day 2, half-day session)

Robinhood cross-check (759470560): no option orders today, which matches the journal. The account is flat at ~$1,079.69.

**No trades.** No grades.
- At 07:03 PT there was a valid T1 setup: HOD break, score 5 (no volume), 1x 741C @0.22, stop 0.13. The order review was clean, but the session permission check denied `place_option_order`. The trader did not retry or work around it, which was correct, and sent an NTFY alert.
- Later HOD breaks (07:14, 07:30-07:45, 08:10, 08:20-08:25) were not attempted because placement stayed blocked. Several of them had low volume anyway.
- Fix after close: commit 180e049 allows option order place/cancel for the unattended trader. Check that the allow rule is in effect at the next run.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none (no trades). The streak stays at 3 losses, so the T1 cap carries into the next session.

## 2026-12-25 — no trading (holiday/closed)

Christmas Day: the NYSE is closed. The trader logged the closure at 06:21 PT and stopped. No trades, no grades, no rule change. The streak and the T1 cap carry over unchanged to the next session.

## 2026-12-28 — 1 trade, +$15 — playbook v13 (day 3)

Robinhood cross-check (759470560): 1 round trip, all 4 orders agent-initiated. P&L history: +$15. This matches the journal. Flat, no open orders. Account ~$1,094.64 (journal).
- 738C: buy 1 @ 0.24 (limit 0.25) at 16:37:51.9Z. Stop 0.14 at 16:38:26.1Z (34 s). Cancelled at 16:49:44.0Z, then 0.30 placed at 16:49:55.8Z (cancel-confirm-replace, 12 s with no stop). The 0.30 stop was cancelled at 16:52:52.1Z, then a sell limit 0.38 at 16:53:03.0Z filled at 0.39 (10 s with no stop).

**Trade 1: SPY 738C, 1x, 0.24 → 0.39, +$15. Grade A− (correct process, good outcome).**
- Score 6/6 (trend, structure, key_level, breadth, volume, time) → T4, capped to T1 ($10) by the 3-loss streak. The flag breakout above 736.64 closed at 736.68 on 2.35x volume, with QQQ/SMH confirming. Price was above VWAP (736.30), so the v13 trend check passed. Stop SPY 736.25 (below VWAP), delta 0.23 → 0.14, risk $10. Correct. Entry at SPY 736.66 was at the trigger close, so there was no chase.
- Ladder: the peak jumped from under +20% to +50% between checks (mark 0.395). The stop went straight to lock +25% = 0.30. Correct per §8, with cancel-confirm-replace.
- Exit: peak +64.6%, then early TP per §8 on 2 lower 1-minute highs (737.34, 737.34) after the 737.35 session high. The trigger was thin: both highs were only 1¢ below the high and equal to each other. Still within the rule's wording. The sale locked +62.5% against the +25% stop.
- Wrong (minor): stop placed 34 s after the fill (now 9 of the last 10 trading days). There were 10-12 s gaps with no stop during the replace and the exit, which the one-close-order rule makes unavoidable.

**Skips (6):** consistent with v13. 07:48 was a 6/6 put, but the delta-converted stop ($11) did not fit the $10 T1 cap, and there was no lower-delta substitution (correct). 07:10 was a no-chase skip (correct). 09:02 was a failed range breakout (correct). The 10:15 put watch never got a valid close (correct).

**Pattern / flags (not rule changes):** the T1 streak cap again blocked a valid 6/6 structure (07:48). The win resets the loss streak to 0, so full tiers apply on 12-29. The early TP fired on equal 1-minute highs only 1¢ under the session high. Watch whether this trigger cuts winners short. One case is not evidence.

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. One trade, process correct; the only misses (stop delay, short unprotected gaps) are execution, not a rule.

## 2026-12-29 — 1 trade, +$5 — playbook v13 (day 4)

Robinhood cross-check (759470560): 1 round trip, all 6 orders agent-initiated. P&L history: +$5. This matches the journal. Flat, no open orders. Account ~$1,099.59 (journal).
- 735P: a 2x buy limit 0.28 at 15:14:43Z was cancelled unfilled at 15:15:12Z. Then a 1x buy limit 0.28 at 15:15:49.9Z filled at 0.23 at 15:15:50.1Z. Stop 0.04 at 15:17:20.8Z (31 s). Replaced with 0.21 at 15:54:41Z (11 s gap), then 0.23 at 15:58:54Z (12 s gap). That stop was cancelled at 16:04:40Z, and a sell limit 0.28 at 16:04:52.9Z filled at 0.28 (12 s with no stop).

**Trade 1: SPY 735P, 1x, 0.23 → 0.28, +$5. Grade A− (correct process, small win).**
- Score 5/6 (trend, structure, key_level, volume, time; no breadth) → T3 ($25). The loss streak was 0, so the full tier applied. Structural stop SPY 737.86, delta-converted to 0.04, risk $19, 1 contract. Correct. The first 2x order would have risked $38, over the T3 cap. It was cancelled before any fill and corrected to 1x. Good catch, but sizing should be right before the first order goes in.
- Ladder: peak 0.285 (+24%) → stop to entry −10% = 0.21. Peak 0.315 (+37%) → breakeven 0.23. Both correct per §8, with cancel-confirm-replace.
- Exit: peak 0.325 (+41%), then the mark gave back 25% of the gain within 3 minutes. That is the §8 early TP, and the sale at 0.28 locked +22% against the breakeven stop. Correct.
- Wrong (minor): the 1x entry limit was 0.28, 5¢ above the 0.23 fill. It filled well, but the limit is loose for a $0.23 contract. The stop went in 31 s after the fill (10 of the last 11 trading days). There were 11-12 s gaps with no stop during each replace and the exit; the one-close-order rule makes these unavoidable.

**Skips (13):** consistent with v13. The 09:11 and 10:02 put triggers fell between strikes: 735P delta 0.29-0.31, 734P delta 0.15, both outside the §6 0.18-0.25 band. The skips were correct. Neither trigger followed through (10:02 bounced to 736.16). The 09:04 skip (score 4, delta) and the chop/volume skips were also correct. No entries after 10:15 PT; flat.

**Pattern / flags (not rule changes):** the delta band blocked 2 triggers today, and both would have been small or losing. So far there is no evidence for widening it. The early TP on giveback again took a modest gain (+22%) from a +41% peak. Keep tracking whether early TPs cut winners short (12-28 and 12-29 so far).

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. One trade, process correct; the misses (2x order over cap, cancelled before any fill; 31 s stop delay; loose entry limit) are execution, not a rule.

## 2026-12-30 — 3 trades, +$4 — playbook v14 (day 1; capital-scaled tiers $12/$18/$30/$42)

Robinhood cross-check (759470560): 3 round trips, all 9 orders agent-initiated. P&L history: +$46, −$9, −$33 = +$4. This matches the journal. Flat, no open orders. day_account 1103.27 is set in config.json.
- 733P: buy 1 @ 0.31 (limit 0.32) at 15:31:14.6Z. Stop 0.10 at 15:31:43.5Z (29 s). Replaced with 0.28 at 15:34:03Z (12 s gap), then 0.78 at 15:37:08.9Z (12 s gap). Stop filled at 0.77 at 15:38:40Z.
- 730P: buy 3 @ 0.32 at 16:13:36Z. Stop 0.21 at 16:14:11.5Z (35 s). Replaced with 0.29 at 16:25:55Z (12 s gap). Stop filled at 0.29 at 16:35:52Z.
- 729P: buy 3 @ 0.29 at 16:49:16.9Z. Stop 0.18 at 16:50:26.1Z (**69 s**). Stop filled at 0.18 at 16:52:03Z.

**Trade 1: SPY 733P, 1x, 0.31 → 0.77, +$46. Grade B+ (good process with one sizing miss, good outcome).**
- Score 6/6 → T4 $42. The trigger was a close below the LOD on 1.2x the 1.5x volume bar, with QQQ/SMH confirming. Structural stop SPY 736.05, delta 0.214 → 0.10, risk $21/contract. Correct.
- Ladder: peak +34% → entry −10% (0.28). Peak +237% → trail 75% of peak (0.78). Correct per §8, with cancel-confirm-replace.
- Wrong: **undersized**. floor($42 / $21) = 2 contracts, but only 1 was bought. With 2 contracts the trade would have made about +$92 (§8 half at +50% plus the trail). The engine's contract count must be used as given.
- Exit: the 25%-giveback early TP (≈0.86) could not fire between 1-minute checks. The mark went from 1.045 to the 0.78 trail within ~1 minute, so the trail stop did its job.

**Trade 2: SPY 730P, 3x, 0.32 → 0.29, −$9. Grade A− (correct process, small loss).**
- Score 6/6 → T4. This was a re-break of the LOD on volume (16:09-16:10 bars) with QQQ at new lows. The 16:08 skip (no breadth) just before it was correct. Stop SPY 733.05, delta 0.194 → 0.21, risk $11/contract × 3 = $33 ≤ $42. Correct.
- Ladder: peak +20.3% → 0.29 (entry −10%). Correct. The peak reached +26.6% (short of +35% breakeven and +50% half-sell), then the stop filled. The rule worked as designed.
- Wrong (minor): 35 s stop delay.

**Trade 3: SPY 729P, 3x, 0.29 → 0.18, −$33. Grade C+ (process gaps, loss).**
- Score logged 6/6 → T4. Risk $11/contract × 3 = $33, a valid size for $42. The stop was at SPY 731.92, above the 16:44 high.
- Wrong: (a) **69 s with no stop** after the fill, the worst this month. (b) The journal has no trigger bar, volume multiple or entry_underlying, so no-chase (≤ $0.60) and the volume factor cannot be verified. The 08:44 skip, 5 minutes earlier, was for volume under 1.5x at the same level. (c) This was the third breakdown short of the session, and SPY reclaimed the trigger within 2 minutes.
- Lesson: log the trigger bar, volume multiple and entry_underlying for every fill, as trades 1 and 2 did.

**Skips:** 16:08 (breadth not confirming) and 16:44 (volume 1.2x) were correct. The 17:50 T1 setup that retested above the trigger before entry was a correct no-chase skip. Entry cutoff was respected and the session was flat.

**Pattern / flags (not rule changes):**
- Today the first breakdown of the trend leg won and the later re-breaks of new lows lost (−$9, −$33). This is one day of evidence; watch whether third-or-later same-direction entries underperform.
- Stop delay: 29/35/69 s (now 11 of the last 12 trading days).
- Undersizing on trade 1 cost about $46 of edge.
- 2 straight losses: **the T1 cap ($12 scaled) applies to the next trade on 12-31.**

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. Today's misses (undersizing, stop delay, missing trigger log) are execution of existing rules. The re-entry pattern rests on one day only, so it is not enough evidence.

## 2026-12-31 — 2 trades, +$45 — playbook v14 (day 2; tiers $12/$18/$30/$43)

Robinhood cross-check (759470560): 2 round trips, all 8 orders agent-initiated. P&L history: +$23, +$22 = +$45. This matches the journal. Flat, no open orders. day_account 1148.13 is set in config.json.
- 719P: buy 1 @ 0.48 (limit 0.50) at 16:06:58.2Z. Stop 0.39 at 16:07:32.3Z (34 s). Replaced with 0.43 at 16:14:25Z (10 s gap), then 0.72 at 16:30:05.7Z (11 s gap). Stop filled at 0.71 at 16:30:54.8Z.
- 717P: buy 2 @ 0.40 at 17:39:25.6Z. Stop 0.27 at 17:39:52.8Z (27 s). Replaced with 0.40 at 17:43:02.8Z (10 s gap). That stop was cancelled at 17:45:48.6Z, and a sell limit 0.50 filled 2 @ 0.51 at 17:45:59.4Z (11 s with no stop).

**Trade 1: SPY 719P, 1x, 0.48 → 0.71, +$23. Grade B+ (good entry and sizing, ladder gap, good outcome).**
- Score 6/6 (trend, structure, key_level, breadth, volume, time), capped at T1 $12 by the 2-loss rule. Correct. The trigger was a 1-minute close below the low on ~3.5x volume, with QQQ and SMH at new lows. Structural stop SPY 723.10 (above the 16:04 lower high), delta 0.20 → 0.39, risk $9, 1 contract. Correct. The 07:41 skip (0 contracts at T1, $0.59 past the trigger) was also correct.
- Ladder: peak +22% → entry −10% (0.43). Correct. Peak +101% → trail 75% of peak (0.72). Correct.
- Wrong: no stop move is logged between 08:14 and 08:30 PT. If the mark passed +35%, +50% and +80% in that window, the breakeven, lock +25% (0.60) and lock +40% (0.67) steps were missed. The +100% trail made it harmless today. Not verified against minute bars. The 25%-giveback early TP (≈0.84) again could not fire before the trail filled within about a minute (same as 12-30 trade 1).

**Trade 2: SPY 717P, 2x, 0.40 → 0.51, +$22. Grade A− (correct process, small win).**
- Score 5/6 (no time factor) → T3 $30. The trigger was a close below the 720.095 session low on 1.8x volume, with QQQ and SMH confirming. The first order was blocked by the permission classifier. After Kevin approved, entry came at 17:39Z with SPY 719.70, $0.375 past the trigger close (within the $0.60 no-chase). Stop SPY 720.30 → 0.27, risk $13 × 2 = $26 ≤ $30. Correct. It was re-sized at the new fill price (2 contracts, not the earlier 4).
- Ladder: peak +46% → breakeven (0.40). Correct. +50% (half sale) was not reached.
- Exit: the option gave back 25% of its peak gain within 3 minutes (0.585 → 0.525), so the §8 early TP sold at 0.51. Correct.
- Wrong (minor): 27 s stop delay; 10-11 s unprotected gaps during the replace and the exit.

**Skips (5):** 07:41 (T1 size 0, chase), 17:16 (QQQ not confirming), 17:22 (breakdown reversed before the order), 17:31 (key_level not met, poor reward-to-risk) and the 17:46-18:15 flat checks. All consistent with v14. Entry cutoff respected; flat.

**Pattern / flags (not rule changes):**
- The 2-loss T1 cap held trade 1 to 1 contract on a +101% runner (a full T4 would have been 4 contracts, about +$92). That rule is Kevin's; noted only.
- Early TP vs. trail: on fast moves (12-30 trade 1, 12-31 trade 1) the trail filled before the giveback check could act. On slow fades (12-29, 12-31 trade 2) the giveback TP worked. No change needed.
- Today the later breakdown entry won (trade 2), which weakens yesterday's flag that later same-direction entries underperform.
- Stop delay: 34/27 s (now 12 of the last 13 trading days).

**Shadow pairs (Section 11):** none (retired in v11).

**Rule change by the review:** none. Both trades followed v14. The ladder-logging gap and stop delay are execution, not a rule.

## 2027-01-01 (Fri) — daily review

no trading (holiday/closed): New Year's Day. No trades, no shadow pairs, no rule change (v14 stands). Next session Mon 2027-01-04.
