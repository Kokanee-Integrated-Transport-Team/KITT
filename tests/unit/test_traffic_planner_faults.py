"""Traffic planner, the safety review: inputs that try to make it let a train go where it must not, or fail
and leave a train without a rule. Everything runs on simulated trains; no device, no clock."""

from __future__ import annotations

import contextlib
import io
import json
import math
import pathlib
import tempfile
import unittest
from dataclasses import replace

from services.pi_services import right_of_way as rw
from services.pi_services import traffic_planner as tp
from tests.unit import traffic_sim as ts
from tests.unit.test_traffic_planner import OVAL, QUICK, railway


def moving_on(r, on_turnouts):
    """Run until a train has a granted next block and is (or is not) on the turnouts before it; the train and block."""
    for _ in range(900):
        r.step()
        for car in r.cars:
            queue = r.last.queue[car.name]
            if car.v <= 0 or not queue or not queue[0].granted or car.entered != car.seen_at:
                continue
            group = queue[:r.planner._solid_at(queue) + 1]
            to = group[-1].step
            needs = r.planner._names(r.last.paths[car.name][-1], [x.step for x in group])
            if to[0] in car.covers or to[0] + "0" in car.covers or not r.last.advice[car.name].go:
                continue
            if bool(needs & r.report(car).covers) == on_turnouts:
                return car, to
    raise AssertionError("no such moment in this run")


def with_occupancy(gate, **states):
    gate.occupancy.update(states)
    return gate


class TheTrackAheadChanges(unittest.TestCase):
    """A block that was given to a train is no longer clear."""

    def check(self, on_turnouts, state):
        r = railway("><><", 7)
        car, to = moving_on(r, on_turnouts)
        snap = r.snapshot()
        p = r.planner.propose(snap, r.last, with_occupancy(r.permission(snap), **{to[0]: state}))
        a = p.advice[car.name]
        self.assertNotEqual(a.until, to, a)
        if on_turnouts:
            self.assertFalse(a.go, a)

    def test_unknown_or_occupied_before_the_turnouts(self):
        for state in (rw.UNKNOWN, rw.OCCUPIED):
            with self.subTest(state):
                self.check(False, state)

    def test_unknown_or_occupied_when_already_on_the_turnouts(self):
        for state in (rw.UNKNOWN, rw.OCCUPIED):
            with self.subTest(state):
                self.check(True, state)

    def test_blocked_in_the_snapshot(self):
        for on_turnouts in (False, True):
            with self.subTest(on_turnouts=on_turnouts):
                r = railway("><><", 7)
                car, to = moving_on(r, on_turnouts)
                snap = replace(r.snapshot(), blocked=frozenset({to[0], to[0] + "0"}))
                a = r.planner.propose(snap, r.last, r.permission(snap)).advice[car.name]
                self.assertNotEqual(a.until, to, a)


class Halt(unittest.TestCase):
    def test_a_halt_stops_every_running_train(self):
        for on_turnouts in (False, True):
            r = railway("><><", 7)
            moving_on(r, on_turnouts)
            snap = r.snapshot()
            gate = r.permission(snap)
            gate = tp.RightOfWayGate(r.track, r.signals, snap.trains, gate.occupancy, gate.turnouts, gate.ir_clear, halt="HALT: test")
            p = r.planner.propose(snap, r.last, gate)
            self.assertFalse(any(a.go or a.mph or a.points for a in p.advice.values()), p.advice)

    def test_a_detection_nobody_accounts_for_stops_every_train(self):
        r = railway("><><", 7).run(30)
        snap = r.snapshot()
        gate = r.permission(snap)
        free = next(b for b, v in gate.occupancy.items() if v == rw.CLEAR and b not in {s[0] for q in r.last.paths.values() for s in q})
        gate = tp.RightOfWayGate(r.track, r.signals, snap.trains, {**gate.occupancy, free: rw.OCCUPIED}, gate.turnouts, gate.ir_clear)
        p = r.planner.propose(snap, r.last, gate)
        self.assertFalse(any(a.go for a in p.advice.values()))


class BadInput(unittest.TestCase):
    """Whatever comes in, every train gets a rule, and a train that is not understood holds all."""

    def setUp(self):
        self.r = railway("><><", 7).run(30)

    def propose(self, snap, last="same"):
        return self.r.planner.propose(snap, self.r.last if last == "same" else last, self.r.permission(self.r.snapshot()))

    def test_nonsense_in_a_train_report(self):
        good = self.r.snapshot()
        nan = math.nan
        for change in ({"since_seen": nan}, {"since_seen": math.inf}, {"since_seen": -5.0}, {"seen_offset": nan}, {"length": nan},
                       {"length": 0.0}, {"brake": 0.0}, {"brake": -1.0}, {"accel": 0.0}, {"top": nan}, {"pace": 0.0}, {"pace": nan},
                       {"head": ("NOWHERE", True)}, {"kind": "tram"}, {"line": "moon"}, {"standing": nan}, {"length": None}):
            for last in ("same", None):
                with self.subTest(change=change, last=last):
                    trains = (replace(good.trains[0], **change),) + good.trains[1:]
                    p = self.propose(replace(good, trains=trains), last)
                    self.assertEqual(set(p.advice), {t.name for t in trains})
                    if change not in ({"kind": "tram"}, {"line": "moon"}):
                        self.assertFalse(any(a.go for a in p.advice.values()), p.advice)

    def test_nonsense_in_the_orders(self):
        good = self.r.snapshot()
        for order in (tp.Order(1, "MOON", 0.0, "BEER-01"), tp.Order(1, "MOON", 0.0), tp.Order(1, "B", 0.0, "GHOST-01"),
                      tp.Order(1, "B", 0.0, "FREIGHT-01"), tp.Order(1, "B", 0.0, "BEER-01", 9), tp.Order(1, "B", math.nan),
                      tp.Order(1, "B", 0.0, "BEER-01", tp.LOADING, math.nan)):
            with self.subTest(order):
                p = self.propose(replace(good, orders=(order,)))
                self.assertEqual(len(p.advice), 4)
                self.assertFalse(any("went wrong" in n for n in p.notices), p.notices)

    def test_two_trains_with_one_name_or_one_address(self):
        good = self.r.snapshot()
        for change in ({"name": "BEER-01"}, {"cab": 645}):
            with self.subTest(change):
                trains = good.trains[:1] + (replace(good.trains[1], **change),) + good.trains[2:]
                p = self.propose(replace(good, trains=trains))
                self.assertFalse(any(a.go for a in p.advice.values()))

    def test_a_train_that_drops_out_of_the_report_holds_all_until_a_person_takes_it_off(self):
        good = self.r.snapshot()
        p = self.propose(replace(good, trains=good.trains[1:]))
        self.assertFalse(any(a.go for a in p.advice.values()))
        self.assertIn("BEER-01", p.faults)
        q = self.r.planner.propose(replace(good, now=good.now + 1, trains=good.trains[1:]), p, self.r.permission(good))
        self.assertIn("BEER-01", q.faults)
        taken = replace(good, now=good.now + 2, trains=good.trains[1:], removed=frozenset({"BEER-01"}))
        gate = self.r.permission(good)
        gate.reports.pop("BEER-01")
        self.assertEqual(dict(self.r.planner.propose(taken, q, gate).faults), {})

    def test_a_report_that_cannot_be_read_at_all_still_holds_every_train(self):
        good = self.r.snapshot()
        names = {t.name for t in good.trains}
        for trains in (None, 5, (None,) + good.trains[1:], ({},), (replace(good.trains[0], name=["BEER-01"]),) + good.trains[1:]):
            with self.subTest(trains=str(trains)[:40]):
                p = self.propose(replace(good, trains=trains))
                self.assertEqual(set(p.advice), names)                # the trains of the proposal before are not forgotten
                self.assertFalse(p.valid or any(a.go for a in p.advice.values()))
                self.assertIn("went wrong", p.notices[0])
        p = self.r.planner.propose(None, self.r.last, self.r.permission(good))
        self.assertEqual((set(p.advice), any(a.go for a in p.advice.values())), (names, False))

    def test_a_report_right_of_way_cannot_read_stops_every_train(self):
        good = self.r.snapshot()
        for change in ({"cab": None}, {"cab": "645"}, {"kind": 7}, {"head": ("WT",)}, {"head": 7}, {"name": ["BEER-01"]}):
            with self.subTest(change):
                trains = (replace(good.trains[0], **change),) + good.trains[1:]
                gate = self.r.permission(replace(good, trains=trains))          # it must not fail here, before any plan
                self.assertIn("every train holds", gate.halted)
                p = self.r.planner.propose(replace(good, trains=trains), self.r.last, gate)
                self.assertFalse(any(a.go for a in p.advice.values()), p.advice)
                self.assertGreaterEqual(len(p.advice), 3)

    def test_an_error_inside_holds_every_train(self):
        good = self.r.snapshot()

        class Broken(tp.Permission):
            def ask(self, name, start, to):
                raise RuntimeError("test")

            def ahead(self, name, start, to):
                raise RuntimeError("test")

        p = self.r.planner.propose(good, None, Broken())
        for k in range(60):
            p = self.r.planner.propose(replace(good, now=good.now + k), p, Broken())
            self.assertEqual(len(p.advice), 4)
            if any("went wrong" in n for n in p.notices):
                self.assertFalse(any(a.go for a in p.advice.values()))
                break
        else:
            self.fail("the broken permission was never asked")


class Detectors(unittest.TestCase):
    def test_a_dead_detector_under_a_tail_does_not_give_the_track_away(self):
        r = railway("><><", 7).run(5)
        for _ in range(900):
            r.step()
            for car in r.cars:
                path = r.last.paths[car.name]
                if len(path) < 2 or car.entered != car.seen_at:
                    continue
                own = {n for p in r.track.along(path[0]) for n in p.names}
                own -= {n for step in path[1:] for p in r.track.along(step) for n in p.names}      # shared at a joint
                if not own & car.covers:
                    continue
                snap = r.snapshot()
                blind = tuple(replace(t, covers=t.covers - own) if t.name == car.name else t for t in snap.trains)
                p = r.planner.propose(replace(snap, trains=blind), r.last, r.permission(snap))
                self.assertIn(path[0], p.paths[car.name], (r.now, car.name))

    def test_a_train_that_stands_still_unnoticed_is_missed(self):
        """Someone holds it back or it lost its power: the speed steps say it runs, no detector says so."""
        r = railway("><><", 7)
        car, _ = moving_on(r, False)
        snap, last = r.snapshot(), r.last
        gone = 0.0
        for k in range(600):
            gone += 5
            trains = tuple(replace(t, since_seen=t.since_seen + gone, running=True) if t.name == car.name else
                           replace(t, running=False) for t in snap.trains)
            last = r.planner.propose(replace(snap, now=snap.now + k, trains=trains), last, r.permission(snap))
            if not last.advice[car.name].go:
                break
        self.assertFalse(last.advice[car.name].go)

    def test_a_turnout_detector_that_stays_on_does_not_send_a_train_past_its_block(self):
        track = tp.track_from_signals(tp.signals_of(OVAL), {b: 2000 for b in tp.signals_of(OVAL).blocks})
        planner = tp.TrafficPlanner(track, tp.Settings(**QUICK))
        step = ("north_main", True)
        first = track.along(step)[0].names[0]
        report = tp.TrainReport("one", 645, "freight", 12.0, step, frozenset({"north_main", first}), (), 0.0, 0.0, True)
        p = planner.propose(tp.Snapshot(0.0, (report,)), None, tp.Permission())
        self.assertTrue(p.advice["one"].go)
        far = replace(report, since_seen=1.6 * track.length["north_main"])
        p = planner.propose(tp.Snapshot(9.0, (far,)), p, tp.Permission())
        self.assertFalse(p.advice["one"].go, p.advice["one"])


class SlowTurnouts(unittest.TestCase):
    def test_no_train_goes_before_its_turnout_is_confirmed(self):
        """The simulation reports a train that runs over a turnout that is not confirmed for it."""
        r = railway("><><", 7, faults={"throw_time": 8.0})
        r.order(1, "B")
        r.run(1500, until_delivered=True)
        self.assertEqual((r.unsafe, list(r.delivered)), ([], [1]))
        self.assertGreater(len([v for v in r.points.values() if v]), 3)

    def test_a_turnout_that_never_confirms_is_never_run_over(self):
        r = railway("><><", 7, faults={"throw_time": 1e9})
        r.run(300)
        self.assertEqual(r.unsafe, [])
        self.assertTrue(any("is set" in a.reason for a in r.last.advice.values()), r.last.advice)


class EndStops(unittest.TestCase):
    def test_the_known_limit_without_a_stop_point_at_the_block_ends(self):
        """The planner cannot make up for a wrong speed by itself: a train that is 30 % faster than its speed table runs
        past the end of its block unless the drive side stops it there. If this test ever finds nothing unsafe, the
        simulation has stopped looking."""
        wrong = {n: 1.3 if k % 2 else .7 for k, n in enumerate(ts.FULL)}
        found = [railway("><><", seed, errors=wrong, faults={"end_stops": False}).run(500).unsafe for seed in (1, 2)]
        self.assertTrue(any(found))
        right = railway("><><", 1, faults={"end_stops": False}).run(500)
        self.assertEqual(right.unsafe, [])


class DeadDetectors(unittest.TestCase):
    def test_trains_keep_apart_with_a_block_detector_that_never_shows_a_train(self):
        track = ts.planned()[0]
        for block in ("S1", "N1", "NM", "WE"):
            with self.subTest(block):
                r = railway("><><", 7, faults={"dead": [block, *tp._block_names(track, block)]})
                r.order(1, "D")
                r.run(400)
                self.assertEqual(r.unsafe, [])


class CommandLine(unittest.TestCase):
    def test_orders_are_read_and_bad_files_give_one_sentence(self):
        lengths = {b: 2000 for b in tp.signals_of(OVAL).blocks}
        train = {"name": "645", "cab": 645, "kind": "freight", "length_mm": 400, "head": ["north_main", True]}
        good = {"now": 0, "lengths_mm": lengths, "trains": [train]}
        order = {"number": 1, "to": "B", "placed_at": 0}
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "snapshot.json"
            for raw, words in (({**good, "orders": [order]}, "no delivery place B"), ([], "No traffic plan"),
                               ({**good, "trains": [{**train, "cab": None}]}, "No traffic plan"), ({**good, "orders": [{}]}, "No traffic plan"),
                               ({**good, "trains": [{**train, "colour": 1}]}, "No traffic plan")):
                with self.subTest(words=words, raw=str(raw)[-60:]):
                    path.write_text(json.dumps(raw), encoding="utf-8")
                    out = io.StringIO()
                    with contextlib.redirect_stdout(out):
                        tp.main(["--layout", str(OVAL), "--snapshot", str(path)])
                    self.assertIn(words, out.getvalue())


if __name__ == "__main__":
    unittest.main()
