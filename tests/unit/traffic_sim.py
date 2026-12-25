"""A small railway for the traffic planner tests: trains with real lengths on the planned full-size layout or on
the test oval, detectors with faults, and checks that nothing unsafe ever happens. Not a test itself.

The planner never sees the exact positions kept here. It gets what the real layout can tell: which
detectors show a train, when a head was last seen, and the distance worked out from the speed steps, which is
wrong by ``error`` here. right_of_way is asked for every move through the planner's RightOfWayGate.

What it takes for granted: a train stops by itself at the end of the last block it may use, as with a stop point
there that the drive side holds. The real layout has none yet. ``end_stops=False`` takes them away: then a train stops
where the ESTIMATE says, and with a wrong speed it can run past."""

from __future__ import annotations

import functools
import json
import math
import pathlib
import random
from dataclasses import dataclass, field, replace
from typing import Dict, List, Mapping, Optional, Sequence, Set, Tuple

from services.pi_services import link_signals as sig
from services.pi_services import traffic_planner as tp

DATA = pathlib.Path(__file__).resolve().parents[1] / "data" / "planned-full-size"


@functools.lru_cache(maxsize=None)
def planned(config: str = "bd", first: bool = False) -> Tuple[tp.Track, sig.Track, Dict[str, Tuple[str, ...]]]:
    """(track, signals, name -> turnouts) of the PLANNED full-size layout. Not a built track. ``first``: as the first
    version of the planner knew it, for ``tp.FIRST_RULES``."""
    raw = json.loads((DATA / "track.json").read_text(encoding="utf-8"))
    track = tp.Track.from_dict({**raw, **raw["configs"][config]})
    if first:
        track = replace(track, cost_long={"SM": 14, "SS": 0}, fast_long=frozenset(), rest=(), lap="")
    turnouts = sorted({p.split(".")[0] for pair in raw["connections"] for p in pair if p.split(".")[1] not in "AB"})
    blocks = [s for s in track.length if track.solid(s)]
    signals = sig.parse_signals({"connections": raw["connections"]}, blocks, turnouts)
    of = {n: (n,) for n in turnouts}
    of.update({k: tuple(v) for k, v in raw["turnouts_of"].items()})
    return track, signals, of


@functools.lru_cache(maxsize=None)
def _planner(track_signals: "Pair") -> tp.TrafficPlanner:
    return tp.TrafficPlanner(track_signals.track, tp.Settings(), track_signals.signals)


class Pair:
    """A track and its signals, compared by identity: what is worked out about a track is shared by the tests."""

    def __init__(self, track: tp.Track, signals: Optional[sig.Track]) -> None:
        self.track, self.signals = track, signals

    def __hash__(self) -> int:
        return hash((id(self.track), id(self.signals)))

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Pair) and self.track is other.track and self.signals is other.signals


def planner(track: tp.Track, signals: Optional[sig.Track], settings: tp.Settings) -> tp.TrafficPlanner:
    out = tp.TrafficPlanner(track, settings)
    known = _planner(Pair(track, signals))
    out.plain, out.movements = known.plain, known.movements
    return out


@dataclass
class Car:
    """One train as it really is."""

    name: str
    cab: int
    kind: str
    length: float
    path: List[tp.Step]
    head: float                                # in path[-1]
    line: str = "whole"
    error: float = 1.0                         # real speed / the speed the speed steps promise
    may_turn: bool = False
    v: float = 0.0
    hand_until: float = -1.0
    seen: Optional[tp.Step] = None
    offset: float = 0.0
    since: float = 0.0
    standing: float = 0.0
    longest: float = 0.0
    run: float = 0.0
    laps: int = 0
    todo: List[tp.Step] = field(default_factory=list)
    due: Optional[Tuple[float, tp.Step, float, int, float]] = None     # a detection still to be reported
    covers: Set[str] = field(default_factory=set)
    entered: int = 0                           # sections entered so far, and how many of them when last seen
    seen_at: int = 0
    reverse_tested: bool = False
    car_first: bool = False
    turned: int = 0                            # how often it has changed direction where it stood
    reverse_at: Optional[float] = None         # it is being set to run the other end first; done then
    loaded: bool = False
    loading_until: Optional[float] = None

    @property
    def accel(self) -> float:
        return 2.0 if self.length < 60 else .5


class Railway:
    def __init__(self, track: tp.Track, signals: sig.Track, turnouts_of: Mapping[str, Sequence[str]], cars: Sequence[Car],
                 settings: tp.Settings = tp.Settings(), seed: int = 1, miss: float = 0.0, slow: float = 0.0,
                 gate: Optional[object] = None, throw_time: float = 0.0, dead: Sequence[str] = (), end_stops: bool = True,
                 reverse_time: float = 1.0) -> None:
        self.track, self.signals, self.of, self.cars = track, signals, dict(turnouts_of), list(cars)
        self.planner = planner(track, signals if gate is None else None, settings)
        self.random, self.miss, self.slow, self.gate = random.Random(seed), miss, slow, gate
        self.throw_time, self.end_stops, self.reverse_time = throw_time, end_stops, reverse_time
        self.stood: Dict[int, float] = {}                       # order -> seconds its beer stood, not counting the lifts
        self.dead = frozenset(dead)                             # detectors that never show a train
        self.throwing: Dict[str, Tuple[str, float]] = {}        # turnout -> (position, when it is confirmed)
        self.now, self.last = 0.0, None                         # type: float, Optional[tp.Proposal]
        self.points: Dict[str, Optional[str]] = {t: None for row in self.of.values() for t in row if t in self._turnouts()}
        self.orders: List[tp.Order] = []
        self.delivered: Dict[int, float] = {}
        self.meets: Tuple = ()
        self.notices: List[str] = []
        self.unsafe: List[str] = []
        self.refusals = self.turns = self.opposed = self.two = 0
        self.still = self.longest_still = 0.0
        self.ir_blind: Set[str] = set()
        for car in self.cars:
            car.seen, car.offset, car.since = car.path[-1], car.head, 0.0
            car.covers = self.under(car)

    def _turnouts(self) -> Set[str]:
        return {p.owner for p in self.signals.peers if p.owner not in self.signals.blocks}

    def under(self, car: Car) -> Set[str]:
        far = sum(self.track.length[s] for s, _ in car.path[:-1]) + car.head
        return tp._under(self.track, car.path, far - car.length - 1, far)

    def order(self, number: int, to: str) -> None:
        self.orders.append(tp.Order(number, to, self.now))

    def report(self, car: Car) -> tp.TrainReport:
        detected = frozenset(n for n in car.covers if n in self.signals.blocks or n in self.of or n.endswith("0")) - self.dead
        order = next((o for o in self.orders if o.train == car.name), None)
        at = False
        if order is not None and not order.stage % 2:
            g = self._place(car, order)
            at = car.path[-1][0] == g.section and abs(car.head - g.at[car.path[-1][1]]) < 2
        return tp.TrainReport(car.name, car.cab, car.kind, car.length, car.seen, detected, tuple(car.path[:-1]), car.offset,
                              car.since, car.v > 0, self.now < car.hand_until, car.line, car.may_turn, False, at,
                              car.standing, car.run, 1.0, 30.0, car.accel, 2 * car.accel,
                              reverse_tested=car.reverse_tested, car_first=car.car_first, loaded=car.loaded,
                              loading_until=car.loading_until)

    def _place(self, car: Car, order: tp.Order) -> tp.Goal:
        place = self.track.loading[0] if order.stage == tp.TO_LOADING else self.track.unloading[order.to]
        half = car.length / 2
        n = self.track.length[place[0]]
        return tp.Goal(place[0], {True: place[1] + half, False: n - place[1] + half}, 0, 0)

    def snapshot(self) -> tp.Snapshot:
        return tp.Snapshot(self.now, tuple(self.report(c) for c in self.cars), tuple(self.orders))

    def permission(self, snap: tp.Snapshot) -> tp.Permission:
        if self.gate is not None:
            return self.gate
        busy = set().union(*(c.covers for c in self.cars)) - self.dead
        names = {b: {n for p in self.track.pieces[b] if not p.points for n in p.names} for b in self.signals.blocks}
        occupancy = {b: tp.rw.OCCUPIED if names[b] & busy else tp.rw.CLEAR for b in self.signals.blocks}
        clear = {t: name not in busy and t not in self.ir_blind for name, row in self.of.items() for t in row}
        return tp.RightOfWayGate(self.track, self.signals, snap.trains, occupancy, self.points, clear,
                                 [o.train for o in self.orders if o.train], self.meets, "")

    def step(self, dt: float = 1.0) -> None:
        snap = self.snapshot()
        gate = self.permission(snap)
        before = self.last
        self.last = self.planner.propose(snap, self.last, gate)
        self.meets = getattr(gate, "meets", ())
        self.notices += self.last.notices
        self.refusals += len(set(self.last.refused) - set(before.refused if before else ()))
        self.orders = [o if o.train or o.number not in self.last.assigned else self.given(o) for o in self.orders]
        busy = {c.name: c.covers for c in self.cars}
        for car in self.cars:                                   # turnouts, only as wanted and never under a train
            for turnout, position in self.last.advice[car.name].points:
                if self.points[turnout] != position and self.throwing.get(turnout, ("",))[0] != position:
                    name = next(n for n, row in self.of.items() if turnout in row)
                    if any(name in c for c in busy.values()):
                        self.unsafe.append(f"{self.now}: {turnout} thrown under a train for {car.name}")
                    self.points[turnout] = None                 # moving: not confirmed until throw_time has passed
                    self.throwing[turnout] = (position, self.now + self.throw_time)
        for turnout, (position, at) in list(self.throwing.items()):
            if self.now >= at:
                self.points[turnout] = position
                del self.throwing[turnout]
        moved = False
        for car in self.cars:
            moved |= self.drive(car, self.last.advice[car.name], dt)
            self.other_end(car, self.last.advice[car.name])
        for o in self.orders:
            car = next((c for c in self.cars if c.name == o.train), None)
            if car is None or car.v == 0 and o.ready_at is None and not self.report(car).at_place:
                self.stood[o.number] = self.stood.get(o.number, 0.0) + dt
        for i, a in enumerate(self.cars):
            for b in self.cars[:i]:
                both = {n for n in a.covers & b.covers if n not in ("JA", "JB", "JC")}
                if both:
                    self.unsafe.append(f"{self.now}: {a.name} and {b.name} both on {sorted(both)}")
        self.serve(dt)
        self.now += dt
        self.still = 0.0 if moved or any(o.ready_at is not None for o in self.orders) else self.still + dt
        self.longest_still = max(self.longest_still, self.still)
        ways = [c.path[-1][1] for c in self.cars]
        self.opposed += dt * (True in ways and False in ways)
        self.two += dt * (ways.count(True) >= 2 and ways.count(False) >= 2)

    def given(self, o: tp.Order) -> tp.Order:
        """The order goes to a train; one that is loaded, or being loaded, ahead of it starts from there."""
        car = next(c for c in self.cars if c.name == self.last.assigned[o.number])
        stage, ready = (tp.WITH_BEER, None) if car.loaded else (tp.TO_LOADING, None) if car.loading_until is None else (
            tp.LOADING, car.loading_until)
        car.loaded, car.loading_until = False, None
        return tp.Order(o.number, o.to, o.placed_at, car.name, stage, ready)

    def other_end(self, car: Car, advice: tp.Advice) -> None:
        """The drive side sets a standing train to run with its other end first, as asked, and reports it after a while."""
        if advice.turn_round is None:
            car.reverse_at = None
            return
        if car.reverse_at is None:
            car.reverse_at = self.now + self.reverse_time
        if self.now < car.reverse_at:
            return
        if car.v or not car.reverse_tested or len(car.covers) != 1 or advice.turn_round != (car.path[-1][0], not car.path[-1][1]):
            self.unsafe.append(f"{self.now}: {car.name} was turned round where it must not be")
            return
        n = self.track.length[car.path[-1][0]]
        car.path, car.head = [advice.turn_round], n - (car.head - car.length)
        car.car_first, car.turned, car.reverse_at = not car.car_first, car.turned + 1, None
        car.seen, car.offset, car.since, car.seen_at, car.due = car.path[-1], car.head, 0.0, car.entered, None

    def bend(self, car: Car) -> float:
        """The share of the speed allowed by the sharpest bend under the train."""
        low, left, at = 1.0, car.length, car.head
        for section, forward in reversed(car.path):
            curve, n = self.track.curve[section], self.track.length[section]
            y = at
            while y >= 0 and left > 0:
                low = min(low, curve[min(len(curve) - 1, int(y if forward else n - y))])
                y, left = y - 8, left - 8
            k = car.path.index((section, forward))
            at = y + self.track.length[car.path[k - 1][0]] if k else 0.0
            if left <= 0:
                break
        return low

    def drive(self, car: Car, advice: tp.Advice, dt: float) -> bool:
        track, k = self.track, self.track.speed
        steps = [r.step for r in advice.reservations if r.granted]
        if advice.until != self.last.paths[car.name][-1]:       # only as far as it may go at this moment
            steps = steps[:len(steps) - steps[::-1].index(advice.until)] if advice.until in steps else steps
        elif not (steps and car.entered > car.seen_at):
            steps = []
        # the reservations start after the block the planner last saw the head in; this train may be further on
        car.todo = steps[car.entered - car.seen_at:]
        section, forward = car.path[-1]
        ends = advice.stop_at
        rest = [car.path[-1]] + car.todo
        far = sum(track.length[s] for s, _ in rest[:-1])
        if ends is not None and ends[0] == rest[-1][0]:
            room = far + ends[1] - car.head
        else:
            room = far + track.stop(*rest[-1]) - car.head
        order = next((o for o in self.orders if o.train == car.name and not o.stage % 2), None)
        if order is not None and rest == [car.path[-1]] and self._place(car, order).section == rest[0][0]:
            at = self._place(car, order).at[rest[0][1]]         # the beam at the lift stops it there, wherever KITT thinks it is
            room = at - car.head if car.head <= at + 1 else track.stop(*rest[0]) - car.head
        if not self.end_stops:                                  # it brakes for where the estimate says it is
            room = max(0.0, (room + car.head) - (car.offset + car.since if car.entered == car.seen_at else car.head)) * car.error
        brake = 2 * car.accel * k
        want = min(advice.mph * k * car.error * self.bend(car), math.sqrt(2 * brake * max(0.0, room))) if advice.go and room > .3 else 0.0
        if self.now < car.hand_until:
            want = 0.0
        # a train cannot stop at once: a hold in the middle of a run is braked for
        car.v = min(want, car.v + car.accel * k * dt) if want >= car.v else max(want, car.v - 3 * brake * dt)
        d = min(car.v * dt, max(0.0, room))
        if d <= 0:
            car.v = 0.0
            car.standing += dt
            car.longest = max(car.longest, car.standing)
        else:
            car.standing = 0.0
            car.head += d
            car.run += d
            car.since += d / car.error
        while car.head > track.length[car.path[-1][0]]:
            if not car.todo:
                self.unsafe.append(f"{self.now}: {car.name} ran past its permission in {car.path[-1][0]}")
                car.head = track.length[car.path[-1][0]]
                break
            last = car.path[-1]
            car.head -= track.length[last[0]]
            car.path.append(car.todo.pop(0))
            car.entered += 1
            if car.path[-1][0] == "UT":
                car.laps += 1
            if last[1] != car.path[-1][1] and car.path[-1][0] == "WYE" or last[0] == "WYE":
                self.turns += last[0] == "WYE"
        while len(car.path) > 1 and sum(track.length[s] for s, _ in car.path[1:-1]) + car.head > car.length + 5:
            car.path.pop(0)
        car.covers = self.under(car)
        here = car.path[-1]
        if track.solid(here[0]) and (car.due is None or car.due[3] != car.entered) and car.entered != car.seen_at:
            first = next(p.a for p in track.along(here) if not p.points)
            if car.head >= first:
                self.passed(car, here)
                wait = self.random.uniform(0, self.slow)
                car.due = (self.now + (1e9 if self.random.random() < self.miss else wait), here, car.run - (car.head - first), car.entered, first)
        if car.due is not None and self.now >= car.due[0]:
            car.seen, car.offset, car.since = car.due[1], car.due[4], (car.run - car.due[2]) / car.error
            car.seen_at = car.due[3]
            car.due = None
        return d > 0

    def passed(self, car: Car, here: tp.Step) -> None:
        """Every turnout between two blocks must stand for the train that runs over it."""
        solid = [s for s in car.path if self.track.solid(s[0])]
        if len(solid) < 2:
            return
        start = solid[-2]
        way = next(r for r in tp.rw.Topology(self.signals).routes(start[0], self.track.leaving(start)) if r.block == here[0])
        for turnout, position in way.needs:
            if self.points[turnout] != position:
                self.unsafe.append(f"{self.now}: {car.name} ran over {turnout}, which was not set {position}")

    def place(self, car: Car) -> None:
        """A person says where the head of a train is."""
        solid = [s for s in car.path if self.track.solid(s[0])]
        if self.track.solid(car.path[-1][0]):
            car.seen, car.offset, car.since, car.seen_at, car.due = solid[-1], car.head, 0.0, car.entered, None

    def serve(self, dt: float) -> None:
        out = []
        for car in self.cars:                                   # a can loaded ahead of any order, as the planner wishes
            place, x = self.track.loading[0] if self.track.loading else ("", 0.0)
            middle = car.head - car.length / 2 if car.path[-1][1] else self.track.length[car.path[-1][0]] - car.head + car.length / 2
            if car.loading_until is not None and self.now >= car.loading_until:
                car.loaded, car.loading_until = True, None
            elif (self.last.load_ahead == car.name and car.loading_until is None and not car.loaded and car.v == 0
                  and car.path[-1][0] == place and abs(middle - x) < 2 and not any(o.train == car.name for o in self.orders)):
                car.loading_until = self.now + 45
        for o in self.orders:
            car = next((c for c in self.cars if c.name == o.train), None)
            if car is not None:
                if o.stage % 2:
                    if self.now >= o.ready_at:
                        if o.stage == tp.UNLOADING:
                            self.delivered[o.number] = self.now - o.placed_at
                            continue
                        o = tp.Order(o.number, o.to, o.placed_at, o.train, tp.WITH_BEER)
                elif car.v == 0 and self.report(car).at_place:
                    o = tp.Order(o.number, o.to, o.placed_at, o.train, o.stage + 1, self.now + 45)
            out.append(o)
        self.orders = out

    def run(self, seconds: float, until_delivered: bool = False) -> "Railway":
        end = self.now + seconds
        while self.now < end and not self.unsafe and not (until_delivered and not self.orders):
            self.step()
        return self


FULL = {"BEER-01": (645, "beer", 18.4673, "w"), "BEER-02": (688, "beer", 18.4673, "w"),
        "FREIGHT-01": (3176, "freight", 214.6564, "kitchen"), "PASS-01": (6313, "passenger", 207.2443, "whole")}


def cars(track: tp.Track, dirs: Mapping[str, bool], seed: int = 1, may_turn: Sequence[str] = (), errors: Mapping[str, float] = {},
         lines: Mapping[str, str] = {}, signals: Optional[sig.Track] = None, tested: Sequence[str] = ()) -> List[Car]:
    """The trains of the planned layout, placed at random where no jam can follow."""
    names = list(dirs)
    known = planner(track, signals, tp.Settings())
    order = sorted(names, key=lambda n: (tp.rw.priority_of(FULL[n][1]), -FULL[n][0]))
    ranks = [order.index(n) for n in names] if signals is not None else ()
    lengths, ways = [FULL[n][2] for n in names], [dirs[n] for n in names]
    states = sorted(known.movements.states(lengths, ways, ranks) or known.plain.states(lengths, ways))
    places = random.Random(seed).choice(states)
    out = []
    for n, place in zip(names, places):
        cab, kind, length, line = FULL[n]
        out.append(Car(n, cab, kind, length, [(place, dirs[n])], track.stop(place, dirs[n]), lines.get(n, line),
                       errors.get(n, 1.0), n in may_turn, reverse_tested=n in tested))
    return out
