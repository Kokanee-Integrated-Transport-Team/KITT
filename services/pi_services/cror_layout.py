"""CROR signal locations and routes, worked out from a layout's track connections (docs/cror-signals.md).

Every turnout leg that joins a block gets a signal location facing trains that come off that block
toward the points (docs/cror-signals.md 2.3):

- ``<turnout>F`` on the trunk side (facing moves, two routes: straight and diverging);
- ``<turnout>M`` on the straight leg and ``<turnout>S`` on the diverging leg (trailing moves, one route).

For each route this module lists the turnouts and their wanted positions, the blocks up to the next
signal, the next signal, and the route's speed (Slow when any turnout on it is diverging). Turnouts that
join each other directly, with no block between (a crossover), are part of one route and get no signal
between them. A dead end ahead gives no next signal, which the aspect logic treats as Stop (411 or 435
at most). A turnout leg with nothing connected gives no route: no signal ever clears onto undescribed
track, and a location left with no route is dropped. ``incomplete`` lists such legs and turnouts.

Refused with CrorLayoutError, by ``locations`` and so by ``load``:

- a route whose next signal is not itself a location in the result (its turnout has no connected way on, or
  is not in the turnouts given): the signal before it would clear toward a stopping point that does not
  exist. ``incomplete`` lists each such route instead of refusing it;
- a turnout on the track that is not in the turnouts given: its legs would have no signals. ``incomplete``
  lists it instead of refusing it;
- a turnout met twice on one path;
- any track that reverses a train's direction (a balloon, a reversing loop, a wye: ``reversing`` finds them by
  giving every block and turnout one running direction), until reversing sections are designed
  (docs/cror-signals.md Q10).

A layout that is not refused can still have open legs: a caller must treat a non-empty ``incomplete`` as not
usable for running.

Not produced here: arm signals (D-649, docs/cror-signals.md 3.10) and block signals, which wait for Q10. The
zone-entrance limit (D-649, D-669) is applied in cror_aspects (zone_entrance, zone_position), not here.

The track description is the ``connections`` list of the layout folder's block_signals.toml, validated
by ``link_signals.parse_signals``. Pure functions: no I/O apart from ``load``, no device, no command.
Python 3.11. Standard library only.
"""

from __future__ import annotations

import pathlib
import tomllib
from dataclasses import dataclass
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from services.pi_services import dispatch_map as dm
from services.pi_services import link_signals as ls

STRAIGHT, DIVERGING, TRUNK = ls.STRAIGHT, ls.DIVERGING, "trunk"
NORMAL, SLOW = "normal", "slow"    # the same words as cror_aspects
SUFFIX = {TRUNK: "F", STRAIGHT: "M", DIVERGING: "S"}


class CrorLayoutError(ValueError):
    """The track cannot be turned into signal locations."""


@dataclass(frozen=True)
class Route:
    signal: str
    turnouts: Tuple[Tuple[str, str], ...]   # (turnout, wanted position), in the order a train meets them
    blocks: Tuple[str, ...]                 # blocks entered, in order, up to the next signal
    next_signal: Optional[str]              # None: a dead end ahead
    overlap: Tuple[str, ...] = ()           # the next signal's turnout and every turnout a train that ran
                                            # past that signal could reach through direct turnout joints, in
                                            # its direction of travel: their points and foul zones are
                                            # reserved with the route (docs/cror-signals.md 3.2 input 7)

    @property
    def speed(self) -> str:
        return SLOW if any(pos == DIVERGING for _, pos in self.turnouts) else NORMAL


@dataclass(frozen=True)
class Location:
    name: str
    turnout: str
    leg: str            # the leg the signal stands on: trunk, straight or diverging
    approach: str       # the block a train is in when it approaches this signal
    routes: Tuple[Route, ...]


def _signal_name(turnout: str, leg: str) -> str:
    return f"{turnout}{SUFFIX[leg]}"


def _ends(port: ls.Port, blocks) -> int:
    """1 for a port at the "forward" end of its element (a block's B end, a turnout's straight or diverging
    leg), 0 for the other end (a block's A end, a turnout's trunk)."""
    if port.owner in blocks:
        return 1 if port.side == "B" else 0
    return 0 if port.side == TRUNK else 1


def reversing(track: ls.Track) -> List[str]:
    """Every connection at which no single running direction fits: track that turns a train round (a
    balloon, a reversing loop, a wye). Each block and turnout is given a direction (forward or back); a
    connection must join a forward end to a back end in running order. Returns one line per conflict."""
    flip: Dict[str, int] = {}
    problems: List[str] = []
    seen = set()
    owners = sorted({p.owner for p in track.peers})
    for root in owners:
        if root in flip:
            continue
        flip[root] = 0
        queue = [root]
        while queue:
            owner = queue.pop()
            for port, peer in track.peers.items():
                if port.owner != owner:
                    continue
                key = tuple(sorted((str(port), str(peer))))
                need = 1 ^ _ends(port, track.blocks) ^ _ends(peer, track.blocks) ^ flip[owner]
                if peer.owner not in flip:
                    flip[peer.owner] = need
                    queue.append(peer.owner)
                elif flip[peer.owner] != need and key not in seen:
                    seen.add(key)
                    problems.append(f"{port} to {peer}: reverses the running direction")
    return problems


def _overlap(track: ls.Track, turnout: str, entered: str) -> Tuple[str, ...]:
    """``turnout`` and every turnout a train entering it by ``entered`` could reach through direct
    turnout-to-turnout joints, keeping its direction of travel."""
    found = [turnout]
    stack = [(turnout, entered)]
    while stack:
        tn, leg_in = stack.pop()
        for leg_out in ((STRAIGHT, DIVERGING) if leg_in == TRUNK else (TRUNK,)):
            peer = track.peers.get(ls.Port(tn, leg_out))
            if peer is not None and peer.owner not in track.blocks and peer.owner not in found:
                found.append(peer.owner)
                stack.append((peer.owner, peer.side))
    return tuple(found)


def _walk(track: ls.Track, signal: str, turnout: str, leg_in: str) -> List[Route]:
    """Every route from the signal on ``turnout``'s ``leg_in`` leg, entering the points from that leg.

    No step limit is needed: each port has one peer (link_signals), so a run of blocks always ends at a
    turnout leg or a dead end, and a turnout met twice is refused."""
    routes: List[Route] = []
    # stack of (turnout, leg entered, turnouts so far)
    stack = [(turnout, leg_in, ())]
    while stack:
        tn, entered, ts = stack.pop()
        if any(t == tn for t, _ in ts):
            raise CrorLayoutError(f"{signal}: route meets {tn} twice (a loop of turnouts with no block)")
        exits = (STRAIGHT, DIVERGING) if entered == TRUNK else (TRUNK,)
        for leg_out in exits:
            if leg_out != TRUNK:
                here = ts + ((tn, leg_out),)
            else:
                here = ts + ((tn, entered),)
            peer = track.peers.get(ls.Port(tn, leg_out))
            blocks: Tuple[str, ...] = ()
            # follow blocks (block to block joints continue) until a turnout leg or a dead end
            while peer is not None and peer.owner in track.blocks:
                blocks = blocks + (peer.owner,)
                peer = track.peers.get(ls.Port(peer.owner, ls._opposite(peer.side)))
            if not blocks and peer is None:
                continue   # a leg with nothing connected: no route over it
            if peer is None:
                routes.append(Route(signal, here, blocks, None))
            elif blocks:
                # arrived at a turnout leg from a block: that leg has a signal location
                routes.append(Route(signal, here, blocks, _signal_name(peer.owner, peer.side),
                                    _overlap(track, peer.owner, peer.side)))
            else:
                # turnout joined straight to turnout: no signal between them, keep going
                stack.append((peer.owner, peer.side, here))
    return routes


def _locations(track: ls.Track, turnouts: Sequence[str]) -> Dict[str, Location]:
    """``locations`` without the check that every next signal is a location. Not for signals: only
    ``locations`` and ``incomplete`` use it."""
    if isinstance(turnouts, str):   # "T1" in "T1T2" is a substring test: a string would hide turnouts
        raise CrorLayoutError("turnouts must be a list of turnout names, not a string")
    turned = reversing(track)
    if turned:
        raise CrorLayoutError("reversing track, not supported until reversing sections are designed (Q10): "
                              + "; ".join(turned))
    out: Dict[str, Location] = {}
    for tn in turnouts:
        for leg in (TRUNK, STRAIGHT, DIVERGING):
            peer = track.peers.get(ls.Port(tn, leg))
            if peer is None or peer.owner not in track.blocks:
                continue
            name = _signal_name(tn, leg)
            routes = tuple(sorted(_walk(track, name, tn, leg), key=lambda r: r.turnouts))
            if routes:
                out[name] = Location(name, tn, leg, peer.owner, routes)
    return out


def _missing_next(locs: Mapping[str, Location]) -> List[str]:
    """One line per route whose next signal is not a location in ``locs``."""
    return [f"{loc.name}: route over {', '.join(f'{t} {p}' for t, p in route.turnouts)} leads to "
            f"{route.next_signal}, which is not a signal location"
            for loc in locs.values() for route in loc.routes
            if route.next_signal is not None and route.next_signal not in locs]


def _not_given(track: ls.Track, turnouts: Sequence[str]) -> List[str]:
    """One line per turnout that is on the track but not in ``turnouts``."""
    return [f"{owner}: on the track but not in the turnouts given"
            for owner in sorted({p.owner for p in track.peers})
            if owner not in track.blocks and owner not in turnouts]


def locations(track: ls.Track, turnouts: Sequence[str]) -> Dict[str, Location]:
    """Every signal location, keyed by name (``T1F``, ``T1M``, ``T1S``), in turnout order. Every route's next
    signal is None or a key of the result. ``turnouts`` must name every turnout on the track. Raises
    CrorLayoutError when it does not or is a string, when a route's next signal is not a location, when a route meets a
    turnout twice, and on track that reverses a train (``reversing``) until Q10."""
    out = _locations(track, turnouts)
    missing = _not_given(track, turnouts) + _missing_next(out)
    if missing:
        raise CrorLayoutError("incomplete track: " + "; ".join(missing))
    return out


def incomplete(track: ls.Track, turnouts: Sequence[str]) -> List[str]:
    """One line per turnout leg with nothing connected, per turnout with no signal location and no route over
    it, per turnout on the track that ``turnouts`` leaves out, and per route whose next signal is not a
    location. Such legs get no route and such turnouts no signals (docs/cror-signals.md 5.2); ``locations``
    refuses the last two. A turnout whose legs all join other turnouts (inside a ladder) has no location of
    its own and is not listed when a route runs over it. A layout with any line here must not be used for
    running. Raises CrorLayoutError only where ``locations`` does for another reason (reversing track, a
    turnout met twice, a string for ``turnouts``)."""
    problems: List[str] = []
    locs = _locations(track, turnouts)
    # a location's own turnout is always on its routes, and a location has at least one route
    covered = {tn for loc in locs.values() for route in loc.routes for tn, _ in route.turnouts}
    for tn in turnouts:
        for leg in (TRUNK, STRAIGHT, DIVERGING):
            if track.peers.get(ls.Port(tn, leg)) is None:
                problems.append(f"{tn}.{leg}: nothing connected")
        if tn not in covered:
            problems.append(f"{tn}: no signal location")
    return problems + _not_given(track, turnouts) + _missing_next(locs)


def load(folder: pathlib.Path, blocks: Sequence[str], turnouts: Sequence[str]) -> Dict[str, Location]:
    """Read ``folder``/block_signals.toml and work out the signal locations. Refuses (CrorLayoutError) what
    ``locations`` refuses, a route to a missing next signal included. It does not refuse every open leg: a
    caller must also call ``incomplete`` and treat a non-empty list as not usable for running."""
    try:
        dm.refuse_planned_folder(folder, "The CROR signal layout")
    except dm.MapError as exc:
        raise CrorLayoutError(str(exc)) from exc
    with open(folder / "block_signals.toml", "rb") as fh:
        data = tomllib.load(fh)
    track = ls.parse_signals({"connections": data.get("connections")}, blocks, turnouts)
    return locations(track, turnouts)


def chain(locs: Mapping[str, Location], start: str, positions: Mapping[str, str], limit: int = 50) -> List[str]:
    """The signals a train meets from ``start`` with the turnouts set as ``positions``: for a facing
    signal, the route whose turnouts all match ``positions``. Stops at a dead end, an unset turnout, a
    signal already met or a name that is not in ``locs``, which is not listed: every name returned is a
    location, and a ``start`` that is not one gives an empty list. Also stops after ``limit`` signals."""
    seen: List[str] = []
    name: Optional[str] = start
    while name in locs and name not in seen and len(seen) < limit:
        seen.append(name)
        match = [r for r in locs[name].routes if all(positions.get(t) == p for t, p in r.turnouts)]
        if len(match) != 1:
            break
        name = match[0].next_signal
    return seen


def district_errors(locs: Mapping[str, Location], block_district: Mapping[str, str],
                    turnout_district: Mapping[str, str]) -> List[str]:
    """D-581: list every signal whose routes, up to its next signal, reach a block or turnout outside the
    district of the controller that shows it (its own turnout's district). An unknown district is listed.

    With a signal on every turnout leg, both directions over the track between two turnouts are signalled
    by those two turnouts' controllers, so any layout split into two or more districts lists at least one
    signal: D-581 option (b) cannot be met by moving gaps alone. Each signal listed needs the D-581
    fallback (a second DCC-presence input on its controller, a new card) or an owner decision
    (docs/cror-signals.md 5.2)."""
    problems: List[str] = []

    def add(line: str) -> None:
        if line not in problems:
            problems.append(line)

    for name, loc in locs.items():
        own = turnout_district.get(loc.turnout)
        if own is None:
            add(f"{name}: district of {loc.turnout} not known")
            continue
        for route in loc.routes:
            # The overlap turnouts are checked too: the route reserves them (3.2 input 7).
            for tn in [t for t, _ in route.turnouts] + list(route.overlap):
                d = turnout_district.get(tn)
                if d != own:
                    add(f"{name}: turnout {tn} is in {d or 'an unknown district'}, not {own}")
            for b in route.blocks:
                d = block_district.get(b)
                if d != own:
                    add(f"{name}: block {b} is in {d or 'an unknown district'}, not {own}")
    return problems
