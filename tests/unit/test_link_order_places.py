"""Tests for link_order_places.py: the places beer goes to, their switches and the clock of each order.
Temporary folders and made-up names only; no hardware and no window."""

import dataclasses
import json
import math
import pathlib
import tempfile
import unittest
from unittest import mock

from services.pi_services import beer_orders as bo
from services.pi_services import kitt_users as ku
from services.pi_services import link_order_places as lop

A, CRESTON = "ELEV-LOAD-01", "ELEV-LOAD-02"
B, D, C, NELSON = "ELEV-UNLOAD-01", "ELEV-UNLOAD-02", "ELEV-UNLOAD-03", "ELEV-UNLOAD-04"
BOOT = "boot-1"


def order(ident: int = 12, name: str = "Pat Example", qty: int = 2, state: str = bo.QUEUED,
          **values) -> bo.QueuedOrder:
    made = bo.QueuedOrder(ident, name, qty, ident, state=state)
    for key, value in values.items():
        setattr(made, key, value)
    return made


def queue(*orders: bo.QueuedOrder) -> bo.QueueState:
    return bo.QueueState({o.id: o for o in orders})


def started(ident: int = 12, state: str = bo.IN_PROGRESS, at: float = 870.0, **values) -> bo.QueuedOrder:
    return order(ident, state=state, **{"place": B, "started": "2026-12-25T08:00:00+00:00", "started_mono": at,
                                        "started_boot": BOOT, **values})


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        self.data = self.root / "data"
        self.data.mkdir()
        self.file = self.data / lop.SWITCHES_FILE
        self.lines = []

    def places(self):
        places, problem = lop.load_places(data_dir=self.data)
        self.assertEqual(problem, "")
        return places

    def log(self, event, strict=False, **extra) -> None:
        self.lines.append((event, strict, extra))

    def switch(self, tag, on, state=None, refused=lambda _what: "", log=None, places=None):
        return lop.switch(self.data, self.places() if places is None else places,
                          queue() if state is None else state, tag, on, "test", refused, log or self.log)

    def toml(self, text: str) -> pathlib.Path:
        path = self.root / "places.toml"
        path.write_text(text, encoding="utf-8")
        return path


class ListTests(Base):
    def test_the_list_in_the_repository(self) -> None:
        got = {p.tag: (p.letter, p.name, p.kind, p.phase, p.on, p.exists) for p in self.places()}
        self.assertEqual(got, {
            A: ("A", "Wellness room, fridge", "load", 1, True, False),
            CRESTON: ("Creston", "Kitchen", "load", 2, False, False),
            B: ("B", "Wellness room", "unload", 1, True, False),
            D: ("D", "Offices", "unload", 3, False, False),
            C: ("C", "Beside the wye", "unload", 2, False, False),
            NELSON: ("Nelson", "Kitchen", "unload", 2, False, False)})

    def test_buttons_and_only_place(self) -> None:
        self.assertEqual(lop.buttons(self.places()), [(B, "B · not built yet")])
        self.assertEqual(lop.only_place(self.places()), B)
        self.file.write_text(json.dumps({"version": 1, "on": {C: True}}))
        self.assertEqual(lop.buttons(self.places()), [(B, "B · not built yet"), (C, "C · not built yet")])
        self.assertEqual(lop.only_place(self.places()), "")
        self.assertEqual(lop.only_place(()), "")
        self.assertEqual(lop.buttons(()), [])
        built = lop.Place(B, "B", "Wellness room", lop.UNLOAD, 1, True, True)
        self.assertEqual(lop.buttons((built,)), [(B, "B · Wellness room")])

    def test_switch_text(self) -> None:
        place = next(p for p in self.places() if p.tag == C)
        self.assertEqual(lop.switch_text(place), "C · Beside the wye · unloading · phase 2 · not built yet")

    def test_place_refused(self) -> None:
        places = self.places()
        self.assertEqual(lop.place_refused(places, B), "")               # not built, but accepted: it waits
        self.assertEqual(lop.place_refused(places, ""), "Choose a place first.")
        self.assertEqual(lop.place_refused(places, C), "C is switched off. Choose another place.")
        self.assertIn("loading place", lop.place_refused(places, A))
        self.assertIn("no place", lop.place_refused(places, "X" * 5000))
        self.assertLess(len(lop.place_refused(places, "X" * 5000)), 100)
        self.assertIn("cannot be read", lop.place_refused((), B))
        self.assertIn("No unloading place", lop.place_refused([p for p in places if p.tag != B], C))

    def test_order_text(self) -> None:
        places = self.places()
        self.assertEqual(lop.order_text(places, B), " To ELEV-UNLOAD-01 (B): not built yet.")
        self.assertEqual(lop.order_text(places, ""), " No place chosen.")
        self.assertEqual(lop.order_text((), B), " To ELEV-UNLOAD-01: place not known.")

    def test_damaged_list_gives_no_places(self) -> None:
        good = ('version = 1\n[[place]]\ntag = "T"\nletter = "B"\nname = "N"\nkind = "unload"\nphase = 1\n'
                'on = true\nexists = false\n')
        self.assertEqual(len(lop.load_places(self.toml(good))[0]), 1)
        second = good.split("\n", 1)[1]
        bad = {"empty": "", "not toml": "version = = 1", "version": good.replace("version = 1", "version = 2"),
               "version true": good.replace("version = 1", "version = true"),
               "no places": "version = 1\n", "place not a list": "version = 1\nplace = 3\n",
               "kind": good.replace("unload", "fly"), "phase": good.replace("phase = 1", "phase = 0"),
               "on": good.replace("on = true", 'on = "yes"'), "exists": good.replace("exists = false\n", ""),
               "letter": good.replace('letter = "B"', 'letter = " "'),
               "name": good.replace('"N"', '"' + "N" * 61 + '"'),
               "tag twice": good + second.replace('"B"', '"C"'), "letter twice": good + second.replace('"T"', '"U"')}
        for what, text in bad.items():
            with self.subTest(what):
                places, problem = lop.load_places(self.toml(text), self.data)
                self.assertEqual(places, ())
                self.assertTrue(problem.startswith("Places not known: places.toml cannot be read"), problem)
        path = self.toml("")
        path.write_bytes(b"\xff\xfe\x00")
        self.assertEqual(lop.load_places(path)[0], ())
        self.assertEqual(lop.load_places(self.root / "none.toml")[0], ())


class SwitchFileTests(Base):
    BAD = ("", "{", "[]", "null", "3", '{"on": {}}', '{"version": 2, "on": {}}', '{"version": true, "on": {}}',
           '{"version": 1}', '{"version": 1, "on": []}', '{"version": 1, "on": {"ELEV-UNLOAD-03": 1}}',
           '{"version": 1, "on": {"ELEV-UNLOAD-03": "yes"}}', "[" * 100000)

    def test_damaged_switches_show_the_defaults_and_nothing_is_switched(self) -> None:
        defaults = self.places()
        for text in self.BAD:
            with self.subTest(text[:40]):
                self.file.write_text(text)
                places, problem = lop.load_places(data_dir=self.data)
                self.assertEqual(problem, "Switches not known: defaults shown")
                self.assertEqual(places, defaults)
                ok, said = self.switch(C, True, places=places)
                self.assertFalse(ok)
                self.assertIn("Switches not known", said)
                self.assertEqual(self.file.read_text(), text)
        self.assertEqual(self.lines, [])

    def test_a_place_that_is_gone_from_the_list_is_kept_in_the_file(self) -> None:
        self.file.write_text(json.dumps({"version": 1, "on": {"OLD-01": True}}))
        self.assertEqual(len(self.places()), 6)
        self.assertTrue(self.switch(C, True)[0])
        self.assertEqual(json.loads(self.file.read_text()), {"version": 1, "on": {"OLD-01": True, C: True}})


class SwitchTests(Base):
    def test_on_and_off_again(self) -> None:
        ok, said = self.switch(C, True)
        self.assertTrue(ok, said)
        self.assertEqual(said, "C (Beside the wye) is switched on. It is not built yet: orders to it wait.")
        self.assertEqual(self.lines, [("beer place switched", True,
                                       {"by": "test", "place": C, "before": "off", "after": "on"})])
        self.assertEqual(lop.place_refused(self.places(), C), "")
        self.assertEqual(self.switch(C, False), (True, "C (Beside the wye) is switched off."))
        self.assertEqual(lop.place_refused(self.places(), C), "C is switched off. Choose another place.")
        self.assertEqual([p.name for p in self.data.iterdir()], [lop.SWITCHES_FILE])

    def test_the_last_place_of_each_kind_stays_on(self) -> None:
        self.assertEqual(self.switch(B, False), (False, "B is the last unloading place that is on. It stays on."))
        self.assertEqual(self.switch(A, False), (False, "A is the last loading place that is on. It stays on."))
        self.assertFalse(self.file.exists())
        self.assertTrue(self.switch(CRESTON, True)[0])
        self.assertTrue(self.switch(A, False)[0])
        self.assertFalse(self.switch(CRESTON, False)[0])

    def test_a_change_in_another_window_counts(self) -> None:
        self.assertTrue(self.switch(C, True)[0])
        old = self.places()                                   # this window still shows B and C on
        self.assertTrue(self.switch(C, False)[0])
        ok, said = self.switch(B, False, places=old)
        self.assertFalse(ok)
        self.assertIn("last unloading place", said)

    def test_a_place_with_an_open_order_stays_on(self) -> None:
        self.assertTrue(self.switch(C, True)[0])
        places = self.places()

        def said(*orders):
            return lop.switch_refused(places, queue(*orders), C, False)

        self.assertEqual(said(order(12, place=C)), "C stays on. Order 12 goes there.")
        self.assertEqual(said(order(12, place=C, state=bo.RELEASED)), "C stays on. Order 12 goes there.")
        self.assertEqual(said(order(1, place=C), order(2, place=C)), "C stays on. Orders 1 and 2 go there.")
        self.assertEqual(said(*[order(i, place=C) for i in range(1, 25)]),
                         "C stays on. Orders 1, 2, 3 and 21 more go there.")
        self.assertEqual(said(order(12, place=C, state=bo.DELIVERED), order(13, place=C, state=bo.CANCELLED),
                              order(14, place=B), order(15), order(16, place=None), order(17, place=["C"])), "")
        self.assertFalse(self.switch(C, False, queue(order(12, place=C)))[0])

    def test_a_loading_place_stays_on_while_an_order_is_with_a_train(self) -> None:
        self.assertTrue(self.switch(CRESTON, True)[0])
        for state in bo.STATES:
            with self.subTest(state):
                said = lop.switch_refused(self.places(), queue(order(12, state=state)), CRESTON, False)
                self.assertEqual(said, "Creston stays on. Order 12 is with a train." if state in bo.WITH_TRAIN else "")

    def test_an_unloading_place_may_go_off_while_an_order_is_with_a_train_to_another(self) -> None:
        self.assertTrue(self.switch(C, True)[0])
        self.assertEqual(lop.switch_refused(self.places(), queue(started()), C, False), "")

    def test_nothing_is_switched_when_the_queue_cannot_be_read(self) -> None:
        for tag in (A, B, C):
            for on in (True, False):
                self.assertIn("queue cannot be read", lop.switch_refused(self.places(), None, tag, on))
        self.assertFalse(lop.switch(self.data, self.places(), None, C, True, "test", lambda _w: "", self.log)[0])
        self.assertFalse(self.file.exists())

    def test_unknown_place_and_no_change(self) -> None:
        self.assertIn("There is no place", lop.switch_refused(self.places(), queue(), "NONE", True))
        self.assertEqual(lop.switch_refused(self.places(), queue(), B, True), "B is already on.")
        self.assertEqual(lop.switch_refused(self.places(), queue(), C, False), "C is already off.")

    def test_a_refusal_writes_nothing(self) -> None:
        asked = []

        def remote(what):
            asked.append(what)
            return "Refused: this session is remote."

        self.assertEqual(self.switch(C, True, refused=remote), (False, "Refused: this session is remote."))
        self.assertEqual(asked, ["switch place C on"])
        self.assertEqual(self.lines, [])
        self.assertFalse(self.file.exists())

    def test_admin_mode_and_never_remote(self) -> None:
        self.assertEqual(lop.admin_refused(lambda: True, lambda _w: "", "x"), "")
        self.assertEqual(lop.admin_refused(lambda: False, lambda _w: "", "x"), lop.ADMIN_OFF)
        self.assertEqual(lop.admin_refused(lambda: True, lambda w: f"Refused: {w}", "x"), "Refused: x")

    def test_logged_or_not_done(self) -> None:
        def no_log(*_args, **_kwargs):
            raise OSError("disk full")

        ok, said = self.switch(C, True, log=no_log)
        self.assertFalse(ok)
        self.assertIn("so nothing was changed", said)
        self.assertFalse(self.file.exists())

    def test_a_failed_write_is_logged_as_not_done(self) -> None:
        with mock.patch.object(ku, "atomic_write_text", side_effect=OSError("disk full")):
            ok, said = self.switch(C, True)
        self.assertFalse(ok)
        self.assertIn("Not switched", said)
        self.assertEqual([line[0] for line in self.lines], ["beer place switched", "beer place switched: not done"])
        self.assertEqual(lop.only_place(self.places()), B)

    def test_demo_and_replay_write_nothing(self) -> None:
        places, problem = lop.load_places(data_dir=None)
        self.assertEqual((len(places), problem), (6, ""))
        self.assertEqual(lop.switch(None, places, queue(), C, True, "test", lambda _w: "", self.log),
                         (False, lop.DEMO_NOT_RECORDED))
        self.assertEqual(self.lines, [])


class TextTests(unittest.TestCase):
    def test_scale_text(self) -> None:
        for seconds, text in ((130, "3 h 08 min"), (0, "0 min"), (30, "43 min"), (41.4, "1 h 00 min"),
                              (3600, "87 h 00 min"), (-1, "not known"), (math.nan, "not known"),
                              (math.inf, "not known"), (10**400, "not known"), (None, "not known"), (True, "not known")):
            self.assertEqual(lop.scale_text(seconds), text, seconds)

    def test_distance_text(self) -> None:
        self.assertEqual(lop.distance_text(None), "not measured yet")
        self.assertEqual(lop.distance_text(12.34), "12.3 m")
        self.assertEqual(lop.distance_text(-1), "not known")
        self.assertEqual(lop.distance_text(math.nan), "not known")
        self.assertEqual(lop.ALL_TIME_DISTANCE, "All-time distance: not measured yet")


class ClockTests(Base):
    def clock(self, made: bo.QueuedOrder, now: float = 1000.0, boot=BOOT) -> lop.Clock:
        return lop.clock(made, now, boot, self.places())

    def test_running(self) -> None:
        self.assertEqual(self.clock(started()), lop.Clock(
            12, "Pat Example", "2:10", "1:87: 3 h 08 min · distance not measured yet", "to B (ELEV-UNLOAD-01)",
            True, True))
        self.assertEqual(self.clock(started(), 870.0 + 75 * 60 + 3).layout, "75:03")

    def test_not_started(self) -> None:
        got = self.clock(order(place=B))
        self.assertEqual((got.layout, got.scale, got.running, got.can_cancel),
                         ("--:--", "distance not measured yet", False, True))

    def test_an_old_order(self) -> None:
        self.assertEqual(self.clock(order()).note, "place not chosen")
        got = self.clock(order(state=bo.IN_PROGRESS))
        self.assertEqual((got.layout, got.running), ("time not known", False))

    def test_time_not_known(self) -> None:
        cases = {"other start": (started(started_boot="boot-0"), 1000.0, BOOT), "no boot id": (started(), 1000.0, None),
                 "both without": (started(started_boot=""), 1000.0, ""),
                 "ahead": (started(at=1002.0), 1000.0, BOOT),
                 "text": (started(at="870"), 1000.0, BOOT), "true": (started(at=True), 1000.0, BOOT),
                 "nan": (started(at=math.nan), 1000.0, BOOT), "now nan": (started(), math.nan, BOOT)}
        for what, (made, now, boot) in cases.items():
            with self.subTest(what):
                got = self.clock(made, now, boot)
                self.assertEqual((got.layout, got.running), ("time not known", False))
                self.assertNotIn("1:87", got.scale)

    def test_stamped_just_after_now_was_read(self) -> None:
        self.assertEqual(self.clock(started(at=1000.4)).layout, "0:00")

    def test_the_time_of_day_does_not_matter(self) -> None:
        for stamp in ("2025-12-25T08:00:00+00:00", "2027-12-25T08:00:00+00:00", "", "nonsense"):
            self.assertEqual(self.clock(started(started=stamp)).layout, "2:10")

    def test_finished(self) -> None:
        got = self.clock(started(state=bo.DELIVERED, delivered=2, ran_s=95.9), 9999.0, "boot-9")
        self.assertEqual((got.layout, got.running, got.can_cancel), ("1:35", False, False))
        self.assertNotIn("oaded", got.note)
        for ran in (None, -1.0, math.inf, "95", True):
            self.assertEqual(self.clock(started(state=bo.DELIVERED, ran_s=ran)).layout, "time not known")

    def test_can_cancel(self) -> None:
        for state in (bo.QUEUED, bo.IN_PROGRESS, bo.WAITING_RESTOCK, bo.PARTIAL):
            self.assertTrue(self.clock(started(state=state)).can_cancel, state)
        loaded = "Loaded: how a can gets back to the fridge is not designed."
        for made in (started(delivered=1), started(state=bo.DISPENSING, dispensing=1),
                     started(state=bo.CANCEL_PENDING, dispensing=1), started(state=bo.RELEASED, delivered=1)):
            got = self.clock(made)
            self.assertFalse(got.can_cancel, made.state)
            self.assertIn(" · " + loaded, got.note)
        self.assertFalse(self.clock(started(dispensing=1)).can_cancel)
        got = self.clock(started(state=bo.RELEASED))
        self.assertFalse(got.can_cancel)
        self.assertIn("May be loaded", got.note)

    def test_damaged_and_long_fields(self) -> None:
        got = self.clock(started(name="Pat\n" + "x" * 5000, place="P" * 5000, category=ku.SPECIAL_GUEST))
        self.assertLess(len(got.who), 100)
        self.assertTrue(got.who.startswith("Pat x"))
        self.assertTrue(got.who.endswith("(special guest, client)"))
        self.assertLess(len(got.note), 100)
        got = self.clock(started(place=7, category={}, delivered="1"))
        self.assertEqual(got.note.split(" · ")[0], "place not chosen")
        self.assertFalse(got.can_cancel)

    def test_none_and_24_orders(self) -> None:
        self.assertEqual(lop.clocks(None, 1000.0, BOOT), [])
        self.assertEqual(lop.clocks(queue(), 1000.0, BOOT), [])
        state = queue(*[order(i, place=B) for i in range(1, 24)], started(24), order(25, state=bo.CANCELLED))
        got = lop.clocks(state, 1000.0, BOOT, self.places())
        self.assertEqual([c.order_id for c in got], [24] + list(range(1, 24)))
        self.assertEqual([c.running for c in got], [True] + [False] * 23)

    def test_a_queue_file_from_before_places(self) -> None:
        old = {"version": 1, "next_seq": 3, "fridge": {"commissioned": False, "stock": None}, "plan": None,
               "declined": {}, "orders": {
                   "1": {"id": 1, "name": "Pat Example", "ordered": 2, "seq": 1, "state": "in progress", "train": 6313},
                   "2": {"id": 2, "name": "Sam Sample", "ordered": 1, "seq": 2}}}
        (self.data / bo.QUEUE_FILE).write_text(json.dumps(old))
        state = bo.BeerQueue(self.data).load()
        got = lop.clocks(state, 1000.0, BOOT, self.places())
        self.assertEqual([(c.layout, c.note) for c in got],
                         [("time not known", "place not chosen"), ("--:--", "place not chosen")])
        self.assertEqual(lop.switch_refused(self.places(), state, C, True), "")

    def test_cancel_beside_a_clock(self) -> None:
        for state, wanted in ((None, "cannot be read"), (queue(), "no longer open"),
                              (queue(order(12, state=bo.DELIVERED)), "no longer open"),
                              (queue(order(12, qty=2, state=bo.IN_PROGRESS, delivered=1)), "Loaded: "),
                              (queue(order(12, state=bo.DISPENSING)), "Loaded: "),
                              (queue(order(12, state=bo.RELEASED)), "May be loaded: ")):
            with self.subTest(wanted):
                self.assertIn(wanted, lop.cancel_refused(state, 12))
        for state in (bo.QUEUED, bo.IN_PROGRESS, bo.WAITING_RESTOCK):
            self.assertEqual(lop.cancel_refused(queue(order(12, state=state)), 12), "", state)

    def test_what_stands_beside_the_time(self) -> None:
        def label(made, boot=BOOT):
            return lop.clock_label(lop.clock(made, 1000.0, boot))
        self.assertEqual(label(started()), ("layout time", "info"))
        self.assertEqual(label(order()), ("not started", "dim"))
        self.assertEqual(label(started(), "boot-2"), ("", "warn"))
        self.assertEqual(lop.no_clocks(True), ("No open orders.", "dim"))
        self.assertIn("not known", lop.no_clocks(False)[0])

    def test_the_picked_place(self) -> None:
        places = self.places()
        self.assertEqual(lop.still_picked(places, ""), B)                      # the only one that is on
        self.assertEqual(lop.still_picked(places, C), B)                       # switched off meanwhile
        both = tuple(dataclasses.replace(p, on=True) if p.tag == C else p for p in places)
        self.assertEqual([lop.still_picked(both, tag) for tag in ("", C, B, "NONE")], ["", C, B, ""])
        self.assertEqual(lop.still_picked((), B), "")
        self.assertEqual([lop.letter_text(places, tag) for tag in (B, "", "GONE-01")],
                         ["B", "place not chosen", "GONE-01"])

    def test_demo(self) -> None:
        got = lop.demo_clocks()
        self.assertEqual([c.layout for c in got], ["2:10", "6:55", "--:--"])
        self.assertTrue(all(c.who.startswith("DEMO DATA, NOT REAL · ") and not c.can_cancel for c in got))
        self.assertIn("Loaded", got[1].note)
        self.assertEqual(lop.demo_clocks(self.places())[2].note, "to B (ELEV-UNLOAD-01)")


if __name__ == "__main__":
    unittest.main()
