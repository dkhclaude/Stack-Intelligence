import os
os.environ["SPY0DTE_CAPITAL_SCALING"] = "0"  # tests assert the base (unscaled) values
import unittest

import engine as e
import notify as n

ALL = {f: True for f in e.FACTORS}


def factors(k):
    return {f: i < k for i, f in enumerate(e.FACTORS)}


class Score(unittest.TestCase):
    def test_trend_vwap_side_v13(self):
        # 12-22 trade 3: call scored trend with SPY 726.90 under VWAP 727.23
        r = e.score(dict(ALL, side="call", price=726.90, vwap=727.23))
        self.assertEqual(r["score"], 5)
        self.assertIn("trend", r["factors_missed"])
        r = e.score(dict(ALL, side="put", price=724.73, vwap=726.90))
        self.assertEqual(r["score"], 6)
        r = e.score(dict(ALL, trend=False, side="call", price=728, vwap=727))
        self.assertEqual(r["score"], 5)  # never adds the point
        with self.assertRaises(ValueError):
            e.score(dict(ALL, side="long", price=1, vwap=2))
        # size() fills side/price from the trade when vwap is in factors
        r = e.size(dict(factors=dict(ALL, vwap=727.23), side="call", entry_premium=0.23,
                        delta=0.20, entry_underlying=726.90, stop_underlying=726.40,
                        account_value=1121.74, realized_pnl=0, consecutive_losses=0))
        self.assertEqual(r["score"], 5)

    def test_time_derived_from_now_pt(self):
        # v12: 12-17 trade 4 scored "time" at 09:10 PT -> must be 5/6 T3, not T4
        r = e.score(dict(ALL, now_pt="09:10"))
        self.assertEqual((r["score"], r["tier"]), (5, "T3"))
        self.assertIn("time", r["factors_missed"])
        r = e.score(dict(ALL, time=False, now_pt="08:44"))
        self.assertEqual((r["score"], r["tier"]), (6, "T4"))

    def test_tiers(self):
        expected = {0: None, 1: None, 2: None, 3: ("T1", 10), 4: ("T2", 15), 5: ("T3", 25), 6: ("T4", 35)}
        for k, exp in expected.items():
            r = e.score(factors(k))
            self.assertEqual(r["score"], k)
            self.assertEqual(r["tier"], exp and exp[0])
            self.assertEqual(r["max_risk"], exp[1] if exp else 0)

    def test_unknown_factor(self):
        with self.assertRaises(ValueError):
            e.score({"vibes": True})

    def test_time_and_volume(self):
        self.assertTrue(e.in_time_window("06:45"))
        self.assertTrue(e.in_time_window("09:00"))
        self.assertFalse(e.in_time_window("09:01"))
        self.assertTrue(e.volume_factor(150, [100] * 10))
        self.assertFalse(e.volume_factor(149, [100] * 10))
        self.assertFalse(e.volume_factor(500, [100] * 9))


class Limits(unittest.TestCase):
    def test_daily_loss(self):
        self.assertEqual(e.daily_loss_limit(0), 40)
        self.assertEqual(e.daily_loss_limit(-20), 40)
        self.assertEqual(e.daily_loss_limit(30), 55)
        self.assertEqual(e.daily_loss_limit(500), 75)

    def test_streak_cap_suspended_date(self):
        cfg = {**e.CFG, "losing_streak_cap": {**e.CFG["losing_streak_cap"], "suspended_dates": ["2026-12-16"]}}
        self.assertEqual(e.effective_tier(e.score(ALL), 3, cfg, "2026-12-16")["tier"], "T4")
        self.assertEqual(e.effective_tier(e.score(ALL), 3, cfg, "2026-12-17")["tier"], "T1")

    def test_streak_cap(self):
        eff = e.effective_tier(e.score(ALL), 2, date="2026-12-17")
        self.assertEqual((eff["tier"], eff["max_risk"], eff["capped"]), ("T1", 10, True))
        self.assertEqual(e.effective_tier(e.score(ALL), 1)["tier"], "T4")


class Size(unittest.TestCase):
    base = dict(factors=factors(5), entry_premium=0.40, delta=0.20, entry_underlying=600.0,
                stop_underlying=599.0, account_value=500, realized_pnl=0, consecutive_losses=0, side="call")

    def test_delta_stop_and_size(self):
        r = e.size(self.base)
        self.assertEqual(r["option_stop"], 0.20)       # 0.40 - 0.20*1.00
        self.assertEqual(r["risk_per_contract"], 20.0)
        self.assertEqual(r["contracts"], 1)            # T3 $25 / $20
        self.assertTrue(r["trade"])

    def test_skip_when_stop_does_not_fit(self):
        r = e.size({**self.base, "factors": factors(3), "stop_underlying": 598.0})  # $40/contract vs $10
        self.assertFalse(r["trade"])
        self.assertIn("per-trade cap", r["reason"])

    def test_account_cap(self):
        r = e.size({**self.base, "factors": ALL, "stop_underlying": 599.8, "account_value": 100})
        self.assertEqual(r["contracts"], 0)           # 30% of $100 = $30 < $40 premium
        self.assertIn("30%", r["reason"])

    def test_daily_room_limits_risk(self):
        r = e.size({**self.base, "realized_pnl": -30})  # limit 40, room 10 < $20/contract
        self.assertFalse(r["trade"])
        r = e.size({**self.base, "realized_pnl": -40})
        self.assertIn("daily loss limit", r["reason"])

    def test_wrong_side_stop(self):
        self.assertFalse(e.size({**self.base, "stop_underlying": 601})["trade"])
        put = {**self.base, "side": "put", "stop_underlying": 601}
        self.assertTrue(e.size(put)["trade"])

    def test_open_position_limits(self):
        cfg2 = {**e.CFG, "max_open_positions": 2}  # v5-v10 two-position mode; v11 live config is 1
        r = e.size({**self.base, "open_positions": 2}, cfg2)
        self.assertFalse(r["trade"])
        self.assertIn("max open positions", r["reason"])
        r = e.size({**self.base, "open_positions": 1, "open_risk": 25}, cfg2)  # room 40-25=15 < $20
        self.assertFalse(r["trade"])
        r = e.size({**self.base, "open_positions": 1, "open_risk": 15}, cfg2)  # room 25 -> 1 contract
        self.assertEqual(r["contracts"], 1)
        r = e.size({**self.base, "open_positions": 1, "open_premium": 120}, cfg2)  # 150-120=30 < $40 premium
        self.assertEqual(r["contracts"], 0)
        self.assertIn("30%", r["reason"])

    def test_v11_single_position(self):
        r = e.size({**self.base, "open_positions": 1})
        self.assertFalse(r["trade"])
        self.assertIn("max open positions", r["reason"])

    def test_no_trade_low_score(self):
        self.assertFalse(e.size({**self.base, "factors": factors(2)})["trade"])


class Exits(unittest.TestCase):
    def test_ladder(self):
        self.assertFalse(e.next_stop(0.40, 0.47, 0.20)["move"])          # +17.5%
        self.assertEqual(e.next_stop(0.40, 0.48, 0.20)["stop"], 0.36)    # +20% -> entry -10% (Kevin 12-07)
        self.assertFalse(e.next_stop(0.40, 0.53, 0.36)["move"])          # +32.5%: still entry -10%
        self.assertEqual(e.next_stop(0.40, 0.54, 0.36)["stop"], 0.40)    # +35% -> BE
        self.assertEqual(e.next_stop(0.40, 0.60, 0.40)["stop"], 0.50)    # +50% -> +25%
        self.assertEqual(e.next_stop(0.40, 0.72, 0.50)["stop"], 0.56)    # +80% -> +40%
        self.assertEqual(e.next_stop(0.40, 0.80, 0.56)["stop"], 0.60)    # +100% -> 75% of peak

    def test_never_down(self):
        r = e.next_stop(0.40, 0.52, 0.45)
        self.assertFalse(r["move"])
        self.assertEqual(r["stop"], 0.45)

    def test_trail_min_step(self):
        self.assertFalse(e.next_stop(0.40, 0.82, 0.60)["move"])          # 0.61 is +0.01
        self.assertEqual(e.next_stop(0.40, 0.84, 0.60)["stop"], 0.63)    # +0.03

    def test_scale_out(self):
        self.assertEqual(e.scale_out(1, 0.40, 0.70, False), 0)
        self.assertEqual(e.scale_out(2, 0.40, 0.60, False), 1)
        self.assertEqual(e.scale_out(3, 0.40, 0.60, False), 1)
        self.assertEqual(e.scale_out(4, 0.40, 0.59, False), 0)
        self.assertEqual(e.scale_out(4, 0.40, 0.60, True), 0)


class Notify(unittest.TestCase):
    def test_alert_message(self):
        title, body = n.format_message("alert", {"topic": "usage", "text": "7-day usage 85%"})
        self.assertEqual(title, "ALERT usage")
        self.assertIn("85%", body)

    def test_fill_requires_score(self):
        with self.assertRaises(ValueError):
            n.format_message("fill", {"symbol": "SPY"})
        t, b = n.format_message("fill", {"symbol": "SPY 600C", "side": "buy", "qty": 1, "price": 0.4,
                                         "score": 5, "tier": "T3", "factors": ["trend", "volume"]})
        self.assertIn("score 5/6 T3", b)
        self.assertIn("trend, volume", b)


if __name__ == "__main__":
    unittest.main()


class CapitalScaling(unittest.TestCase):
    def test_scaled_values(self):
        cfg = e.load_config()
        cfg["capital_scaling"] = {"enabled": True, "base_account": 896.45, "day_account": 1224.74}
        os.environ.pop("SPY0DTE_CAPITAL_SCALING", None)
        try:
            s = e.apply_capital_scaling(cfg)
        finally:
            os.environ["SPY0DTE_CAPITAL_SCALING"] = "0"
        self.assertEqual([s["tiers"][k]["max_risk"] for k in "3456"], [13, 20, 34, 47])
        self.assertEqual((s["daily_loss"]["base"], s["daily_loss"]["max"]), (54, 102))
        self.assertEqual(cfg["tiers"]["3"]["max_risk"], 10)  # base untouched

    def test_disabled(self):
        cfg = e.load_config()
        cfg["capital_scaling"] = {"enabled": False, "base_account": 100, "day_account": 200}
        self.assertIs(e.apply_capital_scaling(cfg), cfg)
