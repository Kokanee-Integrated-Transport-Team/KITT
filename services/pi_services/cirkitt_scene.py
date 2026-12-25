"""Where cirKITT Designer draws things: boxes for placed parts, pins on their sides, wires between
them, and what a click at a point hits. Pure geometry, so it is tested without a window.

The drawing makes its own places from the wires, so nothing lies on anything else (it does not use the
System page's positions). Parts stand in columns: a wire leads from its ``from`` part to its ``to`` part one
column or more to the right (a wire back to an earlier part is followed the other way). Between two columns
runs a channel with room for the labels and one upright track for each wire. A wire that passes a column goes
through a free gap between that column's boxes. Wired groups with no wire between them stand one above the
other; parts with no wire stand in rows at the bottom. A box shows only the pins that are wired, a pin with
wires both ways on both its sides.

Widths of texts are estimated (text_width), on the safe side, so a label's box is the room it may need.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

Point = Tuple[float, float]
Rect = Tuple[float, float, float, float]          # x, y, w, h
PIN_STEP = 27.0           # room for a wire's two label lines, one above and one below it
TITLE_LINE = 13.0
PART_LINE = 14.0          # the part id, the status word and the stage badge
NOTE_LINE = 13.0          # kept free at the foot of a system device's box, for LIVE's note
STUB = 12.0
TRACK_STEP = 9.0
ROW_GAP = 16.0
LANE_GAP = 34.0           # between boxes in a column that wires pass
LABEL_HALF = 13.0
MARGIN = 12.0
TITLE_PX, TEXT_PX = 11.0, 9.0
MIN_BOX_W, MAX_BOX_W = 110.0, 250.0
# Insulation colours by name -> RGB (0..1). Unknown names are drawn grey.
COLOURS: Dict[str, Tuple[float, float, float]] = {
    "red": (0.78, 0.16, 0.16), "black": (0.13, 0.13, 0.13), "white": (0.72, 0.72, 0.72),
    "yellow": (0.85, 0.68, 0.0), "green": (0.10, 0.50, 0.22), "blue": (0.08, 0.40, 0.75),
    "orange": (0.90, 0.45, 0.05), "brown": (0.45, 0.28, 0.12), "grey": (0.55, 0.55, 0.55),
    "gray": (0.55, 0.55, 0.55), "purple": (0.45, 0.20, 0.60), "violet": (0.45, 0.20, 0.60),
}
UNKNOWN_RGB = (0.62, 0.62, 0.62)
STATUS_WORDS = {ls.PLACEHOLDER: "PLACEHOLDER", cm.PLANNED: "PLANNED"}      # known has no word
STATUS_TEXT = {ls.PLACEHOLDER: "PLACEHOLDER (not known yet)",
               cm.PLANNED: "PLANNED (a design value: not installed, not measured)"}


@dataclass
class PinMark:
    name: str
    at: Point            # where the wire attaches (on the box edge)
    left: bool           # on the box's left side


@dataclass
class Box:
    place: str
    title: str
    ref: str
    part: str
    x: float
    y: float
    w: float
    h: float
    placeholder: bool          # not known: a placeholder or planned place, drawn grey and dashed
    pins: Dict[str, PinMark] = field(default_factory=dict)
    stage: str = ""            # the device inventory's stage for this place, "" when it has no item
    badge: str = ""            # the badge text, when it is not just the stage (a retired item's reason)
    mark: str = ""             # PLACEHOLDER or PLANNED, "" when known
    title_lines: Tuple[str, ...] = ()              # ref and title, broken to fit the box
    twins: Dict[str, PinMark] = field(default_factory=dict)    # the right-hand mark of a pin that has two

    @property
    def part_y(self) -> float:
        """The top of the line with the part id, the status word and the badge."""
        return self.y + 4 + TITLE_LINE * len(self.title_lines)

    @property
    def part_text(self) -> str:
        return self.part + (f"  {self.mark}" if self.mark else "")

    def marks(self) -> List[PinMark]:
        return list(self.pins.values()) + list(self.twins.values())

    def contains(self, p: Point) -> bool:
        return self.x <= p[0] <= self.x + self.w and self.y <= p[1] <= self.y + self.h


@dataclass
class Trace:
    wire: str
    points: List[Point]
    rgb: Tuple[float, float, float]
    dashed: bool
    width: float
    label: str
    label_lines: Tuple[str, str] = ("", "")     # above the wire, below it
    label_rect: Rect = (0.0, 0.0, 0.0, 0.0)     # the room both lines take


@dataclass
class Scene:
    boxes: Dict[str, Box]
    traces: List[Trace]
    width: float          # the drawing's extent, from (left, top)
    height: float
    left: float = 0.0
    top: float = 0.0


def text_width(words: str, size: float, bold: bool = False) -> float:
    """About how wide a text is, a little more than the usual fonts take."""
    return len(words) * size * (0.62 if bold else 0.60)


def wire_rgb(colour: str) -> Tuple[float, float, float]:
    """The first colour named ("red/black" -> red); grey when none is recorded or known."""
    first = colour.replace(",", "/").split("/")[0].strip().lower()
    return COLOURS.get(first, UNKNOWN_RGB)


def wire_width(awg: Optional[int]) -> float:
    """Heavier gauge, wider line: 30 AWG 1 px ... 10 AWG 6 px; unknown 1.5 px."""
    return 1.5 if awg is None else 1.0 + (30 - awg) * 0.25


# -- the layout -------------------------------------------------------------------------------

def _groups(wiring: cm.Wiring) -> Tuple[List[List[str]], List[str]]:
    """(the places of each wired group, the places with no wire), in the files' order."""
    near: Dict[str, List[str]] = {}
    for wire in wiring.wires:
        near.setdefault(wire.a[0], []).append(wire.b[0])
        near.setdefault(wire.b[0], []).append(wire.a[0])
    order, groups, seen = list(wiring.places), [], set()
    for start in order:
        if start in seen or start not in near:
            continue
        found, stack = {start}, [start]
        while stack:
            for other in near[stack.pop()]:
                if other not in found:
                    found.add(other)
                    stack.append(other)
        seen |= found
        groups.append([p for p in order if p in found])
    return groups, [p for p in order if p not in near]


def _columns(wiring: cm.Wiring, group: Sequence[str]) -> Dict[str, int]:
    """Each place's column: the longest way to it along the wires, wires that close a loop left out."""
    members, out = set(group), {p: [] for p in group}
    for wire in wiring.wires:
        a, b = wire.a[0], wire.b[0]
        if a in members and a != b and b not in out[a]:
            out[a].append(b)
    entered = {b for targets in out.values() for b in targets}
    done, open_, finished, ahead = set(), set(), [], {p: [] for p in group}
    for root in [p for p in group if p not in entered] + list(group):
        if root in done:
            continue
        stack = [(root, iter(out[root]))]
        open_.add(root)
        while stack:
            place, rest = stack[-1]
            for target in rest:
                if target in open_:
                    continue                      # it closes a loop: the wire is drawn back
                ahead[place].append(target)
                if target not in done:
                    open_.add(target)
                    stack.append((target, iter(out[target])))
                    break
            else:
                stack.pop()
                open_.discard(place)
                done.add(place)
                finished.append(place)
    column = {p: 0 for p in group}
    for place in reversed(finished):
        for target in ahead[place]:
            column[target] = max(column[target], column[place] + 1)
    for place in finished:                        # a part that only feeds stands beside what it feeds
        if place not in entered and ahead[place]:
            column[place] = min(column[t] for t in ahead[place]) - 1
    return column


def _title_lines(words: str, width: float) -> Tuple[str, ...]:
    """``words`` broken into lines of ``width``; a word that is wider alone is cut."""
    lines, now = [], ""
    for word in words.split():
        trial = f"{now} {word}" if now else word
        if now and text_width(trial, TITLE_PX, True) > width:
            lines.append(now)
            trial = word
        while text_width(trial, TITLE_PX, True) > width and len(trial) > 2:
            keep = max(1, int(width / text_width("x", TITLE_PX, True)))
            lines.append(trial[:keep])
            trial = trial[keep:]
        now = trial
    return tuple(lines + [now]) if now else tuple(lines)


def _size(box: Box, lefts: Sequence[str], rights: Sequence[str], rows: int, foot: float) -> None:
    """The narrowest box with at most two title lines that holds its texts; sets w, h and title_lines."""
    badge = text_width(box.stage.upper(), TEXT_PX, True) + 22 if box.stage else 0.0
    pins = (max((text_width(n, TEXT_PX) for n in lefts), default=0.0)
            + max((text_width(n, TEXT_PX) for n in rights), default=0.0) + 24)
    w = min(MAX_BOX_W, max(MIN_BOX_W, text_width(box.part_text, TEXT_PX) + badge + 12, pins))
    title = f"{box.ref} {box.title}"
    while w < MAX_BOX_W and len(_title_lines(title, w - 12)) > 2:
        w += 6.0
    box.w, box.title_lines = w, _title_lines(title, w - 12)
    box.h = _head(box) + PIN_STEP * rows + foot


def _head(box: Box) -> float:
    return 4 + TITLE_LINE * len(box.title_lines) + PART_LINE


@dataclass
class _Run:
    """One upright piece of a wire in a channel. ``left``/``right``: the heights at which it meets the channel's
    left and right side (a wire between two parts of one column meets the left side twice)."""
    wire: cm.Wire
    lefts: Tuple[float, ...]
    rights: Tuple[float, ...]

    @property
    def span(self) -> Tuple[float, float]:
        ys = self.lefts + self.rights
        return min(ys), max(ys)


def _clash(order: Sequence[_Run], nets: Dict[str, int]) -> float:
    """How bad an order of tracks (left to right) is: wires of two nets on one line, then crossings."""
    cost = 0.0
    for i, first in enumerate(order):
        for later in order[i + 1:]:
            if nets[first.wire.id] == nets[later.wire.id]:
                continue
            # From the left side to ``later``'s track the line passes ``first``'s; the other way round on the right.
            for y in later.lefts:
                cost += 50 * sum(abs(y - z) < 5 for z in first.rights) + (first.span[0] < y < first.span[1])
            for y in first.rights:
                cost += later.span[0] < y < later.span[1]
    return cost


def _track_order(runs: List[_Run], nets: Dict[str, int]) -> List[_Run]:
    """An order with few crossings: every order tried for a few wires, else by height."""
    if len(runs) <= 6:
        return list(min(itertools.permutations(runs), key=lambda order: _clash(order, nets)))
    down = [r for r in runs if r.rights and r.rights[0] >= r.lefts[0]]
    up = [r for r in runs if r not in down]
    return sorted(up, key=lambda r: r.lefts[0]) + sorted(down, key=lambda r: -r.lefts[0])


def _lane(want: float, crossed: Sequence[Box], taken: Sequence[float]) -> float:
    """The height nearest ``want`` at which a labelled wire passes the crossed boxes and the lanes in use."""
    def free(y: float) -> bool:
        return (all(y + LABEL_HALF <= b.y or y - LABEL_HALF >= b.y + b.h for b in crossed)
                and all(abs(y - other) >= 2 * LABEL_HALF for other in taken))
    edges = [want] + [b.y - LABEL_HALF - 2 for b in crossed] + [b.y + b.h + LABEL_HALF + 2 for b in crossed]
    edges += [t + sign * 2 * LABEL_HALF for t in taken for sign in (-1, 1)]
    edges += [e + sign * 2 * LABEL_HALF * n for e in list(edges) for sign in (-1, 1) for n in range(1, len(taken) + 2)]
    return min((y for y in edges if free(y)), key=lambda y: abs(y - want))


def _lines(wire: cm.Wire) -> Tuple[str, str]:
    return " ".join(x for x in (wire.id, f"{wire.awg} AWG" if wire.awg else "", _planned_word(wire)) if x), wire.net


def _planned_word(wire: cm.Wire) -> str:
    """PLANNED on the label of a planned wire: its gauge there is a design value."""
    return STATUS_WORDS[cm.PLANNED] if wire.status == cm.PLANNED else ""


def _lay_out(wiring: cm.Wiring, group: Sequence[str], boxes: Dict[str, Box], top: float,
             nets: Dict[str, int]) -> List[Trace]:
    """Place one wired group's boxes and pins below ``top`` and return its wires."""
    column = _columns(wiring, group)
    wires = [w for w in wiring.wires if w.a[0] in column]
    count = max(column.values()) + 1
    # The sides each pin is used on: a wire leaves its part of the earlier column on the right.
    sides: Dict[str, Dict[str, List[bool]]] = {p: {} for p in group}       # place -> pin -> [left, right]
    crossing = [0] * count
    ends: List[Tuple[cm.PinRef, cm.PinRef, bool]] = []                      # (left end, right end, reversed)
    for wire in wires:
        a, b = wire.a, wire.b
        back = column[a[0]] > column[b[0]]
        first, last = (b, a) if back else (a, b)
        ends.append((first, last, back))
        same = column[a[0]] == column[b[0]]
        sides[first[0]].setdefault(first[1], [False, False])[1] = True
        sides[last[0]].setdefault(last[1], [False, False])[1 if same else 0] = True
        for c in range(column[first[0]] + 1, column[last[0]]):
            crossing[c] += 1
    rows: Dict[Tuple[str, str], int] = {}
    for place in group:
        next_row = [0, 0]
        for pin, used in sides[place].items():
            row = max(next_row[s] for s in (0, 1) if used[s])
            rows[(place, pin)] = row
            for s in (0, 1):
                if used[s]:
                    next_row[s] = row + 1
        _size(boxes[place], [p for p, u in sides[place].items() if u[0]], [p for p, u in sides[place].items() if u[1]],
              max(next_row), NOTE_LINE if wiring.places[place].system else 3.0)
    # Order in each column: beside what the part is wired to in the columns before it.
    slot: Dict[str, float] = {}
    columns: List[List[str]] = []
    for c in range(count):
        def beside(place: str) -> Tuple[float, int]:
            near = [slot[o[0]] + rows[o] / 100 for first, last, _back in ends for p, o in ((last, first), (first, last))
                    if p[0] == place and column[o[0]] < c]
            return (sum(near) / len(near) if near else 1e9, group.index(place))
        members = sorted((p for p in group if column[p] == c), key=beside)
        slot.update({p: float(i) for i, p in enumerate(members)})
        columns.append(members)
    heights = [sum(boxes[p].h for p in members) + (LANE_GAP if crossing[c] else ROW_GAP) * (len(members) - 1)
               for c, members in enumerate(columns)]
    for c, members in enumerate(columns):
        y = top + (max(heights) - heights[c]) / 2
        for place in members:
            boxes[place].y = y
            y += boxes[place].h + (LANE_GAP if crossing[c] else ROW_GAP)

    def pin_y(ref: cm.PinRef) -> float:
        return boxes[ref[0]].y + _head(boxes[ref[0]]) + PIN_STEP * rows[ref] + PIN_STEP / 2

    # Each wire's upright pieces, and the lanes past the columns it does not stop at.
    channels: List[List[_Run]] = [[] for _ in range(count)]
    lanes: Dict[str, float] = {}
    used_lanes: List[Tuple[int, int, float]] = []
    for wire, (first, last, _back) in zip(wires, ends):
        lo, hi, y1, y2 = column[first[0]], column[last[0]], pin_y(first), pin_y(last)
        if lo == hi:
            channels[lo].append(_Run(wire, (y1, y2), ()))
        elif hi == lo + 1:
            channels[lo].append(_Run(wire, (y1,), (y2,)))
        else:
            crossed = [boxes[p] for c in range(lo + 1, hi) for p in columns[c]]
            taken = [y for a, b, y in used_lanes if a < hi and lo < b]
            lane = _lane(y2, crossed, taken)
            used_lanes.append((lo, hi, lane))
            lanes[wire.id] = lane
            channels[lo].append(_Run(wire, (y1,), (lane,)))
            channels[hi - 1].append(_Run(wire, (lane,), (y2,)))
    # Channel widths: the labels first, then one track for each wire.
    x, column_x, track = MARGIN, [0.0] * count, {}
    label_at: Dict[str, Point] = {}
    for c, members in enumerate(columns):
        column_x[c] = x
        wide = max(boxes[p].w for p in members)
        for place in members:
            boxes[place].x, boxes[place].w = x, wide
            boxes[place].title_lines = boxes[place].title_lines
        x += wide
        used: Dict[float, float] = {}
        for run in channels[c]:
            if run.wire.id in lanes:
                continue
            y = run.lefts[0]
            label_at[run.wire.id] = (x + used.get(y, 6.0), y)
            used[y] = used.get(y, 6.0) + _label_width(run.wire) + 6
        x += max(used.values(), default=STUB)
        order = _track_order(channels[c], nets)
        for i, run in enumerate(order):
            track[(run.wire.id, c)] = x + TRACK_STEP * i
        if channels[c]:
            x += TRACK_STEP * (len(order) - 1) + STUB
        elif c < count - 1:
            x += STUB
    for wire, (first, last, _back) in zip(wires, ends):
        if wire.id in lanes:
            label_at[wire.id] = (column_x[column[first[0]] + 1] + 6, lanes[wire.id])
    for place in group:
        box = boxes[place]
        for pin, (left, right) in sides[place].items():
            y = pin_y((place, pin))
            box.pins[pin] = PinMark(pin, (box.x if left else box.x + box.w, y), left)
            if left and right:
                box.twins[pin] = PinMark(pin, (box.x + box.w, y), False)
    traces = []
    for wire, (first, last, back) in zip(wires, ends):
        lo, hi = column[first[0]], column[last[0]]
        start = (boxes[first[0]].x + boxes[first[0]].w, pin_y(first))
        end = (boxes[last[0]].x + (boxes[last[0]].w if lo == hi else 0.0), pin_y(last))
        x1 = track[(wire.id, lo)]
        points = [start, (x1, start[1])]
        if wire.id in lanes:
            x2 = track[(wire.id, hi - 1)]
            points += [(x1, lanes[wire.id]), (x2, lanes[wire.id]), (x2, end[1]), end]
        else:
            points += [(x1, end[1]), end]
        lx, ly = label_at[wire.id]
        label = " ".join(t for t in (wire.id, wire.net, f"{wire.awg} AWG" if wire.awg else "", _planned_word(wire)) if t)
        traces.append(Trace(wire.id, points[::-1] if back else points, wire_rgb(wire.colour), wire.status != ls.KNOWN,
                            wire_width(wire.awg), label, _lines(wire),
                            (lx, ly - LABEL_HALF, _label_width(wire), 2 * LABEL_HALF)))
    return traces


def _label_width(wire: cm.Wire) -> float:
    return max(text_width(line, TEXT_PX) for line in _lines(wire))


def build_scene(wiring: cm.Wiring, stages: Optional[Dict[str, str]] = None,
                badges: Optional[Dict[str, str]] = None) -> Scene:
    """``stages``: place id -> the inventory's stage, shown as a badge on the box. ``badges``: place id ->
    the badge text where it is more than the stage (cirkitt_inventory.badge_word)."""
    stages, badges = stages or {}, badges or {}
    boxes = {p.id: Box(p.id, p.title, p.ref, p.part, 0.0, 0.0, 0.0, 0.0, p.status != ls.KNOWN,
                       stage=stages.get(p.id, ""), badge=badges.get(p.id, ""), mark=STATUS_WORDS.get(p.status, ""))
             for p in wiring.places.values()}
    groups, loose = _groups(wiring)
    nets = {wire: i for i, net in enumerate(wiring.nets()) for wire in net.wires}
    traces: List[Trace] = []

    def extent(found: Sequence[Trace], places: Sequence[str]) -> Tuple[List[float], List[float]]:
        rects = [(boxes[p].x, boxes[p].y, boxes[p].w, boxes[p].h) for p in places] + [t.label_rect for t in found]
        points = [p for t in found for p in t.points]
        return ([r[0] for r in rects] + [r[0] + r[2] for r in rects] + [p[0] for p in points],
                [r[1] for r in rects] + [r[1] + r[3] for r in rects] + [p[1] for p in points])
    top = MARGIN
    for group in groups:
        found = _lay_out(wiring, group, boxes, top, nets)
        shift = top - min(extent(found, group)[1])          # a wire may pass above the first box
        if shift > 0:
            for place in group:
                box = boxes[place]
                box.y += shift
                for mark in box.marks():
                    mark.at = (mark.at[0], mark.at[1] + shift)
            for t in found:
                t.points = [(px, py + shift) for px, py in t.points]
                t.label_rect = (t.label_rect[0], t.label_rect[1] + shift) + t.label_rect[2:]
        traces += found
        top = max(extent(found, group)[1]) + LANE_GAP
    wide = max(extent(traces, [p for g in groups for p in g])[0], default=900.0)
    x, tall = MARGIN, 0.0
    for place in loose:
        box = boxes[place]
        _size(box, (), (), 0, NOTE_LINE)
        if x > MARGIN and x + box.w > wide:
            x, top, tall = MARGIN, top + tall + ROW_GAP, 0.0
        box.x, box.y = x, top
        x, tall = x + box.w + ROW_GAP, max(tall, box.h)
    order = {w.id: i for i, w in enumerate(wiring.wires)}
    traces.sort(key=lambda t: order[t.wire])
    xs, ys = extent(traces, list(boxes))
    if not xs:
        return Scene(boxes, traces, 0.0, 0.0)
    left, upper = min(xs) - MARGIN, min(ys) - MARGIN
    return Scene(boxes, traces, max(xs) + MARGIN - left, max(ys) + MARGIN - upper, left, upper)


def overlaps(scene: Scene) -> List[str]:
    """What lies on what in the drawing: boxes, wire labels, and wires behind boxes ([] when nothing does)."""
    rects = [(f"box {b.place}", (b.x, b.y, b.w, b.h)) for b in scene.boxes.values()]
    rects += [(f"label {t.wire}", t.label_rect) for t in scene.traces]
    found = []
    for i, (first, a) in enumerate(rects):
        for second, b in rects[i + 1:]:
            if a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]:
                found.append(f"{first} on {second}")
    for t in scene.traces:
        for p, q in zip(t.points, t.points[1:]):
            for box in scene.boxes.values():
                if (min(p[0], q[0]) < box.x + box.w - 0.5 and max(p[0], q[0]) > box.x + 0.5
                        and min(p[1], q[1]) < box.y + box.h - 0.5 and max(p[1], q[1]) > box.y + 0.5):
                    found.append(f"wire {t.wire} behind box {box.place}")
    return found


def _segment_distance(p: Point, a: Point, b: Point) -> float:
    dx, dy = b[0] - a[0], b[1] - a[1]
    if dx == dy == 0:
        return math.hypot(p[0] - a[0], p[1] - a[1])
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - (a[0] + t * dx), p[1] - (a[1] + t * dy))


def hit(scene: Scene, p: Point, tolerance: float = 5.0) -> Optional[Tuple[str, str]]:
    """('wire', id) or ('place', id) at drawing point p; wires win over the box under them."""
    best: Optional[Tuple[float, str]] = None
    for trace in scene.traces:
        for a, b in zip(trace.points, trace.points[1:]):
            d = _segment_distance(p, a, b)
            if d <= tolerance and (best is None or d < best[0]):
                best = (d, trace.wire)
    if best is not None:
        return ("wire", best[1])
    for box in scene.boxes.values():
        if box.contains(p):
            return ("place", box.place)
    return None


def place_details(wiring: cm.Wiring, ident: str, item=None) -> List[str]:
    """``item``: the device inventory's item for this place (kitt_inventory.Item), if any."""
    place = wiring.places[ident]
    part = wiring.parts[place.part]
    lines = [f"{place.ref}  {place.title}", f"Part: {part.title} ({part.id})",
             "Status: " + STATUS_TEXT.get(place.status, "from notes, not checked")]
    if item is not None and getattr(item, "retired", ""):
        lines.append(f"Stage: retired {item.retired}, {item.retired_reason}; inventory item {item.id}. "
                     "Out of service: it holds no pins and is not checked.")
    elif item is not None:
        lines.append(f"Stage: {item.stage}" + (f" ({item.stage_date})" if item.stage_date else "")
                     + f", inventory item {item.id}")
        if item.evidence:
            lines.append(f"Evidence: {item.evidence}")
        for use in item.pins:
            lines.append(f"Assigned: {use.item_pin or '?'} -> {use.board}:{use.pin} ({use.role}, {use.assigned})")
    else:
        lines.append("Stage: not in the device inventory")
    if part.datasheet:
        lines.append(f"Datasheet: {part.datasheet}")
    wired = [w for w in wiring.wires if ident in (w.a[0], w.b[0])]
    if wired:
        lines.append("Wires:")
        for wire in wired:
            mine, other = (wire.a, wire.b) if wire.a[0] == ident else (wire.b, wire.a)
            lines.append(f"  {wire.id}: {mine[1]} -> {wiring.places[other[0]].ref} {other[1]}"
                         + (f" ({wire.net})" if wire.net else ""))
    if place.pullups:
        lines.append("Pull-ups: " + ", ".join(place.pullups))
    lines += list(place.notes) + list(part.notes)
    return lines


def _length_text(wire: cm.Wire) -> str:
    """'1.15 m (3 ft 9 in) est.': an estimated length carries its mark everywhere."""
    if not wire.length_m:
        return "?"
    return cw.metres_text(wire.length_m) + (" est." if wire.length_estimated else "")


def wire_details(wiring: cm.Wiring, ident: str, checks: Sequence[Tuple[str, str, str]] = ()) -> List[str]:
    """What is known of a wire, its notes (which name the source of each planned value), then ``checks``:
    (verdict, check, text) for each of its rows."""
    wire = next(w for w in wiring.wires if w.id == ident)
    planned = wire.status == cm.PLANNED
    note = ", planned" if planned else ""
    length = "Length: not recorded"
    if wire.length_m:
        length = (f"Length: {cw.metres_text(wire.length_m)}{note}"
                  + (", estimated: measure before cutting" if wire.length_estimated else ""))
    lines = [f"Wire {wire.id}", f"From: {cm.describe_pin(wiring, wire.a)}", f"To: {cm.describe_pin(wiring, wire.b)}",
             f"Net: {wire.net or 'not named'}",
             f"Colour: {wire.colour + note if wire.colour else 'not recorded'}",
             f"Gauge: {cw.gauge_text(wire.awg) + note if wire.awg else 'not recorded'}", length]
    if wire.current_a is not None:
        lines.append(f"Current: {wire.current_a:g} A{note}")
    lines.append("Status: " + STATUS_TEXT.get(wire.status, wire.status))
    if wire.link:
        lines.append(f"Details the link {wire.link[0]} -> {wire.link[1]}")
    if planned and not wire.notes:
        lines.append("Source of the planned values: not recorded")
    if wire.notes:
        lines += ["", "Notes and sources:"] + [f"- {text}" for text in wire.notes]
    if checks:
        lines += ["", "Checks:"] + [f"- {check}: {verdict}. {text}" for verdict, check, text in checks]
    return lines


TITLE_CHARS = 24


def _short_pin(wiring: cm.Wiring, ref: cm.PinRef) -> str:
    """describe_pin with a long title cut, so the schedule's columns leave room for the checks."""
    place = wiring.places[ref[0]]
    title = place.title if len(place.title) <= TITLE_CHARS else place.title[:TITLE_CHARS - 1].rstrip() + "\u2026"
    return f"{place.ref} {title} {ref[1]}"


def schedule_rows(wiring: cm.Wiring) -> List[Tuple[str, str, str, str, str, str, str, str]]:
    """(id, from, to, net, colour, gauge, length, status) per wire, for the wire schedule."""
    return [(w.id, _short_pin(wiring, w.a), _short_pin(wiring, w.b), w.net or "?", w.colour or "?",
             cw.gauge_text(w.awg) if w.awg else "?", _length_text(w), STATUS_WORDS.get(w.status, w.status))
            for w in wiring.wires]
