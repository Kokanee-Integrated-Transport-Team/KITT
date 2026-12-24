"""Two false OKs in Cirkitt's checks, and RailSync left open (P5-511 gap list, T1, T2 and T4).

- cirkitt_checks: every booster output on one supply counts against that supply together, not each alone;
- cirkitt_usb: a Raspberry Pi USB link to an EX-CSB1 or an Arduino Mega with no USB isolator in it is never
  OK (D-327, D-451, D-267), and what is not recorded reads CANNOT CHECK;
- cirkitt_usb: of several EX-CSB1 that feed track, only one may have its RailSync input open.

Text only, no hardware. Every rating, gauge and length here is made up for the test."""

import unittest

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls

TRIP = "supply vs trip current"
ISO = "adafruit-usb-isolator-2107"


def device(ident, kind="controller", **extra):
    return {"id": ident, "title": ident.upper(), "kind": kind, "status": "known", "x": 20, "y": 100, **extra}


def link(src, dst, kind="power", **extra):
    return {"from": src, "to": dst, "kind": kind, "name": f"{src}-{dst}", "label": f"{src} to {dst}", "status": "known", **extra}


def system(devices, links):
    return ls.parse_system({"schema_version": 1, "title": "t", "width": 900, "height": 900,
                            "devices": devices, "links": links})


def oval(supply_a=5.0, trips=(5.0, 5.0), draw=0.2, outputs=("TRACK_A", "TRACK_B"), extra_devices=(), extra_links=()):
    """One 15 V supply into a booster with two district outputs."""
    devices = [device("psu", "power", supply_v=15.0, **({"supply_a": supply_a} if supply_a else {})),
               device("boost", dcc_source=True, **({"draw_a": draw} if draw is not None else {})),
               device("a1", "track"), device("a2", "track"), *extra_devices]
    links = [link("psu", "boost", net="dc")]
    for track, trip, output in zip(("a1", "a2"), trips, outputs):
        facts = {**({"trip_a": trip} if trip else {}), **({"output": output} if output else {})}
        links.append(link("boost", track, net="dcc", **facts))
    return system(devices, links + list(extra_links))


def trip_rows(sysm):
    return [r for r in cc.run_checks(sysm).results if r.check == TRIP]


class SharedSupplyTests(unittest.TestCase):
    def verdicts(self, *args, **kwargs):
        return [r.verdict for r in trip_rows(oval(*args, **kwargs))]

    def test_two_outputs_on_one_supply_are_added(self) -> None:
        # The false OK: each 5 A trip alone is within a 5 A supply, the two together are not.
        rows = trip_rows(oval())
        self.assertEqual([r.verdict for r in rows], [cc.WARN, cc.WARN])
        for row in rows:
            self.assertIn("10.20 A", row.text)
            self.assertIn("2 booster outputs", row.text)
            self.assertIn("PSU is rated 5.00 A", row.text)
            self.assertNotIn("no output terminal recorded", row.text)

    def test_the_sum_within_the_supply_is_ok(self) -> None:
        self.assertEqual(self.verdicts(trips=(2.25, 2.25)), [cc.OK, cc.OK])
        self.assertEqual(self.verdicts(trips=(2.4, 2.4)), [cc.OK, cc.OK])            # 5.0 A of 5.0 A
        self.assertEqual(self.verdicts(trips=(2.4, 2.41)), [cc.WARN, cc.WARN])       # 5.01 A

    def test_the_boards_own_draw_counts(self) -> None:
        self.assertEqual(self.verdicts(trips=(2.4, 2.4), draw=0.3), [cc.WARN, cc.WARN])

    def test_a_trip_or_draw_not_recorded_is_not_ok(self) -> None:
        rows = trip_rows(oval(trips=(2.0, None)))
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        self.assertTrue(any("BOOST -> A2" in f and "trip_a" in f for f in rows[0].missing), rows[0].missing)
        rows = trip_rows(oval(trips=(2.0, 2.0), draw=None))
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT] * 2)
        self.assertTrue(any("draw_a" in f and f.startswith("BOOST") for f in rows[0].missing), rows[0].missing)

    def test_known_loads_over_the_supply_warn_whatever_is_missing(self) -> None:
        self.assertEqual(self.verdicts(draw=None), [cc.WARN, cc.WARN])

    def test_one_output_with_two_feeders_counts_once(self) -> None:
        self.assertEqual(self.verdicts(trips=(4.0, 4.0), outputs=("TRACK_A", "TRACK_A")), [cc.OK, cc.OK])

    def test_outputs_not_recorded_count_apart_and_the_row_says_so(self) -> None:
        rows = trip_rows(oval(trips=(4.0, 4.0), outputs=(None, None)))
        self.assertEqual([r.verdict for r in rows], [cc.WARN, cc.WARN])
        self.assertIn("no output terminal recorded", rows[0].text)

    def test_two_boards_on_one_supply_are_added(self) -> None:
        extra = [device("cs", dcc_source=True, draw_a=0.2), device("b2", "track")]
        links = [link("psu", "cs", net="dc"), link("cs", "b2", net="dcc", trip_a=2.0, output="TRACK_A")]
        rows = trip_rows(oval(trips=(2.0, 2.0), extra_devices=extra, extra_links=links))
        self.assertEqual([r.verdict for r in rows], [cc.WARN] * 3)
        self.assertIn("3 booster outputs", rows[0].text)

    def test_boards_behind_a_stop_or_fuse_block_are_added(self) -> None:
        devices = [device("psu", "power", supply_v=15.0, supply_a=5.0), device("stop", "power"),
                   device("cs", dcc_source=True, draw_a=0.1), device("boost", dcc_source=True, draw_a=0.1),
                   device("b2", "track"), device("a1", "track")]
        links = [link("psu", "stop", net="dc"), link("stop", "cs", net="dc"), link("stop", "boost", net="dc"),
                 link("cs", "b2", net="dcc", trip_a=3.0), link("boost", "a1", net="dcc", trip_a=3.0)]
        self.assertEqual([r.verdict for r in trip_rows(system(devices, links))], [cc.WARN] * 2)

    def test_another_load_on_the_supply_counts(self) -> None:
        extra = [device("lamps", "output", draw_a=1.0)]
        self.assertEqual(self.verdicts(trips=(2.0, 2.0), extra_devices=extra,
                                       extra_links=[link("psu", "lamps", net="dc")]), [cc.WARN, cc.WARN])
        unknown = [device("lamps", "output")]
        self.assertEqual(self.verdicts(trips=(2.0, 2.0), extra_devices=unknown,
                                       extra_links=[link("psu", "lamps", net="dc")]), [cc.CANNOT, cc.CANNOT])

    def test_a_running_current_on_the_boards_feed_does_not_hide_the_trips(self) -> None:
        sysm = oval()
        raw = [link("psu", "boost", net="dc", current_a=0.5)]
        devices = [device("psu", "power", supply_v=15.0, supply_a=5.0), device("boost", dcc_source=True, draw_a=0.2),
                   device("a1", "track"), device("a2", "track")]
        raw += [link("boost", t, net="dcc", trip_a=5.0, output=o) for t, o in (("a1", "TRACK_A"), ("a2", "TRACK_B"))]
        self.assertEqual([r.verdict for r in trip_rows(system(devices, raw))], [r.verdict for r in trip_rows(sysm)])

    def test_a_board_fed_twice_and_a_loop_count_once(self) -> None:
        twice = [device("fuse", "power"), device("bar", "power")]
        feeds = [link("psu", "fuse", net="dc"), link("fuse", "boost", net="dc"), link("fuse", "bar", net="dc"),
                 link("bar", "fuse", net="dc")]
        self.assertEqual(self.verdicts(trips=(2.0, 2.0), draw=0.6, extra_devices=twice, extra_links=feeds), [cc.OK] * 2)

    def test_a_booster_of_kind_power_needs_its_draw(self) -> None:
        sysm = system([device("psu", "power", supply_v=15.0, supply_a=5.0), device("boost", "power", dcc_source=True),
                       device("a1", "track")],
                      [link("psu", "boost", net="dc"), link("boost", "a1", net="dcc", trip_a=2.0)])
        self.assertEqual([r.verdict for r in trip_rows(sysm)], [cc.CANNOT])

    def test_an_output_link_with_no_net_is_not_ok(self) -> None:
        rows = trip_rows(oval(trips=(2.0, 2.0), extra_devices=[device("x", "track")], extra_links=[link("boost", "x")]))
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT] * 2)
        self.assertTrue(any("net (dc or dcc)" in f for f in rows[0].missing), rows[0].missing)

    def test_single_output_rows_are_as_before(self) -> None:
        one = system([device("psu", "power", supply_v=12.0, supply_a=3.0), device("boost", draw_a=0.2), device("t", "track")],
                     [link("psu", "boost", net="dc"), link("boost", "t", net="dcc", trip_a=5.0)])
        row, = trip_rows(one)
        self.assertEqual(row.verdict, cc.WARN)
        self.assertIn("2.70 A", row.text)
        row, = trip_rows(oval(supply_a=None, trips=(5.0, None)))
        self.assertEqual((row.verdict, row.missing), (cc.CANNOT, ["PSU: current rating (supply_a)"]))


def usb_rows(sysm):
    return [r for r in cc.run_checks(sysm).results if r.check == "USB isolator"]


class SystemIsolatorTests(unittest.TestCase):
    """The link-level report: a direct link from the Pi to a CSB1 or a Mega has no isolator recorded in it."""

    def test_a_direct_link_cannot_be_checked(self) -> None:
        for board in (device("csb1"), device("mega"), device("u7", title="EX-CSB1 booster"),
                      device("node1", title="Arduino Mega 2560"), device("boost", dcc_source=True),
                      device("boost", "power", dcc_source=True)):
            for raw in (link("pi", board["id"], "logic"), link(board["id"], "pi", "logic"),
                        link("pi", board["id"], net="dc", volts=5.0, into="usb")):
                rows = usb_rows(system([device("pi"), board], [raw]))
                self.assertEqual([r.verdict for r in rows], [cc.CANNOT], (board, raw))
                self.assertIn("D-327", rows[0].text)
                self.assertTrue(rows[0].missing)

    def test_the_pi_is_known_by_id_or_title(self) -> None:
        for pi in (device("pi"), device("pi_2", title="Raspberry Pi 5")):
            self.assertEqual(len(usb_rows(system([pi, device("mega")], [link(pi["id"], "mega", "logic")]))), 1)

    def test_other_devices_get_no_row(self) -> None:
        sysm = system([device("pi"), device("hub", "output"), device("csb1"), device("mega"),
                       device("psu_mega", "power", title="Mega power supply"), device("psu_pi", "power")],
                      [link("pi", "hub", "logic"), link("csb1", "mega", "logic"), link("psu_mega", "pi", net="dc"),
                       link("psu_pi", "pi", net="dc")])
        self.assertEqual(usb_rows(sysm), [])

    def test_the_pis_usb_power_into_a_mega_is_not_an_ok_rail(self) -> None:
        mega = device("mega", regulator_v=5.0)
        raw = [link("pi", "mega", net="dc", volts=5.0, into="usb")]
        row, = [r for r in cc.run_checks(system([device("pi"), mega], raw)).results if r.check == "rail voltage"]
        self.assertEqual(row.verdict, cc.CANNOT)
        raw[0]["volts"] = 12.0                                       # a wrong voltage still FAILs
        row, = [r for r in cc.run_checks(system([device("pi"), mega], raw)).results if r.check == "rail voltage"]
        self.assertEqual(row.verdict, cc.FAIL)

    def test_the_real_file_has_no_ok_on_a_pi_link(self) -> None:
        report = cc.run_checks(ls.load_system())
        rows = [r for r in report.results if r.check == "USB isolator"]
        self.assertEqual({r.verdict for r in rows}, {cc.CANNOT})
        self.assertEqual(len(rows), 3)                               # USB to the CSB1; USB and 5 V to the Mega
        self.assertFalse([r for r in report.results if r.verdict == cc.OK and r.check == "rail voltage"])


def part(ident, pins, bridges=(), drives=()):
    return cm.parse_part({"id": ident, "title": ident, "bridges": [list(b) for b in bridges],
                          "pins": [{"name": n, "type": t} for n, t in pins], "drives": [dict(d) for d in drives]}, ident)


PARTS = {**cm.load_parts(), "raspberry-pi-4": part("raspberry-pi-4", [("USB_1", "passive"), ("USB_2", "passive")]),
         "power-shield": part("power-shield", [("USB", "passive"), ("T1", "power_out"), ("T2", "power_out")],
                              drives=[{"plus": "T1", "minus": "T2", "kind": "dcc"}]), ISO: part(ISO, [("USB_UP", "passive"), ("USB_DS", "passive")])}
WIRED = dict(PARTS, **{ISO: part(ISO, [("USB_UP", "passive"), ("USB_DS", "passive")], bridges=[("USB_UP", "USB_DS")])})
PLACES = {"pi": "raspberry-pi-5", "csb1": "ex-csb1", "boost": "ex-csb1", "mega": "arduino-mega-2560",
          "iso": ISO, "iso2": ISO, "hub": "usb-hub-genesys-0610", "rx": "logitech-unifying-receiver", "pi4": "raspberry-pi-4",
          "shield": "power-shield", "t1": "track-section", "t2": "track-section"}


def erc(wires, places=None, parts=PARTS, sysm=None, rule="USB isolator"):
    names = places if places is not None else sorted({end.split(":")[0] for w in wires for end in w})
    data = {"schema_version": 1,
            "place": [{"id": n, "part": PLACES[n], "ref": f"U{i}", "title": n} for i, n in enumerate(names)],
            "wires": [{"id": f"W{i}", "from": a, "to": b, "net": f"N{i}"} for i, (a, b) in enumerate(wires)]}
    sysm = sysm or system([device("zz", "output")], [])
    return [f for f in ce.run_erc(cm.parse_wiring(sysm, parts, [("t.toml", data)])) if f.rule == rule]


class WiringIsolatorTests(unittest.TestCase):
    def levels(self, *args, **kwargs):
        return [f.level for f in erc(*args, **kwargs)]

    def test_a_bare_usb_wire_is_an_error(self) -> None:
        for board in ("csb1", "boost", "mega"):
            found = erc([("pi:USB_1", f"{board}:USB")])
            self.assertEqual([f.level for f in found], [ce.ERROR], board)
            self.assertIn("D-451", found[0].text)
            self.assertIn("pi:USB_1", found[0].text)

    def test_through_an_isolator_is_ok(self) -> None:
        for wires in ([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB")],
                      [("pi:USB_1", "hub:USB_UP"), ("hub:USB_DS_1", "iso:USB_UP"), ("iso:USB_DS", "mega:USB")]):
            found = erc(wires)
            self.assertEqual([f.level for f in found], [ce.OK], wires)
            self.assertIn("not checked here", found[0].text)         # its rating and whether it is fitted

    def test_behind_a_hub_with_no_isolator_is_an_error(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "hub:USB_UP"), ("hub:USB_DS_1", "csb1:USB")]), [ce.ERROR])

    def test_one_isolated_board_does_not_cover_the_other(self) -> None:
        found = erc([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB"), ("pi:USB_2", "mega:USB")])
        self.assertEqual(sorted(f.level for f in found), [ce.ERROR, ce.OK])
        self.assertIn("mega", next(f for f in found if f.level == ce.ERROR).subject)

    def test_a_second_bare_path_around_the_isolator_is_an_error(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB"),
                                      ("pi:USB_2", "csb1:USB")]), [ce.ERROR])

    def test_an_isolator_bridged_through_is_an_error(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB")], parts=WIRED), [ce.ERROR])

    def test_an_isolator_with_a_free_end_is_no_ok(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "iso:USB_UP")], places=["pi", "iso", "csb1"]), [])

    def test_each_board_names_its_own_isolator(self) -> None:
        found = erc([("pi:USB_1", "hub:USB_UP"), ("hub:USB_DS_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB"),
                     ("hub:USB_DS_2", "iso2:USB_UP"), ("iso2:USB_DS", "mega:USB")])
        self.assertEqual({f.subject: f.text.split("isolator ")[1].split(".")[0].split()[-1] for f in found},
                         {"csb1": "iso", "mega": "iso2"})

    def test_only_usb_wires_put_a_board_behind_an_isolator(self) -> None:
        # The Mega is behind the isolator; the CSB1, joined to it by a 0 V wire only, gets no OK from that.
        found = erc([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "mega:USB"), ("mega:GND1", "csb1:PWR_IN_NEG")])
        self.assertEqual([(f.level, f.subject) for f in found], [(ce.OK, "mega")])

    def test_a_board_on_a_second_pi_is_judged_from_that_pi(self) -> None:
        found = erc([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "pi4:USB_1"), ("pi4:USB_2", "csb1:USB")])
        self.assertEqual([f.level for f in found], [ce.ERROR])

    def test_any_part_that_makes_track_power_is_a_board(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "shield:USB")]), [ce.ERROR])

    def test_a_bare_wire_and_its_link_give_one_finding(self) -> None:
        sysm = system([device("pi"), device("csb1")], [link("pi", "csb1", "logic")])
        self.assertEqual(self.levels([("pi:USB_1", "csb1:USB")], sysm=sysm), [ce.ERROR])

    def test_other_usb_devices_are_not_named(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "rx:USB")]), [])

    def test_a_recorded_link_with_no_usb_wires_cannot_be_checked(self) -> None:
        sysm = system([device("pi"), device("csb1")], [link("pi", "csb1", "logic")])
        for places in (["csb1"], ["pi", "csb1"], ["rx"]):
            found = erc([], places=places, sysm=sysm)
            self.assertEqual([f.level for f in found], [ce.CANNOT], places)
            self.assertIn("D-327", found[0].text)

    def test_wires_through_an_isolator_do_not_clear_a_direct_link(self) -> None:
        # The system file still says Pi straight to CSB1: the two records disagree, so no plain OK.
        sysm = system([device("pi"), device("csb1")], [link("pi", "csb1", "logic")])
        found = erc([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB")], sysm=sysm)
        self.assertEqual(sorted(f.level for f in found), [ce.CANNOT, ce.OK])

    def test_the_real_files(self) -> None:
        found = [f for f in ce.run_erc(cm.load_wiring()) if f.rule == "USB isolator"]
        self.assertEqual([f.level for f in found], [ce.CANNOT, ce.CANNOT])


class RailSyncTests(unittest.TestCase):
    def rail(self, *wires, places=("csb1", "boost")):
        feeds = [(f"{p}:TRACK_A_1", f"{t}:RAIL_1") for p, t in zip(places, ("t1", "t2"))]
        return [f.level for f in erc(feeds + list(wires), rule="RailSync")]

    def test_two_boards_with_no_railsync_warn(self) -> None:
        self.assertEqual(self.rail(), [ce.WARN])

    def test_half_a_pair_warns(self) -> None:
        self.assertEqual(self.rail(("csb1:TRACK_A_1", "boost:RAILSYNC_C")), [ce.WARN])

    def test_one_wired_booster_is_fine(self) -> None:
        self.assertEqual(self.rail(("csb1:TRACK_A_1", "boost:RAILSYNC_C"), ("csb1:TRACK_A_2", "boost:RAILSYNC_D")), [])

    def test_boards_that_feed_no_track_are_not_named(self) -> None:
        self.assertEqual(erc([], places=["csb1", "boost"], rule="RailSync"), [])

    def test_one_board_needs_none(self) -> None:
        self.assertEqual(self.rail(places=("csb1",)), [])


if __name__ == "__main__":
    unittest.main()