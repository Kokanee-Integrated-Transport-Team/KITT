"""Traffic planner: plans ahead for all trains together, so that they run full laps, meet where they can pass
and a beer never waits for a train that could have kept out of its way. It only plans. Nothing here sends
anything, throws anything, opens a device, reads a clock or uses random numbers.

The order of control (docs/traffic-planner.md):

    traffic_planner   who goes where, in which order and when (this file)
    right_of_way      may this train go into this block now (never overridden: a refusal holds the train)
    dispatcher.py     checks and releases a command (dry run; another thing than this planner)
    EX-CSB1           the only authority for track power and motion

Do not mix this up with dispatcher.py: that is the gate that checks single commands.

What it knows. Only what the real layout can know: which sections a train covers (block detectors), when its
head was last seen at a known place (a block edge, an RFID reader, a lift beam), the measured running
times and the open orders. Where a train is between two detections is an estimate. It is used for times and
speeds, never to let a train go. Track behind a train is free only when its detectors are clear AND the
estimate says the tail is past: either one alone is not enough.

What is not understood holds. A report with nonsense in it, a train missing from the reports, a halt or an error
in here: every train holds, and each one still gets an answer.

How it plans. ``Search`` tries movements one after the other (a movement takes one train from a place where it
may stand to another one) and times each against all movements ranked before it, with the most promising
``beam`` part plans kept. A beer weighs far more than a lap. ``prove`` then checks the whole order without any
times: every train can finish its movements one after the other while all others stand, and the places they
end in are free of jams. So a late or slow train makes others wait, but it can never lock the layout up. A
plan without that proof is not used.

How it lets a train go. Each stretch of track has an order in which the planned trains get it. A train gets
the next block when no other train holds any of it, no train ranked earlier still needs it, and the
permission callback (right_of_way through ``RightOfWayGate``) says yes. Anything else is a hold with its
reason. A refusal also causes a new plan.

``Search`` is the same planner as the one in the KITT map page. tests/data/planned-full-size/cases.json
holds inputs and plans of the page, and the unit tests prove that both give the same plans.

Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import tomllib
from collections import deque
from dataclasses import dataclass, field, replace
from functools import cmp_to_key
from typing import Any, Callable, Dict, FrozenSet, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from services.pi_services import link_signals as sig
from services.pi_services import right_of_way as rw

INF = 1e9
UNITS_PER_M = 36.1               # one track unit is 27.7 mm, as on the map page
MPH_UNITS = 0.1853               # units per second at 1 scale mph (HO, 1:87.1)
Step = Tuple[str, bool]          # (section, forward)

PICKS_ROUTES, FIXED_ROUTES = "dispatcher picks routes", "fixed routes"
MODES = (PICKS_ROUTES, FIXED_ROUTES)
TO_LOADING, LOADING, WITH_BEER, UNLOADING = 0, 1, 2, 3          # the stages of a delivery


class TrackError(ValueError):
    """The track data is not a usable track."""


# -- the track ------------------------------------------------------------------------------

@dataclass(frozen=True)
class Piece:
    """A stretch of a section, from ``a`` to ``b``, and the names a train must hold to be on it."""

    a: float
    b: float
    names: Tuple[str, ...]
    points: bool = False         # a stretch at a turnout: no train may stop on it


@dataclass(frozen=True)
class Link:
    """From one standing place to the next: the sections on the way, the last one being the next place."""

    start: str
    forward: bool
    way: Tuple[Step, ...]
    turns: bool = False          # through the wye: the train runs the other way round afterwards

    @property
    def end(self) -> str:
        return self.way[-1][0]

    @property
    def end_forward(self) -> bool:
        return self.way[-1][1]


@dataclass(frozen=True)
class Track:
    """Sections, turnouts and lengths as plain data. "Forward" is one way round the layout, clockwise on the
    planned layout; no direction is the normal one."""

    length: Mapping[str, float]
    pieces: Mapping[str, Tuple[Piece, ...]]
    margin: Mapping[str, Tuple[float, float]]            # turnout lengths at the start and the end of a section
    links: Tuple[Link, ...]
    stand: Tuple[str, ...]                               # sections a train may stand in, if it fits
    curve: Mapping[str, Tuple[float, ...]]               # share of the speed along a section
    fast: FrozenSet[str] = frozenset()                   # sections every train leaves quickly
    speed: float = MPH_UNITS
    short_only: Mapping[str, float] = field(default_factory=dict)     # section -> longest train allowed in it
    loading: Tuple[Tuple[str, float], ...] = ()          # (section, place along it) of the loading lifts
    unloading: Mapping[str, Tuple[str, float]] = field(default_factory=dict)
    lines: Mapping[str, FrozenSet[str]] = field(default_factory=dict)  # line -> sections outside it
    line_cost: Mapping[str, Mapping[str, float]] = field(default_factory=dict)   # line -> section -> seconds
    cost: Mapping[str, float] = field(default_factory=dict)            # section -> seconds a detour there is worth
    cost_long: Mapping[str, float] = field(default_factory=dict)       # the same for long trains, instead
    a_ends: FrozenSet[str] = frozenset()                 # blocks a forward train leaves by end A (the others: B)
    planned: str = ""                                    # why this is not a built track; "" for a built one

    @staticmethod
    def from_dict(raw: Mapping[str, Any]) -> "Track":
        try:
            pieces = {s: tuple(Piece(c["a"], c["b"], tuple(c["r"]), bool(c.get("t"))) for c in cs)
                      for s, cs in raw["chunks"].items()}
            links = tuple(Link(x["a"], bool(x["d"]), tuple((s, bool(f)) for s, f in x["g"]), bool(x.get("w")))
                          for x in raw["links"])
            track = Track(dict(raw["len"]), pieces, {s: (e[1], e[3]) for s, e in raw["ends"].items()}, links,
                          tuple(raw["stand"]), {s: tuple(c) for s, c in raw["curve"].items()},
                          frozenset(raw.get("fast", ())), raw["speed"], dict(raw.get("short_only", {})),
                          tuple((s, x) for s, x in raw.get("loading", ())),
                          {k: (s, x) for k, (s, x) in raw.get("unloading", {}).items()},
                          {k: frozenset(v) for k, v in raw.get("lines", {}).items()},
                          dict(raw.get("line_cost", {})), dict(raw.get("cost", {})), dict(raw.get("cost_long", {})),
                          frozenset(raw.get("a_ends", ())), raw.get("planned", ""))
        except (KeyError, TypeError, ValueError, IndexError, AttributeError) as exc:
            raise TrackError(f"track data: {exc!r}") from exc
        for link in links:
            if link.start not in track.stand or link.end not in track.stand:
                raise TrackError(f"track data: a link from {link.start} to {link.end} does not join standing places")
        for section in track.stand:
            if section not in track.length or section not in pieces:
                raise TrackError(f"track data: {section} has no length or no pieces")
        return track

    def leaving(self, step: Step) -> str:
        """The end ("A" or "B") a train leaves the block by."""
        return "A" if (step[0] in self.a_ends) == step[1] else "B"

    def solid(self, section: str) -> bool:
        """Whether a section is a block of its own, not only a stretch at turnouts or the end of another block."""
        return any(not p.points and p.names[0] in (section, section + "0") for p in self.pieces[section])

    def limited(self, sections: Iterable[str]) -> "Track":
        """The same track with only ``sections`` open (a phase of the build)."""
        keep = set(sections)
        links = tuple(x for x in self.links if x.start in keep and all(s in keep for s, _ in x.way))
        return replace(self, links=links, stand=tuple(s for s in self.stand if s in keep),
                       loading=tuple(p for p in self.loading if p[0] in keep),
                       unloading={k: p for k, p in self.unloading.items() if p[0] in keep})

    def fits(self, section: str, length: float) -> bool:
        a, b = self.margin[section]
        return section in self.stand and self.length[section] - a - b >= length + 13

    def stop(self, section: str, forward: bool) -> float:
        """How far into ``section`` a head may go when the train stops there."""
        return self.length[section] - self.margin[section][1 if forward else 0] - 10

    def along(self, step: Step) -> List[Piece]:
        """The pieces of a section in running order, measured from where the train comes in."""
        section, forward = step
        if forward:
            return list(self.pieces[section])
        n = self.length[section]
        return [Piece(n - p.b, n - p.a, p.names, p.points) for p in reversed(self.pieces[section])]

    def joins(self) -> FrozenSet[Tuple[Step, Step]]:
        """Every pair of sections a train can run from one into the other."""
        out = set()
        for link in self.links:
            last = (link.start, link.forward)
            for step in link.way:
                out.add((last, step))
                last = step
        return frozenset(out)


def track_from_signals(signals: sig.Track, lengths_mm: Mapping[str, float], turnout_mm: float = 150.0) -> Track:
    """The planner's track for a layout folder: blocks and turnouts from its block_signals.toml. The lengths
    are not in the layout folder yet, so the caller gives them; a missing one is an error, never a guess.
    Forward is clockwise when the first block runs clockwise from A to B."""
    topo = rw.Topology(signals)
    missing = [b for b in signals.blocks if not lengths_mm.get(b, 0) > 0]
    if missing:
        raise TrackError("no measured length for " + ", ".join(missing))
    unit = UNITS_PER_M / 1000.0
    # which end is the far one when a train runs forward: followed from the first block through every route
    far: Dict[str, str] = {}
    for seed in signals.blocks:
        if seed in far:
            continue
        far[seed] = "B"
        todo = [seed]
        while todo:
            block = todo.pop()
            for route in topo.routes(block, far[block]):
                out = "B" if route.entered == "A" else "A"
                if route.block not in far:
                    far[route.block] = out
                    todo.append(route.block)
                elif far[route.block] != out:
                    raise TrackError(f"{route.block} can be entered both ways round: a turning loop is not supported here")
    length = {b: lengths_mm[b] * unit for b in signals.blocks}
    pieces: Dict[str, Tuple[Piece, ...]] = {}
    margin = {}
    for block in signals.blocks:
        ends = [signals.peers.get(sig.Port(block, e)) for e in (rw._other(far[block]), far[block])]
        names = [p.owner if p is not None and p.owner not in signals.blocks else "" for p in ends]
        cut = [turnout_mm * unit if n else 0.0 for n in names]
        n = length[block]
        if n - sum(cut) <= 0:
            raise TrackError(f"{block} is shorter than its turnouts")
        row = [Piece(0.0, cut[0], (names[0],), True)] if names[0] else []
        row.append(Piece(cut[0], n - cut[1], (block,)))
        if names[1]:
            row.append(Piece(n - cut[1], n, (names[1],), True))
        pieces[block] = tuple(row)
        margin[block] = (cut[0], cut[1])
    links = [Link(b, fwd, ((r.block, fwd),)) for b in signals.blocks for fwd in (True, False)
             for r in topo.routes(b, far[b] if fwd else rw._other(far[b]))]
    return Track(length, pieces, margin, tuple(links), tuple(signals.blocks),
                 {b: (1.0,) * (math.ceil(length[b]) + 1) for b in signals.blocks},
                 a_ends=frozenset(b for b in signals.blocks if far[b] == "A"))


# -- places without jams --------------------------------------------------------------------

@dataclass(frozen=True)
class Movement:
    """From one standing place to another one the train fits in."""

    to: str
    forward: bool
    via: Tuple[str, ...]
    way: Tuple[Step, ...]
    turns: bool
    level: int                   # how many standing places it passes on the way


class HouseRules:
    """The rules of right_of_way that decide who may go at all, known to the planner beforehand, so that it does not
    make plans right_of_way must refuse. They are the rules as they are, also where they cost a beer time:

    - no overtaking: a train waits while one going the same way is in any place it could run into next, also on the
      other track of a passing place or on a branch it does not take;
    - of two trains side by side in a passing place and going the same way, the one with the higher priority leaves
      first, and with equal priority the one with the higher loco number."""

    def __init__(self, track: Track, signals: sig.Track) -> None:
        self.track, self.topo = track, rw.Topology(signals)
        self._cache: Dict[Tuple[Step, ...], Tuple[FrozenSet[Step], FrozenSet[Step]]] = {}

    def _towards(self, block: str, gate: str, away: bool) -> Set[Step]:
        """Trains in the place of ``block`` heading for ``gate`` (or away from it)."""
        place = self.topo.section(self.topo.node(block))
        return {(b, f) for b in (place.tracks if place else (block,)) for f in (True, False)
                if (self.topo.gate(b, self.track.leaving((b, f))) != gate) == away}

    def on_way(self, start: Step, way: Tuple[Step, ...]) -> Tuple[FrozenSet[Step], FrozenSet[Step]]:
        """For a movement: (where another train holds it, where one holds it only if it ranks higher)."""
        key = (start,) + way
        if key not in self._cache:
            ahead: Set[Step] = set()
            beside: Set[Step] = set()
            for block, forward in [x for x in key if self.track.solid(x[0])][:-1]:
                end = self.track.leaving((block, forward))
                beside |= self._towards(block, self.topo.gate(block, end), False) - {(block, forward)}
                for route in self.topo.routes(block, end):
                    if self.topo.node(route.block) != self.topo.node(block):
                        ahead |= self._towards(route.block, self.topo.gate(route.block, route.entered), True)
            self._cache[key] = (frozenset(ahead), frozenset(beside))
        return self._cache[key]

    def allows(self, start: Step, way: Tuple[Step, ...], me: int, others: Iterable[Tuple[Step, int]]) -> bool:
        """``me`` and the rank of the others: the lower one goes first."""
        ahead, beside = self.on_way(start, way)
        return not any(at in ahead or at in beside and rank < me for at, rank in others)


class Movements:
    """All movements on a track, by train length. ``states`` tells which placings of all trains are free of
    jams: from there every train can go on, for ever. With ``rules`` it counts only what right_of_way allows."""

    def __init__(self, track: Track, rules: Optional[HouseRules] = None) -> None:
        self.track, self.rules = track, rules
        self.joins = track.joins()
        self._stand = frozenset(track.stand)
        self._next: Dict[Step, List[Link]] = {}
        self._moves: Dict[Tuple[float, str, bool], List[Movement]] = {}
        self._safe: Dict[Any, FrozenSet[Tuple[str, ...]]] = {}
        self._to_go: Dict[Any, Dict[Tuple[str, ...], int]] = {}
        self._ahead: Dict[Any, Dict[Tuple[str, ...], List[Tuple[int, Tuple[str, ...]]]]] = {}
        self.ids: Dict[str, int] = {}
        for pieces in track.pieces.values():
            for piece in pieces:
                for name in piece.names:
                    self.ids.setdefault(name, len(self.ids))
        self.profiles: Dict[Any, "_Profile"] = {}      # by exact inputs, so that sharing them changes no plan

    def next(self, section: str, forward: bool) -> List[Link]:
        """Where the track leads from a section to the next standing place, also from the middle of a movement."""
        key = (section, forward)
        if key not in self._next:
            seen: Set[Tuple[Step, ...]] = set()
            out: List[Link] = []
            for link in self.track.links:
                if section in self._stand:
                    way = link.way if (link.start, link.forward) == key else None
                else:
                    at = next((i for i, step in enumerate(link.way[:-1]) if step == key), None)
                    way = link.way[at + 1:] if at is not None else None
                if way is not None and way not in seen:
                    seen.add(way)
                    out.append(Link(section, forward, way, any(s == "WYE" for s, _ in way)))
            self._next[key] = out
        return self._next[key]

    def moves(self, length: float, section: str, forward: bool) -> List[Movement]:
        key = (length, section, forward)
        if key not in self._moves:
            out: List[Movement] = []

            def go(at: str, fwd: bool, via: Tuple[str, ...], way: Tuple[Step, ...], turns: bool, level: int) -> None:
                for link in self.next(at, fwd):
                    end = link.end
                    if turns and link.turns or end in via or length > self.track.short_only.get(end, INF):
                        continue
                    whole, turned, fit = way + link.way, turns or link.turns, self.track.fits(end, length)
                    if fit:
                        out.append(Movement(end, link.end_forward, via, whole, turned, level))
                    if end != section:
                        go(end, link.end_forward, via + (end,), whole, turned, level + (1 if fit else 0))

            go(section, forward, (), (), False, 0)
            self._moves[key] = out
        return self._moves[key]

    def _hops(self, length: float, section: str, forward: bool) -> List[Movement]:
        return [m for m in self.moves(length, section, forward) if not m.level and not m.turns]

    def allowed(self, i: int, way: Tuple[Step, ...], places: Sequence[Step], ranks: Sequence[int]) -> bool:
        """Whether right_of_way's rules let train ``i`` go this way while the others stand at ``places``."""
        return self.rules is None or not ranks or self.rules.allows(
            places[i], way, ranks[i], ((p, r) for j, (p, r) in enumerate(zip(places, ranks)) if j != i))

    def _steps(self, lengths: Sequence[float], dirs: Sequence[bool], states: Iterable[Tuple[str, ...]], ranks: Sequence[int]
               ) -> Dict[Tuple[str, ...], List[Tuple[int, Tuple[str, ...]]]]:
        """For each placing: (train, placing after one movement of that train), for all movements possible there."""
        ruled = self.rules is not None and bool(ranks)
        table: Dict[Tuple[int, str], List[Tuple[str, FrozenSet[str], FrozenSet[Step], FrozenSet[Step]]]] = {}
        out: Dict[Tuple[str, ...], List[Tuple[int, Tuple[str, ...]]]] = {}
        for state in states:
            row = out[state] = []
            for i, section in enumerate(state):
                hops = table.get((i, section))
                if hops is None:
                    none: FrozenSet[Step] = frozenset()
                    hops = table[(i, section)] = [
                        (m.to, frozenset(m.via + (m.to,)),
                         *(self.rules.on_way((section, dirs[i]), m.way) if ruled else (none, none)))
                        for m in self._hops(lengths[i], section, dirs[i])]
                for to, used, ahead, beside in hops:
                    for j, other in enumerate(state):
                        if j != i and (other in used or ruled and (
                                (other, dirs[j]) in ahead or ranks[j] < ranks[i] and (other, dirs[j]) in beside)):
                            break
                    else:
                        row.append((i, state[:i] + (to,) + state[i + 1:]))
        return out

    def states(self, lengths: Sequence[float], dirs: Sequence[bool], ranks: Sequence[int] = ()
               ) -> FrozenSet[Tuple[str, ...]]:
        """The placings from which all trains can keep moving: those from which a group of placings can be
        reached in which every train moves and which can go round and round."""
        key = (tuple(lengths), tuple(dirs), tuple(ranks))
        if key in self._safe:
            return self._safe[key]
        places = [[s for s in self.track.stand if self.track.fits(s, n)] for n in lengths]
        states: List[Tuple[str, ...]] = [()]
        for row in places:
            states = [p + (s,) for p in states for s in row if s not in p]
        number = {p: k for k, p in enumerate(states)}
        steps = self._ahead[key] = self._steps(lengths, dirs, states, ranks)
        ahead = [[(number[q], i) for i, q in steps[p]] for p in states]
        behind: List[List[int]] = [[] for _ in states]
        for a, row in enumerate(ahead):
            for b, _ in row:
                behind[b].append(a)
        order: List[int] = []
        seen = bytearray(len(states))
        for root in range(len(states)):
            if seen[root]:
                continue
            seen[root] = 1
            stack = [(root, iter(ahead[root]))]
            while stack:
                node, rest = stack[-1]
                for b, _ in rest:
                    if not seen[b]:
                        seen[b] = 1
                        stack.append((b, iter(ahead[b])))
                        break
                else:
                    order.append(node)
                    stack.pop()
        group = [-1] * len(states)
        groups = 0
        for root in reversed(order):
            if group[root] >= 0:
                continue
            group[root] = groups
            todo = [root]
            while todo:
                for b in behind[todo.pop()]:
                    if group[b] < 0:
                        group[b] = groups
                        todo.append(b)
            groups += 1
        movers: List[Set[int]] = [set() for _ in range(groups)]
        for a, row in enumerate(ahead):
            for b, i in row:
                if group[a] == group[b]:
                    movers[group[a]].add(i)
        ok = bytearray(len(states))
        todo = [a for a in range(len(states)) if len(movers[group[a]]) == len(lengths)]
        for a in todo:
            ok[a] = 1
        while todo:
            for b in behind[todo.pop()]:
                if not ok[b]:
                    ok[b] = 1
                    todo.append(b)
        self._safe[key] = frozenset(p for a, p in enumerate(states) if ok[a])
        return self._safe[key]

    def to_go(self, lengths: Sequence[float], dirs: Sequence[bool], train: int, goal: str,
              ranks: Sequence[int] = ()) -> Dict[Tuple[str, ...], int]:
        """Movements still needed, by all trains together, until ``train`` stands at ``goal``."""
        key = (tuple(lengths), tuple(dirs), train, goal, tuple(ranks))
        if key not in self._to_go:
            safe = self.states(lengths, dirs, ranks)
            before: Dict[Tuple[str, ...], List[Tuple[str, ...]]] = {}
            for p in safe:
                for _, q in self._ahead[(tuple(lengths), tuple(dirs), tuple(ranks))][p]:
                    if q in safe:
                        before.setdefault(q, []).append(p)
            found = {p: 0 for p in safe if p[train] == goal}
            todo = deque(found)
            while todo:
                p = todo.popleft()
                for q in before.get(p, ()):
                    if q not in found:
                        found[q] = found[p] + 1
                        todo.append(q)
            self._to_go[key] = found
        return self._to_go[key]


# -- the search -----------------------------------------------------------------------------

def _round(x: float) -> int:
    return math.floor(x + 0.5)


@dataclass(frozen=True)
class Goal:
    """A stop on the way: where the head must stand, by direction, how long the stop takes, its weight."""

    section: str
    at: Mapping[bool, float]
    dwell: float
    weight: float


@dataclass(frozen=True)
class Runner:
    """One train as the search sees it."""

    name: str
    length: float
    fixed: Tuple[Step, ...]                    # from its tail to the last section it already holds
    head: float                                # estimated head, measured from the start of fixed[0]
    held: Tuple[str, ...]                      # names it holds
    still: bool
    wait: float                                # seconds before it can go on
    cap: float                                 # scale mph
    accel: float
    brake: float
    goals: Tuple[Goal, ...] = ()
    past: bool = False                         # it already stood at the goal place in this section
    turn: float = 0.0                          # weight of its wish to turn; 0 for none
    lap: bool = True
    weight: float = 0.02
    avoid: Mapping[str, float] = field(default_factory=dict)
    never: Optional[FrozenSet[str]] = None     # sections it may not use
    off: FrozenSet[str] = frozenset()          # sections outside its line: from there it may use any way back
    long: bool = False
    pace: float = 1.0
    rank: Tuple[int, int] = (0, 0)             # (right_of_way priority, minus the loco number); for HouseRules
    rank_later: Optional[Tuple[int, int]] = None         # the same once a delivery begins or ends


@dataclass(frozen=True)
class SearchInput:
    runners: Tuple[Runner, ...]
    blocked: Tuple[str, ...] = ()              # names nobody may use now
    orders: int = 0
    first: Optional[Tuple[int, str]] = None    # (runner, section) of the oldest beer
    horizon: float = 600.0
    beam: int = 14
    depth: int = 11
    first_weight: float = 6.0
    work: float = INF                          # most movements to try
    leave: float = 40.0                        # cost of a movement by a train that stands by
    after: Tuple[Tuple[int, int], ...] = ()    # (i, j): runner i may not go on before runner j has moved

    @staticmethod
    def from_dict(raw: Mapping[str, Any]) -> "SearchInput":
        """An input as the map page exports it."""
        def runner(t: Mapping[str, Any]) -> Runner:
            goals = tuple(Goal(g["s"], {True: g["at"]["true"], False: g["at"]["false"]}, g["dw"], g["w"]) for g in t["goals"])
            never = t.get("never")
            return Runner(t["id"], t["len"], tuple((s, bool(f)) for s, f in t["fix"]), t["h"], tuple(t["held"]),
                          bool(t["still"]), t["wait"], t["cap"], t["acc"], t["dec"], goals, bool(t["past"]),
                          t["turn"], bool(t["lap"]), t["w"], dict(t["avoid"]), None if never is None else frozenset(never),
                          frozenset(t["off"]), bool(t["long"]), t.get("pace", 1.0))
        first = raw.get("farOf")
        return SearchInput(tuple(runner(t) for t in raw["trains"]), tuple(raw["other"]), raw["open"],
                           (first["i"], first["s"]) if first else None, raw["horizon"], raw["beam"], raw["depth"],
                           raw["farw"], raw["work"])


@dataclass(frozen=True)
class Planned:
    """One movement of a plan. Times are seconds from now."""

    train: int
    to: str
    forward: bool
    way: Tuple[Step, ...]
    turns: bool
    start: float
    end: float
    wait: float
    by: int                      # the train it waits for, or -1

    @property
    def via_and_to(self) -> Tuple[str, ...]:
        return tuple(s for s, _ in self.way)


@dataclass(frozen=True)
class SearchPlan:
    moves: Tuple[Planned, ...]
    cost: float
    arrive: Tuple[float, ...]                  # when each train reaches the end of the track it already holds
    done: Tuple[Optional[float], ...]          # when each delivery is finished, if within the plan
    first: Tuple[int, ...]                     # goals reached within the plan
    left: Tuple[int, ...]                      # goals not reached within it


def _order_of(runners: Sequence[Runner]) -> Tuple[int, ...]:
    """Each train's turn by right_of_way's ranking: 0 goes first."""
    row = sorted({r.rank for r in runners})
    return tuple(row.index(r.rank) for r in runners)


def _orders_of(movements: Movements, runners: Sequence[Runner]) -> Tuple[Tuple[int, ...], ...]:
    """The ranking now, and every one that deliveries beginning or ending can turn it into. A place where trains come
    to stand must be free of jams under all of them: right_of_way goes by the ranking of the moment."""
    if movements.rules is None:
        return ((),)
    options: List[Tuple[Runner, ...]] = [()]
    for r in runners:
        options = [o + (x,) for x in ([r] if r.rank_later is None else [r, replace(r, rank=r.rank_later)]) for o in options]
    now = _order_of(runners)
    lengths, dirs = [r.length for r in runners], [r.fixed[-1][1] for r in runners]
    return (now,) + tuple(v for v in sorted({_order_of(o) for o in options} - {now}) if movements.states(lengths, dirs, v))


class _Profile:
    __slots__ = ("groups", "release", "need", "hold", "time")


class _At:
    """Where a train is after the movements planned so far."""

    __slots__ = ("section", "forward", "head", "ready", "stopped", "hold", "goal", "cost", "lost", "past", "turned",
                 "ok", "done", "value")


class _Node:
    __slots__ = ("at", "free", "who", "value", "bound", "up", "move")


class Search:
    """One planning run. A new object for each run: the times it remembers depend on the order in which they
    were asked for, so keeping them would make a plan depend on earlier ones."""

    def __init__(self, movements: Movements) -> None:
        self.mv = movements
        self.track = movements.track
        self.ids = movements.ids
        self._pieces: Dict[Step, List[Tuple[float, float, Tuple[int, ...], bool]]] = {}
        self._class: Dict[Tuple[int, float, int], int] = {}
        self._profiles: Dict[Any, _Profile] = {}
        self._dist: Dict[Any, float] = {}
        self._direct: Dict[Any, List[Movement]] = {}

    def _cls(self, r: Runner) -> int:
        return self._class.setdefault((_round(r.length * 10), r.cap, _round(r.pace * 10)), len(self._class))

    def _along(self, step: Step):
        if step not in self._pieces:
            self._pieces[step] = [(p.a, p.b, tuple(self.ids[n] for n in p.names), p.points) for p in self.track.along(step)]
        return self._pieces[step]

    def profile(self, r: Runner, steps: Sequence[Step], head: float, end: float) -> _Profile:
        """When a movement needs each stretch and when its tail has cleared it, if nothing is in the way."""
        length, st = self.track.length, 4
        x = 0.0
        pieces, starts = [], []
        for step in steps:
            pieces += [(x + a, x + b, ids, points) for a, b, ids, points in self._along(step)]
            starts.append((x, step))
            x += length[step[0]]
        stop = starts[-1][0] + end
        n = max(1, math.ceil((stop - head) / st))
        i0 = max(0.0, head - r.length)
        share: List[float] = []
        limit: List[float] = []
        j, y = 0, i0
        fast = [30 if s in self.track.fast else r.cap for _, (s, _) in starts]
        while y < stop + st:
            while j < len(starts) - 1 and y > starts[j + 1][0]:
                j += 1
            a, (section, forward) = starts[j]
            curve = self.track.curve[section]
            share.append(curve[min(len(curve) - 1, _round(y - a if forward else length[section] - (y - a)))])
            limit.append(fast[j])
            y += st
        window = math.ceil(r.length / st)
        first = _round((head - i0) / st)
        times = [0.0] * (n + 1)
        low: deque = deque()             # indexes of the slowest places under the train, slowest first
        fed = max(0, min(len(share) - 1, first) - window)
        for q in range(n):
            p = min(len(share) - 1, first + q)
            while fed <= p:
                while low and share[low[-1]] >= share[fed]:
                    low.pop()
                low.append(fed)
                fed += 1
            while low[0] < p - window:
                low.popleft()
            times[q + 1] = times[q] + min(st, stop - head - q * st) / (
                min(1, share[low[0]]) * max(r.cap, limit[p]) * self.track.speed * (r.pace or 1))

        def at(p: float) -> float:
            q = max(0, min(n, (p - head) / st))
            i = math.floor(q)
            return times[n] if i >= n else times[i] + (times[i + 1] - times[i]) * (q - i)

        groups: List[Tuple[float, List[int]]] = []
        clear: Dict[int, float] = {}
        need = hold = 0
        current: Optional[List[int]] = None
        for a, b, ids, points in pieces:
            if a >= stop:
                break
            tail = b + r.length + 3
            if tail > head or a > head:
                gone = at(tail) if tail <= stop else -1
                for k in ids:
                    clear[k] = gone
            if a > head:
                if current is None:
                    current = []
                    groups.append((at(a), current))
                for k in ids:
                    if k not in current:
                        current.append(k)
                    need |= 1 << k
                if not points:
                    current = None
        out = _Profile()
        out.release = sorted(((o, k) for k, o in clear.items() if o >= 0), key=lambda e: e[0])
        for k, o in clear.items():
            if o < 0:
                hold |= 1 << k
        out.groups, out.need, out.hold, out.time = groups, need, hold, times[n]
        return out

    def _prof(self, r: Runner, c: int, m: Movement, head: float, section: str, forward: bool, goal: Optional[Goal]) -> _Profile:
        end = goal.at[m.forward] if goal is not None and m.to == goal.section else self.track.stop(m.to, m.forward)
        key = (id(m), c, _round(head), _round(end))
        found = self._profiles.get(key)
        if found is None:
            exact = (r.length, r.cap, r.pace, section, forward, m.way, head, end)
            found = self.mv.profiles.get(exact)
            if found is None:
                if len(self.mv.profiles) > 40000:
                    self.mv.profiles.clear()
                found = self.mv.profiles[exact] = self.profile(r, ((section, forward),) + m.way, head, end)
            self._profiles[key] = found
        return found

    def distance(self, r: Runner, c: int, section: str, forward: bool, head: float, goal: Goal, past: bool) -> float:
        """Free running time from a place to a goal."""
        key = (c, section, forward, _round(head / 8), goal.section, past)
        found = self._dist.get(key)
        if found is None:
            if section == goal.section and not past and head <= goal.at[forward] + 1:
                found = max(0, goal.at[forward] - head) / (r.cap * self.track.speed)
            else:
                found = min((self._prof(r, c, m, head, section, forward, goal).time
                             for m in self.mv.moves(r.length, section, forward) if m.to == goal.section and not m.turns),
                            default=INF)
                if found >= INF:
                    found = 900
            self._dist[key] = found
        return found

    def plan(self, given: SearchInput) -> Optional[SearchPlan]:
        """The best order of movements found, or None when there is none that ends free of jams."""
        runners, horizon, count = given.runners, given.horizon, len(given.runners)
        cls = [self._cls(r) for r in runners]
        lengths = [r.length for r in runners]
        blocked = 0
        for name in given.blocked:
            if name in self.ids:
                blocked |= 1 << self.ids[name]
        free0, who0 = [-INF] * len(self.ids), [-1] * len(self.ids)
        tried = 0
        track, moves = self.track, self.mv.moves

        after = dict(given.after)
        variants = _orders_of(self.mv, runners)
        ranks = variants[0]
        far_map = None
        dirs0 = tuple(r.fixed[-1][1] for r in runners)
        if given.first is not None:
            far_map = self.mv.to_go(lengths, dirs0, *given.first, ranks)

        def far(i: int, places: Tuple[str, ...], dirs: Tuple[bool, ...]) -> int:
            if far_map is None or i != given.first[0] or dirs != dirs0:
                return 0
            return min(30, far_map.get(places, 30))

        def value(i: int, s: _At) -> float:
            r = runners[i]
            if s.goal < len(r.goals):
                x, f, section, forward, head, past = s.ready, s.cost, s.section, s.forward, s.head, s.past
                for g in r.goals[s.goal:]:
                    x += self.distance(r, cls[i], section, forward, head, g, past) + g.dwell
                    f += g.weight * x
                    section, head, past = g.section, g.at[forward], True
                return f
            if r.turn and not s.turned:
                return s.cost + r.turn * (s.ready + 200)
            return s.cost + r.weight * s.lost

        def direct(i: int, s: _At, g: Goal) -> List[Movement]:
            key = (cls[i], s.section, s.forward, _round(s.head / 8), g.section)
            found = self._direct.get(key)
            if found is None:
                r = runners[i]
                rows = [(self._prof(r, cls[i], m, s.head, s.section, s.forward, g).time, m)
                        for m in moves(r.length, s.section, s.forward) if m.to == g.section and not m.turns]
                rows.sort(key=lambda e: e[0])
                found = self._direct[key] = [m for _, m in rows[:4]]
            return found

        def bound(at: List[_At], free: List[float], i: int) -> float:
            """What the movements ranked so far cost train ``i`` at least. It keeps a beer from being put off."""
            r, s = runners[i], at[i]
            g = r.goals[s.goal] if s.goal < len(r.goals) else None
            if g is None and (not r.lap or given.orders or s.ready > horizon):
                return 0
            options = direct(i, s, g) if g is not None else [
                m for m in moves(r.length, s.section, s.forward)
                if not m.level and not m.turns and not r.avoid.get(m.to, 0) > 50]
            if not options:
                return 0
            best = quickest = INF
            for m in options:
                p = self._prof(r, cls[i], m, s.head, s.section, s.forward, g)
                late = 0.0
                for offset, ids in p.groups:
                    need = -INF
                    for k in ids:
                        v = free[k]
                        for j in range(count):
                            if j != i and at[j].hold >> k & 1:
                                v = max(v, at[j].ready + 15)
                        if v > need:
                            need = v
                    e = need - (s.ready + offset + late)
                    if e > 0:
                        late += e
                quickest = min(quickest, p.time)
                best = min(best, p.time + late)
            if g is None:
                return r.weight * max(0, min(horizon, best - quickest))
            weight = 0.0
            for later in r.goals[s.goal:]:
                weight += later.weight
            return weight * max(0, best - quickest)

        def reach(r: Runner, s: _At) -> None:
            while s.goal < len(r.goals):
                g = r.goals[s.goal]
                if g.section != s.section or not s.head <= g.at[s.forward] + 1 or s.past:
                    return
                s.ready += g.dwell
                if g.dwell:
                    s.stopped = True
                s.cost += g.weight * s.ready
                if g.weight >= 1:
                    s.done = s.ready
                s.goal += 1
                s.past = True

        # first every train runs on to the end of the track it already holds
        root = _Node()
        root.at = []
        for i, r in enumerate(runners):
            section, forward = r.fixed[-1]
            g = r.goals[0] if r.goals else None
            x = 0.0
            for name, _ in r.fixed[:-1]:
                x += track.length[name]
            if g is not None and g.section == section and r.head <= x + g.at[forward] + 1:
                end = g.at[forward]
            else:
                end = max(r.head - x, track.stop(section, forward))
            p = self.profile(r, r.fixed, min(r.head, x + end), end)
            for o, k in p.release:
                free0[k], who0[k] = o + r.wait, i
            for name in r.held:
                k = self.ids[name]
                if free0[k] == -INF:             # held, but not under it where it stops: free when it stands
                    free0[k], who0[k] = p.time + r.wait, i
            s = _At()
            s.section, s.forward, s.head, s.ready = section, forward, end, p.time + r.wait
            s.stopped, s.hold, s.goal, s.cost, s.lost = r.still or r.wait > 0, p.hold, 0, 0.0, 0.0
            s.past = bool(g is not None and g.section == section and r.head > x + g.at[forward] + 1 or g is None and r.past)
            s.turned, s.ok, s.done = False, track.fits(section, r.length), None
            reach(r, s)
            root.at.append(s)
        for i, s in enumerate(root.at):
            s.value = value(i, s)
        root.free, root.who, root.bound, root.up, root.move = free0, who0, 0.0, None, None
        root.value = 0
        for s in root.at:
            root.value += s.value

        def outside(r: Runner, s: _At) -> bool:
            return s.section in r.off

        def run(node: _Node, i: int, m: Movement):
            """Time one movement against everything ranked before it."""
            nonlocal tried
            tried += 1
            r, s = runners[i], node.at[i]
            g = r.goals[s.goal] if s.goal < len(r.goals) else None
            p = self._prof(r, cls[i], m, s.head, s.section, s.forward, g)
            taken = blocked
            for j in range(count):
                if j != i:
                    taken |= node.at[j].hold
            if p.need & taken:
                return None
            if ranks and not self.mv.allowed(i, m.way, [(x.section, x.forward) for x in node.at], ranks):
                return None
            lead, start = r.cap / (2 * r.brake), r.cap / (2 * r.accel)
            free = node.free
            late = start if s.stopped else 0.0
            by, waited = -1, 0.0
            writes: List[Tuple[int, float]] = []
            k, release = 0, p.release
            for q, (offset, ids) in enumerate(p.groups):
                while k < len(release) and release[k][0] <= offset:
                    writes.append((release[k][1], s.ready + release[k][0] + late))
                    k += 1
                need, holder = -INF, -1
                for name in ids:
                    if free[name] > need:
                        need, holder = free[name], node.who[name]
                when = s.ready + offset + late - (lead if q or not s.stopped else 0)
                if need > when:
                    e = need - when
                    waited += e
                    if by < 0 or e > 20:
                        by = holder
                    late += e + (0 if s.stopped and not q else start * min(1, e / 12))
            for o, name in release[k:]:
                writes.append((name, s.ready + o + late))
            t = _At()
            t.section, t.forward = m.to, m.forward
            t.head = g.at[m.forward] if g is not None and m.to == g.section else track.stop(m.to, m.forward)
            t.ready, t.stopped, t.hold, t.goal, t.cost = s.ready + p.time + late, False, p.hold, s.goal, s.cost
            t.lost, t.past, t.done, t.turned, t.ok = s.lost + late, False, s.done, s.turned or m.turns, True
            end = t.ready
            reach(r, t)
            c = 0.0
            if r.avoid and not m.turns and not outside(r, s):
                for v in m.via:
                    c += r.avoid.get(v, 0)
                c += r.avoid.get(m.to, 0)
            c *= .02
            if s.goal >= len(r.goals) and not r.lap:
                c += 0 if r.turn else 3 if given.orders else given.leave
            t.value = value(i, t)
            return t, node.value - s.value + t.value + c, writes, s.ready, end, waited, by

        def candidates(node: _Node, i: int) -> List[Movement]:
            r, s = runners[i], node.at[i]
            if i in after and node.at[after[i]] is root.at[after[i]]:
                return []
            g = r.goals[s.goal] if s.goal < len(r.goals) else None
            if g is None and s.ready > horizon:
                return []
            base = self.distance(r, cls[i], s.section, s.forward, s.head, g, s.past) if g is not None else 0
            rows = []
            for m in moves(r.length, s.section, s.forward):
                if m.turns and (not r.turn or s.turned or g is not None):
                    continue
                if g is not None and g.section in m.via:
                    continue
                if (r.never is not None and g is None and not m.turns and not outside(r, s) and s.ok
                        and (m.to in r.never or any(v in r.never for v in m.via))):
                    continue
                if g is not None:
                    v = (self._prof(r, cls[i], m, s.head, s.section, s.forward, g).time
                         + self.distance(r, cls[i], m.to, m.forward, track.stop(m.to, m.forward), g, False) - base)
                    if m.level and v > 60 and m.to != g.section:
                        continue
                elif m.turns:
                    v = -50
                else:
                    if m.level > (1 if r.length > 60 else 5 if r.lap else 0):
                        continue
                    v = 0
                    for a in m.via:
                        v += r.avoid.get(a, 0)
                    v += r.avoid.get(m.to, 0)
                    v -= m.level * 3
                rows.append((v + (0 if m.level or g is not None else -8), m))
            rows.sort(key=lambda e: e[0])
            most = 9 if g is not None else 7
            return [m for k, (_, m) in enumerate(rows) if k < most or not m.level]

        def safe(node: _Node) -> bool:
            places, dirs = tuple(s.section for s in node.at), tuple(s.forward for s in node.at)
            return all(s.ok for s in node.at) and all(places in self.mv.states(lengths, dirs, v) for v in variants)

        def total(node: _Node) -> float:
            """The cost of stopping the plan here."""
            c = node.value
            for i, s in enumerate(node.at):
                r = runners[i]
                if s.goal < len(r.goals):
                    away = 0
                    if far_map is not None and not s.goal:
                        away = 20 * far(i, tuple(x.section for x in node.at), tuple(x.forward for x in node.at))
                    for g in r.goals[s.goal:]:
                        c += g.weight * (400 + away)
                elif r.turn and not s.turned:
                    c += r.turn * 100
                elif r.lap:
                    c += r.weight * max(0, horizon - s.ready)
            return c

        best, best_cost, front = None, INF, [root]
        known: Set[Any] = set()
        for depth in range(given.depth + 1):
            if not front:
                break
            for node in front:
                c = total(node)
                if c < best_cost and safe(node):
                    best, best_cost = node, c
            if depth == given.depth or best is not None and tried > given.work:
                break
            rows = []
            for node in front:
                for i, r in enumerate(runners):
                    share = .5 if len(r.goals) > node.at[i].goal else 1
                    for m in candidates(node, i):
                        result = run(node, i, m)
                        if result is not None and result[1] < best_cost + 1:
                            rows.append((result[1] + node.bound * share, node, i, m, result))
            rows.sort(key=lambda e: e[0])
            following: List[_Node] = []
            for _, node, i, m, result in rows:
                if len(following) >= given.beam * 3:
                    break
                key = (tuple((m.to, m.forward) if j == i else (s.section, s.forward) for j, s in enumerate(node.at)),
                       _round(node.at[i].ready / 4))
                if key in known:
                    continue
                known.add(key)
                tried += 1
                t, cost, writes, start, end, waited, by = result
                new = _Node()
                new.at = list(node.at)
                new.at[i] = t
                new.free, new.who = list(node.free), list(node.who)
                for name, when in writes:
                    new.free[name], new.who[name] = when, i
                new.value, new.up = cost, node
                new.move = Planned(i, m.to, m.forward, m.way, m.turns, start, end, waited, by)
                places, dirs = tuple(s.section for s in new.at), tuple(s.forward for s in new.at)
                new.bound = 0.0
                for j, s in enumerate(new.at):
                    new.bound += bound(new.at, new.free, j) + (0 if s.ok else 5)
                    if far_map is not None and runners[j].goals and not s.goal:
                        new.bound += given.first_weight * far(j, places, dirs)
                following.append(new)
            # the page's own comparison, term by term: near-ties fall the same way
            following.sort(key=cmp_to_key(lambda a, b: a.value + a.bound - b.value - b.bound))
            front = following[:given.beam]
        if best is None:
            return None
        chain: List[Planned] = []
        node = best
        while node.up is not None:
            chain.append(node.move)
            node = node.up
        return SearchPlan(tuple(reversed(chain)), best_cost, tuple(s.ready for s in root.at), tuple(s.done for s in best.at),
                          tuple(s.goal for s in best.at), tuple(len(r.goals) - s.goal for r, s in zip(runners, best.at)))


# -- the proof ------------------------------------------------------------------------------

def _under(track: Track, steps: Sequence[Step], low: float, high: float) -> Set[str]:
    out: Set[str] = set()
    x = 0.0
    for step in steps:
        for p in track.along(step):
            if x + p.b > low and x + p.a <= high:
                out.update(p.names)
        x += track.length[step[0]]
    return out


def prove(movements: Movements, runners: Sequence[Runner], moves: Sequence[Planned], blocked: Iterable[str] = ()) -> str:
    """"" when ``moves``, done strictly one after the other, need nothing that another train still holds,
    and end where no jam can follow; else why not. No times are used, so late trains cannot spoil it."""
    track, shut = movements.track, set(blocked)

    def halt(steps: Sequence[Step]) -> float:
        return sum(track.length[s] for s, _ in steps[:-1]) + track.stop(*steps[-1])

    variants = _orders_of(movements, runners)
    ranks = variants[0]
    holds, at, places = [], [], []
    for r in runners:
        far = max(r.head, halt(r.fixed))
        holds.append(_under(track, r.fixed, far - r.length - 3, far))
        at.append(far - sum(track.length[s] for s, _ in r.fixed[:-1]))
        places.append(r.fixed[-1])
    for m in moves:
        r, last = runners[m.train], places[m.train]
        for step in m.way:
            if (last, step) not in movements.joins:
                return f"no track from {last[0]} to {step[0]}"
            last = step
        if last != (m.to, m.forward) or not track.fits(m.to, r.length):
            return f"{r.name} cannot stand in {m.to}"
        if not movements.allowed(m.train, tuple(m.way), places, ranks):
            return f"right of way would not let {r.name} go to {m.to}"
        steps = (places[m.train],) + tuple(m.way)
        far = halt(steps)
        need = _under(track, steps, at[m.train] + .01, far)
        if need & shut:
            return f"{r.name} needs {sorted(need & shut)[0]}, which is blocked"
        for j, other in enumerate(holds):
            if j != m.train and need & other:
                return f"{r.name} needs {sorted(need & other)[0]}, which {runners[j].name} still holds"
        holds[m.train] = _under(track, steps, far - r.length - 3, far)
        at[m.train] = track.stop(*last)
        places[m.train] = last
    end = tuple(s for s, _ in places)
    if any(end not in movements.states([r.length for r in runners], [f for _, f in places], v) for v in variants):
        return "the trains would end where a jam can follow"
    return ""


# -- what the layout reports ----------------------------------------------------------------

@dataclass(frozen=True)
class TrainReport:
    """What KITT knows of one train. Nothing here is an exact position."""

    name: str
    cab: int
    kind: str                                  # "beer", "freight" or "passenger"
    length: float                              # track units
    head: Optional[Step]                       # the block its head was last seen in, and its direction; None: lost
    covers: FrozenSet[str] = frozenset()       # blocks and turnouts whose detectors show this train
    behind: Tuple[Step, ...] = ()              # sections under it behind the head; needed only for a new train
    seen_offset: float = 0.0                   # how far into the block the head was when last seen
    since_seen: float = 0.0                    # distance run since then, from the speed steps (an estimate)
    running: bool = False
    stopped_by_hand: bool = False
    line: str = "whole"
    may_turn: bool = False                     # the dispatcher may turn it at the wye
    turn_wish: bool = False                    # the person asked for a turn
    at_place: bool = False                     # a reader or lift beam shows it at its stop
    standing: float = 0.0                      # seconds it has been standing
    run: float = 0.0                           # distance run today, for fairness
    pace: float = 1.0                          # measured speed / the speed asked for
    top: float = 30.0                          # scale mph
    accel: float = 0.5                         # scale mph per second
    brake: float = 1.0
    steps: Tuple[Tuple[float, int], ...] = ()  # measured (scale mph, speed step) pairs


@dataclass(frozen=True)
class Order:
    number: int
    to: str                                    # a key of Track.unloading
    placed_at: float
    train: Optional[str] = None
    stage: int = TO_LOADING
    ready_at: Optional[float] = None           # when loading or unloading should be finished


@dataclass(frozen=True)
class Snapshot:
    now: float
    trains: Tuple[TrainReport, ...]
    orders: Tuple[Order, ...] = ()
    blocked: FrozenSet[str] = frozenset()      # blocks and turnouts nobody may use: unknown, faulty or occupied by
                                               # something KITT does not know
    removed: FrozenSet[str] = frozenset()      # trains a person has taken off the track. A train that is only missing
                                               # from ``trains`` may still stand somewhere: then every train holds


@dataclass(frozen=True)
class Settings:
    mode: str = PICKS_ROUTES
    both_ways: bool = True                     # Phase 3: aim for two trains each way. Phases 1 and 2: False
    beam: int = 14
    depth: int = 11
    horizon: float = 600.0
    cruise: float = 20.0                       # scale mph while no beer is on order
    dwell: float = 45.0                        # seconds for loading or unloading
    replan: float = 20.0                       # plan again at least this often
    look_ahead: int = 2                        # most blocks to ask for ahead of the head
    patience: float = 90.0                     # refused for so long because of a meet: the other train stands still
    late: float = 1.3                          # a detection later than this share of the distance is late
    lost: float = 2.0                          # ... and later than this, the train is not where KITT thinks

    def __post_init__(self) -> None:
        if self.mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}")


# -- what the planner proposes --------------------------------------------------------------

@dataclass(frozen=True)
class Slot:
    """A section a train gets, its turn on the shared track, and when (an estimate)."""

    step: Step
    rank: int
    start: float
    end: float
    granted: bool = False


@dataclass(frozen=True)
class Advice:
    """What one train should do now."""

    name: str
    go: bool
    reason: str
    mph: float = 0.0
    speed_step: Optional[int] = None           # None: this loco has no measured speed table
    until: Optional[Step] = None               # the last section it may enter
    stop_at: Optional[Tuple[str, float]] = None
    reservations: Tuple[Slot, ...] = ()
    points: Tuple[Tuple[str, str], ...] = ()   # turnouts wanted for the sections it may enter


@dataclass(frozen=True)
class Refusal:
    """Right of way said no to a train."""

    section: str
    until: float                               # planned for until then
    behind: str                                # the train right of way wants to go first, or ""
    since: float
    meet: bool = False


@dataclass(frozen=True)
class Proposal:
    """The plan and all the planner has to remember. Give it back with the next snapshot."""

    now: float
    advice: Mapping[str, Advice]
    valid: bool                                # False: no proven plan; every train holds until there is one
    notices: Tuple[str, ...] = ()              # route changes, late trains, refusals, in plain words
    problem: str = ""                          # fixed routes that cannot run together, and what would solve it
    assigned: Mapping[int, str] = field(default_factory=dict)       # order number -> train
    turning: FrozenSet[str] = frozenset()
    queue: Mapping[str, Tuple[Slot, ...]] = field(default_factory=dict)
    paths: Mapping[str, Tuple[Step, ...]] = field(default_factory=dict)      # tail to head
    refused: Mapping[str, "Refusal"] = field(default_factory=dict)
    off_line: FrozenSet[str] = frozenset()
    faults: Mapping[str, str] = field(default_factory=dict)
    left_out: Mapping[int, str] = field(default_factory=dict)       # orders that cannot be planned, and why
    planned_at: float = -INF
    turned_at: float = -INF
    checked_at: float = -INF
    rank: int = 0
    no_plan_since: Optional[float] = None
    trigger: Tuple[Any, ...] = ()
    plans: int = 0                             # planning runs so far
    failures: int = 0                          # runs without a proven plan

    def as_dict(self) -> Dict[str, Any]:
        """Plain data for a screen or a log."""
        return {
            "now": self.now, "valid": self.valid, "notices": list(self.notices), "problem": self.problem,
            "assigned": {str(k): v for k, v in self.assigned.items()}, "turning": sorted(self.turning),
            "trains": {a.name: {
                "go": a.go, "reason": a.reason, "mph": round(a.mph, 1), "speed_step": a.speed_step,
                "until": a.until[0] if a.until else None, "stop_at": a.stop_at,
                "points": [list(p) for p in a.points],
                "reservations": [{"section": r.step[0], "forward": r.step[1], "from": round(r.start, 1),
                                  "until": round(r.end, 1), "granted": r.granted} for r in a.reservations],
            } for a in self.advice.values()}}


@dataclass(frozen=True)
class Answer:
    allowed: bool
    reason: str = ""
    points: Tuple[Tuple[str, str], ...] = ()   # turnout positions wanted
    behind: str = ""                           # the train that must go first, if that is the reason
    meet: bool = False                         # the reason is a meet of two trains running against each other
    to_set: Tuple[Tuple[str, str], ...] = ()   # allowed only once these turnouts are confirmed to stand like this


class Permission:
    """Who may say no. This one refuses everything; use RightOfWayGate."""

    halted = ""                                # set: every train stops, wherever it is

    def ask(self, name: str, start: Step, to: Step) -> Answer:
        """May ``name`` go from block to block?"""
        return Answer(False, "no permission source")

    def ahead(self, name: str, start: Step, to: Step) -> Answer:
        """May ``name``, already on the turnouts between the two, still run on? Those turnouts are fouled by the
        train itself, so ``ask`` cannot answer this."""
        return Answer(False, "no permission source")

    def give(self, name: str, to: Step) -> None:
        """``name`` has been given this block: later questions must count it as taken."""


class RightOfWayGate(Permission):
    """Asks right_of_way.plan() for every single move. It never overrides an answer.

    right_of_way picks the way through a turnout itself (the fewest throws). To ask about the way the planner
    wants, the question is put as if the turnouts on that way already stood right. right_of_way still wants every
    turnout on the way confirmed clear by its IR foul sensor, set or not. Its "once T1 is set" would get lost that
    way, so ``Answer.to_set`` says which ones do not stand right yet, and the train waits for them. A train the
    planner holds is given as not moving, so it takes part in no meet; one that runs is always given as moving."""

    def __init__(self, track: Track, signals: sig.Track, trains: Sequence[TrainReport], occupancy: Mapping[str, str],
                 turnouts: Mapping[str, Optional[str]], ir_clear: Mapping[str, Optional[bool]],
                 delivering: Iterable[str] = (), meets: Sequence[rw.Meet] = (), halt: Optional[str] = None) -> None:
        self.track, self.topo = track, rw.Topology(signals)
        self.reports = {t.name: t for t in trains}
        self.occupancy, self.turnouts, self.ir_clear = dict(occupancy), dict(turnouts), dict(ir_clear)
        self.delivering, self.halt = frozenset(delivering), halt
        self.taken: Dict[str, str] = {}
        now = self._plan({}, {}, self.turnouts, tuple(meets))
        self.meets: Tuple[rw.Meet, ...] = now.meets
        self.halted = now.halt
        self.questions = 0

    def _plan(self, asking: Mapping[str, Step], extra: Mapping[str, str], turnouts, meets) -> rw.Plan:
        trains = []
        for t in self.reports.values():
            step = asking.get(t.name, t.head)
            trains.append(rw.Train(t.cab, rw.priority_of(t.kind, t.name in self.delivering), step[0] if step else None,
                                   self.track.leaving(step) if step else None, t.running or t.name in asking, kind=t.kind))
        return rw.plan(self.topo, trains, {**self.occupancy, **extra}, turnouts, self.ir_clear, meets=meets, halt=self.halt)

    def _way(self, start: Step, to: Step) -> Optional[rw.Route]:
        return next((r for r in self.topo.routes(start[0], self.track.leaving(start)) if r.block == to[0]), None)

    def ahead(self, name: str, start: Step, to: Step) -> Answer:
        way, state = self._way(start, to), self.occupancy.get(to[0], rw.UNKNOWN)
        own = {to[0], *_block_names(self.track, to[0])} & self.reports[name].covers
        if self.halted:
            return Answer(False, self.halted)
        if way is None:
            return Answer(False, f"no way from {start[0]} to {to[0]}")
        if self.taken.get(to[0], name) != name or not (state == rw.CLEAR or state == rw.OCCUPIED and own):
            return Answer(False, f"{to[0]} is occupied" if state == rw.OCCUPIED else f"{to[0]} is not known to be clear")
        wrong = [t for t, p in way.needs if self.turnouts.get(t) != p]
        return Answer(False, f"{wrong[0]} is not confirmed set for it") if wrong else Answer(True)

    def ask(self, name: str, start: Step, to: Step) -> Answer:
        self.questions += 1
        report = self.reports[name]
        way = self._way(start, to)
        if way is None:
            return Answer(False, f"no way from {start[0]} to {to[0]}")
        extra = {b: rw.OCCUPIED for b, who in self.taken.items() if who != name}
        if start != report.head and report.head is not None:
            extra[report.head[0]] = rw.OCCUPIED
        plan = self._plan({name: start}, extra, {**self.turnouts, **dict(way.needs)}, self.meets)
        answer = plan.trains[report.cab]
        if answer.speed_allowed and answer.next_block == to[0]:
            return Answer(True, "", way.needs, to_set=tuple((t, p) for t, p in way.needs if self.turnouts.get(t) != p))
        return Answer(False, answer.reason or "right of way does not allow it", way.needs, self._first(report, start, to, answer),
                      answer.yields_to is not None or "heading towards each other" in answer.reason)

    def _first(self, report: TrainReport, start: Step, to: Step, answer: rw.TrainPlan) -> str:
        """The train right of way wants to go first: the one it yields to, or one going the same way beside it."""
        for other in self.reports.values():
            if other.name == report.name or other.head is None:
                continue
            if other.cab == answer.yields_to:
                return other.name
            here = self.topo.node(other.head[0]) == self.topo.node(start[0])
            if here and self.topo.gate(other.head[0], self.track.leaving(other.head)) == self.topo.gate(start[0], self.track.leaving(start)):
                return other.name
            if self.topo.node(other.head[0]) == self.topo.node(to[0]) and self.topo.gate(
                    other.head[0], self.track.leaving(other.head)) == self.topo.gate(to[0], self.track.leaving(to)):
                return other.name                          # it goes the same way in the place ahead: no overtaking
        return ""

    def give(self, name: str, to: Step) -> None:
        self.taken[to[0]] = name


# -- planning for the real layout -----------------------------------------------------------

def _block_names(track: Track, section: str) -> Set[str]:
    """The names of the pieces of a section between its turnouts."""
    return {n for p in track.pieces.get(section, ()) if not p.points for n in p.names}


def _number(x: Any, low: float, above: bool = False) -> bool:
    return (isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
            and (x > low if above else x >= low))


def speed_step(mph: float, steps: Sequence[Tuple[float, int]]) -> Optional[int]:
    """The measured speed step for a speed, or None without measurements. Never more than was measured."""
    if mph <= 0:
        return 0
    if not steps:
        return None
    rows = [(0.0, 0)] + sorted(steps)
    for (v0, s0), (v1, s1) in zip(rows, rows[1:]):
        if mph <= v1:
            return math.floor(s0 + (s1 - s0) * (mph - v0) / (v1 - v0)) if v1 > v0 else s1
    return rows[-1][1]


@dataclass
class _Work:
    """One train during one call."""

    report: TrainReport
    path: List[Step]
    queue: List[Slot]
    order: Optional[Order] = None
    head: float = 0.0                          # estimated head in its section
    late: bool = False
    overrun: bool = False                      # its tail should have left the turnouts behind it long ago


class TrafficPlanner:
    """``propose`` turns a snapshot into a proposal. It keeps nothing between calls but what it has worked out
    about the track (movements and placings without jams), so the same inputs always give the same proposal."""

    def __init__(self, track: Track, settings: Settings = Settings(), signals: Optional[sig.Track] = None) -> None:
        """``signals``: the track as right_of_way sees it; with it the planner knows its rules beforehand."""
        self.track, self.settings = track, settings
        self.plain = Movements(track)
        self.movements = Movements(track, HouseRules(track, signals)) if signals is not None else self.plain

    # where the trains are
    def _sync(self, snap: Snapshot, last: Optional[Proposal]) -> Tuple[Dict[str, _Work], Dict[str, str]]:
        work: Dict[str, _Work] = {}
        faults: Dict[str, str] = {}
        track = self.track
        for t in snap.trains:
            path = list(last.paths.get(t.name, ())) if last else []
            queue = list(last.queue.get(t.name, ())) if last else []
            wrong = self._wrong(t, snap)
            if wrong:
                # what cannot be read is not used: a harmless stand-in keeps its track, and every train holds
                faults[t.name] = f"The report of {t.name} makes no sense ({wrong})"
                covers = t.covers if isinstance(t.covers, (set, frozenset)) else frozenset()
                work[t.name] = _Work(TrainReport(t.name, t.cab, t.kind, 1.0, None, frozenset(covers)), path, queue)
                continue
            if t.head is None:
                faults[t.name] = f"KITT does not know where {t.name} is"
            elif not path:
                path = list(t.behind) + [t.head]
                queue = []
            elif t.head != path[-1]:
                at = next((k for k, s in enumerate(queue) if s.step == t.head), None)
                if at is not None and queue[at].granted:
                    path += [s.step for s in queue[:at + 1]]
                    queue = queue[at + 1:]
                elif t.head in path:                       # an older detection repeated: nothing new
                    if not _block_names(track, path[-1][0]) & t.covers and path[-1][0] not in t.covers:
                        faults[t.name] = f"{t.name} was seen back in {t.head[0]}, after {path[-1][0]}"
                else:
                    faults[t.name] = f"{t.name} was seen in {t.head[0]}, where it has no permission to be"
                    path, queue = list(t.behind) + [t.head], []
            w = _Work(t, path, queue)
            if path:
                section, forward = path[-1]
                granted = bool(queue) and queue[0].granted
                room = track.length[section] if granted else track.stop(section, forward)
                ran = t.seen_offset + t.since_seen
                w.head = max(0.0, min(room, ran))
                w.overrun = not granted and t.head == path[-1] and ran > 1.45 * room + 10
                # a detector alone may be dead, the estimate alone may be wrong: the tail is past when both say so. One
                # that has stood for a while may have run up to 30 % further than the estimate
                past = min(room, ran * (1.3 if t.standing > 10 else 1.0))
                while len(path) > 1 and not any(set(p.names) & t.covers for p in track.along(path[0])) and (
                        sum(track.length[x] for x, _ in path[1:-1]) + past >= t.length + 3):
                    path.pop(0)
                if granted and t.head == path[-1]:
                    # what was to come before the next detection, and how much more it has run than that
                    due = track.length[section] - t.seen_offset + sum(
                        track.length[s.step[0]] for s in queue[:self._solid_at(queue)])
                    if t.since_seen > due * self.settings.lost + 30:
                        faults[t.name] = (f"{t.name} should have been seen in {queue[self._solid_at(queue)].step[0]} long ago: "
                                          f"it stops, and a person must say where it is")
                    w.late = t.since_seen > due * self.settings.late + 15
            work[t.name] = w
        for key in ("name", "cab"):
            seen: Set[Any] = set()
            for t in snap.trains:
                value = getattr(t, key)
                if value in seen:
                    faults[t.name] = f"Two trains are reported with the same {key}, {value}"
                seen.add(value)
        for name in (last.paths if last else ()):
            if name not in work and name not in snap.removed:
                faults[name] = f"There is no report of {name} any more, and nobody has said that it was taken off the track"
        strange = sorted(str(b) for b in snap.blocked if b not in self._known and b not in track.pieces)
        if strange:
            faults["track"] = f"{strange[0]} is reported blocked, and there is no such place on this track"
        if not _number(snap.now, -INF):
            faults["clock"] = "The time of the report makes no sense"
        return work, faults

    def _wrong(self, t: TrainReport, snap: Snapshot) -> str:
        """What makes a report useless, or ""."""
        for key, low, above in (("length", 0, True), ("top", 0, True), ("accel", 0, True), ("brake", 0, True), ("pace", 0, True),
                                ("seen_offset", 0, False), ("since_seen", 0, False), ("standing", 0, False), ("run", 0, False)):
            if not _number(getattr(t, key), low, above):
                return f"{key} is {getattr(t, key)}"
        if isinstance(t.cab, bool) or not isinstance(t.cab, int):
            return f"cab is {t.cab}"
        if not isinstance(t.covers, (set, frozenset)):
            return "covers is not a set"
        for step in ((t.head,) if t.head is not None else ()) + tuple(t.behind):
            if not (isinstance(step, tuple) and len(step) == 2 and step[0] in self.track.pieces and isinstance(step[1], bool)):
                return f"{step} is not a place on this track"
        for row in t.steps:
            if not (len(row) == 2 and _number(row[0], 0) and _number(row[1], 0) and row[1] <= 126):
                return f"{row} is not a measured speed"
        return ""

    def _orders(self, snap: Snapshot) -> Tuple[Tuple[Order, ...], Dict[int, str]]:
        """The orders that can be planned, and why each other one is left out."""
        good: List[Order] = []
        out: Dict[int, str] = {}
        kinds = {t.name: t.kind for t in snap.trains}
        for o in snap.orders:
            if o.to not in self.track.unloading or not self.track.loading:
                out[o.number] = f"there is no delivery place {o.to} on this track"
            elif not _number(o.placed_at, -INF) or o.ready_at is not None and not _number(o.ready_at, -INF):
                out[o.number] = "its times make no sense"
            elif o.stage not in (TO_LOADING, LOADING, WITH_BEER, UNLOADING):
                out[o.number] = f"stage {o.stage} is unknown"
            elif o.train is not None and kinds.get(o.train) != "beer":
                out[o.number] = f"{o.train} is not a beer train on the track"
            elif any(x.number == o.number or o.train is not None and x.train == o.train for x in good):
                out[o.number] = "its number or its train has another order"
            else:
                good.append(o)
        return tuple(good), out

    def _solid_at(self, queue: Sequence[Slot]) -> int:
        return next((k for k, s in enumerate(queue) if self.track.solid(s.step[0])), len(queue) - 1)

    def _names(self, last: Step, steps: Sequence[Step]) -> Set[str]:
        """The names a train needs to go on from ``last`` through ``steps``: the turnouts between them, and in the
        last one everything up to its end turnout, where it can stop."""
        out: Set[str] = set()
        for p in reversed(self.track.along(last)):
            if not p.points:
                break
            out.update(p.names)
        for k, step in enumerate(steps):
            row = self.track.along(step)
            if k == len(steps) - 1:
                while row and row[-1].points:
                    row.pop()
            for p in row:
                out.update(p.names)
        return out

    def _held(self, w: _Work) -> Set[str]:
        out = set(w.report.covers)
        for step in w.path:
            out.update(n for p in self.track.along(step) if not p.points for n in p.names)
        granted = [s.step for s in w.queue if s.granted]
        return out | self._names(w.path[-1], granted) if granted else out

    # orders, goals and wishes
    def _goal(self, w: _Work, place: Tuple[str, float], dwell: float, weight: float) -> Goal:
        section, x = place
        half = w.report.length / 2
        return Goal(section, {True: x + half, False: self.track.length[section] - x + half}, dwell, weight)

    def _assign(self, snap: Snapshot, work: Mapping[str, _Work]) -> Dict[int, str]:
        """Orders to beer trains: the oldest order to the free train that is soonest at loading."""
        given = {o.number: o.train for o in snap.orders if o.train}
        if not self.track.loading:
            return given
        for order in sorted((o for o in snap.orders if not o.train), key=lambda o: (o.placed_at, o.number)):
            free = [w for w in work.values() if w.report.kind == "beer" and w.path and w.report.name not in given.values()
                    and not w.report.stopped_by_hand]
            if order.to not in self.track.unloading or not free:
                continue
            search = Search(self.movements)

            def time(w: _Work) -> float:
                r = self._runner(w, snap, (), 1, False, False, 0.0)
                return search.distance(r, 0, w.path[-1][0], w.path[-1][1], w.head,
                                       self._goal(w, self.track.loading[0], 0, 0), False)

            soonest = min(free, key=lambda w: (time(w), w.report.name))
            if snap.now - order.placed_at > 20 or self._can_rise(soonest, work, given):
                given[order.number] = soonest.report.name
        return given

    def _can_rise(self, w: _Work, work: Mapping[str, _Work], given: Mapping[int, str]) -> bool:
        """Whether no jam follows when this train gets beer priority now. right_of_way ranks trains standing side by
        side by their priority of the moment, so a new priority can lock up trains that stood well before."""
        crew = [x for x in work.values() if x.path]
        if self.movements.rules is None:
            return True
        ends = [(list(x.path) + [q.step for q in x.queue if q.granted])[-1] for x in crew]
        ranks = [self._rank(x, x is w or x.report.name in given.values()) for x in crew]
        row = sorted(set(ranks))
        lengths, dirs, places = [x.report.length for x in crew], [f for _, f in ends], tuple(s for s, _ in ends)
        return places not in self.plain.states(lengths, dirs) or places in self.movements.states(
            lengths, dirs, tuple(row.index(r) for r in ranks))

    def _goals(self, snap: Snapshot, work: Mapping[str, _Work]) -> Tuple[Dict[str, Tuple[Goal, ...]], str, List[_Work]]:
        """The stops of every beer train, the train that stands by at loading, and the busy ones, first one first."""
        s, load = self.settings, self.track.loading
        beers = [w for w in work.values() if w.report.kind == "beer" and w.path]
        busy = sorted((w for w in beers if w.order), key=lambda w: (-w.order.stage, w.order.placed_at, w.order.number))
        waiting = sorted((o for o in snap.orders if not o.train and all(w.order is None or w.order.number != o.number
                                                                        for w in beers)), key=lambda o: o.placed_at)
        goals: Dict[str, Tuple[Goal, ...]] = {}
        idle = [w for w in beers if not w.order and w.report.name not in self._turning and not w.report.stopped_by_hand]
        home = ""
        if load and idle:
            search = Search(self.movements)

            def time(w: _Work) -> float:
                if w.path[-1][0] == load[0][0]:
                    return -1.0
                return search.distance(self._runner(w, snap, (), 0, False, False, 0.0), 0, w.path[-1][0], w.path[-1][1],
                                       w.head, self._goal(w, load[0], 0, 0), False)

            home = min(idle, key=lambda w: (time(w), w.report.name)).report.name
            goals[home] = (self._goal(work[home], load[0], 0, .25),)
        standing_by = home
        for w in busy:
            o, row = w.order, []
            if o.stage == TO_LOADING:
                row.append(self._goal(w, load[0], s.dwell, 0))
            if o.stage < UNLOADING:
                row.append(self._goal(w, self.track.unloading[o.to], s.dwell, 1 + min(5, (snap.now - o.placed_at) / 300)))
            if waiting:
                waiting.pop(0)
                row.append(self._goal(w, load[0], s.dwell, .6))
            elif not standing_by:
                standing_by = w.report.name
                row.append(self._goal(w, load[0], 0, .1))
            goals[w.report.name] = tuple(row)
        return goals, home, busy

    def _runner(self, w: _Work, snap: Snapshot, goals: Tuple[Goal, ...], orders: int, lap: bool, turn: bool, most: float,
                refused: Optional[str] = None, free: bool = False) -> Runner:
        t, s, track = w.report, self.settings, self.track
        beer, picks, long = t.kind == "beer", s.mode == PICKS_ROUTES, t.length > 60
        line = "whole" if picks and "whole" in track.lines else t.line
        avoid = {k: v * (1 if picks and beer else 4) for k, v in track.line_cost.get(line, {}).items()}
        for k, v in track.cost.items():
            avoid[k] = v
        if long:
            avoid.update(track.cost_long)
        if refused:
            avoid[refused] = avoid.get(refused, 0) + 150
        outside = track.lines.get(line, frozenset())
        wait = 0.0
        if w.order and w.order.ready_at is not None and w.order.stage % 2:
            wait = max(0.0, w.order.ready_at - snap.now)
        if t.stopped_by_hand:
            wait = max(wait, 120.0)
        if w.late:
            wait = max(wait, 60.0)
        if refused:
            wait = max(wait, 20.0)
        if beer:
            weight = .006 * (1 + (0 if orders else 12 * max(0, min(1, (t.standing - 120) / 120))))
        else:
            weight = .02 * (1 + (0 if orders else 2) * min(3, (most - t.run) / 2150)
                            + max(0, min(15, (t.standing - (600 if orders else 240)) / 150)))
        fixed = tuple(w.path) + tuple(x.step for x in w.queue if x.granted)
        base = sum(track.length[x] for x, _ in w.path[:-1])
        g = goals[0] if goals else None
        past = bool(w.order and w.order.stage % 2 or g and g.section == w.path[-1][0] and self._beyond(w, g.at))
        head = w.head
        if g is not None and g.section == w.path[-1][0] and not past:
            head = min(head, g.at[w.path[-1][1]])
        return Runner(t.name, t.length, fixed, base + head, tuple(sorted(n for n in self._held(w) if n in self._known)),
                      not t.running, wait, t.top if w.order or orders else min(s.cruise, t.top), t.accel, t.brake, goals,
                      past and not (g and g.section == w.path[-1][0] and w.order and not w.order.stage % 2),
                      .06 if turn else 0.0, lap, weight, avoid,
                      None if w.order or beer or free or picks and orders else outside, outside, long, t.pace,
                      self._rank(w),
                      self._rank(w, w.order is None) if beer and track.loading else None)

    @staticmethod
    def _beyond(w: _Work, at: Mapping[bool, float]) -> bool:
        """Whether a train is past its stop in this block. While it runs its place is only an estimate, so there a
        reader or lift beam has the last word; one that stands beyond the stop has to go round again."""
        return not w.report.at_place and w.head > at[w.path[-1][1]] + (20 if w.report.running else 2)

    @staticmethod
    def _rank(w: _Work, delivering: Optional[bool] = None) -> Tuple[int, int]:
        """Its place in right_of_way's ranking: the lower one goes first."""
        busy = w.order is not None if delivering is None else delivering
        return rw._rank(rw.priority_of(w.report.kind, busy)), -w.report.cab

    def _stuck(self, snap: Snapshot, out: Mapping[str, Any]) -> Tuple[str, str]:
        """(a train right of way has refused for too long because of a meet, the other train of that meet). The other one
        then stands still for a moment: right of way sees no meet with a train that stands."""
        rows = sorted((v.since, n, v.behind) for n, v in out["refused"].items()
                      if v.behind and v.meet and snap.now - v.since > self.settings.patience)
        return (rows[0][1], rows[0][2]) if rows else ("", "")

    # planning
    def _plan(self, snap: Snapshot, last: Optional[Proposal], work: Dict[str, _Work], out: Dict[str, Any]) -> None:
        """A new order of movements for all trains, put into their queues when it is proven."""
        s = self.settings
        goals, home, busy = self._goals(snap, work)
        crew = [w for w in work.values() if w.path]
        orders = len([o for o in snap.orders if o.stage < UNLOADING])
        most = max((w.report.run for w in crew if w.report.kind != "beer"), default=0.0)

        def runners(free: bool = False, lap: bool = True) -> Tuple[Runner, ...]:
            rows = []
            for w in crew:
                t = w.report
                refused = out["refused"].get(t.name)
                rows.append(self._runner(w, snap, goals.get(t.name, ()), orders,
                                         lap and t.name != home and not (t.kind == "beer" and orders),
                                         t.name in self._turning, most,
                                         refused.section if refused and t.name != stuck else None, free))
            return tuple(rows)

        stuck, other = self._stuck(snap, out)
        first = next(((crew.index(w), goals[w.report.name][0].section) for w in busy if not w.order.stage % 2), None)
        place = {w.report.name: i for i, w in enumerate(crew)}
        after = tuple((place[n], place[v.behind]) for n, v in out["refused"].items()
                      if n in place and v.behind in place and n != stuck)
        if stuck in place and other in place:
            after = tuple(x for x in after if x[0] != place[other]) + ((place[other], place[stuck]),)
        # the rules of right of way are planned for, unless these trains could then never keep running at all
        movements = self.movements
        if movements.rules is not None and not movements.states(
                [w.report.length for w in crew],
                [(list(w.path) + [x.step for x in w.queue if x.granted])[-1][1] for w in crew],
                _order_of(runners())):
            movements = self.plain
        given = SearchInput(runners(), tuple(snap.blocked), orders, first, s.horizon, s.beam, s.depth, after=after,
                            # with no overtaking a train that stands by keeps every other one behind it
                            leave=40.0 if self.movements.rules is None else 0.5)
        plan = Search(movements).plan(given)
        if plan is None and out["no_plan_since"] is not None and snap.now - out["no_plan_since"] > 120:
            movements = self.plain                         # right of way will refuse some of it, but trains can close up
            plan = Search(movements).plan(replace(given, after=()))
        if plan is None and after:                         # what right of way wants first cannot go first: plan without it
            given = replace(given, after=())
            plan = Search(movements).plan(given)
        out["plans"] += 1

        def without(p: Optional[SearchPlan]) -> bool:
            return p is None or first is not None and not p.first[first[0]]

        if s.mode == FIXED_ROUTES and first is not None and snap.now - out["checked_at"] > 30:
            out["checked_at"] = snap.now
            out["problem"] = self._fixed_problem(crew, first, plan, Search(movements).plan(
                replace(given, runners=runners(free=True))))
        elif s.mode == PICKS_ROUTES or first is None:
            out["problem"] = ""
        if first is not None and without(plan):
            wide = Search(movements).plan(replace(given, beam=s.beam * 4, depth=s.depth + 4, first_weight=25.0))
            if wide is not None and (plan is None or wide.cost < plan.cost):
                plan = wide
            if without(plan):                              # no more laps until this beer has a way
                plan = Search(movements).plan(replace(given, runners=runners(lap=False), beam=s.beam * 5,
                                                           depth=s.depth + 4, first_weight=40.0)) or plan
        out["planned_at"] = snap.now
        stands = plan is not None and not plan.moves and without(plan) and not any(w.queue for w in crew)
        if plan is None:
            why = "no order of movements found"
        elif stands:
            why = "no way found for the oldest beer"
        else:
            why = prove(movements, given.runners, plan.moves, snap.blocked)
        if why or movements is self.plain and self.movements is not self.plain:
            out["no_plan_since"] = snap.now if out["no_plan_since"] is None else out["no_plan_since"]
        else:
            out["no_plan_since"] = None
        if why:
            out["failures"] += 1
            out["valid"] = any(w.queue for w in crew)      # an older proven order stays in force
            out["notices"].append(f"No new plan: {why}. " + ("The last one stays in force." if out["valid"]
                                                             else "Every train holds."))
            return
        out["valid"] = True
        for w in crew:
            w.queue = [x for x in w.queue if x.granted]
        for m in plan.moves:
            out["rank"] += 1
            w = crew[m.train]
            total = sum(self.track.length[x] for x, _ in m.way)
            x = 0.0
            for step in m.way:
                a = m.start + (m.end - m.start) * x / total
                x += self.track.length[step[0]]
                w.queue.append(Slot(step, out["rank"], snap.now + a, snap.now + m.start + (m.end - m.start) * x / total))
        self._notes(crew, plan, orders, out)

    def _fixed_problem(self, crew: Sequence[_Work], first: Tuple[int, str], plan: Optional[SearchPlan],
                       free: Optional[SearchPlan]) -> str:
        """One plain sentence when the chosen routes hold up a beer: the train, and what would solve it."""
        i = first[0]
        a = (plan.done[i] if plan else None) or 1e4
        b = (free.done[i] if free else None) or 1e4
        if free is None or a - b <= 60:
            return ""
        for m in free.moves:
            w = crew[m.train]
            outside = self.track.lines.get(w.report.line, frozenset())
            if not w.order and any(s in outside for s in m.via_and_to):
                how = "leaves no way for" if a > 9e3 else "holds up"
                much = "" if a > 9e3 else f" by about {max(1, round((a - b) / 60))} min"
                return (f"Fixed routes: {w.report.name} on its line ({w.report.line}) {how} {crew[i].report.name}{much}. "
                        f"Choose another line for {w.report.name}, or let the dispatcher pick routes, to solve it.")
        return ""

    def _notes(self, crew: Sequence[_Work], plan: SearchPlan, orders: int, out: Dict[str, Any]) -> None:
        for i, w in enumerate(crew):
            if w.report.kind == "beer":
                continue
            name, outside = w.report.name, self.track.lines.get(w.report.line, frozenset())
            off = any(m.train == i and m.start < 120 and any(s in outside for s in m.via_and_to) for m in plan.moves)
            if off and name not in out["off_line"]:
                out["off_line"].add(name)
                out["notices"].append(f"{name} leaves its line ({w.report.line}) for a while "
                                      + ("to keep the way free for a beer." if orders else "to keep traffic moving."))
            elif not off and name in out["off_line"] and w.path[-1][0] not in outside:
                out["off_line"].discard(name)
                out["notices"].append(f"{name} is back on its line ({w.report.line}).")

    def _want_turn(self, snap: Snapshot, last: Optional[Proposal], work: Mapping[str, _Work], out: Dict[str, Any]) -> None:
        """Two trains each way: one that may turn is turned at the wye, only while no beer is on order."""
        s = self.settings
        crew = [w for w in work.values() if w.path]
        for w in crew:
            if w.report.turn_wish and w.path[-1][1]:
                self._turning.add(w.report.name)
        if (not s.both_ways or s.mode != PICKS_ROUTES or snap.orders or self._turning or len(crew) < 2
                or snap.now - out["turned_at"] < 60 or not any(x.turns for x in self.track.links)):
            return
        if sum(not w.path[-1][1] for w in crew) >= len(crew) // 2:
            return
        able = [w for w in crew if w.report.may_turn and w.path[-1][1]]
        if able:
            w = max(able, key=lambda w: w.report.name)
            self._turning.add(w.report.name)
            out["turned_at"] = snap.now
            out["notices"].append(f"{w.report.name} turns at the wye so that trains run both ways.")

    def propose(self, snap: Snapshot, last: Optional[Proposal], permission: Permission) -> Proposal:
        """What every train should do now. ``last`` is the proposal before this one, or None at the start. It always
        answers: when anything goes wrong in here, every train holds."""
        try:
            return self._propose(snap, last, permission)
        except Exception as exc:                           # any mistake in the planner: nobody is left without a rule
            why = f"The traffic planner went wrong ({type(exc).__name__}: {exc}). Every train holds."
            old = last or Proposal(0.0, {}, False)
            return replace(old, now=snap.now, valid=False, notices=(why,),
                           advice={t.name: Advice(t.name, False, why, speed_step=0) for t in snap.trains})

    def _propose(self, snap: Snapshot, last: Optional[Proposal], permission: Permission) -> Proposal:
        s, track = self.settings, self.track
        self._known = frozenset(n for row in track.pieces.values() for p in row for n in p.names)
        # a block may be called by its own name or by those of its pieces
        snap = replace(snap, blocked=frozenset(snap.blocked).union(*(_block_names(track, b) for b in snap.blocked)))
        orders, left_out = self._orders(snap)
        snap = replace(snap, orders=orders)
        out: Dict[str, Any] = {
            "notices": [], "problem": last.problem if last else "", "valid": last.valid if last else False,
            "refused": {k: v for k, v in (last.refused if last else {}).items() if v.until > snap.now},
            "off_line": set(last.off_line) if last else set(), "planned_at": last.planned_at if last else -INF,
            "turned_at": last.turned_at if last else -INF, "checked_at": last.checked_at if last else -INF,
            "no_plan_since": last.no_plan_since if last else None, "rank": last.rank if last else 0,
            "plans": last.plans if last else 0, "failures": last.failures if last else 0}
        work, faults = self._sync(snap, last)
        for name, why in faults.items():
            if last is None or last.faults.get(name) != why:
                out["notices"].append(why + ".")
        out["notices"] += [f"Order {n} is left out: {why}." for n, why in left_out.items()
                           if last is None or last.left_out.get(n) != why]
        assigned = {o.number: o.train for o in snap.orders if o.train} if faults else self._assign(snap, work)
        by_train = {assigned[o.number]: o for o in snap.orders if o.number in assigned}
        for w in work.values():
            w.order = by_train.get(w.report.name)
        self._turning: Set[str] = {n for n in (last.turning if last else ()) if n in work and work[n].path and work[n].path[-1][1]
                                   and not work[n].order}
        if not faults:
            self._want_turn(snap, last, work, out)

        trigger = (tuple(sorted((o.number, o.stage, assigned.get(o.number, "")) for o in snap.orders)), tuple(sorted(self._turning)),
                   tuple(sorted(work)), s.mode, tuple(sorted(snap.blocked)), tuple(sorted(faults)),
                   tuple(sorted(w.report.name for w in work.values() if w.late or w.report.stopped_by_hand)),
                   tuple(sorted((k, v.behind, snap.now - v.since > s.patience) for k, v in out["refused"].items())))
        age = snap.now - out["planned_at"]
        if faults:                                         # never guess where a train is: hold, and plan when it is known
            out["valid"] = False
            for w in work.values():
                w.queue = [x for x in w.queue if x.granted]
        elif work and (last is None or trigger != last.trigger and age >= 1.5 or age > s.replan or not out["valid"] and age >= 5):
            self._plan(snap, last, work, out)
        else:
            trigger = last.trigger if last else trigger    # still to be planned for
        advice = self._release(snap, work, faults, out, permission)
        gone = [n for n in (last.paths if last else ()) if n in faults and n not in work]      # their track stays theirs
        return Proposal(snap.now, advice, out["valid"], tuple(out["notices"]), out["problem"], assigned,
                        frozenset(self._turning), {**{n: last.queue.get(n, ()) for n in gone}, **{n: tuple(w.queue) for n, w in work.items()}},
                        {**{n: last.paths[n] for n in gone}, **{n: tuple(w.path) for n, w in work.items()}}, out["refused"],
                        frozenset(out["off_line"]), faults, left_out, out["planned_at"], out["turned_at"], out["checked_at"], out["rank"], out["no_plan_since"], trigger, out["plans"],
                        out["failures"])

    # letting trains go
    def _release(self, snap: Snapshot, work: Dict[str, _Work], faults: Mapping[str, str], out: Dict[str, Any],
                 permission: Permission) -> Dict[str, Advice]:
        s, track = self.settings, self.track
        held = {n: self._held(w) if w.path else set(w.report.covers) for n, w in work.items()}
        advice: Dict[str, Advice] = {}
        # what the detectors show of all other trains
        taken = {n: set().union(*(w.report.covers for m, w in work.items() if m != n)) for n in work}
        stuck, other = self._stuck(snap, out)

        def turn_of(w: _Work) -> Tuple[int, str]:
            return next((x.rank for x in w.queue if not x.granted), 1 << 60), w.report.name

        def earlier(name: str, rank: int, needs: Set[str]) -> str:
            """A train ranked before that still has to get any of ``needs``."""
            for other in work.values():
                if other.report.name == name or not other.path:
                    continue
                before = other.path[-1]
                for x in other.queue:
                    if not x.granted and x.rank < rank and needs & self._names(before, (x.step,)):
                        return other.report.name
                    before = x.step
            return ""

        def bars(w: _Work, rank: int, to: Step) -> str:
            """A train ranked before that right of way would not let go on if ``w`` stood at ``to``."""
            rules = self.movements.rules
            for u in work.values() if rules is not None else ():
                way = tuple(x.step for x in u.queue if x.rank < rank)
                if u is w or not way:
                    continue
                ahead, beside = rules.on_way(u.path[-1], way)
                if to in ahead or to in beside and self._rank(w) < self._rank(u):
                    return u.report.name
            return ""

        for w in sorted(work.values(), key=turn_of):
            t, name = w.report, w.report.name
            points: List[Tuple[str, str]] = []
            why = beyond = ""                              # why it holds at once; why it gets no further than its block
            if not w.path:
                advice[name] = Advice(name, False, faults.get(name, "its place is not known") + ".")
                continue
            goals = self._goal_section(w)
            here = w.path[-1]
            waits = w.order is not None and w.order.stage % 2 == 1 and (w.order.ready_at is None or w.order.ready_at > snap.now)
            at_goal = goals is not None and goals[0] == here[0] and not waits
            passed = at_goal and self._beyond(w, goals[1])
            if permission.halted:
                why = permission.halted
            elif faults:
                why = faults.get(name) or "Every train holds: " + next(iter(faults.values()))
            elif t.stopped_by_hand:
                why = "stopped by hand"
            elif waits:
                why = "loading" if w.order.stage == LOADING else "unloading"
            asked = 0
            start = here
            k = 0
            while not why and k < len(w.queue) and asked < s.look_ahead:
                if at_goal and not passed or goals is not None and start != here and start[0] == goals[0]:
                    break                                  # it stops here first
                end = k + self._solid_at(w.queue[k:])
                group = w.queue[k:end + 1]
                needs = self._names(start, [x.step for x in group])
                if group[0].granted:
                    # still allowed? What was clear when it was given may not be so any more
                    on_it = bool(needs & t.covers)
                    shut = sorted(needs & (snap.blocked | taken[name]))
                    if shut:
                        answer = Answer(False, f"{shut[0]} is not clear any more")
                    elif on_it:
                        answer = permission.ahead(name, start, group[-1].step)
                    else:
                        answer = permission.ask(name, start, group[-1].step)
                    if not answer.allowed and on_it and not k:
                        why = f"stops on the turnouts: {answer.reason}"
                        break
                    if not on_it or not answer.allowed:
                        if not answer.allowed:
                            beyond = self._refusal(name, group[-1].step[0], answer, snap, out)
                            if not t.running and not on_it:              # it stands before the turnouts: give the track back
                                w.queue[k:] = [replace(x, granted=False) for x in w.queue[k:]]
                                held[name] = self._held(w)
                            break
                        points += answer.points
                    permission.give(name, group[-1].step)
                    if answer.to_set:
                        beyond = "waits until " + " and ".join(f"{t} is set {p}" for t, p in answer.to_set)
                        break
                else:
                    room = sum(track.length[x.step[0]] for x in w.queue[:k]) + track.length[here[0]] - w.head
                    if k and room > 1.25 * (t.top * track.speed) ** 2 / (2 * t.brake * track.speed) + 30:
                        break                              # enough track to run on: leave the rest to others
                    if name == other:
                        beyond = f"stands still so that right of way lets {stuck} go"
                        break
                    blocked = needs & snap.blocked
                    holder = next((n for n in held if n != name and held[n] & needs), "")
                    before = "" if holder else (earlier(name, group[0].rank, needs)
                                                or bars(w, group[0].rank, group[-1].step))
                    if blocked or holder or before:
                        if not k:
                            beyond = (f"waits: {sorted(blocked)[0]} is not known to be clear" if blocked
                                      else f"waits until {holder or before} has passed")
                        break
                    answer = permission.ask(name, start, group[-1].step)
                    if not answer.allowed:
                        beyond = self._refusal(name, group[-1].step[0], answer, snap, out)
                        break
                    points += answer.points
                    permission.give(name, group[-1].step)
                    w.queue[k:end + 1] = [replace(x, granted=True) for x in group]
                    held[name] |= needs
                    if answer.to_set:                      # reserved, and the turnouts are wanted; it goes when they are set
                        beyond = "waits until " + " and ".join(f"{t} is set {p}" for t, p in answer.to_set)
                        break
                k, start, asked = end + 1, group[-1].step, asked + 1
            granted = [] if why else w.queue[:k]           # allowed at this moment, not only once
            until = granted[-1].step if granted else here
            if goals is not None and until[0] == goals[0] and not passed:
                stop = (until[0], goals[1][until[1]])
            else:
                stop = (until[0], track.stop(*until))
            # it may always run on to the stopping place of the block it is in, until its tail is off the turnouts
            behind = {n for step in w.path[:-1] for p in track.along(step) for n in p.names}
            for p in track.along(here):
                if not p.points:
                    break
                behind.update(p.names)
            if w.overrun and behind & t.covers and not why:
                why = "its tail should have left the turnouts long ago: it stops, and a person must look"
            there = t.at_place or not granted and w.head >= stop[1] - 1 and not behind & t.covers
            go = not why and not there
            if why:
                points = []
            if there and not why:
                why = beyond or ("stands by at its stop" if goals is not None and at_goal else
                                 "no plan yet: it holds" if not out["valid"] else "stands at the end of its plan")
            mph = 0.0
            if go:
                room = stop[1] - w.head + (track.length[here[0]] if granted else 0)
                room += sum(track.length[x.step[0]] for x in granted[:-1])
                top = t.top if w.order or snap.orders else min(s.cruise, t.top)
                mph = max(2.0, min(top, math.sqrt(2 * t.brake * max(0.0, room) / track.speed)))
            advice[name] = Advice(name, go, why or f"goes as far as {until[0]}" + (f", then {beyond}" if beyond else ""), mph, speed_step(mph, t.steps), until, stop,
                                  tuple(w.queue), tuple(dict.fromkeys(points)))
        return advice

    def _refusal(self, name: str, section: str, answer: Answer, snap: Snapshot, out: Dict[str, Any]) -> str:
        """Right of way said no: the train holds, and the next plan is made with that in mind."""
        before = out["refused"].get(name)
        if before is None:
            out["notices"].append(f"Right of way holds {name} before {section}: {answer.reason}")
        out["refused"][name] = Refusal(section, snap.now + 20, answer.behind, snap.now if before is None else before.since,
                                       answer.meet)
        return f"right of way: {answer.reason}"

    def _goal_section(self, w: _Work) -> Optional[Tuple[str, Mapping[bool, float]]]:
        """The next place this train must stop at, or None."""
        if w.report.kind != "beer" or not self.track.loading:
            return None
        if w.order is None:
            if w.queue or w.path[-1][0] != self.track.loading[0][0] or w.report.name in self._turning:
                return None
            place = self.track.loading[0]
        elif w.order.stage == TO_LOADING:
            place = self.track.loading[0]
        elif w.order.stage == WITH_BEER:
            place = self.track.unloading[w.order.to]
        else:
            return None
        g = self._goal(w, place, 0, 0)
        return g.section, g.at


# -- the command line: a plan for one moment, from files ------------------------------------

def _train_from(raw: Mapping[str, Any]) -> TrainReport:
    row = dict(raw)
    row["length"] = row.pop("length_mm") * UNITS_PER_M / 1000.0
    for key in ("seen_offset", "since_seen", "run"):
        if key + "_mm" in row:
            row[key] = row.pop(key + "_mm") * UNITS_PER_M / 1000.0
    row["head"] = tuple(row["head"]) if row.get("head") else None
    row["covers"] = frozenset(row.get("covers", ()))
    row["behind"] = tuple(tuple(s) for s in row.get("behind", ()))
    row["steps"] = tuple(tuple(s) for s in row.get("steps", ()))
    return TrainReport(**row)


def signals_of(folder: pathlib.Path) -> sig.Track:
    """The blocks and turnouts of a layout folder, from its block_signals.toml."""
    with open(folder / "block_signals.toml", "rb") as f:
        raw = tomllib.load(f)
    blocks = [b["id"] for b in raw["blocks"]]
    owners = [str(p).split(".")[0] for pair in raw["connections"] for p in pair]
    return sig.parse_signals({"connections": raw["connections"]}, blocks, sorted(set(owners) - set(blocks)))


def describe(proposal: Proposal) -> List[str]:
    """The plan in plain lines."""
    lines = [f"{a.name}: {'go' if a.go else 'hold'} - {a.reason}" + (f" at {a.mph:.0f} scale mph" if a.go else "")
             for a in proposal.advice.values()]
    for a in proposal.advice.values():
        for turnout, position in a.points:
            lines.append(f"{turnout} wanted {position} for {a.name}")
    return lines + list(proposal.notices) + ([proposal.problem] if proposal.problem else [])


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Print the plan for one snapshot file. DRY RUN: it reads files and prints, nothing else. Nothing starts this
    by itself, and it is not in the Throttle window: a plan takes up to a few seconds, and that window has the
    EMERGENCY STOP button, which must never wait for it."""
    parser = argparse.ArgumentParser(description="Traffic planner (DRY RUN: prints a plan, sends nothing).")
    parser.add_argument("--layout", type=pathlib.Path, required=True, help="layout folder (block_signals.toml)")
    parser.add_argument("--snapshot", type=pathlib.Path, required=True,
                        help="JSON: lengths_mm, trains, occupancy, turnouts, ir_clear (docs/traffic-planner.md)")
    parser.add_argument("--fixed-routes", action="store_true", help="keep the routes the person chose")
    parser.add_argument("--json", action="store_true", help="print the plan as JSON")
    args = parser.parse_args(argv)
    try:
        raw = json.loads(args.snapshot.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("the snapshot file must hold one JSON object")
        signals = signals_of(args.layout)
        track = track_from_signals(signals, raw.get("lengths_mm", {}), raw.get("turnout_mm", 150.0))
        trains = tuple(_train_from(t) for t in raw["trains"])
        for t in trains:
            if isinstance(t.cab, bool) or not isinstance(t.cab, int):
                raise ValueError(f"{t.name}: cab must be a whole number")
        snap = Snapshot(raw.get("now", 0.0), trains, tuple(Order(**o) for o in raw.get("orders", ())),
                        frozenset(raw.get("blocked", ())))
        gate = RightOfWayGate(track, signals, trains, raw.get("occupancy", {}), raw.get("turnouts", {}), raw.get("ir_clear", {}),
                              [o.train for o in snap.orders if o.train], halt=raw.get("halt"))
    except (OSError, ValueError, KeyError, TypeError) as exc:          # TrackError and SignalError are ValueErrors
        print(f"No traffic plan: {exc}")
        return 2
    planner = TrafficPlanner(track, Settings(mode=FIXED_ROUTES if args.fixed_routes else PICKS_ROUTES), signals)
    proposal = planner.propose(snap, None, gate)
    print(json.dumps(proposal.as_dict(), indent=2) if args.json else "\n".join(["DRY RUN: a plan only"] + describe(proposal)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
