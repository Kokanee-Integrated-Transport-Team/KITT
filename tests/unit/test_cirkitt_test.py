"""Tests for passive commissioning (cirkitt_test.py): steps, what KITT watches for (monotonic stamps from
this power-on only), readings, and stage changes recorded only in a test draft, behind the developer
gate and D-497, with a strict line in the admin audit, and a patch. Every test works on copies of
inventory.toml and occupancy.toml in a temporary folder. No GTK, no hardware."""

import ast
import datetime
import pathlib
import shutil
import tempfile
import tomllib
import unittest
from types import SimpleNamespace
from unittest import mock

from services.pi_services import cirkitt_edit as ed
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_test as ct
from services.pi_services import cirkitt_test_gui as ctg
from services.pi_services import kitt_inventory as ki
from services.pi_services import link_admin as lad
from services.pi_services import link_decode as ld
from services.pi_services import link_layout as lay
from services.pi_services import link_monitor as lm
from services.pi_services import link_sensors as lsens
from services.pi_services import occupancy as occ

PI = pathlib.Path(ct.__file__).parent
UTC = datetime.timezone.utc
COMMAND = ct.DistrictMap({"mega:B1": (("Main", "command"),)})   # B1 on a command station district (D-630)

# Three detectors, none commissioned, whatever the repository's occupancy.toml says today. B1's table names
# B2's sensor in a comment; B3's table has no commissioned line and an uncommissioned reader comes after it.
THREE_DETECTORS = """schema_version = 1

[[detectors]]
block = "west_curve"
# the neighbour has sensor = "mega:B2"
sensor = "mega:B1"
commissioned = false
date = "2026-12-12"

[[detectors]]
block = "east_curve"
sensor = "mega:B2"
commissioned = false
date = "2026-12-13"

[[detectors]]
block = "north_main"
sensor = "mega:B3"

[[rfid_readers]]
id = "RFID-A"
commissioned = false
"""


def fixture_inventory_text() -> str:
    """The repository's inventory with B1's detector at "tested", the stage these tests start from,
    whatever its real stage is today (it changes as the owner wires and unwires it)."""
    return ct.set_stage(ki.DEFAULT_INVENTORY.read_text(encoding="utf-8"), "bd20_b1", "tested", "2026-12-10",
                        "test fixture")


class FakeSession:
    """Stands in for kitt_admin.AdminSession: developer mode, remote (D-497), and the audit."""

    def __init__(self) -> None:
        self.developer, self.remote, self.audit_fails = True, False, False
        self.user = "dev1"
        self.lines = []

    def may_output(self, what: str) -> str:
        return f"Refused: {what}. This KITT LINK session is remote (D-497)." if self.remote else ""

    def audit(self, event: str, strict: bool = False, **extra) -> None:
        if self.audit_fails:
            if strict:
                raise OSError("disk full")
            return
        self.lines.append(dict({"ts": "local", "user": self.user, "event": event, "strict": strict}, **extra))

    def recorder(self) -> ct.Recorder:
        def guard(what: str) -> str:              # as KITT LINK's cirkitt_guard
            return lad.cirkitt_output_refused(self.developer, self.may_output, what)
        return ct.Recorder(guard, self.audit, lambda: self.user)


def reading(value, mono, since_mono=None, ts=1_766_000_000.0):
    since_mono = mono if since_mono is None else since_mono
    return lsens.Reading(value, ts, ts, "", mono, since_mono)


def live(readings=None, power="ON", power_mono=10.0, tag=None, tracks=None, alerts=(), view="live", previous=None,
         mega_open=0.5, mega_blind="", heard=float("inf"), gap_end=None):
    """KITT LINK's in-memory state, as watch() reads it, built from the real Reading and Fact classes."""
    readings = readings or {}
    fact = None if power is None else ld.Fact("<p1>" if power == "ON" else "<p0>", 0.0, power_mono)
    if tracks is None:
        tracks = {} if power is None else {"": power}
    last = SimpleNamespace(power=fact, power_tracks=tracks, tag=tag)
    sensors = SimpleNamespace(reading=readings.get, readings=readings, faults=lambda link, track=None: list(alerts),
                              previous=dict(previous or {}),
                              heard_mono=lambda link: heard if link == "rfid" else None,
                              rx_gap_end=lambda link: gap_end if link == "rfid" else None)
    last.links = {"rfid": ld.Fact("open", 0.0, mega_open)} if mega_open is not None else {}
    return SimpleNamespace(sensors=sensors, last=last, board_view=lambda link, fact: (view, "" if view == "live" else "restarted"),
                           blind_reason=lambda link: mega_blind if link == "rfid" else "",
                           usb_watching=lambda link: False)


def mega_reports(times, extra=()):
    """(mono, direction, line) for a Mega link opened at 0.6 that reports B1 and B2 CLEAR at each time."""
    out = [(0.6, "open", "")] + list(extra)
    for t in times:
        out += [(t, "rx", "OCC B1 CLEAR"), (t + 0.01, "rx", "OCC B2 CLEAR")]
    return sorted(out, key=lambda event: event[0])


def book_state(events, power_mono=10.0, mega_open=0.5):
    """watch()'s state over a real SensorBook fed the rfid events. The link's open time is ``mega_open``, not
    the newest "open" event, so a case meant for the link-open rule must give it (F256-M2)."""
    book = lsens.SensorBook()
    for mono, direction, line in events:
        book.update("rfid", direction, line, 1_766_000_000.0 + mono, mono=mono)
    state = live(power_mono=power_mono, mega_open=mega_open)
    state.sensors = book
    return state


class StepTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inv = ki.parse(tomllib.loads(fixture_inventory_text()))
        self.steps = ct.steps_for(self.inv, cm.load_wiring(), {"B1": "west_curve", "B2": "east_curve"})

    def test_detector_steps_name_the_power_ban(self) -> None:
        own = [s for s in self.steps if s.item == "bd20_b1"]
        mine = [s for s in own if s.kind == "watch"]
        self.assertEqual([s.id for s in mine], ["bd20_b1:clear", "bd20_b1:occupied", "bd20_b1:clear-again"])
        # its wires are planned, so their readings are refused (test_cirkitt_planned.py)
        self.assertTrue(all(s.kind == "typed" and "planned" in s.refusal for s in own[3:]))
        self.assertTrue(all(s.kind == "watch" and s.channel == "occ:B1" for s in mine))
        self.assertTrue(all("D-630" in s.do and s.refusal for s in mine))   # no district recorded today: refused
        self.assertTrue(all("by eye" not in s.do for s in mine))                # M4
        allowed = [s for s in ct.steps_for(self.inv, None, {"B1": "west_curve", "B2": "east_curve"}, COMMAND)
                   if s.item == "bd20_b1"]
        self.assertIn("west_curve", allowed[1].do)
        self.assertTrue(all("power ban" in s.do and "DCC on the rails" in s.do for s in allowed))

    def dmap(self, *districts):
        return ct.DistrictMap({k: tuple(v) for k, v in self._by_sensor(districts).items()})

    @staticmethod
    def _by_sensor(districts):
        out = {}
        for name, station, sensors in districts:
            for sensor in sensors:
                out.setdefault(sensor, []).append((name, station))
        return out

    def mine(self, districts, duplicates=()):
        return [s for s in ct.steps_for(self.inv, None, {"B1": "west_curve"}, districts, duplicates)
                if s.item == "bd20_b1"]

    def test_d630_is_an_allow_list(self) -> None:
        live_ok = live({"occ:B1": reading("OCCUPIED", 22.0)})
        refused = {
            "booster A1": self.dmap(("A1", "booster", ["mega:B1"])),
            "booster A2": self.dmap(("A2", "booster", ["mega:B1"])),
            "lower-case booster": self.dmap(("a1", "booster", ["mega:B1"])),
            "renamed booster district": self.dmap(("North loop", "booster", ["mega:B1"])),
            "typo in the station": self.dmap(("B", "comand", ["mega:B1"])),
            "capitalised station": self.dmap(("B", "Command", ["mega:B1"])),
            "substring": self.dmap(("B", "commandx", ["mega:B1"])),
            "outer space": self.dmap(("B", "command ", ["mega:B1"])),
            "PROG": self.dmap(("PROG", "prog", ["mega:B1"])),
            "not recorded": self.dmap(("B", "command", ["mega:B2"])),
            "listed twice": self.dmap(("B", "command", ["mega:B1"]), ("C", "command", ["mega:B1"])),
            "unusable data": ct.DistrictMap({}, "x.toml: a districts entry is not a table"),
            "no data": None,
        }
        for why, districts in refused.items():
            mine = self.mine(districts)
            self.assertEqual(len(mine), 3, why)
            for step in mine:
                self.assertIn("D-630", step.refusal, why)
                self.assertEqual(step.do, step.refusal, why)            # M4: no instructions on a refused step
                self.assertEqual(ct.watch(step, live_ok, 20.0, 22.6)[0], ct.FAIL, why)
        self.assertIn("[[districts]]", self.mine(refused["not recorded"])[0].refusal)   # names the missing fact
        # M1: one sensor on two blocks
        dup = self.mine(self.dmap(("B", "command", ["mega:B1"])), duplicates=["B1"])
        self.assertTrue(all("more than one block" in s.refusal for s in dup))
        # a command station district, whatever its name after D-589, is allowed
        mine = self.mine(self.dmap(("Main renamed", "command", ["mega:B1"])))
        self.assertTrue(all(s.refusal == "" for s in mine))
        occupied = next(s for s in mine if s.id.endswith(":occupied"))
        self.assertEqual(ct.watch(occupied, live_ok, 20.0, 22.6)[0], ct.PASS)

    def test_refused_step_never_counts_as_passed(self) -> None:
        # M2
        step = self.mine(None)[0]
        missing = ct._not_passed([step], {step.id: ct.Outcome(ct.PASS, "now", "seen", 10.0)}, 10.0)
        self.assertTrue(missing and "refused" in missing[0])

    def test_detector_districts_reader(self) -> None:
        self.assertEqual(ct.detector_districts().by_sensor, {})                  # no D-440 data yet: all refused
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)
        good = folder / "good.toml"
        good.write_text('[[districts]]\nname = "A2"\nstation = "booster"\ndetectors = ["mega:B1"]\n', encoding="utf-8")
        self.assertEqual(ct.detector_districts([good]).by_sensor, {"mega:B1": (("A2", "booster"),)})
        bad = folder / "bad.toml"
        bad.write_text('districts = ["A1"]\n', encoding="utf-8")
        self.assertIn("not a table", ct.detector_districts([bad]).problem)          # M5: no exception
        # R6-M3: a malformed entry beside a good one (A8), an unreadable file (A11), a non-list (A10):
        # the whole map is unusable, so a command entry cannot outvote a broken booster record
        command = folder / "command.toml"
        command.write_text('[[districts]]\nname = "Main"\nstation = "command"\ndetectors = ["mega:B1"]\n',
                           encoding="utf-8")
        mixed = folder / "mixed.toml"
        mixed.write_text('[[districts]]\nname = "Main"\nstation = "command"\ndetectors = ["mega:B1"]\n'
                         '[[districts]]\nname = "A1"\nstation = 5\ndetectors = ["mega:B1"]\n', encoding="utf-8")
        self.assertIn("does not match the schema", ct.detector_districts([mixed]).problem)
        missing = folder / "missing.toml"
        self.assertIn("cannot be read", ct.detector_districts([command, missing]).problem)
        notlist = folder / "notlist.toml"
        notlist.write_text('districts = 5\n', encoding="utf-8")
        self.assertIn("not a list", ct.detector_districts([command, notlist]).problem)
        for district_map in (ct.detector_districts([mixed]), ct.detector_districts([command, missing])):
            self.assertIn("cannot be used", ct.district_refusal("B1", district_map))
        # both files are read (A19): a booster record in the second file joins the first's command record
        booster = folder / "booster.toml"
        booster.write_text('[[districts]]\nname = "A1"\nstation = "booster"\ndetectors = ["mega:B1"]\n',
                           encoding="utf-8")
        self.assertIn("more than one district", ct.district_refusal("B1", ct.detector_districts([command, booster])))
        self.assertEqual(ct.district_refusal("B1", ct.detector_districts([command])), "")
        self.assertEqual(list(ct.DISTRICT_FILES), [ki.DEFAULT_INVENTORY.parent / "kitt-system.toml",
                                                   ki.DEFAULT_INVENTORY])
        spaced = folder / "spaced.toml"
        spaced.write_text('[[districts]]\nname = "Main"\nstation = "command\\t"\ndetectors = ["mega:B1"]\n',
                          encoding="utf-8")
        self.assertIn("only a command station", ct.district_refusal("B1", ct.detector_districts([spaced])))   # R6-M1
        capital = folder / "capital.toml"                                         # R7-M3 (G24): case, via the reader
        capital.write_text('[[districts]]\nname = "Main"\nstation = "Command"\ndetectors = ["mega:B1"]\n',
                           encoding="utf-8")
        self.assertIn("only a command station", ct.district_refusal("B1", ct.detector_districts([capital])))
        occupancy = folder / occ.CONFIG_FILE
        occupancy.write_text('detectors = ["x"]\n', encoding="utf-8")
        self.assertEqual((ct.detector_blocks(folder), ct.duplicate_detectors(folder)), ({}, []))
        occupancy.write_text('[[detectors]]\nblock = "a"\nsensor = "mega:B1"\n[[detectors]]\nblock = "b"\n'
                             'sensor = "mega:B1"\n', encoding="utf-8")
        self.assertEqual(ct.duplicate_detectors(folder), ["B1"])

    def test_detector_steps_watch_the_others(self) -> None:
        mine = [s for s in self.steps if s.item == "bd20_b1" and s.kind == "watch"]
        self.assertTrue(all("occ:B2" in s.others for s in mine))   # every detector step watches the others

    def test_unmodelled_detector_gets_the_power_note(self) -> None:
        # T5 (R5): det_b2 has no mega detectors channel; at "installed" it gets a by-eye step naming the ban.
        inv = ki.parse(tomllib.loads(ct.set_stage(fixture_inventory_text(), "det_b2", "installed", "2026-12-20", "x")))
        mine = [s for s in ct.steps_for(inv, None, {}) if s.item == "det_b2"]
        self.assertTrue(mine)
        self.assertTrue(all(s.kind == "manual" and "D-630" in s.refusal and "R5" in s.do for s in mine))   # V6-N1
        self.assertTrue(ct._not_passed(mine, {s.id: ct.Outcome(ct.PASS, "now", "yes", None) for s in mine}, None))
        # R7-S2 (G21): a command map that lists mega:B2 does not make the by-eye step passable
        both = ct.DistrictMap({"mega:B1": (("Main", "command"),), "mega:B2": (("Main", "command"),)})
        mapped = [s for s in ct.steps_for(inv, None, {}, both) if s.item == "det_b2"]
        self.assertTrue(mapped and all(s.kind == "manual" and "D-630" in s.refusal for s in mapped))

    def test_only_installed_or_tested_items(self) -> None:
        stages = {i.id: i.stage for i in self.inv.items}
        self.assertTrue(all(stages[s.item] in ct.TESTABLE for s in self.steps))
        self.assertTrue(any(s.kind == "manual" for s in self.steps))       # an item with nothing to watch

    def test_readings(self) -> None:
        step = ct.Step("x:wire:W1", "x", "typed", "w", "", "", expected_ohm=0.1)
        self.assertEqual(ct.check_reading(step, 0.12)[0], ct.PASS)
        self.assertEqual(ct.check_reading(step, 5.0)[0], ct.FAIL)
        self.assertEqual(ct.check_reading(step, None), (ct.FAIL, "open circuit"))
        result, evidence = ct.check_reading(step, -1.0)                      # F9-M2 (F48): no such resistance
        self.assertEqual(result, ct.FAIL)
        self.assertIn("measured -1 ohm", evidence)

    def test_detectors_pin_on_another_board_is_no_mega_channel(self) -> None:
        # F9-M2 (G7), R5: "B1" on a hut's own board is not the Mega's B1
        def item(board):
            pin = ki.PinUse("det_x", board, "D24", "digital-in", "firmware", firmware="detectors:B1")
            return ki.Item("det_x", "Block detector X", "sensor", "tested", pins=(pin,))

        self.assertEqual(ct.detector_channel(item("mega")), "B1")
        self.assertIsNone(ct.detector_channel(item("hut_h2")))
        [step] = ct.steps_for(SimpleNamespace(items=[item("hut_h2")]), None, {"B1": "west_curve"}, COMMAND)
        self.assertEqual(step.kind, "manual")
        self.assertIn("a detector the panel does not model", step.refusal)


class WatchTests(unittest.TestCase):
    """Monotonic stamps only, from this power-on, at or after Start: a reading taken before Start can
    never pass a step (no false commissioning evidence, status file 1.6.2 item 1)."""
    clear = ct.Step("d:clear", "d", "watch", "", "", "", "occ:B1", "CLEAR")
    occupied = ct.Step("d:occupied", "d", "watch", "", "", "", "occ:B1", "OCCUPIED", ("occ:B2",))
    tag = ct.Step("r:tag", "r", "watch", "", "", "", "tag", "TAG")

    def test_clear_needs_a_report_after_start(self) -> None:
        self.assertEqual(ct.watch(self.clear, live({"occ:B1": reading("CLEAR", 15.0)}), 20.0, 21.0)[0], ct.WAITING)
        result, evidence = ct.watch(self.clear, live({"occ:B1": reading("CLEAR", 20.5, 12.0)}), 20.0, 21.0)
        self.assertEqual(result, ct.PASS)
        self.assertIn("UTC", evidence)

    def test_occupied_must_change_after_start(self) -> None:
        was = live({"occ:B1": reading("OCCUPIED", 25.0, since_mono=15.0)})     # fresh report, old change
        self.assertEqual(ct.watch(self.occupied, was, 20.0, 26.0)[0], ct.WAITING)
        result, evidence = ct.watch(self.occupied, live({"occ:B1": reading("OCCUPIED", 22.0)}), 20.0, 22.5)
        self.assertEqual(result, ct.PASS)
        self.assertIn("2.0 s after Start", evidence)

    def test_reading_before_start_never_passes_even_with_a_newer_wall_clock(self) -> None:
        # The wall clock says the change is new (ts far ahead); the monotonic stamp says it is before Start.
        old = live({"occ:B1": reading("OCCUPIED", 18.0, ts=9e9)})
        for now in (20.5, 30.0, 20.0 + ct.WATCH_TIMEOUT_S + 1):
            self.assertNotEqual(ct.watch(self.occupied, old, 20.0, now)[0], ct.PASS)

    def test_no_monotonic_stamp_never_passes(self) -> None:
        unstamped = live({"occ:B1": lsens.Reading("OCCUPIED", 9e9, 9e9, "", None, None)})
        self.assertEqual(ct.watch(self.occupied, unstamped, 20.0, 25.0)[0], ct.WAITING)
        tagless = live(tag=ld.Fact("0A1B2C3D4E", 9e9, None))
        self.assertEqual(ct.watch(self.tag, tagless, 20.0, 25.0)[0], ct.WAITING)

    def test_only_this_power_on(self) -> None:
        # Start pressed before the power-on: a change between Start and the power-on is not this power-on's.
        state = live({"occ:B1": reading("OCCUPIED", 21.0)}, power_mono=22.0)
        self.assertEqual(ct.watch(self.occupied, state, 20.0, 23.0)[0], ct.WAITING)
        for power in ("OFF", None):
            state = live({"occ:B1": reading("OCCUPIED", 21.0)}, power=power)
            self.assertEqual(ct.watch(self.occupied, state, 20.0, 23.0)[0], ct.WAITING)
            result, evidence = ct.watch(self.occupied, state, 20.0, 20.0 + ct.WATCH_TIMEOUT_S + 1)
            self.assertEqual(result, ct.FAIL)
            self.assertRegex(evidence, "track power not seen|not every track is reported ON")
        unstamped_power = live({"occ:B1": reading("OCCUPIED", 21.0)}, power_mono=None)
        self.assertEqual(ct.watch(self.occupied, unstamped_power, 20.0, 23.0)[0], ct.WAITING)

    def test_own_track_off_refuses_even_with_another_on(self) -> None:
        # T2: MAIN OFF, PROG ON: a BD20 on an unpowered track reads CLEAR; that is no evidence.
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        state = live({"occ:B1": reading("CLEAR", 21.0)}, tracks={"": "ON", "A": "OFF", "B": "ON"})
        self.assertEqual(ct.watch(clear_again, state, 20.0, 22.0)[0], ct.WAITING)
        self.assertEqual(ct.watch(clear_again, live({"occ:B1": reading("CLEAR", 21.0)},
                                                   tracks={"": "ON", "A": "ON", "B": "ON"}), 20.0, 22.0)[0], ct.PASS)
        # F3: one letter after a reset (no bare <p1>) leaves the other output unknown: refused.
        self.assertEqual(ct.watch(clear_again, live({"occ:B1": reading("CLEAR", 21.0)}, tracks={"A": "ON"}),
                                  20.0, 22.0)[0], ct.WAITING)

    def test_real_power_on_burst_through_monitor_state(self) -> None:
        # F1: the CSB1 burst (test_link_monitor.test_power_burst_reads_as_one_word) proves power ON.
        state = lm.MonitorState()
        state.layout = lay.LayoutState(lay.load_layout(lay.DEFAULT_LAYOUT))
        lines = [(0.5, "", "open"), (1.0, "<p1 A>", "rx"), (1.1, "<p1 B>", "rx"), (1.2, "<p1>", "rx"),
                 (1.3, "<p1 MAIN>", "rx"), (1.4, "<p1 PROG>", "rx")]
        for mono, line, direction in lines:
            state.ingest(lm.Event(ts=1_766_000_000.0 + mono, link="csb1", dir=direction, line=line, mono=mono))
        stamp, why = ct.power_on(state)
        self.assertEqual(why, "")
        self.assertIsNotNone(stamp)
        state.ingest(lm.Event(ts=1_766_000_021.0, link="csb1", dir="rx", line="<p1 MAIN>", mono=21.0))
        self.assertEqual(ct.power_on(state)[1], "")        # names beside the bare entry are fine

    def monitor(self, *lines):
        state = lm.MonitorState()
        state.layout = lay.LayoutState(lay.load_layout(lay.DEFAULT_LAYOUT))
        for mono, line, direction in ((0.5, "", "open"),) + lines:
            state.ingest(lm.Event(ts=1_766_000_000.0 + mono, link="csb1", dir=direction, line=line, mono=mono))
        return state

    def test_power_line_clears_only_its_own_tracks_alert(self) -> None:
        # V2: '<p1 A>' does not clear a fault on B; a fault on B keeps power_on refused.
        state = self.monitor((1.0, "<p1>", "rx"), (2.0, "<* TRACK B ALERT OVERLOAD *>", "rx"), (3.0, "<p1 A>", "rx"))
        self.assertTrue(state.sensors.faults("csb1", "B"))
        self.assertIsNone(ct.power_on(state)[0])
        state.ingest(lm.Event(ts=1_766_000_004.0, link="csb1", dir="rx", line="<p1 MAIN>", mono=4.0))
        self.assertTrue(state.sensors.faults("csb1", "B"))                 # a name ends no alert (D-440)
        state.ingest(lm.Event(ts=1_766_000_005.0, link="csb1", dir="rx", line="<p1 B>", mono=5.0))
        self.assertEqual(state.sensors.faults("csb1"), [])

    def test_letter_off_before_the_bare_entry_refused(self) -> None:
        # V1: '<p1 A> <p0 B> <p1>' leaves B unproven; a later '<p1 B>' proves it; a restart forgets it.
        state = self.monitor((1.0, "<p1 A>", "rx"), (1.1, "<p0 B>", "rx"), (1.2, "<p1>", "rx"))
        stamp, why = ct.power_on(state)
        self.assertIsNone(stamp)
        self.assertIn("B OFF", why)
        state.ingest(lm.Event(ts=1_766_000_002.0, link="csb1", dir="rx", line="<p1 B>", mono=2.0))
        self.assertEqual(ct.power_on(state)[1], "")
        twice = self.monitor((1.0, "<p1 A>", "rx"), (1.1, "<p0 B>", "rx"), (1.2, "<p1>", "rx"), (3.0, "<p1>", "rx"))
        self.assertIn("B OFF", ct.power_on(twice)[1])                      # M3: kept across a second bare entry
        off_on = self.monitor((1.0, "<p0 A>", "rx"), (1.1, "<p0 B>", "rx"), (1.2, "<p0>", "rx"),
                              (5.0, "<p1 A>", "rx"), (5.1, "<p1 B>", "rx"), (5.2, "<p1>", "rx"))
        self.assertEqual(ct.power_on(off_on)[1], "")                       # a normal off and on cycle

    def test_fault_inside_the_window_moves_the_base(self) -> None:
        # F2: an alert that began and ended (NORMAL at 23.0) after Start: a CLEAR from 21.5 never passes.
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        state = live({"occ:B1": reading("CLEAR", 21.5), "alert:A": reading("NORMAL", 23.0)})
        self.assertEqual(ct.power_on(state)[0], 23.0)
        self.assertEqual(ct.watch(clear_again, state, 20.0, 23.5)[0], ct.WAITING)
        self.assertEqual(ct.watch(clear_again, live({"occ:B1": reading("CLEAR", 24.0),
                                                     "alert:A": reading("NORMAL", 23.0)}), 20.0, 24.5)[0], ct.PASS)
        unstamped = live({"occ:B1": reading("CLEAR", 21.5), "alert:A": lsens.Reading("NORMAL", 1.0, 1.0, "", None, None)})
        self.assertIsNone(ct.power_on(unstamped)[0])

    def test_settle_on_the_clear_branch(self) -> None:
        # N2
        self.assertEqual(ct.watch(self.clear, live({"occ:B1": reading("CLEAR", 21.8, 12.0)}), 20.0, 22.0)[0],
                         ct.WAITING)
        self.assertEqual(ct.watch(self.clear, live({"occ:B1": reading("CLEAR", 21.8, 12.0)}), 20.0, 22.3)[0],
                         ct.PASS)

    def test_letters_without_a_bare_entry_refused(self) -> None:
        # N3
        state = live({"occ:B1": reading("CLEAR", 21.0)}, tracks={"A": "ON", "B": "ON"})
        self.assertIsNone(ct.power_on(state)[0])

    def test_late_report_says_seen_not_settled(self) -> None:
        # N4
        late = 20.0 + ct.WATCH_TIMEOUT_S - 0.2
        result, evidence = ct.watch(self.occupied, live({"occ:B1": reading("OCCUPIED", late)}), 20.0,
                                    20.0 + ct.WATCH_TIMEOUT_S + 0.1)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("seen, not settled", evidence)

    def test_clear_fails_on_an_occupied_blip_between_ticks(self) -> None:
        # R5-N7: CLEAR at 21.0, OCCUPIED at 21.2, CLEAR at 21.3, ticks at 21.1 and 21.9
        blip = live({"occ:B1": reading("CLEAR", 21.3)}, previous={"occ:B1": reading("OCCUPIED", 21.2)})
        result, evidence = ct.watch(self.clear, blip, 20.0, 21.9)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("was OCCUPIED after Start", evidence)
        first = live({"occ:B1": reading("CLEAR", 21.3)})                  # the first report after KITT LINK starts
        self.assertEqual(ct.watch(self.clear, first, 20.0, 21.9)[0], ct.PASS)
        # M6: an unstamped own OCCUPIED fails
        unstamped = live({"occ:B1": lsens.Reading("OCCUPIED", 9e9, 9e9, "", 21.0, None)})
        self.assertEqual(ct.watch(self.clear, unstamped, 20.0, 21.9)[0], ct.FAIL)

    def test_mega_view_gap_fails_detector_steps(self) -> None:
        # R6-S1: a Mega outage or restart after Start: the own detector and the neighbours cannot be trusted.
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR", ("occ:B2",))
        own = {"occ:B1": reading("CLEAR", 21.0)}
        cases = {
            "not live": live(own, mega_blind="DecoderPro has the port, not tapped"),
            "reopened": live(own, mega_open=20.5),
            "not open": live(own, mega_open=None),
            "restarted": live(dict(own, **{"mega:ready": reading("READY kitt_mega", 20.7)})),
        }
        for why, state in cases.items():
            for step in (self.clear, self.occupied, clear_again):
                result, evidence = ct.watch(step, state, 20.0, 22.0)
                self.assertEqual(result, ct.FAIL, (why, step.id))
                self.assertIn("Mega", evidence, why)
        # other_changed: a neighbour quiet on record during a gap is not taken as quiet
        neighbour = live({"occ:B1": reading("OCCUPIED", 21.0), "occ:B2": reading("CLEAR", 5.0)}, mega_open=20.5)
        self.assertEqual(ct.watch(self.occupied, neighbour, 20.0, 22.0)[0], ct.FAIL)
        before = live(dict(own, **{"mega:ready": reading("READY kitt_mega", 5.0)}))      # READY before Start: fine
        self.assertEqual(ct.watch(clear_again, before, 20.0, 22.0)[0], ct.PASS)

    def test_mega_silence_or_garbled_ready_fails_detector_steps(self) -> None:
        # R7-S1: a restart whose READY is lost, glued to a half line or after a garbage byte, or a hung Mega
        steady = [float(t) for t in range(1, 23)]
        self.assertEqual(ct.watch(self.clear, book_state(mega_reports(steady)), 20.0, 22.6)[0], ct.PASS)
        for text in ("OCC B1 CLREADY kitt_mega 2 occ B1:24", "\ufffdREADY kitt_mega 2", "\x00READY kitt_mega 2",
                     "READY"):
            state = book_state(mega_reports(steady, [(20.5, "rx", text)]))
            self.assertTrue(state.sensors.reading("mega:ready").value.startswith("READY"), repr(text))
            result, evidence = ct.watch(self.clear, state, 20.0, 22.6)
            self.assertEqual(result, ct.FAIL, repr(text))
            self.assertIn("READY", evidence)
        lost = book_state(mega_reports([float(t) for t in range(1, 20)] + [21.8, 22.8]))   # READY not delivered
        self.assertEqual(lost.sensors.rx_gap_end("rfid"), 21.8)
        for step in (self.clear, self.occupied):
            result, evidence = ct.watch(step, lost, 20.0, 23.4)
            self.assertEqual(result, ct.FAIL, step.id)
            self.assertIn("silent", evidence)
        hung = book_state(mega_reports([float(t) for t in range(1, 21)]))                # silent since 20.01
        result, evidence = ct.watch(self.clear, hung, 20.0, 22.0)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("no Mega line", evidence)
        own = {"occ:B1": reading("CLEAR", 21.0)}
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        for state in (live(own, heard=20.2), live(own, heard=None), live(own, gap_end=21.0), live(own, gap_end=20.0)):
            self.assertEqual(ct.watch(clear_again, state, 20.0, 22.0)[0], ct.FAIL)
        # N8-M2: a silence that ended before Start is not checked, even less than 1.5 s before it (documented)
        self.assertEqual(ct.watch(clear_again, live(own, gap_end=19.0), 20.0, 22.0)[0], ct.PASS)
        # N8-S1 (H7): the silence clock starts at a stamped open. With no stamped rx before it, an open at
        # 18.4 and the first B1 report at 20.1 is a silence of 1.7 s across Start.
        for step_id, value in (("d:clear", "CLEAR"), ("d:occupied", "OCCUPIED")):
            b1_only = ct.Step(step_id, "d", "watch", "", "", "", "occ:B1", value)
            opened = book_state([(18.4, "open", "")] + [(t, "rx", f"OCC B1 {value}") for t in (20.1, 21.1)])
            result, evidence = ct.watch(b1_only, opened, 20.0, 21.7)
            self.assertEqual(result, ct.FAIL, step_id)
            self.assertIn("silent", evidence, step_id)

    def test_pass_needs_lines_read_past_the_evidence(self) -> None:
        # V7-N3: a report still in the socket is not seen, so a step passes only on lines already read
        early = mega_reports([float(t) for t in range(1, 20)] + [20.3])
        self.assertEqual(ct.watch(self.clear, book_state(early), 20.0, 21.0)[0], ct.WAITING)
        later = book_state(early + [(20.9, "rx", "OCC B2 CLEAR")])
        self.assertEqual(ct.watch(self.clear, later, 20.0, 21.0)[0], ct.PASS)
        b1 = {"occ:B1": reading("OCCUPIED", 21.0)}
        self.assertEqual(ct.watch(self.occupied, live(b1, heard=21.2), 20.0, 22.0)[0], ct.WAITING)
        self.assertEqual(ct.watch(self.occupied, live(b1, heard=21.6), 20.0, 22.0)[0], ct.PASS)

    def test_mega_gap_edges(self) -> None:
        # R7-S2: unknown open time, unstamped READY; G5/G9: equality at Start; R7-M1: a reopen just before Start
        own = {"occ:B1": reading("CLEAR", 21.0)}
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR", ("occ:B2",))
        unknown_open = live(own)
        unknown_open.last.links = {"rfid": ld.Fact("open", 0.0, None)}
        unstamped = live(dict(own, **{"mega:ready": lsens.Reading("READY kitt_mega", 1.0, 1.0, "", None, None)}))
        cases = {"open time not known": (unknown_open, "not known"), "READY no stamp": (unstamped, "no stamp"),
                 "opened at Start": (live(own, mega_open=20.0), "after Start"),
                 "READY at Start": (live(dict(own, **{"mega:ready": reading("READY kitt_mega", 20.0)})), "READY"),
                 "opened 1 s before": (live(own, mega_open=19.0), "before Start")}
        for why, (state, text) in cases.items():
            for step in (self.clear, self.occupied, clear_again):
                result, evidence = ct.watch(step, state, 20.0, 22.0)
                self.assertEqual(result, ct.FAIL, (why, step.id))
                self.assertIn(text, evidence, why)
        self.assertEqual(ct.watch(clear_again, live(own, mega_open=18.4), 20.0, 22.0)[0], ct.PASS)

    def restarted(self, step_id, opened, ready):
        """(step, state) for a Mega with B1 only, read every second until mega-feed reopened its port at
        ``opened``: READY at ``ready``, then a report each second from 1 s after it, to 22.0. Reports from 20.5
        on read what the step wants, earlier ones the opposite (':clear': CLEAR in all of them)."""
        want = "OCCUPIED" if step_id == ":occupied" else "CLEAR"
        before = "OCCUPIED" if step_id == ":clear-again" else "CLEAR"
        events = [(0.5, "open", "")] + [(float(t), "rx", f"OCC B1 {before}") for t in range(1, 18) if t < opened - 0.125]
        events += [(opened - 0.125, "close", ""), (opened, "open", ""), (ready, "rx", "READY kitt_mega 2")]
        reports = [ready + n for n in range(1, 24) if ready + n <= 22.0]
        events += [(t, "rx", f"OCC B1 {want if t >= 20.5 else before}") for t in reports]
        assert events == sorted(events, key=lambda event: event[0])        # as the tap delivers them
        step = ct.Step("d" + step_id, "d", "watch", "", "", "", "occ:B1", want)
        return step, book_state(events, mega_open=opened)

    def test_ready_just_before_start_fails_every_detector_step(self) -> None:
        # F256-S1 (V9-N1): READY at 19.875, Start at 20.0, first report at 20.875: what B1 read at Start is not
        # known, so a loco there since before Start read as "changed to OCCUPIED 0.9 s after Start". The link
        # opened 2.1 s before Start and the silence ended before Start, so only the READY rule can refuse.
        # 18.5625 is the just inside the edge: 1.4375 s before Start.
        for ready, ago in ((19.875, "0.1"), (19.0, "1.0"), (18.5625, "1.4")):
            for step_id in (":clear", ":occupied", ":clear-again"):
                step, state = self.restarted(step_id, min(17.875, ready - 1.0), ready)
                self.assertLess(state.last.links["rfid"].mono, 20.0 - lsens.MEGA_SILENCE_S)
                self.assertLess(state.sensors.rx_gap_end("rfid") or 0.0, 20.0)
                for usb in (False, True):                       # the usbmon view has no link-open rule at all
                    state.usb_watching = lambda link, usb=usb: usb
                    result, evidence = ct.watch(step, state, 20.0, 22.5)
                    with self.subTest(ready=ready, step=step_id, usb=usb):
                        self.assertEqual(result, ct.FAIL, evidence)
                        self.assertIn(f"the Mega restarted (READY) {ago} s before Start, less than one report "
                                      "period (1.5 s), so the detectors' state at Start is not known", evidence)
        self.assertIn("at least 1.5 s after READY", ct.MEGA_RECOVERY)      # the recovery text meets the rule

    def test_ready_one_silence_limit_or_more_before_start_passes(self) -> None:
        # F256-S1: READY exactly 1.5 s before Start is allowed, as for the link open (times exact in binary)
        for opened, ready in ((16.5, 18.5), (8.0, 10.0)):
            for step_id in (":clear", ":occupied", ":clear-again"):
                step, state = self.restarted(step_id, opened, ready)
                result, evidence = ct.watch(step, state, 20.0, 22.5)
                self.assertEqual(result, ct.PASS, (ready, step_id, evidence))

    def test_exactly_one_silence_limit_counts_as_live(self) -> None:
        # N8-M5 (H8, H14, H18): 1.5 s exactly is live on all three boundaries; every time here is exact in binary
        b1_only = ct.Step("d:clear", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        spaced = book_state([(0.5, "open", "")] + [(t, "rx", "OCC B1 CLEAR") for t in (17.0, 18.5, 20.0, 21.5)])
        self.assertEqual(spaced.sensors.rx_gap_end("rfid"), 17.0)
        self.assertEqual(ct.watch(b1_only, spaced, 20.0, 23.0)[0], ct.PASS)      # 1.5 s silence at now
        own = {"occ:B1": reading("CLEAR", 21.0)}
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        self.assertEqual(ct.watch(clear_again, live(own, mega_open=18.5), 20.0, 22.0)[0], ct.PASS)

    def b1_book(self, *late, power_mono=10.0):
        """A Mega with B1 only: open at 0.5, CLEAR every second up to Start (20.0), then the ``late`` lines."""
        steady = [(float(t), "rx", "OCC B1 CLEAR") for t in range(1, 21)]
        return book_state([(0.5, "open", "")] + steady + [(t, "rx", line) for t, line in late], power_mono)

    def test_silence_just_over_the_limit_fails(self) -> None:
        # N9-M3 (J11): 1.5625 s (exact in binary) is over the 1.5 s limit, ended or still running
        b1_only = ct.Step("d:clear", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        ended = self.b1_book((20.25, "OCC B1 CLEAR"), (21.8125, "OCC B1 CLEAR"))
        result, evidence = ct.watch(b1_only, ended, 20.0, 22.5)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("silent for more than 1.5 s, up to 1.8 s after Start", evidence)
        running = self.b1_book((20.5, "OCC B1 CLEAR"))
        result, evidence = ct.watch(b1_only, running, 20.0, 22.0625)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("no Mega line for 1.6 s", evidence)

    def test_silence_ended_by_a_line_that_is_no_detector_report_fails(self) -> None:
        # N9-M3 (J15): the line that ends the silence may be a lamp answer, a tag or a reader error
        b1_only = ct.Step("d:clear", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        for line in ("OK green", "WATCHDOG flash", "TAG 0A1B2C3D4E", "ERR"):
            state = self.b1_book((21.75, line), (22.0, "OCC B1 CLEAR"))
            result, evidence = ct.watch(b1_only, state, 20.0, 22.5)
            self.assertEqual(result, ct.FAIL, line)
            self.assertIn("silent for more than 1.5 s, up to 1.8 s after Start", evidence, line)

    def test_clear_waits_for_lines_past_a_power_on_after_start(self) -> None:
        # N9-M3 (J28): power proven ON at 22.0, after Start: ':clear' needs lines read to 22.5, not to 20.5
        b1_only = ct.Step("d:clear", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        late = [(21.0, "OCC B1 CLEAR"), (22.125, "OCC B1 CLEAR")]
        for more in ([], [(22.4375, "OK green")]):
            state = self.b1_book(*late, *more, power_mono=22.0)
            self.assertEqual(ct.power_on(state), (22.0, ""))
            self.assertEqual(ct.watch(b1_only, state, 20.0, 22.75), (ct.WAITING, ""), more)
        state = self.b1_book(*late, (22.5, "OK green"), power_mono=22.0)
        self.assertEqual(ct.watch(b1_only, state, 20.0, 22.75)[0], ct.PASS)

    def test_reloaded_history_needs_one_live_change_before_clear(self) -> None:
        # V8-N1: a reloaded OCC reading has no change time. After the recovery (mega-feed reopened, READY
        # read) ':clear' still fails until B1 changes state once before Start.
        b1_only = ct.Step("d:clear", "d", "watch", "", "", "", "occ:B1", "CLEAR")

        def recovered(extra=()):
            book = lsens.SensorBook()
            book.update("rfid", "rx", "OCC B1 CLEAR", 1_766_000_000.0, mono=None)   # reloaded from the log
            events = [(100.0, "open", ""), (100.5, "rx", "READY kitt_mega 2")] + list(extra)
            events += [(float(t), "rx", "OCC B1 CLEAR") for t in range(101, 124)]
            for mono, direction, line in sorted(events, key=lambda event: event[0]):
                book.update("rfid", direction, line, 1_766_000_000.0 + mono, mono=mono)
            state = live()
            state.sensors = book
            return state

        result, evidence = ct.watch(b1_only, recovered(), 120.0, 123.6)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("not known", evidence)
        changed = recovered([(110.2, "rx", "OCC B1 OCCUPIED")])
        self.assertEqual(ct.watch(b1_only, changed, 120.0, 123.6)[0], ct.PASS)

    def test_mega_gap_while_power_is_off_fails(self) -> None:
        # V7-N1: a foreign program on the Mega port while power is off is a FAIL at once, not WAITING
        own = {"occ:B1": reading("CLEAR", 21.0)}
        for power in ("OFF", None):
            state = live(own, power=power, mega_blind="cat has the port, not tapped")
            for step in (self.clear, self.occupied):
                result, evidence = ct.watch(step, state, 20.0, 21.0)
                self.assertEqual(result, ct.FAIL, (power, step.id))
                self.assertIn("cat has the port", evidence)

    def test_gui_refuses_an_answer_to_a_refused_step(self) -> None:
        # R7-M3 (G22): read from source, as no GTK here
        body = (PI / "cirkitt_test_gui.py").read_text(encoding="utf-8").split("def _answer", 1)[1]
        body = body.split("\n    def ", 1)[0]
        self.assertIn("if step.refusal:", body)
        self.assertLess(body.index("if step.refusal:"), body.index("self._set("))

    def test_occupied_before_start_emptied_after_fails_clear(self) -> None:
        # N5 mutant: OCCUPIED before Start, CLEAR after: the first CLEAR step fails
        state = live({"occ:B1": reading("CLEAR", 21.0)}, previous={"occ:B1": reading("OCCUPIED", 15.0)})
        self.assertEqual(ct.watch(self.clear, state, 20.0, 22.0)[0], ct.FAIL)

    def test_clear_fails_if_its_own_detector_goes_occupied(self) -> None:
        # N7
        result, evidence = ct.watch(self.clear, live({"occ:B1": reading("OCCUPIED", 21.0)}), 20.0, 22.0)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("went OCCUPIED after Start", evidence)

    def test_settle_time(self) -> None:
        # F5: a report passes only after SETTLE_S, so a neighbour changing just after it is caught.
        state = live({"occ:B1": reading("OCCUPIED", 22.0)})
        self.assertEqual(ct.watch(self.occupied, state, 20.0, 22.2)[0], ct.WAITING)
        state = live({"occ:B1": reading("OCCUPIED", 22.0), "occ:B2": reading("OCCUPIED", 22.3)})
        self.assertEqual(ct.watch(self.occupied, state, 20.0, 22.6)[0], ct.FAIL)

    def test_power_follows_lives_rule(self) -> None:
        # R1: name-only tracks (D-440), a CSB1 track alert, or a CSB1 view that is not live all refuse.
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        b1 = {"occ:B1": reading("CLEAR", 21.0)}
        for state, why in ((live(b1, tracks={"MAIN": "ON", "PROG": "ON"}), "only by track name"),
                           (live(b1, alerts=["track A FAULT"]), "track A FAULT"),
                           (live(b1, view="waiting"), "not live")):
            self.assertEqual(ct.watch(clear_again, state, 20.0, 22.0)[0], ct.WAITING, why)
            self.assertIn(why, ct.power_on(state)[1])
        self.assertEqual(ct.watch(clear_again, live(b1), 20.0, 22.0)[0], ct.PASS)

    def test_clear_again_needs_a_change_not_a_periodic_report(self) -> None:
        # T6: a fresh periodic CLEAR (mono after Start) with no change since before Start is no lift-off.
        clear_again = ct.Step("d:clear-again", "d", "watch", "", "", "", "occ:B1", "CLEAR")
        periodic = live({"occ:B1": reading("CLEAR", 21.0, since_mono=12.0)})
        self.assertEqual(ct.watch(clear_again, periodic, 20.0, 22.0)[0], ct.WAITING)

    def test_late_tick_cannot_pass_after_the_window(self) -> None:
        late = live({"occ:B1": reading("OCCUPIED", 20.0 + ct.WATCH_TIMEOUT_S + 2)})
        self.assertEqual(ct.watch(self.occupied, late, 20.0, 20.0 + ct.WATCH_TIMEOUT_S + 3)[0], ct.FAIL)

    def test_stamp_after_now_never_passes(self) -> None:
        state = live({"occ:B1": reading("OCCUPIED", 50.0)})
        self.assertEqual(ct.watch(self.occupied, state, 20.0, 25.0)[0], ct.WAITING)

    def test_another_detector_changing_fails(self) -> None:
        self.assertEqual(ct.watch(self.occupied, live({"occ:B2": reading("OCCUPIED", 21.0)}), 20.0, 21.5)[0],
                         ct.FAIL)
        before = live({"occ:B2": reading("OCCUPIED", 25.0, since_mono=15.0)})       # changed before Start
        self.assertEqual(ct.watch(self.occupied, before, 20.0, 25.5)[0], ct.WAITING)

    def test_any_other_detector_change_after_start_fails(self) -> None:
        # T1: B2 went OCCUPIED and back to CLEAR within one poll; B1 OCCUPIED since 22.0.
        b1 = reading("OCCUPIED", 22.0)
        blip = live({"occ:B1": b1, "occ:B2": reading("CLEAR", 21.5)})
        result, evidence = ct.watch(self.occupied, blip, 20.0, 22.5)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("occ:B2", evidence)
        # T1: B2 OCCUPIED before Start and CLEAR after it.
        before_after = live({"occ:B1": b1, "occ:B2": reading("CLEAR", 20.4)})
        self.assertEqual(ct.watch(self.occupied, before_after, 20.0, 22.5)[0], ct.FAIL)
        # A change time not known fails too.
        unknown = live({"occ:B1": b1, "occ:B2": lsens.Reading("CLEAR", 9e9, 9e9, "", 21.0, None)})
        self.assertEqual(ct.watch(self.occupied, unknown, 20.0, 22.5)[0], ct.FAIL)
        # A detector heard by KITT LINK but in neither file (not in step.others) counts too.
        stray = live({"occ:B1": b1, "occ:B9": reading("CLEAR", 21.0)})
        self.assertEqual(ct.watch(self.occupied, stray, 20.0, 22.5)[0], ct.FAIL)

    def test_timeout(self) -> None:
        result, evidence = ct.watch(self.occupied, live(mega_open=-2.0), 0.0, ct.WATCH_TIMEOUT_S + 1)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("nothing reported", evidence)

    def test_tag(self) -> None:
        state = live(tag=ld.Fact("0A1B2C3D4E", 1_766_000_000.0, 21.0))
        self.assertEqual(ct.watch(self.tag, state, 20.0, 21.5)[0], ct.PASS)
        self.assertEqual(ct.watch(self.tag, state, 22.0, 22.5)[0], ct.WAITING)       # read before Start

    def test_tag_needs_proven_power(self) -> None:
        # F9-M2 (G15): a tag read after Start is no evidence while power is not proven ON
        tag = ld.Fact("0A1B2C3D4E", 1_766_000_000.0, 21.0)
        for state, why in ((live(tag=tag, power="OFF"), "not every track is reported ON"),
                           (live(tag=tag, power=None), "track power not seen"),
                           (live(tag=tag, tracks={"MAIN": "ON", "PROG": "ON"}), "only by track name")):
            self.assertEqual(ct.watch(self.tag, state, 20.0, 21.5), (ct.WAITING, ""), why)
            result, evidence = ct.watch(self.tag, state, 20.0, 20.0 + ct.WATCH_TIMEOUT_S + 1)
            self.assertEqual(result, ct.FAIL, why)
            self.assertIn(why, evidence)

    def test_tag_stamped_after_now_waits(self) -> None:
        # F9-M2 (F14)
        state = live(tag=ld.Fact("0A1B2C3D4E", 1_766_000_000.0, 25.0))
        self.assertEqual(ct.watch(self.tag, state, 20.0, 21.5), (ct.WAITING, ""))
        self.assertEqual(ct.watch(self.tag, state, 20.0, 25.0)[0], ct.PASS)

    def test_utc_text(self) -> None:
        self.assertEqual(ct.utc_clock(0.0), "00:00:00 UTC")
        self.assertEqual(ct.utc_text(datetime.datetime(2026, 12, 22, 23, 30, tzinfo=UTC)), "2026-12-22T23:30:00Z")


class StageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = pathlib.Path(self.tmp.name)
        self.inventory = root / "inventory.toml"
        self.inventory.write_text(fixture_inventory_text(), encoding="utf-8")
        self.layout = root / "layout"
        self.layout.mkdir()
        shutil.copy(lay.DEFAULT_LAYOUT / occ.CONFIG_FILE, self.layout / occ.CONFIG_FILE)
        self.root = root
        self.repo_inventory = ki.DEFAULT_INVENTORY.read_text(encoding="utf-8")
        self.fixture = self.inventory.read_text(encoding="utf-8")
        self.session = FakeSession()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def draft(self):
        return ct.start_draft(self.inventory, self.layout)

    def passed(self, d, power_mono=10.0):
        steps = ct.steps_for(d.inventory(), None, {"B1": "west_curve"}, COMMAND)
        return steps, {s.id: ct.Outcome(ct.PASS, "now", "seen", power_mono) for s in steps if s.item == "bd20_b1"}

    def confirm(self, d, **kw):
        steps, results = self.passed(d)
        return d.change_stage("bd20_b1", "confirmed", "loco on and off at the track", self.session.recorder(),
                              owner="Owner", sensor="mega:B1", steps=steps, step_results=results,
                              power_mono=10.0, **kw)

    def test_confirm_needs_this_power_ons_watch_steps(self) -> None:
        # T3: a "tested" stage alone (earlier session, hand edit) does not commission a detector.
        d = self.draft()
        steps, results = self.passed(d)
        for kw in ({}, {"steps": steps}, {"steps": steps, "step_results": results},
                   {"steps": steps, "step_results": results, "power_mono": 99.0}):
            with self.assertRaisesRegex(ct.TestError, "power-on|watch steps", msg=kw):
                d.change_stage("bd20_b1", "confirmed", "seen", self.session.recorder(), owner="Owner",
                               sensor="mega:B1", **kw)
        self.assertEqual((d.diff(), self.session.lines), ("", []))
        self.confirm(d)
        self.assertIn("commissioned = true", d.occupancy_text)

    def test_a_confirmed_mega_detector_is_marked_commissioned_but_its_clear_is_still_not_trusted(self) -> None:
        # AUD-C1-01: Confirm still writes commissioned = true for B1 (it passed its CLEAR, OCCUPIED, CLEAR
        # steps). That file must stay one the occupancy engine reads, and neither the engine nor KITT LINK's
        # own plan may trust a Mega detector's CLEAR because of it: a broken, unplugged or unpowered lead
        # reads CLEAR and nothing can tell until a presence proof is built.
        d = self.draft()
        self.confirm(d)
        self.assertIn("commissioned = true", d.occupancy_text)
        for name in ("map.toml", "diagram.toml", "block_signals.toml"):
            shutil.copy(lay.DEFAULT_LAYOUT / name, self.layout / name)
        (self.layout / occ.CONFIG_FILE).write_text(d.occupancy_text, encoding="utf-8")
        diagram = lay.load_layout(self.layout)
        self.assertEqual(diagram.commissioned, frozenset())              # KITT LINK's plan: never shown free
        config = occ.load_config(self.layout / occ.CONFIG_FILE, list(diagram.blocks))    # the engine accepts it
        b1 = config.detectors["west_curve"]
        self.assertEqual((b1.sensor, b1.commissioned), ("mega:B1", True))
        proven = occ.Inputs((occ.DetectorReading("west_curve", False, 10.0),), power=occ.TrackPower(occ.POWER_ON, 0.0),
                            live={"west_curve": 0.0})                    # every other proof a CLEAR needs
        _, report = occ.update(occ.Topo(diagram.signals, config), None, proven, 10.0)
        self.assertEqual(report.blocks["west_curve"].state, occ.UNKNOWN)
        self.assertIn(occ.MEGA_LEAD_DOUBT, report.blocks["west_curve"].reason)
        self.assertNotEqual(occ.refuse_automatic(report, ["west_curve"]), "")

    def test_sensor_comes_from_the_item(self) -> None:
        # R2: a non-detector item cannot commission B1 through the API; B1's own sensor is derived.
        d = self.draft()
        other = next(i for i in d.inventory().items if not ct.looks_like_detector(i)
                     and not ct.looks_like_reader(i) and i.stage in ("installed", "tested", "acquired", "planned"))
        d.inventory_text = ct.set_stage(d.inventory_text, other.id, "tested", "2026-12-20", "x")
        with self.assertRaisesRegex(ct.TestError, "not mega:B1"):
            d.change_stage(other.id, "confirmed", "seen", self.session.recorder(), owner="Owner", sensor="mega:B1")
        self.assertEqual(self.session.lines, [])
        steps, results = self.passed(d)
        d.change_stage("bd20_b1", "confirmed", "seen", self.session.recorder(), owner="Owner", steps=steps,
                       step_results=results, power_mono=10.0)                     # no sensor given
        self.assertIn("commissioned = true", d.occupancy_text)
        self.assertEqual(self.session.lines[-1]["commissioned"], "mega:B1")

    def test_unmodelled_detector_refused_at_confirm(self) -> None:
        # T5 (R5)
        d = self.draft()
        d.inventory_text = ct.set_stage(d.inventory_text, "det_b2", "tested", "2026-12-20", "x")
        with self.assertRaisesRegex(ct.TestError, "R5"):
            d.change_stage("det_b2", "confirmed", "seen", self.session.recorder(), owner="Owner")
        self.assertEqual(self.session.lines, [])

    def test_reload_clears_results(self) -> None:
        # T4: a wiring or inventory reload clears every result and any running watch.
        panel = mock.MagicMock()
        panel.results = {"bd20_b1:wire:W003": ct.Outcome(ct.PASS, "now", "measured")}
        panel.running = ("step", 1.0, 1)
        ctg.TestPanel.refresh(panel)
        self.assertEqual((panel.results, panel.running), ({}, None))
        panel.results = {"x": ct.Outcome(ct.PASS, "now", "kept")}
        ctg.TestPanel.refresh(panel, reset=False)                  # after a stage change in the panel
        self.assertIn("x", panel.results)

    def test_developer_mode_off_refuses_everything(self) -> None:
        self.session.developer = False
        d = self.draft()
        with self.assertRaisesRegex(ct.TestError, "Developer mode is off"):
            self.confirm(d)
        with self.assertRaisesRegex(ct.TestError, "Developer mode is off"):
            d.save(self.root / "saved", self.session.recorder())
        (self.root / "out").mkdir()
        with self.assertRaisesRegex(ct.TestError, "Developer mode is off"):
            d.export_patch(self.root / "out" / "t.patch", self.session.recorder())
        self.assertEqual((d.diff(), d.changes, self.session.lines), ("", [], []))
        self.assertFalse((self.root / "saved").exists())
        self.assertFalse((self.root / "out" / "t.patch").exists())

    def test_remote_view_only_session_writes_nothing(self) -> None:
        d = self.draft()
        self.confirm(d)                                   # recorded while local ...
        self.session.remote = True                        # ... then the session turns remote (D-497)
        with self.assertRaisesRegex(ct.TestError, "D-497"):
            d.change_stage("bd20_b1", "tested", "", self.session.recorder())
        with self.assertRaisesRegex(ct.TestError, "D-497"):
            d.save(self.root / "saved", self.session.recorder())
        (self.root / "out").mkdir()
        with self.assertRaisesRegex(ct.TestError, "D-497"):
            d.export_patch(self.root / "out" / "t.patch", self.session.recorder())
        self.assertFalse((self.root / "saved").exists())
        self.assertFalse((self.root / "out" / "t.patch").exists())
        self.assertEqual(len(self.session.lines), 1)

    def test_no_session_refuses(self) -> None:
        d = self.draft()
        with self.assertRaises(ct.TestError):
            d.change_stage("bd20_b1", "confirmed", "seen", None, owner="Owner")
        with self.assertRaises(ct.TestError):
            d.save(self.root / "saved", None)
        self.assertEqual(d.diff(), "")

    def test_confirm_needs_the_owner(self) -> None:
        # F9-S1: every other condition is met (the last case proves it), so only the owner rule can refuse:
        # a detector with every watch step passed under this power-on, and a tested item that is no detector.
        def ready():
            self.session = FakeSession()
            d = self.draft()
            d.inventory_text = ct.set_stage(d.inventory_text, "mega", "tested", "2026-12-20", "x")
            steps, results = self.passed(d)
            return d, {"steps": steps, "step_results": results, "power_mono": 10.0}

        mega = ready()[0].inventory().item("mega")
        self.assertFalse(ct.looks_like_detector(mega) or ct.looks_like_reader(mega))
        for item in ("bd20_b1", "mega"):
            for owner, evidence in (("", "loco on and off"), (" \t ", "loco on and off"), ("Owner", ""),
                                    ("Owner", " \t "), ("", ""), (" ", " ")):
                with self.subTest(item=item, owner=owner, evidence=evidence):
                    d, kw = ready()
                    before = (d.inventory_text, d.occupancy_text)
                    with self.assertRaisesRegex(ct.TestError, "needs the owner's name and the owner's own evidence"):
                        d.change_stage(item, "confirmed", evidence, self.session.recorder(), owner=owner, **kw)
                    self.assertEqual((d.inventory_text, d.occupancy_text), before)
                    self.assertEqual((d.changes, self.session.lines), ([], []))        # nothing recorded
        for item in ("bd20_b1", "mega"):
            d, kw = ready()
            d.change_stage(item, "confirmed", "loco on and off", self.session.recorder(), owner="Owner", **kw)
            self.assertEqual(d.inventory().item(item).stage, "confirmed")

    def test_confirm_needs_a_tested_item(self) -> None:
        # F9-M2 (F43): never straight from installed, with the steps passed and the owner's word given
        d = self.draft()
        for item in ("bd20_b1", "mega"):
            d.inventory_text = ct.set_stage(d.inventory_text, item, "installed", "2026-12-20", "x")
        steps, results = self.passed(d)
        before = (d.inventory_text, d.occupancy_text)
        for item in ("bd20_b1", "mega"):
            with self.assertRaisesRegex(ct.TestError, "is installed: only a tested item can be confirmed working"):
                d.change_stage(item, "confirmed", "loco on and off", self.session.recorder(), owner="Owner",
                               steps=steps, step_results=results, power_mono=10.0)
        self.assertEqual((d.inventory_text, d.occupancy_text), before)
        self.assertEqual((d.changes, self.session.lines), ([], []))

    def test_strict_audit_line_and_utc_date(self) -> None:
        d = self.draft()
        when = datetime.datetime(2026, 12, 23, 1, 30, tzinfo=UTC)          # 17:30 on the 22nd in Vancouver
        line = self.confirm(d, when=when)
        self.assertEqual((line["from"], line["to"], line["owner"], line["who"]), ("tested", "confirmed", "Owner", "dev1"))
        [audit] = self.session.lines
        self.assertTrue(audit["strict"])
        self.assertEqual((audit["event"], audit["user"], audit["item"], audit["utc"]),
                         (ct.AUDIT_EVENT, "dev1", "bd20_b1", "2026-12-23T01:30:00Z"))
        self.assertIn("confirmed by Owner", audit["evidence"])
        self.assertEqual(audit["commissioned"], "mega:B1")
        self.assertIn('stage_date = "2026-12-23"', d.inventory_text)
        self.assertIn('date = "2026-12-23"', d.occupancy_text)

    def test_confirm_writes_draft_and_commissioning_only(self) -> None:
        d = self.draft()
        self.confirm(d)
        self.assertEqual(d.inventory().item("bd20_b1").stage, "confirmed")
        self.assertIn('commissioned = true', d.occupancy_text)
        self.assertEqual(self.inventory.read_text(encoding="utf-8"), self.fixture)
        self.assertEqual(ki.DEFAULT_INVENTORY.read_text(encoding="utf-8"), self.repo_inventory)
        patch = d.diff()
        removed = [l for l in patch.splitlines() if l.startswith("-") and not l.startswith("---")]
        self.assertIn('-stage = "tested"', removed)
        self.assertIn("+commissioned = true", patch.splitlines())
        allowed = ("-stage =", "-stage_date =", "-evidence =", "-commissioned =", "-date =")
        self.assertTrue(all(l.startswith(allowed) for l in removed), removed)

    def test_audit_failure_means_no_change(self) -> None:
        self.session.audit_fails = True
        d = self.draft()
        with self.assertRaisesRegex(ct.TestError, "nothing was recorded"):
            self.confirm(d)
        self.assertEqual((d.diff(), d.changes), ("", []))

    def test_tested_needs_every_step_passed(self) -> None:
        self.inventory.write_text(ct.set_stage(self.fixture, "bd20_b1", "installed", "2026-12-12", "rewired"),
                                  encoding="utf-8")
        (self.layout / occ.CONFIG_FILE).write_text(THREE_DETECTORS, encoding="utf-8")
        d = self.draft()
        steps = ct.steps_for(d.inventory(), None, {"B1": "west_curve"}, COMMAND)
        results = {s.id: ct.Outcome(ct.PASS, "now", "seen") for s in steps if s.item == "bd20_b1"}
        results = {k: ct.Outcome(v.result, v.when, v.evidence, 10.0) for k, v in results.items()}
        results["bd20_b1:occupied"] = ct.Outcome(ct.FAIL, "now", "not seen", 10.0)
        with self.assertRaises(ct.TestError):
            d.change_stage("bd20_b1", "tested", "", self.session.recorder(), step_results=results, steps=steps,
                           power_mono=10.0)
        results["bd20_b1:occupied"] = ct.Outcome(ct.PASS, "now", "OCCUPIED 0.8 s after Start", 9.0)
        with self.assertRaisesRegex(ct.TestError, "not under this power-on"):     # another power-on's PASS
            d.change_stage("bd20_b1", "tested", "", self.session.recorder(), step_results=results, steps=steps,
                           power_mono=10.0)
        results["bd20_b1:occupied"] = ct.Outcome(ct.PASS, "now", "OCCUPIED 0.8 s after Start", 10.0)
        d.change_stage("bd20_b1", "tested", "", self.session.recorder(), step_results=results, steps=steps,
                       power_mono=10.0)
        self.assertEqual(d.inventory().item("bd20_b1").stage, "tested")
        self.assertIn("OCCUPIED 0.8 s after Start", d.inventory().item("bd20_b1").evidence)
        # F9-S2 (F58): commissioning happens only at the owner's Confirm; Mark tested leaves occupancy.toml alone
        self.assertEqual(d.occupancy_text, THREE_DETECTORS)
        self.assertEqual(d.occupancy_text, d.occupancy_base)
        self.assertNotIn("commissioned = true", d.occupancy_text)
        [audit] = self.session.lines
        self.assertEqual((audit["to"], audit["commissioned"]), ("tested", ""))

    def test_mark_tested_takes_no_sensor(self) -> None:
        # F9-S2 (G12): Mark tested commissions nothing, so naming a sensor is refused, even the item's own
        d = self.draft()
        d.inventory_text = ct.set_stage(d.inventory_text, "bd20_b1", "installed", "2026-12-12", "rewired")
        steps, results = self.passed(d)
        before = (d.inventory_text, d.occupancy_text)
        with self.assertRaisesRegex(ct.TestError, "bd20_b1 commissions no detector, not mega:B1"):
            d.change_stage("bd20_b1", "tested", "", self.session.recorder(), step_results=results, steps=steps,
                           power_mono=10.0, sensor="mega:B1")
        self.assertEqual((d.inventory_text, d.occupancy_text), before)
        self.assertEqual((d.changes, self.session.lines), ([], []))

    def test_refused_moves(self) -> None:
        d = self.draft()
        for item, to in (("bd20_b1", "tested"), ("bd20_b1", "planned"), ("no_such_item", "confirmed")):
            with self.assertRaises(ct.TestError, msg=(item, to)):
                d.change_stage(item, to, "x", self.session.recorder(), owner="Owner")
        self.assertEqual(self.session.lines, [])

    def test_rfid_reader_is_refused_at_confirm(self) -> None:
        reader = SimpleNamespace(id="pn532_t1", title="PN532 RFID reader", pins=[], stage="tested")
        self.assertTrue(ct.looks_like_reader(reader))
        by_device = SimpleNamespace(id="t1_in", title="turnout 1 input", kind="sensor", device="pn532", pins=[])
        self.assertTrue(ct.looks_like_reader(by_device))                    # not by name only
        d = self.draft()
        d.inventory = lambda: SimpleNamespace(item=lambda _i: reader)
        with self.assertRaisesRegex(ct.TestError, "rfid_readers"):
            d.change_stage("pn532_t1", "confirmed", "seen", self.session.recorder(), owner="Owner")
        self.assertEqual(self.session.lines, [])

    def test_patch_goes_outside_any_checkout(self) -> None:
        d = self.draft()
        self.confirm(d)
        with self.assertRaises(ed.EditError):
            d.export_patch(ki.DEFAULT_INVENTORY.parent / "test.patch", self.session.recorder())
        (self.root / "out").mkdir()
        out = d.export_patch(self.root / "out" / "test.patch", self.session.recorder())
        self.assertIn('+stage = "confirmed"', out.read_text(encoding="utf-8"))

    def test_set_stage_keeps_everything_else(self) -> None:
        new = ct.set_stage(self.fixture, "bd20_b1", "confirmed", "2026-12-13", 'quote " and backslash \\ kept')
        self.assertEqual(len(new.splitlines()), len(self.fixture.splitlines()))
        self.assertEqual(ki.parse(tomllib.loads(new)).item("bd20_b1").evidence, 'quote " and backslash \\ kept')
        with self.assertRaises(ct.TestError):
            ct.set_stage(self.fixture, "nope", "confirmed", "2026-12-13", "x")

    def test_set_commissioned_edits_only_that_sensors_table(self) -> None:
        # F9-M2 (G9, G10): several [[detectors]] tables, a comment naming another sensor, a reader table after
        b2 = ct.set_commissioned(THREE_DETECTORS, "mega:B2", "2026-12-20")
        self.assertEqual(b2, THREE_DETECTORS.replace('commissioned = false\ndate = "2026-12-13"',
                                                     'commissioned = true\ndate = "2026-12-20"'))
        b3 = ct.set_commissioned(THREE_DETECTORS, "mega:B3", "2026-12-20")          # the reader stays as it was
        self.assertEqual(b3, THREE_DETECTORS.replace('sensor = "mega:B3"\n', 'sensor = "mega:B3"\n'
                                                     'commissioned = true\ndate = "2026-12-20"\n'))
        for text, only in ((b2, "mega:B2"), (b3, "mega:B3")):
            data = tomllib.loads(text)
            self.assertEqual([x["sensor"] for x in data["detectors"] if x.get("commissioned")], [only])
            self.assertFalse(data["rfid_readers"][0]["commissioned"])
        with self.assertRaisesRegex(ct.TestError, "no .*detectors.* with sensor = 'mega:B9'"):
            ct.set_commissioned(THREE_DETECTORS, "mega:B9", "2026-12-20")


class WiringTests(unittest.TestCase):
    """The panel is wired to KITT LINK's existing guard, session audit and monotonic clock."""

    def test_kitt_link_lends_the_guard_audit_and_user(self) -> None:
        source = (PI / "link_monitor_gui.py").read_text(encoding="utf-8")
        self.assertIn("ctest.Recorder(cirkitt_guard, session.audit, lambda: session.user)", source)
        self.assertIn("lambda: (state, mono_clock(), lm.fmt_age)", source)

    def test_gui_has_no_own_audit_file_wall_clock_watch_or_getpass(self) -> None:
        source = (PI / "cirkitt_test_gui.py").read_text(encoding="utf-8")
        for banned in ("getpass", "audit.jsonl", "_now_text", "strftime('%H:%M:%S')"):
            self.assertNotIn(banned, source)
        calls = {n.func.attr for n in ast.walk(ast.parse(source))
                 if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
        self.assertIn("change_stage", calls)
        self.assertEqual(source.count("self._refused(ct.ANSWER)"), 2)      # readings and by-eye answers guarded
        self.assertIn("self.running[2] != token", source)                  # a second Start ends the first timer
        # R3: Mark tested and Confirm both pass the results, the steps and the power-on running now.
        self.assertEqual(source.count("step_results=self.results, steps=self.steps"), 2)
        self.assertEqual(source.count("power_mono=self._current_power()"), 2)
        self.assertIn("self._set(step, result, evidence, ct.power_on(state)[0])", source)

    # The panel's own methods on a stand-in panel (as test_reload_clears_results): no GTK is needed.

    def test_gui_refuses_a_sensor_listed_on_two_blocks(self) -> None:
        # F9-M2 (G6): the duplicates list reaches steps_for
        inv = ki.parse(tomllib.loads(fixture_inventory_text()))
        for duplicates, refusal in (([], ""), (["B1"], "more than one block in occupancy.toml")):
            panel = mock.MagicMock()
            panel.draft.inventory.return_value, panel.model.wiring = inv, None
            with mock.patch.object(ct, "duplicate_detectors", return_value=duplicates), \
                    mock.patch.object(ct, "detector_blocks", return_value={"B1": "west_curve"}), \
                    mock.patch.object(ct, "detector_districts", return_value=COMMAND):
                ctg.TestPanel.refresh(panel)
            mine = [s for s in panel.steps if s.item == "bd20_b1"]
            self.assertEqual(len(mine), 3)
            for step in mine:
                self.assertIn(refusal, step.refusal)
                self.assertEqual(bool(step.refusal), bool(duplicates))

    def test_gui_reading_and_answer_need_their_own_step_kind(self) -> None:
        # F9-M4: a typed reading sets only a typed step, a by-eye answer only a manual step
        def results(kind, act):
            panel = mock.MagicMock()
            panel._selected.return_value = ct.Step("d:x", "d", kind, "", "", "", expected_ohm=0.1)
            panel._refused.return_value = False
            panel.reading.get_text.return_value, panel.note.get_text.return_value = "0.1", "seen"
            act(panel)
            return [call.args[1] for call in panel._set.call_args_list]

        for kind in ("watch", "typed", "manual"):
            self.assertEqual(results(kind, ctg.TestPanel._record), [ct.PASS] if kind == "typed" else [], kind)
            for yes, result in ((True, ct.PASS), (False, ct.FAIL)):
                self.assertEqual(results(kind, lambda panel: ctg.TestPanel._answer(panel, yes)),
                                 [result] if kind == "manual" else [], (kind, yes))

    def test_gui_start_takes_kitt_links_monotonic_clock(self) -> None:
        # F9-M2 (F77): Start is live_source's stamp, the clock _tick compares it with
        panel = mock.MagicMock()
        panel.token = 4
        panel.live_source = lambda: (live(), 20.5, None)
        ctg.TestPanel._start(panel)
        self.assertEqual(panel.running, (panel._selected(), 20.5, 5))
        panel.GLib.timeout_add.assert_called_once_with(500, panel._tick, 5)

    def test_gui_tick_keeps_the_power_on_and_fails_on_a_read_error(self) -> None:
        # F9-M2: the result keeps the power-on it was taken under; no readable state is a FAIL (D-001)
        def panel_at(source):
            panel = mock.MagicMock()
            panel.running, panel.live_source = (WatchTests.occupied, 20.0, 5), source
            return panel

        def broken():
            raise RuntimeError("no state")

        state = live({"occ:B1": reading("OCCUPIED", 22.0)}, power_mono=12.0)
        panel = panel_at(lambda: (state, 22.5, None))
        self.assertFalse(ctg.TestPanel._tick(panel, 4))                              # an older Start's timer
        panel._set.assert_not_called()
        self.assertFalse(ctg.TestPanel._tick(panel, 5))
        panel._set.assert_called_once_with(WatchTests.occupied, ct.PASS, mock.ANY, 12.0)
        self.assertIsNone(panel.running)
        panel = panel_at(broken)
        self.assertFalse(ctg.TestPanel._tick(panel, 5))
        [call] = panel._set.call_args_list
        self.assertEqual(call.args[:2], (WatchTests.occupied, ct.FAIL))
        self.assertIn("no state", call.args[2])
        self.assertIsNone(panel.running)


if __name__ == "__main__":
    unittest.main()
