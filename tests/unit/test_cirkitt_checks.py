"""Tests for Cirkitt Designer's first step: wire tables (cirkitt_wire.py), the electrical facts in
the wiring file (link_system.py) and the gauge and load checks (cirkitt_checks.py).
Text only, no GTK window, no hardware."""

import ast
import contextlib
import copy
import io
import json
import tomllib
import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls
from tests.unit import test_link_debug as tld
from tests.unit import test_link_monitor as tlm

# Copper resistance per gauge, mOhm/m, as printed in the Wikipedia AWG table (read 2026-12-11):
# an independent check on the formula in cirkitt_wire.
PUBLISHED_MOHM_PER_M = {10: 3.277, 12: 5.211, 14: 8.286, 16: 13.17, 18: 20.95, 20: 33.31, 22: 52.96,
                        24: 84.22, 26: 133.9, 28: 212.9, 30: 338.6}


def device(ident, kind="controller", y=100, **extra):
    raw = {"id": ident, "title": ident.upper(), "kind": kind, "status": "known", "x": 20, "y": y}
    raw.update(extra)
    return raw


def link(src, dst, kind="power", **extra):
    raw = {"from": src, "to": dst, "kind": kind, "name": f"{src}-{dst}", "label": f"{src} to {dst}", "status": "known"}
    raw.update(extra)
    return raw


def bench(**changes) -> dict:
    """A small test bench: mains -> 12 V 3 A supply -> CSB1 -> track, plus a lamp on the Mega."""
    data = {
        "schema_version": 1, "title": "bench", "width": 400, "height": 900,
        "devices": [device("mains", "power", 60), device("psu", "power", 140, supply_v=12.0, supply_a=3.0),
                    device("csb1", y=220, draw_a=0.2), device("track", "track", 300, draw_a=1.5),
                    device("mega", y=380), device("lamp", "output", 460)],
        "links": [link("mains", "psu", net="ac"),
                  link("psu", "csb1", net="dc", awg=18, length_m=1.0),
                  link("csb1", "track", net="dcc", awg=22, length_m=3.0, trip_a=5.0),
                  link("mega", "lamp", "logic", volts=5.0, resistor_ohm=220.0, pin_limit_a=0.020)],
    }
    for key, value in changes.items():
        data[key] = value
    return data


def results(data: dict):
    report = cc.run_checks(ls.parse_system(data), "bench")
    return {(r.subject.split(" ", 1)[0] if r.subject[:1] in "PL" else r.subject, r.check): r
            for r in report.results}, report


class WireTableTests(unittest.TestCase):
    def test_diameter_follows_the_awg_definition(self) -> None:
        self.assertAlmostEqual(cw.diameter_mm(36), 0.127, places=6)
        self.assertAlmostEqual(cw.diameter_mm(0), 8.252, places=2)
        self.assertAlmostEqual(cw.diameter_mm(22), 0.644, places=3)

    def test_resistance_matches_the_published_table(self) -> None:
        for awg, mohm in PUBLISHED_MOHM_PER_M.items():
            self.assertAlmostEqual(cw.ohm_per_m(awg) * 1000 / mohm, 1.0, delta=0.005, msg=f"{awg} AWG")

    def test_resistance_rises_with_temperature(self) -> None:
        self.assertGreater(cw.ohm_per_m(22, 60.0), cw.ohm_per_m(22))

    def test_ampacity_and_bundle_derating(self) -> None:
        self.assertEqual(cw.ampacity(22), (5.0, 7.0))      # chassis table, confined / free air (vaden p.3)
        low, high = cw.ampacity(22, bundle=3)
        self.assertAlmostEqual(low, 5.0 * 0.89)
        self.assertAlmostEqual(high, 7.0 * 0.89)
        self.assertEqual(cw.derating(12), 0.76)
        self.assertEqual(cw.GAUGES, tuple(sorted(PUBLISHED_MOHM_PER_M)))

    def test_lengths_show_metres_and_feet(self) -> None:
        self.assertEqual(cw.metres_text(1.8), "1.80 m (5 ft 11 in)")
        self.assertEqual(cw.metres_text(0.15), "0.15 m (6 in)")


class ElectricalFactsTests(unittest.TestCase):
    def test_facts_are_optional_and_default_to_unknown(self) -> None:
        system = ls.parse_system(bench())
        self.assertIsNone(system.devices["mega"].elec.draw_a)
        self.assertEqual(system.links[1].elec.awg, 18)
        self.assertEqual(system.links[1].elec.net, "dc")
        self.assertIsNone(system.links[3].elec.awg)

    def test_bad_facts_are_refused(self) -> None:
        for bad in ({"awg": 23}, {"awg": True}, {"awg": 22.0}, {"length_m": 0}, {"length_m": -1.0}, {"length_m": "2 m"},
                    {"net": "mains"}, {"bundle": 0}, {"bundle": 1.5}, {"trip_a": False}):
            data = bench()
            data["links"][1].update(bad)
            with self.assertRaises(ls.SystemError_, msg=str(bad)):
                ls.parse_system(data)
        data = bench()
        data["devices"][1]["supply_a"] = -3
        with self.assertRaises(ls.SystemError_):
            ls.parse_system(data)

    def test_the_drawings_do_not_change(self) -> None:
        """The facts are for the checks; the System and Wiring drawings stay as they were."""
        plain = bench()
        for raw in plain["links"]:
            for key in list(raw):
                if key not in ("from", "to", "kind", "name", "label", "status"):
                    del raw[key]
        for raw in plain["devices"]:
            raw.pop("supply_v", None), raw.pop("supply_a", None), raw.pop("draw_a", None)
        for mode in ls.MODES:
            self.assertEqual(ls.render_svg(ls.parse_system(bench()), mode),
                             ls.render_svg(ls.parse_system(plain), mode))


class DescribeNumbersTests(unittest.TestCase):
    def test_cached_numbers_match_a_fresh_count_for_each_system(self) -> None:
        def fresh(system: ls.System, link: ls.Link) -> str:
            return {id(l): n for mode in ls.LINK_KINDS for n, l in ls.wire_numbers(system, mode)}.get(id(link), "")

        first = ls.parse_system(bench())
        data = bench()
        data["links"] = data["links"][1:]
        second = ls.parse_system(data)
        for system in (first, second, first, second):
            for link in system.links:
                self.assertTrue(cc.describe(system, link).startswith(fresh(system, link)))
        self.assertNotEqual(cc.describe(first, first.links[1]).split(" ")[0],
                            cc.describe(second, second.links[0]).split(" ")[0])


class CheckTests(unittest.TestCase):
    def test_bench(self) -> None:
        got, report = results(bench())
        # psu -> csb1 carries the CSB1's own 0.2 A plus the track's 1.5 A.
        self.assertEqual(got["P2", "wire current"].verdict, cc.OK)
        self.assertIn("1.70 A on 18 AWG", got["P2", "wire current"].text)
        self.assertEqual(got["PSU", "supply load"].verdict, cc.OK)
        self.assertIn("57%", got["PSU", "supply load"].text)
        # 5 A over 3 m of 22 AWG, out and back: 0.318 ohm, 1.59 V.
        self.assertEqual(got["P3", "voltage drop at trip current"].verdict, cc.FAIL)
        self.assertIn("1.59 V", got["P3", "voltage drop at trip current"].text)
        self.assertEqual(got["P3", "short at the far end"].verdict, cc.OK)
        # A 3 A supply cannot drive a 5 A trip.
        trip = got["P3", "supply vs trip current"]
        self.assertEqual(trip.verdict, cc.WARN)
        self.assertIn("2.70 A", trip.text)
        self.assertEqual(got["P1", "mains"].verdict, cc.SKIP)
        lamp = got["L1", "resistor and LED"]
        self.assertEqual(lamp.verdict, cc.OK)
        self.assertIn("8.2 mA to 14.5 mA", lamp.text)
        self.assertIn("LED Vf not recorded", lamp.text)
        self.assertTrue(any("led_vf" in fact for fact in lamp.missing))
        self.assertEqual(report.count(cc.FAIL), 1)

    def test_gauge_limits(self) -> None:
        for amps, verdict in ((1.9, cc.OK), (3.0, cc.WARN), (4.0, cc.FAIL)):   # 24 AWG: 2.1 / 3.5 A
            data = bench()
            data["links"][1].update(awg=24, current_a=amps)
            got, _ = results(data)
            self.assertEqual(got["P2", "wire current"].verdict, verdict, amps)

    def test_dc_voltage_drop(self) -> None:
        data = bench()
        data["links"][1].update(awg=22, length_m=1.0, current_a=1.0)   # 0.106 V of 12 V: 0.9%
        got, _ = results(data)
        self.assertEqual(got["P2", "voltage drop"].verdict, cc.OK)
        data["links"][1].update(length_m=5.0)                              # 0.53 V: 4.4%
        got, _ = results(data)
        self.assertEqual(got["P2", "voltage drop"].verdict, cc.WARN)

    def test_short_that_may_not_trip(self) -> None:
        data = bench()
        data["links"][2].update(awg=30, length_m=6.0)   # 4.06 ohm loop: 12 V gives about 3 A, under 5 A
        got, _ = results(data)
        self.assertEqual(got["P3", "short at the far end"].verdict, cc.FAIL)

    def test_short_over_the_whole_feeder_path(self) -> None:
        # S58, cirkitt.md finding 1: a feeder hung off a DCC bus is judged over the path from the booster.
        # Each link alone: 26 AWG, 4 m one way, 1.071 ohm loop, 11.2 A from 12 V, OK against 2 x 5 A.
        # Through both: 2.142 ohm, 5.6 A, under 2 x 5 A: WARN. The feeder records no trip_a of its own.
        data = bench()
        data["links"][2].update(awg=26, length_m=4.0)
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=26, length_m=4.0))
        got, _ = results(data)
        self.assertEqual(got["P3", "short at the far end"].verdict, cc.OK)
        self.assertIn("11.20 A through the wire alone", got["P3", "short at the far end"].text)
        far = got["P4", "short at the far end"]
        self.assertEqual(far.verdict, cc.WARN)
        self.assertIn("5.60 A through the 2 links from the booster output", far.text)
        self.assertIn("the most resistance is in P3", far.text)                  # review M3
        self.assertNotIn("((", far.text)
        self.assertIn("5.00 A trip", far.text)                               # the booster's trip, inherited
        drop = got["P4", "voltage drop at trip current"]                     # 5 A x 2.142 ohm = 10.71 V
        self.assertEqual(drop.verdict, cc.FAIL)
        self.assertIn("10.71 V", drop.text)

    def test_a_missing_fact_up_the_chain_is_named(self) -> None:
        data = bench()
        data["links"][2].pop("awg")
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.3))
        got, _ = results(data)
        far = got["P4", "short at the far end"]
        self.assertEqual(far.verdict, cc.CANNOT)
        self.assertTrue(any(fact.startswith("P3 ") and "wire gauge" in fact for fact in far.missing))

    def test_an_untagged_link_up_the_chain_is_never_read_as_the_booster(self) -> None:
        # Review C1 (#242): csb1 -> track with no net, then a DCC feeder with its own trip. The untagged
        # link used to end the chain, so the short read OK at 377 A through 0.3 m; it is CANNOT CHECK now.
        data = bench()
        data["links"][2].pop("net")
        data["links"][2].update(awg=26, length_m=4.0)
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.3, trip_a=5.0))
        got, _ = results(data)
        for check in ("short at the far end", "voltage drop at trip current"):
            row = got["P4", check]
            self.assertEqual(row.verdict, cc.CANNOT, check)
            self.assertTrue(any(fact.startswith("P3 ") and "net (dc or dcc)" in fact for fact in row.missing), check)
        net = got["P3", "net"]
        self.assertEqual(net.verdict, cc.CANNOT)
        self.assertEqual(net.missing, ["P3 CSB1 -> TRACK (csb1-track): net (dc or dcc)"])

    def _two_boosters(self, second_trip=3.0, middle_trip=None):
        """csb1 -> track (26 AWG, 4 m, trip 5 A) and boost -> track (22 AWG, 0.3 m), then track -> hub
        -> bd20, the last two with no trip of their own unless middle_trip is given."""
        data = bench()
        data["links"][2].update(awg=26, length_m=4.0)
        data["devices"] += [device("boost", "power", 600), device("hub", "power", 620), device("bd20", "sensor", 640)]
        extra = {} if second_trip is None else {"trip_a": second_trip}
        data["links"].append(link("boost", "track", net="dcc", awg=22, length_m=0.3, **extra))
        hub = {"trip_a": middle_trip} if middle_trip is not None else {}
        data["links"].append(link("track", "hub", net="dcc", awg=22, length_m=0.3, **hub))
        data["links"].append(link("hub", "bd20", net="dcc", awg=22, length_m=0.3))
        return data

    def test_two_booster_outputs_into_one_node_is_a_fault(self) -> None:
        # Round 5, T3: two booster outputs feeding one node is a wiring fault, named, not graded on one trip.
        data = self._two_boosters()
        system = ls.parse_system(data)
        far = system.links[-1]
        self.assertEqual(len(cc.dcc_chains(system, far)), 2)
        self.assertEqual(cc.dcc_trip(system, far), 5.0)                    # the function still reports the highest
        got, _ = results(data)
        for check in ("short at the far end", "voltage drop at trip current", "wire at trip current"):
            row = got["P6", check]
            self.assertEqual(row.verdict, cc.FAIL, check)
            self.assertIn("TRACK and HUB, joined by DCC links, are fed by more than one booster output", row.text)
            # Round 7: an output is named by its link (the link name is free text, not an identity).
            self.assertIn("CSB1 -> TRACK (csb1-track)", row.text)
            self.assertIn("BOOST -> TRACK (boost-track)", row.text)
            self.assertEqual(row.text.count("more than one booster output"), 1, check)   # once, where they meet

    def test_the_nearest_trip_up_the_chain_applies(self) -> None:
        system = ls.parse_system(self._two_boosters(middle_trip=2.0))
        self.assertEqual(cc.dcc_trip(system, system.links[-1]), 2.0)     # hub's 2 A, not the boosters'

    def test_a_chain_with_no_trip_is_not_checked(self) -> None:
        # Review M1: one source records no trip, so the trip is not known (and two sources are a fault, T3).
        system = ls.parse_system(self._two_boosters(second_trip=None))
        self.assertIsNone(cc.dcc_trip(system, system.links[-1]))
        got, _ = results(self._two_boosters(second_trip=None))
        self.assertEqual(got["P6", "wire at trip current"].verdict, cc.FAIL)

    def test_a_length_missing_up_the_chain_is_named(self) -> None:
        data = bench()
        data["links"][2].update(awg=22)
        data["links"][2].pop("length_m")
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.3))
        got, _ = results(data)
        for check in ("short at the far end", "voltage drop at trip current"):
            row = got["P4", check]
            self.assertEqual(row.verdict, cc.CANNOT, check)
            self.assertTrue(any(fact.startswith("P3 ") and "length" in fact for fact in row.missing), check)

    def test_a_loop_of_dcc_links_is_not_a_booster_path(self) -> None:
        # Review M2: a path cut where a loop closes does not start at a booster.
        data = bench()
        data["devices"] += [device("bd20", "sensor", 540, dcc_source=False)]
        data["links"] += [link("track", "bd20", net="dcc", awg=22, length_m=0.3),
                          link("bd20", "track", net="dcc", awg=22, length_m=0.3)]
        got, _ = results(data)
        row = got["P4", "short at the far end"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any("loop" in fact for fact in row.missing))

    def test_wire_at_trip_current(self) -> None:
        # S58, cirkitt.md finding 2: the booster trip is the only overcurrent protection on track power.
        # 5 A trip, no bundle recorded: 24 AWG 2.1 / 3.5 A FAIL, 22 AWG 5.0 / 7.0 A OK at the limit;
        # UNVERIFIED rows keep the 94% pair derating (S3): 20 AWG 4.70 / 10.34 A WARN, 18 AWG 9.40 A OK.
        for awg, verdict in ((28, cc.FAIL), (24, cc.FAIL), (22, cc.OK), (20, cc.WARN), (18, cc.OK)):
            data = bench()
            data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
            data["links"].append(link("track", "bd20", net="dcc", awg=awg, length_m=0.2))
            got, _ = results(data)
            self.assertEqual(got["P4", "wire at trip current"].verdict, verdict, awg)
        self.assertIn("only overcurrent protection", got["P4", "wire at trip current"].text)

    def test_a_recorded_bundle_derates_the_trip_check(self) -> None:
        data = bench()
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.2, bundle=3))
        got, _ = results(data)
        row = got["P4", "wire at trip current"]                          # 5.0 x 0.89 = 4.45 A < 5 A
        self.assertEqual(row.verdict, cc.WARN)
        self.assertIn("derated for 3 wires run together", row.text)

    def test_fuse_on_a_single_link_by_rating_basis(self) -> None:
        # Review R3 (#242 round 2): no false FAIL on one DC link for NEC and chassis gauges.
        for awg, fuse in ((14, 15.0), (22, 5.0)):
            data = bench()
            data["links"][1].update(awg=awg, fuse_a=fuse, current_a=1.7)
            got, _ = results(data)
            self.assertEqual(got["P2", "fuse"].verdict, cc.OK, awg)
        # Round 3, S3 (D-001): an UNVERIFIED rating keeps the 94% pair derating, so these read FAIL.
        for awg, fuse in ((18, 10.0), (20, 5.0)):
            data = bench()
            data["links"][1].update(awg=awg, fuse_a=fuse, current_a=1.7)
            got, _ = results(data)
            self.assertEqual(got["P2", "fuse"].verdict, cc.FAIL, awg)
            self.assertIn("240.4(D)" if awg == 18 else "UNVERIFIED", got["P2", "fuse"].text, awg)   # 18 AWG: 7 A ceiling first

    def test_a_missing_trip_names_the_booster_output(self) -> None:
        # Review R1: a chain with no trip names its booster output link, not the feeder under test.
        data = bench()
        data["links"][2].pop("trip_a")
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.3))
        got, _ = results(data)
        for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
            row = got["P4", check]
            self.assertEqual(row.verdict, cc.CANNOT, check)
            trip_facts = [f for f in row.missing if "trip_a" in f]
            self.assertEqual(len(trip_facts), 1, check)
            self.assertTrue(trip_facts[0].startswith("P3 CSB1 -> TRACK"), (check, trip_facts))

    def test_an_untagged_link_reads_no_dc_rows(self) -> None:
        # Review R2: an untagged power link's own current and drop rows are not done.
        data = bench()
        data["links"][2].pop("net")                                         # 22 AWG, 3 m
        got, _ = results(data)
        for check in ("wire current", "voltage drop", "net"):
            row = got["P3", check]
            self.assertEqual(row.verdict, cc.CANNOT, check)
            self.assertEqual(row.text, cc.NO_NET_TEXT, check)
            self.assertTrue(any("net (dc or dcc)" in fact for fact in row.missing), check)

    def test_fuse_above_the_nec_small_conductor_ceiling(self) -> None:
        # Round 4, N2: NEC 240.4(D) limits the fuse on small conductors.
        for awg, fuse in ((18, 9.0), (16, 11.0), (14, 16.0)):
            data = bench()
            data["links"][1].update(awg=awg, fuse_a=fuse, current_a=1.7)
            got, _ = results(data)
            self.assertEqual(got["P2", "fuse"].verdict, cc.FAIL, awg)
            self.assertIn("240.4(D)", got["P2", "fuse"].text, awg)

    def test_nec_rows_use_nec_adjustment_factors(self) -> None:
        # Round 4, N3: 14 AWG with 10 wires together is 50% (7.5 A); 3 wires is not derated.
        self.assertEqual(cw.ampacity(14, bundle=3), (15.0, 20.0))
        self.assertEqual(cw.ampacity(14, bundle=6), (12.0, 16.0))
        self.assertEqual(cw.ampacity(14, bundle=9), (15.0 * 0.70, 20.0 * 0.70))
        data = bench()
        data["links"][1].update(awg=14, bundle=10, current_a=10.0)
        got, _ = results(data)
        self.assertNotEqual(got["P2", "wire current"].verdict, cc.OK)
        self.assertIn("derated to 50% for 10 wires run together (NEC)", got["P2", "wire current"].text)

    def _untagged_into_the_middle(self, other_trip):
        """csb1 -> x (DCC, trip 5 A), b2 -> x with no net (trip other_trip or none), x -> track (DCC 22 AWG)."""
        data = bench()
        data["devices"] += [device("x", "power", 600), device("b2", "power", 620)]
        data["links"][2]["to"] = "x"
        extra = {} if other_trip is None else {"trip_a": other_trip}
        data["links"].append(link("b2", "x", awg=22, length_m=0.3, **extra))
        data["links"].append(link("x", "track", net="dcc", awg=22, length_m=0.3))
        return data

    def test_an_untagged_link_into_the_middle_of_a_chain(self) -> None:
        # Round 4, N1: the trip-based rows are CANNOT, naming the untagged link's net, with or without its trip.
        for other in (8.0, None):
            got, _ = results(self._untagged_into_the_middle(other))
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P5", check]
                self.assertEqual(row.verdict, cc.FAIL if "drop" in check else cc.CANNOT, (other, check))
                nets = [f for f in row.missing if f.startswith("P4 ") and "net (dc or dcc)" in f]
                self.assertEqual(len(nets), 1, (other, check, row.missing))   # named once, not twice

    def test_trip_above_the_nec_ceiling_fails(self) -> None:
        # Round 5, T1: 18 AWG behind an 8 A trip is above NEC 240.4(D)'s 7 A.
        data = bench()
        data["links"][2]["trip_a"] = 8.0
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=18, length_m=0.2))
        got, _ = results(data)
        row = got["P4", "wire at trip current"]
        self.assertEqual(row.verdict, cc.FAIL)
        self.assertIn("240.4(D)", row.text)

    def test_another_net_into_the_middle_of_a_chain_is_a_fault(self) -> None:
        # Round 5, T2: csb1 -> x (DCC, trip 5), b2 -> x tagged dc, x -> track (DCC 22 AWG).
        data = bench()
        data["devices"] += [device("x", "power", 600), device("b2", "power", 620, supply_v=15.0, supply_a=10.0)]
        data["links"][2]["to"] = "x"
        data["links"].append(link("b2", "x", net="dc", awg=22, length_m=0.3))
        data["links"].append(link("x", "track", net="dcc", awg=22, length_m=0.3))
        got, _ = results(data)
        for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
            row = got["P5", check]
            self.assertEqual(row.verdict, cc.FAIL, check)
            self.assertIn("P4 B2 -> X", row.text, check)
            self.assertIn("track power and another net are joined", row.text, check)

    def test_two_boosters_onto_the_last_node(self) -> None:
        # Round 6, U1: csb1 -> track (trip 5) and b2 -> track (trip 8), nothing below: both links FAIL.
        data = bench()
        data["devices"].append(device("b2", "power", 600, supply_v=15.0, supply_a=10.0))
        data["links"].append(link("b2", "track", net="dcc", awg=22, length_m=0.3, trip_a=8.0))
        got, _ = results(data)
        for ref in ("P3", "P4"):
            row = got[ref, "wire at trip current"]
            self.assertEqual(row.verdict, cc.FAIL, ref)
            self.assertIn("TRACK is fed by more than one booster output", row.text)

    def test_another_net_into_the_far_node(self) -> None:
        # Round 6, U2: csb1 -> hub (DCC), b2 -> hub tagged dc, nothing below hub: the DCC link FAILs.
        data = bench()
        data["devices"] += [device("hub", "power", 600), device("b2", "power", 620, supply_v=15.0, supply_a=10.0)]
        data["links"][2]["to"] = "hub"
        data["links"].append(link("b2", "hub", net="dc", awg=22, length_m=0.3))
        got, _ = results(data)
        row = got["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.FAIL)
        self.assertIn("track power and another net are joined", row.text)

    def _bus_from(self, second_name, outputs=("OUT_1", "OUT_1")):
        """csb1 feeds bus_a and bus_b (the second link named second_name, the two links recorded on the
        given output terminals, None for not recorded); both feed blk."""
        data = bench()
        data["devices"] += [device("bus_a", "power", 600), device("bus_b", "power", 620), device("blk", "power", 640)]
        data["links"][2].update(to="bus_a", name="track A")
        data["links"].append(link("csb1", "bus_b", net="dcc", awg=22, length_m=0.3, trip_a=5.0, name=second_name))
        for raw, out in zip((data["links"][2], data["links"][-1]), outputs):
            if out:
                raw["output"] = out
        data["links"] += [link("bus_a", "blk", net="dcc", awg=22, length_m=0.3),
                          link("bus_b", "blk", net="dcc", awg=22, length_m=0.3)]
        return data

    def test_one_output_feeding_a_bus_from_both_ends_is_graded(self) -> None:
        # Round 6, U3: two feeders from the same output count once; no fault.
        got, _ = results(self._bus_from("track A"))
        self.assertNotEqual(got["P5", "wire at trip current"].verdict, cc.FAIL)
        self.assertNotIn("Wiring fault", got["P5", "wire at trip current"].text)

    def test_main_joined_to_prog_still_fails(self) -> None:
        got, _ = results(self._bus_from("track B", ("OUT_1", "OUT_2")))
        row = got["P5", "wire at trip current"]
        self.assertEqual(row.verdict, cc.FAIL)
        self.assertIn("BUS_A, BUS_B and BLK, joined by DCC links, are fed by more than one booster output", row.text)

    def test_feeders_with_different_names_from_one_recorded_output_are_graded(self) -> None:
        # Round 7, V6: descriptive link names on two feeders from OUT_1 do not make two outputs.
        got, _ = results(self._bus_from("track A far end"))
        self.assertNotIn("Wiring fault", got["P5", "wire at trip current"].text)

    def test_feeders_with_no_recorded_output_count_as_two_outputs(self) -> None:
        # Round 7, V1: with no output terminal recorded, each booster output link is its own output.
        for outputs in ((None, None), ("OUT_1", None)):
            got, _ = results(self._bus_from("track A", outputs))
            row = got["P5", "wire at trip current"]
            self.assertEqual(row.verdict, cc.FAIL, outputs)
            self.assertIn("BUS_A, BUS_B and BLK, joined by DCC links, are fed by more than one booster output",
                          row.text)

    def test_one_recorded_output_with_two_trips_is_two_outputs(self) -> None:
        # Round 7, V1: links with different trip_a are never one output, whatever the record says.
        data = self._bus_from("track A")
        data["links"][4]["trip_a"] = 0.25           # csb1 -> bus_b
        got, _ = results(data)
        self.assertEqual(got["P5", "wire at trip current"].verdict, cc.FAIL)

    def _main_and_prog(self, straight):
        """CSB1 MAIN (trip 5) and PROG (trip 0.25), both links named '?', joined at blk or onto track."""
        data = bench()
        data["links"][2]["name"] = "?"
        if straight:
            data["links"].append(link("csb1", "track", net="dcc", awg=22, length_m=1.0, trip_a=0.25, name="?"))
            return data, ("P3", "P4")
        data["devices"] += [device("prog", "track", 600), device("blk", "track", 620)]
        data["links"] += [link("csb1", "prog", net="dcc", awg=22, length_m=1.0, trip_a=0.25, name="?"),
                          link("track", "blk", net="dcc", awg=22, length_m=0.3),
                          link("prog", "blk", net="dcc", awg=22, length_m=0.3)]
        return data, ("P5", "P6")

    def test_main_and_prog_with_equal_names_fail_when_joined(self) -> None:
        # Round 7, V1: MAIN and PROG both named '?', joined at a block or wired straight onto one node.
        for straight in (False, True):
            data, refs = self._main_and_prog(straight)
            got, _ = results(data)
            for ref in refs:
                for check in ("wire at trip current", "short at the far end"):
                    row = got[ref, check]
                    self.assertEqual(row.verdict, cc.FAIL, (straight, ref, check))
                    self.assertIn("more than one booster output", row.text)
            # The same, per wire, on the last link into the joined node.
            system = ls.parse_system(data)
            row = cc.dcc_fault_result(system, system.links[-1], "W1", "wire at trip current")
            self.assertEqual(row.verdict, cc.FAIL, straight)

    def test_equal_names_on_separate_tracks_are_not_a_fault(self) -> None:
        data = bench()
        data["devices"].append(device("prog", "track", 600))
        data["links"][2]["name"] = "?"
        data["links"].append(link("csb1", "prog", net="dcc", awg=22, length_m=1.0, trip_a=0.25, name="?"))
        got, _ = results(data)
        for ref in ("P3", "P4"):
            self.assertNotIn("Wiring fault", got[ref, "wire at trip current"].text, ref)

    def test_an_untagged_link_into_the_far_node_names_its_net(self) -> None:
        # Round 7, V2: b2 -> track with no net; csb1 -> track cannot be graded until that net is known.
        data = bench()
        data["devices"].append(device("b2", "power", 600, supply_v=15.0, supply_a=10.0))
        data["links"].append(link("b2", "track", awg=22, length_m=0.3))
        got, _ = results(data)
        for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
            row = got["P3", check]
            self.assertEqual(row.verdict, cc.FAIL if "drop" in check else cc.CANNOT, check)
            self.assertTrue(any(f.startswith("P4 ") and "net (dc or dcc)" in f for f in row.missing), check)

    def test_an_ac_link_into_a_dcc_fed_node_is_a_fault(self) -> None:
        # Round 7, V3: an AC transformer onto the track, and onto a DCC-fed power hub.
        for node, kind in (("track", None), ("hub", "power")):
            data = bench()
            data["devices"].append(device("xfmr", "power", 600, supply_v=16.0, supply_a=5.0))
            if kind:
                data["devices"].append(device(node, kind, 620))
                data["links"][2]["to"] = node
            data["links"].append(link("xfmr", node, net="ac", awg=22, length_m=0.3))
            got, _ = results(data)
            row = got["P3", "wire at trip current"]
            self.assertEqual(row.verdict, cc.FAIL, node)
            self.assertIn("(ac) feeds", row.text)
            self.assertEqual(got["P4", "net"].verdict, cc.FAIL, node)

    def test_a_dc_or_logic_link_onto_a_track_node_is_a_fault(self) -> None:
        # Round 7, V4: a track section has no separate supply terminal, so this is not a split-node CANNOT.
        for net in ("dc", "logic"):
            data = bench()
            data["devices"].append(device("b2", "power", 600, supply_v=15.0, supply_a=10.0))
            data["links"].append(link("b2", "track", net=net, awg=22, length_m=0.3))
            got, _ = results(data)
            row = got["P3", "wire at trip current"]
            self.assertEqual(row.verdict, cc.FAIL, net)
            self.assertIn("track power and another net are joined", row.text)
            self.assertEqual(got["P4", "net"].verdict, cc.FAIL, net)

    def test_a_dc_link_out_of_a_dcc_fed_node_is_a_fault(self) -> None:
        # Round 7, V5: hub fed by DCC, hub -> load tagged dc: both the DCC link and the dc link FAIL.
        data = bench()
        data["devices"] += [device("hub", "power", 600), device("load", "output", 620, draw_a=0.1)]
        data["links"][2]["to"] = "hub"
        data["links"].append(link("hub", "load", net="dc", awg=22, length_m=0.3))
        got, _ = results(data)
        row = got["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.FAIL)
        self.assertIn("P4 HUB -> LOAD (hub-load) (dc) is taken from HUB", row.text)
        self.assertEqual(got["P4", "net"].verdict, cc.FAIL)
        # Round 8: its drop is not graded against the 12 V supply above the DCC link.
        self.assertEqual(got["P4", "voltage drop"].verdict, cc.CANNOT)

    def test_a_dcc_fed_supply_feeding_a_dc_load_asks_to_be_modelled(self) -> None:
        # Round 8: a rectifier or regulator (supply_v recorded) fed from the track, feeding a dc load.
        data = bench()
        data["devices"] += [device("rect", "power", 600, supply_v=12.0, supply_a=1.0),
                            device("load", "output", 620, draw_a=0.1)]
        data["links"][2]["to"] = "rect"
        data["links"].append(link("rect", "load", net="dc", awg=22, length_m=0.3))
        got, _ = results(data)
        row = got["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any("model its supply terminal as its own node" in f for f in row.missing))
        self.assertEqual(got["P4", "net"].verdict, cc.CANNOT)

    def test_an_untagged_link_out_of_a_dcc_fed_node_names_its_net(self) -> None:
        # Round 8, Y2: csb1 -> track, then track -> load with no net: the DCC link cannot be graded.
        data = bench()
        data["devices"].append(device("load", "output", 600, draw_a=0.1))
        data["links"].append(link("track", "load", awg=22, length_m=0.3))
        got, _ = results(data)
        for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
            row = got["P3", check]
            self.assertEqual(row.verdict, cc.FAIL if "drop" in check else cc.CANNOT, check)
            self.assertTrue(any(f.startswith("P4 ") and "net (dc or dcc)" in f for f in row.missing), check)

    def test_boosters_meeting_below_a_link_fail_it(self) -> None:
        # Round 8, Y3: csb1 -> x -> y <- b2: current between the outputs flows through csb1 -> x too.
        data = bench()
        data["devices"] += [device("x", "track", 600), device("y", "track", 620),
                            device("b2", "power", 640, supply_v=15.0, supply_a=10.0)]
        data["links"][2]["to"] = "x"
        data["links"] += [link("x", "y", net="dcc", awg=22, length_m=0.5),
                          link("b2", "y", net="dcc", awg=22, length_m=0.3, trip_a=8.0)]
        got, _ = results(data)
        for ref in ("P3", "P4", "P5"):
            for check in ("wire at trip current", "short at the far end"):
                row = got[ref, check]
                self.assertEqual(row.verdict, cc.FAIL, (ref, check))
                self.assertIn("X and Y, joined by DCC links, are fed by more than one booster output", row.text)

    def test_a_detector_with_a_dc_supply_is_not_a_fault(self) -> None:
        # Round 6, U4: a block detector (not a power source) with a DCC feed and a DC supply on one node.
        data = bench()
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"] += [link("track", "bd20", net="dcc", awg=22, length_m=0.3),
                          link("psu", "bd20", net="dc", awg=22, length_m=0.3)]
        got, _ = results(data)
        row = got["P4", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any("model its supply terminal as its own node" in f for f in row.missing))
        self.assertEqual(got["P5", "net"].verdict, cc.CANNOT)        # the dc link itself, round 7

    def _x_y(self, reverse, *extra_devices):
        """csb1 -> x, then x and y joined by a DCC link recorded x -> y, or y -> x when reverse."""
        data = bench()
        data["devices"] += [device("x", "track", 600), device("y", "track", 620)] + list(extra_devices)
        data["links"][2]["to"] = "x"
        data["links"].append(link("y", "x", net="dcc", awg=22, length_m=0.5) if reverse
                             else link("x", "y", net="dcc", awg=22, length_m=0.5))
        return data

    def test_another_net_below_the_link_fails_it_either_way_round(self) -> None:
        # Round 9, AA1: a dc supply into y, or a dc load out of y, below csb1 -> x, links recorded both ways.
        for reverse in (False, True):
            for extra, new in ((device("psu2", "power", 640, supply_v=12.0, supply_a=2.0),
                                link("psu2", "y", net="dc", awg=22, length_m=0.3)),
                               (device("load", "output", 640, draw_a=0.1),
                                link("y", "load", net="dc", awg=22, length_m=0.3))):
                data = self._x_y(reverse, extra)
                data["links"].append(new)
                got, _ = results(data)
                for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                    row = got["P3", check]
                    self.assertEqual(row.verdict, cc.FAIL, (reverse, new["to"], check))
                    self.assertIn("track power and another net are joined", row.text)

    def test_an_untagged_link_below_the_link_names_its_net_either_way_round(self) -> None:
        # Round 9, AA1: an untagged link into or out of y, below csb1 -> x.
        for reverse in (False, True):
            for into in (True, False):
                data = self._x_y(reverse, device("other", "output", 640, draw_a=0.1))
                data["links"].append(link("other", "y", awg=22, length_m=0.3) if into
                                     else link("y", "other", awg=22, length_m=0.3))
                got, _ = results(data)
                row = got["P3", "wire at trip current"]
                self.assertEqual(row.verdict, cc.CANNOT, (reverse, into))
                self.assertTrue(any(f.startswith("P5 ") and "net (dc or dcc)" in f for f in row.missing))

    def test_two_boosters_joined_through_a_side_link_fail_either_way_round(self) -> None:
        # Round 9, AA2: csb1 -> x, x -> y, b2 -> z, and x and z joined, recorded x -> z or z -> x.
        for reverse in (False, True):
            data = self._x_y(False, device("z", "track", 640), device("b2", "power", 660, supply_v=15.0, supply_a=10.0))
            data["links"] += [link("b2", "z", net="dcc", awg=22, length_m=0.3, trip_a=8.0),
                              link("z", "x", net="dcc", awg=22, length_m=0.3) if reverse
                              else link("x", "z", net="dcc", awg=22, length_m=0.3)]
            got, _ = results(data)
            for ref in ("P3", "P4", "P5", "P6"):
                for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                    row = got[ref, check]
                    self.assertEqual(row.verdict, cc.FAIL, (reverse, ref, check))
                    self.assertIn("fed by more than one booster output", row.text)

    def test_a_dc_link_between_two_dcc_nodes_fails_its_net_row(self) -> None:
        # Round 9 minor: rect (DCC-fed, supply_v) -> track (DCC-fed) dc: the track end cannot be split.
        data = bench()
        data["devices"].append(device("rect", "power", 600, supply_v=12.0, supply_a=1.0))
        data["links"] += [link("csb1", "rect", net="dcc", awg=22, length_m=0.3, trip_a=5.0, output="OUT_1"),
                          link("rect", "track", net="dc", awg=22, length_m=0.3)]
        data["links"][2]["output"] = "OUT_1"
        got, _ = results(data)
        self.assertEqual(got["P5", "net"].verdict, cc.FAIL)

    def test_a_track_with_supply_v_is_not_a_split_supply(self) -> None:
        # Round 9 minor: a dc load out of a track that records supply_v still FAILs.
        data = bench()
        data["devices"][3]["supply_v"] = 12.0
        data["devices"].append(device("load", "output", 600, draw_a=0.1))
        data["links"].append(link("track", "load", net="dc", awg=22, length_m=0.3))
        got, _ = results(data)
        self.assertEqual(got["P3", "wire at trip current"].verdict, cc.FAIL)
        self.assertEqual(got["P4", "net"].verdict, cc.FAIL)

    def test_a_booster_with_a_reversed_link_into_it_is_still_a_booster(self) -> None:
        # Round 10, AB1: b2 -> track beside csb1 -> track, and b2's second output recorded t4 -> b2 (or right).
        # Round 11: with b2's second output recorded backwards, b2 is a booster only when recorded
        # dcc_source = true; unset, its group reads CANNOT naming dcc_source on B2.
        for kind, extra in (("power", {"supply_v": 15.0, "supply_a": 10.0}), ("controller", {})):
            for reverse in (True, False):
                if reverse:
                    data = bench()
                    data["devices"] += [device("b2", kind, 600, **extra), device("t4", "track", 620, draw_a=0.3)]
                    data["links"] += [link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                                      link("t4", "b2", net="dcc", awg=22, length_m=0.3)]
                    row = results(data)[0]["P3", "wire at trip current"]
                    self.assertEqual(row.verdict, cc.CANNOT, kind)
                    self.assertTrue(any(f.startswith("B2: dcc_source") for f in row.missing), row.missing)
                    extra = dict(extra, dcc_source=True)
                data = bench()
                data["devices"] += [device("b2", kind, 600, **extra), device("t4", "track", 620, draw_a=0.3)]
                data["links"] += [link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                                  link("t4", "b2", net="dcc", awg=22, length_m=0.3) if reverse
                                  else link("b2", "t4", net="dcc", awg=22, length_m=0.3)]
                got, _ = results(data)
                for ref in ("P3", "P4"):
                    for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                        self.assertEqual(got[ref, check].verdict, cc.FAIL, (kind, reverse, ref, check))
                if reverse:
                    row = got["P5", "wire at trip current"]
                    self.assertEqual(row.verdict, cc.CANNOT, kind)
                    self.assertTrue(any(f.startswith("P5 ") and "direction (from, to)" in f for f in row.missing))

    def test_a_reversed_link_between_a_track_and_a_device_is_not_graded(self) -> None:
        # Round 10, AB1: b2 -> t4 -> track with b2-t4 recorded t4 -> b2: b2 has no DCC out, so is not read
        # as a booster; the direction is unknown, so csb1 -> track's trip and short read CANNOT, naming it.
        data = bench()
        data["devices"] += [device("b2", "power", 600, supply_v=15.0, supply_a=10.0), device("t4", "track", 620)]
        data["links"] += [link("t4", "b2", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                          link("t4", "track", net="dcc", awg=14, length_m=0.3)]
        got, _ = results(data)
        for check in ("wire at trip current", "short at the far end"):
            row = got["P3", check]
            self.assertEqual(row.verdict, cc.CANNOT, check)
            self.assertTrue(any(f.startswith("P4 ") and "direction (from, to)" in f for f in row.missing), check)
        # Its drop already fails on the known 3 m (1.59 V at 5 A), so it stays FAIL with the fact listed.
        row = got["P3", "voltage drop at trip current"]
        self.assertEqual(row.verdict, cc.FAIL)
        self.assertTrue(any("direction (from, to)" in f for f in row.missing))

    def test_a_power_kind_csb1_with_prog_recorded_backwards_is_still_a_booster(self) -> None:
        # Round 10, AB1: csb1 of kind power, PROG recorded prog -> csb1, b2 -> track beside MAIN.
        for reverse in (True, False):
            data = bench()
            data["devices"][2] = device("csb1", "power", 220, supply_v=14.0, supply_a=5.0, dcc_source=True)
            data["links"].pop(1)
            data["devices"] += [device("b2", "power", 600, supply_v=15.0, supply_a=10.0), device("prog", "track", 620)]
            data["links"][1]["output"] = "MAIN"
            data["links"] += [link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                              link("prog", "csb1", net="dcc", awg=22, length_m=0.3, trip_a=0.5, output="PROG")
                              if reverse else
                              link("csb1", "prog", net="dcc", awg=22, length_m=0.3, trip_a=0.5, output="PROG")]
            got, _ = results(data)
            for ref in ("P2", "P3"):
                self.assertEqual(got[ref, "wire at trip current"].verdict, cc.FAIL, (reverse, ref))
            if reverse:
                # Round 11: unset, a CSB1 with a DCC link in may not be a booster: CANNOT, naming it.
                data["devices"][2] = device("csb1", "power", 220, supply_v=14.0, supply_a=5.0)
                row = results(data)[0]["P2", "wire at trip current"]
                self.assertEqual(row.verdict, cc.CANNOT)
                self.assertTrue(any(f.startswith("CSB1: dcc_source") for f in row.missing), row.missing)

    def test_prog_recorded_backwards_is_named_on_main(self) -> None:
        # Round 10: MAIN alone, PROG recorded prog -> csb1: MAIN's trip rows ask for PROG's direction.
        data = bench()
        data["devices"].append(device("prog", "track", 600))
        data["links"].append(link("prog", "csb1", net="dcc", awg=22, length_m=0.3, trip_a=0.5))
        got, _ = results(data)
        row = got["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any(f.startswith("P4 ") and "direction (from, to)" in f for f in row.missing))

    def test_a_chain_that_does_not_start_at_a_booster_is_not_graded(self) -> None:
        # Round 10, AB2: csb1 -> hub (20 m), hub -> t2 (1 m, own trip): right way round the 21 m path is
        # graded (drop FAIL); recorded t2 -> hub, t2 -> hub's own rows read CANNOT, naming it.
        for reverse in (False, True):
            data = bench()
            data["devices"] += [device("hub", "power", 600, dcc_source=False), device("t2", "track", 620, draw_a=0.5)]
            data["links"][2] = link("csb1", "hub", net="dcc", awg=22, length_m=20.0, trip_a=5.0, volts=14.0)
            data["links"].append(link("t2", "hub", net="dcc", awg=22, length_m=1.0, trip_a=5.0, volts=14.0) if reverse
                                 else link("hub", "t2", net="dcc", awg=22, length_m=1.0, trip_a=5.0, volts=14.0))
            got, _ = results(data)
            if not reverse:
                self.assertEqual(got["P4", "voltage drop at trip current"].verdict, cc.FAIL)
                self.assertEqual(got["P4", "short at the far end"].verdict, cc.WARN)
                continue
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P4", check]
                self.assertEqual(row.verdict, cc.CANNOT, check)
                self.assertTrue(any(f.startswith("P4 ") and "direction (from, to)" in f for f in row.missing), check)

    def test_a_reversed_link_above_leaves_the_link_below_ungraded(self) -> None:
        # Round 10, E1: csb1 -> a (20 m), a-b recorded b -> a, b -> c (1 m, own trip): b -> c is not graded
        # over 1 m only; recorded a -> b it is graded over 22 m (drop FAIL, short WARN).
        for reverse in (False, True):
            data = bench()
            data["devices"] += [device("a", "track", 600), device("b", "track", 620), device("c", "track", 640)]
            data["links"][2] = link("csb1", "a", net="dcc", awg=22, length_m=20.0, trip_a=5.0, volts=14.0)
            data["links"] += [link("b", "a", net="dcc", awg=22, length_m=1.0, volts=14.0) if reverse
                              else link("a", "b", net="dcc", awg=22, length_m=1.0, volts=14.0),
                              link("b", "c", net="dcc", awg=22, length_m=1.0, trip_a=5.0, volts=14.0)]
            got, _ = results(data)
            if not reverse:
                self.assertEqual(got["P5", "voltage drop at trip current"].verdict, cc.FAIL)
                self.assertEqual(got["P5", "short at the far end"].verdict, cc.WARN)
                continue
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P5", check]
                self.assertEqual(row.verdict, cc.CANNOT, check)
                # The chain up from b -> c ends at b, a track section: b -> c is the top link named.
                self.assertTrue(any(f.startswith("P5 ") and "direction (from, to)" in f for f in row.missing), check)

    # -- round 11: booster identity from the recorded dcc_source, not from link direction ----------

    def _heavy(self, *devices):
        data = bench()
        data["links"][2] = link("csb1", "track", net="dcc", awg=14, length_m=2.0, trip_a=5.0, volts=14.0)
        data["devices"] += list(devices)
        return data

    def _b2(self, source, kind="power"):
        extra = {"supply_v": 15.0, "supply_a": 10.0} if kind == "power" else {}
        if source is not None:
            extra["dcc_source"] = source
        return device("b2", kind, 620, **extra)

    def _second_booster_cases(self, source):
        """(name, reversed, data) for HF3, HA, V1, V2 and V5, with b2 recorded dcc_source = source.
        Each joins b2's track power to csb1 -> track (P3), so P3 must FAIL once b2 is known to be a booster."""
        for rev in (True, False):
            d = self._heavy(self._b2(source), device("t4", "track", 640))
            d["links"] += [link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                           link("track", "t4", net="dcc", awg=14, length_m=0.3),
                           link("t4", "b2", net="dcc", awg=14, length_m=0.3) if rev
                           else link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
            yield "HF3", rev, d
            d = self._heavy(self._b2(source), device("t4", "track", 640, draw_a=0.3))
            d["links"][2]["output"] = "MAIN"
            d["links"] += [link("csb1", "t4", net="dcc", awg=14, length_m=1.0, trip_a=5.0, volts=14.0, output="MAIN"),
                           link("t4", "b2", net="dcc", awg=14, length_m=0.3) if rev
                           else link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                           link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
            yield "HA", rev, d
            d = self._heavy(self._b2(source), device("t4", "track", 640), device("t5", "track", 660))
            d["links"].append(link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0))
            d["links"] += ([link("t5", "t4", net="dcc", awg=14, length_m=0.3),
                            link("t4", "b2", net="dcc", awg=14, length_m=0.3)]
                           if rev else [link("t4", "t5", net="dcc", awg=14, length_m=0.3),
                                        link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0)])
            yield "V1", rev, d
            d = self._heavy(self._b2(source), device("t4", "track", 640), device("t5", "track", 660))
            d["links"] += [link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                           link("t5", "t4", net="dcc", awg=14, length_m=0.3),
                           link("t4", "b2", net="dcc", awg=14, length_m=0.3) if rev
                           else link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                           link("b2", "t5", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
            yield "V2", rev, d
            for kind in ("controller", "sensor", "output"):
                d = self._heavy(self._b2(source, kind), device("t4", "track", 640))
                d["links"] += [link("track", "b2", net="dcc", awg=14, length_m=0.3) if rev
                               else link("b2", "track", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                               link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                               link("track", "t4", net="dcc", awg=14, length_m=0.3)]
                yield f"V5 {kind}", rev, d

    def test_a_second_booster_is_found_whatever_the_link_directions(self) -> None:
        # Round 11, HF3, HA, V1, V2, V5: recorded dcc_source = true, b2 is a booster: P3 FAILs both ways.
        for name, rev, data in self._second_booster_cases(True):
            got, _ = results(data)
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                self.assertEqual(got["P3", check].verdict, cc.FAIL, (name, rev, check))

    def test_an_unrecorded_booster_reached_backwards_asks_for_dcc_source(self) -> None:
        # Round 11: unset, recorded the right way round b2 is a booster (FAIL); recorded backwards it may
        # not be, so P3 reads CANNOT, naming dcc_source on B2. Never OK.
        for name, rev, data in self._second_booster_cases(None):
            got, _ = results(data)
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P3", check]
                if not rev:
                    self.assertEqual(row.verdict, cc.FAIL, (name, rev, check))
                    continue
                self.assertIn(row.verdict, (cc.CANNOT, cc.FAIL), (name, rev, check))
                if row.verdict == cc.CANNOT:
                    self.assertTrue(any(f.startswith("B2: dcc_source") for f in row.missing), (name, rev, check))

    def test_a_booster_recorded_false_with_dcc_out_and_none_in_is_asked_about(self) -> None:
        # Round 12, AD1 forward: b2 recorded dcc_source = false, yet DCC links out and none in: the record
        # contradicts itself, so csb1 -> track reads CANNOT naming dcc_source on B2, never OK.
        for name, rev, data in self._second_booster_cases(False):
            if rev:
                continue
            got, _ = results(data)
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P3", check]
                self.assertEqual(row.verdict, cc.CANNOT, (name, check))
                self.assertTrue(any(f.startswith("B2: dcc_source") for f in row.missing), (name, check))
        data = self._heavy(device("det", "sensor", 600, dcc_source=False), self._b2(False))
        data["links"][2] = link("csb1", "det", net="dcc", awg=14, length_m=2.0, trip_a=5.0, volts=14.0)
        data["links"] += [link("det", "track", net="dcc", awg=14, length_m=1.0),
                          link("b2", "det", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
        row = results(data)[0]["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)                                   # V3 forward
        self.assertTrue(any(f.startswith("B2: dcc_source") for f in row.missing), row.missing)

    def test_a_chain_top_anywhere_in_the_group_is_named(self) -> None:
        # Round 12, AD1 reversed (V1): b2 recorded false, its chain recorded t5 -> t4 -> b2: the chain up from
        # b2 -> track ends at t5, so csb1 -> track reads CANNOT naming that top link. A false device with a
        # DCC link in (HF3, V2, V5, V3, HB reversed) is out of reach, like a wrong gauge (Ron's ruling).
        for name, rev, data in self._second_booster_cases(False):
            if name != "V1" or not rev:
                continue
            row = results(data)[0]["P3", "wire at trip current"]
            self.assertEqual(row.verdict, cc.CANNOT)
            self.assertTrue(any("an upstream link may be recorded backwards" in f for f in row.missing), row.missing)

    def test_a_logic_link_with_a_power_net_on_the_track_is_asked_about(self) -> None:
        # Round 13, H1: b2 -> track recorded as kind logic with net dcc (b2 unset or true), and PROG recorded
        # as a logic net-dcc link onto MAIN's track: csb1 -> track reads CANNOT naming the link's kind.
        cases = []
        for source in (None, True):
            data = self._heavy(self._b2(source))
            data["links"].append(link("b2", "track", "logic", net="dcc", awg=14, length_m=0.3, trip_a=8.0))
            cases.append(data)
        data = self._heavy()
        data["links"].append(link("csb1", "track", "logic", net="dcc", awg=22, length_m=0.3, trip_a=0.25))
        cases.append(data)
        for data in cases:
            got, _ = results(data)
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P3", check]
                self.assertEqual(row.verdict, cc.CANNOT, check)
                self.assertTrue(any("kind: a logic link with net dcc on TRACK" in f for f in row.missing), row.missing)

    def test_a_booster_signal_input_with_net_dcc_still_grades(self) -> None:
        # Round 13: csb1 -> b2 as a logic link with net dcc (the booster's signal input) touches only boosters,
        # so csb1 -> track and b2 -> tB grade.
        data = self._heavy(self._b2(None), device("tB", "track", 640, draw_a=1.0))
        data["links"] += [link("b2", "tB", net="dcc", awg=14, length_m=2.0, trip_a=8.0, volts=14.0),
                          link("csb1", "b2", "logic", net="dcc", volts=5.0)]
        got, _ = results(data)
        self.assertEqual(got["P3", "wire at trip current"].verdict, cc.OK)
        self.assertNotEqual(got["P4", "wire at trip current"].verdict, cc.CANNOT)

    def test_a_dcc_link_between_two_boosters(self) -> None:
        # Round 13, Q2: csb1 (true) -> track, and b2 (true, or unset with DCC out and none in) -> csb1 net dcc:
        # the link between the boosters is an output of each (FAIL); csb1 -> track reads CANNOT until its
        # output terminal is recorded, then grades.
        for source in (True, None):
            data = self._heavy(self._b2(source))
            data["devices"][2]["dcc_source"] = True
            data["links"].append(link("b2", "csb1", net="dcc", awg=14, length_m=0.3, trip_a=8.0))
            got, _ = results(data)
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P4", check]
                self.assertEqual(row.verdict, cc.FAIL, (source, check))
                self.assertIn("fed by more than one booster output", row.text)
                row = got["P3", check]
                self.assertEqual(row.verdict, cc.CANNOT, (source, check))
                self.assertTrue(any(f.startswith("P3 ") and "output (the output terminal)" in f for f in row.missing))
            data["links"][2]["output"] = "MAIN"
            self.assertEqual(results(data)[0]["P3", "wire at trip current"].verdict, cc.OK, source)

    def test_an_untagged_link_out_of_a_booster_is_asked_about(self) -> None:
        # Round 14, QU and N1: csb1 (true) -> track, plus an untagged link out of csb1 to b2 (b2 -> tB),
        # or to t4 with b2 -> t4: csb1 -> track reads CANNOT naming that link's net.
        for target in ("b2", "t4"):
            data = self._heavy(self._b2(True), device("tB", "track", 640), device("t4", "track", 660))
            data["devices"][2]["dcc_source"] = True
            data["links"] += [link("csb1", target, awg=22, length_m=0.3),
                              link("b2", "tB" if target == "b2" else "t4", net="dcc", awg=14, length_m=1.0, trip_a=8.0)]
            got, _ = results(data)
            for check in ("wire at trip current", "short at the far end", "voltage drop at trip current"):
                row = got["P3", check]
                self.assertEqual(row.verdict, cc.CANNOT, (target, check))
                self.assertTrue(any(f.startswith("P4 ") and "net (dc or dcc)" in f for f in row.missing), row.missing)

    def test_a_booster_fed_from_a_group_with_two_outputs_is_not_graded(self) -> None:
        # Round 14, QI: csb1 (true) -> track, and b2 -> t4 -> csb1: the b2 chain joins two outputs at csb1,
        # so csb1 -> track reads CANNOT until that fault is cleared.
        for mid in (device("t4", "track", 640), device("t4", "sensor", 640, dcc_source=False),
                    device("t4", "sensor", 640)):
            data = self._heavy(self._b2(True), mid)
            data["devices"][2]["dcc_source"] = True
            data["links"][2]["output"] = "MAIN"
            data["links"] += [link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0),
                              link("t4", "csb1", net="dcc", awg=14, length_m=0.3)]
            row = results(data)[0]["P3", "wire at trip current"]
            self.assertEqual(row.verdict, cc.CANNOT, mid["kind"])
            self.assertTrue(any(f.startswith("P3 ") and "more than one booster output" in f for f in row.missing))

    def test_a_booster_feeding_a_group_with_two_outputs_is_not_graded(self) -> None:
        # Round 15, QO: csb1 (true) -> track, csb1 -> t4 (one deep) or csb1 -> t5 -> t4 (two deep), and
        # b2 -> t4: csb1 -> track reads CANNOT unless the two csb1 links record different outputs.
        for mid in (device("t4", "track", 640), device("t4", "sensor", 640, dcc_source=False),
                    device("t4", "sensor", 640)):
            for deep in (False, True):
                for outputs in ((None, None), ("MAIN", "MAIN"), ("MAIN", "PROG")):
                    data = self._heavy(self._b2(True), mid, device("t5", "track", 660))
                    data["devices"][2]["dcc_source"] = True
                    data["links"][2]["awg"] = 22
                    second = link("csb1", "t5" if deep else "t4", net="dcc", awg=14, length_m=0.3, trip_a=5.0)
                    for raw, out in zip((data["links"][2], second), outputs):
                        if out:
                            raw["output"] = out
                    data["links"] += [second, link("b2", "t4", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
                    if deep:
                        data["links"].append(link("t5", "t4", net="dcc", awg=14, length_m=0.3))
                    row = results(data)[0]["P3", "wire at trip current"]
                    key = (mid["kind"], mid.get("dcc_source"), deep, outputs)
                    if outputs == ("MAIN", "PROG"):
                        self.assertEqual(row.verdict, cc.OK, key)           # MAIN is its own output: graded
                    else:
                        self.assertEqual(row.verdict, cc.CANNOT, key)
                        self.assertTrue(any(f.startswith("P3 ") and "more than one booster output" in f
                                            for f in row.missing), key)

    def _csb1_and_t4(self, outputs, *devices):
        """csb1 (true) -> track 22 AWG (P3) and csb1 -> t4 (P4), the two links recording ``outputs``."""
        data = self._heavy(device("t4", "track", 640), *devices)
        data["devices"][2]["dcc_source"] = True
        data["links"][2]["awg"] = 22
        second = link("csb1", "t4", net="dcc", awg=14, length_m=0.3, trip_a=5.0)
        for raw, out in zip((data["links"][2], second), outputs):
            if out:
                raw["output"] = out
        data["links"].append(second)
        return data

    def _p3_cannot(self, data, key):
        row = results(data)[0]["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT, key)
        self.assertTrue(any(f.startswith("P3 ") and "wiring: P4 CSB1 -> T4" in f for f in row.missing), (key, row.missing))

    def test_another_net_in_a_sibling_group_stops_the_booster(self) -> None:
        # Round 16, QD: psu2 -> t4 as dc, ac or untagged, in the group of csb1's other link: csb1 -> track
        # reads CANNOT unless the two csb1 links record different outputs. Outputs compare without case or
        # extra spaces, so "MAIN" and " main" are one output.
        for net in ("dc", "ac", None):
            for outputs in ((None, None), ("MAIN", "MAIN"), ("MAIN", " main"), ("MAIN", "PROG")):
                data = self._csb1_and_t4(outputs, device("psu2", "power", 700, supply_v=15.0, supply_a=10.0))
                data["links"].append(link("psu2", "t4", awg=18, length_m=0.3, **({"net": net} if net else {})))
                if outputs[1] == "PROG":
                    self.assertEqual(results(data)[0]["P3", "wire at trip current"].verdict, cc.OK, net)
                else:
                    self._p3_cannot(data, (net, outputs))

    def test_an_unrecorded_device_in_a_sibling_group_stops_the_booster(self) -> None:
        # Round 16, X1: csb1 -> t4 -> dev (unset, DCC in and out) -> t6.
        for kind in ("power", "controller", "sensor"):
            data = self._csb1_and_t4((None, None), device("dev", kind, 660), device("t6", "track", 680))
            data["links"] += [link("t4", "dev", net="dcc", awg=14, length_m=0.3),
                              link("dev", "t6", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
            self._p3_cannot(data, kind)

    def test_an_unknown_direction_in_a_sibling_group_stops_the_booster(self) -> None:
        # Round 16, X4b: csb1 -> t4 <- s (unset) <- t6.
        data = self._csb1_and_t4((None, None), device("s", "sensor", 660), device("t6", "track", 680))
        data["links"] += [link("s", "t4", net="dcc", awg=14, length_m=0.3),
                          link("t6", "s", net="dcc", awg=14, length_m=0.3)]
        self._p3_cannot(data, "X4b")

    def test_a_link_to_another_booster_on_the_same_output(self) -> None:
        # Round 17, HA: csb1 MAIN -> track and csb1 -> b2 (b2 true) on the same output (case and spaces
        # ignored): MAIN is joined to b2, so csb1 -> track reads CANNOT. On different outputs it grades.
        for outputs, verdict in ((("MAIN", "MAIN"), cc.CANNOT), (("OUT_1", "out_1"), cc.CANNOT),
                                 (("MAIN", "PROG"), cc.OK)):
            data = self._heavy(self._b2(True))
            data["devices"][2]["dcc_source"] = True
            data["links"][2].update(awg=22, output=outputs[0])
            data["links"].append(link("csb1", "b2", net="dcc", awg=14, length_m=0.3, trip_a=5.0, output=outputs[1]))
            row = results(data)[0]["P3", "wire at trip current"]
            self.assertEqual(row.verdict, verdict, outputs)
            if verdict == cc.CANNOT:
                self.assertTrue(any("wiring: P4 CSB1 -> B2" in f for f in row.missing), row.missing)

    def test_a_logic_power_net_link_out_of_a_booster_is_asked_about(self) -> None:
        # Round 14, N2: csb1 -logic dcc-> t4 with b2 -> t4: csb1 -> track reads CANNOT naming the kind.
        # HZ: track -logic dcc-> b2 (a booster taking its signal from the rails) still grades.
        data = self._heavy(self._b2(True), device("t4", "track", 640))
        data["links"] += [link("csb1", "t4", "logic", net="dcc", volts=14.0),
                          link("b2", "t4", net="dcc", awg=14, length_m=1.0, trip_a=8.0)]
        row = results(data)[0]["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any("kind: a logic link with net dcc out of CSB1" in f for f in row.missing), row.missing)
        data = self._heavy(self._b2(True), device("tB", "track", 640, draw_a=1.0))
        data["links"] += [link("track", "b2", "logic", net="dcc", volts=14.0),
                          link("b2", "tB", net="dcc", awg=14, length_m=2.0, trip_a=8.0, volts=14.0)]
        got, _ = results(data)
        self.assertEqual(got["P3", "wire at trip current"].verdict, cc.OK)
        self.assertEqual(got["P4", "wire at trip current"].verdict, cc.OK)

    def test_a_trip_already_over_the_gauge_stays_fail(self) -> None:
        # Round 14 minor: csb1 -> det (unset) -> track on 24 AWG: det's dcc_source is missing, but the 5 A
        # trip already exceeds 24 AWG, so the row is FAIL with the fact listed, not CANNOT.
        data = self._heavy(device("det", "sensor", 600))
        data["links"][2] = link("csb1", "det", net="dcc", awg=14, length_m=1.0, trip_a=5.0, volts=14.0)
        data["links"].append(link("det", "track", net="dcc", awg=24, length_m=0.3))
        row = results(data)[0]["P4", "wire at trip current"]
        self.assertEqual(row.verdict, cc.FAIL)
        self.assertTrue(any(f.startswith("DET: dcc_source") for f in row.missing), row.missing)

    def test_a_booster_fed_its_signal_from_the_track(self) -> None:
        # Round 11, HB: b2 takes its DCC signal from the track over a dcc power link, b2 -> tB with no trip:
        # unset, B2's dcc_source is asked for; recorded true, b2 -> tB asks for its own trip, not the 5 A.
        for source in (None, True):
            data = self._heavy(self._b2(source), device("tB", "track", 640, draw_a=1.0))
            data["links"] += [link("track", "b2", net="dcc", awg=22, length_m=0.3),
                              link("b2", "tB", net="dcc", awg=22, length_m=1.0, volts=14.0)]
            row = results(data)[0]["P5", "wire at trip current"]
            self.assertEqual(row.verdict, cc.CANNOT, source)
            want = "B2: dcc_source" if source is None else "P5 "
            self.assertTrue(any(f.startswith(want) for f in row.missing), (source, row.missing))
            if source:
                self.assertTrue(any("trip_a" in f for f in row.missing), row.missing)

    def test_a_booster_recorded_backwards_from_a_detector(self) -> None:
        # Round 11, V3: csb1 -> det -> track, and b2's output recorded det -> b2 (or b2 -> det).
        for rev in (True, False):
            for source in (None, True):
                data = self._heavy(device("det", "sensor", 600, **({} if source is None else {"dcc_source": False})),
                                   self._b2(source))
                data["links"][2] = link("csb1", "det", net="dcc", awg=14, length_m=2.0, trip_a=5.0, volts=14.0)
                data["links"] += [link("det", "track", net="dcc", awg=14, length_m=1.0),
                                  link("det", "b2", net="dcc", awg=14, length_m=0.3) if rev
                                  else link("b2", "det", net="dcc", awg=14, length_m=0.3, trip_a=8.0)]
                row = results(data)[0]["P3", "wire at trip current"]
                if source or not rev:
                    self.assertEqual(row.verdict, cc.FAIL, (rev, source))
                else:
                    self.assertEqual(row.verdict, cc.CANNOT, (rev, source))
                    self.assertTrue(any(f.startswith("DET: dcc_source") for f in row.missing), row.missing)

    def test_bus_to_detector_to_block_grades_once_the_detector_is_recorded(self) -> None:
        # Round 11: csb1 -> track -> det -> b1: graded with the detector recorded dcc_source = false,
        # CANNOT naming it when unset.
        for source in (False, None):
            data = self._heavy(device("det", "sensor", 600, **({} if source is None else {"dcc_source": source})),
                               device("b1", "track", 640, draw_a=0.5))
            data["links"] += [link("track", "det", net="dcc", awg=14, length_m=1.0),
                              link("det", "b1", net="dcc", awg=14, length_m=1.0)]
            got, _ = results(data)
            for ref in ("P3", "P5"):
                row = got[ref, "wire at trip current"]
                if source is False:
                    self.assertEqual(row.verdict, cc.OK, ref)
                else:
                    self.assertEqual(row.verdict, cc.CANNOT, ref)
                    self.assertTrue(any(f.startswith("DET: dcc_source") for f in row.missing), row.missing)

    def test_rating_labels_follow_the_source(self) -> None:
        # Review R4 and S3: which rows are NEC, chassis or UNVERIFIED, and what the messages call them.
        self.assertEqual({a for a, b in cw.RATING_BASIS.items() if b == cw.UNVERIFIED}, {16, 18, 20, 30})
        self.assertEqual({a for a, b in cw.RATING_BASIS.items() if b == cw.CHASSIS}, {22, 24, 26, 28})
        self.assertIn("confined", cw.rating_text(22, 5.0, 7.0))
        self.assertIn("in free air", cw.rating_text(22, 5.0, 7.0))
        self.assertIn("at 60 degC", cw.rating_text(14, 15.0, 20.0))
        self.assertIn("source UNVERIFIED", cw.rating_text(20, 5.0, 11.0))
        self.assertEqual(cw.ampacity(14), (15.0, 20.0))                       # NEC pair: not derated
        self.assertEqual(cw.ampacity(20), (5.0 * 0.94, 11.0 * 0.94))          # UNVERIFIED pair: 94%
        self.assertEqual(cw.ampacity(22, bundle=2), (5.0, 7.0))               # a recorded 2 is the pair alone
        self.assertAlmostEqual(cw.ampacity(22, bundle=4)[0], 5.0 * 0.83)

    def test_a_feeder_behind_an_untagged_link_asks_for_the_net(self) -> None:
        # Round 3, S4: the chain stops at an untagged link, so ask for its net, not a trip on the feeder.
        data = bench()
        data["links"][2].pop("net")
        data["links"][2].pop("trip_a")
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.3))
        got, _ = results(data)
        row = got["P4", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any(f.startswith("P3 ") and "net (dc or dcc)" in f for f in row.missing))
        self.assertFalse(any(f.startswith("P4 ") and "trip_a" in f for f in row.missing))

    def test_untagged_rows_list_every_missing_fact(self) -> None:
        data = bench()
        data["links"][2].pop("net")
        data["links"][2].pop("awg")
        data["links"][2]["fuse_a"] = 5.0
        got, _ = results(data)
        self.assertTrue(any("wire gauge" in f for f in got["P3", "wire current"].missing))
        self.assertTrue(any("wire gauge" in f for f in got["P3", "voltage drop"].missing))
        self.assertEqual(got["P3", "fuse"].verdict, cc.CANNOT)
        self.assertEqual(got["P3", "fuse"].text, cc.NO_NET_TEXT)

    def test_wire_at_trip_current_needs_the_gauge(self) -> None:
        data = bench()
        data["links"][2].pop("awg")
        got, _ = results(data)
        row = got["P3", "wire at trip current"]
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertTrue(any("wire gauge" in fact for fact in row.missing))

    def test_fuse(self) -> None:
        data = bench()
        data["links"][1].update(awg=24, fuse_a=5.0)                    # 24 AWG is rated 2.1 A confined
        got, _ = results(data)
        self.assertEqual(got["P2", "fuse"].verdict, cc.FAIL)
        self.assertIn("will not protect", got["P2", "fuse"].text)
        data["links"][1].update(fuse_a=1.0)
        got, _ = results(data)
        self.assertEqual(got["P2", "fuse"].verdict, cc.FAIL)
        self.assertIn("will blow", got["P2", "fuse"].text)
        data["links"][1].update(fuse_a=2.0)                                       # above the 1.7 A load, within 2.1 A
        got, _ = results(data)
        self.assertEqual(got["P2", "fuse"].verdict, cc.OK)

    def test_led_over_the_pin_limit(self) -> None:
        data = bench()
        data["links"][3].update(resistor_ohm=100.0)
        got, _ = results(data)
        self.assertEqual(got["L1", "resistor and LED"].verdict, cc.FAIL)
        data["links"][3].update(resistor_ohm=150.0, led_vf=2.0, resistor_w=0.125)
        got, _ = results(data)
        lamp = got["L1", "resistor and LED"]
        self.assertEqual(lamp.verdict, cc.OK)
        self.assertEqual(lamp.missing, [])
        self.assertIn("20.0 mA", lamp.text)

    def test_missing_facts_are_named_never_guessed(self) -> None:
        data = bench()
        del data["links"][1]["awg"]
        del data["devices"][2]["draw_a"]
        got, report = results(data)
        current = got["P2", "wire current"]
        self.assertEqual(current.verdict, cc.CANNOT)
        self.assertTrue(any("awg" in fact for fact in current.missing))
        self.assertTrue(any("CSB1: its own worst-case draw" in fact for fact in current.missing))
        self.assertEqual(got["PSU", "supply load"].verdict, cc.CANNOT)
        self.assertTrue(any(fact.startswith("P2 ") and "awg" in fact for fact in report.facts_to_record()))

    def test_a_supply_fed_by_dc_is_never_counted_as_zero(self) -> None:
        """A 5 V converter on the 12 V supply: its input current is unknown, so the 12 V wire and the
        12 V supply's load cannot be checked (they must not read OK on 0 A)."""
        data = bench()
        data["devices"].append(device("buck", "power", 540, supply_v=5.0, supply_a=1.0))
        data["devices"].append(device("servo", "output", 620, draw_a=0.5))
        data["links"] += [link("psu", "buck", net="dc", awg=22, length_m=0.5),
                          link("buck", "servo", net="dc", awg=22, length_m=0.5)]
        got, _ = results(data)
        feed = got["P4", "wire current"]
        self.assertEqual(feed.verdict, cc.CANNOT)
        self.assertTrue(any("current into BUCK, a supply" in fact for fact in feed.missing))
        self.assertEqual(got["PSU", "supply load"].verdict, cc.CANNOT)
        self.assertEqual(got["BUCK", "supply load"].verdict, cc.OK)         # 0.5 A of 1 A
        self.assertEqual(got["P5", "wire current"].verdict, cc.OK)
        data["links"][4]["current_a"] = 0.3                                  # measured: now it adds up
        got, _ = results(data)
        self.assertEqual(got["P4", "wire current"].verdict, cc.OK)
        self.assertIn("2.00 A", got["PSU", "supply load"].text)             # 0.2 + 1.5 + 0.3

    def test_feeders_need_their_own_current(self) -> None:
        data = bench()
        data["devices"].append(device("bd20", "sensor", 540, dcc_source=False))
        data["links"].append(link("track", "bd20", net="dcc", awg=22, length_m=0.3, trip_a=5.0))
        got, _ = results(data)
        feeder = got["P4", "wire current"]
        self.assertEqual(feeder.verdict, cc.CANNOT)
        self.assertTrue(any("through this feeder" in fact for fact in feeder.missing))

    def test_a_loop_of_power_links_does_not_hang(self) -> None:
        data = bench()
        data["devices"][4]["draw_a"] = 0.1
        data["links"] += [link("csb1", "mega", net="dc"), link("mega", "csb1", net="dc")]
        got, _ = results(data)
        current = got["P2", "wire current"]
        self.assertEqual(current.verdict, cc.CANNOT)
        self.assertTrue(any("loop" in fact for fact in current.missing))



MEGA_FACTS = {"regulator_v": 5.0, "regulator_w": 0.77, "regulator_vin_max": 15.0, "regulator_vin_low": 7.0,
              "regulator_vin_high": 12.0, "regulator_dropout_v": 1.3, "regulator_a": 0.8}


def regulator_bench(feeds, **mega) -> dict:
    """A Mega with its own 5 V regulator (MEGA_FACTS; a None override leaves a fact out), fed by the
    supplies in feeds: (id, volts or None, extra link facts)."""
    facts = {k: v for k, v in {**MEGA_FACTS, **mega}.items() if v is not None}
    devices = [device("mega", y=400, **facts)]
    links = []
    for i, (ident, volts, extra) in enumerate(feeds):
        kind = "controller" if ident == "pi" else "power"
        supply = {"supply_a": 2.0} if volts is None else {"supply_v": volts, "supply_a": 2.0}
        devices.append(device(ident, kind, 60 + 60 * i, **supply))
        links.append(link(ident, "mega", net="dc", **extra))
    return {"schema_version": 1, "title": "regulator", "width": 400, "height": 900,
            "devices": devices, "links": links}


class RegulatorTests(unittest.TestCase):
    """#120's regulator check, thresholds from S61 settings, heat WARN at most (R-08); #257 review round."""

    def rows(self, data, check, settings=None):
        report = cc.run_checks(ls.parse_system(data), "regulator", settings=settings)
        return [r for r in report.results if r.check == check]

    def verdicts(self, data, check, settings=None):
        return [r.verdict for r in self.rows(data, check, settings)]

    def into_reg(self, volts, amps=None, **mega):
        extra = {"into": "regulator"} if amps is None else {"into": "regulator", "current_a": amps}
        return regulator_bench([("psu", volts, extra)], **mega)

    def heat(self, amps, volts=12.0, **kw):
        rows = self.rows(self.into_reg(volts, amps), "regulator heat", **kw)
        self.assertEqual(len(rows), 1)
        return rows[0]

    def test_into_must_be_regulator_usb_or_5v(self) -> None:
        for bad in ("vin", "rail"):
            with self.assertRaises(ls.SystemError_):
                ls.parse_system(regulator_bench([("psu", 12.0, {"into": bad})]))

    def test_heat_ok_warn_and_over_the_rating_is_warn_not_fail(self) -> None:
        self.assertEqual(self.heat(0.05).verdict, cc.OK)           # 0.35 W, 45% of 0.77 W
        self.assertIn("0.35 W of 0.77 W (45%)", self.heat(0.05).text)
        warn = self.heat(0.08)                                     # 0.56 W, 73%
        self.assertEqual(warn.verdict, cc.WARN)
        self.assertIn("at 9 V in: 0.32 W", warn.text)
        over = self.heat(0.2)                                      # 1.4 W, 182%: R-08 keeps it a WARN
        self.assertEqual(over.verdict, cc.WARN)
        self.assertIn("R-08", over.text)
        self.assertNotIn(cc.FAIL, [r.verdict for r in self.rows(self.into_reg(12.0, 0.2), "regulator heat")])

    def test_advice_never_quotes_an_example_above_the_input(self) -> None:
        row = self.heat(0.2, volts=8.0)                            # 0.6 W, 78%: WARN, 9 V example is higher
        self.assertEqual(row.verdict, cc.WARN)
        self.assertNotIn("at 9 V in", row.text)

    def test_g2_input_above_the_absolute_maximum_fails_without_the_load(self) -> None:
        data = self.into_reg(24.0)                                 # no load recorded
        self.assertEqual(self.verdicts(data, "regulator input"), [cc.FAIL])
        self.assertIn("15 V absolute maximum", self.rows(data, "regulator input")[0].text)
        self.assertEqual(self.rows(data, "regulator heat"), [])

    def test_g2_input_above_the_recommended_range_warns(self) -> None:
        self.assertEqual(self.verdicts(self.into_reg(13.0, 0.01), "regulator input"), [cc.WARN])
        self.assertEqual(self.verdicts(self.into_reg(12.0, 0.01), "regulator input"), [cc.OK])

    def test_g4_dropout_and_low_input_warn(self) -> None:
        row = self.rows(self.into_reg(5.5, 0.01), "regulator input")[0]
        self.assertEqual(row.verdict, cc.WARN)
        self.assertIn("dropout", row.text)
        self.assertIn("recommended 7 V", row.text)
        row = self.rows(self.into_reg(6.5, 0.01), "regulator input")[0]
        self.assertEqual(row.verdict, cc.WARN)
        self.assertNotIn("dropout", row.text)
        row = self.rows(self.into_reg(5.0, 0.01), "regulator input")[0]
        self.assertIn("cannot regulate", row.text)
        self.assertEqual(self.rows(self.into_reg(5.0, 0.01), "regulator heat"), [])

    def test_input_cannot_check_names_the_missing_facts(self) -> None:
        rows = self.rows(self.into_reg(None, 0.01), "regulator input")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("supply's voltage", rows[0].missing[0])
        rows = self.rows(self.into_reg(9.0, 0.01, regulator_vin_max=None), "regulator input")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("regulator_vin_max", rows[0].missing[0])

    def test_heat_cannot_check_names_only_what_is_missing(self) -> None:
        rows = self.rows(regulator_bench([("psu", 12.0, {"current_a": 0.1})]), "regulator input")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("into", rows[0].missing[0])
        rows = self.rows(self.into_reg(12.0, 0.1, regulator_w=None), "regulator heat")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("regulator_w", rows[0].missing[0])
        rows = self.rows(self.into_reg(12.0), "regulator heat")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertNotIn("voltage", rows[0].text + " ".join(rows[0].missing))

    def test_regulator_current_against_its_rating(self) -> None:
        self.assertEqual(self.verdicts(self.into_reg(9.0, 0.1), "regulator current"), [cc.OK])
        self.assertEqual(self.verdicts(self.into_reg(9.0, 0.9), "regulator current"), [cc.WARN])
        self.assertEqual(self.verdicts(self.into_reg(9.0, 0.1, regulator_a=None), "regulator current"), [cc.CANNOT])

    def test_settings_move_the_warn_line_and_refuse_a_looser_one(self) -> None:
        self.assertEqual(self.heat(0.05, settings={"regulator_warn_share": 0.3}).verdict, cc.WARN)
        for bad in ({"regulator_warn_share": 0.9}, {"regulator_example_v": 20.0}, {"rail_v_tolerance_pct": 12.0}):
            with self.assertRaises(cc.SettingsError):
                cc.check_settings(bad)
        self.assertIn("at 7 V in: 0.16 W", self.heat(0.08, settings={"regulator_example_v": 7.0}).text)

    def test_no_regulator_no_rows_and_into_without_one_is_named(self) -> None:
        data = regulator_bench([("psu", 12.0, {"current_a": 0.1})], regulator_v=None)
        self.assertEqual([r for r in cc.run_checks(ls.parse_system(data)).results if r.subject == "MEGA"
                          and r.check.startswith(("regulat", "rail"))], [])
        data = regulator_bench([("psu", 12.0, {"into": "regulator", "current_a": 0.1})], regulator_v=None)
        rows = self.rows(data, "regulator input")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("regulator_v", rows[0].missing[0])

    def test_g1_rail_voltage(self) -> None:
        self.assertEqual(self.verdicts(regulator_bench([("usb5", 5.0, {"into": "usb"})]), "rail voltage"), [cc.OK])
        self.assertEqual(self.verdicts(regulator_bench([("psu", 12.0, {"into": "5v"})]), "rail voltage"), [cc.FAIL])
        self.assertEqual(self.verdicts(regulator_bench([("psu", 12.0, {"into": "usb"})]), "rail voltage"), [cc.FAIL])
        rows = self.rows(regulator_bench([("psu", None, {"into": "5v"})]), "rail voltage")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("supply's voltage", rows[0].missing[0])
        data = regulator_bench([("psu", 5.3, {"into": "5v"})])  # 6% off
        self.assertEqual(self.verdicts(data, "rail voltage"), [cc.FAIL])
        self.assertEqual(self.verdicts(data, "rail voltage", {"rail_v_tolerance_pct": 10.0}), [cc.OK])

    def test_g3_usb_and_regulator_ok_but_5v_pin_and_regulator_warn(self) -> None:
        reg = ("psu", 9.0, {"into": "regulator", "current_a": 0.05})
        self.assertEqual(self.verdicts(regulator_bench([("usb5", 5.0, {"into": "usb"}), reg]), "regulated rail"), [cc.OK])
        rows = self.rows(regulator_bench([("p5", 5.0, {"into": "5v"}), reg]), "regulated rail")
        self.assertEqual([r.verdict for r in rows], [cc.WARN])
        self.assertIn("in parallel with the regulator output", rows[0].text)

    def test_two_regulator_feeds_warn(self) -> None:
        data = regulator_bench([("psu", 9.0, {"into": "regulator", "current_a": 0.05}),
                                ("psu2", 9.0, {"into": "regulator", "current_a": 0.05})])
        self.assertEqual(self.verdicts(data, "regulated rail"), [cc.WARN])

    def test_rail_warn_with_two_and_g5_three_supplies(self) -> None:
        self.assertEqual(self.verdicts(regulator_bench([("usb5", 5.0, {"into": "usb"}), ("p5", 5.0, {"into": "5v"})]),
                                       "regulated rail"), [cc.WARN, ])
        rows = self.rows(regulator_bench([("a", 5.0, {"into": "usb"}), ("b", 5.0, {"into": "5v"}),
                                          ("c", 5.0, {"into": "5v"})]), "regulated rail")
        self.assertEqual([r.verdict for r in rows], [cc.WARN])
        self.assertIn("3 supplies", rows[0].text)

    def test_rail_with_the_pi_is_left_to_the_erc_and_never_named_in_a_warn(self) -> None:
        rows = self.rows(regulator_bench([("pi", 5.0, {"into": "usb"}), ("usb5", 5.0, {"into": "usb"})]),
                         "regulated rail")
        self.assertEqual([r.verdict for r in rows], [cc.SKIP])
        self.assertIn("cirkitt_erc", rows[0].text)
        rows = self.rows(regulator_bench([("pi", 5.0, {"into": "usb"}), ("a", 5.0, {"into": "usb"}),
                                          ("b", 5.0, {"into": "5v"})]), "regulated rail")
        self.assertEqual([r.verdict for r in rows], [cc.WARN, cc.SKIP])
        self.assertNotIn("PI", rows[0].text)
        self.assertEqual(self.verdicts(regulator_bench([("pi", 5.0, {"into": "usb"})]), "regulated rail"), [cc.OK])

    def test_n1_usb_beside_a_low_regulator_input_warns(self) -> None:
        for usb in (("pi", 5.0, {"into": "usb"}), ("usb5", 5.0, {"into": "usb"})):
            for volts in (6.5, 5.0):
                rows = self.rows(regulator_bench([usb, ("psu", volts, {"into": "regulator", "current_a": 0.05})]),
                                 "regulated rail")
                self.assertIn(cc.WARN, [r.verdict for r in rows], (usb[0], volts))
                self.assertNotIn(cc.OK, [r.verdict for r in rows], (usb[0], volts))
        rows = self.rows(regulator_bench([("usb5", 5.0, {"into": "usb"}),
                                          ("psu", 9.0, {"into": "regulator", "current_a": 0.05})],
                                         regulator_vin_low=None), "regulated rail")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])

    def test_heat_says_when_the_input_is_unchecked(self) -> None:
        row = self.rows(self.into_reg(24.0, 0.01, regulator_vin_max=None), "regulator heat")[0]
        self.assertIn("not fully checked against the regulator's limits", row.text)
        self.assertNotIn("not fully checked", self.heat(0.05).text)

    def test_rail_cannot_check_when_an_input_is_not_recorded(self) -> None:
        rows = self.rows(regulator_bench([("usb5", 5.0, {"into": "usb"}), ("psu", 5.0, {})]), "regulated rail")
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertIn("into", rows[0].missing[0])

class SettingsTests(unittest.TestCase):
    """S61, D-334: the check thresholds are adjustable settings with recommended ranges."""

    def tearDown(self) -> None:
        cc.use_settings(None)

    @staticmethod
    def verdicts(report):
        return [(r.subject, r.check, r.verdict) for r in report.results]

    @staticmethod
    def find(report, check):
        return [r for r in report.results if r.check == check]

    def test_defaults_are_the_9_5_values(self) -> None:
        self.assertEqual(cc.DEFAULTS, {
            "dc_drop_warn_pct": 3.0, "dc_drop_fail_pct": 5.0, "dcc_drop_warn_v": 0.5, "dcc_drop_fail_v": 1.0,
            "short_margin": 2.0, "psu_warn_share": 0.8, "resistor_derate": 0.5, "led_vf_min_v": 1.8,
            "led_vf_max_v": 3.2, "wire_heat_warn_share": 1.0, "wire_heat_fail_share": 1.0,
            "regulator_warn_share": 0.5, "regulator_example_v": 9.0,
            "rail_v_tolerance_pct": 5.0})
        for s in cc.SETTINGS:
            self.assertTrue(s.low <= s.default <= s.high, s.name)
            self.assertTrue(s.hard_low <= s.low and s.high <= s.hard_high, s.name)
            self.assertIn(s.stricter, ("none",) if s.name in ("led_vf_max_v", "regulator_example_v")
                          else ("lower", "higher"), s.name)
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_defaults_give_todays_results(self) -> None:
        system = ls.parse_system(bench())
        today = cc.run_checks(system, "bench")
        self.assertEqual(self.verdicts(cc.run_checks(system, "bench", settings={})), self.verdicts(today))
        self.assertEqual(self.verdicts(cc.run_checks(system, "bench", settings=dict(cc.DEFAULTS))),
                         self.verdicts(today))
        self.assertFalse(self.find(today, "setting out of range"))
        self.assertIn("the default settings", cc.render_text(today))

    def test_a_setting_in_range_changes_the_verdict(self) -> None:
        system = ls.parse_system(bench())
        # The supply runs at 57%: OK at the default 0.8, WARN at 0.5.
        self.assertEqual(self.find(cc.run_checks(system), "supply load")[0].verdict, cc.OK)
        stricter = cc.run_checks(system, settings={"psu_warn_share": 0.5})
        self.assertEqual(self.find(stricter, "supply load")[0].verdict, cc.WARN)
        self.assertIn("above 50%", self.find(stricter, "supply load")[0].text)
        self.assertFalse(self.find(stricter, "setting out of range"))
        # S58's grading: a 5 A trip on 22 AWG is OK at the full lower rating, WARN at half of it.
        self.assertEqual(self.find(cc.run_checks(system), "wire at trip current")[0].verdict, cc.OK)
        half = self.find(cc.run_checks(system, settings={"wire_heat_warn_share": 0.5}), "wire at trip current")[0]
        self.assertEqual(half.verdict, cc.WARN)
        self.assertIn("50% of", half.text)
        # The settings given to one run are not kept.
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_out_of_range_is_flagged_on_every_report(self) -> None:
        system = ls.parse_system(bench())
        report = cc.run_checks(system, "bench", settings={"psu_warn_share": 0.4})
        flags = self.find(report, "setting out of range")
        self.assertEqual([r.verdict for r in flags], [cc.WARN])
        self.assertIn("psu_warn_share = 0.4", flags[0].text)
        self.assertIn("more strict", flags[0].text)
        self.assertIn("psu_warn_share = 0.4 (default 0.8)", cc.render_text(report))
        cc.use_settings({"short_margin": 5.0}, "a test")
        for _ in range(2):
            flags = self.find(cc.run_checks(system), "setting out of range")
            self.assertEqual(len(flags), 1)
            self.assertIn("more strict", flags[0].text)
        self.assertEqual(json.loads(cc.render_json(cc.run_checks(system)))["settings"]["short_margin"], 5.0)

    def test_values_that_cannot_be_used_are_refused(self) -> None:
        for bad in ({"psu_warn_share": 1.5}, {"wire_heat_warn_share": 1.2}, {"wire_heat_fail_share": 0.0},
                    {"short_margin": 0.5}, {"dc_drop_warn_pct": "3"}, {"dc_drop_warn_pct": True},
                    {"dc_drop_warn_pct": float("nan")}, {"no_such_setting": 1.0},
                    {"dc_drop_warn_pct": 6.0, "dc_drop_fail_pct": 4.0},
                    {"wire_heat_warn_share": 0.9, "wire_heat_fail_share": 0.6}):
            with self.subTest(bad=bad):
                with self.assertRaises(cc.SettingsError):
                    cc.use_settings(bad)
                with self.assertRaises(cc.SettingsError):
                    cc.run_checks(ls.parse_system(bench()), settings=bad)
                self.assertEqual(cc.active_settings(), cc.DEFAULTS)      # never clamped, never half applied

    def test_fixed_limits_are_not_settings(self) -> None:
        before = (dict(cw.NEC_FUSE_MAX), tuple(cw.NEC_ADJUST), copy.deepcopy(cw.AMPACITY))
        for name in ("NEC_FUSE_MAX", "nec_adjust", "AMPACITY", "dcc_faults"):
            with self.subTest(name=name):
                with self.assertRaises(cc.SettingsError) as caught:
                    cc.use_settings({name: 99.0})
                self.assertIn("fixed code limit", str(caught.exception))
        self.assertEqual((dict(cw.NEC_FUSE_MAX), tuple(cw.NEC_ADJUST), copy.deepcopy(cw.AMPACITY)), before)
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_settings_file(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            good = ls.pathlib.Path(folder) / "good.toml"
            good.write_text("[settings]\npsu_warn_share = 0.5\n", encoding="utf-8")
            self.assertEqual(cc.load_settings(good)["psu_warn_share"], 0.5)
            for text in ("NEC_FUSE_MAX = 40\n", "[settings]\nampacity = 40\n", "[settings]\npsu_warn_share = 2\n",
                         "[settings\n"):
                bad = ls.pathlib.Path(folder) / "bad.toml"
                bad.write_text(text, encoding="utf-8")
                with self.subTest(text=text), self.assertRaises(cc.SettingsError):
                    cc.load_settings(bad)


class SettingsCommandLineTests(unittest.TestCase):
    """S61 review F4, F5 and the minors: the settings file on the command line, per run only."""

    def setUp(self) -> None:
        import tempfile
        from unittest import mock
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.none = ls.pathlib.Path(self.folder.name) / "no-such-settings.toml"
        patcher = mock.patch.object(cc, "SETTINGS_FILE", self.none)       # hermetic: no developer file
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(cc.use_settings)

    def write(self, name: str, text: str, encoding: str = "utf-8") -> str:
        path = ls.pathlib.Path(self.folder.name) / name
        path.write_text(text, encoding=encoding)
        return str(path)

    def main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cc.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_settings_option_is_used_for_that_run_only(self) -> None:
        path = self.write("s.toml", "[settings]\npsu_warn_share = 0.4\n")
        code, text, _ = self.main("--settings", path)
        self.assertEqual(code, 0)
        name = ls.pathlib.Path(path).name                      # F4: never the absolute local path
        self.assertIn(f"Thresholds: settings from {name}, changed: psu_warn_share = 0.4 (default 0.8).", text)
        self.assertNotIn(self.folder.name, text)
        self.assertIn("setting out of range", text)
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)
        code, text, _ = self.main("--settings", path, "--json")
        data = json.loads(text)
        self.assertEqual((data["settings"]["psu_warn_share"], data["settings_source"]), (0.4, name))
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_default_file_is_found(self) -> None:
        self.write(self.none.name, "[settings]\nshort_margin = 3.0\n")
        data = json.loads(self.main("--json")[1])
        self.assertEqual((data["settings"]["short_margin"], data["settings_source"]), (3.0, self.none.name))
        self.none.unlink()
        data = json.loads(self.main("--json")[1])
        self.assertEqual((data["settings"], data["settings_source"]), (cc.DEFAULTS, "the defaults"))
        self.assertIn("Thresholds: the default settings", self.main()[1])

    def test_bad_file_exits_2_and_changes_nothing(self) -> None:
        bad = self.write("bad.toml", "[settings]\npsu_warn_share = 2\n")
        code, text, err = self.main("--settings", bad)
        self.assertEqual((code, text), (2, ""))
        self.assertIn("psu_warn_share", err)
        good = self.write("good.toml", "[settings]\npsu_warn_share = 0.5\n")
        self.assertEqual(self.main("--settings", good, "--system", "/nonexistent/kitt.toml")[0], 2)
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_unreadable_files_exit_2(self) -> None:
        # F1, NF1: a deep array, bad bytes, an integer too long to read and a missing file all exit 2.
        files = {"deep.toml": b"[settings]\nx = " + b"[" * 5000 + b"]" * 5000 + b"\n",
                 "bytes.toml": b"[settings]\npsu_warn_share = 0.5 \xff\xfe\n",
                 "huge.toml": b"[settings]\nshort_margin = " + b"9" * 5000 + b"\n"}
        for name, data in files.items():
            path = ls.pathlib.Path(self.folder.name) / name
            path.write_bytes(data)
            with self.subTest(name=name):
                code, text, err = self.main("--settings", str(path))
                self.assertEqual((code, text), (2, ""))
                self.assertTrue(err.startswith(f"cirkitt_checks: {name}: "), err)
        code, _, err = self.main("--settings", str(ls.pathlib.Path(self.folder.name) / "missing.toml"))
        self.assertEqual(code, 2)
        self.assertNotIn(self.folder.name, err)                          # F3: strerror, no absolute path

    def test_display_path_in_the_repository(self) -> None:
        # NF2: a file inside the repository is named relative to it.
        self.assertEqual(cc.display_path(ls.pathlib.Path(ls.REPO) / "hardware" / "wiring" / "cirkitt-settings.toml"),
                         "hardware/wiring/cirkitt-settings.toml")

    def test_empty_settings_path_is_refused(self) -> None:
        code, text, err = self.main("--settings", "")
        self.assertEqual((code, text), (2, ""))
        self.assertIn("empty path", err)

    def test_tightening_only_a_fail_value_names_its_warn(self) -> None:
        with self.assertRaises(cc.SettingsError) as caught:
            cc.check_settings({"wire_heat_fail_share": 0.8})
        self.assertIn("set wire_heat_warn_share as well, to 0.8 or lower", str(caught.exception))
        with self.assertRaises(cc.SettingsError) as caught:
            cc.check_settings({"dc_drop_warn_pct": 4.0, "dc_drop_fail_pct": 3.0})
        self.assertNotIn("as well", str(caught.exception))
        # R3-3's mirror case (a WARN loosened alone past its default FAIL) cannot be reached under
        # D-578: every WARN's loose hard limit is at or below its default FAIL, so it is refused first.
        with self.assertRaises(cc.SettingsError) as caught:
            cc.check_settings({"dc_drop_warn_pct": 6.0})
        self.assertIn("outside the limits it can take", str(caught.exception))

    def test_some_settings_can_only_be_tightened(self) -> None:
        # R5-4 (D-578): these defaults sit at the loose end, so the loose hard limit is the default.
        for name in ("short_margin", "resistor_derate", "wire_heat_warn_share", "wire_heat_fail_share"):
            s = cc.SETTING[name]
            with self.subTest(setting=name):
                self.assertEqual(s.hard_high if s.stricter == "lower" else s.hard_low, s.default)

    def test_a_value_just_past_the_loose_end_is_refused(self) -> None:
        # D-578: the loose end of each recommended range is the hard limit; the strict side keeps its own.
        for s in cc.SETTINGS:
            if s.stricter == "none":
                continue
            edge, past = (s.high, s.high * 1.001) if s.stricter == "lower" else (s.low, s.low * 0.999)
            with self.subTest(setting=s.name):
                self.assertEqual(s.hard_high if s.stricter == "lower" else s.hard_low, edge)
                with self.assertRaises(cc.SettingsError):
                    cc.check_settings({s.name: past})
                self.assertEqual(cc.check_settings({s.name: edge})[s.name], edge)
                strict_hard = s.hard_low if s.stricter == "lower" else s.hard_high
                self.assertNotEqual(strict_hard, s.low if s.stricter == "lower" else s.high)

    def test_file_checks(self) -> None:
        bom = self.write("bom.toml", "[settings]\npsu_warn_share = 0.5\n", encoding="utf-8-sig")
        self.assertEqual(cc.load_settings(bom)["psu_warn_share"], 0.5)
        for text in ("[settings]\npsu_warn_share = 0.5\nPSU_WARN_SHARE = 0.6\n",
                     "[settings]\nshort_margin = " + "9" * 400 + "\n"):
            with self.subTest(text=text[:40]), self.assertRaises(cc.SettingsError):
                cc.load_settings(self.write("bad.toml", text))

    def test_led_vf_max_v_is_shown_only(self) -> None:
        report = cc.run_checks(ls.parse_system(bench()), settings={"led_vf_max_v": 3.8})
        flags = [r for r in report.results if r.check == "setting out of range"]
        self.assertEqual(len(flags), 1)
        self.assertIn("shown only; no verdict uses it", flags[0].text)
        self.assertNotIn("strict", flags[0].text)


class RealFileTests(unittest.TestCase):
    def test_todays_file(self) -> None:
        report = cc.run_checks(ls.load_system(), "kitt-system.toml")
        self.assertEqual(report.count(cc.FAIL), 0)
        lamps = [r for r in report.results if r.check == "resistor and LED"]
        self.assertEqual(len(lamps), 1)
        self.assertEqual(lamps[0].verdict, cc.OK)
        self.assertTrue(report.facts_to_record())

    def test_command_line(self) -> None:
        from unittest import mock
        patcher = mock.patch.object(cc, "SETTINGS_FILE", ls.pathlib.Path(ls.REPO) / "no-such-settings.toml")
        patcher.start()
        self.addCleanup(patcher.stop)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(cc.main([]), 0)
        self.assertIn("CANNOT CHECK", out.getvalue())
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cc.main(["--json"])
        data = json.loads(out.getvalue())
        self.assertEqual(set(data["counts"]), set(cc.VERDICTS))

    def test_unreadable_file(self) -> None:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(cc.main(["--system", "/nonexistent/kitt.toml"]), 2)

    def test_fail_exit_status(self) -> None:
        with open(ls.DEFAULT_SYSTEM, "rb") as f:
            data = tomllib.load(f)
        data = copy.deepcopy(data)
        for raw in data["links"]:
            if raw.get("to") == "power_leds":
                raw["resistor_ohm"] = 47.0
        report = cc.run_checks(ls.parse_system(data))
        self.assertEqual(report.count(cc.FAIL), 1)


class CirkittStaticSafetyTests(tlm.StaticSafetyTests):
    """Cirkitt's modules obey the same rules as KITT LINK's viewer: no serial, no command path,
    no device opened."""
    MODULES = ("cirkitt_turnout.py", "cirkitt_wire.py", "cirkitt_checks.py", "cirkitt_model.py", "cirkitt_erc.py", "cirkitt_scene.py",
               "cirkitt_build.py", "cirkitt_inventory.py", "kitt_inventory.py", "cirkitt_edit.py", "cirkitt_toml.py",
               "cirkitt_editor_gui.py", "cirkitt_wirechecks.py", "cirkitt_mna.py", "cirkitt_circuit.py", "cirkitt_anim.py", "cirkitt_scope.py", "cirkitt_dcc.py", "cirkitt_live.py", "cirkitt_test.py", "cirkitt_test_gui.py",
               "cirkitt_gui.py", "cirkitt_usb.py")
    # kitt_inventory.py is the device inventory's module, but KITT LINK imports it through Cirkitt, so it is
    # held to the same view-only rules here.

    def _trees(self):
        import ast
        for name in self.MODULES:
            source = (tlm.PI / name).read_text()
            yield name, source, ast.parse(source)


# cirkitt_usb.py (#278) came to this branch without a merge of main; main names it in MODULES itself, so it is added
# here, off main's lines, and only once.
CirkittStaticSafetyTests.MODULES = tuple(dict.fromkeys(CirkittStaticSafetyTests.MODULES + ("cirkitt_usb.py",)))


class CirkittLaunchSafetyTests(unittest.TestCase):
    """KITT LINK imports cirkitt_gui, so Cirkitt runs inside the viewer process. The viewer's launch check
    (test_link_debug.LaunchSafetyTests) covers only VIEWER_MODULES; this applies the same rules, with the
    same name lists, to Cirkitt's modules. Cirkitt starts no program and signals none: any new start or
    signal needs the owner's say-so."""
    LST = tld.LaunchSafetyTests
    MODULES = CirkittStaticSafetyTests.MODULES

    def calls(self, name: str):
        return self.LST.calls(self, name)

    def test_every_cirkitt_module_is_checked(self) -> None:
        # A new cirkitt_*.py must be added to MODULES, or it would skip the static and launch checks.
        on_disk = {p.name for p in tlm.PI.glob("cirkitt_*.py")}
        self.assertTrue(on_disk)
        self.assertLessEqual(on_disk, set(self.MODULES))

    def test_no_process_starts(self) -> None:
        starts = {(name, fn, func) for name in self.MODULES for fn, func, _ in self.calls(name)
                  if self.LST.last_name(func) in self.LST.STARTERS or func in self.LST.QUALIFIED}
        self.assertEqual(starts, set())

    def test_no_signals(self) -> None:
        signals = {(name, fn, func) for name in self.MODULES for fn, func, _ in self.calls(name)
                   if self.LST.last_name(func) in self.LST.SIGNALLERS}
        self.assertEqual(signals, set())

    def test_no_process_module_imports(self) -> None:
        for name in self.MODULES:
            for node in ast.walk(ast.parse((tlm.PI / name).read_text(encoding="utf-8"))):
                if isinstance(node, ast.Import):
                    found = {a.name for a in node.names} & self.LST.PROCESS_MODULES
                elif isinstance(node, ast.ImportFrom):
                    found = {node.module} & self.LST.PROCESS_MODULES
                else:
                    continue
                self.assertEqual(found, set(), f"{name} imports {found}")


class MainsLinkTests(unittest.TestCase):
    """D-612: the link level marks mains by net, place or volts, for any kind (F6, N2, N5)."""

    def mains_rows(self, data, title):
        report = cc.run_checks(ls.parse_system(data), "bench")
        return [(r.check, r.verdict) for r in report.results if title in r.subject]

    def test_mains_devices_by_place(self) -> None:
        data = bench()
        data["devices"].append(device("strip", "power", 540))
        data["links"] += [link("mains", "strip", net="ac"), link("strip", "lamp", net="ac")]
        self.assertEqual(cc.mains_devices(ls.parse_system(data)), {"mains", "strip", "lamp"})   # the 12 V supply is not

    def test_n5_a_mains_link_tagged_dc_reads_not_checked(self) -> None:
        data = bench()
        data["links"][0].update(net="dc", volts=120.0)
        rows = self.mains_rows(data, "MAINS")
        self.assertIn(("mains", cc.SKIP), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])

    def test_f6_a_logic_link_with_net_ac_is_mains(self) -> None:
        data = bench()
        data["links"][3].update(net="ac")                                       # mega -> lamp, logic
        rows = self.mains_rows(data, "LAMP")
        self.assertIn(("mains", cc.SKIP), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])

    def test_a_link_above_30_v_is_mains_and_keeps_its_fail(self) -> None:
        data = bench()
        data["links"][1].update(volts=48.0, awg=30, length_m=5.0, current_a=3.0)      # psu -> csb1
        rows = self.mains_rows(data, "PSU")
        self.assertIn(("mains", cc.SKIP), rows)
        self.assertIn(cc.FAIL, [v for _c, v in rows])
        self.assertNotIn(cc.OK, [v for _c, v in rows])


class MainsSideReviewTests(unittest.TestCase):
    """#261 review M2: the mains side does not depend on the tags it should catch, nor on supply facts."""

    def rows(self, data, title):
        report = cc.run_checks(ls.parse_system(data), "bench")
        return [(r.check, r.verdict) for r in report.results if title in r.subject]

    def with_strip(self, out_net, **strip):
        data = bench()
        data["devices"].append(device("strip", "power", 540, **strip))
        data["links"] += [link("mains", "strip", net="ac"),
                          link("strip", "lamp", net=out_net, awg=18, length_m=1.0, current_a=1.0)]
        return data

    def test_l10_a_strip_out_link_tagged_dc_never_reads_ok(self) -> None:
        rows = self.rows(self.with_strip("dc"), "STRIP")
        self.assertIn(("mains side", cc.CANNOT), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])

    def test_l2_an_outlet_with_supply_a_is_still_mains(self) -> None:
        data = self.with_strip("ac")
        data["devices"][0]["supply_a"] = 15.0
        self.assertEqual(cc.mains_devices(ls.parse_system(data)), {"mains", "strip", "lamp"})

    def test_l2b_an_outlet_with_supply_v_120_is_mains_whatever_its_tags(self) -> None:
        data = bench()
        data["devices"][0]["supply_v"] = 120.0
        data["links"][0]["net"] = "dc"
        self.assertEqual(cc.mains_devices(ls.parse_system(data)), {"mains"})         # the 12 V PSU stops it
        rows = self.rows(data, "MAINS")
        self.assertIn(("mains", cc.SKIP), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])

    def test_l3_a_controller_kind_relay_on_mains_is_mains(self) -> None:
        data = bench()
        data["devices"].append(device("relay", "controller", 540))
        data["links"] += [link("mains", "relay"), link("relay", "lamp", awg=18, length_m=1.0, current_a=1.0)]
        rows = self.rows(data, "RELAY")
        self.assertIn(("mains", cc.SKIP), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])

    def test_the_mains_marker(self) -> None:
        data = bench()
        data["devices"].append(device("box", "output", 540, mains=True))
        data["links"].append(link("box", "lamp", net="dc", awg=18, length_m=1.0, current_a=1.0))
        self.assertIn("box", cc.mains_devices(ls.parse_system(data)))
        self.assertIn(("mains", cc.SKIP), self.rows(data, "BOX"))
        data["devices"][-1]["mains"] = "yes"
        with self.assertRaises(ls.SystemError_):
            ls.parse_system(data)

    def test_a_supply_on_mains_with_no_supply_v_is_cannot_never_ok(self) -> None:
        data = self.with_strip("dc", supply_a=2.0)
        rows = self.rows(data, "STRIP -> LAMP")
        self.assertIn(("mains side", cc.CANNOT), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])
        data["devices"][-1]["supply_v"] = 12.0                                           # recorded: checked again
        rows = self.rows(data, "STRIP -> LAMP")
        self.assertNotIn(("mains side", cc.CANNOT), rows)
        self.assertIn(cc.OK, [v for _c, v in rows])


class Round3MainsTests(unittest.TestCase):
    """#261 round 3 F5, F8."""

    def test_f5_volts_on_a_strip_out_link_do_not_clear_it(self) -> None:
        data = bench()
        data["devices"].append(device("strip", "power", 540))
        data["links"] += [link("mains", "strip", net="ac"),
                          link("strip", "lamp", net="dc", volts=12.0, awg=18, length_m=1.0, current_a=1.0)]
        rows = [(r.check, r.verdict) for r in cc.run_checks(ls.parse_system(data)).results if "STRIP -> LAMP" in r.subject]
        self.assertIn(("mains side", cc.CANNOT), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])

    def test_f8_the_fact_asked_for_is_where_the_doubt_starts(self) -> None:
        data = bench()
        del data["devices"][1]["supply_v"]                                  # psu: supply_a only, fed from mains
        found = [r for r in cc.run_checks(ls.parse_system(data)).results if r.check == "mains side" and "TRACK" in r.subject]
        self.assertTrue(found)
        self.assertTrue(all(m.startswith("PSU: its output voltage") for r in found for m in r.missing))


class Round4MainsTests(unittest.TestCase):
    def test_the_walk_up_follows_only_unsure_feeds(self) -> None:
        data = bench()
        del data["devices"][1]["supply_v"]                                  # psu: unsure
        data["devices"].append(device("psu2", "power", 540, supply_v=12.0, supply_a=3.0))
        data["links"] += [link("mains", "psu2", net="ac"), link("psu2", "csb1", net="dc")]
        found = [r for r in cc.run_checks(ls.parse_system(data)).results if r.check == "mains side" and "TRACK" in r.subject]
        self.assertTrue(found)
        self.assertTrue(all(m.startswith("PSU: its output voltage") for r in found for m in r.missing))


FULL_LINK = {"awg": 22, "length_m": 1.0, "current_a": 3.0}      # enough facts for a link's OK rows


class Round8MainsTests(unittest.TestCase):
    """#261 round 8 R261-B2: a device that an ac link leaves is mains-side whatever feeds it, and a recorded low
    supply passes no mains on over its own dc output."""

    def sides(self, devices, links):
        data = bench()
        data["devices"] += [device(i, k, 540 + 80 * n, **o) for n, (i, k, o) in enumerate(devices)]
        data["links"] += [link(a, b, **o) for a, b, o in links]
        self.system = ls.parse_system(data)
        self.data = data
        return cc.mains_sides(self.system)

    def reason(self, src, dst):
        return cc.mains_reason(self.system, next(l for l in self.system.links if (l.src, l.dst) == (src, dst)))

    def rows(self, title):
        return [(r.check, r.verdict) for r in cc.run_checks(self.system).results if title in r.subject]

    def test_b2_a_fed_outlet_is_still_mains(self) -> None:
        for devices, extra in (([("panel", "power", {})], ("panel", "mains", {})), ([("panel", "power", {})], ("panel", "mains", {"net": "dc"})),
                               ([], ("psu", "mains", {"net": "ac"})), ([], ("psu", "mains", {}))):
            strip = [("strip", "power", {}), ("fan", "output", {})]
            mains, unsure = self.sides(devices + strip, [extra, ("mains", "strip", {"net": "ac"}),
                                                         ("strip", "fan", {"net": "dc", "volts": 5.0, "awg": 18, "length_m": 1.0, "current_a": 1.0})])
            self.assertIn("mains", mains, extra)
            self.assertIn("strip", unsure, extra)
            self.assertNotIn(cc.OK, [v for _c, v in self.rows("STRIP -> FAN")], extra)
            self.assertIn(("mains side", cc.CANNOT), self.rows("STRIP -> FAN"), extra)

    def test_b2_a_psu_with_its_ac_return_drawn_still_checks_its_dc_output(self) -> None:
        mains, unsure = self.sides([], [("psu", "mains", {"net": "ac"})])
        self.assertNotIn("csb1", mains | unsure)
        self.assertEqual(self.reason("psu", "csb1"), "")

    def test_b2_an_inverter_is_mains_and_its_battery_side_is_not(self) -> None:
        # The battery side is the dc link straight from the 12 V supply (N261-1: with an e-stop between them the
        # link into the inverter is mains by its place again, Round9MainsTests).
        mains, _unsure = self.sides([("inv", "power", {}), ("fan", "output", {})],
                                    [("psu", "inv", {"net": "dc", **FULL_LINK}), ("inv", "fan", {"net": "ac"})])
        self.assertLessEqual({"inv", "fan"}, mains)
        self.assertEqual(self.reason("psu", "inv"), "")
        self.assertEqual(self.rows("PSU -> INV"), [("wire current", cc.OK), ("voltage drop", cc.OK)])
        self.assertEqual(self.reason("inv", "fan"), "net ac")

    def test_b2_only_a_recorded_low_supply_clears_a_dc_feed(self) -> None:
        for devices, links in (([("box", "power", {})], []),                                       # nothing feeds it
                               ([("box", "power", {"supply_a": 2.0})], [("mains", "box", {"net": "ac"})]),  # not recorded
                               ([("box", "power", {})], [("psu", "box", {"net": "dc"}), ("mains", "box", {})])):
            self.sides(devices + [("relay", "controller", {}), ("fan", "output", {})],
                       links + [("box", "relay", {"net": "dc"}), ("relay", "fan", {"net": "ac"})])
            self.assertIn("on the mains side", self.reason("box", "relay"), links)
        self.sides([("relay", "controller", {}), ("fan", "output", {})],
                   [("psu", "relay", {"net": "dc", "volts": 120.0}), ("relay", "fan", {"net": "ac"})])
        self.assertIn("120 V", self.reason("psu", "relay"))

    def test_b2_a_strip_with_a_usb_supply(self) -> None:
        mains, unsure = self.sides([("strip", "power", {"supply_v": 5.0}), ("fan", "output", {}), ("hub", "controller", {}),
                                    ("box", "output", {})],
                                   [("mains", "strip", {"net": "ac"}), ("strip", "fan", {"net": "ac"}), ("strip", "hub", {"net": "dc"}),
                                    ("strip", "box", {})])
        self.assertLessEqual({"strip", "fan"}, mains)
        self.assertNotIn("hub", mains | unsure)
        self.assertIn("box", unsure)                                                # an untagged link: USB or mains?
        self.assertIn(("mains side", cc.CANNOT), self.rows("STRIP -> BOX"))
        self.assertIn("net (dc for its 5 V output, or ac for its mains one)", cc.mains_unsure_facts(self.system, "box", (mains, unsure))[0])


class Round9MainsTests(unittest.TestCase):
    """#261 round 9 (Ron XXIII review at 64fb238). N261-1: a mains-side device's feed is off mains by its place
    only when it is a dc power link straight from a supply that itself records a low supply_v. N261-2: the edges
    of that exemption and of a low supply's own output."""

    sides = Round8MainsTests.sides
    reason = Round8MainsTests.reason
    rows = Round8MainsTests.rows
    DC = {"net": "dc", **FULL_LINK}

    def mains_never_ok(self, src, dst, at, msg=None):
        self.assertEqual(self.reason(src, dst), f"on the mains side, at {at}", msg)
        rows = self.rows(f"{src.upper()} -> {dst.upper()}")
        self.assertIn(("mains", cc.SKIP), rows, msg)
        self.assertNotIn(cc.OK, [v for _c, v in rows], msg)

    def test_n1_a_relay_or_inverter_output_tagged_dc_is_mains_by_its_place(self) -> None:
        # The 12 V supply feeds the relay; the relay's own output goes on to a device marked mains = true. No
        # mains feed of the relay is recorded and the output is mis-tagged dc: the tag is what the place catches.
        # Round 10 (ruling 3): a device of kind power that draws nothing may be a fuse or an e-stop, so the inverter
        # here records its draw, as a relay or an inverter does; without it the link is held in doubt, never OK
        # (Round10ThroughTests).
        for ident, kind, facts in (("relay", "output", {}), ("inv", "power", {"draw_a": 2.0})):
            self.sides([(ident, kind, facts), ("load", "output", {"mains": True})],
                       [("psu", ident, self.DC), (ident, "load", self.DC)])
            self.mains_never_ok(ident, "load", "LOAD", ident)
            self.assertEqual(self.reason("psu", ident), "", ident)                 # the coil or battery side
            self.assertEqual(self.rows(f"PSU -> {ident.upper()}"), [("wire current", cc.OK), ("voltage drop", cc.OK)])

    def test_n1_anything_between_the_supply_and_the_mains_side_device_ends_the_exemption(self) -> None:
        # psu -> stop -> inv: the e-stop records no voltage of its own, so what leaves it never reads OK. Round 10
        # (ruling 3): it is held in doubt, CANNOT CHECK, not called mains (Round10ThroughTests has the edges).
        self.sides([("stop", "power", {}), ("inv", "power", {}), ("fan", "output", {})],
                   [("psu", "stop", self.DC), ("stop", "inv", self.DC), ("inv", "fan", {"net": "ac"})])
        self.assertEqual(self.reason("stop", "inv"), "")
        self.assertEqual(self.rows("STOP -> INV"), [("mains side", cc.CANNOT)])
        self.assertEqual(self.reason("psu", "stop"), "")
        # The CSB1 behind the 12 V supply, into a 48 V supply (mains-side by its voltage).
        self.sides([("d2", "power", {"supply_v": 48.0})], [("csb1", "d2", self.DC)])
        self.mains_never_ok("csb1", "d2", "D2")
        # A second supply in the chain that records no voltage does not vouch for it either.
        self.sides([("box", "power", {"supply_a": 2.0}), ("inv", "power", {}), ("fan", "output", {})],
                   [("psu", "box", self.DC), ("box", "inv", self.DC), ("inv", "fan", {"net": "ac"})])
        self.mains_never_ok("box", "inv", "INV")

    def test_n1_a_low_supply_on_the_mains_side_keeps_its_own_dc_link_into_a_mains_side_device(self) -> None:
        # Round 8 choice 2 stands: a strip recording 5 V (its USB port) feeds a relay module's coil over dc.
        self.sides([("strip", "power", {"supply_v": 5.0}), ("relay", "controller", {}), ("fan", "output", {})],
                   [("mains", "strip", {"net": "ac"}), ("strip", "relay", self.DC), ("relay", "fan", {"net": "ac"})])
        self.assertEqual(self.reason("strip", "relay"), "")
        self.assertEqual([c for c, _v in self.rows("STRIP -> RELAY")], ["wire current", "voltage drop"])    # checked

    def test_n2_only_a_dc_power_link_from_the_low_supply_is_exempt(self) -> None:
        for tags in ({}, {"net": "dcc"}, {"kind": "logic", "net": "dc"}, {"kind": "logic", "net": "dcc"}):   # L1
            self.sides([("inv", "power", {}), ("fan", "output", {})], [("psu", "inv", tags), ("inv", "fan", {"net": "ac"})])
            self.assertEqual(self.reason("psu", "inv"), "on the mains side, at INV", tags)

    def test_n2_a_low_supply_on_the_mains_side_has_only_its_low_dc_power_links_as_its_output(self) -> None:
        strip = [("strip", "power", {"supply_v": 5.0}), ("fan", "output", {}), ("hub", "controller", {})]
        base = [("mains", "strip", {"net": "ac"}), ("strip", "fan", {"net": "ac"})]
        mains, unsure = self.sides(strip, base + [("strip", "hub", {"net": "dc", "volts": 120.0, **FULL_LINK})])       # L6
        self.assertIn("hub", mains)
        self.mains_never_ok("strip", "hub", "STRIP")
        for net in ("dc", "dcc"):                                                                           # L7
            mains, unsure = self.sides(strip, base + [("strip", "hub", {"kind": "logic", "net": net})])
            self.assertEqual(self.reason("strip", "hub"), "on the mains side, at STRIP", net)
        mains, unsure = self.sides(strip, base + [("strip", "hub", {"net": "dc", "volts": 30.0})])           # 30 V is low
        self.assertNotIn("hub", mains | unsure)
        self.assertEqual(self.reason("strip", "hub"), "")
        strip[0][2]["mains"] = True                          # marked mains = true: its supply_v does not make it low
        mains, unsure = self.sides(strip, base + [("strip", "hub", {"net": "dc"})])
        self.assertEqual(self.reason("strip", "hub"), "on the mains side, at STRIP")


REG_FACTS = {"regulator_v": 5.0, "regulator_w": 4.0, "regulator_vin_max": 15.0, "regulator_vin_low": 7.0,
             "regulator_vin_high": 12.0, "regulator_dropout_v": 1.3, "regulator_a": 0.8}


class Round10Tests(unittest.TestCase):
    """#261 round 10 (Ron XXIII final review at 1ad687c, on main's regulator rows). Z261-1: a board's regulator
    rows do not read OK on a feed link that is mains or may be. Z261-2: a power link into a device in doubt reads
    CANNOT CHECK. The same for a supply's load row, found beside them."""

    sides = Round8MainsTests.sides
    reason = Round8MainsTests.reason
    rows = Round8MainsTests.rows
    DC = {"net": "dc", **FULL_LINK}
    FEED = {"net": "dc", "volts": 9.0, "into": "regulator", "awg": 22, "length_m": 1.0, "current_a": 0.5}
    NO_VOLTS = {k: v for k, v in FEED.items() if k != "volts"}

    def board(self, devices, links, **facts):
        self.sides(devices + [("brd", "controller", {**REG_FACTS, **facts})], links)
        return {r.check: r for r in cc.run_checks(self.system).results if r.subject == "BRD"}

    # Z261-1
    def test_z1_a_regulator_fed_over_a_mains_link_never_reads_ok(self) -> None:
        rows = self.board([("rly", "output", {"mains": True})], [("rly", "brd", self.FEED)])
        self.assertEqual(self.reason("rly", "brd"), "on the mains side, at RLY")
        for check in ("regulator input", "regulator current", "regulator heat", "regulated rail"):
            self.assertEqual(rows[check].verdict, cc.CANNOT, check)
            self.assertIn("this link is mains (on the mains side, at RLY)", rows[check].missing[-1], check)
            self.assertTrue(rows[check].missing[-1].startswith("P4 RLY -> BRD"), rows[check].missing)
        self.assertIn("RLY gives 9 V: within the recommended 7 to 12 V", rows["regulator input"].text)   # the same fact
        self.assertIn("Not read as OK", rows["regulator input"].text)
        # Mains by its volts: 48 V into a regulator that takes 60 V.
        rows = self.board([("box", "power", {})], [("box", "brd", {**self.FEED, "volts": 48.0})],
                          regulator_vin_max=60.0, regulator_vin_high=50.0, regulator_w=80.0)
        self.assertEqual(self.reason("box", "brd"), "48 V, above 30 V")
        self.assertEqual({c: r.verdict for c, r in rows.items()},
                         {"regulator input": cc.CANNOT, "regulator heat": cc.CANNOT, "regulator current": cc.CANNOT,
                          "regulated rail": cc.CANNOT})
        self.assertIn("this link is mains (48 V, above 30 V)", rows["regulator input"].missing[-1])

    def test_z1_a_regulator_fed_from_a_device_in_doubt_never_reads_ok(self) -> None:
        rows = self.board([("box", "power", {"supply_a": 2.0})], [("mains", "box", {"net": "ac"}), ("box", "brd", self.FEED)])
        self.assertIn(("mains side", cc.CANNOT), self.rows("BOX -> BRD"))
        fact = "BOX: its output voltage (supply_v), or mains = true if it passes mains on"
        for check in ("regulator input", "regulator current", "regulator heat", "regulated rail"):
            self.assertEqual(rows[check].verdict, cc.CANNOT, check)
            self.assertIn(fact, rows[check].missing, check)
        # The rail rows of a supply on USB or the 5V pin, the same.
        for into in ("usb", "5v"):
            rows = self.board([("box", "power", {"supply_a": 2.0})],
                              [("mains", "box", {"net": "ac"}), ("box", "brd", {**self.FEED, "volts": 5.0, "into": into})])
            self.assertEqual((rows["rail voltage"].verdict, rows["regulated rail"].verdict), (cc.CANNOT, cc.CANNOT), into)
            self.assertIn(fact, rows["rail voltage"].missing, into)
            self.assertIn("BOX puts 5 V on", rows["rail voltage"].text, into)

    def test_z1_fail_and_warn_rows_of_a_held_feed_stay(self) -> None:
        doubt = [("mains", "box", {"net": "ac"})]
        rows = self.board([("box", "power", {"supply_a": 2.0})], doubt + [("box", "brd", {**self.FEED, "volts": 24.0})])
        self.assertEqual(rows["regulator input"].verdict, cc.FAIL)                           # above the 15 V maximum
        rows = self.board([("box", "power", {"supply_a": 2.0})], doubt + [("box", "brd", {**self.FEED, "volts": 13.0})],
                          regulator_w=1.0, regulator_a=0.3)
        self.assertEqual({c: r.verdict for c, r in rows.items()},
                         {"regulator input": cc.WARN, "regulator heat": cc.WARN, "regulator current": cc.WARN,
                          "regulated rail": cc.CANNOT})
        self.assertNotIn("Not read as OK", rows["regulator heat"].text)                      # a WARN row is not reworded
        rows = self.board([("box", "power", {"supply_a": 2.0})], doubt + [("box", "brd", {**self.FEED, "volts": 12.0, "into": "5v"})])
        self.assertEqual(rows["rail voltage"].verdict, cc.FAIL)
        rows = self.board([("box", "power", {"supply_a": 2.0}), ("p5", "power", {"supply_v": 5.0})],
                          doubt + [("box", "brd", {**self.FEED, "volts": 5.0, "into": "5v"}), ("p5", "brd", {**self.DC, "into": "usb"})])
        self.assertEqual(rows["regulated rail"].verdict, cc.WARN)                            # two supplies on the rail
        rail = [(r.text.split(" ")[0], r.verdict) for r in cc.run_checks(self.system).results if r.check == "rail voltage"]
        self.assertEqual(rail, [("P5", cc.OK), ("BOX", cc.CANNOT)])                          # each by its own feed

    def test_z1_a_clean_feed_still_reads_ok(self) -> None:
        ok = {"regulator input": cc.OK, "regulator heat": cc.OK, "regulator current": cc.OK, "regulated rail": cc.OK}
        rows = self.board([], [("psu", "brd", self.FEED)])
        self.assertEqual({c: r.verdict for c, r in rows.items()}, ok)
        self.assertNotIn("Not read as OK", rows["regulator input"].text)
        # The doubt cleared by the fact the row asked for: supply_v on the box.
        rows = self.board([("box", "power", {"supply_v": 9.0, "supply_a": 2.0})],
                          [("mains", "box", {"net": "ac"}), ("box", "brd", self.NO_VOLTS)])
        self.assertEqual({c: r.verdict for c, r in rows.items()}, ok)
        rows = self.board([("usb5", "power", {"supply_v": 5.0})], [("usb5", "brd", {**self.DC, "current_a": 0.5, "into": "usb"})])
        self.assertEqual({c: r.verdict for c, r in rows.items()}, {"rail voltage": cc.OK, "regulated rail": cc.OK})
        # The one exemption a link into a mains-side device has (N261-1): a dc link straight from a recorded low
        # supply is checked, and so are the regulator rows it feeds, though the board has an ac link out.
        rows = self.board([("fan", "output", {})], [("psu", "brd", self.NO_VOLTS), ("brd", "fan", {"net": "ac"})],
                          regulator_w=8.0)
        self.assertIn("brd", cc.mains_devices(self.system))
        self.assertEqual({c: r.verdict for c, r in rows.items()}, ok)

    def test_z1_the_rail_row_rests_on_every_power_link_into_the_board(self) -> None:
        # A clean 5 V supply on USB and an ac link into the same board: the USB row is the supply's own, the rail
        # row would say "no supplies back-feed each other" with a mains link left out of it.
        rows = self.board([("usb5", "power", {"supply_v": 5.0})],
                          [("usb5", "brd", {**self.DC, "current_a": 0.5, "into": "usb"}), ("mains", "brd", {"net": "ac"})])
        self.assertEqual(rows["rail voltage"].verdict, cc.OK)
        self.assertEqual(rows["regulated rail"].verdict, cc.CANNOT)
        self.assertIn("MAINS -> BRD", rows["regulated rail"].missing[-1])
        self.assertIn("this link is mains (net ac)", rows["regulated rail"].missing[-1])

    def test_s1_the_usb_isolator_list_and_the_mains_sets_never_take_each_others_place(self) -> None:
        """#278 hands check_regulator the USB links with no isolator (bare), this PR the mains sets (sides): each row
        needs its own list. With exactly two bare links, bare could pass for the two mains sets."""
        from services.pi_services import cirkitt_usb as cu
        self.assertRaises(TypeError, cc.check_regulator, None, None, None, (set(), set()))       # sides by name only
        self.assertRaises(TypeError, cc.check_supply, None, None, (set(), set()))
        pi = [("pi", "controller", {"supply_v": 5.0}), ("pi2", "controller", {"supply_v": 5.0})]
        usb = {**self.DC, "current_a": 0.5, "into": "usb"}
        doubt = ("mains", "box", {"net": "ac"})
        for pis in (1, 2):
            rows = self.board([("box", "power", {"supply_a": 2.0})] + pi[:pis],
                              [doubt, ("box", "brd", self.FEED)] + [(d[0], "brd", usb) for d in pi[:pis]], part="arduino-mega-2560")
            bare = cu.bare_links(self.system)
            self.assertEqual(len(bare), pis)
            # The mains sets: the feed from the box in doubt. The bare links: the rail fed by the Pi's USB.
            fact = "BOX: its output voltage (supply_v), or mains = true if it passes mains on"
            self.assertEqual((rows["regulator input"].verdict, rows["rail voltage"].verdict), (cc.CANNOT, cc.CANNOT), pis)
            self.assertIn(fact, rows["regulator input"].missing, pis)
            self.assertIn("no USB isolator recorded", rows["rail voltage"].text, pis)
            self.assertNotIn(fact, rows["rail voltage"].missing, pis)
            # The run's own list is the one used, by name or in its place, and the answer is the same without it.
            brd = self.system.devices["brd"]
            sides = cc.mains_sides(self.system)
            texts = lambda found: [(r.check, r.verdict, r.text) for r in found]
            self.assertEqual(texts(cc.check_regulator(self.system, brd, bare, sides=sides)), texts(cc.check_regulator(self.system, brd)))
            with mock.patch.object(cu, "bare_links", side_effect=AssertionError("read again")):
                cc.check_regulator(self.system, brd, bare, sides=sides)
            rail = [r for r in cc.check_regulator(self.system, brd, [], sides=sides) if r.check == "rail voltage"]
            self.assertEqual({r.verdict for r in rail}, {cc.OK})                               # what bare decides
            regs = [r for r in cc.check_regulator(self.system, brd, bare, sides=(set(), set())) if r.check == "regulator input"]
            self.assertEqual([r.verdict for r in regs], [cc.OK])                                 # what sides decides

    def test_s1_a_boosters_trip_row_never_reads_ok_beside_a_load_that_is_mains_or_in_doubt(self) -> None:
        """#278's row says that everything else on the supply is counted: not while a load is on a link tagged ac
        (left out of the sum) or on a link that is mains or in doubt."""
        def trip(devices=(), links=(), draw=0.2, volts=15.0):
            self.system = ls.parse_system({"schema_version": 1, "title": "t", "width": 900, "height": 900, "devices": [
                device("psu", "power", 60, supply_v=volts, supply_a=5.0), device("boost", y=120, dcc_source=True, draw_a=draw),
                device("trk", "track", 180), device("fan", "output", 240, draw_a=0.1),
                *[device(i, k, 300 + 60 * n, **f) for n, (i, k, f) in enumerate(devices)]],
                "links": [link("psu", "boost", net="dc"), link("boost", "trk", net="dcc", trip_a=3.0, output="A")]
                + [link(a, b, **f) for a, b, f in links]})
            rows = [r for r in cc.run_checks(self.system).results if r.check == "supply vs trip current"]
            self.assertEqual(len(rows), 1)
            return rows[0]
        fuse = ("fuse", "power", {})
        self.assertEqual(trip().verdict, cc.OK)
        self.assertEqual(trip(links=[("psu", "fan", {"net": "dc", "current_a": 0.1})]).verdict, cc.OK)
        self.assertEqual(trip([fuse], [("psu", "fuse", {"net": "dc"}), ("fuse", "fan", {"net": "dc", "current_a": 0.1})]).verdict, cc.OK)
        # A mains load elsewhere, behind a supply of its own, says nothing about this one.
        self.assertEqual(trip([("mains", "power", {})], [("mains", "psu", {"net": "ac"})]).verdict, cc.OK)
        for devices, links, fact in (
                ([], [("psu", "fan", {"net": "ac", "current_a": 3.0})], "PSU -> FAN"),                    # left out of the sum
                ([fuse, ("lamp", "output", {})], [("psu", "fuse", {"net": "dc"}), ("fuse", "fan", {"net": "dc", "current_a": 0.1}),
                                                   ("fuse", "lamp", {"net": "ac", "current_a": 3.0})], "FUSE -> LAMP"),   # and behind a fuse
                ([], [("psu", "fan", {"net": "dc", "volts": 48.0, "current_a": 0.1})], "48 V, above 30 V"),
                ([("mains", "power", {}), ("strip", "power", {}), fuse, ("ld", "output", {"draw_a": 0.1})],
                 [("mains", "strip", {"net": "ac"}), ("strip", "ld", {"net": "dc", "current_a": 0.1}), ("psu", "fuse", {"net": "dc"}),
                  ("fuse", "ld", {"net": "dc", "current_a": 0.1})], "STRIP: its output voltage (supply_v)")):      # in doubt
            row = trip(devices, links)
            self.assertEqual(row.verdict, cc.CANNOT, (fact, row))
            self.assertIn("Not read as OK: a power link on this supply is mains or may be mains", row.text, fact)
            self.assertTrue(any(fact in m for m in row.missing), (fact, row.missing))
        row = trip(links=[("psu", "fan", {"net": "ac", "current_a": 3.0})], draw=2.5)                      # 5.5 A of 5 A
        self.assertEqual((row.verdict, "Not read as OK" in row.text), (cc.WARN, False))

    # A supply's load row, beside Z261-1
    def test_e_a_supply_load_row_never_reads_ok_on_a_link_that_is_mains_or_in_doubt(self) -> None:
        load = lambda title: {r.check: r for r in cc.run_checks(self.system).results if r.subject == title}["supply load"]
        self.sides([("ups", "power", {"supply_a": 5.0}), ("fan", "output", {})],
                   [("mains", "ups", {"net": "ac"}), ("ups", "fan", self.DC)])
        self.assertEqual(load("UPS").verdict, cc.CANNOT)                                     # 3 A of 5 A, in doubt
        self.assertIn("3.00 A of 5.00 A (60%). Not read as OK", load("UPS").text)
        self.assertIn("UPS: its output voltage (supply_v), or mains = true if it passes mains on", load("UPS").missing)
        self.assertEqual(load("PSU").verdict, cc.OK)                                         # the bench's own 12 V supply
        self.sides([("ups", "power", {"supply_a": 2.0}), ("fan", "output", {})],
                   [("mains", "ups", {"net": "ac"}), ("ups", "fan", self.DC)])
        self.assertEqual(load("UPS").verdict, cc.FAIL)                                       # 3 A of 2 A stays FAIL
        self.sides([("s48", "power", {"supply_v": 48.0, "supply_a": 5.0}), ("fan", "output", {})], [("s48", "fan", self.DC)])
        self.assertEqual(load("S48").verdict, cc.CANNOT)
        self.assertIn("this link is mains (on the mains side, at S48)", load("S48").missing[0])
        # A strip recording 5 V with an ac link out: the total leaves the mains load out.
        self.sides([("strip", "power", {"supply_v": 5.0, "supply_a": 5.0}), ("fan", "output", {}), ("hub", "output", {})],
                   [("mains", "strip", {"net": "ac"}), ("strip", "fan", {"net": "ac"}), ("strip", "hub", self.DC)])
        self.assertEqual(load("STRIP").verdict, cc.CANNOT)
        self.assertIn("STRIP -> FAN", load("STRIP").missing[0])
        self.assertEqual([c for c, _v in self.rows("STRIP -> HUB")], ["wire current", "voltage drop"])   # its own row: checked
        # A link from the 12 V supply into a device in doubt (Z261-2), tagged dcc: the supply's total rests on it.
        self.sides([("ups", "power", {"supply_a": 5.0})], [("mains", "ups", {"net": "ac"}), ("psu", "ups", {"net": "dcc", **FULL_LINK, "current_a": 0.5})])
        self.assertEqual(load("PSU").verdict, cc.CANNOT)

    # Z261-3: the 30 V bound of a low supply (mutants Z-LS-anyv, Z-LS-edge)
    def test_z3_a_supply_above_30_v_is_no_low_supply_whatever_volts_its_link_records(self) -> None:
        lamp = {"kind": "logic", "volts": 5.0, "resistor_ohm": 220.0, "pin_limit_a": 0.02}
        for volts in (48.0, 30.5):
            mains, _unsure = self.sides([("src", "power", {"supply_v": volts}), ("rb", "controller", {}), ("ind", "output", {})],
                                        [("src", "rb", {**self.DC, "volts": 12.0}), ("rb", "ind", lamp)])
            self.assertLessEqual({"src", "rb"}, mains, volts)
            for title in ("SRC -> RB", "RB -> IND"):
                self.assertIn(("mains", cc.SKIP), self.rows(title), (volts, title))
                self.assertNotIn(cc.OK, [v for _c, v in self.rows(title)], (volts, title))
        mains, unsure = self.sides([("src", "power", {"supply_v": 30.0}), ("rb", "controller", {}), ("ind", "output", {})],
                                   [("src", "rb", {**self.DC, "volts": 12.0}), ("rb", "ind", lamp)])
        self.assertFalse({"src", "rb"} & (mains | unsure))
        self.assertEqual(self.rows("SRC -> RB"), [("wire current", cc.OK), ("voltage drop", cc.OK)])

    # Z261-2
    def test_z2_a_power_link_into_a_device_in_doubt_reads_cannot_check(self) -> None:
        for doubt in ([("strip", "power", {})], [("strip", "power", {"supply_a": 5.0})]):
            mains, unsure = self.sides(doubt + [("rly", "output", {}), ("ld", "output", {})],
                                       [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "rly", self.DC),
                                        ("rly", "ld", self.DC)])
            self.assertLessEqual({"strip", "ld"}, unsure)
            self.assertNotIn("rly", mains | unsure)
            self.assertEqual(self.rows("RLY -> LD"), [("mains side", cc.CANNOT)])
            row = next(r for r in cc.run_checks(self.system).results if "RLY -> LD" in r.subject)
            self.assertEqual(row.text, cc.MAINS_INTO_TEXT)
            self.assertEqual(row.missing, ["STRIP: its output voltage (supply_v), or mains = true if it passes mains on"])
            self.assertEqual(self.rows("PSU -> RLY"), [("wire current", cc.OK), ("voltage drop", cc.OK)])   # not held
        # Its FAIL row stays: 3 A on 30 AWG.
        self.sides([("strip", "power", {}), ("ld", "output", {})],
                   [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("csb1", "ld", {**self.DC, "awg": 30})])
        self.assertIn(("wire current", cc.FAIL), self.rows("CSB1 -> LD"))
        self.assertIn(("mains side", cc.CANNOT), self.rows("CSB1 -> LD"))
        self.assertNotIn(cc.OK, [v for _c, v in self.rows("CSB1 -> LD")])

    def test_z2_only_a_dc_link_straight_from_a_recorded_low_supply_is_exempt(self) -> None:
        base = [("mains", "ups", {"net": "ac"}), ("ups", "ld", self.DC)]
        devices = [("ups", "power", {"supply_a": 5.0}), ("ld", "output", {})]
        self.sides(devices, base + [("psu", "ld", self.DC)])
        self.assertEqual(self.rows("PSU -> LD"), [("wire current", cc.OK), ("voltage drop", cc.OK)])
        for tags in ({**FULL_LINK}, {**self.DC, "net": "dcc"}, {**self.DC, "kind": "logic"}):
            self.sides(devices, base + [("psu", "ld", tags)])
            rows = self.rows("PSU -> LD")
            self.assertIn(("mains side", cc.CANNOT), rows, tags)
            self.assertNotIn(cc.OK, [v for _c, v in rows], tags)
        for source in ({"supply_a": 3.0}, {"supply_v": 12.0, "mains": True}, {"supply_v": 30.5}, {}):
            self.sides(devices + [("src", "power", source)], base + [("src", "ld", self.DC)])
            rows = self.rows("SRC -> LD")
            self.assertTrue({("mains side", cc.CANNOT), ("mains", cc.SKIP)} & set(rows), source)
            self.assertNotIn(cc.OK, [v for _c, v in rows], source)
        self.sides(devices + [("src", "power", {"supply_v": 30.0})], base + [("src", "ld", self.DC)])    # 30 V is low
        self.assertEqual(self.rows("SRC -> LD"), [("wire current", cc.OK), ("voltage drop", cc.OK)])
        # A logic link is not held, in or out (README, Limits).
        self.sides(devices, base + [("mega", "ld", {"kind": "logic", "volts": 5.0, "resistor_ohm": 220.0, "pin_limit_a": 0.02})])
        self.assertEqual(self.rows("MEGA -> LD"), [("resistor and LED", cc.OK)])


class Round10ThroughTests(unittest.TestCase):
    """#261 round 10, Ron's ruling 3: a fuse holder, a switch or an e-stop drawn as a system device between a low
    supply and a mains-side device. The link that enters the mains-side device reads CANNOT CHECK naming what is
    missing: not NOT CHECKED (it is not shown to be mains) and never OK. What the files show on mains stays mains."""

    sides = Round8MainsTests.sides
    reason = Round8MainsTests.reason
    rows = Round8MainsTests.rows
    DC = Round10Tests.DC
    RELAY = [("fuse", "power", {}), ("rly", "controller", {}), ("fan", "output", {})]
    LINKS = [("psu", "fuse", DC), ("fuse", "rly", DC), ("rly", "fan", {"net": "ac"})]

    def held(self, src="fuse", dst="rly", msg=None):
        """The link reads the through row and nothing else; returns that row."""
        self.assertEqual(self.reason(src, dst), "", msg)
        self.assertEqual(self.rows(f"{src.upper()} -> {dst.upper()}"), [("mains side", cc.CANNOT)], msg)
        return next(r for r in cc.run_checks(self.system).results if f"{src.upper()} -> {dst.upper()}" in r.subject)

    def mains(self, src="fuse", dst="rly", msg=None):
        self.assertIn("on the mains side, at ", self.reason(src, dst), msg)
        rows = self.rows(f"{src.upper()} -> {dst.upper()}")
        self.assertIn(("mains", cc.SKIP), rows, msg)
        self.assertNotIn(cc.OK, [v for _c, v in rows], msg)

    def test_r3_a_fuse_or_an_e_stop_before_a_mains_side_device_reads_cannot_check(self) -> None:
        mains, unsure = self.sides(self.RELAY, self.LINKS)
        self.assertIn("rly", mains)
        self.assertNotIn("fuse", mains | unsure)
        row = self.held()
        self.assertEqual(row.text, cc.MAINS_THROUGH_TEXT)
        self.assertEqual(row.missing, ["P5 FUSE -> RLY (fuse-rly): what FUSE passes on (FUSE records no voltage of its own): draw "
                                       "this feed as a dc link straight from its supply (PSU), and keep FUSE in the wiring file"])
        self.assertEqual(self.rows("PSU -> FUSE"), [("wire current", cc.OK), ("voltage drop", cc.OK)])
        # A fuse before an ordinary low-voltage device is checked as before: only the mains side holds a link back.
        self.sides([("fuse", "power", {}), ("fan", "output", {"draw_a": 0.5})], [("psu", "fuse", self.DC), ("fuse", "fan", self.DC)])
        self.assertEqual(self.rows("FUSE -> FAN"), [("wire current", cc.OK), ("voltage drop", cc.OK)])
        # The same into an inverter, a device marked mains = true, the outlet and a 48 V supply; 30 V on the link is low.
        for devices, links, dst in (([("fuse", "power", {}), ("inv", "power", {}), ("fan", "output", {})],
                                     [("psu", "fuse", self.DC), ("fuse", "inv", self.DC), ("inv", "fan", {"net": "ac"})], "inv"),
                                    ([("fuse", "power", {}), ("ld", "output", {"mains": True})], [("psu", "fuse", self.DC), ("fuse", "ld", self.DC)], "ld"),
                                    ([("fuse", "power", {})], [("psu", "fuse", self.DC), ("fuse", "mains", self.DC)], "mains"),
                                    ([("fuse", "power", {}), ("s48", "power", {"supply_v": 48.0})], [("psu", "fuse", self.DC), ("fuse", "s48", self.DC)], "s48"),
                                    (self.RELAY, [self.LINKS[0], ("fuse", "rly", {**self.DC, "volts": 30.0}), self.LINKS[2]], "rly")):
            self.sides(devices, links)
            self.held("fuse", dst, dst)
        # Two in a row, and two low supplies behind one: every one is named.
        self.sides(self.RELAY + [("stop", "power", {})], [("psu", "stop", self.DC), ("stop", "fuse", self.DC)] + self.LINKS[1:])
        self.assertIn("straight from its supply (PSU)", self.held().missing[0])
        self.sides(self.RELAY + [("p5", "power", {"supply_v": 5.0})], self.LINKS + [("p5", "fuse", self.DC)])
        self.assertIn("straight from its supply (PSU, P5)", self.held().missing[0])

    def test_r3_its_fail_row_stays_and_its_checks_still_ask(self) -> None:
        self.sides(self.RELAY, [self.LINKS[0], ("fuse", "rly", {**self.DC, "awg": 30}), self.LINKS[2]])
        self.assertEqual(self.rows("FUSE -> RLY"), [("wire current", cc.FAIL), ("voltage drop", cc.FAIL), ("mains side", cc.CANNOT)])
        self.sides(self.RELAY, [self.LINKS[0], ("fuse", "rly", {"net": "dc"}), self.LINKS[2]])
        self.assertEqual({v for _c, v in self.rows("FUSE -> RLY")}, {cc.CANNOT})
        self.assertIn("mains side", [c for c, _v in self.rows("FUSE -> RLY")])

    def test_r3_a_feed_from_the_mains_side_keeps_it_mains(self) -> None:
        for extra_devices, extra in (([], ("mains", "fuse", {"net": "ac"})), ([], ("mains", "fuse", {})), ([], ("mains", "fuse", {"net": "dc"})),
                                     ([], ("mega", "fuse", {"kind": "logic", "net": "ac"})),
                                     ([("s48", "power", {"supply_v": 48.0})], ("s48", "fuse", self.DC)),
                                     ([("strip", "power", {"supply_a": 5.0})], ("strip", "fuse", self.DC)),     # in doubt
                                     ([], ("fuse", "fan", {"net": "ac"})),                                       # an ac link leaves it
                                     ([], ("rly", "fuse", self.DC))):                                            # a loop
            self.sides(self.RELAY + extra_devices, self.LINKS + [extra] + ([("mains", "strip", {"net": "ac"})] if extra_devices[:1] == [("strip", "power", {"supply_a": 5.0})] else []))
            self.mains(msg=extra)
        self.sides([("fuse", "power", {"mains": True})] + self.RELAY[1:], self.LINKS)
        self.mains()

    def test_r3_only_a_dc_power_chain_from_a_recorded_low_supply_is_held(self) -> None:
        for tags in ({**FULL_LINK}, {**self.DC, "net": "dcc"}, {**self.DC, "kind": "logic"}, {**self.DC, "volts": 30.5}):   # the link in
            self.sides(self.RELAY, [self.LINKS[0], ("fuse", "rly", tags), self.LINKS[2]])
            self.mains(msg=tags)
        for tags in ({**FULL_LINK}, {**self.DC, "net": "dcc"}, {**self.DC, "volts": 30.5}, {**self.DC, "kind": "logic"}):   # its feed
            self.sides(self.RELAY, [("psu", "fuse", tags)] + self.LINKS[1:])
            self.mains(msg=tags)
        for source in ({"supply_a": 3.0}, {"supply_v": 12.0, "mains": True}, {"supply_v": 30.5}, {}):       # what feeds it
            self.sides(self.RELAY + [("src", "power", source)], [("src", "fuse", self.DC)] + self.LINKS[1:])
            self.mains(msg=source)
        self.sides(self.RELAY + [("batt", "power", {})], self.LINKS + [("batt", "fuse", self.DC)])           # one feed not vouched for
        self.mains()
        self.sides(self.RELAY, self.LINKS[1:])                                                               # nothing feeds it
        self.mains()
        # Two such devices that feed each other vouch for nothing.
        self.sides(self.RELAY + [("stop", "power", {})], self.LINKS + [("fuse", "stop", self.DC), ("stop", "fuse", self.DC)])
        self.mains()

    def test_r3_only_a_device_that_just_passes_current_on_is_held(self) -> None:
        for facts, kind in (({}, "controller"), ({}, "output"), ({"supply_a": 2.0}, "power"), ({"draw_a": 0.1}, "power"),
                            ({"dcc_source": True}, "power")):
            self.sides([("fuse", kind, facts)] + self.RELAY[1:], self.LINKS)
            self.mains(msg=(kind, facts))
        self.sides(self.RELAY, self.LINKS + [("mega", "fuse", {"kind": "logic"})])                           # something controls it
        self.mains()
        self.sides(self.RELAY, self.LINKS + [("fuse", "mega", {"kind": "logic"})])                           # it reports: still a fuse
        self.held()
        # The CSB1 behind the supply (a controller) feeding the relay: mains by its place, as in round 9.
        self.sides(self.RELAY[1:], [("csb1", "rly", self.DC), self.LINKS[2]])
        self.mains("csb1", "rly")


if __name__ == "__main__":
    unittest.main()
