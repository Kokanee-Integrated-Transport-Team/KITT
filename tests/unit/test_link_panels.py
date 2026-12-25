"""Tests for link_panels.py: the alarm list and the stop panel together, as the window uses them. Temporary
folders and made-up data only; no hardware, no window."""

import json
import pathlib
import tempfile
import unittest
from unittest import mock

from services.pi_services import kitt_users as ku
from services.pi_services import link_alarms as la
from services.pi_services import link_monitor as lm
from services.pi_services import link_panels as lpn
from services.pi_services import link_records as lrec
from services.pi_services import link_stops as ls
from services.pi_services import occupancy as oc

WALL = 1798185600.0              # 2026-12-25 08:00:00 UTC
BOOT = "boot-1"
SHORT = "<* TRACK A ALERT OVERLOAD *>"


def allowed(_what: str) -> str:
    return ""


def remote(what: str) -> str:
    return f"Refused: {what}. View only (D-497)."


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.data = pathlib.Path(tmp.name)
        self.now = 1000.0
        self.temp = 45.0
        patch = mock.patch("services.pi_services.link_records.kt.boot_id", lambda: BOOT)
        patch.start()
        self.addCleanup(patch.stop)
        self.state = lm.MonitorState()
        self.open = None
        self.addCleanup(lambda: self.open and self.open.close())

    def panels(self, data="live", **more) -> lpn.Panels:
        """KITT LINK started again: the one before is closed, because only one may keep the alarm log."""
        if self.open is not None:
            self.open.close()
        self.open = lpn.Panels(self.data if data == "live" else data, wall=lambda: WALL + self.now,
                               mono=lambda: self.now, read_temp=lambda: self.temp, **more)
        return self.open

    @staticmethod
    def shown(panels, keys) -> dict:
        """What the Alarms tab hands over for ``keys``."""
        return la.to_acknowledge([a for a in panels.view.alarms if a.key in keys], ())

    def feed(self, line: str, link: str = "csb1", direction: str = "rx") -> None:
        self.state.ingest(lm.Event(ts=WALL + self.now, link=link, dir=direction, line=line, mono=self.now))

    def record(self, *stops, **changes) -> None:
        data = {"version": 1, "mono": self.now, "boot": BOOT, "at": "2026-12-25T08:00:00Z", "writer": "test",
                "test": False, "stops": list(stops), "calls": [], **changes}
        (self.data / ls.STATUS_FILE).write_text(json.dumps(data), encoding="utf-8")

    def stop(self, ident="s-1", reason="hand-beam", place="Wall lift") -> dict:
        return {"id": ident, "reason": reason, "place": place, "since": "2026-12-25T08:00:00Z"}

    @staticmethod
    def keys(view) -> set:
        return {a.key for a in view.alarms if a.state == la.ACTIVE}


class UpdateTests(Base):
    def test_before_the_first_update_nothing_is_said_to_be_right(self) -> None:
        view = self.panels().view
        self.assertEqual(lpn.header(view), ("alarms: checking", "dim"))
        self.assertIn("source not built", ls.lines(view.stops)[0][0])

    def test_a_short_is_an_alarm_a_stop_and_a_banner(self) -> None:
        panels = self.panels()
        self.feed(SHORT)
        view = panels.update(self.state, lap_running=False)
        self.assertIn("track-overload:A", self.keys(view))
        self.assertEqual(lpn.header(view), ("⚠ 1 ALARM", "alert"))
        self.assertTrue(ls.banner(view.stops)[0].startswith("STOPPED: TRACK A · Short circuit on the track"))
        self.assertTrue((self.data / la.LOG_FILE).is_file())

    def test_silent_boards_count_after_the_grace_period(self) -> None:
        panels = self.panels()
        view = panels.update(self.state, lap_running=False)
        self.assertEqual((self.keys(view), lpn.header(view)), (set(), ("alarms: checking", "dim")))
        self.now += la.GRACE_S + 1
        view = panels.update(self.state, lap_running=True)
        self.assertLessEqual({"csb1-blind", "mega-silent"}, self.keys(view))
        self.assertIn("NOT KNOWN WHETHER STOPPED", ls.banner(view.stops)[0])

    def test_the_temperature(self) -> None:
        panels = self.panels()
        self.now += la.GRACE_S + 1
        self.temp = 100.0
        self.assertLessEqual({"pi-hot", "pi-critical"}, self.keys(panels.update(self.state)))
        self.temp = None
        self.assertIn("pi-temp-unknown", self.keys(panels.update(self.state)))
        broken = self.panels(temp_config=self.data / "none.toml")          # no settings: not known, not "ok"
        self.now += la.GRACE_S + 1
        self.temp = 45.0
        self.assertIn("pi-temp-unknown", self.keys(broken.update(self.state)))

    def test_a_stop_of_the_record_lives_from_the_record_to_the_clear(self) -> None:
        panels = self.panels()
        self.record(self.stop())
        view = panels.update(self.state)
        self.assertIn("stop:s-1", self.keys(view))
        self.assertTrue(ls.banner(view.stops)[0].startswith("STOPPED: WALL LIFT"))
        self.now += ls.LIMIT_S + 1                                         # the writer has died
        view = panels.update(self.state)
        self.assertIn("stop:s-1", self.keys(view))
        self.assertTrue(ls.banner(view.stops)[0].startswith("LAST KNOWN STOP"))
        (self.data / ls.STATUS_FILE).unlink()
        view = self.panels().update(self.state)                            # and KITT LINK started again
        self.assertTrue(ls.banner(view.stops)[0].startswith("LAST KNOWN STOP"))
        self.record()
        self.assertNotIn("stop:s-1", self.keys(panels.update(self.state)))

    def test_the_logs_are_read_now_and_then(self) -> None:
        panels = self.panels()
        with mock.patch.object(la, "log_happenings", return_value=[]) as read:
            for _ in range(10):
                panels.update(self.state)
                self.now += 1.0
        self.assertEqual(read.call_count, 2)

    def test_a_fault_is_shown_as_not_known_and_ends(self) -> None:
        panels = self.panels()
        self.feed(SHORT)
        panels.update(self.state)
        with mock.patch.object(la, "conditions", side_effect=RuntimeError("x")):
            view = panels.update(self.state, lap_running=False)
        self.assertTrue(view.failed)
        self.assertEqual(lpn.header(view), (lpn.NOT_KNOWN, "warn"))
        self.assertIn("RuntimeError", view.problem)
        self.assertEqual(self.keys(view), {"track-overload:A"})            # the last list stays on the tab
        self.assertIn("Stops: not known", ls.lines(view.stops)[0][0])
        self.assertIn("Not known", "\n".join(lpn.alarm_lines(view)))
        self.assertTrue(all(a.unsure for a in view.alarms if a.state == la.ACTIVE))
        self.assertFalse(panels.update(self.state).failed)

    def test_a_log_line_lost_between_two_looks_is_an_alarm(self) -> None:
        panels = self.panels()
        self.now += la.GRACE_S + 1
        panels.update(self.state)
        self.assertNotIn("link-log", {a.key for a in panels.view.alarms})
        self.state.log_lost = 2                          # the log failed and was written again within the second
        with mock.patch.object(la, "conditions", side_effect=RuntimeError("x")):
            self.assertTrue(panels.update(self.state).failed)              # a fault here does not use them up
        view = panels.update(self.state)
        found = {a.key: a for a in view.alarms}["link-log"]
        self.assertEqual((found.state, found.severity), (la.ACTIVE, la.WARNING))
        self.assertIn("2 lines were not written to KITT LINK's log", found.text)
        self.assertIn("ALARM", lpn.header(view)[0])
        found = {a.key: a for a in panels.update(self.state).alarms}["link-log"]
        self.assertEqual((found.state, found.acked, found.count), (la.CLEARED, False, 1))   # listed until it is seen
        self.state.log_lost = 3
        found = {a.key: a for a in panels.update(self.state).alarms}["link-log"]
        self.assertEqual((found.state, found.count), (la.ACTIVE, 2))
        self.assertIn("1 line was not written", found.text)

    def test_a_fault_never_takes_a_stop_from_the_screen(self) -> None:
        panels = self.panels()
        self.record(self.stop(), self.stop("s-2", "fridge-empty", "Fridge"))
        self.feed(SHORT)
        before = panels.update(self.state).stops.stops
        self.now += lpn.LOGS_EVERY_S
        with mock.patch.object(la, "log_happenings", side_effect=MemoryError()):
            view = panels.update(self.state, lap_running=True)
            self.now += lpn.LOGS_EVERY_S
            again = panels.update(self.state, lap_running=True)            # and it goes on
        for failed in (view, again):
            text, role = ls.banner(failed.stops)
            self.assertTrue(failed.failed)
            self.assertIn("LAST KNOWN STOP: ", text)
            self.assertEqual(role, "warn")                                 # known no more, so not red
            self.assertEqual([s.id for s in failed.stops.stops], [s.id for s in before])
            self.assertFalse(any(s.sure for s in failed.stops.stops))
        self.assertTrue(ls.banner(panels.update(self.state).stops)[0].startswith("STOPPED"))

    def test_a_line_read_during_a_fault_is_not_lost(self) -> None:
        panels = self.panels()
        self.feed("<X>")
        with mock.patch.object(la, "log_happenings", side_effect=MemoryError()):
            panels.update(self.state)
        self.assertIn("csb1-refused", {a.key for a in panels.update(self.state).alarms})

    def test_a_record_that_cannot_be_used_is_an_alarm(self) -> None:
        panels = self.panels()
        self.assertFalse({"stop-record", "estop-record"} & self.keys(panels.update(self.state)))   # not built
        (self.data / ls.STATUS_FILE).write_text('{"version": 1, "sto', encoding="utf-8")
        buttons = lrec.Record(lrec.STALE, {}, "last record 60 s ago")
        view = panels.update(self.state, estops=buttons)
        self.assertLessEqual({"stop-record", "estop-record"}, self.keys(view))
        self.assertEqual(lpn.header(view), ("⚠ 2 ALARMS", "warn"))
        self.record()
        self.assertNotIn("stop-record", self.keys(panels.update(self.state)))
        self.record(stops="none")                                          # no list of stops: damaged
        self.assertIn("stop-record", self.keys(panels.update(self.state)))

    def test_a_record_that_is_gone_ends_no_alarm(self) -> None:
        panels = self.panels()
        (self.data / ls.STATUS_FILE).write_text('{"version": 1, "sto', encoding="utf-8")
        view = panels.update(self.state, estops=lrec.Record(lrec.STALE, {}, "last record 60 s ago"))
        self.assertLessEqual({"stop-record", "estop-record"}, self.keys(view))
        (self.data / ls.STATUS_FILE).unlink()
        view = panels.update(self.state, estops=lrec.Record(lrec.MISSING, {}, "source not built"))
        found = {a.key: a for a in view.alarms}
        for key in ("stop-record", "estop-record"):                        # never "cleared" without a new record
            self.assertEqual(la.state_text(found[key]), "ACTIVE, not known now", key)
        self.record()
        view = panels.update(self.state, estops=lrec.Record(lrec.FRESH, {"circuits": {}}))
        self.assertFalse({"stop-record", "estop-record"} & self.keys(view))
        self.assertNotIn("estop-record", self.keys(panels.update(self.state, estops=lrec.Record(lrec.FRESH, {}))))

    def test_a_new_stop_does_not_show_an_old_start(self) -> None:
        panels = self.panels()
        self.feed(SHORT)
        old = panels.update(self.state).stops.stops[0].since
        self.feed("<p0>")
        panels.update(self.state)
        self.assertTrue(panels.acknowledge_alarms(self.shown(panels, ["track-overload:A"]), "Pat", "", allowed)[0])
        self.assertEqual(panels.view.stops.stops, ())
        self.now += 50 * 86400.0
        self.feed(SHORT)
        since = panels.update(self.state).stops.stops[0].since
        self.assertNotEqual(since, old)
        self.assertTrue(since.startswith("2027-02-13T"), since)

    def test_a_halt(self) -> None:
        report = mock.Mock(halt=mock.Mock(reasons=["a train entered B5"]), warnings=())
        report.unknown_blocks.return_value = []
        view = self.panels().update(self.state, report)
        self.assertIn("occupancy-halt", self.keys(view))
        self.assertEqual(ls.banner(view.stops), ("", ""))                  # HALT has its own banner
        self.assertIsInstance(oc.Report, type)


class DemoTests(Base):
    def test_a_demo_or_replay_reads_and_writes_nothing(self) -> None:
        self.record(self.stop())
        before = sorted(p.name for p in self.data.iterdir())
        for more in ({"demo": True}, {"replay": True}, {"demo": True, "made_up": True}):
            panels = self.panels(**more)                                   # even when it is given a folder
            self.temp = 100.0
            self.feed(SHORT)
            self.now += la.GRACE_S + 1
            view = panels.update(self.state)
            self.assertNotIn("stop:s-1", self.keys(view))
            self.assertFalse([k for k in self.keys(view) if k.startswith("pi-")], more)
            for done in (panels.acknowledge_alarms(self.shown(panels, ["track-overload:A"]), "Pat", "", allowed),
                         panels.acknowledge_stops([s.id for s in view.stops.stops], "Pat", allowed)):
                self.assertEqual(done, (False, "Demo or replay: nothing was recorded."))
        self.assertEqual(sorted(p.name for p in self.data.iterdir()), before)

    def test_every_demo_heading_says_so(self) -> None:
        for more in ({"demo": True}, {"demo": True, "made_up": True}):
            self.feed(SHORT)
            view = self.panels(None, **more).update(self.state, lap_running=False)
            self.assertTrue(lpn.header(view)[0].startswith("DEMO · "), more)
            self.assertTrue(ls.banner(view.stops)[0].startswith("DEMO DATA, NOT REAL · "), more)
            self.assertTrue(ls.lines(view.stops)[0][0].startswith("DEMO DATA, NOT REAL · "), more)
            for lines in (lpn.alarm_lines(view), lpn.stop_lines(view)):
                self.assertTrue(lines[0].startswith("# DEMO DATA, NOT REAL · "), lines[0])

    def test_a_test_picture_of_the_live_window(self) -> None:
        view = self.panels(None).update(self.state)
        self.assertFalse(view.demo)
        self.assertEqual(lpn.header(view)[0], "alarms: checking")

    def test_the_monitor_refuses_demo_panels_without_demo(self) -> None:
        for argv, wanted in ((["--demo-panels"], True), (["--demo-panels", "--replay", "x.jsonl"], True),
                             (["--demo-panels", "--demo"], False)):
            args = lm.build_parser().parse_args(argv)
            with self.subTest(argv):
                if wanted:
                    with self.assertRaisesRegex(lm.SetupError, "needs --demo"):
                        lm.prepare(args)
                else:
                    lm.prepare(args)


class FullLayoutViewTests(Base):
    def test_the_planned_drawing_hides_no_alarm_and_no_stop(self) -> None:
        for more in ([], ["--demo-panels"]):
            views = []
            for drawing in ("oval", "full"):
                args = lm.build_parser().parse_args(["--gui", "--demo", "--no-log", "--layout-view", drawing, *more])
                state, source, _log, _ports = lm.prepare(args)
                self.addCleanup(source.close)
                self.assertEqual(state.full_view, drawing == "full")
                panels = self.panels(None, demo=True, made_up=args.demo_panels)
                state.ingest(lm.Event(ts=WALL, link="csb1", dir="rx", line=SHORT, prog="test", mono=self.now))
                view = panels.update(state, lap_running=False)
                views.append((lpn.header(view), ls.banner(view.stops)))
            self.assertEqual(*views)
            (count, role), (banner, _role) = views[1]
            self.assertIn("ALARM", count)
            self.assertEqual(role, "alert")
            self.assertIn("STOPPED", banner)


class AcknowledgeTests(Base):
    def acks(self) -> dict:
        return ls.read_acks(self.data)

    def test_the_alarms_tab_ends_the_reminders_too(self) -> None:
        panels = self.panels()
        self.record(self.stop())
        self.feed(SHORT)
        panels.update(self.state)
        both = self.shown(panels, ["track-overload:A", "stop:s-1"])
        done, message = panels.acknowledge_alarms(both, "Pat", "seen", allowed)
        self.assertEqual((done, message), (True, ls.ACK_TEXT))
        self.assertEqual(list(self.acks()), ["s-1"])
        self.assertTrue(all(a.acked for a in panels.view.alarms))          # shown at once
        self.assertTrue(all(s.acked for s in panels.view.stops.stops))
        self.assertEqual(lpn.header(panels.view), ("2 active, acknowledged", "warn"))
        self.assertTrue(ls.banner(panels.view.stops)[0].startswith("STOPPED"))       # a stop stays a stop

    def test_a_stop_that_came_after_the_panel_was_drawn_is_left(self) -> None:
        panels = self.panels()
        self.record(self.stop())
        panels.update(self.state)
        seen = panels.view
        self.record({**self.stop(), "reason": "fault"})
        panels.update(self.state)                                          # another reason: something new
        for done in (panels.acknowledge_alarms(la.to_acknowledge(seen.alarms, ()), "Pat", "", allowed),):
            self.assertEqual(done, (False, la.ACK_CHANGED))
        self.assertEqual(self.acks(), {})                                  # and its reminders go on
        panels.view = seen                                                 # the stop panel as it was drawn
        self.assertEqual(panels.acknowledge_stops(["s-1"], "Pat", allowed), (False, la.ACK_CHANGED))
        self.assertEqual(self.acks(), {})

    def test_an_acknowledged_stop_that_gets_another_reason_asks_again(self) -> None:
        panels = self.panels()
        self.record(self.stop())
        view = panels.update(self.state)
        self.assertEqual(panels.acknowledge_stops([s.id for s in view.stops.stops], "Pat", allowed),
                         (True, ls.ACK_TEXT))
        self.assertTrue(panels.view.stops.stops[0].acked)
        self.record({**self.stop(), "reason": "fault"})
        view = panels.update(self.state)
        self.assertFalse(view.alarms[0].acked)                             # the alarm list and the stop panel agree
        self.assertEqual([s.acked for s in view.stops.stops], [""])
        self.assertNotIn("Acknowledged", "\n".join(t for t, _ in ls.lines(view.stops)))
        self.assertEqual(panels.acknowledge_stops(["s-1"], "Pat", allowed), (True, ls.ACK_TEXT))
        self.assertEqual(self.acks()["s-1"]["reason"], "fault")
        self.assertTrue(panels.view.stops.stops[0].acked)

    def test_the_stop_panel(self) -> None:
        panels = self.panels()
        self.record(self.stop(), self.stop("s-2", "fridge-empty", "Fridge"))
        self.feed(SHORT)
        view = panels.update(self.state)
        self.assertEqual(panels.acknowledge_stops([s.id for s in view.stops.stops], "Pat", allowed),
                         (True, ls.ACK_TEXT))
        self.assertEqual(sorted(self.acks()), ["s-1", "s-2"])              # the quiet stop has no alarm
        self.assertTrue(all(a.acked for a in panels.view.alarms))
        self.assertEqual(panels.acknowledge_stops(["none"], "Pat", allowed), (False, la.ACK_NOTHING))

    def test_a_stop_without_a_record_writes_only_the_alarm_log(self) -> None:
        panels = self.panels()
        self.feed(SHORT)
        view = panels.update(self.state)
        self.assertEqual(panels.acknowledge_stops([s.id for s in view.stops.stops], "Pat", allowed),
                         (True, la.ACK_DONE))
        self.assertFalse((self.data / ls.ACK_FILE).exists())

    def test_a_remote_session_acknowledges_nothing(self) -> None:
        panels = self.panels()
        self.record(self.stop())
        view = panels.update(self.state)
        log = (self.data / la.LOG_FILE).read_bytes()
        for done, message in (panels.acknowledge_alarms(self.shown(panels, ["stop:s-1"]), "Pat", "", remote),
                              panels.acknowledge_stops([s.id for s in view.stops.stops], "Pat", remote)):
            self.assertFalse(done)
            self.assertIn("D-497", message)
        self.assertEqual((self.data / la.LOG_FILE).read_bytes(), log)
        self.assertFalse((self.data / ls.ACK_FILE).exists())
        self.assertFalse(any(a.acked for a in panels.view.alarms))

    def test_a_failed_write_is_never_called_done(self) -> None:
        panels = self.panels()
        self.record(self.stop())
        panels.update(self.state)
        with mock.patch.object(ku, "append_jsonl_all", side_effect=OSError(28, "No space left")):
            self.assertEqual(panels.acknowledge_alarms(self.shown(panels, ["stop:s-1"]), "Pat", "", allowed),
                             (False, la.ACK_NO_LOG))
        self.assertFalse((self.data / ls.ACK_FILE).exists())               # the alarm log comes first
        with mock.patch.object(ku, "atomic_write_text", side_effect=OSError(28, "No space left")):
            done, message = panels.acknowledge_alarms(self.shown(panels, ["stop:s-1"]), "Pat", "", allowed)
        self.assertFalse(done)
        self.assertIn("reminders may go on", message)


class ConsoleTests(Base):
    def test_lines(self) -> None:
        panels = self.panels()
        lines = lpn.alarm_lines(panels.update(self.state))
        self.assertEqual(lines[:2], ["# Alarms", "- No alarms seen. Some sources have not reported yet."])
        self.assertIn("not a safety device", lines[-1])
        self.assertEqual(lpn.status_line(panels.view), "- Alarms: checking (type `alarms`)")
        self.record(self.stop(place="Lift **1**"))
        view = panels.update(self.state)
        self.assertIn("- **CRITICAL** ACTIVE · Layout stopped: Lift \\*\\*1\\*\\*", "\n".join(lpn.alarm_lines(view)))
        self.assertIn("STOPPED: Lift \\*\\*1\\*\\* · Hand beam blocked", "\n".join(lpn.stop_lines(view)))
        self.assertEqual(lpn.status_line(view), "- Alarms: ⚠ 1 ALARM (type `alarms`)")

    def test_a_long_list_is_cut_and_says_so(self) -> None:
        self.record(*[self.stop(f"s-{n}") for n in range(24)])
        lines = lpn.alarm_lines(self.panels().update(self.state))
        self.assertEqual(sum(line.startswith("- **CRITICAL**") for line in lines), lpn.CONSOLE_ALARMS)
        self.assertIn("- and 4 more on the Alarms tab", lines)

    def test_a_missing_record_type(self) -> None:
        self.assertEqual(self.panels().view.stops.record.state, lrec.MISSING)


if __name__ == "__main__":
    unittest.main()
