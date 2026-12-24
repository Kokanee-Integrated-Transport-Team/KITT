"""Tests for Cirkitt's per-wire checks (cirkitt_wirechecks.py): gauge, voltage drop on each conductor,
terminal gauges and the track and accessory colour warning. Text only, no hardware."""

import dataclasses
import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_wirechecks as wc
from services.pi_services import link_system as ls
from tests.unit import test_cirkitt_checks as load_bench


def parts():
    def part(ident, pins, **extra):
        return cm.parse_part({"id": ident, "title": ident, "pins": [{"name": n, "type": t} for n, t in pins], **extra}, ident)
    return {p.id: p for p in (
        part("psu", [("V_POS", "power_out"), ("V_NEG", "passive")]),
        part("station", [("IN_POS", "power_in"), ("IN_NEG", "passive"), ("OUT_1", "power_out"), ("OUT_2", "power_out"),
                         ("JACK", "power_in")],
             ratings={"wire_awg": [16, 28], "terminal_pins": ["IN_POS", "IN_NEG", "OUT_1", "OUT_2"]}),
        part("rail", [("RAIL_1", "passive"), ("RAIL_2", "passive")]),
    )}


def wiring(*wires, psu_title=None):
    """The load-check bench (12 V 3 A supply -> CSB1 drawing 0.2 A -> track drawing 1.5 A, DCC trip 5 A)
    with its supply, station and track placed. ``psu_title`` renames the supply (an accessory supply)."""
    data = load_bench.bench()
    if psu_title is not None:
        next(d for d in data["devices"] if d["id"] == "psu")["title"] = psu_title
    system = ls.parse_system(data)
    data = {"schema_version": 1,
            "place": [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "csb1", "part": "station", "ref": "U1"},
                      {"id": "track", "part": "rail", "ref": "TR1"}],
            "wires": [dict(zip(("id", "from", "to"), w[:3]), **w[3]) for w in wires]}
    return cm.parse_wiring(system, parts(), [("bench.toml", data)])


def by_check(results, wire):
    return {r.check: r for r in results if r.subject.startswith(wire + " ")}


class WireCheckTests(unittest.TestCase):
    def test_a_wire_of_another_net_on_a_dcc_fed_node_fails(self) -> None:
        # Round 8, Y1: the dc wire itself (b2 -> track) shows the wiring fault, not only the DCC wire.
        data = load_bench.bench()
        data["devices"].append(load_bench.device("b2", "power", 600, supply_v=15.0, supply_a=10.0))
        data["links"].append(load_bench.link("b2", "track", net="dc", awg=22, length_m=0.3))
        system = ls.parse_system(data)
        place = [{"id": "b2", "part": "psu", "ref": "PS2"}, {"id": "track", "part": "rail", "ref": "TR1"}]
        wires = [{"id": "W1", "from": "b2:V_POS", "to": "track:RAIL_1", "awg": 22, "length_m": 0.3,
                  "link": "b2 -> track"}]
        w = cm.parse_wiring(system, parts(), [("bench.toml", {"schema_version": 1, "place": place, "wires": wires})])
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["net"].verdict, cc.FAIL)
        self.assertIn("track power and another net are joined", got["net"].text)
        self.assertEqual(wc.worst_by_wire(wc.run(w))["W1"], cc.FAIL)

    def test_current_from_the_link(self) -> None:
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"awg": 18, "length_m": 1.0, "link": "psu -> csb1"}))
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["wire current"].verdict, cc.OK)
        self.assertIn("1.70 A on 18 AWG", got["wire current"].text)        # 0.2 A station + 1.5 A track
        # 1.7 A x 20.95 mOhm/m x 1 m = 0.036 V = 0.30% of 12 V, one conductor: OK
        self.assertEqual(got["wire voltage drop"].verdict, cc.OK)
        self.assertIn("0.30% of 12 V", got["wire voltage drop"].text)

    def test_thin_wire_fails(self) -> None:
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"awg": 28, "length_m": 2.0, "current_a": 3.0, "link": "psu -> csb1"}))
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["wire current"].verdict, cc.FAIL)              # 28 AWG: 0.83 / 1.4 A
        self.assertEqual(got["wire voltage drop"].verdict, cc.FAIL)         # 3 A x 0.213 x 2 = 1.28 V = 10.6%
        self.assertEqual(wc.worst_by_wire(wc.run(w)), {"W1": cc.FAIL})

    def test_dcc_wire_against_the_trip(self) -> None:
        # S58: each DCC conductor against the booster trip (5 A), the only overcurrent protection.
        for awg, verdict in ((24, cc.FAIL), (22, cc.OK), (20, cc.WARN), (18, cc.OK)):
            w = wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {"awg": awg, "length_m": 0.2, "link": "csb1 -> track"}))
            got = by_check(wc.run(w), "W1")
            self.assertEqual(got["wire at trip current"].verdict, verdict, awg)
        w = wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {"length_m": 0.2, "link": "csb1 -> track"}))
        self.assertEqual(by_check(wc.run(w), "W1")["wire at trip current"].verdict, cc.CANNOT)

    def test_feeder_wire_takes_the_booster_trip(self) -> None:
        # Review C4: a feeder wire whose link records no trip uses the booster output's, for its drop too.
        data = load_bench.bench()
        data["devices"].append(load_bench.device("hub", "power", 600, dcc_source=False))
        data["links"][2]["to"] = "hub"                                          # csb1 -> hub, trip 5 A
        data["links"].append(load_bench.link("hub", "track", net="dcc", awg=22, length_m=0.3))
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "csb1", "part": "station", "ref": "U1"}, {"id": "track", "part": "rail", "ref": "TR1"}],
            "wires": [{"id": "W1", "from": "csb1:OUT_1", "to": "track:RAIL_1", "awg": 22, "length_m": 1.0,
                       "link": "hub -> track"}]})])
        got = by_check(wc.run(w), "W1")
        self.assertNotEqual(got["wire voltage drop"].verdict, cc.CANNOT)
        self.assertIn("5.00 A (trip)", got["wire voltage drop"].text)
        trip = got["wire at trip current"]
        self.assertEqual(trip.verdict, cc.OK)                                  # 22 AWG 5.0 A confined, at the limit
        self.assertNotIn("derated", trip.text)                                 # no bundle recorded

    def test_a_wire_below_an_untagged_link_is_not_graded(self) -> None:
        # Round 4, N1 per wire: a feeder below a node fed by an untagged link gets no trip verdict.
        data = load_bench.bench()
        data["devices"] += [load_bench.device("x", "power", 600), load_bench.device("b2", "power", 620)]
        data["links"][2]["to"] = "x"
        data["links"].append(load_bench.link("b2", "x", awg=22, length_m=0.3, trip_a=8.0))
        data["links"].append(load_bench.link("x", "track", net="dcc", awg=22, length_m=0.3))
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "csb1", "part": "station", "ref": "U1"}, {"id": "track", "part": "rail", "ref": "TR1"}],
            "wires": [{"id": "W1", "from": "csb1:OUT_1", "to": "track:RAIL_1", "awg": 22, "length_m": 1.0,
                       "link": "x -> track"}]})])
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["wire at trip current"].verdict, cc.CANNOT)
        self.assertEqual(got["wire voltage drop"].verdict, cc.CANNOT)

    def test_wire_above_the_nec_ceiling_fails(self) -> None:
        # Round 5, T1 per wire: 18 AWG behind an 8 A trip.
        data = load_bench.bench()
        data["links"][2]["trip_a"] = 8.0
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "csb1", "part": "station", "ref": "U1"}, {"id": "track", "part": "rail", "ref": "TR1"}],
            "wires": [{"id": "W1", "from": "csb1:OUT_1", "to": "track:RAIL_1", "awg": 18, "length_m": 0.5,
                       "link": "csb1 -> track"}]})])
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["wire at trip current"].verdict, cc.FAIL)
        self.assertIn("240.4(D)", got["wire at trip current"].text)

    def test_a_mains_wire_is_not_checked(self) -> None:
        # S59: a wire on an AC link, even with current and volts recorded, gets only NOT CHECKED.
        data = load_bench.bench()
        data["links"][0].update(volts=120.0)                                     # mains -> psu, net ac
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "csb1", "part": "station", "ref": "U1"}],
            "wires": [{"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18, "length_m": 1.0,
                       "current_a": 1.0, "link": "mains -> psu"}]})])
        results = [r for r in wc.run(w) if r.subject.startswith("W1 ")]
        self.assertEqual([(r.check, r.verdict) for r in results], [("mains", cc.SKIP)])
        self.assertEqual(wc.worst_by_wire(results)["W1"], cc.SKIP)              # grey NOT CHECKED, never OK

    def mains_tagged(self, **wire):
        """W1 psu:V_POS -> csb1:IN_POS tagged with the bench's mains link (net ac, 120 V): its rows."""
        data = load_bench.bench()
        data["links"][0].update(volts=120.0)                                     # mains -> psu, net ac
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "csb1", "part": "station", "ref": "U1"}],
            "wires": [dict({"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "link": "mains -> psu"}, **wire)]})])
        return [r for r in wc.run(w) if r.subject.startswith("W1 ")]

    def test_a_low_voltage_wire_tagged_mains_keeps_its_fail(self) -> None:
        # S59 review N1 (M3: the full list): the ac tag drops only the OK rows; a 30 AWG wire at 3 A still fails.
        results = self.mains_tagged(awg=30, length_m=5.0, current_a=3.0)
        self.assertEqual([(r.check, r.verdict) for r in results],
                         [("terminal gauge", cc.WARN), ("wire current", cc.FAIL), ("wire voltage drop", cc.FAIL),
                          ("mains", cc.SKIP)])
        self.assertEqual(wc.worst_by_wire(results)["W1"], cc.FAIL)

    def test_a_mains_tagged_wire_drops_its_ok_rows_beside_a_warn(self) -> None:
        # S59 review round 2, V1: raw rows terminal gauge WARN, wire current OK, wire voltage drop OK.
        results = self.mains_tagged(awg=14, length_m=2.0, current_a=10.0)
        self.assertEqual([(r.check, r.verdict) for r in results], [("terminal gauge", cc.WARN), ("mains", cc.SKIP)])
        self.assertEqual(wc.worst_by_wire(results)["W1"], cc.WARN)

    def test_a_mains_tagged_wire_keeps_its_cannot_check_rows(self) -> None:
        # S59 review round 2, M1: no gauge recorded, so CANNOT CHECK stays beside NOT CHECKED.
        results = self.mains_tagged(length_m=2.0, current_a=1.0)
        self.assertEqual([(r.check, r.verdict) for r in results],
                         [("wire current", cc.CANNOT), ("wire voltage drop", cc.CANNOT), ("mains", cc.SKIP)])
        self.assertEqual(wc.worst_by_wire(results)["W1"], cc.CANNOT)

    def test_an_ac_link_into_the_dcc_fed_track_keeps_its_net_fail(self) -> None:
        # S59 review F2: the mixed-net FAIL stays beside the mains row, and nothing else.
        data = load_bench.bench()
        data["devices"].append(load_bench.device("b2", "power", 600, supply_v=15.0, supply_a=10.0))
        data["links"].append(load_bench.link("b2", "track", net="ac", awg=22, length_m=0.3, volts=120.0))
        system = ls.parse_system(data)
        place = [{"id": "b2", "part": "psu", "ref": "PS2"}, {"id": "track", "part": "rail", "ref": "TR1"}]
        wires = [{"id": "W1", "from": "b2:V_POS", "to": "track:RAIL_1", "awg": 22, "length_m": 0.3,
                  "current_a": 0.1, "link": "b2 -> track"}]
        w = cm.parse_wiring(system, parts(), [("bench.toml", {"schema_version": 1, "place": place, "wires": wires})])
        results = [r for r in wc.run(w) if r.subject.startswith("W1 ")]
        self.assertEqual([(r.check, r.verdict) for r in results], [("net", cc.FAIL), ("mains", cc.SKIP)])
        self.assertEqual(wc.worst_by_wire(results)["W1"], cc.FAIL)

    def test_out_of_range_setting_is_flagged_on_the_wire_report(self) -> None:
        # S61 review F2: D-334's WARN on the per-wire report too, never as a wire's colour.
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"awg": 18, "length_m": 1.0, "link": "psu -> csb1"}))
        results = wc.run(w, settings={"psu_warn_share": 0.4}, settings_source="a test")
        self.assertEqual((results[0].check, results[0].verdict), ("setting out of range", cc.WARN))
        self.assertIn("set in a test", results[0].text)
        self.assertNotIn("Cirkitt", wc.worst_by_wire(results))
        self.assertFalse([r for r in wc.run(w, settings={"psu_warn_share": 0.4}, flag_settings=False)
                          if r.check == "setting out of range"])
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_worst_by_wire_ranks_not_checked_below_ok(self) -> None:
        # S59 review F3: NOT CHECKED only when a wire has no graded row.
        rows = [cc.Result("W1 a -> b", "mains", cc.SKIP, ""), cc.Result("W2 a -> b", "mains", cc.SKIP, ""),
                cc.Result("W2 a -> b", "wire current", cc.OK, "")]
        self.assertEqual(wc.worst_by_wire(rows), {"W1": cc.SKIP, "W2": cc.OK})

    def test_untagged_link_wires_are_not_checked(self) -> None:
        # Review R2: a wire on a power link with no net gets no current or drop verdict.
        data = load_bench.bench()
        data["links"][2].pop("net")
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "csb1", "part": "station", "ref": "U1"}, {"id": "track", "part": "rail", "ref": "TR1"}],
            "wires": [{"id": "W1", "from": "csb1:OUT_1", "to": "track:RAIL_1", "awg": 22, "length_m": 1.0,
                       "link": "csb1 -> track"}]})])
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["wire current"].verdict, cc.CANNOT)
        self.assertEqual(got["wire voltage drop"].verdict, cc.CANNOT)
        self.assertTrue(any("net (dc or dcc)" in f for f in got["wire current"].missing))

    def test_dcc_drop_at_trip_current(self) -> None:
        w = wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {"awg": 22, "length_m": 1.0, "link": "csb1 -> track"}))
        got = by_check(wc.run(w), "W1")
        # 5 A x 52.96 mOhm/m x 1 m = 0.26 V: above one conductor's 0.25 V share
        self.assertEqual(got["wire voltage drop"].verdict, cc.WARN)
        self.assertIn("0.26 V on this conductor at 5.00 A (trip)", got["wire voltage drop"].text)

    def test_terminal_gauge(self) -> None:
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"awg": 14, "current_a": 1.0}),
                   ("W2", "psu:V_NEG", "csb1:IN_NEG", {"awg": 30, "current_a": 0.1}),
                   ("W3", "csb1:OUT_1", "track:RAIL_1", {"awg": 18, "current_a": 1.0}))
        results = wc.run(w)
        self.assertIn("too thick", by_check(results, "W1")["terminal gauge"].text)
        self.assertIn("too thin", by_check(results, "W2")["terminal gauge"].text)
        self.assertNotIn("terminal gauge", by_check(results, "W3"))

    def test_terminal_gauge_only_on_terminal_pins(self) -> None:
        w = wiring(("W1", "psu:V_POS", "csb1:JACK", {"awg": 12, "current_a": 1.0}))
        self.assertNotIn("terminal gauge", by_check(wc.run(w), "W1"))
        self.assertEqual(cm.load_parts()["ex-csb1"].terminal_pins, ("TRACK_A_1", "TRACK_A_2", "TRACK_B_1", "TRACK_B_2"))
        with self.assertRaises(cm.ModelError):
            cm.parse_part({"id": "x", "title": "x", "pins": [{"name": "A", "type": "input"}],
                           "ratings": {"terminal_pins": ["B"]}}, "x")

    def test_bundle_derating_from_the_link(self) -> None:
        """A wire on a link that records a bundle is derated like the link: no OK here while the link warns."""
        data = load_bench.bench()
        data["links"][1].update(bundle=5)                  # psu -> csb1
        system = ls.parse_system(data)
        w = cm.parse_wiring(system, parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "csb1", "part": "station", "ref": "U1"},
                      {"id": "track", "part": "rail", "ref": "TR1"}],
            "wires": [{"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 24, "current_a": 2.5,
                       "link": "psu -> csb1"}]})])
        got = by_check(wc.run(w), "W1")["wire current"]
        self.assertEqual(got.verdict, cc.WARN)              # 24 AWG: 2.5 A > 2.1 A x 0.76 = 1.60 A, < 2.66 A
        self.assertIn("derated for 5 wires run together", got.text)

    def test_missing_facts_are_named(self) -> None:
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {}))
        got = by_check(wc.run(w), "W1")
        self.assertEqual(got["wire current"].verdict, cc.CANNOT)
        self.assertTrue(any("awg" in m for m in got["wire current"].missing))
        self.assertTrue(any("link" in m for m in got["wire voltage drop"].missing))
        self.assertEqual(wc.worst_by_wire(wc.run(w)), {"W1": cc.CANNOT})

    def test_track_colour_warns(self) -> None:
        # S61, D-334: a track wire in another colour is a WARN, not a note.
        w = wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {"colour": "green", "link": "csb1 -> track"}),
                   ("W2", "csb1:OUT_2", "track:RAIL_2", {"colour": "black/red", "link": "csb1 -> track"}))
        results = wc.run(w)
        self.assertEqual(by_check(results, "W1")["colour convention"].verdict, cc.WARN)
        self.assertIn("red/black for track power", by_check(results, "W1")["colour convention"].text)
        self.assertNotIn("colour convention", by_check(results, "W2"))

    def test_accessory_colour_warns(self) -> None:
        # Accessory power (fed from the accessory supply) is yellow/black.
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"colour": "red", "link": "psu -> csb1"}),
                   ("W2", "psu:V_NEG", "csb1:IN_NEG", {"colour": "yellow/black", "link": "psu -> csb1"}),
                   psu_title="Accessory supply")
        results = wc.run(w)
        self.assertEqual(by_check(results, "W1")["colour convention"].verdict, cc.WARN)
        self.assertIn("yellow/black for accessory power", by_check(results, "W1")["colour convention"].text)
        self.assertNotIn("colour convention", by_check(results, "W2"))
        # Other DC power has no colour convention in hardware/wiring/README.md.
        plain = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"colour": "red", "link": "psu -> csb1"}))
        self.assertNotIn("colour convention", by_check(wc.run(plain), "W1"))

    def test_per_wire_limits_follow_the_settings(self) -> None:
        # S61: each conductor gets half of the link settings; the defaults give 1.5% / 2.5% and 0.25 V / 0.5 V.
        self.assertEqual(wc.wire_drop_pct(), (1.5, 2.5))
        self.assertEqual(wc.wire_dcc_v(), (0.25, 0.5))
        # 1.7 A x 20.95 mOhm/m x 2 m = 0.071 V = 0.59% of 12 V: OK by default, WARN at a 1% link setting.
        w = wiring(("W1", "psu:V_POS", "csb1:IN_POS", {"awg": 18, "length_m": 2.0, "link": "psu -> csb1"}))
        self.assertEqual(by_check(wc.run(w), "W1")["wire voltage drop"].verdict, cc.OK)
        got = by_check(wc.run(w, settings={"dc_drop_warn_pct": 1.0}), "W1")["wire voltage drop"]
        self.assertEqual(got.verdict, cc.WARN)
        self.assertIn("0.5%", got.text)
        # S58's trip grading is a setting too: 18 AWG at a 5 A trip is OK, WARN at half its lower rating.
        w = wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {"awg": 18, "length_m": 0.2, "link": "csb1 -> track"}))
        self.assertEqual(by_check(wc.run(w), "W1")["wire at trip current"].verdict, cc.OK)
        got = by_check(wc.run(w, settings={"wire_heat_warn_share": 0.5}), "W1")["wire at trip current"]
        self.assertEqual(got.verdict, cc.WARN)
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)
        with self.assertRaises(cc.SettingsError):
            wc.run(w, settings={"wire_heat_fail_share": 1.5})

    def test_real_test_track(self) -> None:
        results = wc.run(cm.load_wiring())
        self.assertEqual({r.subject.split()[0] for r in results}, {wire.id for wire in cm.load_wiring().wires})
        self.assertFalse([r for r in results if r.verdict == cc.FAIL])

    def test_part_ratings(self) -> None:
        self.assertEqual(cm.load_parts()["ex-csb1"].wire_awg, (16, 28))
        with self.assertRaises(cm.ModelError):
            cm.parse_part({"id": "x", "title": "x", "pins": [{"name": "A", "type": "input"}],
                           "ratings": {"wire_awg": [16]}}, "x")


class MainsByPlaceOrVoltsTests(unittest.TestCase):
    """D-612: a wire is mains by its link's net, its place or its volts, never only by an ac tag."""

    def bench_wiring(self, data, wire, mains_place=False):
        system = ls.parse_system(data)
        place = [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "csb1", "part": "station", "ref": "U1"}]
        if mains_place:
            place.append({"id": "mains", "part": "rail", "ref": "X1"})
        return cm.parse_wiring(system, parts(), [("bench.toml", {"schema_version": 1, "place": place, "wires": [wire]})])

    def rows(self, w):
        return [(r.check, r.verdict) for r in wc.run(w) if r.subject.startswith("W1 ")]

    def test_f1_a_wire_with_no_link_on_the_mains_side_is_not_checked(self) -> None:
        # Before: wire current OK from the low-voltage table.
        w = self.bench_wiring(load_bench.bench(), {"id": "W1", "from": "mains:RAIL_1", "to": "psu:V_POS", "awg": 18,
                                                   "length_m": 1.0, "current_a": 1.0}, mains_place=True)
        self.assertEqual(self.rows(w), [("mains", cc.SKIP)])
        self.assertIn("on the mains side", wc.mains_reason(w, w.wires[0]))
        self.assertEqual(wc.mains_wires(w), ["W1"])

    def test_n2_a_non_power_link_from_the_mains_device_is_mains(self) -> None:
        data = load_bench.bench()
        data["links"].append(load_bench.link("mains", "csb1", "logic"))             # no net, not power
        w = self.bench_wiring(data, {"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18,
                                     "length_m": 1.0, "current_a": 1.0, "link": "mains -> csb1"})
        self.assertEqual(self.rows(w), [("mains", cc.SKIP)])

    def test_n5_a_mains_conductor_tagged_dc_is_never_ok(self) -> None:
        data = load_bench.bench()
        data["links"][0].update(net="dc", volts=120.0)
        w = self.bench_wiring(data, {"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18,
                                     "length_m": 1.0, "current_a": 1.0, "link": "mains -> psu"})
        self.assertEqual(self.rows(w), [("mains", cc.SKIP)])
        self.assertEqual(wc.worst_by_wire(wc.run(w))["W1"], cc.SKIP)

    def test_a_link_above_30_v_is_mains_by_volts(self) -> None:
        data = load_bench.bench()
        data["links"][1].update(volts=48.0)                                          # psu -> csb1, net dc
        w = self.bench_wiring(data, {"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18,
                                     "length_m": 1.0, "current_a": 1.0, "link": "psu -> csb1"})
        self.assertEqual(self.rows(w), [("mains", cc.SKIP)])
        self.assertIn("48 V", wc.mains_reason(w, w.wires[0]))

    def test_a_12_v_wire_is_still_checked(self) -> None:
        w = self.bench_wiring(load_bench.bench(), {"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18,
                                                   "length_m": 1.0, "current_a": 1.0, "link": "psu -> csb1"})
        self.assertEqual(self.rows(w), [("wire current", cc.OK), ("wire voltage drop", cc.OK)])
        self.assertEqual(wc.mains_wires(w), [])

    def test_m2_a_mains_wire_does_not_ask_for_the_link_voltage_or_current(self) -> None:
        # Before: two CANNOT CHECK rows asking for the running current, for checks that are out of scope.
        data = load_bench.bench()
        w = self.bench_wiring(data, {"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18,
                                     "length_m": 1.0, "link": "mains -> psu"})
        self.assertEqual(self.rows(w), [("mains", cc.SKIP)])


class MainsSideWireTests(unittest.TestCase):
    def test_l10_a_wire_on_a_strip_link_tagged_dc_never_reads_ok(self) -> None:
        # #261 review M2, probe L10: before, 'wire current' read OK on a 120 V conductor.
        data = load_bench.bench()
        data["devices"].append(load_bench.device("strip", "power", 540))
        data["links"] += [load_bench.link("mains", "strip", net="ac"), load_bench.link("strip", "csb1", net="dc")]
        w = cm.parse_wiring(ls.parse_system(data), parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "csb1", "part": "station", "ref": "U1"}],
            "wires": [{"id": "W1", "from": "psu:V_POS", "to": "csb1:IN_POS", "awg": 18, "length_m": 1.0,
                       "current_a": 1.0, "link": "strip -> csb1"}]})])
        rows = [(r.check, r.verdict) for r in wc.run(w) if r.subject.startswith("W1 ")]
        self.assertIn(("mains side", cc.CANNOT), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])


class Round3WireTests(unittest.TestCase):
    def test_f4_a_wire_with_no_link_from_an_unsure_device_never_reads_ok(self) -> None:
        data = load_bench.bench()
        data["devices"].append(load_bench.device("strip", "power", 540))
        data["links"] += [load_bench.link("mains", "strip", net="ac"), load_bench.link("strip", "csb1", net="dc")]
        w = cm.parse_wiring(ls.parse_system(data), parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "strip", "part": "rail", "ref": "X2"}, {"id": "csb1", "part": "station", "ref": "U1"}],
            "wires": [{"id": "W1", "from": "strip:RAIL_1", "to": "csb1:IN_POS", "awg": 18, "length_m": 1.0,
                       "current_a": 1.0}]})])
        rows = [(r.check, r.verdict) for r in wc.run(w) if r.subject.startswith("W1 ")]
        self.assertIn(("mains side", cc.CANNOT), rows)
        self.assertNotIn(cc.OK, [v for _c, v in rows])


class Round4WireTests(unittest.TestCase):
    def strip_wiring(self):
        data = load_bench.bench()
        data["devices"].append(load_bench.device("strip", "power", 540))
        data["links"] += [load_bench.link("mains", "strip", net="ac"), load_bench.link("strip", "csb1", net="dc")]
        return cm.parse_wiring(ls.parse_system(data), parts(), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "strip", "part": "rail", "ref": "X2"}, {"id": "csb1", "part": "station", "ref": "U1"}],
            "wires": [{"id": "W1", "from": "strip:RAIL_1", "to": "csb1:IN_POS", "awg": 18, "length_m": 1.0,
                       "current_a": 1.0}]})])

    def test_an_unsure_wire_names_the_device_by_title(self) -> None:
        row = next(r for r in wc.run(self.strip_wiring()) if r.check == "mains side")
        self.assertTrue(row.missing[0].startswith("STRIP: its output voltage"))

    def test_r3n3_a_relay_coil_wire_is_not_mains(self) -> None:
        data = load_bench.bench()
        data["devices"].append(load_bench.device("relay", "controller", 540))
        data["links"] += [load_bench.link("mains", "relay"), load_bench.link("relay", "lamp")]
        relay = cm.parse_part({"id": "relay", "title": "relay", "pins": [{"name": "COIL", "type": "power_in", "v_max": 5.0},
                                                                         {"name": "COM", "type": "passive", "v_max": 250.0}]}, "relay")
        w = cm.parse_wiring(ls.parse_system(data), dict(parts(), relay=relay), [("bench.toml", {
            "schema_version": 1,
            "place": [{"id": "relay", "part": "relay", "ref": "K1"}, {"id": "csb1", "part": "station", "ref": "U1"}],
            "wires": [{"id": "W1", "from": "csb1:OUT_1", "to": "relay:COIL"}, {"id": "W2", "from": "relay:COM", "to": "csb1:JACK"}]})])
        self.assertEqual(wc.mains_reason(w, w.wires[0]), "")
        self.assertNotEqual(wc.mains_reason(w, w.wires[1]), "")
        self.assertEqual(wc.mains_wires(w), ["W2"])


class Round8WireTests(unittest.TestCase):
    """#261 round 8: the wire checks read the ERC's own split of a part's pins, and every link a wire may detail."""

    FULL = {"awg": 18, "length_m": 1.0, "current_a": 1.0}

    def part(self, ident, pins, **extra):
        return cm.parse_part({"id": ident, "title": ident, "pins": [dict(name=n, type=t, **({"v_max": v} if v else {}))
                                                                     for n, t, v in pins], **extra}, ident)

    def wire(self, data, part, a, b, **extra):
        doc = {"schema_version": 1, "place": [{"id": a.split(":")[0], "part": part.id, "ref": "K1"},
                                              {"id": "csb1", "part": "station", "ref": "U1"}],
               "wires": [dict({"id": "W1", "from": a, "to": b}, **self.FULL, **extra)]}
        w = cm.parse_wiring(ls.parse_system(data), dict(parts(), **{part.id: part}), [("bench.toml", doc)])
        return w, [r for r in wc.run(w) if r.subject.startswith("W1 ")]

    def relay_bench(self):
        data = load_bench.bench()
        data["devices"].append(load_bench.device("relay", "controller", 540))
        data["links"] += [load_bench.link("mains", "relay"), load_bench.link("relay", "lamp")]
        return data

    def test_a1_a_120_v_contact_in_a_loads_port_never_reads_ok(self) -> None:
        relay = self.part("rel120", [("COIL", "power_in", 5.0), ("COM", "passive", 120.0), ("NO", "passive", 120.0)],
                          loads=[{"plus": "NO", "minus": "COM"}])
        _w, rows = self.wire(self.relay_bench(), relay, "relay:NO", "csb1:IN_POS")
        self.assertNotIn(cc.OK, [r.verdict for r in rows])
        self.assertIn("whether pin NO, rated 120 V", next(r for r in rows if r.check == "mains side").missing[0])

    def test_v1_a_psu_mains_input_is_a_mains_wire_and_its_output_is_not(self) -> None:
        psu = self.part("psuac", [("AC_L", "power_in", 264.0), ("PE", "passive", None), ("V_POS", "power_out", None), ("V_NEG", "passive", None)],
                        drives=[{"plus": "V_POS", "minus": "V_NEG"}])
        w, rows = self.wire(load_bench.bench(), psu, "psu:AC_L", "csb1:IN_POS")
        self.assertEqual([(r.check, r.verdict) for r in rows], [("mains", cc.SKIP)])
        self.assertEqual(wc.mains_wires(w), ["W1"])
        _w, rows = self.wire(load_bench.bench(), psu, "psu:PE", "csb1:IN_POS")
        self.assertIn(("mains side", cc.CANNOT), [(r.check, r.verdict) for r in rows])
        self.assertNotIn(cc.OK, [r.verdict for r in rows])
        w, rows = self.wire(load_bench.bench(), psu, "psu:V_POS", "csb1:IN_POS", link="psu -> csb1")
        self.assertEqual([(r.check, r.verdict) for r in rows], [("wire current", cc.OK), ("wire voltage drop", cc.OK)])

    def two(self, *links):
        data = load_bench.bench()
        data["devices"] += [load_bench.device("x", "controller", 540), load_bench.device("f", "controller", 620)]
        data["links"] += [load_bench.link("x", "f", o.get("kind", "power"), **{k: v for k, v in o.items() if k != "kind"}) for o in links]
        j = self.part("one", [("P", "passive", None)])
        return self.wire(data, j, "x:P", "csb1:OUT_1", link="x -> f")[1]

    def test_b9_two_links_in_either_order_read_the_same(self) -> None:
        logic, dc, thin, ac = ({"kind": "logic"}, {"net": "dc", "volts": 12.0}, {"net": "dc", "volts": 0.5}, {"net": "ac"})
        for pair, want in (((logic, dc), {("wire current", cc.OK), ("wire voltage drop", cc.OK)}),
                           ((logic, ac), {("mains", cc.SKIP)}),
                           ((dc, thin), {("wire voltage drop", cc.FAIL), ("link", cc.CANNOT)})):
            for links in (pair, pair[::-1]):
                self.assertEqual({(r.check, r.verdict) for r in self.two(*links)}, want, links)


class Round9WireTests(unittest.TestCase):
    """#261 round 9: N261-1 and N261-3 as the wire checks read them."""

    FULL = Round8WireTests.FULL
    part, wire, relay_bench = Round8WireTests.part, Round8WireTests.wire, Round8WireTests.relay_bench

    def test_n1_a_wire_on_a_dc_tagged_link_into_a_mains_marked_load_is_not_checked(self) -> None:
        relay = self.part("relay250", [("COIL", "power_in", 5.0), ("COM", "passive", 250.0), ("NO", "passive", 250.0)])
        data = load_bench.bench()
        data["devices"] += [load_bench.device("relay", "output", 540), load_bench.device("load", "output", 620, mains=True)]
        data["links"] += [load_bench.link("psu", "relay", net="dc"), load_bench.link("relay", "load", net="dc")]
        w, rows = self.wire(data, relay, "relay:NO", "csb1:IN_POS", link="relay -> load")
        self.assertEqual([(r.check, r.verdict) for r in rows], [("mains", cc.SKIP)])
        self.assertIn("on the mains side, at LOAD", rows[0].text)
        self.assertEqual(wc.mains_wires(w), ["W1"])
        _w, rows = self.wire(data, relay, "relay:COIL", "csb1:OUT_1", link="psu -> relay")       # the coil side: checked
        self.assertEqual([(r.check, r.verdict) for r in rows], [("wire current", cc.OK), ("wire voltage drop", cc.OK)])

    def test_n3_a_wire_on_an_unrated_marked_pin_of_a_mains_side_part_never_reads_ok(self) -> None:
        for part, pin in ((self.part("lampL", [("L", "passive", None), ("N", "passive", None)], loads=[{"plus": "L", "minus": "N"}]), "L"),
                          (self.part("stripO", [("L_IN", "passive", None), ("L_OUT", "output", None)]), "L_OUT")):
            _w, rows = self.wire(self.relay_bench(), part, f"relay:{pin}", "csb1:IN_POS")
            self.assertNotIn(cc.OK, [r.verdict for r in rows], part.id)
            self.assertIn(f"whether pin {pin}, marked low voltage (", next(r for r in rows if r.check == "mains side").missing[0])
        rated = self.part("ssr5", [("IN_P", "power_in", 5.0), ("IN_N", "passive", 5.0), ("T1", "passive", 250.0)],
                          loads=[{"plus": "IN_P", "minus": "IN_N"}])
        _w, rows = self.wire(self.relay_bench(), rated, "relay:IN_P", "csb1:IN_POS")             # rated 5 V: settled
        self.assertIn(("wire current", cc.OK), [(r.check, r.verdict) for r in rows])
        self.assertNotIn("mains side", [r.check for r in rows])


class Round10WireTests(unittest.TestCase):
    """#261 round 10: Z261-2, ruling 3, the Z261-3 to Z261-5 inputs and the grey wires, as the wire checks read them."""

    FULL = Round8WireTests.FULL
    part = Round8WireTests.part
    DC = {"net": "dc"}

    def run_wires(self, devices, links, places, wires, unfed=False):
        data = load_bench.bench()
        if unfed:
            data["links"] = data["links"][1:]                                   # no mains -> psu link
        data["devices"] += [load_bench.device(d[0], d[1], 540 + 80 * n, **(d[2] if len(d) > 2 else {})) for n, d in enumerate(devices)]
        data["links"] += [load_bench.link(*l[:2], **(l[2] if len(l) > 2 else {})) for l in links]
        library = dict(parts(), **{p.id: p for _ident, p in places})
        doc = {"schema_version": 1, "place": [{"id": "csb1", "part": "station", "ref": "U1"}]
               + [{"id": ident, "title": ident.upper(), "part": p.id, "ref": f"K{n}"} for n, (ident, p) in enumerate(places)],
               "wires": [{"id": f"W{n + 1}", "from": w[0], "to": w[1], **self.FULL, **(w[2] if len(w) > 2 else {})}
                         for n, w in enumerate(wires)]}
        self.w = cm.parse_wiring(ls.parse_system(data), library, [("bench.toml", doc)])
        rows = wc.run(self.w)
        return {wire.id: [(r.check, r.verdict) for r in rows if r.subject.startswith(wire.id + " ")] for wire in self.w.wires}, rows

    def relay(self):
        return self.part("relay12", [("A1", "power_in", 12.0), ("A2", "passive", 12.0), ("COM", "passive", 250.0), ("NO", "passive", 250.0)],
                         loads=[{"plus": "A1", "minus": "A2", "volts": 12.0}])

    def test_z2_a_wire_on_a_power_link_into_a_device_in_doubt_never_reads_ok(self) -> None:
        devices = [("strip", "power"), ("rly", "output"), ("ld", "output")]
        links = [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "rly", self.DC), ("rly", "ld", self.DC),
                 ("psu", "ld", self.DC)]
        by, rows = self.run_wires(devices, links, [("rly", self.relay())],
                                  [("rly:NO", "csb1:IN_POS", {"link": "rly -> ld"}), ("rly:A1", "csb1:JACK", {"link": "psu -> rly"}),
                                   ("rly:COM", "csb1:OUT_2", {"link": "psu -> ld"})])
        self.assertEqual(by["W1"], [("mains side", cc.CANNOT)])
        row = next(r for r in rows if r.subject.startswith("W1 "))
        self.assertEqual((row.text, row.missing), (cc.MAINS_INTO_TEXT, ["STRIP: its output voltage (supply_v), or mains = true if it passes mains on"]))
        self.assertEqual(by["W2"], [("wire current", cc.OK), ("wire voltage drop", cc.OK)])       # the relay's own feed
        self.assertEqual(by["W3"], [("wire current", cc.OK), ("wire voltage drop", cc.OK)])       # straight from the 12 V supply
        self.assertEqual(wc.mains_wires(self.w), ["W1"])                                           # grey, not shaded by current

    def test_r3_a_wire_on_the_link_from_a_fuse_into_a_mains_side_device(self) -> None:
        devices = [("fuse", "power"), ("rly", "controller"), ("fan", "output")]
        links = [("psu", "fuse", self.DC), ("fuse", "rly", self.DC), ("rly", "fan", {"net": "ac"})]
        fuse = self.part("fuse", [("A", "passive", 250.0), ("B", "passive", 250.0)])
        wires = [("fuse:A", "csb1:IN_POS", {"link": "psu -> fuse"}), ("fuse:B", "rly:A1", {"link": "fuse -> rly"})]
        by, rows = self.run_wires(devices, links, [("fuse", fuse), ("rly", self.relay())], wires)
        self.assertEqual(by, {"W1": [("wire current", cc.OK), ("wire voltage drop", cc.OK)], "W2": [("mains side", cc.CANNOT)]})
        row = next(r for r in rows if r.subject.startswith("W2 "))
        self.assertEqual(row.text, cc.MAINS_THROUGH_TEXT)
        self.assertIn("what FUSE passes on", row.missing[0])
        self.assertEqual(wc.mains_wires(self.w), ["W2"])
        # Its FAIL row stays: 20 A on 18 AWG.
        by, _rows = self.run_wires(devices, links, [("fuse", fuse), ("rly", self.relay())], [wires[1][:2] + ({"link": "fuse -> rly", "current_a": 20.0},)])
        self.assertEqual(by["W1"][0], ("wire current", cc.FAIL))
        self.assertNotIn(cc.OK, [v for _c, v in by["W1"]])
        # What the files show on mains stays NOT CHECKED: the outlet feeds the fuse too; the wire lands on the relay's
        # contact; the device between is placed as a relay part.
        by, _rows = self.run_wires(devices, links + [("mains", "fuse", {"net": "ac"})], [("fuse", fuse), ("rly", self.relay())], wires)
        self.assertEqual(by["W2"], [("mains", cc.SKIP)])
        by, _rows = self.run_wires(devices, links, [("fuse", fuse), ("rly", self.relay())], [("fuse:B", "rly:NO", {"link": "fuse -> rly"})])
        self.assertEqual(by["W1"], [("mains", cc.SKIP)])
        by, rows = self.run_wires([("k", "power"), ("ld", "output", {"mains": True})], [("psu", "k", self.DC), ("k", "ld", self.DC)],
                                  [("k", self.relay())], [("k:NO", "csb1:IN_POS", {"link": "k -> ld"})])
        self.assertEqual(by["W1"], [("mains", cc.SKIP)])
        self.assertIn("part file relay12 does not show that K only passes its supply on", rows[-1].text)

    def test_z3_z4_z5_the_mutant_inputs_as_wires(self) -> None:
        usbmix = self.part("usbmix", [("L_IN", "passive", 250.0), ("L_OUT", "output", None), ("SW", "passive", None), ("U5", "power_out", None),
                                      ("UG", "passive", None)], drives=[{"plus": "U5", "minus": "UG", "kind": "dc", "volts": 5.0}],
                           loads=[{"plus": "SW", "minus": "UG"}])
        by, rows = self.run_wires([("k", "output", {"mains": True})], [], [("k", usbmix)],                 # Z-N3-class
                                  [("k:L_OUT", "csb1:IN_POS"), ("k:SW", "csb1:JACK")])
        for wire, pin in (("W1", "L_OUT"), ("W2", "SW")):
            self.assertNotIn(cc.OK, [v for _c, v in by[wire]], pin)
            self.assertIn(("mains side", cc.CANNOT), by[wire], pin)
        drives = [{"plus": "V_POS", "minus": "V_NEG"}]
        for psu in (self.part("psuearth", [("AC_L", "power_in", 264.0), ("GND", "passive", 264.0), ("VOUT", "power_out", None)]),       # X-S-out-rated
                    self.part("psu125", [("AC_L", "power_in", 125.0), ("GND", "passive", 125.0), ("V_POS", "power_out", None),
                                         ("V_NEG", "passive", None)], drives=drives)):                                            # X-S-line-edge
            by, _rows = self.run_wires([], [], [("psu", psu)], [("psu:GND", "csb1:IN_POS")])
            self.assertEqual(by["W1"], [("mains", cc.SKIP)], psu.id)
        unrated = self.part("psuU0", [("AC_L", "power_in", None), ("AC_N", "passive", None), ("V_POS", "power_out", None),
                                      ("V_NEG", "passive", None)], drives=drives)
        for unfed in (True, False):                                                                         # Z261-5
            by, rows = self.run_wires([], [], [("psu", unrated)], [("psu:AC_L", "csb1:IN_POS"), ("psu:V_POS", "csb1:JACK")], unfed=unfed)
            self.assertNotIn(cc.OK, [v for _c, v in by["W1"]], unfed)
            self.assertIn("whether pin AC_L is the supply's mains input or low voltage",
                          next(r for r in rows if r.subject.startswith("W1 ") and r.check == "mains side").missing[0])
            self.assertIn(("wire current", cc.OK), by["W2"], unfed)                                          # its output: checked

    def test_the_nets_are_worked_out_once_for_a_wiring_and_again_for_the_next(self) -> None:
        devices = [("strip", "power"), ("ld", "output")]
        links = [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC)]
        wires = [("strip:A", "csb1:IN_POS", {"link": "strip -> ld"}), ("strip:B", "csb1:JACK")]
        passive = self.part("two", [("A", "passive", None), ("B", "passive", None)])
        with mock.patch.object(cm, "build_nets", wraps=cm.build_nets) as build:
            by, _rows = self.run_wires(devices, links, [("strip", passive)], wires)
            self.assertEqual(build.call_count, 1)                               # not once per wire and question
            self.assertEqual(wc.mains_wires(self.w), ["W1", "W2"])
            self.assertEqual(build.call_count, 1)
        self.assertIn(("mains side", cc.CANNOT), by["W2"])                      # joined to the strip, which is in doubt
        # Another wiring, with the second wire on another part: its own nets, not the first wiring's.
        by, _rows = self.run_wires(devices, links, [("strip", passive), ("x", passive)], [wires[0], ("x:B", "csb1:JACK")])
        self.assertEqual(by["W2"], [("wire current", cc.OK), ("wire voltage drop", cc.CANNOT)])
        self.assertEqual(wc.mains_wires(self.w), ["W1"])
        # The same wiring with its wires replaced (an edit): the nets are worked out again.
        self.w.wires = (self.w.wires[0], dataclasses.replace(self.w.wires[1], a=("strip", "B")))
        self.assertIn(("mains side", cc.CANNOT), [(r.check, r.verdict) for r in wc.run(self.w) if r.subject.startswith("W2 ")])
        self.assertEqual(wc.mains_wires(self.w), ["W1", "W2"])

    def test_sides_worked_out_once_per_run_give_the_same_rows(self) -> None:
        devices = [("strip", "power"), ("rly", "output"), ("ld", "output")]
        links = [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "rly", self.DC), ("rly", "ld", self.DC)]
        self.run_wires(devices, links, [("rly", self.relay())],
                       [("rly:NO", "csb1:IN_POS", {"link": "rly -> ld"}), ("rly:A1", "csb1:JACK", {"link": "psu -> rly"})])
        sides = cc.mains_sides(self.w.system)
        for wire in self.w.wires:
            self.assertEqual(wc.check_wire(self.w, wire), wc.check_wire(self.w, wire, sides))
            self.assertEqual(wc.mains_reason(self.w, wire), wc.mains_reason(self.w, wire, sides))


if __name__ == "__main__":
    unittest.main()
