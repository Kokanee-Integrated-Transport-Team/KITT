"""Tests for KITT LINK's stop panel (link_stops.py). Files only, in a temporary folder; no GTK, no hardware."""

import datetime as dt
import json
import pathlib
import re
import tempfile
import unittest
from dataclasses import dataclass, replace
from typing import Optional, Tuple
from unittest import mock

from services.pi_services import link_records as lrec
from services.pi_services import link_stops as ls

WALL = dt.datetime(2026, 12, 25, 12, 0, tzinfo=dt.timezone.utc)
SINCE = "2026-12-25T08:00:00Z"
BOOT = "boot-1"
SECRET = "pat.doe@example.com"


@dataclass(frozen=True)
class FakeAlarm:
    """The fields of link_alarms.Alarm that the panel reads."""
    key: str
    state: str = "active"
    raised_at: Optional[float] = 1_798_185_600.0        # 2026-12-25 08:00:00 UTC
    unsure: bool = False
    ack_by: str = ""
    ack_at: Optional[float] = None
    raw: Tuple[str, ...] = ()

    @property
    def listed(self) -> bool:
        return self.state == "active" or self.ack_at is None


def stop(stop_id="s-1", reason="hand-beam", place="Wall lift", since=SINCE, **more) -> dict:
    return {"id": stop_id, "reason": reason, "place": place, "since": since, **more}


def call(way="message", to="operator on duty", at=SINCE, result="sent", stop_id="s-1") -> dict:
    return {"stop": stop_id, "way": way, "to": to, "at": at, "result": result}


def record(*stops, calls=(), state=lrec.FRESH, why="", **more) -> lrec.Record:
    return lrec.Record(state, {"version": 1, "stops": list(stops), "calls": list(calls), **more}, why)


MISSING = lrec.Record(lrec.MISSING, {}, "source not built")
STALE_WHY = "last record 60 s ago"


def look(alarms=(), rec=MISSING, running=False, acks=None) -> ls.StopView:
    return ls.view(alarms, rec, running, acks or {}, WALL)


def text(view: ls.StopView) -> str:
    return "\n".join(t for t, _ in ls.lines(view, WALL))


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.data = pathlib.Path(tmp.name)

    def write(self, *stops, mono=100.0, boot=BOOT, **more) -> None:
        body = {"version": 1, "mono": mono, "boot": boot, "at": SINCE, "writer": "test", "test": False,
                "stops": list(stops), "calls": [], **more}
        (self.data / ls.STATUS_FILE).write_text(json.dumps(body), encoding="utf-8")

    def read(self, now=101.0, boot=BOOT) -> lrec.Record:
        return ls.read_status(self.data, now, boot)


class ReasonTests(unittest.TestCase):
    def test_every_code_of_the_specification(self) -> None:
        self.assertEqual({code: r.call for code, r in ls.REASONS.items()}, {
            "short": "now", "halt": "now", "not-confirmed": "now", "button": "now", "master": "now",
            "hand-beam": "2 min", "fault": "now", "can-missing": "now", "path": "now", "overdue": "now",
            "computer": "now", "hatch-half": "2 min", "hatch-reset": "message", "hatch-shut": "screen",
            "not-taken": "message", "fridge-empty": "message", "other": "now"})
        self.assertEqual(ls.REASONS["path"].first, ls.REASONS["fault"].first)
        self.assertEqual(ls.REASONS["other"].first, ls.REASONS["fault"].first)

    def test_what_is_seen_today(self) -> None:
        view = look([FakeAlarm("track-overload:A"), FakeAlarm("occupancy-halt"),
                     FakeAlarm("stop-not-confirmed", "happened"), FakeAlarm("guardian", "happened"),
                     FakeAlarm("pi-hot"), FakeAlarm("occupancy-unknown")])
        self.assertEqual([s.reason for s in view.stops], ["short", "halt", "not-confirmed", "not-confirmed"])
        self.assertTrue(all(s.own and s.sure for s in view.stops))
        self.assertEqual(view.stops[0].place, "Track A")
        self.assertEqual(view.stops[0].since, SINCE)


class RecordStateTests(Base):
    def test_no_file(self) -> None:
        view = look(rec=self.read())
        self.assertEqual(ls.banner(view), ("", ""))
        self.assertEqual(ls.lines(view, WALL), [
            ("No stop seen by KITT LINK. Stop buttons, hatches and lifts: source not built.", "dim")])
        self.assertEqual(ls.read_status(None, 1.0).state, lrec.MISSING)

    def test_fresh(self) -> None:
        self.write(stop())
        view = look(rec=self.read())
        self.assertTrue(view.stops[0].sure)
        self.assertEqual(ls.banner(view), (
            "STOPPED: WALL LIFT · Hand beam blocked · First step: Look at the platform, keep hands out.", "alert"))
        self.assertIn("Since 08:00 UTC (01:00 Vancouver, UTC-7)", text(view))

    def test_fresh_without_a_stop_is_not_called_safe(self) -> None:
        self.write()
        self.assertEqual(ls.lines(look(rec=self.read()), WALL), [
            ("No stop seen by KITT LINK. That does not show that the layout is safe.", "dim")])

    def test_old_record_other_boot_and_dated_ahead_are_last_known(self) -> None:
        for name, now, boot in (("old", 160.0, BOOT), ("other boot", 101.0, "boot-2"), ("ahead", 50.0, BOOT)):
            with self.subTest(name):
                self.write(stop())
                view = look(rec=self.read(now, boot))
                self.assertFalse(view.stops[0].sure)
                self.assertTrue(text(view).startswith("Stops: not known, "))
                self.assertIn("Not known now.", text(view))
                head, role = ls.banner(view)
                self.assertTrue(head.startswith("LAST KNOWN STOP: WALL LIFT"), head)
                self.assertEqual(role, "warn")
                self.write()
                empty = text(look(rec=self.read(now, boot)))
                self.assertIn("Stops: not known", empty)
                self.assertNotIn("No stop", empty)

    def test_damaged_files(self) -> None:
        head = '{"version": 1, "mono": 100.0, "boot": "boot-1", '
        for body in (b"", b"{", b"\xff\xfe\x00", b"[]", b"null", b'{"version": 2, "stops": []}',
                     b"[" * 100_000, (head + '"stops": null}').encode(), (head + '"stops": {}}').encode(),
                     (head + '"calls": []}').encode(),
                     ('{"version": 1, "mono": 1' + "0" * 400 + ', "boot": "boot-1", "stops": []}').encode()):
            with self.subTest(body[:60]):
                (self.data / ls.STATUS_FILE).write_bytes(body)
                view = look(rec=self.read())
                huge = b"0" * 400 in body              # readable, but its time is too large to use
                self.assertEqual(view.record.state, lrec.STALE if huge else lrec.DAMAGED)
                self.assertEqual(ls.banner(view), ("", ""))
                self.assertTrue(text(view).startswith("Stops: not known, "))
                self.assertNotIn("No stop", text(view))
                self.assertEqual(ls.record_conditions(view, ["stop:s-1"])[0]["state"], "unknown")

    def test_a_lost_record_does_not_hide_an_active_stop(self) -> None:
        first = ls.record_conditions(look(rec=record(stop())), [])[0]
        alarm = FakeAlarm("stop:s-1", unsure=True, raw=first["raw"])
        for rec in (MISSING, lrec.Record(lrec.DAMAGED, {}, "it cannot be read"),
                    record(state=lrec.STALE, why=STALE_WHY)):
            with self.subTest(rec.state):
                view = look([alarm], rec)
                self.assertEqual((view.stops[0].reason, view.stops[0].place, view.stops[0].sure, view.stops[0].own),
                                 ("hand-beam", "Wall lift", False, False))
                self.assertIn("Stops: not known", text(view))
                self.assertNotIn("source not built", ls.lines(view, WALL)[0][0])
                self.assertTrue(ls.banner(view)[0].startswith("LAST KNOWN STOP: WALL LIFT"))
        self.assertEqual(look([alarm], record()).stops, ())             # a fresh record: it is over
        bare = look([replace(alarm, raw=("{", "7", "null"))]).stops[0]
        self.assertEqual((bare.reason, bare.place), ("other", "Place not known"))


class EntryTests(unittest.TestCase):
    def test_unknown_code_and_missing_fields_are_still_a_stop(self) -> None:
        for entry in ({}, None, 7, "x", [], {"id": 5, "reason": ["a"], "place": 3, "since": 4},
                      stop(reason="new-thing", place=None, since="yesterday"), stop(reason=None, since=None)):
            with self.subTest(entry):
                view = look(rec=record(entry))
                self.assertEqual(view.stops[0].title, "Stopped, reason not known")
                self.assertTrue(ls.banner(view)[0].startswith("STOPPED: "))
                self.assertNotIn("new-thing", text(view))
        self.assertIn("Since: not known", text(look(rec=record(stop(since="2026-12-25T08:00:00")))))   # no zone

    def test_times_at_the_ends_of_the_calendar(self) -> None:
        for since in ("0001-01-01T00:00:00Z", "0001-01-01T00:00:00+05:00", "9999-12-31T23:59:59-05:00"):
            view = look(rec=record(stop(since=since), calls=[call(at=since)]))
            self.assertIn("not known", text(view))
        for at in (float("nan"), float("inf"), 1e300, 10 ** 400, -1e300, "x", None, True):
            self.assertEqual(look([FakeAlarm("guardian", "happened", raised_at=at)]).stops[0].since, "")

    def test_long_names_and_control_signs(self) -> None:
        place = "Wall\nlift\u202e \x1b[31m\ud800" + "x" * 5000
        view = look(rec=record(stop(place=place)))
        self.assertLessEqual(len(view.stops[0].place), ls.PLACE_MAX)
        self.assertTrue(view.stops[0].place.isprintable())
        self.assertLess(len(ls.banner(view)[0]), 200)
        ls.banner(view)[0].encode("utf-8")

    def test_an_address_is_never_shown(self) -> None:
        link = "https://example.com/meet/1"
        view = look(rec=record(stop(place=SECRET), stop("s-2", place="call 604 555 0100"), stop("s-3", place=link),
                               calls=[call(way=link, to=SECRET, result="to " + SECRET), call(to="Pat Doe")]))
        shown = text(view) + ls.banner(view)[0] + str(ls.record_conditions(view, []))
        for hidden in (SECRET, SECRET.upper(), "example", "Pat Doe", "555"):
            self.assertNotIn(hidden, shown)
        self.assertEqual(view.stops[0].calls[0], ls.Call("not known", "not known", SINCE, "not known"))
        self.assertIn("Message to: not known, sent 08:00 UTC", shown)

    def test_calls(self) -> None:
        view = look(rec=record(stop(), calls=[call(), call("lamps", "room", result="failed"), None, 5, {},
                                              call(result="maybe"), call(at=None), call(stop_id="s-9")]))
        self.assertEqual(len(view.stops[0].calls), 4)
        shown = ls.lines(view, WALL)
        self.assertIn(("Message to operator on duty, sent 08:00 UTC (01:00 Vancouver, UTC-7)", "dim"), shown)
        self.assertIn(("Lamps to room, failed 08:00 UTC (01:00 Vancouver, UTC-7)", "bad"), shown)
        self.assertIn("not known whether it was sent", text(view))
        self.assertIn("sent time not known", text(view))
        self.assertIn("No call in the record.", text(look(rec=record(stop()))))
        self.assertIn("Calls: not known.", text(look(rec=lrec.Record(lrec.FRESH, {"stops": [stop()]}))))
        self.assertIn("Nobody was called by KITT: source not built.", text(look([FakeAlarm("track-overload:A")])))

    def test_test_mode(self) -> None:
        self.assertIn("TEST: calls are held.", text(look(rec=record(stop(), test=True))))
        for value in (False, "true", 1, None):
            self.assertFalse(look(rec=record(stop(), test=value)).test)
        self.assertFalse(look(rec=record(stop(), test=True, state=lrec.STALE)).test)

    def test_no_text_says_ok_or_clear(self) -> None:
        views = [look(), look(rec=record()), look([FakeAlarm("track-overload:A", "cleared")]), ls.demo_view(),
                 look([FakeAlarm("csb1-blind"), FakeAlarm("mega-silent")], running=None)]
        views += [look(rec=record(*[stop(f"s-{i}", code) for i, code in enumerate(ls.REASONS)],
                                  state=state, why=STALE_WHY)) for state in (lrec.FRESH, lrec.STALE)]
        for view in views:
            shown = (text(view) + ls.banner(view)[0]).replace("Keep hands clear", "")   # an instruction, no state
            self.assertIsNone(re.search(r"\b(clear|ok|okay|ready)\b", shown, re.IGNORECASE), shown)
            self.assertNotRegex(shown, "[!\u2014]")
            self.assertNotIn("good", {role for _, role in ls.lines(view, WALL)})


class BannerTests(unittest.TestCase):
    def test_oldest_first_and_how_many_more(self) -> None:
        rec = record(stop("new", "button", "Station 2", "2026-12-25T09:00:00Z"), stop("none", since=None),
                     stop("old", "fault", "Unloader", "2026-12-25T07:00:00Z"))
        self.assertEqual([s.id for s in look(rec=rec).stops], ["old", "new", "none"])
        head = ls.banner(look(rec=rec))[0]
        self.assertTrue(head.startswith("STOPPED: UNLOADER · Machine fault"), head)
        self.assertTrue(head.endswith(" · and 2 more"), head)

    def test_24_stops(self) -> None:
        view = look(rec=record(*[stop(f"s-{i}") for i in range(24)]))
        self.assertEqual(len(view.stops), 24)
        self.assertIn("and 23 more", ls.banner(view)[0])

    def test_no_banner_for_halt_messages_and_screen(self) -> None:
        self.assertEqual(ls.banner(look([FakeAlarm("occupancy-halt")])), ("", ""))
        for code in ("hatch-reset", "hatch-shut", "not-taken", "fridge-empty"):
            view = look(rec=record(stop(reason=code)))
            self.assertEqual(ls.banner(view), ("", ""))
            self.assertEqual(ls.record_conditions(view, []), [])
            self.assertTrue(text(view).startswith("NOTE: Wall lift"))

    def test_not_confirmed_never_says_stopped(self) -> None:
        view = look([FakeAlarm("guardian", "happened")])
        self.assertEqual(ls.banner(view), (
            "STOP NOT CONFIRMED: TRAIN · First step: Pull track power by hand and check the train.", "alert"))
        both = look([FakeAlarm("track-overload:A"), FakeAlarm("guardian", "happened", raised_at=1_798_189_200.0)])
        self.assertTrue(ls.banner(both)[0].endswith("and 1 more, STOP NOT CONFIRMED"))

    def test_unsure_and_ended_alarms_are_not_called_stopped(self) -> None:
        for alarm, words in ((FakeAlarm("track-overload:A", unsure=True), "LAST KNOWN STOP: TRACK A"),
                             (FakeAlarm("track-overload:A", "cleared"), "STOP SEEN EARLIER: TRACK A")):
            view = look([alarm])
            head, role = ls.banner(view)
            self.assertTrue(head.startswith(words), head)
            self.assertEqual(role, "warn")
            self.assertNotIn("STOPPED", text(view))
        newer = look([FakeAlarm("track-overload:A", unsure=True)],
                     record(stop(since="2026-12-25T11:00:00Z")))
        self.assertTrue(ls.banner(newer)[0].startswith("STOPPED: WALL LIFT"))

    def test_silent_during_a_run(self) -> None:
        silent = [FakeAlarm("csb1-blind")]
        self.assertEqual(ls.banner(look(silent, running=True)),
                         ("NOT KNOWN WHETHER STOPPED: command station silent during a run.", "warn"))
        self.assertEqual(ls.banner(look(silent, running=False)), ("", ""))
        self.assertIn("Not known whether a run is on.", text(look(silent, running=None)))
        self.assertIn(("Not known whether a train stopped: command station silent.", "warn"),
                      ls.lines(look(silent), WALL))
        self.assertIn("sensor board silent", ls.banner(look([FakeAlarm("mega-silent")], running=True))[0])
        self.assertEqual(look([FakeAlarm("csb1-blind", "cleared")], running=True).unknown, ())
        sure = ls.banner(look(silent, record(stop()), True))[0]
        self.assertTrue(sure.startswith("STOPPED: WALL LIFT"))
        self.assertIn("Not known whether every train stopped", sure)
        last = ls.banner(look(silent + [FakeAlarm("track-overload:A", unsure=True)], running=True))[0]
        self.assertTrue(last.startswith("NOT KNOWN WHETHER STOPPED"))
        self.assertIn("LAST KNOWN STOP: TRACK A", last)


class ConditionTests(unittest.TestCase):
    def states(self, view, active) -> dict:
        return {c["key"]: c["state"] for c in ls.record_conditions(view, active)}

    def test_true_false_unknown(self) -> None:
        active = ["stop:s-1", "stop:s-2", "track-overload:A", "stop-not-confirmed"]
        self.assertEqual(self.states(look(rec=record(stop())), active), {"stop:s-1": "true", "stop:s-2": "false"})
        for rec in (MISSING, record(stop(), state=lrec.STALE), lrec.Record(lrec.DAMAGED, {}, "x")):
            self.assertEqual(self.states(look(rec=rec), active), {"stop:s-1": "unknown", "stop:s-2": "unknown"})

    def test_an_entry_without_an_id_ends_nothing(self) -> None:
        states = self.states(look([FakeAlarm("stop:s-1")], record({"reason": "fault"})), ["stop:s-1"])
        self.assertEqual(states.pop("stop:s-1"), "unknown")
        self.assertEqual(list(states.values()), ["true"])

    def test_fields(self) -> None:
        got = ls.record_conditions(look(rec=record(stop(), stop())), [])
        self.assertEqual(len(got), 1)                                      # the same id twice: one alarm
        self.assertEqual(set(got[0]), {"key", "state", "text", "source", "raw"})
        self.assertEqual(got[0]["text"], "Wall lift: Hand beam blocked")

    def test_own_stops_give_no_condition(self) -> None:
        self.assertEqual(ls.record_conditions(look([FakeAlarm("track-overload:A")]), ["track-overload:A"]), [])


class AcknowledgeTests(Base):
    def ack(self, ids=("s-1",), refused=lambda what: "", by="Test Person", wall=lambda: 1_798_185_900.0):
        return ls.acknowledge(self.data, ids, by, refused, wall)

    def test_an_acknowledged_stop_stays(self) -> None:
        self.write(stop())
        self.assertEqual(self.ack(), (True, "Acknowledged: reminders end. Reset only at the machine."))
        view = look(rec=self.read(), acks=ls.read_acks(self.data))
        self.assertEqual(view.stops[0].acked, "by Test Person, 08:05 UTC (01:05 Vancouver, UTC-7)")
        self.assertEqual(ls.banner(view)[1], "alert")
        self.assertIn("Reset only at the machine.", text(view))
        self.assertEqual(self.states(view), ["true"])
        self.assertEqual([p.name for p in self.data.iterdir() if p.name.startswith(".")], [])

    def states(self, view) -> list:
        return [c["state"] for c in ls.record_conditions(view, [])]

    def test_an_id_used_again_is_not_acknowledged(self) -> None:
        self.write(stop())
        self.ack()
        self.write(stop(since="2026-12-25T07:00:00Z"))               # also with the clock set back
        self.assertEqual(look(rec=self.read(), acks=ls.read_acks(self.data)).stops[0].acked, "")
        old = {"s-1": {"at": "2026-12-25T07:59:00Z", "by": "x"}}     # written without the record
        self.assertEqual(look(rec=record(stop()), acks=old).stops[0].acked, "")
        self.assertTrue(look(rec=record(stop()), acks={"s-1": {"at": SINCE, "by": "x"}}).stops[0].acked)

    def test_a_stop_that_became_something_else_is_not_acknowledged(self) -> None:
        self.write(stop())
        self.ack()
        self.assertEqual(ls.read_acks(self.data)["s-1"],
                         {"at": "2026-12-25T08:05:00Z", "by": "Test Person", "since": SINCE,
                          "reason": "hand-beam", "place": "Wall lift"})
        for changed in (stop(reason="fault"), stop(place="Track lift"), stop(reason="a later code")):
            self.write(changed)                                      # the same id and start: nobody has seen this
            view = look(rec=self.read(), acks=ls.read_acks(self.data))
            self.assertEqual(view.stops[0].acked, "", changed)
            self.assertNotIn("Acknowledged", text(view))
        self.write(stop())                                           # as it was acknowledged
        self.assertTrue(look(rec=self.read(), acks=ls.read_acks(self.data)).stops[0].acked)
        self.write(stop(reason="fault"))
        self.ack()                                                   # acknowledged again, as it is now
        self.assertTrue(look(rec=self.read(), acks=ls.read_acks(self.data)).stops[0].acked)
        old = {"s-1": {"at": SINCE, "by": "x", "since": SINCE}}      # written before these fields existed
        self.assertTrue(look(rec=record(stop(reason="fault")), acks=old).stops[0].acked)

    def test_acknowledged_with_the_clock_set_back_a_year(self) -> None:
        self.write(stop())
        self.assertTrue(self.ack(wall=lambda: 1_766_600_000.0)[0])
        self.assertTrue(look(rec=self.read(), acks=ls.read_acks(self.data)).stops[0].acked)

    def test_remote_is_asked_right_before_the_write(self) -> None:
        self.write(stop())
        asked = []

        def refused(what):
            asked.append((what, (self.data / ls.ACK_FILE).exists()))
            return "This is a remote session: view only."

        self.assertEqual(self.ack(refused=refused), (False, "This is a remote session: view only."))
        self.assertEqual(asked, [("acknowledge a stop", False)])
        self.assertFalse((self.data / ls.ACK_FILE).exists())

    def test_nothing_to_acknowledge(self) -> None:
        self.write(stop())
        for ids in ((), ("",), ("?fault?Place",), (None,), ("track-overload:A",), ("s-2",)):
            done, why = self.ack(ids)
            self.assertFalse(done)
            self.assertTrue(why.startswith("Not acknowledged: "), why)
        self.assertEqual(ls.acknowledge(None, ["s-1"], "x", lambda w: ""),
                         (False, "Demo or replay: nothing was recorded."))
        self.assertFalse((self.data / ls.ACK_FILE).exists())
        done, message = self.ack(("s-1", "s-2"))
        self.assertTrue(done)
        self.assertIn("Only 1 of 2", message)

    def test_without_a_readable_record(self) -> None:
        self.assertTrue(self.ack()[0])
        self.assertNotIn("since", ls.read_acks(self.data)["s-1"])

    def test_the_newest_200_are_kept_whatever_the_clock_says(self) -> None:
        for n in range(3):
            self.ack([f"a{n}-{i}" for i in range(100)], wall=lambda: 1_798_185_900.0 - n * 1e6)
        self.ack(["last"], wall=lambda: 0.0)
        acks = ls.read_acks(self.data)
        self.assertEqual(len(acks), ls.KEEP_ACKS)
        self.assertIn("last", acks)
        self.assertNotIn("a0-99", acks)

    def test_damaged_acknowledgement_files(self) -> None:
        path = self.data / ls.ACK_FILE
        for body in ("", "{", "[]", "{}", '{"version": 1, "acks": []}', '{"version": 1, "acks": {"s-1": 5}}'):
            path.write_text(body, encoding="utf-8")
            self.assertEqual(ls.read_acks(self.data), {})
            self.assertTrue(self.ack()[0])
            self.assertEqual(list(ls.read_acks(self.data)), ["s-1"])
        path.write_text('{"version": 2, "acks": {"s-1": {}}}', encoding="utf-8")
        self.assertEqual(ls.read_acks(self.data), {})
        self.assertFalse(self.ack()[0])
        self.assertIn('"version": 2', path.read_text(encoding="utf-8"))
        self.assertEqual(ls.read_acks(None), {})
        for acks in (None, [], {"s-1": 5}):
            self.assertEqual(ls.view([], record(stop()), False, acks, WALL).stops[0].acked, "")

    def test_a_failed_write(self) -> None:
        with mock.patch.object(ls.ku, "atomic_write_text", side_effect=OSError("disk full")):
            self.assertEqual(self.ack(), (False, "Not acknowledged: the acknowledgement file cannot be written."))
        self.assertEqual(ls.read_acks(self.data), {})

    def test_an_own_stop_shows_its_alarm_acknowledgement(self) -> None:
        view = look([FakeAlarm("track-overload:A", ack_by="Test Person", ack_at=1_798_185_900.0)])
        self.assertIn("Test Person", view.stops[0].acked)
        self.assertTrue(ls.banner(view)[0].startswith("STOPPED: TRACK A"))


class DemoTests(unittest.TestCase):
    def test_every_heading_says_so(self) -> None:
        view = ls.demo_view()
        self.assertTrue(view.demo)
        self.assertTrue(ls.banner(view)[0].startswith("DEMO DATA, NOT REAL · "))
        self.assertTrue(ls.lines(view, WALL)[0][0].startswith("DEMO DATA, NOT REAL · "))


if __name__ == "__main__":
    unittest.main()
