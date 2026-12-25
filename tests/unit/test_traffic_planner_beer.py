"""Traffic planner, beer first: car first, the choice of the train, the loaded train at a delivery place, long trains
that take turns, and the gain of all this together. Everything runs on simulated trains; no device, no clock."""

from __future__ import annotations

import json
import unittest
from dataclasses import replace

from services.pi_services import traffic_planner as tp
from tests.unit import traffic_sim as ts
from tests.unit.test_traffic_planner import NAMES, QUICK, railway

BEERS = tuple(NAMES[:2])


def placed(places, settings=None, tested=(), **faults):
    """Trains standing where the test wants them: name -> (section, forward)."""
    track, signals, turnouts = ts.planned()
    cars = []
    for name, (section, forward) in places.items():
        cab, kind, length, line = ts.FULL[name]
        cars.append(ts.Car(name, cab, kind, length, [(section, forward)], track.stop(section, forward), line,
                           reverse_tested=name in tested))
    return ts.Railway(track, signals, turnouts, cars, settings or tp.Settings(**QUICK), **faults)


def at_loading(r, name, stage=tp.WITH_BEER, to="B"):
    """``name`` stands at the loading lift; with an order when ``stage`` is given."""
    car = next(c for c in r.cars if c.name == name)
    place, x = r.track.loading[0]
    forward = car.path[-1][1]
    car.path, car.head = [(place, forward)], (x if forward else r.track.length[place] - x) + car.length / 2
    car.seen, car.offset, car.covers = car.path[-1], car.head, r.under(car)
    if stage is not None:
        r.orders.append(tp.Order(1, to, r.now, name, stage))
    return car


class CarFirst(unittest.TestCase):
    """A beer train at loading faces away from the wellness room: with its car first it is there at once."""

    def ride(self, tested, **faults):
        r = placed({"BEER-01": ("WT", False)}, tested=tested, **faults)
        return r, at_loading(r, "BEER-01")

    def test_a_tested_train_leaves_with_the_shorter_way_ahead_and_never_fast(self):
        r, car = self.ride(BEERS)
        fastest = 0.0
        while r.orders and r.now < 900:
            r.step()
            if car.car_first:
                fastest = max(fastest, r.last.advice[car.name].mph)
        self.assertEqual((r.unsafe, car.turned, list(r.delivered)), ([], 1, [1]))
        self.assertGreater(fastest, 10)
        self.assertLessEqual(fastest, r.planner.settings.car_first_mph)
        slow, other = self.ride(())
        slow.run(900, until_delivered=True)
        self.assertEqual((slow.unsafe, other.turned, list(slow.delivered)), ([], 0, [1]))
        self.assertLess(r.delivered[1] + 30, slow.delivered[1])

    def test_no_train_is_ever_asked_without_its_test_or_with_the_setting_off(self):
        for tested, settings in (((), tp.Settings(**QUICK)), (BEERS, tp.Settings(car_first=False, **QUICK))):
            r = placed({"BEER-01": ("WT", False)}, settings, tested)
            at_loading(r, "BEER-01")
            for _ in range(200):
                r.step()
                self.assertIsNone(r.last.advice["BEER-01"].turn_round)

    def test_it_holds_until_its_report_shows_the_new_direction(self):
        r, car = self.ride(BEERS, reverse_time=1e9)
        r.run(60)
        advice = r.last.advice[car.name]
        self.assertEqual((car.run, advice.go, advice.turn_round), (0.0, False, ("WT", True)))
        self.assertEqual([q for q in r.last.queue[car.name] if q.granted], [])
        self.assertTrue(any("a person must look" in n for n in r.notices), r.notices)
        car.reverse_tested = False                          # the person decides against it: it goes the way it stands
        r.run(900, until_delivered=True)
        self.assertEqual((r.unsafe, car.turned, list(r.delivered)), ([], 0, [1]))

    def test_the_request_survives_a_report_that_makes_no_sense(self):
        r, car = self.ride(BEERS, reverse_time=1e9)
        r.run(5)
        snap = r.snapshot()
        for change in ({"length": 0.0}, {"head": None}):
            bad = r.planner.propose(replace(snap, trains=(replace(snap.trains[0], **change),)), r.last, r.permission(snap))
            self.assertFalse(bad.advice[car.name].go)
            self.assertIsNone(bad.advice[car.name].turn_round)
            good = r.planner.propose(snap, bad, r.permission(snap))
            self.assertEqual((dict(good.faults), good.advice[car.name].turn_round), ({}, ("WT", True)))

    def test_a_change_of_direction_nobody_asked_for_holds_all(self):
        r = placed({"BEER-01": ("WT", True), "FREIGHT-01": ("NM", True)}, tested=BEERS)
        r.run(3)
        snap = r.snapshot()
        trains = (replace(snap.trains[0], head=("WT", False)),) + snap.trains[1:]
        p = r.planner.propose(replace(snap, trains=trains), r.last, r.permission(snap))
        self.assertIn("no permission to be", p.faults["BEER-01"])
        self.assertFalse(any(a.go for a in p.advice.values()))

    def test_it_is_not_asked_while_the_lift_works_a_person_holds_it_or_all_hold(self):
        r, car = self.ride(BEERS, reverse_time=1e9)
        r.orders = [tp.Order(1, "B", 0.0, car.name, tp.LOADING, r.now + 45)]
        r.run(40)
        self.assertEqual((r.last.advice[car.name].reason, r.last.advice[car.name].turn_round), ("loading", None))
        self.assertFalse(any("a person must look" in n for n in r.notices))
        r.orders = [tp.Order(1, "B", 0.0, car.name, tp.WITH_BEER)]
        r.run(3)
        self.assertEqual(r.last.advice[car.name].turn_round, ("WT", True))
        snap = r.snapshot()
        held = replace(snap, trains=(replace(snap.trains[0], stopped_by_hand=True),))
        self.assertIsNone(r.planner.propose(held, r.last, r.permission(snap)).advice[car.name].turn_round)
        gate = r.permission(snap)
        gate = tp.RightOfWayGate(r.track, r.signals, snap.trains, gate.occupancy, gate.turnouts, gate.ir_clear, halt="HALT: test")
        p = r.planner.propose(snap, r.last, gate)
        self.assertEqual((p.advice[car.name].turn_round, p.load_ahead), (None, ""))

    def test_a_train_that_runs_car_first_without_its_test_holds(self):
        r, car = self.ride(())
        car.car_first = True
        r.run(20)
        self.assertEqual((car.run, r.last.advice[car.name].go), (0.0, False))
        self.assertIn("reversing test", r.last.advice[car.name].reason)

    def test_car_first_is_never_fast_whatever_the_train(self):
        # a long train runs at 30 scale mph where the track allows it, but not when it is reported as running car first
        fastest = {}
        for car_first in (False, True):
            r = railway(">>>>", 3)
            car = next(c for c in r.cars if c.name == "FREIGHT-01")
            car.car_first = car.reverse_tested = car_first
            fastest[car_first] = 0.0
            while r.now < 400 and not r.unsafe:
                r.step()
                fastest[car_first] = max(fastest[car_first], r.last.advice[car.name].mph)
            self.assertEqual(r.unsafe, [])
        self.assertGreater(fastest[False], 25)
        self.assertGreater(fastest[True], 10)
        self.assertLessEqual(fastest[True], tp.Settings().car_first_mph)


class WhichTrain(unittest.TestCase):
    """One beer train stands loaded at D, the other one empty at loading."""

    def choose(self, to, **settings):
        r = placed({"BEER-01": ("SM", True), "BEER-02": ("WT", True)}, tp.Settings(loaded_at="D", **QUICK, **settings))
        r.cars[0].head, r.cars[0].loaded = 150 + r.cars[0].length / 2, True
        r.cars[0].offset, r.cars[0].covers = r.cars[0].head, r.under(r.cars[0])
        at_loading(r, "BEER-02", None)
        r.run(3)
        r.order(1, to)
        r.run(25)
        return r

    def test_the_whole_plan_decides(self):
        r = self.choose("D")
        self.assertEqual(r.orders[0].train, "BEER-01")
        r.run(300, until_delivered=True)
        self.assertLess(r.delivered[1], 75)                 # it stood there with the can: only the lift is left
        self.assertEqual(self.choose("B").orders[0].train, "BEER-02")

    def test_without_the_choice_by_plan_the_nearest_to_loading_gets_it(self):
        self.assertEqual(self.choose("D", choose_by_plan=False).orders[0].train, "BEER-02")

    def test_the_search_is_wider_while_a_beer_is_on_order(self):
        r = placed({"BEER-01": ("WT", True), "FREIGHT-01": ("NM", True)}, tp.Settings(beam=4, depth=6, beam_open=9))
        r.run(2)
        self.assertEqual({given.beam for _, given, _ in self.asked(r)}, {4})
        r.order(1, "B")
        self.assertEqual({given.beam for _, given, _ in self.asked(r)}, {9})

    @staticmethod
    def asked(r):
        for _ in range(60):
            r.step()
            if r.planner._answers:
                return list(r.planner._answers)
        raise AssertionError("nothing was planned")

    def test_an_order_to_a_place_this_track_does_not_reach_is_left_out(self):
        r = placed({"BEER-01": ("WT", True)})
        r.order(1, "N")                                     # Nelson is not open in this phase
        r.run(3)
        self.assertIn("no delivery place N", r.last.left_out[1])
        self.assertNotIn(1, r.last.assigned)


class LoadedAhead(unittest.TestCase):
    def test_it_is_off_by_default(self):
        self.assertEqual(tp.Settings().loaded_at, "")
        r = railway("><><", 7, tested=BEERS)
        for _ in range(400):
            r.step()
            self.assertEqual((r.last.load_ahead, r.last.ahead), ("", ""))

    def test_a_train_loads_and_waits_at_the_delivery_place(self):
        r = placed({"BEER-01": ("WT", True), "BEER-02": ("N2", True)}, tp.Settings(loaded_at="D", **QUICK), BEERS)
        at_loading(r, "BEER-01", None)
        r.run(900)
        ahead = next(c for c in r.cars if c.name == r.last.ahead)
        self.assertEqual((r.unsafe, ahead.loaded, ahead.path[-1][0], ahead.v), ([], True, "SM", 0.0))
        self.assertEqual(r.last.load_ahead, "")             # one can ahead, not two
        r.order(1, "D")
        r.run(300, until_delivered=True)
        self.assertLess(r.delivered[1], 75)

    def test_nothing_is_loaded_ahead_with_one_beer_train(self):
        r = placed({"BEER-01": ("WT", True)}, tp.Settings(loaded_at="D", **QUICK))
        at_loading(r, "BEER-01", None)
        r.run(60)
        self.assertEqual((r.last.load_ahead, r.cars[0].loaded), ("", False))


class LongTrains(unittest.TestCase):
    BERTHS = {"BEER-01": ("WT", True), "FREIGHT-01": ("NS", True), "PASS-01": ("NM", False)}

    def passes(self, lap_every):
        """How often each long train went through the wellness room in 40 minutes, and whose turn it was, in order."""
        r = placed({n: p for n, p in self.BERTHS.items() if n != "BEER-01"}, tp.Settings(lap_every=lap_every, **QUICK))
        count, inside, turns = {c.name: 0 for c in r.cars}, set(), []
        for _ in range(2400):
            r.step()
            if not turns or turns[-1] != r.last.relay.turn:
                turns.append(r.last.relay.turn)
            now = {c.name for c in r.cars if any(s == "WE" for s, _ in c.path)}
            for name in now - inside:
                count[name] += 1
            inside = now
        self.assertEqual(r.unsafe, [])
        return count, turns

    def test_they_take_turns_and_the_way_of_the_beer_is_free_more_often(self):
        rest, turns = self.passes(900)
        steady, nobody = self.passes(0)
        self.assertGreaterEqual(len(turns), 3)              # the turn goes to and fro
        self.assertEqual(nobody, [""])
        self.assertGreaterEqual(min(rest.values()), 1)      # none is left out
        self.assertLess(sum(rest.values()), .75 * sum(steady.values()), (rest, steady))

    def laps_planned(self, standing, orders, **settings):
        r = placed(self.BERTHS, tp.Settings(lap_every=0, **QUICK, **settings))
        snap = r.snapshot()
        trains = tuple(replace(t, standing=standing) for t in snap.trains)
        order = tp.Order(1, "B", 0.0, "BEER-01", tp.LOADING if orders else tp.UNLOADING, 900.0)
        snap = replace(snap, trains=trains, orders=(order,))
        r.planner.propose(snap, None, tp.Permission())
        return {x.name: x.lap for _, given, _ in r.planner._answers for x in given.runners if x.long}

    def test_no_lap_begins_while_a_beer_is_on_order_unless_it_has_stood_very_long(self):
        self.assertEqual(self.laps_planned(100, True), {"FREIGHT-01": False, "PASS-01": False})
        self.assertEqual(self.laps_planned(100, False), {"FREIGHT-01": True, "PASS-01": True})
        self.assertEqual(self.laps_planned(1501, True), {"FREIGHT-01": True, "PASS-01": True})
        self.assertEqual(self.laps_planned(100, True, laps_wait=False), {"FREIGHT-01": True, "PASS-01": True})

    def test_an_order_without_any_beer_train_stops_nobody(self):
        r = placed({n: p for n, p in self.BERTHS.items() if n != "BEER-01"}, tp.Settings(lap_every=600, **QUICK))
        r.order(1, "B")
        r.run(900)
        self.assertGreater(sum(c.run for c in r.cars), 500)

    def test_one_stopped_by_hand_does_not_keep_the_other_from_its_laps(self):
        r = placed(self.BERTHS, tp.Settings(lap_every=600, **QUICK))
        r.run(2)
        turn = next(c for c in r.cars if c.name == r.last.relay.turn)
        turn.hand_until = 1e9
        r.run(5)
        self.assertNotEqual(r.last.relay.turn, turn.name)

    def test_the_track_under_the_tail_of_a_long_train_is_not_planned_as_free(self):
        """It stands where it does not fit, over four sections. The page once planned the wellness room as free at once."""
        track = ts.planned()[0]
        fixed = (("WE", True), ("E1", True), ("CM", True), ("E2", True), ("NW", True))
        before = sum(track.length[s] for s, _ in fixed[:-1])
        long = tp.Runner("long", 214.6564, fixed, before + track.stop("NW", True), (), True, 0, 30, .25, .7, long=True)
        goal = tp.Goal("WE", {True: 43, False: 61}, 45, 1)
        beer = tp.Runner("beer", 18, (("WT", True),), 41, ("WT0",), True, 0, 30, 2, 2, (goal,))
        plan = tp.Search(tp.Movements(track)).plan(tp.SearchInput((long, beer), orders=1, first=(1, "WE")))
        self.assertEqual(plan.moves[0].train, 0)
        # the tail has at least this far to go before it is out of the wellness room
        still = track.length["WE"] - (long.head - long.length)
        self.assertGreater(still, 50)
        self.assertGreater(plan.done[1] - 45, still / (30 * track.speed))


class AtTheLift(unittest.TestCase):
    def test_a_beer_train_with_a_wrong_speed_finds_its_stop(self):
        """The estimate says it is there; the beam does not see it. It creeps on, or goes round again when it is past."""
        for error in (.75, .9, 1.1, 1.3):
            for forward in (True, False):
                with self.subTest(error=error, forward=forward):
                    r = placed({"BEER-01": ("S1", forward)})
                    r.cars[0].error = error
                    r.order(1, "B")
                    r.run(1500, until_delivered=True)
                    self.assertEqual((r.unsafe, list(r.delivered)), ([], [1]))

    def test_a_train_just_past_the_lift_does_not_wait_there_for_ever(self):
        r = placed({"BEER-01": ("WT", True)})
        car = at_loading(r, "BEER-01", None)
        car.head += 5
        car.offset, car.covers = car.head, r.under(car)
        r.order(1, "B")
        r.run(900, until_delivered=True)
        self.assertEqual((r.unsafe, list(r.delivered)), ([], [1]))


    def test_a_creeping_train_stops_when_the_turnout_ahead_shows_it(self):
        """The drive side should hold a stop point there. This is for the day it does not."""
        r = placed({"BEER-01": ("WT", True)})
        at_loading(r, "BEER-01", tp.TO_LOADING)
        snap = r.snapshot()
        creeping = replace(snap.trains[0], at_place=False, running=True, since_seen=1.0)
        p = r.planner.propose(replace(snap, trains=(creeping,)), None, r.permission(snap))
        self.assertEqual((p.advice["BEER-01"].go, p.advice["BEER-01"].mph), (True, 2.0), p.advice)
        ahead = next(iter(r.planner._names(("WT", True), ())))
        past = replace(creeping, since_seen=6.0, covers=creeping.covers | {ahead})
        p = r.planner.propose(replace(snap, now=1.0, trains=(past,)), p, r.permission(snap))
        self.assertFalse(p.advice["BEER-01"].go, p.advice)


class AnyFreeWay(tp.Permission):
    """Says yes to every way there is. The planner still lets no train into track that another one holds or needs first.
    It stands for a right_of_way that takes the planner's order of trains (the proposals in docs/traffic-planner.md)."""

    def __init__(self, track, signals):
        self.track, self.topo = track, tp.rw.Topology(signals)

    def ask(self, name, start, to):
        way = next((r for r in self.topo.routes(start[0], self.track.leaving(start)) if r.block == to[0]), None)
        return tp.Answer(way is not None, "", way.needs if way else ())

    ahead = ask


class Gain(unittest.TestCase):
    """The same trains, places and orders with the first rules and with the new ones. The large numbers are in
    docs/traffic-planner.md; this only makes sure that the gain does not get lost."""

    def minutes(self, first, asks, mix):
        """Minutes for two beers, one after the other, to D and B."""
        track, signals, turnouts = ts.planned("bd", first)
        search = dict(beam=6, depth=8, beam_open=12)
        settings = tp.Settings(**{**tp.FIRST_RULES, **search}) if first else tp.Settings(loaded_at="D", **search)
        cars = ts.cars(track, dict(zip(NAMES, (c == ">" for c in mix))), 5, signals=signals, tested=() if first else BEERS,
                       lines={"FREIGHT-01": "whole"})
        r = ts.Railway(track, signals, turnouts, cars, settings, gate=None if asks else AnyFreeWay(track, signals))
        r.run(600)
        for number, place in enumerate("DB", 1):
            r.run(600)
            r.order(number, place)
            r.run(1800, until_delivered=True)
        self.assertEqual((r.unsafe, len(r.delivered)), ([], 2))
        return sum(r.delivered.values()) / 60

    def test_with_right_of_way_as_it_is(self):
        first, now = (self.minutes(x, True, "<><>") for x in (True, False))
        self.assertLess(now, .7 * first, (first, now))

    def test_with_a_right_of_way_that_takes_the_order_of_the_plan(self):
        first, now = (self.minutes(x, False, ">><<") for x in (True, False))
        self.assertLess(now, .6 * first, (first, now))
        self.assertLess(now, 5)


class PlainWords(unittest.TestCase):
    def test_the_new_wishes_are_in_the_plain_data(self):
        r = placed({"BEER-01": ("WT", False), "BEER-02": ("N2", True)}, tp.Settings(loaded_at="D", **QUICK), BEERS, reverse_time=1e9)
        at_loading(r, "BEER-01")
        r.run(5)
        data = json.loads(json.dumps(r.last.as_dict()))
        self.assertEqual(data["trains"]["BEER-01"]["turn_round"], ["WT", True])
        self.assertIn("load_ahead", data["stands_by"])
        self.assertTrue(any("other end first" in line for line in tp.describe(r.last)))

    def test_settings_that_make_no_sense_are_refused(self):
        for bad in ({"car_first_mph": 0}, {"lap_every": -1}, {"beam_open": 0}, {"long_top": float("nan")}):
            with self.assertRaises(ValueError):
                tp.Settings(**bad)


if __name__ == "__main__":
    unittest.main()
