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


def live(readings=None, power="ON", power_mono=10.0, tag=None, tracks=None, alerts=(), view="live"):
    """KITT LINK's in-memory state, as watch() reads it, built from the real Reading and Fact classes."""
    readings = readings or {}
    fact = None if power is None else ld.Fact("<p1>" if power == "ON" else "<p0>", 0.0, power_mono)
    if tracks is None:
        tracks = {} if power is None else {"": power}
    last = SimpleNamespace(power=fact, power_tracks=tracks, tag=tag)
    sensors = SimpleNamespace(reading=readings.get, readings=readings, faults=lambda link, track=None: list(alerts))
    return SimpleNamespace(sensors=sensors, last=last, board_view=lambda link, fact: (view, "" if view == "live" else "restarted"))


class StepTests(unittest.TestCase):
    def setUp(self) -> None:
        self.inv = ki.parse(tomllib.loads(fixture_inventory_text()))
        self.steps = ct.steps_for(self.inv, cm.load_wiring(), {"B1": "west_curve", "B2": "east_curve"})

    def test_detector_steps_name_the_power_ban(self) -> None:
        mine = [s for s in self.steps if s.item == "bd20_b1"]
        self.assertEqual([s.id for s in mine], ["bd20_b1:clear", "bd20_b1:occupied", "bd20_b1:clear-again"])
        self.assertTrue(all(s.kind == "watch" and s.channel == "occ:B1" for s in mine))
        self.assertIn("west_curve", mine[1].do)
        self.assertTrue(all("power ban" in s.do and "DCC on the rails" in s.do for s in mine))
        self.assertTrue(all("D-630" in s.do and s.refusal for s in mine))   # no district recorded today: refused

    def test_booster_districts_refused_d630(self) -> None:
        live_ok = live({"occ:B1": reading("OCCUPIED", 22.0)})
        for districts, want in (({"B1": "A1"}, "booster district A1"), ({"B1": "A2"}, "booster district A2"),
                                ({}, "no district is recorded"), ({"B1": " "}, "no district is recorded")):
            mine = [s for s in ct.steps_for(self.inv, None, {"B1": "west_curve"}, districts) if s.item == "bd20_b1"]
            self.assertEqual(len(mine), 3)
            for step in mine:
                self.assertIn(want, step.refusal, districts)
                result, evidence = ct.watch(step, live_ok, 20.0, 22.6)
                self.assertEqual(result, ct.FAIL)
                self.assertIn("D-630", evidence)
        self.assertIn("district' on its [[detectors]] entry", ct.district_refusal("B1", {}))   # names the fact
        # a command station district is allowed
        mine = [s for s in ct.steps_for(self.inv, None, {"B1": "west_curve"}, {"B1": "B"}) if s.item == "bd20_b1"]
        self.assertTrue(all(s.refusal == "" for s in mine))
        occupied = next(s for s in mine if s.id.endswith(":occupied"))
        self.assertEqual(ct.watch(occupied, live_ok, 20.0, 22.6)[0], ct.PASS)

    def test_detector_districts_read_from_occupancy(self) -> None:
        self.assertIsInstance(ct.detector_districts(), dict)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)
        (folder / occ.CONFIG_FILE).write_text('[[detectors]]\nblock = "x"\nsensor = "mega:B1"\ndistrict = "A2"\n',
                                              encoding="utf-8")
        self.assertEqual(ct.detector_districts(folder), {"B1": "A2"})

    def test_detector_steps_watch_the_others(self) -> None:
        mine = [s for s in self.steps if s.item == "bd20_b1"]
        self.assertTrue(all("occ:B2" in s.others for s in mine))   # every detector step watches the others

    def test_unmodelled_detector_gets_the_power_note(self) -> None:
        # T5 (R5): det_b2 has no mega detectors channel; at "installed" it gets a by-eye step naming the ban.
        inv = ki.parse(tomllib.loads(ct.set_stage(fixture_inventory_text(), "det_b2", "installed", "2026-12-20", "x")))
        mine = [s for s in ct.steps_for(inv, None, {}) if s.item == "det_b2"]
        self.assertTrue(mine)
        self.assertTrue(any(s.kind == "manual" and "power ban" in s.do and "R5" in s.do for s in mine))

    def test_only_installed_or_tested_items(self) -> None:
        stages = {i.id: i.stage for i in self.inv.items}
        self.assertTrue(all(stages[s.item] in ct.TESTABLE for s in self.steps))
        self.assertTrue(any(s.kind == "manual" for s in self.steps))       # an item with nothing to watch

    def test_readings(self) -> None:
        step = ct.Step("x:wire:W1", "x", "typed", "w", "", "", expected_ohm=0.1)
        self.assertEqual(ct.check_reading(step, 0.12)[0], ct.PASS)
        self.assertEqual(ct.check_reading(step, 5.0)[0], ct.FAIL)
        self.assertEqual(ct.check_reading(step, None), (ct.FAIL, "open circuit"))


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
        result, evidence = ct.watch(self.occupied, live(), 0.0, ct.WATCH_TIMEOUT_S + 1)
        self.assertEqual(result, ct.FAIL)
        self.assertIn("nothing reported", evidence)

    def test_tag(self) -> None:
        state = live(tag=ld.Fact("0A1B2C3D4E", 1_766_000_000.0, 21.0))
        self.assertEqual(ct.watch(self.tag, state, 20.0, 21.5)[0], ct.PASS)
        self.assertEqual(ct.watch(self.tag, state, 22.0, 22.5)[0], ct.WAITING)       # read before Start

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
        steps = ct.steps_for(d.inventory(), None, {"B1": "west_curve"})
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
        d = self.draft()
        for owner, evidence in (("", "loco on and off"), ("Owner", ""), (" ", " ")):
            with self.assertRaises(ct.TestError):
                d.change_stage("bd20_b1", "confirmed", evidence, self.session.recorder(), owner=owner)
        self.assertEqual(self.session.lines, [])                            # nothing recorded
        self.assertEqual(d.diff(), "")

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
        d = self.draft()
        steps = ct.steps_for(d.inventory(), None, {"B1": "west_curve"})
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


if __name__ == "__main__":
    unittest.main()
