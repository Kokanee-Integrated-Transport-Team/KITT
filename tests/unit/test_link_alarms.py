"""Tests for KITT LINK's alarms (services/pi_services/link_alarms.py): every source in each state, the
alarm log, a restart, a wrong clock, damaged files and a failed write. No device, no window."""

import ast
import datetime as dt
import json
import pathlib
import tempfile
import types
import unittest
from unittest import mock

from services.pi_services import link_alarms as la
from services.pi_services import link_monitor as lm
from services.pi_services import link_records as lrec
from services.pi_services import occupancy as oc
from services.pi_services import pi_temp_bar as ptb
from services.utils import kitt_time as kt

REPO = pathlib.Path(__file__).resolve().parents[2]
DAY = 86400.0
YEAR = 365 * DAY
WALL = 1798177692.0          # 2026-12-25 05:48:12 UTC
NOW = 1000.0                 # monotonic
STARTED = 900.0
FLASHED = "<iDCC-EX V-5.6.6 / ESP32 / EXCSB1 G-master-202609231425Z>"
GAVE_UP = "the Mega did not keep running after 3 resets in 60 s: lamp letters stay held."
RESET = "the Mega has been silent for 3 s: lamp letters held, resetting it (DTR), reset 1 of at most 3 in 60 s"


def allowed(_what: str) -> str:
    return ""


def ack(book, keys, by, note, refused):
    """Acknowledge ``keys`` as they are in the list now."""
    news = {a.key: a.news for a in book.history()}
    return book.acknowledge({k: news.get(k, 1) for k in keys}, by, note, refused)


def feed(state, link, direction, line="", note="", mono=NOW, history=False):
    event = lm.Event(ts=WALL + mono - NOW, link=link, dir=direction, line=line, note=note,
                     mono=None if history else mono)
    event.history = history
    state.ingest(event)
    return state


def report(states=(), warnings=(), halt=()):
    blocks = {b: oc.BlockReport(b, s, oc.UNKNOWN, "") for b, s in states}
    return oc.Report(blocks, {}, tuple(warnings), oc.Halt(1, tuple(halt), (), WALL) if halt else None, WALL)


def seen(state=None, **more):
    return la.Seen(state or lm.MonitorState(), **more)


def states(what, now=NOW, started=STARTED):
    return {c.key: c.state for c in la.conditions(what, now, started)}


def one(key, state, text="it is so"):
    return [la.Condition(key, state, text, "a source", ("<raw>",))]


def happening(n, key="csb1-refused", at=WALL):
    return la.Happening(key, f"ident {n}", f"text {n}", "a source", at, (f"raw {n}",))


class Clock:
    def __init__(self, wall=WALL, mono=NOW):
        self.wall, self.mono = wall, mono


class TempCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = pathlib.Path(folder.name)
        self.log = self.dir / la.LOG_FILE
        self.clock = Clock()
        self.open = None
        self.addCleanup(lambda: self.open and self.open.close())

    def book(self):
        """KITT LINK started again: the book before this one is closed, because only one may keep the log."""
        if self.open is not None:
            self.open.close()
        self.open = self.other_book()
        return self.open

    def other_book(self):
        return la.AlarmBook(self.dir, wall=lambda: self.clock.wall, mono=lambda: self.clock.mono)

    def records(self):
        return [json.loads(line) for line in self.log.read_text(encoding="utf-8").splitlines()]

    def line(self, ev, key, days, **more):
        at = kt.iso_utc(dt.datetime.fromtimestamp(self.clock.wall - days * DAY, kt.UTC))
        return json.dumps({"v": 1, "at": at, "ev": ev, "key": key, "text": "old text", "source": "s", "by": "Pat",
                           **more})

    def write(self, *lines):
        self.log.write_text("".join(line + "\n" for line in lines), encoding="utf-8")


# -- conditions ----------------------------------------------------------------------------------

class ConditionTests(unittest.TestCase):
    def test_track_overload(self):
        state = lm.MonitorState()
        self.assertNotIn("track-overload:A", states(seen(state)))
        feed(state, "csb1", "rx", "<* TRACK A ALERT OVERLOAD *>")
        found = [c for c in la.conditions(seen(state), NOW, STARTED) if c.key == "track-overload:A"][0]
        self.assertEqual((found.state, found.text, found.raw),
                         (la.TRUE, "Track A: OVERLOAD", ("<* TRACK A ALERT OVERLOAD *>",)))
        feed(state, "csb1", "rx", "<* TRACK A NORMAL (after 20msec/20msec) 41mA *>")
        self.assertEqual(states(seen(state))["track-overload:A"], la.FALSE)

    def test_a_reading_from_the_log_is_history(self):
        state = feed(lm.MonitorState(), "csb1", "rx", "<* TRACK A ALERT OVERLOAD *>", history=True)
        feed(state, "csb1", "rx", "<* TRACK B NORMAL (x) 41mA *>", history=True)
        self.assertEqual(states(seen(state))["track-overload:A"], la.UNKNOWN)
        self.assertEqual(states(seen(state))["track-overload:B"], la.UNKNOWN)

    def test_csb1_blind(self):
        state = lm.MonitorState()
        self.assertEqual(states(seen(state))["csb1-blind"], la.TRUE)
        self.assertEqual(states(seen(state), now=STARTED + 9.9)["csb1-blind"], la.UNKNOWN)
        self.assertEqual(states(seen(state), now=STARTED + la.GRACE_S)["csb1-blind"], la.TRUE)
        feed(state, "csb1", "open")
        self.assertEqual(states(seen(state))["csb1-blind"], la.FALSE)

    def test_mega_silent(self):
        state = lm.MonitorState()
        self.assertEqual(states(seen(state))["mega-silent"], la.TRUE)                # nothing heard
        self.assertEqual(states(seen(state), now=STARTED + 1)["mega-silent"], la.UNKNOWN)
        feed(state, "rfid", "rx", "OCC B1 CLEAR")
        self.assertEqual(states(seen(state), now=NOW + 5)["mega-silent"], la.FALSE)
        self.assertEqual(states(seen(state), now=NOW + 5.1)["mega-silent"], la.TRUE)
        self.assertEqual(states(seen(state), now=NOW - 2)["mega-silent"], la.TRUE)   # dated ahead
        feed(state, "rfid", "linkdown", note="serial link closed")
        self.assertEqual(states(seen(state))["mega-silent"], la.TRUE)
        old = feed(lm.MonitorState(), "rfid", "rx", "OCC B1 CLEAR", history=True)
        self.assertEqual(states(seen(old))["mega-silent"], la.TRUE)

    def test_mega_gave_up(self):
        state = lm.MonitorState()
        self.assertEqual(states(seen(state))["mega-gave-up"], la.UNKNOWN)
        feed(state, "rfid", "linkdown", note=GAVE_UP, history=True)
        self.assertEqual(states(seen(state))["mega-gave-up"], la.UNKNOWN)
        feed(state, "rfid", "linkdown", note=GAVE_UP)
        self.assertEqual(states(seen(state))["mega-gave-up"], la.TRUE)
        feed(state, "rfid", "close")
        self.assertEqual(states(seen(state))["mega-gave-up"], la.TRUE)
        feed(state, "rfid", "linkdown", note="cannot open it; retrying")     # another reason: not known if it runs
        self.assertEqual(states(seen(state))["mega-gave-up"], la.UNKNOWN)
        feed(state, "rfid", "rx", "OCC B1 CLEAR")
        self.assertEqual(states(seen(state))["mega-gave-up"], la.FALSE)

    def test_firmware(self):
        state = lm.MonitorState()
        self.assertEqual(states(seen(state))["firmware:csb1"], la.UNKNOWN)
        feed(state, "csb1", "rx", FLASHED)
        self.assertEqual(states(seen(state))["firmware:csb1"], la.FALSE)
        feed(state, "csb1", "rx", "<iDCC-EX V-9.9.9 / OTHER>")
        self.assertEqual(states(seen(state))["firmware:csb1"], la.TRUE)
        feed(state, "rfid", "rx", "READY mega_io B1 pin 24")
        self.assertEqual(states(seen(state))["firmware:mega"], la.TRUE)
        for line in (FLASHED, "<iDCC-EX V-9.9.9 / OTHER>"):
            old = feed(lm.MonitorState(), "csb1", "rx", line, history=True)
            self.assertEqual(states(seen(old))["firmware:csb1"], la.UNKNOWN)

    def test_a_mega_that_does_not_answer_is_an_alarm(self):
        state = feed(lm.MonitorState(), "rfid", "tx", "?", mono=NOW - 20)
        feed(state, "rfid", "rx", "OCC B1 CLEAR")
        self.assertEqual(states(seen(state))["firmware:mega"], la.TRUE)

    def test_occupancy(self):
        keys = ("occupancy-halt", "occupancy-unknown", "occupancy-other")
        self.assertEqual([states(seen())[k] for k in keys], [la.UNKNOWN] * 3)
        good = report([("B1", oc.CLEAR), ("B2", oc.OCCUPIED)])
        self.assertEqual([states(seen(report=good))[k] for k in keys], [la.FALSE] * 3)
        bad = report([("B1", oc.UNKNOWN)], ["Occupancy unknown in 1 block: B1", "?1 is not identified"],
                     ["B2 reads occupied"])
        found = {c.key: c for c in la.conditions(seen(report=bad), NOW, STARTED)}
        self.assertEqual([found[k].state for k in keys], [la.TRUE] * 3)
        self.assertEqual([found[k].text for k in keys],
                         ["B2 reads occupied", "Occupancy unknown in 1 block: B1", "?1 is not identified"])

    def test_occupancy_with_an_engine_problem(self):
        self.assertEqual(states(seen(occ_problem="occupancy not tracked"))["occupancy-other"], la.TRUE)
        # After an engine error the report is the last good one: nothing missing from it is proven gone.
        good = report([("B1", oc.CLEAR)])
        found = states(seen(report=good, occ_error="occupancy engine: broken"))
        self.assertEqual((found["occupancy-halt"], found["occupancy-unknown"], found["link-log"]),
                         (la.UNKNOWN, la.UNKNOWN, la.TRUE))

    def test_the_engines_blind_warning_waits_for_the_grace_too(self):
        blind = "CSB1 link not visible (no program): its detectors count as UNKNOWN"
        what = seen(report=report((), [blind]))
        self.assertEqual(states(what, now=STARTED + 1)["occupancy-other"], la.UNKNOWN)
        self.assertEqual(states(what)["occupancy-other"], la.TRUE)
        both = seen(report=report((), [blind, "a lost train"]))
        self.assertEqual(states(both, now=STARTED + 1)["occupancy-other"], la.TRUE)

    def test_temperature(self):
        keys = ("pi-hot", "pi-critical", "pi-temp-unknown")
        for temp, wanted in (("ok", (la.FALSE, la.FALSE, la.FALSE)), ("hot", (la.TRUE, la.FALSE, la.FALSE)),
                             ("critical", (la.TRUE, la.TRUE, la.FALSE)), ("", (la.UNKNOWN, la.UNKNOWN, la.TRUE)),
                             ("nonsense", (la.UNKNOWN, la.UNKNOWN, la.TRUE))):
            found = states(seen(temp=temp))
            self.assertEqual(tuple(found[k] for k in keys), wanted, temp)
            early = states(seen(temp=temp), now=STARTED + 1)
            self.assertEqual({early[k] for k in keys}, {la.UNKNOWN})

    def test_temp_state_follows_the_bar(self):
        config = ptb.load_config()
        bar = ptb.TempBar(config)
        self.assertEqual([la.temp_state(bar.update(t), config) for t in (20, 74, 75, 84, 85, 84.5, 60, None)],
                         ["ok", "ok", "hot", "hot", "critical", "critical", "ok", ""])
        self.assertEqual(la.temp_state(ptb.Level(3), None), "")
        self.assertEqual(la.temp_state(ptb.Level(99), config), "")

    def test_link_log(self):
        state = lm.MonitorState()
        self.assertEqual(states(seen(state))["link-log"], la.FALSE)
        self.assertEqual(states(seen(state, not_logged=1))["link-log"], la.TRUE)     # over before this look
        state.log_error = "log not written: full"
        self.assertEqual(states(seen(state))["link-log"], la.TRUE)
        found = [c for c in la.conditions(seen(state, not_logged=3), NOW, STARTED) if c.key == "link-log"]
        self.assertEqual(found[0].raw, ("log not written: full",))                   # still failing: said once

    def test_a_source_that_cannot_be_worked_out_is_an_alarm(self):
        self.assertEqual(states(seen(types.SimpleNamespace(), report=report())),
                         {"link-log": la.TRUE,
                          "occupancy-halt": la.FALSE, "occupancy-unknown": la.FALSE, "occupancy-other": la.FALSE,
                          "pi-hot": la.UNKNOWN, "pi-critical": la.UNKNOWN, "pi-temp-unknown": la.TRUE})

    def test_every_key_has_a_kind(self):
        state = feed(lm.MonitorState(), "csb1", "rx", "<* TRACK A ALERT OVERLOAD *>")
        for key in states(seen(state, report=report())):
            self.assertIn(key.split(":")[0], la.KINDS)
        self.assertEqual(la.kind_of("stop:s-1").severity, la.CRITICAL)
        self.assertEqual(la.kind_of("not a key").severity, la.WARNING)


# -- happenings ----------------------------------------------------------------------------------

class EventTests(unittest.TestCase):
    def read(self, *events, lap=True, reader=None, state=None):
        state = state or lm.MonitorState()
        for event in events:
            feed(state, *event[:2], **dict(zip(("line", "note", "mono", "history"), event[2:])))
        return [h.key for h in (reader or la.EventReader()).read(state, lap)]

    def test_lines(self):
        for event, key in ((("csb1", "rx", "<X>"), "csb1-refused"), (("csb1", "rx", FLASHED), "csb1-restart"),
                           (("rfid", "rx", "READY kitt_mega 2"), "mega-restart"),
                           (("rfid", "linkdown", "", RESET), "mega-reset"),
                           (("rfid", "rx", "WATCHDOG flash"), "lamp-watchdog"),
                           (("rfid", "rx", "BAD 0x41"), "mega-byte"),
                           (("rfid", "rx", "ERR checksum"), "rfid-error")):
            self.assertEqual(self.read(event), [key])
            self.assertEqual(self.read(event[:2] + (event[2], event[3] if len(event) > 3 else "", NOW, True)), [],
                             "a reloaded line raises nothing")
        for event in (("csb1", "tx", "<X>"), ("csb1", "rx", "<p1>"), ("rfid", "rx", "WATCHDOG bar"),
                      ("rfid", "rx", "OCC B1 CLEAR"), ("rfid", "linkdown", "", GAVE_UP), ("rfid", "tx", "G")):
            self.assertEqual(self.read(event), [])

    def test_a_restart_counts_only_when_it_was_not_expected(self):
        banner = ("csb1", "rx", FLASHED, "", NOW)
        for lap, words in ((True, "restarted while a lap or drive ran"), (None, "it is not known whether"),
                           (False, "restarted. No lap or drive was seen running")):
            self.assertEqual(self.read(banner, lap=lap), ["csb1-restart"])
            self.assertIn(words, la.EventReader().read(feed(lm.MonitorState(), *banner[:3]), lap)[0].text)
        for before in (("csb1", "open", "", ""), ("csb1", "tx", "<s>", "")):
            self.assertEqual(self.read(before + (NOW - 4.9,), banner), [])
            self.assertEqual(self.read(before + (NOW - 5.0,), banner), ["csb1-restart"])
        state, reader = lm.MonitorState(), la.EventReader()       # the open came in an earlier read
        self.assertEqual(self.read(("csb1", "open", "", "", NOW - 1), state=state, reader=reader), [])
        self.assertEqual(self.read(banner, state=state, reader=reader), [])

    def test_each_line_once_and_the_command_before_a_refusal(self):
        state, reader = lm.MonitorState(), la.EventReader()
        feed(state, "csb1", "tx", "<F 6313 2 0>")
        feed(state, "csb1", "rx", "<X>")
        self.assertIn("<F 6313 2 0>", reader.read(state, True)[0].text)
        self.assertEqual(reader.read(state, True), [])

    def test_ready_after_a_question_is_not_called_a_restart(self):
        state = feed(lm.MonitorState(), "rfid", "tx", "?", mono=NOW - 1)
        feed(state, "rfid", "rx", "READY kitt_mega 2")
        self.assertIn("may not have restarted", la.EventReader().read(state, None)[0].text)

    def test_lost_lines(self):
        state, reader = lm.MonitorState(), la.EventReader()
        for _ in range(lm.PANE_KEEP):
            feed(state, "csb1", "rx", "<p1>")
        self.assertEqual(reader.read(state, None), [])
        for _ in range(lm.PANE_KEEP + 3):
            feed(state, "csb1", "rx", "<p1>")
        found = reader.read(state, None)
        self.assertEqual([h.key for h in found], ["lines-lost"])
        self.assertIn("3 lines were", found[0].text)
        self.assertEqual(reader.read(lm.MonitorState(), None), [])      # another state: starts again
        self.assertEqual(reader.seq, 0)


class RecordConditionTests(unittest.TestCase):
    def test_a_record_that_cannot_be_used_is_an_alarm(self):
        # Missing raises nothing (not built) and ends nothing: a record that is gone is no evidence.
        for state, wanted in ((lrec.FRESH, la.FALSE), (lrec.MISSING, la.UNKNOWN), (lrec.STALE, la.TRUE),
                              (lrec.DAMAGED, la.TRUE)):
            found = la.record_condition("stop-record", "Stop buttons", lrec.Record(state, {}, "last record 20 s ago"))
            self.assertEqual(found.state, wanted, state)
        self.assertEqual(found.text, "Stop buttons not known: last record 20 s ago")


class LogHappeningTests(TempCase):
    LAP = ("{} layout=oval operators=Pat+Sam checklist=typed mute=N result={} csb1_restart_on_open=no")
    DRIVE = ("{} mode={} operators=Pat loco=645 cap=60 top_step=20 duration_s=30 result={} power_off_confirmed=no "
             "exception=D-317")

    def stamp(self, days=1.0):
        return kt.iso_utc(dt.datetime.fromtimestamp(self.clock.wall - days * DAY, kt.UTC))

    def put(self, laps=(), drives=()):
        (self.dir / "supervised_laps.log").write_text("\n".join(laps) + "\n", encoding="utf-8")
        (self.dir / "supervised_drives.log").write_text("\n".join(drives) + "\n", encoding="utf-8")

    def read(self):
        return la.log_happenings(self.dir, lambda: self.clock.wall)

    def test_missing_files(self):
        self.assertEqual(self.read(), [])
        self.assertEqual(la.log_happenings(None), [])

    def test_only_unconfirmed_stops_and_takeovers(self):
        guardian = f"{self.stamp(1)} mode=guardian loco=645 result=it sent the stop sequence power_off_confirmed=no"
        self.put([self.LAP.format(self.stamp(5), "completed"), self.LAP.format(self.stamp(4), "stop not confirmed"),
                  self.LAP.format(self.stamp(3), "cancelled: power-on not confirmed"), "damaged"],
                 [self.DRIVE.format(self.stamp(2), "live", "ended by q; stop not confirmed"),
                  self.DRIVE.format(self.stamp(2), "simulate", "stop not confirmed"),
                  self.DRIVE.format(self.stamp(2), "live", "backstop not confirmed"), guardian, "", "x mode=live"])
        found = self.read()
        self.assertEqual([h.key for h in found], ["stop-not-confirmed", "stop-not-confirmed", "guardian"])
        self.assertIn("loco 645", found[1].text)
        self.assertIn("NOT confirmed", found[2].text)
        self.assertNotIn("Pat", repr(found))

    def test_old_and_future_lines(self):
        self.put([self.LAP.format(self.stamp(d), "stop not confirmed") for d in (91, 89, -1)])
        self.assertEqual(len(self.read()), 2)

    def test_a_log_that_is_not_read_whole_is_an_alarm(self):
        self.put([self.LAP.format(self.stamp(d), "stop not confirmed") for d in (4, 3, 2)])
        with mock.patch.object(lrec, "read_tail", lambda path: (path.read_text(encoding="utf-8"), True)):
            found = self.read()
        self.assertEqual({h.key for h in found}, {"stop-not-confirmed", "log-damaged:supervised_laps.log",
                                                  "log-damaged:supervised_drives.log"})
        with mock.patch.object(lrec, "read_tail", side_effect=PermissionError()):
            found = self.read()
        self.assertEqual(len(found), 2)
        self.assertIn("The supervised lap log cannot be read (PermissionError)", found[0].text)
        book = self.book()
        for _ in range(3):
            book.update([], found)                     # the same fault every 5 s is one alarm, raised once
        self.assertEqual({a.count for a in book.alarms()}, {1})

    def test_a_damaged_byte_does_not_hide_a_stop(self):
        text = self.LAP.format(self.stamp(), "stop not confirmed").encode() + b"\n\xff\xfe\x00 damaged\n"
        (self.dir / "supervised_laps.log").write_bytes(text)
        (self.dir / "supervised_drives.log").write_bytes(
            b"\xff\n" + self.DRIVE.format("no-time", "live", "stop not confirmed").encode())
        self.assertEqual([h.at is None for h in self.read()], [True, False])

    def test_two_stops_read_at_once_stay_acknowledged_after_a_restart(self):
        self.put([self.LAP.format(self.stamp(d), "stop not confirmed") for d in (3, 2)])
        book = self.book()
        book.update([], self.read())
        ack(book, ["stop-not-confirmed"], "Pat", "", allowed)
        book = self.book()
        book.update([], self.read())
        self.assertEqual(book.alarms(), [])

    def test_raised_once_also_after_a_restart(self):
        self.put([self.LAP.format(self.stamp(d), "stop not confirmed") for d in (3, 2.9999, 2)])
        for _ in range(3):
            book = self.book()
            book.update([], self.read())
            book.update([], self.read())
            self.assertEqual([(a.state, a.count) for a in book.alarms()], [(la.HAPPENED, 3)])
        self.assertTrue(ack(book, ["stop-not-confirmed"], "Pat", "", allowed)[0])
        for years in (0, 1, -1, 0):                    # the wall clock is wrong and comes back
            self.clock.wall = WALL + years * YEAR
            book = self.book()
            book.update([], self.read())
            self.assertEqual(book.alarms(), [])
        self.assertEqual(book.history()[0].count, 3)


# -- the book ------------------------------------------------------------------------------------

class BookTests(TempCase):
    KEY = "csb1-blind"

    def only(self, book):
        self.assertEqual(len(book.alarms()), 1)
        return book.alarms()[0]

    def test_raise_clear_and_raise_again_is_one_row(self):
        book = self.book()
        book.update(one(self.KEY, la.FALSE))
        self.assertEqual(book.alarms(), [])
        book.update(one(self.KEY, la.TRUE))
        self.clock.wall += 5
        book.update(one(self.KEY, la.TRUE, "still so"))
        alarm = self.only(book)
        self.assertEqual((alarm.state, alarm.count, alarm.text, alarm.first_at, alarm.last_at, alarm.severity),
                         (la.ACTIVE, 1, "still so", WALL, WALL + 5, la.WARNING))
        self.assertEqual(ack(book, [self.KEY], "Pat", "seen it", allowed), (True, la.ACK_DONE))
        self.assertTrue(self.only(book).acked)
        self.assertEqual(self.only(book).state, la.ACTIVE)      # acknowledged is not cleared
        book.update(one(self.KEY, la.FALSE))
        self.assertEqual(book.alarms(), [])
        self.assertEqual(book.history()[0].state, la.CLEARED)
        book.update(one(self.KEY, la.TRUE))
        alarm = self.only(book)
        self.assertEqual((alarm.count, alarm.acked, alarm.ack_note, alarm.ack_at), (2, False, "", None))
        self.assertEqual([r["ev"] for r in self.records()], ["raised", "ack", "cleared", "raised"])
        self.assertEqual(set(self.records()[0]),
                         {"v", "at", "ev", "key", "ident", "sev", "text", "source", "raw", "by", "note"})

    def test_unknown_never_raises_or_clears(self):
        book = self.book()
        for state in (la.UNKNOWN, "", None, "OK"):
            book.update(one(self.KEY, state))
            self.assertEqual(book.history(), [])
        book.update(one(self.KEY, la.TRUE))
        for now in (one(self.KEY, la.UNKNOWN), one(self.KEY, "clear"), []):
            book.update(now)
            self.assertEqual(la.state_text(self.only(book)), "ACTIVE, not known now")
        book.update(one(self.KEY, la.TRUE))
        self.assertEqual((self.only(book).unsure, self.only(book).count), (False, 1))

    def test_a_cleared_alarm_stays_until_acknowledged(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE))
        book.update(one(self.KEY, la.FALSE))
        self.assertEqual(self.only(book).state, la.CLEARED)
        ack(book, [self.KEY], "Pat", "", allowed)
        self.assertEqual(book.alarms(), [])

    # an acknowledged alarm that gets worse
    def test_something_new_ends_the_acknowledgement(self):
        def blocks(*names):
            found = la.conditions(seen(report=report([(b, oc.UNKNOWN) for b in names])), NOW, STARTED)
            return [c for c in found if c.key == "occupancy-unknown"]

        book = self.book()
        book.update(blocks("B5"))
        ack(book, ["occupancy-unknown"], "Pat", "", allowed)
        book.update(blocks("B5"))
        self.assertTrue(self.only(book).acked)
        self.clock.wall += 60
        book.update(blocks("B5", "B6"))
        alarm = self.only(book)
        self.assertEqual((alarm.acked, alarm.count, alarm.raised_at), (False, 2, WALL))   # it went on all the time
        self.assertEqual(la.header(book.alarms(), False), ("⚠ 1 ALARM", "warn"))
        self.assertEqual([r["ev"] for r in self.records()], ["raised", "ack", "raised"])
        ack(book, ["occupancy-unknown"], "Pat", "", allowed)
        book.update(blocks("B6"))
        self.assertTrue(self.only(book).acked)                                            # less is no news
        for names, acked in ((("B5", "B6"), True), (("B5", "B6", "B1"), False)):          # also after a restart
            book = self.book()
            book.update(blocks(*names))
            self.assertEqual(self.only(book).acked, acked, names)

    def test_what_was_acknowledged_comes_back_after_a_restart(self):
        def cond(*raw):
            return [la.Condition("occupancy-other", la.TRUE, "; ".join(raw), "s", raw)]

        book = self.book()
        book.update(cond("a"))
        book.update(cond("a", "b"))                    # worse before anybody acknowledged it
        ack(book, ["occupancy-other"], "Pat", "", allowed)
        book = self.book()
        book.update(cond("a", "b"))
        self.assertTrue(self.only(book).acked)
        book.update(cond("a", "b", "Train 6313 lost in B3"))
        self.assertFalse(self.only(book).acked)

    def test_a_running_time_or_current_is_no_news(self):
        book = self.book()
        silent, short = "mega-silent", "track-overload:A"
        book.update(one(silent, la.TRUE, "silent for 6 s") + one(short, la.TRUE, "Track A: OVERLOAD"))
        ack(book, [silent, short], "Pat", "", allowed)
        book.update(one(silent, la.TRUE, "silent for 7 s")
                    + [la.Condition(short, la.TRUE, "Track A: OVERLOAD", "s", ("another line",))])
        self.assertTrue(all(a.acked for a in book.alarms()))

    def test_more_entries_than_are_kept(self):
        def cond(n):
            return [la.Condition("occupancy-unknown", la.TRUE, "t", "s", tuple(f"B{i}" for i in range(n)))]

        book = self.book()
        book.update(cond(100))
        self.assertEqual((len(self.only(book).raw), self.only(book).raw[-1]), (la.MAX_PARTS, "and 37 more"))
        ack(book, ["occupancy-unknown"], "Pat", "", allowed)
        book.update(cond(100))
        self.assertTrue(self.only(book).acked)
        book.update(cond(101))
        self.assertFalse(self.only(book).acked)

    def test_what_came_after_the_list_was_shown_is_not_acknowledged(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE), [happening(1, "stop-not-confirmed")])
        shown = la.to_acknowledge(book.alarms(), ["stop-not-confirmed"])                  # the question opens
        book.update(one(self.KEY, la.TRUE), [happening(2, "stop-not-confirmed")])         # another train
        self.assertEqual(book.acknowledge(shown, "Pat", "", allowed), (False, la.ACK_CHANGED))
        self.assertFalse(any(a.acked for a in book.alarms()))
        done, message = book.acknowledge({**shown, self.KEY: 1}, "Pat", "", allowed)
        self.assertEqual((done, message), (True, f"{la.ACK_DONE} 1 not acknowledged: raised again. Look first."))
        self.assertEqual({a.key: a.acked for a in book.alarms()}, {self.KEY: True, "stop-not-confirmed": False})
        shown = la.to_acknowledge(book.alarms(), ())
        self.assertEqual(list(shown), ["stop-not-confirmed"])
        self.assertTrue(book.acknowledge(shown, "Pat", "", allowed)[0])

    def test_worse_while_the_question_is_open(self):
        book = self.book()
        book.update([la.Condition("occupancy-halt", la.TRUE, "a", "s", ("a",))])
        shown = la.to_acknowledge(book.alarms(), ())
        book.update([la.Condition("occupancy-halt", la.TRUE, "a b", "s", ("a", "b"))])
        self.assertEqual(book.acknowledge(shown, "Pat", "", allowed), (False, la.ACK_CHANGED))

    def test_the_start_of_this_occurrence(self):
        book = self.book()
        book.update(one("track-overload:A", la.TRUE), [happening(1, "guardian")])
        book.update(one("track-overload:A", la.FALSE))
        ack(book, ["track-overload:A", "guardian"], "Pat", "", allowed)
        self.clock.wall, self.clock.mono = WALL + 50 * DAY, NOW + 50 * DAY
        book.update(one("track-overload:A", la.TRUE), [happening(2, "guardian", self.clock.wall)])
        for book in (book, self.book()):                                                  # also from the log
            for alarm in book.alarms():
                self.assertEqual((alarm.first_at, alarm.raised_at), (WALL, WALL + 50 * DAY), alarm.key)
                self.assertIn("This time since:", "\n".join(t for t, _ in la.detail(alarm)))

    def test_the_same_key_twice(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE) + one(self.KEY, la.FALSE))
        self.assertFalse(self.only(book).unsure)
        book.update(one(self.KEY, la.FALSE) + one(self.KEY, la.UNKNOWN))
        self.assertTrue(self.only(book).unsure)

    def test_happenings(self):
        book = self.book()
        book.update([], [happening(1), happening(1), happening(2)])
        alarm = self.only(book)
        self.assertEqual((alarm.state, alarm.count, alarm.raw, alarm.text),
                         (la.HAPPENED, 2, ("raw 1", "raw 2"), "text 2"))
        self.assertEqual(len(self.records()), 1)                # logged at most once in 60 s
        self.clock.mono += 60
        book.update([], [happening(3)])
        self.assertEqual([r["ident"] for r in self.records()], ["ident 1", "ident 3"])
        self.assertEqual(self.records()[1]["raw"], ["raw 3"])
        ack(book, ["csb1-refused"], "Pat", "", allowed)
        book.update([], [happening(4)])                         # after an acknowledgement: logged at once
        self.assertFalse(self.only(self.book()).acked)

    def test_a_happening_with_no_time_is_dated_when_seen(self):
        book = self.book()
        book.update([], [happening(1, at=None)])
        self.assertEqual(self.only(book).first_at, WALL)

    def test_order(self):
        book = self.book()
        book.update(one("mega-silent", la.TRUE) + one("track-overload:A", la.TRUE) + one(self.KEY, la.TRUE),
                    [happening(1, "mega-byte"), happening(2, "guardian")])
        ack(book, [self.KEY], "Pat", "", allowed)
        self.assertEqual([a.key for a in book.alarms()],
                         ["track-overload:A", "guardian", "mega-silent", self.KEY, "mega-byte"])

    def test_the_window_gets_copies(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE))
        book.alarms()[0].state = la.CLEARED
        self.assertEqual(self.only(book).state, la.ACTIVE)

    # acknowledge
    def test_acknowledge_refused_or_nothing_to_do(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE))
        before = self.log.read_bytes()
        remote = "KITT LINK runs in a remote session: view only."
        self.assertEqual(ack(book, [self.KEY], "Pat", "", lambda what: remote), (False, remote))
        self.assertEqual(ack(book, ["no-such"], "Pat", "", allowed), (False, la.ACK_NOTHING))
        self.assertEqual(ack(book, [], "Pat", "", allowed), (False, la.ACK_NOTHING))
        self.assertFalse(self.only(book).acked)
        self.assertEqual(self.log.read_bytes(), before)
        self.assertTrue(ack(book, [self.KEY, "no-such"], "", "", allowed)[0])
        self.assertEqual(self.only(book).ack_by, "not known")
        self.assertEqual(ack(book, [self.KEY], "Sam", "", allowed), (False, la.ACK_NOTHING))

    def test_demo_and_replay_write_nothing(self):
        book = la.AlarmBook(None)
        book.update(one(self.KEY, la.TRUE), [happening(1)])
        self.assertEqual(len(book.alarms()), 2)
        self.assertEqual(ack(book, [self.KEY], "Pat", "", allowed), (False, la.ACK_DEMO))
        self.assertEqual((list(self.dir.iterdir()), book.problem), ([], ""))

    # a restart
    def test_restart(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE) + one("mega-silent", la.TRUE), [happening(1)])
        book.update(one(self.KEY, la.TRUE) + one("mega-silent", la.FALSE))
        ack(book, [self.KEY], "Pat", "a note", allowed)
        book = self.book()
        rows = {a.key: a for a in book.alarms()}
        self.assertEqual({k: (a.state, a.unsure, a.ack_by, a.ack_note) for k, a in rows.items()},
                         {self.KEY: (la.ACTIVE, True, "Pat", "a note"), "mega-silent": (la.CLEARED, False, "", ""),
                          "csb1-refused": (la.HAPPENED, False, "", "")})
        book.update([], [happening(1)])
        self.assertEqual({a.key: a.count for a in book.alarms()}["csb1-refused"], 1)    # a known ident
        book.update(one(self.KEY, la.TRUE))
        row = [a for a in book.alarms() if a.key == self.KEY][0]
        self.assertEqual((row.unsure, row.count, row.acked), (False, 1, True))          # the same alarm goes on

    def test_wall_clock_steps(self):
        for years in (1, -1):
            book = self.book()
            book.update(one(self.KEY, la.TRUE), [happening(years)])
            self.clock.wall = WALL + years * YEAR
            book.update(one(self.KEY, la.TRUE))
            self.assertEqual({a.state for a in book.alarms()}, {la.ACTIVE, la.HAPPENED})
            for alarm in book.alarms():
                self.assertTrue(la.detail(alarm))
            lines = len(self.records())
            self.assertEqual(len(self.book().alarms()), 2)
            self.assertEqual(len(self.records()), lines)                                # nothing trimmed
            self.clock.wall = WALL

    # trimming
    def test_trim(self):
        self.write(self.line("raised", "mega-silent", 200), self.line("ack", "mega-silent", 199),
                   self.line("cleared", "mega-silent", 198),                            # done with: goes
                   self.line("raised", self.KEY, 150),                                  # still listed: stays
                   self.line("happened", "guardian", 100, ident="i"), self.line("ack", "guardian", 80),  # straddles
                   "{damaged", '{"v":2,"at":"2020-01-01T00:00:00Z","ev":"new"}',        # not readable: stay
                   self.line("raised", "link-log", -30), self.line("cleared", "link-log", 1),
                   self.line("ack", "link-log", 1))
        book = self.book()
        text = self.log.read_text(encoding="utf-8")
        self.assertNotIn("mega-silent", text)
        self.assertEqual(len(text.splitlines()), 8)
        self.assertEqual([a.key for a in book.alarms()], [self.KEY])
        self.assertIn("2 lines", book.problem)
        again = self.book()
        self.assertEqual([a.key for a in again.alarms()], [self.KEY])     # nothing comes back after a trim
        self.assertEqual(self.log.read_text(encoding="utf-8"), text)

    def test_no_trim_when_the_clock_looks_wrong(self):
        self.write(self.line("raised", self.KEY, 200), self.line("cleared", self.KEY, 120),
                   self.line("ack", self.KEY, 91))
        before = self.log.read_bytes()
        self.assertEqual(self.book().alarms(), [])
        self.assertEqual(self.log.read_bytes(), before)

    # damage
    def test_damaged_lines(self):
        self.write("", "null", "[]", "42", '"text"', "{}", "[" * 100000, '{"v":1}',
                   '{"v":true,"ev":"raised","key":"a"}',
                   '{"v":1,"ev":"raised","key":""}', '{"v":1,"ev":"raised","key":7}', '{"v":1,"ev":"other","key":"a"}',
                   '{"v":1,"at":"2026-12-25T05:48:12Z","ev":[],"key":"x"}', '{"v":1,"ev":{},"key":"x"}',
                   '{"v":1,"ev":"ack","key":"never-raised"}', '{"v":1,"ev":"raised","key":"csb1-blind"}',
                   '{"v":1,"ev":"happened","key":"future-kind","at":5,"sev":[],"text":{},"raw":7,"ident":3,"by":null}',
                   '{"v":1,"ev":"happened","key":"rfid-error","at":"9999-12-31T23:59:59-20:00","raw":[1,null]}')
        book = self.book()
        self.assertEqual({a.key: a.state for a in book.alarms()},
                         {"csb1-blind": la.ACTIVE, "future-kind": la.HAPPENED, "rfid-error": la.HAPPENED})
        self.assertIn("13 lines", book.problem)
        for alarm in book.alarms():
            self.assertTrue(la.detail(alarm) and la.cells(alarm))
        book.update(one("csb1-blind", la.TRUE))

    def test_not_text_at_all(self):
        self.log.write_bytes(bytes(range(256)) * 20)
        book = self.book()
        self.assertEqual(book.alarms(), [])
        self.assertTrue(book.problem)
        book.update(one(self.KEY, la.TRUE))
        self.assertEqual({a.key for a in self.book().alarms()}, {self.KEY, "log-damaged:alarms"})

    def test_a_half_written_last_line_spoils_no_new_line(self):
        self.log.write_text(self.line("raised", "mega-silent", 1) + '\n{"v":1,"at":"20', encoding="utf-8")
        self.book().update(one(self.KEY, la.TRUE))
        self.assertEqual({a.key for a in self.book().alarms()}, {"mega-silent", self.KEY, "log-damaged:alarms"})

    def test_awkward_text(self):
        book = self.book()
        text = "é\u2028 \x00\ud800 <b>& " + "long name " * 500
        book.update([la.Condition("stop:" + "x" * 5000, la.TRUE, text, text, (text,) * 50)],
                    [la.Happening("guardian", text, text, text, float("nan"), (text,))])
        self.assertEqual(ack(book, [a.key for a in book.alarms()], text, text, allowed)[0], True)
        self.assertEqual(book.problem, "")
        again = self.book()
        self.assertEqual({a.key for a in again.history()}, {a.key for a in book.history()})
        self.assertEqual(again.problem, "")
        for alarm in again.history():
            self.assertLessEqual(len(alarm.text), la.MAX_TEXT)
            self.assertLessEqual(len(alarm.raw), la.MAX_PARTS)

    # a log that cannot be written
    # what the count along the top says when the log is not known
    def test_a_damaged_log_is_an_alarm_until_acknowledged(self):
        self.write(self.line("raised", "csb1-restart", 0)[:60])
        for _ in range(2):
            book = self.book()
            book.update([])
            self.assertEqual(la.header(book.alarms(), False), ("⚠ 1 ALARM", "warn"))
            self.assertIn("1 line of the alarm log cannot be read", self.only(book).text)
            self.assertEqual(self.only(book).count, 1)
        ack(book, ["log-damaged:alarms"], "Pat", "", allowed)
        book = self.book()
        book.update([])
        self.assertEqual(book.alarms(), [])                               # the same damage is not raised again
        self.assertTrue(book.problem)
        with self.log.open("a", encoding="utf-8") as fh:
            fh.write("{more damage\n")
        book = self.book()
        book.update([])
        self.assertIn("2 lines", self.only(book).text)

    def test_an_unreadable_log_is_an_alarm(self):
        for error in (PermissionError(), MemoryError()):
            with mock.patch.object(lrec, "read_tail", side_effect=error):
                book = self.book()
            book.update([])
            self.assertIn(f"cannot be read ({type(error).__name__})", self.only(book).text)

    def test_a_long_log_is_cut_and_says_so(self):
        self.write(self.line("happened", "guardian", 2, ident="old"), self.line("raised", self.KEY, 1))
        before = self.log.read_bytes()
        with mock.patch.object(lrec.read_tail, "__defaults__", (len(before) - 10,)):
            book = self.book()
        self.assertEqual([a.key for a in book.alarms()], [self.KEY])
        self.assertEqual(self.log.read_bytes(), before)                   # the part that was not read stays
        book.update([])
        self.assertIn("log-damaged:alarms", {a.key for a in book.alarms()})
        self.assertIn("over 4 MB", book.problem)

    def test_an_alarm_that_comes_and_goes_does_not_fill_the_log(self):
        book = self.book()
        for i in range(600):
            book.update(one(self.KEY, la.FALSE if i % 2 else la.TRUE))
            self.clock.mono += 1
            self.clock.wall += 1
        self.assertLessEqual(len(self.records()), 22)
        self.assertEqual(self.only(book).count, 300)
        self.clock.mono += la.REPEAT_LOG_S
        book.update([])
        self.assertEqual(self.records()[-1]["ev"], "cleared")             # what it came to is logged
        self.assertEqual(self.only(self.book()).state, la.CLEARED)

    def test_an_acknowledgement_never_hides_a_later_raise_after_a_restart(self):
        book = self.book()
        for state in (la.TRUE, la.FALSE, la.TRUE, la.FALSE):
            book.update(one(self.KEY, state))
        ack(book, [self.KEY], "Pat", "", allowed)
        self.assertEqual(self.book().alarms(), [])                        # what came before it, it covers
        book = self.open
        book.update(one(self.KEY, la.TRUE))                               # at once, although a line was just logged
        lines = self.log.read_bytes()
        book.update(one(self.KEY, la.FALSE))
        self.log.write_bytes(lines)                                       # the power was lost here
        self.assertFalse(self.only(self.book()).acked)

    # one KITT LINK keeps the log
    def test_a_second_window_writes_nothing(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE))
        with self.log.open("a", encoding="utf-8") as fh:
            for line in (self.line("happened", "mega-byte", 200, ident="i"), self.line("ack", "mega-byte", 199),
                         self.line("raised", self.KEY, 0)):
                fh.write(line + "\n")
        before = self.log.read_bytes()
        second = self.other_book()
        second.update(one(self.KEY, la.TRUE), [happening(1)])
        self.assertEqual(self.log.read_bytes(), before)                   # not trimmed and not added to
        self.assertEqual({a.key for a in second.alarms()}, {self.KEY, "csb1-refused", "alarm-log"})
        self.assertEqual(second.problem, la.KEPT_ELSEWHERE)
        self.assertEqual(ack(second, [self.KEY], "Pat", "", allowed), (False, la.ACK_ELSEWHERE))
        self.assertEqual(self.log.read_bytes(), before)
        self.assertTrue(ack(book, [self.KEY], "Pat", "", allowed)[0])     # the first goes on
        book.close()
        third = self.book()                                               # and then another may keep it
        self.assertEqual(third.problem, "")

    def test_failed_write_and_recovery(self):
        book = self.book()
        with mock.patch.object(la.ku, "append_jsonl_all", side_effect=OSError(28, "No space left on device")):
            book.update(one(self.KEY, la.TRUE))
            self.assertEqual({a.key for a in book.alarms()}, {self.KEY, "alarm-log"})
            self.assertIn("No space left", book.problem)
            self.assertEqual(ack(book, [self.KEY], "Pat", "", allowed), (False, la.ACK_NO_LOG))
            book.update([])
            self.assertFalse(any(a.acked for a in book.alarms()))
            self.assertFalse({a.key: a for a in book.alarms()}["alarm-log"].unsure)
        self.assertFalse(self.log.exists())
        book.update(one(self.KEY, la.TRUE))
        self.assertEqual({a.key: a.state for a in book.alarms()}, {self.KEY: la.ACTIVE, "alarm-log": la.CLEARED})
        self.assertEqual(book.problem, "")
        self.assertEqual([(r["ev"], r["key"]) for r in self.records()],
                         [("raised", self.KEY), ("raised", "alarm-log"), ("cleared", "alarm-log")])
        self.assertTrue(ack(book, [self.KEY], "Pat", "", allowed)[0])

    def test_a_failed_acknowledge_raises_the_log_alarm(self):
        book = self.book()
        book.update(one(self.KEY, la.TRUE))
        with mock.patch.object(la.ku, "append_jsonl_all", side_effect=OSError("no")):
            self.assertEqual(ack(book, [self.KEY], "Pat", "", allowed), (False, la.ACK_NO_LOG))
        self.assertEqual({a.key for a in book.alarms()}, {self.KEY, "alarm-log"})

    def test_the_log_is_a_folder(self):
        self.log.mkdir()
        book = self.book()
        book.update(one(self.KEY, la.TRUE))
        self.assertIn("alarm-log", {a.key for a in book.alarms()})
        self.assertIn("cannot be read", book.problem)

    def test_waiting_lines_are_limited(self):
        book = self.book()
        with mock.patch.object(la, "MAX_WAITING", 10), \
                mock.patch.object(la.ku, "append_jsonl_all", side_effect=OSError("no")):
            for i in range(40):
                book.update(one(self.KEY, la.TRUE if i % 2 else la.FALSE))
                self.clock.mono += la.REPEAT_LOG_S
            self.assertEqual(len(book._waiting), 10)

    def test_a_trim_that_fails(self):
        self.write(self.line("happened", "guardian", 200, ident="i"), self.line("ack", "guardian", 199),
                   self.line("raised", self.KEY, 1))
        with mock.patch.object(la.ku, "atomic_write_text", side_effect=OSError("no")):
            book = self.book()
        self.assertTrue(book.problem)
        self.assertEqual(len(self.records()), 3)
        book.update([])
        self.assertIn("alarm-log", {a.key for a in book.alarms()})


# -- what the window shows -----------------------------------------------------------------------

class TextTests(TempCase):
    def alarm(self, key="csb1-blind", state=la.ACTIVE, **more):
        return la.Alarm(key, la.kind_of(key).severity, state, "text", "source", WALL, WALL, **more)

    def test_header(self):
        critical, warning, info = (self.alarm(k) for k in ("guardian", "csb1-blind", "mega-byte"))
        acked = self.alarm(ack_by="Pat")
        gone = self.alarm(state=la.CLEARED, ack_by="Pat")
        for alarms, checking, wanted in (
                ([], False, ("no alarms seen", "dim")), ([], True, ("alarms: checking", "dim")),
                ([info], False, ("no alarms seen", "dim")), ([gone], False, ("no alarms seen", "dim")),
                ([warning], True, ("⚠ 1 ALARM", "warn")), ([warning, critical, info], False, ("⚠ 2 ALARMS", "alert")),
                ([warning, acked], False, ("⚠ 1 ALARM", "warn")),
                ([acked, gone], True, ("1 active, acknowledged", "warn")),
                ([critical] * 24, False, ("⚠ 24 ALARMS", "alert"))):
            self.assertEqual(la.header(alarms, checking), wanted)

    def test_detail(self):
        text = "\n".join(t for t, _ in la.detail(self.alarm("track-overload:A", unsure=True, raw=("<x>",), count=2)))
        for part in ("Track overload (short) · CRITICAL · ACTIVE, not known now", "What to do: Cut track power",
                     "Clears on:", "Seen: <x>", "Acknowledged: not yet", "Raised 2 times", "UTC-7"):
            self.assertIn(part, text)
        text = "\n".join(t for t, _ in la.detail(self.alarm(ack_by="Pat", ack_note="ok", ack_at=None)))
        self.assertIn("Acknowledged by Pat, time not known. Note: ok", text)
        for at in (None, float("nan"), float("inf"), 1e30, -1e30, 253402300799.0):
            self.assertIsInstance(la.time_text(at), str)

    def test_table(self):
        alarms = la.demo_alarms()
        self.assertEqual(len(la.shown(alarms, alarms, True, la.SEVERITIES)), 6)
        self.assertEqual({a.severity for a in la.shown(alarms, [], False, [la.CRITICAL])}, {la.CRITICAL})
        self.assertEqual(la.shown([], alarms, False, la.SEVERITIES), [])
        self.assertNotIn("mega-silent", la.to_acknowledge(alarms, []))       # acknowledged already
        self.assertEqual(la.to_acknowledge(alarms, ["mega-silent", "csb1-blind"]), {"csb1-blind": 1})
        self.assertEqual([len(la.cells(a)[0]) for a in alarms], [7] * 6)

    def test_the_table_shows_short_times_in_utc(self):
        at = dt.datetime(2026, 12, 25, 5, 48, 12, tzinfo=dt.timezone.utc)
        self.assertEqual(la.table_time(at.timestamp(), at), "05:48:12Z")
        self.assertEqual(la.table_time(at.timestamp(), at + dt.timedelta(hours=20)), "2026-12-25 05:48Z")
        for bad in (None, float("nan"), 1e300):
            self.assertEqual(la.table_time(bad, at), "time not known")

    def test_demo(self):
        alarms = la.demo_alarms()
        self.assertEqual({a.state for a in alarms}, {la.ACTIVE, la.CLEARED, la.HAPPENED})
        for alarm in alarms:
            self.assertTrue(alarm.text.startswith("DEMO DATA, NOT REAL · "))
            self.assertTrue(la.detail(alarm)[0][0].startswith("DEMO DATA, NOT REAL · "))
            self.assertIn(alarm.key.split(":")[0], la.KINDS)

    def test_no_role_is_green_and_no_text_claims_safety(self):
        texts = [f"{k.title} {k.todo} {k.clears}" for k in la.KINDS.values()] + [la.SOURCE_NOT_BUILT[0]]
        for alarm in la.demo_alarms():
            texts += [t for t, _ in la.detail(alarm)]
            self.assertNotIn("good", [role for _, role in la.detail(alarm)] + [la.cells(alarm)[1]])
        for text in texts:
            self.assertNotRegex(text, r"\bOK\b|\bsafe\b|!|—|\bcolor|\bcenter")

    def test_the_documents_exist(self):
        for kind in la.KINDS.values():
            path, _, section = kind.doc.partition(", ")
            text = (REPO / path).read_text(encoding="utf-8")
            headings = [line.lstrip("#").strip() for line in text.splitlines() if line.startswith("#")]
            self.assertTrue(not section or any(h.startswith(section) for h in headings), kind.doc)

    def test_a_whole_run_of_the_demo_traffic(self):
        state, reader, book = lm.MonitorState(), la.EventReader(), self.book()
        for i, (_, link, direction, line, note) in enumerate(lm.DEMO_SCRIPT):
            feed(state, link, direction, line, note, mono=NOW + i / 10)
            book.update(la.conditions(seen(state), NOW + i / 10, STARTED), reader.read(state, False))
        self.assertIn("rfid-error", {a.key for a in book.alarms()})
        self.assertEqual(book.problem, "")


class StaticTests(unittest.TestCase):
    def test_the_modules_send_nothing_and_open_only_the_log(self):
        for name in ("link_alarms.py", "link_alarms_gui.py"):
            tree = ast.parse((REPO / "services" / "pi_services" / name).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    names = [a.name for a in node.names] + [getattr(node, "module", None) or ""]
                    for bad in ("socket", "subprocess", "fcntl", "termios", "serial", "link_tap", "signal", "urllib"):
                        self.assertNotIn(bad, names, name)
                if isinstance(node, ast.Call) and ast.unparse(node.func).split(".")[-1] == "open":
                    self.assertEqual((name, ast.unparse(node.args[0])), ("link_alarms.py", "self._path"))
        self.assertNotIn("os", vars(la))


if __name__ == "__main__":
    unittest.main()
