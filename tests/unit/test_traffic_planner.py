"""Traffic planner: the same plans as the map page, beer first, every mix of directions, turning, faults, and
right_of_way always deciding last. Everything runs on simulated trains; no device, no clock."""

from __future__ import annotations

import ast
import contextlib
import io
import itertools
import json
import pathlib
import tempfile
import unittest
from dataclasses import replace

from services.pi_services import right_of_way as rw
from services.pi_services import traffic_planner as tp
from tests.unit import traffic_sim as ts

OVAL = pathlib.Path(__file__).resolve().parents[2] / "kitt" / "layouts" / "oval-4x8"
QUICK = dict(beam=4, depth=6, beam_open=4)              # a small search keeps the tests short; the defaults plan better
NAMES = list(ts.FULL)


def railway(dirs, seed=1, config="bd", settings=None, faults=None, **kw):
    track, signals, turnouts = ts.planned(config)
    settings = settings or tp.Settings(**QUICK)
    cars = ts.cars(track, dict(zip(NAMES, (c == ">" for c in dirs))), seed, signals=signals, **kw)
    return ts.Railway(track, signals, turnouts, cars, settings, seed, **(faults or {}))


def raw_track(config="bd"):
    raw = json.loads((ts.DATA / "track.json").read_text(encoding="utf-8"))
    return {**raw, **raw["configs"][config]}


class SameAsThePage(unittest.TestCase):
    def test_every_exported_case_gives_the_same_plan(self):
        cases = json.loads((ts.DATA / "cases.json").read_text(encoding="utf-8"))["cases"]
        self.assertGreater(len(cases), 25)
        tracks = {c: tp.Movements(tp.Track.from_dict(raw_track(c))) for c in {c["config"] for c in cases}}
        for case in cases:
            with self.subTest(case["name"]):
                plan, want = tp.Search(tracks[case["config"]]).plan(tp.SearchInput.from_dict(case["input"])), case["plan"]
                if want is None:                           # a moment in which the page finds no way either
                    self.assertIsNone(plan)
                    continue
                self.assertEqual([(m.train, m.to, m.forward, [list(s) for s in m.way], m.by) for m in plan.moves],
                                 [(m["train"], m["to"], m["forward"], m["way"], m["by"]) for m in want["seq"]])
                self.assertAlmostEqual(plan.cost, want["cost"], places=2)
                for got, page in zip(plan.moves, want["seq"]):
                    self.assertAlmostEqual(got.start, page["start"], places=2)
                    self.assertAlmostEqual(got.end, page["end"], places=2)
                self.assertEqual(tp.prove(tracks[case["config"]], tp.SearchInput.from_dict(case["input"]).runners, plan.moves,
                                          case["input"]["other"]), "")


class PlainData(unittest.TestCase):
    def test_no_clock_random_numbers_or_devices(self):
        tree = ast.parse(pathlib.Path(tp.__file__).read_text(encoding="utf-8"))
        names = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        names |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertFalse(names & {"time", "random", "datetime", "socket", "serial", "termios", "subprocess", "os"}, names)
        self.assertNotIn("services.pi_services.dccex_serial", names)

    def test_the_same_input_gives_the_same_proposal(self):
        r = railway("><><", 2).run(90)
        snap = r.snapshot()
        a = r.planner.propose(snap, r.last, r.permission(snap))
        b = tp.TrafficPlanner(r.track, r.planner.settings, r.signals).propose(snap, r.last, r.permission(snap))
        self.assertEqual(a, b)
        json.dumps(a.as_dict())

    def test_the_planned_layout_is_marked_as_not_built(self):
        self.assertIn("not built", ts.planned()[0].planned)
        self.assertFalse((OVAL.parent / "planned-full-size").exists())

    def test_bad_track_data_is_refused(self):
        raw = raw_track()
        for change in ({"links": [{"a": "NM", "d": True, "g": [["L1", True]]}]}, {"len": {}}, {"chunks": None}):
            with self.assertRaises(tp.TrackError):
                tp.Track.from_dict({**raw, **change})

    def test_speed_steps_come_only_from_measurements(self):
        self.assertIsNone(tp.speed_step(20, ()))
        self.assertEqual(tp.speed_step(0, ()), 0)
        self.assertEqual(tp.speed_step(20, ((10, 20), (30, 60))), 40)
        self.assertEqual(tp.speed_step(90, ((10, 20), (30, 60))), 60)

    def test_unknown_mode_is_refused(self):
        with self.assertRaises(ValueError):
            tp.Settings(mode="anything")


class Proof(unittest.TestCase):
    def setUp(self):
        self.track = ts.planned()[0]
        self.mv = tp.Movements(self.track)

    def runner(self, name, length, step):
        return tp.Runner(name, length, (step,), self.track.stop(*step), (), True, 0, 20, .5, 1)

    def test_a_movement_through_another_train_is_refused(self):
        a, b = self.runner("a", 18, ("NM", True)), self.runner("b", 200, ("S1", True))
        way = (("NB", True), ("NA", True), ("N1", True))
        ok = [tp.Planned(0, "N1", True, way, False, 0, 9, 0, -1)]
        self.assertEqual(tp.prove(self.mv, (a, b), ok), "")
        self.assertIn("blocked", tp.prove(self.mv, (a, b), ok, ["N10"]))
        c = self.runner("c", 18, ("N1", True))
        self.assertIn("c still holds", tp.prove(self.mv, (a, c), ok))
        self.assertIn("cannot stand", tp.prove(self.mv, (replace(a, length=150.0), b), ok))
        self.assertIn("no track", tp.prove(self.mv, (a, b), [replace(ok[0], way=(("N1", True),))]))


class BeerFirst(unittest.TestCase):
    def test_the_beer_gets_the_single_track_before_the_freight(self):
        track = ts.planned()[0]
        goal = tp.Goal("WE", {True: 43, False: 61}, 45, 1)
        at = track.stop("N1", True)
        beer = tp.Runner("beer", 18, (("WT", True),), 41, ("WT0",), True, 0, 30, 2, 2, (goal,))
        freight = tp.Runner("freight", 214, (("NB", True), ("NA", True), ("N1", True)), 145 + at, ("N10",), True, 0, 30, .25, .7,
                            long=True)
        plan = tp.Search(tp.Movements(track)).plan(tp.SearchInput((freight, beer), orders=1, first=(1, "WE")))
        self.assertEqual(plan.moves[0].train, 1)
        self.assertLess(plan.done[1], 80)

    def test_beers_are_delivered_with_all_trains_running(self):
        r = railway("><><", 7)
        r.order(1, "B")
        r.order(2, "D")
        r.run(1500, until_delivered=True)
        self.assertEqual(r.unsafe, [])
        self.assertEqual(sorted(r.delivered), [1, 2])


class Directions(unittest.TestCase):
    def test_every_mix_of_directions_runs_and_delivers_safely(self):
        for k, mix in enumerate(itertools.product("><", repeat=4)):
            with self.subTest("".join(mix)):
                r = railway(mix, 20 + k, settings=tp.Settings(beam=3, depth=5, beam_open=3))
                r.order(1, "B")
                r.run(200)
                self.assertEqual(r.unsafe, [])
                self.assertLess(r.longest_still, 150)
                self.assertGreater(sum(c.run for c in r.cars), 200)

    def test_a_beer_train_turns_when_asked(self):
        r = railway(">", 3)
        wish = r.report
        r.report = lambda car: replace(wish(car), turn_wish=car.path[-1][1])
        r.run(700)
        self.assertEqual(r.unsafe, [])
        self.assertEqual(r.turns, 1)
        self.assertFalse(r.cars[0].path[-1][1])

    def test_the_dispatcher_turns_a_beer_train_for_two_and_two(self):
        r = railway(">>><", 4, may_turn=("BEER-01", "BEER-02"))
        r.run(1500)
        self.assertEqual(r.unsafe, [])
        self.assertEqual([c.path[-1][1] for c in r.cars].count(False), 2)
        self.assertTrue(any("turns at the wye" in n for n in r.notices))

    def test_fixed_routes_turn_nobody(self):
        r = railway(">>><", 4, may_turn=("BEER-01", "BEER-02"), settings=tp.Settings(mode=tp.FIXED_ROUTES, **QUICK))
        r.run(300)
        self.assertEqual((r.turns, r.last.turning, r.unsafe), (0, frozenset(), []))

    def test_phases_1_and_2_run_either_way_round(self):
        track, signals, turnouts = ts.planned()
        one = {"N2", "L2", "WW", "WA", "WT", "WQ", "WX", "WE"}
        two = one | {"N1", "L1", "E1", "CM", "E2", "NW", "S1", "WLOW", "WC", "WB", "WJ", "WTOP"}
        for sections, names in ((one, NAMES[:1]), (two, NAMES[:1] + NAMES[2:3])):
            for forward in (True, False):
                with self.subTest(phase=1 if sections is one else 2, forward=forward):
                    small = track.limited(sections)
                    cars = ts.cars(small, {n: forward for n in names}, 1, signals=signals)
                    r = ts.Railway(small, signals, turnouts, cars, tp.Settings(both_ways=False, **QUICK))
                    r.order(1, "B")
                    r.run(900, until_delivered=True)
                    self.assertEqual((r.unsafe, list(r.delivered)), ([], [1]))
                    self.assertTrue(all(c.path[-1][1] == forward for c in r.cars))


class Faults(unittest.TestCase):
    def test_wrong_speeds(self):
        r = railway("><><", 7, errors={"BEER-01": .7, "BEER-02": 1.3, "FREIGHT-01": .7, "PASS-01": 1.3},
                    faults={"slow": 3.0})
        r.order(1, "D")
        r.run(1500, until_delivered=True)
        self.assertEqual((r.unsafe, list(r.delivered)), ([], [1]))

    def test_a_train_stopped_by_hand_makes_others_wait_but_locks_nothing(self):
        r = railway("><><", 7)
        r.cars[2].hand_until = 240
        r.order(1, "B")
        r.run(40)
        self.assertEqual(r.last.advice["FREIGHT-01"].reason, "stopped by hand")
        r.run(1500, until_delivered=True)
        self.assertEqual((r.unsafe, list(r.delivered)), ([], [1]))
        r.run(300)
        self.assertGreater(r.cars[2].run, 100)

    def test_a_lost_detection_holds_everything_until_a_person_places_the_train(self):
        r = railway("><><", 7)
        r.run(30)
        r.miss = 1.0
        r.run(400)
        self.assertTrue(r.last.faults)
        self.assertFalse(r.last.valid)
        self.assertTrue(all(not a.go for a in r.last.advice.values()))
        self.assertTrue(any("a person must say where it is" in n for n in r.notices))
        self.assertEqual(r.unsafe, [])
        r.miss = 0.0
        for car in r.cars:
            r.place(car)
        before = sum(c.run for c in r.cars)
        r.run(300)
        self.assertEqual((r.unsafe, dict(r.last.faults)), ([], {}))
        self.assertGreater(sum(c.run for c in r.cars), before + 200)

    def test_a_train_without_a_place_or_in_the_wrong_place_holds_all(self):
        r = railway("><><", 7).run(5)
        snap = r.snapshot()
        for head, words in ((None, "does not know where"), (("CM", True), "no permission to be")):
            lost = replace(snap, trains=(replace(snap.trains[0], head=head),) + snap.trains[1:])
            p = r.planner.propose(lost, r.last, r.permission(snap))
            self.assertFalse(any(a.go for a in p.advice.values()))
            self.assertIn(words, p.faults["BEER-01"])

    def test_without_a_plan_every_train_holds(self):
        r = railway("><><", 7)
        snap = replace(r.snapshot(), blocked=frozenset(n for row in r.track.pieces.values() for p in row for n in p.names))
        p = r.planner.propose(snap, None, r.permission(snap))
        self.assertEqual([x for q in p.queue.values() for x in q if x.granted], [])
        self.assertFalse(any(a.points for a in p.advice.values()))


class RightOfWayDecides(unittest.TestCase):
    def test_a_refusal_holds_every_train_and_plans_again(self):
        r = railway("><><", 7)
        r.gate = tp.Permission()
        r.run(120)
        self.assertEqual([x for q in r.last.queue.values() for x in q if x.granted], [])
        self.assertTrue(r.last.refused)
        self.assertGreater(r.last.plans, 3)
        self.assertEqual(len({c.path[-1] for c in r.cars}), 4)
        self.assertTrue(all(len(c.path) == 1 for c in r.cars))

    def test_no_turnout_is_wanted_that_its_ir_sensor_does_not_confirm_clear(self):
        r = railway("><><", 7)
        r.ir_blind = r._turnouts()                           # as on the layout today: no IR foul sensor is fitted
        r.run(60)
        self.assertEqual(set(r.points.values()), {None})
        self.assertTrue(any("IR foul sensor" in n for n in r.notices))

    def test_an_answer_is_never_overridden(self):
        r = railway("><><", 7)
        asked = []

        class Spy(tp.RightOfWayGate):
            def ask(self, name, start, to):
                answer = super().ask(name, start, to)
                asked.append((r.now, name, to, answer.allowed))
                return answer

        gate = r.permission

        def spying(snap):
            g = gate(snap)
            g.__class__ = Spy
            return g

        r.permission = spying
        given = set()
        for _ in range(400):
            r.step()
            for name, queue in r.last.queue.items():
                for slot in queue:
                    if slot.granted and r.track.solid(slot.step[0]) and (name, slot.step, slot.rank) not in given:
                        given.add((name, slot.step, slot.rank))
                        self.assertIn((r.now - 1, name, slot.step, True), asked)
        self.assertGreater(len(given), 5)

    def test_a_halt_holds_all(self):
        r = railway("><><", 7)
        snap = r.snapshot()
        gate = tp.RightOfWayGate(r.track, r.signals, snap.trains, {}, {}, {}, halt="HALT: test")
        p = r.planner.propose(snap, None, gate)
        self.assertEqual([x for q in p.queue.values() for x in q if x.granted], [])


class Modes(unittest.TestCase):
    def test_fixed_routes_keep_the_line_and_say_when_they_cannot_work(self):
        # the passenger train is told to stay on the Nelson Line, where it has only one place to stand
        for mode in tp.MODES:
            r = railway("><>>", 5, settings=tp.Settings(mode=mode, **QUICK), lines={"PASS-01": "kitchen"})
            r.order(1, "D")
            r.run(200)
            self.assertEqual(r.unsafe, [])
            if mode == tp.PICKS_ROUTES:
                self.assertEqual(r.last.problem, "")
            elif r.last.problem:
                self.assertIn("Fixed routes: ", r.last.problem)
                self.assertIn("to solve it.", r.last.problem)

    def test_the_mode_can_change_while_trains_run(self):
        r = railway("><><", 7)
        for k in range(6):
            r.planner.settings = replace(r.planner.settings, mode=tp.MODES[k % 2])
            r.run(100)
        self.assertEqual(r.unsafe, [])


class LongRun(unittest.TestCase):
    def test_no_deadlock_with_right_of_way_in_the_loop(self):
        r = railway("><><", 11)
        for k, to in enumerate("BDB"):
            r.run(120)
            r.order(k + 1, to)
            r.run(480)
        self.assertEqual(r.unsafe, [])
        self.assertLess(r.longest_still, 300)
        r.run(900, until_delivered=True)
        self.assertEqual(sorted(r.delivered), [1, 2, 3])


class TestOval(unittest.TestCase):
    """The present test oval, read from its layout folder. The lengths are made up for this test."""

    LENGTHS = {"west_curve": 2500, "east_curve": 2500, "north_main": 1500, "north_bypass": 1600, "south_main": 1500,
               "south_bypass": 1600}

    def setUp(self):
        self.signals = tp.signals_of(OVAL)

    def test_a_missing_length_is_an_error(self):
        with self.assertRaisesRegex(tp.TrackError, "no measured length for .*west_curve"):
            tp.track_from_signals(self.signals, {})

    def test_two_trains_run_and_pass_in_every_direction(self):
        track = tp.track_from_signals(self.signals, self.LENGTHS)
        turnouts = {t: (t,) for t in ("T1", "T2", "T3", "T4")}
        for a, b in itertools.product((True, False), repeat=2):
            with self.subTest(a=a, b=b):
                cars = [ts.Car(n, cab, "freight", 12.0, [(s, f)], track.stop(s, f))
                        for n, cab, s, f in (("one", 645, "north_main", a), ("two", 3176, "south_main", b))]
                r = ts.Railway(track, self.signals, turnouts, cars, tp.Settings(**QUICK))
                r.run(600)
                self.assertEqual(r.unsafe, [])
                self.assertLess(r.longest_still, 200)
                self.assertGreater(min(c.run for c in r.cars), 200)

    def test_the_command_line_prints_a_plan_and_holds_without_sensors(self):
        snap = {"now": 0, "lengths_mm": self.LENGTHS, "halt": "",
                "trains": [{"name": "645", "cab": 645, "kind": "freight", "length_mm": 400, "head": ["north_main", True]}]}
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "snapshot.json"
            for extra, words in (({}, "hold"), ({"lengths_mm": {}}, "No traffic plan: no measured length")):
                path.write_text(json.dumps({**snap, **extra}), encoding="utf-8")
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    tp.main(["--layout", str(OVAL), "--snapshot", str(path)])
                self.assertIn(words, out.getvalue())


if __name__ == "__main__":
    unittest.main()
