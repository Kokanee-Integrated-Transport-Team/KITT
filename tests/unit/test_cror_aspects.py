"""Tests for the CROR aspect table and aspect choice (services/pi_services/cror_aspects.py).

SAFETY: every test that removes, ages or corrupts one input checks that the signal falls to 439 Stop.
Text only, no hardware.
"""

import itertools
import math
import unittest
from dataclasses import replace

from services.pi_services import cror_aspects as ca

NOW = 1000.0
R = ca.Reading


def fresh(value):
    return R(value, NOW - 0.1)


def turnout(name="T1", wanted=ca.STRAIGHT, **changes):
    base = ca.TurnoutInput(name, wanted, lined=fresh(wanted), foul=fresh(ca.CLEAR), lock=fresh(ca.LOCKED))
    return replace(base, **changes)


def block(name="north_main", **changes):
    base = ca.BlockInput(name, occupancy=fresh(ca.CLEAR), district=fresh(ca.LIVE))
    return replace(base, **changes)


def good(speed=ca.NORMAL, next_aspect="405", wanted=None, **changes):
    wanted = wanted or (ca.DIVERGING if speed == ca.SLOW else ca.STRAIGHT)
    base = ca.SignalInputs(
        signal="T1F",
        route_requested=True,
        speed=speed,
        turnouts=(turnout("T1", wanted),),
        blocks=(block("north_main"),),
        reservation=fresh(ca.RESERVED),
        conflicts=fresh(ca.NONE),
        next_set=fresh(next_aspect),
        next_reported=fresh(next_aspect),
    )
    return replace(base, **changes)


class TableTests(unittest.TestCase):
    def test_every_rule_once(self):
        expected = [str(n) for n in range(405, 440) if n != 437] + ["414A", "419A", "425A", "432A", "433A", "434A"]
        self.assertEqual(sorted(ca.ASPECTS), sorted(expected))

    def test_three_heads_one_lamp_each(self):
        for aspect in ca.ASPECTS.values():
            self.assertEqual(len(aspect.heads), 3, aspect.rule)
            for lamp in aspect.heads:
                self.assertIn(lamp.colour, ca.COLOURS, aspect.rule)

    def test_each_head_uses_all_three_colours(self):
        # Part 2: nine lamps (R, Y, G in each of three heads) are needed and enough.
        for head in range(3):
            colours = {a.heads[head].colour for a in ca.ASPECTS.values()}
            self.assertEqual(colours, set(ca.COLOURS), f"head {head}")

    def test_lamps_without_dv_are_unique(self):
        # Without the DV plate, no two aspects may light the same lamps, or a driver could not tell them apart.
        seen = {}
        for aspect in ca.ASPECTS.values():
            key = (aspect.lamps, aspect.dv)
            self.assertNotIn(key, seen, f"{aspect.rule} looks like {seen.get(key)}")
            seen[key] = aspect.rule

    def test_dv_family_pairs(self):
        pairs = {"408": "409", "414A": "414", "419A": "419", "425A": "425", "428": "431", "429": "435",
                 "430": "436", "432A": "432", "433A": "433", "434A": "434"}
        for dv, plain in pairs.items():
            self.assertTrue(ca.ASPECTS[dv].dv)
            self.assertFalse(ca.ASPECTS[plain].dv)
            self.assertEqual(ca.ASPECTS[dv].lamps, ca.ASPECTS[plain].lamps, dv)

    def test_used_set(self):
        used = sorted(r for r, a in ca.ASPECTS.items() if a.used)
        self.assertEqual(used, ["405", "409", "411", "431", "434", "435", "438", "439"])

    def test_stop_lamps(self):
        self.assertEqual(ca.ASPECTS["439"].lamps, "R/R/R")
        self.assertEqual(ca.lamps("999"), ca.ASPECTS["439"].heads)
        self.assertEqual(ca.lamps(None), ca.ASPECTS["439"].heads)

    def test_bad_spec_refused(self):
        with self.assertRaises(ValueError):
            ca._heads("R/R")
        with self.assertRaises(ValueError):
            ca._heads("R/B/R")


class NextClassTests(unittest.TestCase):
    def test_classes(self):
        for rule in ("405", "409", "411"):
            self.assertEqual(ca.next_class(rule), ca.NEXT_CLEAR)
        for rule in ("431", "434", "435"):
            self.assertEqual(ca.next_class(rule), ca.NEXT_SLOW)
        for rule in ("439", "436", "437", "438", "406", "428", "", None, "dark", "unknown"):
            self.assertEqual(ca.next_class(rule), ca.NEXT_STOP, rule)

    def test_more_restrictive(self):
        self.assertEqual(ca.more_restrictive(ca.NEXT_CLEAR, ca.NEXT_SLOW), ca.NEXT_SLOW)
        self.assertEqual(ca.more_restrictive(ca.NEXT_SLOW, ca.NEXT_STOP), ca.NEXT_STOP)
        self.assertEqual(ca.more_restrictive(ca.NEXT_CLEAR), ca.NEXT_CLEAR)
        self.assertEqual(ca.more_restrictive(ca.NEXT_CLEAR, "garbage"), ca.NEXT_STOP)
        self.assertEqual(ca.more_restrictive(), ca.NEXT_STOP)
        self.assertEqual(ca.more_restrictive(ca.NEXT_CLEAR, ["x"]), ca.NEXT_STOP)
        self.assertEqual(ca.next_class(["405"]), ca.NEXT_STOP)


class ChooseTests(unittest.TestCase):
    def test_table(self):
        cases = {
            (ca.NORMAL, "405"): "405", (ca.NORMAL, "411"): "405", (ca.NORMAL, "409"): "405",
            (ca.NORMAL, "431"): "409", (ca.NORMAL, "434"): "409", (ca.NORMAL, "435"): "409",
            (ca.NORMAL, "439"): "411", (ca.NORMAL, "438"): "411", (ca.NORMAL, "436"): "411",
            (ca.SLOW, "405"): "431", (ca.SLOW, "411"): "431",
            (ca.SLOW, "431"): "434", (ca.SLOW, "435"): "434",
            (ca.SLOW, "439"): "435", (ca.SLOW, "438"): "435",
        }
        for (speed, nxt), want in cases.items():
            d = ca.choose(good(speed, nxt), NOW)
            self.assertEqual(d.aspect, want, (speed, nxt, d.reasons))
            self.assertEqual(d.reasons, ())
            self.assertTrue(ca.ASPECTS[d.aspect].used)

    def test_unknown_or_stale_next_is_stop_class(self):
        for reading in (ca.MISSING, R("405", NOW - 10), R("405", None), R(None, NOW), R("405", NOW + 5)):
            for field_name in ("next_set", "next_reported"):
                self.assertEqual(ca.choose(replace(good(), **{field_name: reading}), NOW).aspect, "411", reading)
                slow = replace(good(ca.SLOW), **{field_name: reading})
                self.assertEqual(ca.choose(slow, NOW).aspect, "435", reading)

    def test_next_takes_the_more_restrictive(self):
        mixed = replace(good(), next_set=fresh("405"), next_reported=fresh("435"))
        self.assertEqual(ca.choose(mixed, NOW).aspect, "409")
        mixed = replace(good(), next_set=fresh("431"), next_reported=fresh("439"))
        self.assertEqual(ca.choose(mixed, NOW).aspect, "411")
        odd = replace(good(), next_reported=R(["405"], NOW))
        self.assertEqual(ca.choose(odd, NOW).aspect, "411")

    def test_default_is_stop(self):
        d = ca.choose(ca.SignalInputs("T1F"), NOW)
        self.assertEqual(d.aspect, "439")
        self.assertFalse(d.proceed)
        self.assertTrue(d.reasons)

    def test_never_chooses_unused(self):
        for speed, nxt in itertools.product((ca.NORMAL, ca.SLOW), list(ca.ASPECTS) + [None]):
            self.assertTrue(ca.ASPECTS[ca.choose(good(speed, nxt), NOW).aspect].used)

    def test_never_436_or_437(self):
        for speed, nxt in itertools.product((ca.NORMAL, ca.SLOW), list(ca.ASPECTS) + ["437", None]):
            self.assertNotIn(ca.choose(good(speed, nxt), NOW).aspect, ("436", "437"))


class StopOnEveryFailedNeedTests(unittest.TestCase):
    """Remove, age, corrupt or contradict one input at a time: the answer must be 439."""

    BAD_READINGS = {
        "missing": ca.MISSING,
        "no time": R("x", None),
        "stale": R("x", NOW - 100),
        "future": R("x", NOW + 60),
        "nan time": R("x", float("nan")),
        "inf time": R("x", float("inf")),
    }

    def assertStop(self, inputs, why):
        d = ca.choose(inputs, NOW)
        self.assertEqual(d.aspect, "439", why)
        self.assertTrue(d.reasons, why)

    def bad(self, value):
        """Every bad version of a reading that would otherwise say ``value``."""
        out = {name: (R(value, r.at) if r.value is not None else r) for name, r in self.BAD_READINGS.items()}
        out["unknown"] = fresh(ca.UNKNOWN)
        out["wrong"] = fresh("something else")
        return out

    def test_no_route(self):
        self.assertStop(good(route_requested=False), "no route")

    def test_bad_speed(self):
        self.assertStop(good(speed="fast"), "bad speed")

    def test_empty_route(self):
        self.assertStop(good(turnouts=(), blocks=()), "empty route")
        self.assertStop(good(blocks=()), "turnouts but no blocks")

    def test_route_requested_must_be_true(self):
        for value in ("False", "no", 1, [0], None):
            self.assertStop(good(route_requested=value), f"route_requested {value!r}")

    def test_slow_speed_on_a_straight_route(self):
        self.assertStop(good(speed=ca.SLOW, wanted=ca.STRAIGHT), "slow over straight")

    def test_turnout_listed_twice(self):
        ts = (turnout("T1", ca.STRAIGHT), turnout("T1", ca.DIVERGING))
        self.assertStop(good(ca.SLOW, turnouts=ts), "T1 both ways")

    def test_bool_times_and_bad_limits(self):
        self.assertStop(good(reservation=R(ca.RESERVED, True)), "bool time")
        self.assertEqual(ca.choose(good(), True).aspect, "439")
        for limits in (ca.MaxAge(block=float("inf")), ca.MaxAge(block=-1.0), ca.MaxAge(future_tolerance=float("inf")),
                       ca.MaxAge(turnout=float("nan")), ca.MaxAge(special="0.5"), ca.MaxAge(zone_arm=float("inf")),
                       ca.MaxAge(zone_arm=ca.MAX_LIMIT + 0.1)):
            self.assertEqual(ca.choose(good(), NOW, limits).aspect, "439", limits)

    def test_value_must_be_a_plain_str(self):
        class Sneaky(str):
            def __eq__(self, other):
                return True

            def __ne__(self, other):
                return False
            __hash__ = str.__hash__
        self.assertStop(good(blocks=(block(occupancy=R(Sneaky("occupied"), NOW)),)), "str subclass")
        self.assertStop(good(blocks=(block(occupancy=R(1, NOW)),)), "int value")

    def test_turnout_inputs(self):
        for field_name, value in (("lined", ca.STRAIGHT), ("foul", ca.CLEAR), ("lock", ca.LOCKED)):
            for name, reading in self.bad(value).items():
                self.assertStop(good(turnouts=(turnout(**{field_name: reading}),)), f"{field_name} {name}")

    def test_turnout_lined_other_way(self):
        self.assertStop(good(turnouts=(turnout(lined=fresh(ca.DIVERGING)),)), "lined the other way")
        self.assertStop(good(turnouts=(turnout(foul=fresh(ca.FOULED)),)), "fouled")

    def test_turnout_bad_wanted(self):
        self.assertStop(good(turnouts=(turnout(wanted="sideways", lined=fresh("sideways")),)), "bad wanted")

    def test_normal_speed_on_diverging_route(self):
        self.assertStop(good(speed=ca.NORMAL, wanted=ca.DIVERGING), "normal over diverging")

    def test_block_inputs(self):
        for field_name, value in (("occupancy", ca.CLEAR), ("district", ca.LIVE)):
            for name, reading in self.bad(value).items():
                self.assertStop(good(blocks=(block(**{field_name: reading}),)), f"{field_name} {name}")
        self.assertStop(good(blocks=(block(occupancy=fresh(ca.OCCUPIED)),)), "occupied")

    def test_one_bad_block_of_many(self):
        blocks = (block("a"), block("b", occupancy=fresh(ca.UNKNOWN)), block("c"))
        self.assertStop(good(blocks=blocks), "one unknown block")

    def test_one_bad_turnout_of_many(self):
        ts = (turnout("T1"), turnout("T2", lock=R(ca.LOCKED, NOW - 50)))
        self.assertStop(good(turnouts=ts), "one stale lock")

    def test_reservation_and_conflicts(self):
        for name, reading in self.bad(ca.RESERVED).items():
            self.assertStop(good(reservation=reading), f"reservation {name}")
        for name, reading in self.bad(ca.NONE).items():
            self.assertStop(good(conflicts=reading), f"conflicts {name}")

    def test_bad_clock(self):
        for now in (float("nan"), float("inf")):
            self.assertEqual(ca.choose(good(), now).aspect, "439")

    def test_438_needs_every_proceed_need(self):
        ok = good(ca.SLOW, "439", special_438=fresh(ca.AUTHORISED))
        self.assertEqual(ca.choose(ok, NOW).aspect, "438")
        self.assertStop(replace(ok, blocks=(block(occupancy=fresh(ca.OCCUPIED)),)), "438 into occupied")
        self.assertStop(replace(ok, turnouts=(turnout(wanted=ca.DIVERGING, foul=fresh(ca.UNKNOWN)),)), "438 IR unknown")

    def test_438_replaces_only_slow_aspects(self):
        for nxt in ("405", "431", "439"):
            self.assertNotEqual(ca.choose(good(ca.NORMAL, nxt, special_438=fresh(ca.AUTHORISED)), NOW).aspect, "438")
        self.assertEqual(ca.choose(good(ca.SLOW, "405", special_438=fresh(ca.AUTHORISED)), NOW).aspect, "438")
        self.assertEqual(ca.choose(good(ca.SLOW, "431", special_438=fresh(ca.AUTHORISED)), NOW).aspect, "434")

    def test_438_only_when_fresh_and_authorised(self):
        for reading in (ca.MISSING, R(ca.AUTHORISED, NOW - 100), fresh("maybe"), R(ca.AUTHORISED, NOW + 60)):
            self.assertEqual(ca.choose(good(ca.SLOW, "439", special_438=reading), NOW).aspect, "435")

    def test_age_limits_are_inclusive_and_exact(self):
        limits = ca.MaxAge()
        at_limit = good(blocks=(block(occupancy=R(ca.CLEAR, NOW - limits.block)),))
        self.assertEqual(ca.choose(at_limit, NOW).aspect, "405")
        past_limit = good(blocks=(block(occupancy=R(ca.CLEAR, NOW - limits.block - 0.01)),))
        self.assertEqual(ca.choose(past_limit, NOW).aspect, "439")

    def test_choose_all(self):
        out = ca.choose_all({"T1F": good(), "T2M": replace(good(), signal="T2M", route_requested=False)}, NOW)
        self.assertEqual(out["T1F"].aspect, "405")
        self.assertEqual(out["T2M"].aspect, "439")


class CodeTests(unittest.TestCase):
    def test_codes_fit_dcc_ex(self):
        self.assertEqual(ca.CODES[0], "439")
        self.assertTrue(all(0 <= c <= ca.MAX_CODE for c in ca.CODES))
        self.assertEqual(len(ca.CODES), 30)

    def test_every_non_dv_aspect_has_one_code(self):
        for rule, aspect in ca.ASPECTS.items():
            if aspect.dv:
                self.assertEqual(ca.code_of(rule), 0, rule)
            else:
                self.assertEqual(ca.rule_of(ca.code_of(rule)), rule)
        self.assertEqual(len(set(ca.CODES.values())), len(ca.CODES))

    def test_codes_in_rule_order(self):
        self.assertEqual(ca.CODES[1], "405")
        self.assertEqual(ca.CODES[29], "438")

    def test_unknown_codes_are_stop(self):
        for code in (30, 31, 32, 255, -1, None, "405", 1.0, True, False):
            self.assertEqual(ca.rule_of(code), "439", code)
        self.assertEqual(ca.code_of("999"), 0)


class GoldenTableTests(unittest.TestCase):
    """The lamp table and the DCC code table, pinned. A change here is a change to docs/cror-signals.md
    1.3 and 4.2, and to the controller firmware, made on purpose."""

    # rule: (three-head lamps, DV plate, used by KITT); docs/cror-signals.md 1.3, checked against the
    # CROR version of January 28, 2025 (D-614). 438 is R/R/fR (its three-head form, bottom lamp flashing).
    LAMPS = {
        "405": ("G/R/R", False, True), "406": ("Y/fG/R", False, False), "407": ("Y/G/R", False, False),
        "408": ("Y/Y/R", True, False), "409": ("Y/Y/R", False, True), "410": ("Y/R/fR", False, False),
        "411": ("Y/R/R", False, True), "412": ("fY/fG/R", False, False), "413": ("fY/G/R", False, False),
        "414": ("fY/Y/R", False, False), "414A": ("fY/Y/R", True, False), "415": ("fY/R/R", False, False),
        "416": ("R/fG/R", False, False), "417": ("R/fG/fG", False, False), "418": ("R/fG/G", False, False),
        "419": ("R/fG/fY", False, False), "419A": ("R/fG/fY", True, False), "420": ("R/fY/fR", False, False),
        "421": ("R/fY/R", False, False), "422": ("R/G/R", False, False), "423": ("R/G/fG", False, False),
        "424": ("R/G/G", False, False), "425": ("R/G/fY", False, False), "425A": ("R/G/fY", True, False),
        "426": ("R/Y/fR", False, False), "427": ("R/Y/R", False, False), "428": ("R/R/G", True, False),
        "429": ("R/R/fY", True, False), "430": ("R/R/Y", True, False), "431": ("R/R/G", False, True),
        "432": ("R/fY/fG", False, False), "432A": ("R/fY/fG", True, False), "433": ("R/fY/G", False, False),
        "433A": ("R/fY/G", True, False), "434": ("R/fY/fY", False, True), "434A": ("R/fY/fY", True, False),
        "435": ("R/R/fY", False, True), "436": ("R/R/Y", False, False), "438": ("R/R/fR", False, True),
        "439": ("R/R/R", False, True),
    }
    CODES = {0: "439", 1: "405", 2: "406", 3: "407", 4: "409", 5: "410", 6: "411", 7: "412", 8: "413",
             9: "414", 10: "415", 11: "416", 12: "417", 13: "418", 14: "419", 15: "420", 16: "421",
             17: "422", 18: "423", 19: "424", 20: "425", 21: "426", 22: "427", 23: "431", 24: "432",
             25: "433", 26: "434", 27: "435", 28: "436", 29: "438"}

    NAMES = {
        "405": "Clear", "406": "Clear to Limited", "407": "Clear to Medium", "408": "Clear to Diverging",
        "409": "Clear to Slow", "410": "Clear to Restricting", "411": "Clear to Stop",
        "412": "Advance Clear to Limited", "413": "Advance Clear to Medium", "414": "Advance Clear to Slow",
        "414A": "Advance Clear to Diverging", "415": "Advance Clear to Stop", "416": "Limited to Clear",
        "417": "Limited to Limited", "418": "Limited to Medium", "419": "Limited to Slow",
        "419A": "Limited to Diverging", "420": "Limited to Restricting", "421": "Limited to Stop",
        "422": "Medium to Clear", "423": "Medium to Limited", "424": "Medium to Medium", "425": "Medium to Slow",
        "425A": "Medium to Diverging", "426": "Medium to Restricting", "427": "Medium to Stop",
        "428": "Diverging to Clear", "429": "Diverging to Stop", "430": "Diverging", "431": "Slow to Clear",
        "432": "Slow to Limited", "432A": "Diverging to Limited", "433": "Slow to Medium",
        "433A": "Diverging to Medium", "434": "Slow to Slow", "434A": "Diverging to Diverging",
        "435": "Slow to Stop", "436": "Restricting", "438": "Take or Leave Siding or Other Track", "439": "Stop",
    }

    def test_lamp_table(self):
        got = {r: (a.lamps, a.dv, a.used) for r, a in ca.ASPECTS.items()}
        self.assertEqual(got, self.LAMPS)

    def test_names(self):
        self.assertEqual({r: a.name for r, a in ca.ASPECTS.items()}, self.NAMES)

    def test_438_lamps(self):
        self.assertEqual(ca.ASPECTS["438"].lamps, "R/R/fR")

    def test_code_table(self):
        self.assertEqual(ca.CODES, self.CODES)
        self.assertEqual(ca.RULE_CODES, {r: c for c, r in self.CODES.items()})


ORDINARY = {
    "F": ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.DIVERGING, ca.SLOW)]),
    "M": ca.node_config("M", [(ca.STRAIGHT, ca.NORMAL)]),
    "S": ca.node_config("S", [(ca.DIVERGING, ca.SLOW)]),
}
BEER_S = ca.node_config("S", [(ca.DIVERGING, ca.SLOW)], si_438=True)
BEER_F = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.DIVERGING, ca.SLOW)], si_438=True)


class NodeTests(unittest.TestCase):
    """The controller only ever lowers an aspect to 439 (docs/cror-signals.md 4.3)."""

    def shows(self, config, rule="405", position=None, **changes):
        if position is None:
            position = ca.STRAIGHT if ca.speed_of(rule) == ca.NORMAL else ca.DIVERGING
        args = dict(code=fresh(ca.code_of(rule)), district=fresh(ca.LIVE), ir=fresh(ca.CLEAR),
                    points=fresh(position))
        args.update(changes)
        return ca.node_shows(config, now=NOW, **args)

    def test_passes_a_good_aspect(self):
        cases = ((ORDINARY["F"], ("405", "409", "411", "431", "434", "435")),
                 (ORDINARY["M"], ("405", "409", "411")),
                 (ORDINARY["S"], ("431", "434", "435")),
                 (BEER_S, ("438",)), (BEER_F, ("438",)))
        for config, rules in cases:
            for rule in rules:
                self.assertEqual(self.shows(config, rule).aspect, rule, (config.kind, rule))

    def test_stop_code_is_stop_with_a_reason(self):
        d = self.shows(ORDINARY["F"], "439")
        self.assertEqual(d.aspect, "439")
        self.assertTrue(d.reasons)

    def test_speed_must_fit_the_location(self):
        # A normal aspect at a siding-leg signal, a Slow aspect at a main-leg signal: refused.
        for rule in ("405", "409", "411"):
            self.assertEqual(self.shows(ORDINARY["S"], rule, ca.DIVERGING).aspect, "439", rule)
        for rule in ("431", "434", "435"):
            self.assertEqual(self.shows(ORDINARY["M"], rule, ca.STRAIGHT).aspect, "439", rule)

    def test_points_must_fit_the_speed(self):
        self.assertEqual(self.shows(ORDINARY["F"], "405", ca.DIVERGING).aspect, "439")
        self.assertEqual(self.shows(ORDINARY["F"], "435", ca.STRAIGHT).aspect, "439")
        self.assertEqual(self.shows(ORDINARY["M"], "405", ca.DIVERGING).aspect, "439")
        self.assertEqual(self.shows(ORDINARY["S"], "431", ca.STRAIGHT).aspect, "439")

    def test_back_to_back_slow_route_straight_at_own_points(self):
        # A facing signal whose route is straight at its own turnout, then diverging at a turnout joined
        # straight to it: Slow over straight points is allowed only where the layout has such a route.
        throat = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.STRAIGHT, ca.SLOW), (ca.DIVERGING, ca.SLOW)])
        self.assertEqual(self.shows(throat, "435", ca.STRAIGHT).aspect, "435")
        self.assertEqual(self.shows(ORDINARY["F"], "435", ca.STRAIGHT).aspect, "439")

    def test_438_needs_proven_fitting_points(self):
        for points in (fresh(ca.MOVING), fresh(ca.UNKNOWN), fresh(ca.FAULT), fresh(ca.STRAIGHT),
                       R(ca.DIVERGING, NOW - 100), ca.MISSING):
            d = self.shows(BEER_S, "438", points=points)
            self.assertEqual(d.aspect, "439", points)
        self.assertEqual(self.shows(BEER_F, "438", ca.STRAIGHT).aspect, "439")
        throat = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.STRAIGHT, ca.SLOW), (ca.DIVERGING, ca.SLOW)],
                                si_438=True)
        self.assertEqual(self.shows(throat, "438", ca.STRAIGHT).aspect, "439")
        self.assertEqual(self.shows(throat, "438", ca.DIVERGING).aspect, "438")

    def test_subclasses_and_later_pairs_refused(self):
        class Tup(tuple):
            def __contains__(self, item):
                return True

        class Pair(tuple):
            def __eq__(self, other):
                return True
            __hash__ = tuple.__hash__

        class S(str):
            pass

        bad = (ca.NodeConfig("S", Tup((("slow", "diverging"),))),
               ca.NodeConfig("S", (Pair(("slow", "diverging")),)),
               ca.NodeConfig("S", ((S("slow"), "diverging"),)),
               ca.NodeConfig("S", (("slow", "diverging"), ("slow", "straight"))),
               ca.NodeConfig("M", (("normal", "straight"), ("slow", "diverging"))))
        for config in bad:
            self.assertTrue(ca.config_problems(config), config)
            for rule, points in (("405", ca.STRAIGHT), ("431", ca.STRAIGHT), ("431", ca.DIVERGING)):
                self.assertEqual(self.shows(config, rule, points).aspect, "439", (config, rule))
        for kind, pairs in (("S", [(ca.DIVERGING, ca.SLOW), (ca.STRAIGHT, ca.SLOW)]),
                            ("M", [(ca.STRAIGHT, ca.NORMAL), (ca.DIVERGING, ca.SLOW)])):
            with self.assertRaises(ValueError):
                ca.node_config(kind, pairs)

    def test_438_only_with_a_special_instruction(self):
        for config in ORDINARY.values():
            position = ca.STRAIGHT if config.kind == "M" else ca.DIVERGING
            self.assertEqual(self.shows(config, "438", position).aspect, "439", config.kind)
        self.assertEqual(self.shows(BEER_S, "438").aspect, "438")

    def test_every_bad_input_is_stop(self):
        bad = (ca.MISSING, R("x", NOW - 100), R("x", NOW + 60), R("x", None), R("x", float("nan")))
        for field_name, value in (("district", ca.LIVE), ("ir", ca.CLEAR), ("points", ca.STRAIGHT)):
            for reading in bad + (fresh(ca.UNKNOWN), fresh(ca.FOULED), fresh(ca.MOVING), fresh(ca.FAULT)):
                if reading.value == "x":
                    reading = R(value, reading.at)
                d = self.shows(ORDINARY["F"], "405", **{field_name: reading})
                self.assertEqual(d.aspect, "439", (field_name, reading))
                self.assertTrue(d.reasons)
        for reading in (ca.MISSING, R(1, NOW - 100), R(1, NOW + 60), fresh(30), fresh(31), fresh("1"),
                        fresh(None), fresh(True)):
            self.assertEqual(self.shows(ORDINARY["F"], "405", code=reading).aspect, "439", reading)

    def test_never_shows_an_unused_aspect(self):
        every = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.STRAIGHT, ca.SLOW),
                                     (ca.DIVERGING, ca.SLOW)], si_438=True)
        for rule, aspect in ca.ASPECTS.items():
            if aspect.used or aspect.dv:
                continue
            for position in (ca.STRAIGHT, ca.DIVERGING):
                self.assertEqual(self.shows(every, rule, position).aspect, "439", (rule, position))

    def test_bad_configuration(self):
        for config in (None, "F", ca.NodeConfig("X", ()), ca.NodeConfig("F", [("normal", "straight")]),
                       ca.NodeConfig("X", (("normal", "straight"),)),
                       ca.NodeConfig("F", (("normal", "moving"),)), ca.NodeConfig("F", (("normal", "fault"),)),
                       ca.NodeConfig("F", (("normal", "unknown"),)), ca.NodeConfig("F", (("normal", None),)),
                       ca.NodeConfig("F", (("normal", "diverging"),)),
                       ca.NodeConfig("S", (("slow", "straight"),)), ca.NodeConfig("M", (("slow", "diverging"),)),
                       ca.NodeConfig("F", (("normal", "straight"),), si_438="yes"),
                       ca.NodeConfig("F", ("normal",))):
            for points in (ca.STRAIGHT, ca.DIVERGING, ca.MOVING, ca.FAULT, ca.UNKNOWN):
                d = ca.node_shows(config, fresh(1), fresh(ca.LIVE), fresh(ca.CLEAR), fresh(points), NOW)
                self.assertEqual(d.aspect, "439", (config, points))
                self.assertTrue(d.reasons)
        for kind, pairs in (("F", [(ca.DIVERGING, ca.NORMAL)]), ("S", [(ca.STRAIGHT, ca.NORMAL)]),
                            ("S", [(ca.DIVERGING, ca.NORMAL)]), ("M", [(ca.DIVERGING, ca.SLOW)]),
                            ("S", [(ca.STRAIGHT, ca.SLOW)])):
            with self.assertRaises(ValueError, msg=(kind, pairs)):
                ca.node_config(kind, pairs)
        with self.assertRaises(ValueError):
            ca.node_config("X", [])
        with self.assertRaises(ValueError):
            ca.node_config("F", [("sideways", ca.NORMAL)])
        with self.assertRaises(ValueError):
            ca.node_config("F", [], si_438="yes")

    def test_more_config_gaps(self):
        class MyConfig(ca.NodeConfig):
            pass

        bad = (MyConfig("S", (("slow", "diverging"),)),
               ca.NodeConfig("S", (("slow", "straight"), ("slow", "diverging"))),     # bad pair first
               ca.NodeConfig("S", (("slow",), ("slow", "diverging"))),                # short pair
               ca.NodeConfig("S", (("slow", "diverging", "x"),)))                     # long pair
        for config in bad:
            d = self.shows(config, "431", ca.DIVERGING)
            self.assertEqual(d.aspect, "439", config)
            self.assertTrue(d.reasons)
        with self.assertRaises(ValueError):
            ca.node_config("S", [(ca.DIVERGING, ca.SLOW)], si_438=1)
        d = ca.node_shows(ORDINARY["F"], (1, NOW), fresh(ca.LIVE), fresh(ca.CLEAR), fresh(ca.STRAIGHT), NOW)
        self.assertEqual(d.aspect, "439")

    def test_zone_position_at_the_node(self):
        entrance = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.DIVERGING, ca.SLOW)], si_438=True,
                                  zone_position=ca.DIVERGING)
        for rule in ("431", "434", "435"):
            self.assertEqual(self.shows(entrance, rule, ca.DIVERGING).aspect, "439", rule)
        self.assertEqual(self.shows(entrance, "438", ca.DIVERGING).aspect, "438")
        self.assertEqual(self.shows(entrance, "405", ca.STRAIGHT).aspect, "405")
        with self.assertRaises(ValueError):
            ca.node_config("F", [(ca.DIVERGING, ca.SLOW)], zone_position="sideways")
        no_si = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.DIVERGING, ca.SLOW)], zone_position=ca.DIVERGING)
        for rule in ("431", "434", "435"):
            self.assertEqual(self.shows(no_si, rule, ca.DIVERGING).aspect, "439", rule)
        for kind, pairs, zone in (("F", [(ca.STRAIGHT, ca.NORMAL), (ca.DIVERGING, ca.SLOW)], ca.STRAIGHT),
                                  ("F", [(ca.STRAIGHT, ca.NORMAL)], ca.DIVERGING),
                                  ("S", [(ca.DIVERGING, ca.SLOW)], ca.DIVERGING),
                                  ("M", [(ca.STRAIGHT, ca.NORMAL)], ca.DIVERGING),
                                  ("F", [(ca.DIVERGING, ca.SLOW)], "")):
            with self.assertRaises(ValueError, msg=(kind, zone)):
                ca.node_config(kind, pairs, zone_position=zone)
        bad = ca.NodeConfig("S", (("slow", "diverging"),), False, ca.DIVERGING)
        self.assertEqual(self.shows(bad, "431", ca.DIVERGING).aspect, "439")
        # 438 into the zone still needs every other node check
        window = ca.NodeWindow()
        for changes in (dict(ir=fresh(ca.FOULED)), dict(ir=R(ca.CLEAR, NOW - window.sensors - 0.01)),
                        dict(district=fresh("dead")), dict(district=R(ca.LIVE, NOW - window.district - 0.01)),
                        dict(points=fresh(ca.STRAIGHT))):
            d = self.shows(entrance, "438", **changes)
            self.assertEqual(d.aspect, "439", changes)
            self.assertTrue(d.reasons, changes)
        self.assertEqual(self.shows(no_si, "438", ca.DIVERGING).aspect, "439")
        # a Slow route that is straight at the own turnout fits the points, and 438 is still refused there
        throat = ca.node_config("F", [(ca.STRAIGHT, ca.NORMAL), (ca.STRAIGHT, ca.SLOW), (ca.DIVERGING, ca.SLOW)],
                                si_438=True, zone_position=ca.DIVERGING)
        self.assertEqual(self.shows(throat, "438", ca.DIVERGING).aspect, "438")
        self.assertEqual(self.shows(throat, "438", ca.STRAIGHT).aspect, "439")

    def test_malformed_zone_configuration(self):
        class S(str):
            pass

        for config in (ca.NodeConfig("F", None, False, ca.DIVERGING),
                       ca.NodeConfig("F", (("slow",),), False, ca.DIVERGING),
                       ca.NodeConfig("F", ((1, 2),), False, ca.DIVERGING),
                       ca.NodeConfig("F", (("slow", "diverging"),), True, S(ca.DIVERGING))):
            self.assertTrue(ca.config_problems(config), config)
            for rule in ("431", "438"):
                self.assertEqual(self.shows(config, rule, ca.DIVERGING).aspect, "439", (config, rule))

    def test_bad_windows(self):
        for w in (ca.NodeWindow(sensors=float("inf")), ca.NodeWindow(aspect=-1.0), ca.NodeWindow(district=True),
                  ca.NodeWindow(aspect=1e9), ca.NodeWindow(sensors=ca.MAX_LIMIT + 0.1)):
            d = ca.node_shows(ORDINARY["F"], fresh(1), fresh(ca.LIVE), fresh(ca.CLEAR), fresh(ca.STRAIGHT), NOW, w)
            self.assertEqual(d.aspect, "439", w)

    def test_bad_clock(self):
        self.assertEqual(self.shows(ORDINARY["F"], "405").aspect, "405")
        d = ca.node_shows(ORDINARY["F"], fresh(1), fresh(ca.LIVE), fresh(ca.CLEAR), fresh(ca.STRAIGHT),
                          float("nan"))
        self.assertEqual(d.aspect, "439")

    def test_window_edges(self):
        w = ca.NodeWindow()
        f = ORDINARY["F"]
        self.assertEqual(self.shows(f, code=R(1, NOW - w.aspect)).aspect, "405")
        self.assertEqual(self.shows(f, code=R(1, NOW - w.aspect - 0.01)).aspect, "439")
        self.assertEqual(self.shows(f, code=R(1, NOW + 0.01)).aspect, "439")
        for field_name, value, limit in (("district", ca.LIVE, w.district), ("ir", ca.CLEAR, w.sensors),
                                         ("points", ca.STRAIGHT, w.sensors)):
            at = self.shows(f, **{field_name: R(value, NOW - limit)})
            past = self.shows(f, **{field_name: R(value, NOW - limit - 0.01)})
            self.assertEqual((at.aspect, past.aspect), ("405", "439"), field_name)


class MoreChooseTests(unittest.TestCase):
    def test_district_age_edge(self):
        limit = ca.MaxAge().district
        self.assertEqual(ca.choose(good(blocks=(block(district=R(ca.LIVE, NOW - limit)),)), NOW).aspect, "405")
        self.assertEqual(ca.choose(good(blocks=(block(district=R(ca.LIVE, NOW - limit - 0.01)),)), NOW).aspect,
                         "439")

    def test_default_windows_pinned(self):
        # docs/cror-signals.md 3.4 and 4.4: a change here is a change to the doc, made on purpose.
        self.assertEqual(ca.MaxAge(), ca.MaxAge(turnout=2.5, block=2.0, district=1.0, reservation=2.5,
                                                next_signal=2.5, special=2.5, zone_arm=2.5, future_tolerance=0.5))
        self.assertEqual(ca.NodeWindow(), ca.NodeWindow(aspect=2.5, district=1.0, sensors=0.5))

    def test_subclassed_inputs_refused(self):
        class Hollow(tuple):
            def __iter__(self):
                return iter(())

            def __len__(self):
                return 1

        bad_t = Hollow((turnout(lined=fresh(ca.DIVERGING), foul=fresh(ca.FOULED), lock=fresh("free")),))
        bad_b = Hollow((block(occupancy=fresh(ca.OCCUPIED), district=fresh("dead")),))
        for inputs in (replace(good(), turnouts=bad_t), replace(good(), blocks=bad_b)):
            d = ca.choose(inputs, NOW)
            self.assertEqual(d.aspect, "439")
            self.assertTrue(d.reasons)

        class MySignalInputs(ca.SignalInputs):
            pass

        class MyMaxAge(ca.MaxAge):
            pass

        self.assertEqual(ca.choose(MySignalInputs(**good().__dict__), NOW).aspect, "439")
        self.assertEqual(ca.choose(good(), NOW, MyMaxAge()).aspect, "439")
        self.assertEqual(ca.choose(good(), NOW, ca.MaxAge(future_tolerance="0.5")).aspect, "439")

        class S(str):
            pass

        self.assertEqual(ca.choose(good(speed=S(ca.NORMAL)), NOW).aspect, "439")
        self.assertEqual(ca.choose(good(turnouts=(turnout(wanted=S(ca.STRAIGHT)),)), NOW).aspect, "439")

    def test_field_ages_at_their_own_limits(self):
        limits = ca.MaxAge()
        cases = (("lined", ca.STRAIGHT, limits.turnout), ("foul", ca.CLEAR, limits.turnout),
                 ("lock", ca.LOCKED, limits.turnout))
        for field_name, value, limit in cases:
            at = ca.choose(good(turnouts=(turnout(**{field_name: R(value, NOW - limit)}),)), NOW)
            past = ca.choose(good(turnouts=(turnout(**{field_name: R(value, NOW - limit - 0.01)}),)), NOW)
            self.assertEqual((at.aspect, past.aspect), ("405", "439"), field_name)
        for field_name, value, limit in (("reservation", ca.RESERVED, limits.reservation),
                                         ("conflicts", ca.NONE, limits.reservation),
                                         ("next_set", "405", limits.next_signal),
                                         ("next_reported", "405", limits.next_signal)):
            at = ca.choose(good(**{field_name: R(value, NOW - limit)}), NOW)
            past = ca.choose(good(**{field_name: R(value, NOW - limit - 0.01)}), NOW)
            self.assertNotEqual(at.aspect, "439", field_name)
            self.assertNotEqual(past.aspect, at.aspect, field_name)
        auth = lambda age: good(ca.SLOW, "439", special_438=R(ca.AUTHORISED, NOW - age))
        self.assertEqual(ca.choose(auth(limits.special), NOW).aspect, "438")
        self.assertEqual(ca.choose(auth(limits.special + 0.01), NOW).aspect, "435")

    def test_later_elements_checked(self):
        fouled = (turnout("T7", ca.DIVERGING), turnout("T8", ca.DIVERGING, foul=fresh(ca.FOULED)))
        unlined = (turnout("T7", ca.DIVERGING), turnout("T8", ca.DIVERGING, lined=fresh(ca.STRAIGHT)))
        for ts, word in ((fouled, "T8: IR"), (unlined, "T8: not lined")):
            d = ca.choose(good(ca.SLOW, turnouts=ts), NOW)
            self.assertEqual(d.aspect, "439")
            self.assertTrue(any(r.startswith(word) for r in d.reasons), d.reasons)
        blocks = (block("a"), block("b", district=fresh("dead")))
        d = ca.choose(good(blocks=blocks), NOW)
        self.assertTrue(any(r.startswith("b: district") for r in d.reasons), d.reasons)
        # mirror cases: the first of two elements at fault, and a stale reading on the second
        old = NOW - ca.MaxAge().turnout - 0.01
        for ts, word in (((turnout("T7", ca.DIVERGING, foul=fresh(ca.FOULED)), turnout("T8", ca.DIVERGING)), "T7: IR"),
                         ((turnout("T7", ca.DIVERGING, lined=fresh(ca.STRAIGHT)), turnout("T8", ca.DIVERGING)),
                          "T7: not lined"),
                         ((turnout("T7", ca.DIVERGING, lock=fresh("free")), turnout("T8", ca.DIVERGING)),
                          "T7: route lock"),
                         ((turnout("T7", ca.DIVERGING), turnout("T8", ca.DIVERGING, foul=R(ca.CLEAR, old))),
                          "T8: IR"),
                         ((turnout("T7", ca.DIVERGING), turnout("T8", ca.DIVERGING, lined=R(ca.DIVERGING, old))),
                          "T8: not lined"),
                         ((turnout("T7", ca.DIVERGING), turnout("T8", ca.DIVERGING, lock=R(ca.LOCKED, old))),
                          "T8: route lock")):
            d = ca.choose(good(ca.SLOW, turnouts=ts), NOW)
            self.assertEqual(d.aspect, "439")
            self.assertTrue(any(r.startswith(word) for r in d.reasons), (word, d.reasons))
        stale = NOW - ca.MaxAge().district - 0.01
        late = NOW - ca.MaxAge().block - 0.01
        for blocks, word in (((block("a", district=fresh("dead")), block("b")), "a: district"),
                             ((block("a"), block("b", district=R(ca.LIVE, stale))), "b: district"),
                             ((block("a", occupancy=fresh(ca.OCCUPIED)), block("b")), "a: occupied"),
                             ((block("a"), block("b", occupancy=R(ca.CLEAR, late))), "b: unknown or stale")):
            d = ca.choose(good(blocks=blocks), NOW)
            self.assertEqual(d.aspect, "439")
            self.assertTrue(any(r.startswith(word) for r in d.reasons), (word, d.reasons))

    def test_wanted_type_checked_itself(self):
        class S(str):
            pass

        d = ca.choose(good(turnouts=(turnout(wanted=S(ca.STRAIGHT), lined=fresh(ca.STRAIGHT)),)), NOW)
        self.assertEqual(d.aspect, "439")
        self.assertTrue(any("wanted position" in r for r in d.reasons), d.reasons)

    def test_438_own_turnout_first(self):
        # own diverging, a later one straight: 438 still offered; names that do not sort in route order
        ts = (turnout("T9", ca.DIVERGING), turnout("T2", ca.STRAIGHT))
        self.assertEqual(ca.choose(good(ca.SLOW, "439", turnouts=ts, special_438=fresh(ca.AUTHORISED)), NOW).aspect,
                         "438")
        ts = (turnout("T9", ca.STRAIGHT), turnout("T2", ca.DIVERGING))
        self.assertEqual(ca.choose(good(ca.SLOW, "439", turnouts=ts, special_438=fresh(ca.AUTHORISED)), NOW).aspect,
                         "435")

    def zone(self, nxt="439", authorised=True, **changes):
        """A route into a beer zone with every need met, the zone arm's (3.2 row 11) included."""
        base = good(ca.SLOW, nxt, zone_entrance=True, through_zone_arm=True, zone_arm=fresh(ca.PROVEN),
                    special_438=fresh(ca.AUTHORISED) if authorised else ca.MISSING)
        return replace(base, **changes)

    def test_zone_entrance_only_439_or_438(self):
        # on a zone route 438 replaces any Slow aspect, 434 included (D-649)
        for nxt in ("405", "431", "434", "435", "439"):
            self.assertEqual(ca.choose(self.zone(nxt), NOW).aspect, "438", nxt)
            d = ca.choose(self.zone(nxt, authorised=False), NOW)
            self.assertEqual(d.aspect, "439", nxt)
            self.assertTrue(d.reasons)
        straight = self.zone(speed=ca.NORMAL, turnouts=(turnout("T1"),))
        self.assertEqual(ca.choose(straight, NOW).aspect, "439")
        for value in (None, 0, 0.0, 1, "", "yes", "True"):
            for through in (False, True):
                zone = self.zone(zone_entrance=value, through_zone_arm=through)
                self.assertEqual(ca.choose(zone, NOW).aspect, "439", (value, through))
        # straight at the signal's own turnout, diverging at a second one: no 438, so 439
        ts = (turnout("T7", ca.STRAIGHT), turnout("T8", ca.DIVERGING))
        self.assertEqual(ca.choose(self.zone(turnouts=ts), NOW).aspect, "439")

    def test_zone_entrance_needs_every_proceed_need(self):
        def own(**changes):
            return dict(turnouts=(turnout("T1", ca.DIVERGING, **changes),))

        cases = ((dict(route_requested=False), "no route requested"),
                 (own(lined=fresh(ca.STRAIGHT)), "T1: not lined"),
                 (own(foul=fresh(ca.FOULED)), "T1: IR"),
                 (own(lock=fresh("free")), "T1: route lock"),
                 (dict(blocks=(block("a", occupancy=fresh(ca.OCCUPIED)),)), "a: occupied"),
                 (dict(blocks=(block("a", district=fresh("dead")),)), "a: district"),
                 (dict(reservation=fresh("other")), "route not reserved"),
                 (dict(conflicts=fresh("T2M")), "a conflicting signal"),
                 (dict(speed=ca.NORMAL), "route speed"),
                 (dict(special_438=R(ca.AUTHORISED, NOW - 2.6)), "a route into a beer zone"))
        for changes, word in cases:
            d = ca.choose(self.zone(**changes), NOW)
            self.assertEqual(d.aspect, "439", word)
            self.assertTrue(any(r.startswith(word) for r in d.reasons), (word, d.reasons))

    def test_zone_arm_must_be_proven(self):
        # need 11 (docs/cror-signals.md 3.2 row 11), into the zone (either flag) and out of it
        unproven = (ca.MISSING, R(ca.PROVEN, NOW - 2.6), R(ca.PROVEN, NOW + 0.6), R(ca.PROVEN, None),
                    R(True, NOW), fresh(ca.UNKNOWN), fresh("up"), fresh("down"))
        for entrance, through in ((True, True), (True, False), (False, True)):
            for authorised in (True, False):
                route = self.zone(authorised=authorised, zone_entrance=entrance, through_zone_arm=through)
                for reading in unproven:
                    d = ca.choose(replace(route, zone_arm=reading), NOW)
                    self.assertEqual(d.aspect, "439", (entrance, through, authorised, reading))
                    self.assertTrue(any(r.startswith("zone arm") for r in d.reasons), d.reasons)
        self.assertEqual(ca.choose(self.zone(zone_arm=R(ca.PROVEN, NOW - 2.5)), NOW).aspect, "438")
        self.assertEqual(ca.choose(self.zone(zone_arm=R(ca.PROVEN, NOW + 0.4)), NOW).aspect, "438")

    def test_zone_exit_with_the_arm_proven(self):
        for nxt, want in (("405", "431"), ("431", "434"), ("439", "435")):
            leaving = self.zone(nxt, authorised=False, zone_entrance=False)
            self.assertEqual(ca.choose(leaving, NOW).aspect, want, nxt)
        self.assertEqual(ca.choose(self.zone(zone_entrance=False), NOW).aspect, "438")
        # necessary, never sufficient
        occupied = self.zone(zone_entrance=False, blocks=(block(occupancy=fresh(ca.OCCUPIED)),))
        self.assertEqual(ca.choose(occupied, NOW).aspect, "439")

    def test_through_zone_arm_must_be_true_or_false(self):
        for value in (None, 0, 0.0, 1, "", "yes", "True"):
            for entrance, authorised in itertools.product((True, False), (True, False)):
                route = self.zone(authorised=authorised, zone_entrance=entrance, through_zone_arm=value)
                self.assertEqual(ca.choose(route, NOW).aspect, "439", (value, entrance, authorised))

    def test_zone_arm_on_every_kind_of_route(self):
        # need 11 with each next signal, on a normal-speed route, over two turnouts, and with the proof left out
        for nxt in ("405", "431", "439"):
            for entrance, through in ((True, True), (True, False), (False, True)):
                for authorised in (True, False):
                    route = self.zone(nxt, authorised=authorised, zone_entrance=entrance, through_zone_arm=through,
                                      zone_arm=ca.MISSING)
                    self.assertEqual(ca.choose(route, NOW).aspect, "439", (nxt, entrance, through, authorised))
        straight = good(through_zone_arm=True)
        self.assertEqual(ca.choose(straight, NOW).aspect, "439")
        self.assertEqual(ca.choose(replace(straight, zone_arm=fresh(ca.PROVEN)), NOW).aspect, "405")
        two = (turnout("T7", ca.DIVERGING), turnout("T8", ca.STRAIGHT))
        self.assertEqual(ca.choose(self.zone(turnouts=two, zone_arm=ca.MISSING), NOW).aspect, "439")
        self.assertEqual(ca.SignalInputs("x").zone_arm, ca.MISSING)
        self.assertEqual(ca.PROVEN, "proven")
        # the zone arm has its own age limit
        self.assertEqual(ca.choose(self.zone(zone_arm=R(ca.PROVEN, NOW - 1.5)), NOW, ca.MaxAge(zone_arm=1.0)).aspect,
                         "439")
        self.assertEqual(ca.choose(self.zone(zone_arm=R(ca.PROVEN, NOW - 4.0)), NOW, ca.MaxAge(zone_arm=5.0)).aspect,
                         "438")

    def test_zone_exit_needs_every_proceed_need(self):
        def own(**changes):
            return dict(turnouts=(turnout("T1", ca.DIVERGING, **changes),))

        cases = ((dict(route_requested=False), "no route requested"),
                 (own(lined=fresh(ca.STRAIGHT)), "T1: not lined"),
                 (own(foul=fresh(ca.FOULED)), "T1: IR"),
                 (own(lock=fresh("free")), "T1: route lock"),
                 (dict(blocks=(block("a", occupancy=fresh(ca.OCCUPIED)),)), "a: occupied"),
                 (dict(blocks=(block("a", district=fresh("dead")),)), "a: district"),
                 (dict(reservation=fresh("other")), "route not reserved"),
                 (dict(conflicts=fresh("T2M")), "a conflicting signal"),
                 (dict(speed=ca.NORMAL), "route speed"))
        for changes, word in cases:
            for authorised in (True, False):
                d = ca.choose(self.zone(authorised=authorised, zone_entrance=False, **changes), NOW)
                self.assertEqual(d.aspect, "439", word)
                self.assertTrue(any(r.startswith(word) for r in d.reasons), (word, d.reasons))

    def test_438_only_off_the_own_diverging_leg(self):
        # a throat route: straight at the signal's own turnout, diverging at a second one
        ts = (turnout("T7", ca.STRAIGHT), turnout("T8", ca.DIVERGING))
        throat = good(ca.SLOW, "439", turnouts=ts, special_438=fresh(ca.AUTHORISED))
        self.assertEqual(ca.choose(throat, NOW).aspect, "435")

    def test_route_with_no_turnouts(self):
        d = ca.choose(good(turnouts=()), NOW)
        self.assertEqual(d.aspect, "439")
        self.assertIn("route has no turnouts", d.reasons)

    def test_limit_ceiling(self):
        self.assertEqual(ca.MAX_LIMIT, 10.0)
        self.assertEqual(ca.MAX_FUTURE, 1.0)
        for limits in (ca.MaxAge(block=1e9), ca.MaxAge(turnout=ca.MAX_LIMIT + 0.001),
                       ca.MaxAge(future_tolerance=ca.MAX_FUTURE + 0.001), ca.MaxAge(future_tolerance=10.0)):
            self.assertEqual(ca.choose(good(), NOW, limits).aspect, "439", limits)
        self.assertEqual(ca.choose(good(), NOW, ca.MaxAge(turnout=10.0, block=10.0)).aspect, "405")
        self.assertEqual(ca.choose(good(), NOW, ca.MaxAge(future_tolerance=1.0)).aspect, "405")
        w = ca.NodeWindow(aspect=10.0)
        d = ca.node_shows(ORDINARY["F"], R(1, NOW - 10.0), fresh(ca.LIVE), fresh(ca.CLEAR), fresh(ca.STRAIGHT), NOW, w)
        self.assertEqual(d.aspect, "405")
        w = ca.NodeWindow(aspect=10.001)
        d = ca.node_shows(ORDINARY["F"], fresh(1), fresh(ca.LIVE), fresh(ca.CLEAR), fresh(ca.STRAIGHT), NOW, w)
        self.assertEqual(d.aspect, "439")

    def test_malformed_input_gives_stop_not_an_exception(self):
        class FakeTurnout:
            turnout = "T1"
            wanted = ca.STRAIGHT

        class FakeBlock:
            block = "north_main"

        for inputs in (None, "T1F", replace(good(), blocks="ab"), replace(good(), turnouts=(None,)),
                       replace(good(), turnouts=(ca.TurnoutInput(["T1"], ca.STRAIGHT),)),
                       replace(good(), blocks=[block()]), replace(good(), turnouts=(FakeTurnout(),)),
                       replace(good(), blocks=(FakeBlock(),))):
            d = ca.choose(inputs, NOW)
            self.assertEqual(d.aspect, "439", inputs)
            self.assertTrue(d.reasons, inputs)
        self.assertEqual(ca.choose(good(), NOW, max_age=None).aspect, "439")
        self.assertEqual(ca.choose(good(), NOW, max_age=object()).aspect, "439")
        self.assertEqual(ca.lamps([]), ca.ASPECTS["439"].heads)
        self.assertEqual(ca.code_of([]), 0)
        for bad in (None, 1, "x", []):
            with self.assertRaises(TypeError):
                ca.choose_all(bad, NOW)


class PurityTests(unittest.TestCase):
    """No command path (docs/cror-signals.md 4.1): only these imports, and no I/O names."""

    ALLOWED = {"__future__", "math", "dataclasses", "typing"}
    BANNED = {"open", "__import__", "exec", "eval", "compile", "importlib", "SerialTransport", "send_command",
              "print", "input", "sys", "modules", "__builtins__", "builtins", "__globals__", "globals", "vars",
              "breakpoint"}

    def test_imports_and_names(self):
        import ast
        import pathlib
        tree = ast.parse(pathlib.Path(ca.__file__).read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name for a in node.names)
            elif isinstance(node, ast.ImportFrom):
                imported.add(node.module or "")
            elif isinstance(node, ast.Name):
                self.assertNotIn(node.id, self.BANNED, node.id)
            elif isinstance(node, ast.Attribute):
                self.assertNotIn(node.attr, self.BANNED, node.attr)
        self.assertLessEqual(imported, self.ALLOWED)


if __name__ == "__main__":
    unittest.main()
