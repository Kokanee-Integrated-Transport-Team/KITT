"""Tests for cirKITT's LIVE panel data (cirkitt_live.py): readings KITT LINK already holds, mapped onto
the wiring, and the reported-vs-predicted track current. Fed through KITT LINK's own MonitorState, as
the tap and usbmon would; no device, no hardware."""

import ast
import dataclasses
import pathlib
import unittest
from types import SimpleNamespace

from services.pi_services import cirkitt_live as cl
from services.pi_services import cirkitt_model as cm
from services.pi_services import link_layout as lay
from services.pi_services import link_monitor as lm
from services.pi_services import link_system as ls

PI = pathlib.Path(cl.__file__).parent


WALL = 1_766_000_000.0      # the wall clock sits far from the monotonic one, so an age taken from ts shows


def state_with(*lines):
    """Each line is (mono, link, line) or (mono, link, line, dir): ``mono`` is the monotonic stamp, and the wall ``ts`` is WALL
    later, so any age worked out from the wall clock instead of mono gives a wrong answer (D-358)."""
    state = lm.MonitorState()
    state.layout = lay.LayoutState(lay.load_layout(lay.DEFAULT_LAYOUT))
    for mono, link, line, *direction in lines:
        state.ingest(lm.Event(ts=WALL + mono, link=link, dir=(direction or ["rx"])[0], line=line, mono=mono))
    return state


OPEN = (0.5, "csb1", "", "open")          # a tapped program has the CSB1 port open: the view is live
ON = (1.0, "csb1", "<p1>")
A410 = "<* TRACK A NORMAL (after 20msec/20msec) 410mA *>"
FLOWS = SimpleNamespace(error="", drive_amps={"csb1 TRACK_A_1/TRACK_A_2": 0.40})


def track_a(view):
    return next(c for c in view.compare if "track A" in c[1])


class LiveTests(unittest.TestCase):
    def setUp(self) -> None:
        self.wiring = cm.load_wiring()

    def test_nothing_heard_is_not_known(self) -> None:
        view = cl.snapshot(self.wiring, state_with(), 10.0, lm.fmt_age)
        self.assertEqual(view.places["bd20"].health, ls.WAITING)
        self.assertEqual(view.measured_amps, {})
        self.assertTrue(all(v == "NOT KNOWN" for v, _s, _t in view.compare))
        self.assertEqual(view.places["track_b1"].health, ls.UNWATCHED)       # a wiring-only item

    def test_occupancy_and_its_age(self) -> None:
        state = state_with((1.0, "rfid", "OCC B1 OCCUPIED"))
        fresh = cl.snapshot(self.wiring, state, 2.0, lm.fmt_age)
        self.assertEqual(fresh.places["bd20"].health, ls.OK)
        self.assertIn("OCCUPIED", fresh.places["bd20"].text)
        old = cl.snapshot(self.wiring, state, 60.0, lm.fmt_age)
        self.assertEqual(old.places["bd20"].health, ls.STALE)                # never shown as current

    def test_track_current_reported(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", A410))
        view = cl.snapshot(self.wiring, state, 3.0, lm.fmt_age)
        self.assertEqual(view.measured_amps, {"A": 0.41})
        self.assertIn("410 mA", view.wires["W001"].text)
        a = next(c for c in view.compare if "track A" in c[1])
        self.assertEqual(a[0], "NOT KNOWN")                                  # nothing predicted: no draw recorded
        self.assertIn("410 mA", a[2])

    def test_reported_vs_predicted(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", A410))
        for predicted, verdict in ((0.40, "OK"), (1.50, "WARN")):
            flows = SimpleNamespace(error="", drive_amps={"csb1 TRACK_A_1/TRACK_A_2": predicted})
            view = cl.snapshot(self.wiring, state, 3.0, lm.fmt_age, flows)
            a = next(c for c in view.compare if "track A" in c[1])
            self.assertEqual(a[0], verdict, predicted)

    def test_wires_follow_their_links(self) -> None:
        view = cl.snapshot(self.wiring, state_with(), 1.0, lm.fmt_age)
        self.assertEqual(view.wires["W003"].health, ls.UNWATCHED)            # its link has no live key
        self.assertIn(view.wires["W001"].health, (ls.WAITING, ls.STALE))    # nothing heard is never OK

    def test_what_is_not_installed_is_never_green(self) -> None:
        """A link that is heard says nothing about a wire or part that is only planned or a placeholder."""
        state = state_with(OPEN, ON, (2.0, "csb1", A410))
        for status in (cm.PLANNED, ls.PLACEHOLDER, ls.KNOWN):
            w = dataclasses.replace(
                self.wiring, wires=tuple(dataclasses.replace(x, status=status) for x in self.wiring.wires),
                places={i: dataclasses.replace(p, status=status) for i, p in self.wiring.places.items()})
            view = cl.snapshot(w, state, 3.0, lm.fmt_age)
            for mark in (view.wires["W001"], view.places["track_main"]):
                self.assertIn("410 mA", mark.text)
                if status == ls.KNOWN:
                    self.assertEqual((mark.health, mark.rgb), (ls.OK, cl.HEALTH_RGB[ls.OK]))
                else:
                    self.assertEqual((mark.health, mark.rgb), (status, cl.HEALTH_RGB[ls.PLACEHOLDER]))
                    self.assertIn(f"is {status}, not recorded as installed", mark.text)

    def test_a_fault_still_shows_on_a_planned_wire(self) -> None:
        view = cl.snapshot(self.wiring, state_with((1.0, "csb1", "<* TRACK A ALERT FAULT *>")), 2.0, lm.fmt_age)
        self.assertEqual(self.wiring.wires[0].status, cm.PLANNED)
        self.assertEqual(view.wires["W001"].health, ls.FAULT)

    def test_rows_worst_first(self) -> None:
        view = cl.snapshot(self.wiring, state_with((1.0, "csb1", "<* TRACK A ALERT FAULT *>")), 2.0, lm.fmt_age)
        rows = cl.rows(self.wiring, view)
        self.assertEqual(rows[0][0], ls.FAULT)
        self.assertTrue(all(r[3].startswith("#") for r in rows))

    def test_wall_clock_is_never_used_for_age(self) -> None:
        """mono 1.0 heard, now mono 60.0: stale. An age from the wall ts (WALL + 1.0) would be negative
        and read OK (L2)."""
        old = cl.snapshot(self.wiring, state_with((1.0, "rfid", "OCC B1 OCCUPIED")), 60.0, lm.fmt_age)
        self.assertEqual(old.places["bd20"].health, ls.STALE)


class CurrentFreshnessTests(unittest.TestCase):
    """L1 (D-001): a track current is compared only for the power-on that is running now."""

    def setUp(self) -> None:
        self.wiring = cm.load_wiring()

    def verdict(self, state, now=3.0):
        return track_a(cl.snapshot(self.wiring, state, now, lm.fmt_age, FLOWS))

    def test_fresh_reading_this_power_on_is_ok(self) -> None:
        self.assertEqual(self.verdict(state_with(OPEN, ON, (2.0, "csb1", A410)))[0], "OK")

    def test_old_reading_still_ok_while_power_stays_on(self) -> None:
        """The CSB1 reports once after power-on, so age alone does not make it stale."""
        self.assertEqual(self.verdict(state_with(OPEN, ON, (2.0, "csb1", A410)), now=10_000.0)[0], "OK")

    def test_power_off_is_stale_with_age(self) -> None:
        verdict, _s, text = self.verdict(state_with(OPEN, ON, (2.0, "csb1", A410), (5.0, "csb1", "<p0>")), now=10_000.0)
        self.assertEqual(verdict, "STALE")
        self.assertIn("OFF", text)
        self.assertIn(lm.fmt_age(9_998.0), text)

    def test_track_alert_is_not_known(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", A410), (3.0, "csb1", "<* TRACK A ALERT OVERLOAD *>"))
        verdict, _s, text = self.verdict(state, now=4.0)
        self.assertEqual(verdict, "NOT KNOWN")
        self.assertIn("OVERLOAD", text)

    def test_csb1_restart_is_stale(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", A410), (5.0, "csb1", "<iDCC-EX V-5.4.0 / MEGA / STANDARD_MOTOR_SHIELD G-devel>"))
        self.assertEqual(self.verdict(state, now=6.0)[0], "STALE")

    def test_reading_from_the_previous_power_on_is_stale(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", A410), (5.0, "csb1", "<p0>"), (6.0, "csb1", "<p1>"))
        verdict, _s, text = self.verdict(state, now=7.0)
        self.assertEqual(verdict, "STALE")
        self.assertIn("before this power-on", text)

    def test_unknown_power_is_stale(self) -> None:
        self.assertEqual(self.verdict(state_with(OPEN, (2.0, "csb1", A410)))[0], "STALE")

    def test_csb1_view_not_live_is_stale(self) -> None:
        verdict, _s, text = self.verdict(state_with(ON, (2.0, "csb1", A410)))
        self.assertEqual(verdict, "STALE")
        self.assertIn("not live", text)

    def test_per_track_power_off_then_current_is_stale(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", "<p0 A>"), (3.0, "csb1", A410))
        verdict, _s, text = self.verdict(state, now=4.0)
        self.assertEqual(verdict, "STALE")
        self.assertIn("OFF", text)

    def test_power_by_track_name_only_is_stale(self) -> None:
        """N4: <p1 MAIN> alone does not say which output is track A (D-440)."""
        verdict, _s, text = self.verdict(state_with(OPEN, (1.0, "csb1", "<p1 MAIN>"), (2.0, "csb1", A410)))
        self.assertEqual(verdict, "STALE")
        self.assertIn("D-440", text)

    def test_reading_after_now_is_a_clock_mismatch(self) -> None:
        verdict, _s, text = self.verdict(state_with(OPEN, ON, (20.0, "csb1", A410)), now=3.0)
        self.assertEqual(verdict, "STALE")
        self.assertIn("clock mismatch", text)

    def test_ok_text_gives_the_age(self) -> None:
        _v, _s, text = self.verdict(state_with(OPEN, ON, (2.0, "csb1", A410)), now=7.0)
        self.assertIn(lm.fmt_age(5.0), text)


class TrackMainMarkTests(unittest.TestCase):
    """N1: W001, W002 and the track_main box take track:main; a current not from this power-on is
    never shown as current there, and the mark is not OK. The wires are taken as known here: a planned one is
    never OK (test_what_is_not_installed_is_never_green), which would hide what is tested."""

    def setUp(self) -> None:
        w = cm.load_wiring()
        self.wiring = dataclasses.replace(w, wires=tuple(dataclasses.replace(x, status=ls.KNOWN) for x in w.wires))

    def marks(self, state, now):
        view = cl.snapshot(self.wiring, state, now, lm.fmt_age, FLOWS)
        return [view.wires["W001"], view.wires["W002"], view.places["track_main"]]

    def check_not_current(self, state, now) -> None:
        for mark in self.marks(state, now):
            self.assertNotEqual(mark.health, ls.OK, mark.text)
            self.assertIn("current not known", mark.text)
            self.assertNotIn("· 410 mA", mark.text)

    def test_fresh_reading_stays_ok_with_its_current(self) -> None:
        for mark in self.marks(state_with(OPEN, ON, (2.0, "csb1", A410)), 3.0):
            self.assertEqual(mark.health, ls.OK)
            self.assertIn("410 mA", mark.text)

    def test_power_off_then_on_without_a_new_current(self) -> None:
        self.check_not_current(state_with(OPEN, ON, (2.0, "csb1", A410), (5.0, "csb1", "<p0>"),
                                          (6.0, "csb1", "<p1>")), 7.0)

    def test_power_off(self) -> None:
        self.check_not_current(state_with(OPEN, ON, (2.0, "csb1", A410), (5.0, "csb1", "<p0>")), 7.0)

    def test_csb1_restart(self) -> None:
        self.check_not_current(state_with(OPEN, ON, (2.0, "csb1", A410),
                                          (5.0, "csb1", "<iDCC-EX V-5.4.0 / MEGA / STANDARD_MOTOR_SHIELD G-devel>")), 7.0)


class RefreshTests(unittest.TestCase):
    """N3: the LIVE refresh without GTK (cirkitt_live.refresh)."""

    def setUp(self) -> None:
        self.wiring = cm.load_wiring()

    def test_missing_wiring_shows_nothing_as_current(self) -> None:
        view, table, label = cl.refresh(None, "ValueError: bad file", lambda: 1 / 0, lambda w: None)
        self.assertEqual((view.places, view.wires, view.compare, table), ({}, {}, [], []))
        self.assertEqual(label, "LIVE cannot show: the wiring did not load (ValueError: bad file)")

    def test_state_read_failure_greys_everything(self) -> None:
        def broken():
            raise RuntimeError("boom")
        view, table, label = cl.refresh(self.wiring, "", broken, lambda w: None)
        self.assertEqual({r[0] for r in table}, {ls.WAITING})
        self.assertIn("LIVE cannot read the state: RuntimeError: boom", label)
        self.assertEqual(view.compare, [])

    def test_solve_failure_keeps_the_readings_and_says_why(self) -> None:
        def broken(_wiring):
            raise ValueError("no solution")
        state = state_with(OPEN, ON, (2.0, "csb1", A410))
        view, table, label = cl.refresh(self.wiring, "", lambda: (state, 3.0, lm.fmt_age), broken)
        self.assertIn("410 mA", view.wires["W001"].text)
        self.assertIn("DC solution failed (ValueError: no solution)", label)
        self.assertNotIn("KITT LINK's state", label)

    def test_normal_refresh(self) -> None:
        state = state_with(OPEN, ON, (2.0, "csb1", A410))
        view, table, label = cl.refresh(self.wiring, "", lambda: (state, 3.0, lm.fmt_age), lambda w: FLOWS)
        self.assertTrue(label.startswith("Track current, reported vs the wiring's DC solution:"))
        self.assertIn("OK: ", label)
        self.assertEqual(len(table), len(self.wiring.places) + len(self.wiring.wires))


class UnreadableTests(unittest.TestCase):
    def test_a_failed_refresh_greys_everything(self) -> None:
        """L3: the last good colours are not left on screen after a failed refresh."""
        wiring = cm.load_wiring()
        view = cl.unreadable(wiring, "RuntimeError: boom")
        self.assertEqual(set(view.places), set(wiring.places))
        self.assertEqual({m.health for m in list(view.places.values()) + list(view.wires.values())}, {ls.WAITING})
        self.assertTrue(all("boom" in m.text for m in view.wires.values()))
        self.assertEqual(view.compare, [])
        self.assertEqual(len(cl.rows(wiring, view)), len(wiring.places) + len(wiring.wires))


class ViewOnlyTests(unittest.TestCase):
    def test_live_reads_memory_only(self) -> None:
        """No file, socket, serial or subprocess use at all in cirkitt_live: it only reads the state it is given."""
        tree = ast.parse((PI / "cirkitt_live.py").read_text())
        imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        imported |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertFalse(imported & {"socket", "serial", "subprocess", "os", "fcntl", "termios", "select"})
        calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
        self.assertNotIn("open", calls)


if __name__ == "__main__":
    unittest.main()
