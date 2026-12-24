"""Two false OKs in Cirkitt's checks, and RailSync left open (P5-511 gap list, T1, T2 and T4).

- cirkitt_checks: every booster output on one supply counts against that supply together, not each alone;
- cirkitt_usb: a Raspberry Pi USB link to an EX-CSB1 or an Arduino Mega with no USB isolator in it is never
  OK (D-327, D-451, D-267), and what is not recorded reads CANNOT CHECK;
- cirkitt_usb: of several EX-CSB1 that feed track, only one may have its RailSync input open.

Text only, no hardware. Every rating, gauge and length here is made up for the test."""

import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_usb as cu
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

    def rows_of(self, devices, links, **psu):
        psu = {"supply_v": 15.0, "supply_a": 5.0, **psu}
        tracks = [device(t, "track", draw_a=1.0) for t in ("a1", "a2")]
        return trip_rows(system([device("psu", "power", **psu), *devices, *tracks], links))

    def test_outputs_with_no_net_or_another_net_still_count(self) -> None:
        for nets in ((None, None), ("dcc", None), ("dcc", "dc")):
            for feed in ({}, {"current_a": 0.5}):
                outs = [link("boost", t, trip_a=5.0, **({"net": n} if n else {})) for t, n in zip(("a1", "a2"), nets)]
                rows = self.rows_of([device("boost", dcc_source=True, draw_a=0.2)],
                                    [link("psu", "boost", net="dc", **feed), *outs], supply_a=7.0)
                self.assertEqual([r.verdict for r in rows], [cc.WARN] * 2, (nets, feed))
        fits = [link("boost", "a1", trip_a=2.0), link("boost", "a2", net="dc", trip_a=2.0)]
        rows = self.rows_of([device("boost", dcc_source=True, draw_a=0.2)], [link("psu", "boost", net="dc"), *fits])
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT] * 2)      # it fits, but the net is not recorded as dcc

    def test_a_booster_recorded_as_a_supply_does_not_hide_its_trips(self) -> None:
        for facts in ({"supply_v": 15.0}, {"supply_a": 10.0}):
            rows = self.rows_of([device("boost", dcc_source=True, draw_a=0.2, **facts), device("cs", dcc_source=True, draw_a=0.1),
                                 device("b", "track")],
                                [link("psu", "boost", net="dc", current_a=0.5), link("psu", "cs", net="dc"),
                                 link("boost", "a1", net="dcc", trip_a=5.0, output="A"),
                                 link("boost", "a2", net="dcc", trip_a=5.0, output="B"), link("cs", "b", net="dcc", trip_a=1.0)])
            self.assertEqual(next(r for r in rows if "CS -> B" in r.subject).verdict, cc.WARN, facts)
            self.assertNotIn(cc.OK, [r.verdict for r in rows], facts)

    def test_an_output_recorded_backwards_still_counts(self) -> None:
        for trip, want in ((4.0, cc.WARN), (None, cc.CANNOT)):
            back = link("a2", "boost", net="dcc", **({"trip_a": trip} if trip else {}))
            rows = self.rows_of([device("cs", dcc_source=True, draw_a=0.1), device("boost", dcc_source=True, draw_a=0.2)],
                                [link("psu", "cs", net="dc"), link("psu", "boost", net="dc"),
                                 link("cs", "a1", net="dcc", trip_a=4.0), back])
            self.assertEqual(next(r for r in rows if "CS -> A1" in r.subject).verdict, want)

    def test_a_booster_behind_another_supply_is_not_ok(self) -> None:
        # The running current into the buck says nothing of the booster behind it at its trip.
        rows = self.rows_of([device("cs", dcc_source=True, draw_a=0.1), device("buck", "power", supply_v=12.0, supply_a=9.0),
                             device("boost", dcc_source=True, draw_a=0.1)],
                            [link("psu", "cs", net="dc"), link("psu", "buck", net="dc", current_a=0.5),
                             link("buck", "boost", net="dc"), link("cs", "a1", net="dcc", trip_a=1.0),
                             link("boost", "a2", net="dcc", trip_a=5.0)])
        self.assertEqual(next(r for r in rows if "CS -> A1" in r.subject).verdict, cc.CANNOT)

    def bucks(self, feeds, more=(), **psu):
        """Two 12 V supplies, each with a 4 A booster, behind ``feeds``."""
        devices = [device(k, "power", supply_v=12.0, supply_a=6.0) for k in ("k1", "k2")]
        devices += [device(b, dcc_source=True, draw_a=0.2) for b in ("b1", "b2")]
        links = [link("k1", "b1", net="dc"), link("k2", "b2", net="dc"), link("b1", "a1", net="dcc", trip_a=4.0),
                 link("b2", "a2", net="dcc", trip_a=4.0)]
        return self.rows_of([*devices, *more], links + feeds, **psu)

    def test_a_supply_that_feeds_only_other_supplies_is_named(self) -> None:
        # B1 of the final review: one 5 A supply behind two 4 A trips read OK in every row.
        one = [link("psu", "k1", net="dc", current_a=0.5), link("k1", "k2", net="dc", current_a=0.5)]
        for feeds in ([link("psu", k, net="dc", current_a=0.5) for k in ("k1", "k2")],
                      [link("psu", k, net="dc") for k in ("k1", "k2")], [link("psu", k) for k in ("k1", "k2")], one):
            rows = self.bucks(feeds)
            self.assertEqual([r.verdict for r in rows], [cc.CANNOT] * 2, feeds)
            for row in rows:
                self.assertTrue(any(f.startswith("PSU: ") and "another supply" in f for f in row.missing), row.missing)

    def test_a_supply_at_any_depth_is_named_and_a_loop_ends(self) -> None:
        chain = [device("top", "power", supply_v=48.0, supply_a=2.0), device("fuse", "power")]
        feeds = [link("top", "fuse", net="dc"), link("fuse", "psu", net="dc", current_a=0.1),
                 link("psu", "k1", net="dc", current_a=0.1), link("psu", "k2", net="dc", current_a=0.1)]
        for row in self.bucks(feeds, chain):
            self.assertEqual(row.verdict, cc.CANNOT)
            for name in ("TOP: ", "PSU: "):
                self.assertTrue(any(f.startswith(name) for f in row.missing), (name, row.missing))
        loop = [link("k1", "k2", net="dc", current_a=0.1), link("k2", "k1", net="dc", current_a=0.1)]
        self.assertEqual([r.verdict for r in self.bucks(loop)], [cc.CANNOT] * 2)
        ring = [link("x", "y", net="dc"), link("y", "x", net="dc"), link("y", "k1", net="dc"), link("y", "k2", net="dc")]
        rows = self.bucks(ring, [device("x", "power"), device("y", "power")])
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT] * 2)        # fed by a ring with no supply in it

    def test_a_supply_on_mains_alone_has_nothing_above_it(self) -> None:
        feeds = [link("mains", k, net="ac") for k in ("k1", "k2")]
        self.assertEqual([r.verdict for r in self.bucks(feeds, [device("mains", "power")])], [cc.OK] * 2)

    def test_a_rated_source_on_an_ac_link_is_a_supply_above(self) -> None:
        strip = [device("strip", "power")]
        for feeds, more in (([link("psu", k, net="ac") for k in ("k1", "k2")], []),
                            ([link("psu", "strip", net="ac")] + [link("strip", k, net="ac") for k in ("k1", "k2")], strip)):
            for row in self.bucks(feeds, more):
                self.assertEqual(row.verdict, cc.CANNOT)
                self.assertTrue(any(f.startswith("PSU: ") and "if PSU is the mains" in f for f in row.missing), row.missing)

    def test_an_upper_feed_with_no_net_says_what_clears_it(self) -> None:
        for row in self.bucks([link("mains", k) for k in ("k1", "k2")], [device("mains", "power")]):
            self.assertEqual(row.verdict, cc.CANNOT)
            self.assertTrue(any("ac if it is mains" in f for f in row.missing), row.missing)

    def test_an_upper_supply_does_not_hide_a_known_overload(self) -> None:
        rows = self.rows_of([device("k1", "power", supply_v=12.0, supply_a=6.0), device("b1", dcc_source=True, draw_a=0.2)],
                            [link("psu", "k1", net="dc", current_a=0.5), link("k1", "b1", net="dc"),
                             link("b1", "a1", net="dcc", trip_a=4.0, output="A"), link("b1", "a2", net="dcc", trip_a=4.0, output="B")])
        self.assertEqual([r.verdict for r in rows], [cc.WARN] * 2)

    def test_an_output_recorded_backwards_says_so(self) -> None:
        rows = self.rows_of([device("boost", draw_a=0.2)],
                            [link("psu", "boost", net="dc"), link("a2", "boost", net="dcc", trip_a=2.0),
                             link("boost", "a1", net="dcc", trip_a=2.0)])
        row = next(r for r in rows if "BOOST -> A1" in r.subject)
        self.assertEqual(row.verdict, cc.CANNOT)
        self.assertIn("the wrong way round", row.text)
        self.assertFalse([f for f in row.missing if "supply_a" in f], row.missing)

    def test_a_rating_without_end_is_refused(self) -> None:
        for value in (float("inf"), float("nan")):
            with self.assertRaises(ls.SystemError_):
                system([device("psu", "power", supply_a=value)], [])

    def test_a_load_fed_twice_counts_once_and_known_loads_count(self) -> None:
        boost = [device("stop", "power"), device("boost", dcc_source=True, draw_a=0.1)]
        feeds = [link("psu", "stop", net="dc"), link("stop", "boost", net="dc"), link("boost", "a1", net="dcc", trip_a=2.5)]
        twice = [link("psu", "lamp", net="dc"), link("stop", "lamp", net="dc")]
        rows = self.rows_of([*boost, device("lamp", "output", draw_a=0.3)], feeds + twice, supply_a=3.0)
        self.assertEqual([r.verdict for r in rows], [cc.OK])                                       # 2.9 A
        half = [device("bar", "power"), device("l0", "output", draw_a=1.0), device("l1", "output")]
        rows = self.rows_of(boost + half, feeds + [link("psu", "bar", net="dc"), link("bar", "l0", net="dc"),
                                                   link("bar", "l1", net="dc")], supply_a=3.0)
        self.assertEqual([r.verdict for r in rows], [cc.WARN])                                     # 3.6 A known

    def test_a_board_of_kind_power_with_outputs_needs_its_draw(self) -> None:
        rows = self.rows_of([device("boost", "power", dcc_source=False)],
                            [link("psu", "boost", net="dc"), link("boost", "a1", net="dcc", trip_a=4.0)])
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])

    def test_a_power_device_that_feeds_nothing_needs_its_draw(self) -> None:
        rows = self.rows_of([device("boost", dcc_source=True, draw_a=0.1), device("heater", "power")],
                            [link("psu", "boost", net="dc"), link("psu", "heater", net="dc"),
                             link("boost", "a1", net="dcc", trip_a=2.0)])
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])

    def test_facts_that_leave_the_sum_unknown(self) -> None:
        good = [device("boost", dcc_source=True, draw_a=0.1)]
        links = [link("psu", "boost", net="dc"), link("boost", "a1", net="dcc", trip_a=2.0)]
        cases = (([device("b2", draw_a=0.1)], [link("psu", "b2", net="dc", current_a=0.3), link("b2", "a2")], "net (dc or dcc)"),
                 ([device("b2", dcc_source=True, draw_a=0.1)], [link("psu", "b2", net="dc")], "its track outputs"),
                 ([device("lamps", "output", draw_a=0.1)], [link("psu", "lamps", net="dc", trip_a=1.0)], "remove trip_a"))
        for devices, extra, fact in cases:
            rows = [r for r in self.rows_of(good + devices, links + extra) if "BOOST" in r.subject]
            self.assertEqual([r.verdict for r in rows], [cc.CANNOT], fact)
            self.assertTrue(any(fact in f for f in rows[0].missing), rows[0].missing)

    def test_a_link_with_no_net_out_of_a_booster_is_not_a_plain_load(self) -> None:
        for facts in ({}, {"current_a": 0.3}):
            rows = self.rows_of([device("boost", dcc_source=True, draw_a=0.1), device("box", "output", draw_a=0.1)],
                                [link("psu", "boost", net="dc"), link("boost", "a1", net="dcc", trip_a=2.0),
                                 link("boost", "box", **facts)])
            self.assertEqual([r.verdict for r in rows], [cc.CANNOT], facts)

    def test_a_running_current_on_a_plain_load_is_used(self) -> None:
        lamp = [device("boost", dcc_source=True, draw_a=0.1), device("lamp", "output")]
        links = [link("psu", "boost", net="dc"), link("boost", "a1", net="dcc", trip_a=2.0)]
        for amps, want in ((1.0, cc.OK), (3.0, cc.WARN)):
            rows = self.rows_of(lamp, links + [link("psu", "lamp", net="dc", current_a=amps)])
            self.assertEqual([r.verdict for r in rows], [want])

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


def usb_verdicts(devices, links):
    return [r.verdict for r in usb_rows(system(devices, links))]


def rail_verdicts(devices, links):
    return [r.verdict for r in cc.run_checks(system(devices, links)).results if r.check == "rail voltage"]


def isolator(ident="iso", **extra):
    return device(ident, **{"title": "USB isolator", "part": ISO, **extra})


VBUS = {"net": "dc", "volts": 5.0, "into": "usb"}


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

    def test_other_names_and_kinds_are_boards_too(self) -> None:
        for board in (device("x", title="Command station"), device("x", title="EX-CSB 1"), device("x", title="Arduino 2560"),
                      device("mega", "sensor"), device("mega", "output"), device("csb1", "power")):
            self.assertEqual(len(usb_rows(system([device("pi"), board], [link("pi", board["id"], "logic")]))), 1, board)
        for pi in (device("rpi"), device("pi5"), device("PI"), device("x", title="RaspberryPi 5"), device("x", title="RPi 5"),
                   device("pi_new", title="Replacement Pi"), device("sbc", title="KITT Pi"), device("sbc", live="pi"),
                   device("sbc", title="Raspberry-Pi 5"), device("kitt-pi")):
            self.assertEqual(len(usb_rows(system([pi, device("mega")], [link(pi["id"], "mega", "logic")]))), 1, pi)

    def test_an_isolator_is_known_by_its_recorded_part(self) -> None:
        usb = [link("pi", "iso", "logic", name="USB"), link("iso", "mega", "logic", name="USB")]
        for title in ("USB isolator (Mega)", "Data box"):                  # the part counts, not the title
            rows = usb_rows(system([device("pi"), isolator(title=title), device("mega")], usb))
            self.assertEqual([r.verdict for r in rows], [cc.SKIP], title)  # said out loud, never an OK
            self.assertIn("whether it is fitted", rows[0].text)
        for facts in ({"part": ""}, {"part": "", "title": "Isolator relay board"}, {"part": "relay-board"},
                      {"status": "placeholder"}, {"title": "Isolator (NOT FITTED, to buy)"}, {"spec": "planned"},
                      {"title": "USB isolator, not yet bought"}, {"title": "USB isolator (bypassed)"}, {"spec": "NOT-FITTED"},
                      {"title": "USB isolator, on order"}, {"title": "USB isolator (removed)"}, {"spec": "unfitted"},
                      {"spec": "not yet been fitted"}, {"spec": "isn't fitted"}):
            got = usb_verdicts([device("pi"), isolator(**facts), device("mega")], usb)
            self.assertIn(cc.CANNOT, got, facts)
            self.assertNotIn(cc.SKIP, got, facts)

    def test_a_board_named_after_its_isolator_is_still_a_board(self) -> None:
        for title in ("USB isolator and Mega", "Isolator", "Mega (no isolator yet)", "Mega with the Pi temperature bar"):
            self.assertEqual(usb_verdicts([device("pi"), device("mega", title=title)], [link("pi", "mega", "logic")]),
                             [cc.CANNOT], title)
        self.assertEqual(usb_verdicts([device("pi"), device("relay", title="Omega relay board")],
                                      [link("pi", "relay", "logic")]), [])

    def test_plain_words_do_not_refuse_an_isolator_and_a_refusal_says_why(self) -> None:
        usb = [link("pi", "iso", "logic", name="USB"), link("iso", "mega", "logic", name="USB")]
        for facts in ({"title": "USB isolator No. 2"}, {"title": "USB isolator (uncased)"}, {"spec": "not for high speed (12 Mbit/s)"},
                      {"spec": "5 kV, no external supply needed"}, {"spec": "cut to fit under the shelf"}):
            self.assertEqual(usb_verdicts([device("pi"), isolator(**facts), device("mega")], usb), [cc.SKIP], facts)
        late = [usb[0], {**usb[1], "status": "placeholder"}]
        for facts, links, why in (({"title": "USB isolator (bypassed)"}, usb, '"bypassed"'), ({"status": "placeholder"}, usb, "its status"),
                                  ({}, late, "one of its links is a placeholder")):
            row, = usb_rows(system([device("pi"), isolator(**facts), device("mega")], links))
            self.assertEqual(row.verdict, cc.CANNOT)
            self.assertTrue(any(why in f for f in row.missing), (why, row.missing))

    def test_an_isolator_with_three_usb_ends_clears_nothing(self) -> None:
        # Which device is on which side is not recorded: the third one may be a second Pi beside the board.
        devices = [device("pi"), isolator(), device("csb1"), device("sbc", title="KITT brain"), device("mega", regulator_v=5.0)]
        links = [link("pi", "iso", "logic", name="USB"), link("iso", "csb1", "logic", name="USB"),
                 link("sbc", "iso", "logic", name="USB"), link("sbc", "mega", **VBUS)]
        self.assertEqual(rail_verdicts(devices, links), [cc.CANNOT])
        self.assertEqual(set(usb_verdicts(devices, links)), {cc.CANNOT})
        fed = [device("pi"), isolator(), device("csb1"), device("aux", "power", supply_v=5.0)]
        self.assertEqual(usb_verdicts(fed, links[:2] + [link("aux", "iso", net="dc", name="USB-C")]), [cc.SKIP])

    def test_an_unnamed_end_is_found_from_either_end_and_beside_a_pi(self) -> None:
        sbc, mega = device("sbc", title="KITT brain"), device("mega")
        row, = usb_rows(system([sbc, mega], [link("mega", "sbc", "logic", name="USB")]))
        self.assertIn("may be the Pi", row.text)
        row, = usb_rows(system([device("pi"), mega], [link("pi", "mega", "logic", name="USB")]))
        self.assertIn("is reached from PI", row.text)
        # It feeds the Pi, so it shares the Pi's 0 V, whatever isolator the Pi has on another link.
        devices = [device("pi"), isolator(), device("csb1"), sbc, mega]
        links = [link("sbc", "pi", net="dc"), link("pi", "iso", "logic", name="USB"), link("iso", "csb1", "logic", name="USB"),
                 link("sbc", "mega", "logic", name="USB")]
        self.assertIn(cc.CANNOT, usb_verdicts(devices, links))

    def test_a_board_or_a_pi_is_never_its_own_isolator(self) -> None:
        # Second final review: the isolator's part id typed on the Mega made its rail OK and removed every row.
        around = [device("psu_mega", "power", supply_v=9.0), device("ir", "sensor")]
        links = [link("pi", "mega", "logic", name="USB"), link("pi", "mega", **VBUS), link("psu_mega", "mega", net="dc", into="regulator"),
                 link("mega", "ir", "logic", name="pin 5")]
        mega = device("mega", title="Arduino Mega 2560", regulator_v=5.0, part=ISO)
        self.assertEqual(rail_verdicts([device("pi"), mega, *around], links), [cc.CANNOT])
        rows = usb_rows(system([device("pi"), mega, *around], links))
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT] * 2)
        for row in rows:
            self.assertTrue(any("recorded as a board" in f for f in row.missing), row.missing)
        usb = [link("pi", "x", "logic", name="USB"), link("x", "csb1", "logic", name="USB")]
        for facts, why in (({"regulator_v": 5.0}, "recorded as a board"), ({"regulator_a": 0.8}, "recorded as a board"),
                           ({"dcc_source": True}, "recorded as a board"), ({"dcc_source": False}, "recorded as a board"),
                           ({"live": "mega"}, "live key"), ({"live": "rfid"}, "live key"), ({"live": "pi"}, "live key"),
                           ({"title": "Arduino Mega 2560"}, "names a board"), ({"title": "EX-CSB1"}, "names a board"),
                           ({"title": "Raspberry Pi 4"}, "names a board or a Pi"), ({"title": "KITT Pi"}, "names a board or a Pi"),
                           ({"kind": "track"}, "track")):
            rows = usb_rows(system([device("pi"), device("x", **{"title": "Box", "part": ISO, **facts}), device("csb1")], usb))
            self.assertIn(cc.CANNOT, [r.verdict for r in rows], facts)
            self.assertNotIn(cc.SKIP, [r.verdict for r in rows], facts)
            self.assertTrue(any(why in f for r in rows for f in r.missing), (facts, [r.missing for r in rows]))
        for more in (link("s", "x", net="dc", into="regulator"), link("s", "x", net="dc", into="5v"), link("x", "t", net="dcc"), link("t", "x", net="dcc"),
                     link("x", "t", net="dc", trip_a=1.0)):
            rows = usb_rows(system([device("pi"), device("x", title="Box", part=ISO), device("csb1"), device("s", "power"), device("t", "track")],
                                   usb + [more]))
            self.assertNotIn(cc.SKIP, [r.verdict for r in rows], more)
            self.assertTrue(any("recorded as a board" in f for r in rows for f in r.missing), (more, [r.missing for r in rows]))
        for ident, title in (("mega", "Box"), ("x", "RaspberryPi 4"), ("rpi", "Box")):
            links = [link("pi", ident, "logic", name="USB"), link(ident, "csb1", "logic", name="USB")]
            rows = usb_rows(system([device("pi"), device(ident, title=title, part=ISO), device("csb1")], links))
            self.assertTrue(any("names a board or a Pi" in f for r in rows for f in r.missing), (ident, title))

    def test_an_isolator_named_after_what_it_joins_still_counts(self) -> None:
        for ident, title in (("iso_mega", "USB isolator (Mega)"), ("iso", "Raspberry Pi USB isolator"), ("pi_iso", "Pi isolator"),
                             ("iso-csb1", "USB isolator, Pi to EX-CSB1")):
            links = [link("pi", ident, "logic", name="USB"), link(ident, "mega", "logic", name="USB"), link(ident, "mega", **VBUS)]
            devices = [device("pi"), device(ident, title=title, part=ISO), device("mega", regulator_v=5.0)]
            self.assertEqual(usb_verdicts(devices, links), [cc.SKIP], title)
            self.assertEqual(rail_verdicts(devices, links), [cc.OK], title)
        links[2]["into"] = "5v"                       # what it feeds has that input, not the isolator
        self.assertEqual(usb_verdicts(devices, links), [cc.SKIP])

    def test_a_mistyped_part_id_is_named(self) -> None:
        links = [link("pi", "iso", "logic", name="USB"), link("iso", "mega", "logic", name="USB")]
        for part in ("adafruit-usb-isolator-2017", "Adafruit-USB-Isolator-2107", "adafruit-2107", "acme-isolator-xl-9"):
            row, = usb_rows(system([device("pi"), isolator(part=part), device("mega")], links))
            self.assertEqual(row.verdict, cc.CANNOT)
            self.assertTrue(any(f'"{part}"' in f and ISO in f and "part id" in f for f in row.missing), row.missing)
        row, = usb_rows(system([device("pi"), isolator(part="relay-board"), device("mega")], links))
        self.assertFalse(any("relay-board" in f for f in row.missing), row.missing)

    def test_an_unnamed_end_of_kind_power_does_not_clear_itself(self) -> None:
        # Only a feed into the isolator is a supply's; a data link, or a feed that is all it has there, clears nothing else.
        devices = [device("pi"), isolator(), device("csb1"), device("sbc", "power", title="Main computer"), device("mega", regulator_v=5.0)]
        base = [link("pi", "iso", "logic", name="USB"), link("iso", "csb1", "logic", name="USB"),
                link("sbc", "mega", "logic", name="USB"), link("sbc", "mega", **VBUS)]
        for feed in (link("sbc", "iso", "logic", name="USB"), link("sbc", "iso", net="dc", volts=5.0),
                     link("sbc", "iso", net="dc", volts=5.0, name="USB-C"), link("iso", "sbc", net="dc", volts=5.0)):
            self.assertEqual(rail_verdicts(devices, base + [feed]), [cc.CANNOT], feed)
            rows = [r for r in usb_rows(system(devices, base + [feed])) if "Main computer -> MEGA (USB)" in r.subject]
            self.assertEqual({r.verdict for r in rows}, {cc.CANNOT}, feed)

    def test_a_live_key_makes_a_pi_of_any_kind_known(self) -> None:
        devices = [device("x", "power", title="Raspberry Pi 5", live="pi"), isolator(), device("mega")]
        self.assertEqual(usb_verdicts(devices, [link("x", "iso", "logic", name="USB"), link("iso", "mega", "logic", name="USB")]), [cc.SKIP])

    def test_an_isolator_with_a_placeholder_link_clears_nothing(self) -> None:
        links = [link("pi", "iso", "logic", name="USB"), {**link("iso", "mega", "logic", name="USB"), "status": "placeholder"}]
        self.assertEqual(usb_verdicts([device("pi"), isolator(), device("mega")], links), [cc.CANNOT])

    def test_an_isolator_beside_an_unnamed_pi_clears_only_its_own_side(self) -> None:
        # The Pi is not known by its name; the isolator to the CSB1 says nothing of the bare link to the Mega.
        csb1, mega = device("csb1"), device("mega", regulator_v=5.0)
        bare = [link("sbc", "mega", "logic", name="USB"), link("sbc", "mega", **VBUS)]
        for sbc in (device("sbc", title="KITT brain"), device("sbc", "output", title="Main computer")):
            devices = [sbc, isolator(), csb1, mega]
            links = [link("sbc", "iso", "logic", name="USB"), link("iso", "csb1", "logic", name="USB"), *bare]
            rows = usb_rows(system(devices, links))
            self.assertEqual({r.verdict for r in rows}, {cc.CANNOT}, sbc)
            self.assertEqual(sum("-> MEGA" in r.subject for r in rows), 2)
            self.assertTrue(any('live = "pi"' in f for r in rows for f in r.missing))
            self.assertEqual(rail_verdicts(devices, links), [cc.CANNOT], sbc)
        hub = [link("sbc", "hub", "logic", name="USB"), link("hub", "iso", "logic", name="USB"), link("iso", "csb1", "logic"),
               link("hub", "mega", **VBUS)]
        self.assertEqual(rail_verdicts([device("sbc"), device("hub"), isolator(), csb1, mega], hub), [cc.CANNOT])

    def test_an_isolator_with_no_pi_recorded_cannot_be_checked(self) -> None:
        links = [link("sbc", "iso", "logic", name="data"), link("iso", "csb1", "logic"), link("sbc", "mega", "logic", name="serial")]
        rows = usb_rows(system([device("sbc"), isolator(), device("csb1"), device("mega")], links))
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT])
        links = [link("pi", "iso", "logic"), link("iso", "iso2", "logic"), link("iso2", "mega", "logic")]
        self.assertEqual(usb_verdicts([device("pi"), isolator(), isolator("iso2"), device("mega")], links), [cc.SKIP])
        links = [link("pi", "iso", net="dc", volts=5.0), link("iso", "mega", "logic")]
        self.assertEqual(usb_verdicts([device("pi"), isolator(), device("mega")], links), [cc.SKIP])

    def test_a_pi_supply_on_the_isolator_is_not_the_pi_behind_it(self) -> None:
        devices = [device("sbc", title="KITT brain"), device("psu_pi", "power", title="Pi power supply"), isolator(), device("csb1"),
                   device("mega", regulator_v=5.0)]
        links = [link("psu_pi", "iso", net="dc"), link("sbc", "iso", "logic", name="USB"), link("iso", "csb1", "logic", name="USB"),
                 link("sbc", "mega", **VBUS)]
        self.assertEqual(rail_verdicts(devices, links), [cc.CANNOT])
        self.assertEqual(usb_verdicts(devices, links), [cc.CANNOT] * 2)

    def test_what_is_not_a_path_from_a_pi_gets_no_row(self) -> None:
        pi, mega, csb1 = device("pi"), device("mega"), device("csb1")
        for devices, links in (
                ([device("m", title="Mega with the Pi temperature bar"), csb1], [link("m", "csb1", "logic")]),
                ([device("pi", title="Raspberry Pi 5, Mega host"), device("p2", title="Raspberry Pi 4")], [link("pi", "p2", "logic", name="USB")]),
                ([pi, device("bar", "power"), mega], [link("pi", "bar", "logic"), link("bar", "mega", net="ac")]),
                ([pi, device("s", "power", supply_v=5.0), mega], [link("s", "pi", net="dc"), link("s", "mega", net="dc")]),
                ([device("m", title="Raspberry Pi with Mega shield"), device("hub")], [link("m", "hub", "logic")]),
                ([pi, isolator()], [link("pi", "iso", "logic", name="USB")])):
            self.assertEqual(usb_verdicts(devices, links), [], [d["title"] for d in devices])

    def test_the_isolator_row_names_only_the_boards_behind_it(self) -> None:
        rows = usb_rows(system([device("pi"), device("hub"), isolator(), device("csb1"), device("mega")],
                               [link("pi", "hub", "logic", name="USB"), link("hub", "iso", "logic", name="USB"),
                                link("iso", "csb1", "logic", name="USB"), link("hub", "mega", "logic", name="USB")]))
        self.assertEqual([r.verdict for r in rows], [cc.CANNOT, cc.SKIP])
        self.assertIn("in front of CSB1.", rows[1].text)

    def test_a_pi_named_with_a_board_word_is_not_silent(self) -> None:
        for title in ("KITT Pi (Mega host)", "Pi 5 (DCC-EX command station host)", "Pi running Arduino IDE"):
            for ends in (("sbc", "mega"), ("mega", "sbc")):
                self.assertEqual(usb_verdicts([device("sbc", title=title), device("mega")], [link(*ends, "logic", name="USB")]),
                                 [cc.CANNOT], (title, ends))

    def test_a_link_that_is_not_usb_says_how_to_read_it(self) -> None:
        row, = usb_rows(system([device("pi"), device("csb1")], [link("pi", "csb1", "logic", name="WiFi")]))
        self.assertIn("no copper", row.text)
        row, = usb_rows(system([device("pi"), device("csb1")], [link("pi", "csb1", "logic", name="USB")]))
        self.assertNotIn("no copper", row.text)

    def test_a_rail_beside_a_bare_link_of_the_same_pair_is_not_ok(self) -> None:
        devices = [device("sbc", "power", title="Main computer"), device("mega", regulator_v=5.0)]
        self.assertEqual(rail_verdicts(devices, [link("sbc", "mega", "logic", name="USB"), link("sbc", "mega", **VBUS)]), [cc.CANNOT])

    def test_the_boards_are_read_once_for_a_run(self) -> None:
        # Every rail row used to read the whole drawing again.
        devices, links = [device("pi")], []
        for k in range(12):
            devices += [device(f"h{k}"), device(f"n{k}", regulator_v=5.0)]
            links += [link(devices[-4]["id"] if k else "pi", f"h{k}", "logic", name="USB"), link(f"h{k}", f"n{k}", **VBUS)]
        with mock.patch.object(cu, "bare_links", wraps=cu.bare_links) as read:
            rows = cc.run_checks(system(devices, links)).results
        self.assertEqual([r.verdict for r in rows if r.check == "rail voltage"], [cc.CANNOT] * 12)
        self.assertLessEqual(read.call_count, 2)

    def test_an_isolator_not_in_the_path_clears_nothing(self) -> None:
        base = [device("pi"), isolator(), device("mega")]
        for links in ([link("pi", "iso", "logic"), link("pi", "mega", "logic")],
                      [link("pi", "iso", "logic"), link("iso", "mega", "logic"), link("pi", "mega", net="dc", volts=5.0)]):
            self.assertIn(cc.CANNOT, usb_verdicts(base, links))

    def test_a_hub_or_an_unnamed_box_is_no_isolator(self) -> None:
        for title, name in (("USB hub", "x"), ("Box", "USB")):
            sysm = system([device("pi"), device("box", "output", title=title), device("mega", regulator_v=5.0)],
                          [link("pi", "box", "logic", name="USB"), link("box", "mega", "logic", name=name),
                           link("box", "mega", net="dc", volts=5.0, into="usb")])
            self.assertEqual([r.verdict for r in usb_rows(sysm)], [cc.CANNOT] * 2, title)
            rail = [r.verdict for r in cc.run_checks(sysm).results if r.check == "rail voltage"]
            self.assertEqual(rail, [cc.CANNOT], title)

    def test_any_middle_device_leaves_the_path_open(self) -> None:
        # S2 of the final review: these gave no row at all, or an OK rail.
        pi, mega = device("pi"), device("mega", regulator_v=5.0)
        usb = link("pi", "x", "logic", name="USB")
        five = {"net": "dc", "volts": 5.0, "into": "5v"}
        for middle, links in (
                (device("x", title="FTDI adapter"), [usb, link("x", "mega", "logic", name="serial")]),
                (device("x", title="Extension lead"), [link("pi", "x", "logic"), link("x", "mega", "logic")]),
                (device("x", title="Extension lead"), [link("x", "pi", "logic"), link("mega", "x", "logic")]),
                (device("x", title="Box"), [usb, link("x", "mega", **five)]),
                (device("x", "power", title="Powered USB hub"), [link("pi", "x", net="dc", volts=5.0), link("x", "mega", **VBUS)]),
                (device("x", "power", title="Box"), [link("x", "pi", **{**VBUS, "volts": 5.0}), link("x", "mega", **VBUS)]),
                (device("x", title="Level shifter"), [usb, link("mega", "x", net="dc", volts=5.0)]),
                (device("x", title="CAN gateway"), [usb, link("x", "mega", "logic", name="CAN")])):
            got = usb_verdicts([pi, middle, mega], links)
            self.assertIn(cc.CANNOT, got, (middle["title"], links))
            self.assertNotIn(cc.OK, rail_verdicts([pi, middle, mega], links), middle["title"])

    def test_two_middle_devices_leave_it_open_and_a_loop_ends(self) -> None:
        devices = [device("pi"), device("x"), device("y"), device("mega")]
        links = [link("pi", "x", "logic"), link("x", "y", "logic"), link("y", "x", "logic"), link("y", "mega", "logic")]
        self.assertEqual(usb_verdicts(devices, links), [cc.CANNOT])

    def test_a_gateway_behind_an_isolator_is_clear(self) -> None:
        devices = [device("pi"), isolator(), device("gw", title="CAN gateway"), device("mega"), device("mega_2")]
        links = [link("pi", "iso", "logic", name="USB"), link("iso", "gw", "logic", name="USB"),
                 link("gw", "mega", "logic", name="CAN"), link("gw", "mega_2", "logic", name="CAN")]
        self.assertEqual(usb_verdicts(devices, links), [cc.SKIP])

    def test_a_shared_supply_is_not_a_usb_path(self) -> None:
        devices = [device("pi"), device("mains", "power"), device("bar", "power"), device("s1", "power", supply_v=5.0),
                   device("s2", "power", supply_v=9.0), device("mega")]
        links = [link("mains", "s1", net="ac"), link("mains", "s2", net="ac"), link("s1", "pi", net="dc", name="USB-C"),
                 link("s2", "bar", net="dc"), link("bar", "mega", net="dc")]
        self.assertEqual(usb_verdicts(devices, links), [])

    def test_other_devices_get_no_row(self) -> None:
        sysm = system([device("pi"), device("screen", "output"), device("csb1"), device("mega"),
                       device("psu_mega", "power", title="Mega power supply"), device("psu_pi", "power")],
                      [link("pi", "screen", "logic"), link("csb1", "mega", "logic"), link("psu_mega", "pi", net="dc"),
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

    def test_the_pis_usb_power_into_an_unknown_board_is_not_an_ok_rail(self) -> None:
        sysm = system([device("pi"), device("node1", title="Sensor node", regulator_v=5.0)],
                      [link("pi", "node1", net="dc", volts=5.0, into="usb")])
        self.assertEqual([r.verdict for r in cc.run_checks(sysm).results if r.check == "rail voltage"], [cc.CANNOT])

    def test_a_pi_under_any_name_gives_no_ok_rail(self) -> None:
        # S1 of the final review: a Pi recorded under a new id or title read OK on the Mega's USB.
        mega = device("mega", regulator_v=5.0)
        for pi in (device("pi_new", title="Replacement Pi"), device("sbc", title="KITT Pi"), device("sbc", title="Main computer"),
                   device("x", "power", title="Raspberry Pi 5"), device("x", "power", title="Raspberry Pi 5", supply_v=5.0),
                   device("x", "power", title="KITT Pi")):
            links = [link(pi["id"], "mega", "logic", name="USB"), link(pi["id"], "mega", **VBUS)]
            self.assertEqual(rail_verdicts([pi, mega], links), [cc.CANNOT], pi)
            self.assertEqual(usb_verdicts([pi, mega], links), [cc.CANNOT] * 2, pi)

    def test_a_usb_supply_or_an_isolator_onto_the_rail_is_still_ok(self) -> None:
        mega = device("mega", regulator_v=5.0)
        self.assertEqual(rail_verdicts([device("psu", "power", supply_v=5.0), mega], [link("psu", "mega", net="dc", into="usb")]), [cc.OK])
        self.assertEqual(rail_verdicts([device("pi"), isolator(), mega], [link("pi", "iso", "logic", name="USB"),
                                                                          link("iso", "mega", **VBUS)]), [cc.OK])

    def test_a_usb_end_with_no_known_host_is_not_silent(self) -> None:
        mega = device("mega")
        self.assertEqual(usb_verdicts([device("hub"), device("laptop"), mega],
                                      [link("laptop", "hub", "logic", name="USB"), link("hub", "mega", "logic", name="USB")]), [cc.CANNOT])
        behind = [device("pi"), isolator(), device("hub"), mega]
        self.assertEqual(usb_verdicts(behind, [link("pi", "iso", "logic", name="USB"), link("iso", "hub", "logic", name="USB"),
                                               link("hub", "mega", "logic", name="USB")]), [cc.SKIP])

    def test_a_board_known_by_a_recorded_fact(self) -> None:
        for board in (device("node", title="Sensor node", regulator_v=5.0), device("node", live="mega"), device("node", part="arduino-mega-2560"),
                      device("node", title="EX-CommandStation"), device("x", "power", title="EX-CSB1")):
            self.assertEqual(usb_verdicts([device("pi"), board], [link("pi", board["id"], net="dc", volts=5.0)]), [cc.CANNOT], board)

    def test_a_powered_hub_and_a_longer_pi_title(self) -> None:
        sysm = system([device("main", title="Pi 5 16GB"), device("h", "power", title="Powered USB hub"), device("mega")],
                      [link("main", "h", "logic", name="USB"), link("h", "mega", "logic")])
        self.assertEqual(len(usb_rows(sysm)), 1)
        bar = system([device("bar", "output", title="Pi temperature bar"), device("mega")], [link("mega", "bar", "logic")])
        self.assertEqual(usb_rows(bar), [])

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

    def test_one_isolator_for_two_boards_is_not_ok(self) -> None:
        found = erc([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "hub:USB_UP"), ("hub:USB_DS_1", "csb1:USB"),
                     ("hub:USB_DS_2", "mega:USB")])
        self.assertEqual([f.level for f in found], [ce.WARN] * 2)
        self.assertIn("csb1, mega", found[0].text)

    def test_the_placed_part_and_the_record_must_agree_on_an_isolator(self) -> None:
        links = [link("pi", "iso", "logic", name="USB"), link("iso", "mega", "logic", name="USB")]
        for facts, want in (({}, []), ({"part": ""}, []), ({"status": "placeholder"}, [ce.CANNOT]), ({"part": "relay"}, [ce.CANNOT])):
            sysm = system([device("pi"), isolator(title="Box", **facts), device("mega")], links)
            self.assertEqual([f.level for f in erc([], places=["iso"], sysm=sysm)], want, facts)
        PLACES["box"] = "usb-hub-genesys-0610"                       # recorded as an isolator, placed as a hub
        sysm = system([device("pi"), isolator("box"), device("mega")],
                      [link("pi", "box", "logic", name="USB"), link("box", "mega", "logic", name="USB")])
        found = erc([], places=["box"], sysm=sysm)
        self.assertEqual([f.level for f in found], [ce.CANNOT])
        self.assertIn("another part id", found[0].text)

    def test_wires_through_a_refused_isolator_are_not_ok(self) -> None:
        wires = [("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB")]
        for facts, why in (({"regulator_v": 5.0}, "recorded as a board"), ({"status": "placeholder"}, "placeholder"),
                           ({"title": "USB isolator (removed)"}, "removed")):
            found = erc(wires, sysm=system([isolator(**facts)], []))
            self.assertEqual([f.level for f in found], [ce.CANNOT], facts)
            self.assertIn(why, found[0].text)
        self.assertEqual([f.level for f in erc(wires, sysm=system([isolator()], []))], [ce.OK])

    def test_other_usb_devices_are_not_named(self) -> None:
        self.assertEqual(self.levels([("pi:USB_1", "rx:USB")]), [])

    def test_a_recorded_link_with_no_usb_wires_cannot_be_checked(self) -> None:
        sysm = system([device("pi"), device("csb1")], [link("pi", "csb1", "logic")])
        for places in (["csb1"], ["pi", "csb1"], ["rx"]):
            found = erc([], places=places, sysm=sysm)
            self.assertEqual([f.level for f in found], [ce.CANNOT], places)
            self.assertIn("D-327", found[0].text)

    def test_a_board_known_only_by_its_part_cannot_be_checked(self) -> None:
        PLACES["node1"] = "arduino-mega-2560"
        sysm = system([device("pi"), device("node1", title="Sensor node")], [link("pi", "node1", "logic")])
        self.assertEqual([f.level for f in erc([], places=["node1"], sysm=sysm)], [ce.CANNOT])

    def test_the_pi_is_named_and_not_its_supply(self) -> None:
        sysm = system([device("psu_pi", "power"), device("pi"), device("csb1")],
                      [link("psu_pi", "pi", net="dc"), link("pi", "csb1", "logic", name="USB")])
        self.assertEqual([f.subject for f in erc([], places=["csb1"], sysm=sysm)], ["link pi - csb1"])

    def test_the_ok_names_what_it_does_not_check(self) -> None:
        text = erc([("pi:USB_1", "iso:USB_UP"), ("iso:USB_DS", "csb1:USB")])[0].text
        self.assertIn("0 V wire around it", text)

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
