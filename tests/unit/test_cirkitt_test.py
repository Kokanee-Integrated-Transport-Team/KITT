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

from services.pi_services import cirkitt_edit as ed
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_test as ct
from services.pi_services import kitt_inventory as ki
from services.pi_services import link_admin as lad
from services.pi_services import link_decode as ld
from services.pi_services import link_layout as lay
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


def live(readings=None, power="ON", power_mono=10.0, tag=None):
    """KITT LINK's in-memory state, as watch() reads it, built from the real Reading and Fact classes."""
    readings = readings or {}
    fact = None if power is None else ld.Fact("<p1>" if power == "ON" else "<p0>", 0.0, power_mono)
    last = SimpleNamespace(power=fact, power_tracks={} if power is None else {"": power}, tag=tag)
    return SimpleNamespace(sensors=SimpleNamespace(reading=readings.get), last=last)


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
            self.assertIn("track power", evidence)
        unstamped_power = live({"occ:B1": reading("OCCUPIED", 21.0)}, power_mono=None)
        self.assertEqual(ct.watch(self.occupied, unstamped_power, 20.0, 23.0)[0], ct.WAITING)

    def test_stamp_after_now_never_passes(self) -> None:
        state = live({"occ:B1": reading("OCCUPIED", 50.0)})
        self.assertEqual(ct.watch(self.occupied, state, 20.0, 25.0)[0], ct.WAITING)

    def test_another_detector_changing_fails(self) -> None:
        self.assertEqual(ct.watch(self.occupied, live({"occ:B2": reading("OCCUPIED", 21.0)}), 20.0, 21.5)[0],
                         ct.FAIL)
        before = live({"occ:B2": reading("OCCUPIED", 25.0, since_mono=15.0)})       # changed before Start
        self.assertEqual(ct.watch(self.occupied, before, 20.0, 25.5)[0], ct.WAITING)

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

    def confirm(self, d, **kw):
        return d.change_stage("bd20_b1", "confirmed", "loco on and off at the track", self.session.recorder(),
                              owner="Owner", sensor="mega:B1", **kw)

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
        results["bd20_b1:occupied"] = ct.Outcome(ct.FAIL, "now", "not seen")
        with self.assertRaises(ct.TestError):
            d.change_stage("bd20_b1", "tested", "", self.session.recorder(), step_results=results, steps=steps)
        results["bd20_b1:occupied"] = ct.Outcome(ct.PASS, "now", "OCCUPIED 0.8 s after Start")
        d.change_stage("bd20_b1", "tested", "", self.session.recorder(), step_results=results, steps=steps)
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


if __name__ == "__main__":
    unittest.main()
