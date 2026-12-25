"""Test table wiring: proposed cable routes on the table top, checked and drawn.

Reads a routing TOML given with --file (no routing file ships in the repo yet; runs drawn on the 4' x 8' plan, grouped by type: DCC,
logic, servo, power, USB) and:

- works out each run's one-way length from its path plus a service loop at each end (runs that branch
  off another run add the parent's length up to the branch point);
- checks each run with cirKITT Designer's own tables and thresholds (cirkitt_wire, cirkitt_wirechecks):
  DCC conductors at the CSB1's trip current (by default WARN above 0.25 V, FAIL above 0.5 V per
  conductor), DC conductors against 1.5% / 2.5% of the voltage by default, gauge against the current
  when the current is known,
  and a DCC run's gauge against the trip current even when a running current is recorded (S58).
  When the current is not known it says how much current the run could take instead (never guessed);
- checks separation: a DCC run and a logic, servo or USB run must stay ``keep_apart_in`` apart when they
  run alongside, and cross at right angles when they cross;
- draws the proposal as an SVG with the wire list (``--write``).

The lengths come from the PLAN, not the real table, so every result is a proposal. Advice only: no
hardware, no ports. Python 3.11, standard library only.

The thresholds are the cirKITT settings (D-334), read as cirkitt_checks reads them: --settings F, else
hardware/wiring/cirkitt-settings.toml when it exists, else the defaults. The report names them.

    python3 -m services.pi_services.table_routing [--write] [--settings F] --file F
"""

from __future__ import annotations

import argparse
import math
import re
import sys
import textwrap
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple
from xml.sax.saxutils import escape

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_wire as cw
from services.pi_services import cirkitt_wirechecks as cwc

ROOT = Path(__file__).resolve().parents[2]
STAGES = ("now", "huts")        # stage names a routing file may use; the checker states no wiring facts of its own


def svg_path(stage: str, file: Path) -> Path:
    return file.with_name(f"{file.stem}-{stage}.svg")
TRACK_PLAN = ROOT / "kitt" / "layouts" / "oval-4x8" / "track-plan.svg"
INFO = "INFO"
IN_PER_M = 1 / 0.0254
LOW_VOLTAGE = ("logic", "servo", "local", "hutlink", "bus", "lvdc", "usb")
GROUP_NETS = ("ac", "dc", "dcc") + LOW_VOLTAGE     # every group net table_routing knows

Point = Tuple[float, float]


@dataclass
class Group:
    id: str
    title: str
    draw: str
    net: str
    volts: Optional[float] = None
    clip: str = ""


@dataclass
class Run:
    id: str
    group: str
    title: str
    path: List[Point]
    status: str
    awg: Optional[int] = None
    conductors: List[str] = field(default_factory=list)
    colour: str = ""
    current_a: Optional[float] = None
    continues: Optional[str] = None
    carrying: Optional[int] = None
    label_at: float = 0.5          # where along its last segment the drawing puts the run's name
    label: bool = True             # False: the wire list names it, the drawing doesn't
    frm: str = ""
    to: str = ""
    cirkitt: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)


@dataclass
class Routing:
    table: dict
    enclosure: dict
    rules: dict
    groups: Dict[str, Group]
    runs: List[Run]
    inside: List[dict]
    huts: List[dict] = field(default_factory=list)
    bus: dict = field(default_factory=dict)
    stage: str = "now"
    stage_title: str = ""

    def run(self, ident: str) -> Run:
        return next(r for r in self.runs if r.id == ident)


@dataclass
class Check:
    subject: str
    check: str
    verdict: str
    text: str


# -- loading ----------------------------------------------------------------------------------

class RoutingError(ValueError):
    pass


def _in(entry: dict, stage: str) -> bool:
    """An entry without `stages` belongs to every stage."""
    return stage in entry.get("stages", STAGES)


def load(path: Path, stage: str = "now") -> Routing:
    """The routing for one stage: only the runs, huts and inside items of that stage."""
    if stage not in STAGES:
        raise RoutingError(f"unknown stage {stage!r} (one of {', '.join(STAGES)})")
    data = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    for kind in ("runs", "inside", "huts"):
        for entry in data.get(kind, []):
            bad = [x for x in entry.get("stages", STAGES) if x not in STAGES]
            if bad:
                raise RoutingError(f"{entry.get('id')}: unknown stage {bad[0]!r}")
    all_ids = [e["id"] for kind in ("runs", "inside") for e in data.get(kind, [])]
    dupes = sorted({i for i in all_ids if all_ids.count(i) > 1})
    if dupes:
        raise RoutingError(f"duplicate run ids: {', '.join(dupes)}")
    stage_title = next((st.get("title", stage) for st in data.get("stages", []) if st.get("id") == stage), stage)
    enclosure = dict(data.get("enclosure", {}))
    enclosure["exits"] = [dict(ex, group=ex.get("by_stage", {}).get(stage, ex.get("group", "")))
                          for ex in enclosure.get("exits", [])]
    bus = dict(data.get("bus", {}))
    data = dict(data, runs=[r for r in data.get("runs", []) if _in(r, stage)],
                inside=[i for i in data.get("inside", []) if _in(i, stage)],
                huts=[h for h in data.get("huts", []) if _in(h, stage)],
                bus=bus if _in(bus, stage) else {}, enclosure=enclosure)
    groups = {g["id"]: Group(g["id"], g["title"], g["draw"], g["net"], g.get("volts"), g.get("clip", ""))
              for g in data.get("groups", [])}
    for g in groups.values():           # D-612 F7: a misspelt mains net would be checked as low voltage
        if g.net not in GROUP_NETS:
            raise RoutingError(f"group {g.id}: net {g.net!r} is not one of {', '.join(GROUP_NETS)}")
        if g.volts is not None and (isinstance(g.volts, bool) or not isinstance(g.volts, (int, float))):
            raise RoutingError(f"group {g.id}: volts must be a number")
    runs: List[Run] = []
    for r in data.get("runs", []):
        if r["group"] not in groups:
            raise RoutingError(f"run {r['id']}: unknown group {r['group']!r}")
        if len(r["path"]) < 2:
            raise RoutingError(f"run {r['id']}: a path needs at least two points")
        if r.get("status") not in ("placeholder", "known", "confirmed"):
            raise RoutingError(f"run {r['id']}: status must be placeholder, known or confirmed")
        if r.get("awg") is not None and r["awg"] not in cw.AMPACITY:
            raise RoutingError(f"run {r['id']}: awg {r['awg']} is not in cirKITT's gauge table")
        runs.append(Run(r["id"], r["group"], r["title"], [tuple(p) for p in r["path"]], r["status"],
                        r.get("awg"), list(r.get("conductors", [])), r.get("colour", ""),
                        r.get("current_a"), r.get("continues"), frm=r.get("from", ""), to=r.get("to", ""),
                        cirkitt=list(r.get("cirkitt", [])), notes=list(r.get("notes", [])),
                        carrying=r.get("carrying"), label_at=float(r.get("label_at", 0.5)),
                        label=bool(r.get("label", True))))
    run_ids = [r.id for r in runs]
    for r in runs:
        if r.continues and r.continues not in run_ids:
            raise RoutingError(f"run {r.id}: continues {r.continues!r}, which is not a run in stage {stage!r}")
    return Routing(data.get("table", {}), data.get("enclosure", {}), data.get("rules", {}), groups, runs,
                   list(data.get("inside", [])), list(data.get("huts", [])),
                   dict(data.get("bus", {})), stage, stage_title)


# -- geometry ---------------------------------------------------------------------------------

def path_length(path: Sequence[Point]) -> float:
    return sum(math.dist(a, b) for a, b in zip(path, path[1:]))


def distance_along(path: Sequence[Point], p: Point) -> float:
    """Distance along ``path`` to the point on it nearest ``p``."""
    best, best_d, walked = 0.0, math.inf, 0.0
    for a, b in zip(path, path[1:]):
        seg = math.dist(a, b)
        t = 0.0 if seg == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / seg ** 2))
        q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        d = math.dist(p, q)
        if d < best_d - 1e-9:
            best, best_d = walked + t * seg, d
        walked += seg
    return best


def run_length_in(routing: Routing, run: Run) -> float:
    """One-way length in inches, from the enclosure: the parents' share up to each branch point, the
    run's own path, and a service loop at each end."""
    total, cur = path_length(run.path), run
    for _ in range(10):
        if not cur.continues:
            break
        parent = routing.run(cur.continues)
        total += distance_along(parent.path, cur.path[0])
        cur = parent
    return total + 2 * float(routing.rules.get("service_loop_in", 0.0))


def is_route(run: Run) -> bool:
    """A route (spine) carries other runs' cables and has no conductors of its own."""
    return not run.conductors


def carrying(run: Run) -> int:
    return run.carrying if run.carrying is not None else len(run.conductors)


def _cables_on(routing: Routing, route: Run) -> int:
    """Current-carrying conductors of every cable that follows this route (and routes off it)."""
    total = 0
    for child in routing.runs:
        if child.continues == route.id:
            total += _cables_on(routing, child) if is_route(child) else carrying(child)
    return total


def shared_bundle(routing: Routing, run: Run) -> int:
    """The most current-carrying conductors running together anywhere along this run, counting every
    cable tied along the same spine (they heat each other like one bundle). All cables on a spine share
    its first segment, at the enclosure, so that is where the count is largest."""
    worst, cur = carrying(run), run
    for _ in range(10):
        if not cur.continues:
            break
        parent = routing.run(cur.continues)
        worst = max(worst, _cables_on(routing, parent) if is_route(parent) else carrying(parent))
        cur = parent
    return max(worst, 1)


def _segments(path: Sequence[Point]) -> List[Tuple[Point, Point]]:
    return list(zip(path, path[1:]))


def _cross(o: Point, a: Point, b: Point) -> float:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _intersects(p1: Point, p2: Point, q1: Point, q2: Point) -> bool:
    d1, d2 = _cross(q1, q2, p1), _cross(q1, q2, p2)
    d3, d4 = _cross(p1, p2, q1), _cross(p1, p2, q2)
    if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)) and 0 not in (d1, d2, d3, d4):
        return True
    def on(o, a, p):
        return abs(_cross(o, a, p)) < 1e-9 and min(o[0], a[0]) - 1e-9 <= p[0] <= max(o[0], a[0]) + 1e-9 \
            and min(o[1], a[1]) - 1e-9 <= p[1] <= max(o[1], a[1]) + 1e-9
    return on(q1, q2, p1) or on(q1, q2, p2) or on(p1, p2, q1) or on(p1, p2, q2)


def _point_seg(p: Point, a: Point, b: Point) -> float:
    seg2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
    if seg2 == 0:
        return math.dist(p, a)
    t = max(0.0, min(1.0, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / seg2))
    return math.dist(p, (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))


def _seg_distance(p1: Point, p2: Point, q1: Point, q2: Point) -> float:
    if _intersects(p1, p2, q1, q2):
        return 0.0
    return min(_point_seg(p1, q1, q2), _point_seg(p2, q1, q2), _point_seg(q1, p1, p2), _point_seg(q2, p1, p2))


def _angle(p1: Point, p2: Point, q1: Point, q2: Point) -> float:
    """The angle between two segments, 0 to 90 degrees."""
    a = math.atan2(p2[1] - p1[1], p2[0] - p1[0]) - math.atan2(q2[1] - q1[1], q2[0] - q1[0])
    deg = abs(math.degrees(a)) % 180
    return min(deg, 180 - deg)


# -- checks -----------------------------------------------------------------------------------

def _max_amps_for_drop(limit_v: float, awg: int, length_m: float) -> float:
    return limit_v / (cw.ohm_per_m(awg) * length_m)


def check_run(routing: Routing, run: Run) -> List[Check]:
    group = routing.groups[run.group]
    name = f"{run.id} {run.title}"
    if is_route(run):
        return [Check(name, "route", INFO, f"A route: {_cables_on(routing, run)} current-carrying conductors "
                                            "of the cables on it run together at its start (checked on each cable).")]
    mains = Check(name, "electrical", cc.SKIP, "Mains or power entry: not checked (cirKITT never checks mains).")
    if group.net == "ac":
        return [mains]
    if group.volts is not None and group.volts > cc.MAINS_MIN_V:
        # Mains by volts, whatever the net (D-612 F7): the checks run, only WARN and FAIL rows stay, as in
        # cirkitt_checks._run_checks, so an overloaded run is still reported (#261 R261-B6).
        return [c for c in _run_rows(routing, run) if c.verdict in (cc.FAIL, cc.WARN)] + [mains]
    return _run_rows(routing, run)


def _run_rows(routing: Routing, run: Run) -> List[Check]:
    """The checks of one run that is not a route, whatever its group's voltage (check_run)."""
    group = routing.groups[run.group]
    out: List[Check] = []
    name = f"{run.id} {run.title}"
    if group.net == "bus":
        return [Check(name, "signal", INFO, f"Signal only, no load check: {cw.metres_text(run_length_in(routing, run) / IN_PER_M)}"
                                            " (a differential bus, RS-485 or CAN, runs much farther than this at low speed).")]
    length_m = run_length_in(routing, run) / IN_PER_M
    if run.awg is None:
        return [Check(name, "electrical", cc.CANNOT, "Needs a gauge (awg).")]
    bundle = shared_bundle(routing, run)
    # Derated by the full count running together (cirkitt_wire.factor): a run's own conductors count, so a
    # lone 4-conductor run is derated; a pair alone (2 or fewer) is derated only on an UNVERIFIED gauge.
    low, high = cw.ampacity(run.awg, bundle)
    together = f"{bundle} running together" + (f", {cw.bundle_text(run.awg, bundle)}" if cw.bundle_text(run.awg, bundle) else ", not derated")
    ohm = cw.ohm_per_m(run.awg) * length_m
    where = f"{cw.metres_text(length_m)} of {run.awg} AWG"
    if group.net == "dcc":
        trip = float(routing.rules.get("dcc_trip_a", 0) or 0)
        if not trip:
            out.append(Check(name, "drop at trip current", cc.CANNOT, "Needs the CSB1 trip current (rules.dcc_trip_a)."))
        else:
            drop = trip * ohm
            warn_v, fail_v = cwc.wire_dcc_v()
            verdict = cc.OK if drop <= warn_v else cc.WARN if drop <= fail_v else cc.FAIL
            out.append(Check(name, "drop at trip current", verdict,
                             f"{drop:.2f} V per conductor at {trip:g} A over {where} "
                             f"(WARN above {warn_v:g} V, FAIL above {fail_v:g} V)"))
        if not any(c in run.colour.lower() for c in cwc.TRACK_COLOURS):
            out.append(Check(name, "colour", INFO, "Track power is red/black by convention (hardware/wiring/README.md)."))
    volts = group.volts
    trip = float(routing.rules.get("dcc_trip_a", 0) or 0)
    if group.net == "dcc" and trip and cc.nec_ceiling_text(trip, run.awg, "the CSB1 trips at"):
        out.append(Check(name, "gauge at trip current", cc.FAIL, cc.nec_ceiling_text(trip, run.awg, "the CSB1 trips at")))
    elif group.net == "dcc" and trip:
        # The trip is the only overcurrent protection on track power, so it is checked even when a running
        # current is recorded: an overload under the trip is never cut (S58).
        verdict = cc.heat_verdict(trip, low, high)
        out.append(Check(name, "gauge at trip current", verdict,
                         f"{trip:g} A (worst case, the CSB1 trips there) on {run.awg} AWG, {together}; "
                         f"{cw.rating_text(run.awg, low, high)}"))
    if run.current_a is not None:
        amps = run.current_a
        verdict = cc.heat_verdict(amps, low, high)
        out.append(Check(name, "gauge vs current", verdict,
                         f"{amps:g} A on {run.awg} AWG, {together}; {cw.rating_text(run.awg, low, high)}"))
        if group.net != "dcc":
            if volts:
                pct = amps * ohm / volts * 100
                warn_pct, fail_pct = cwc.wire_drop_pct()
                verdict = cc.OK if pct <= warn_pct else cc.WARN if pct <= fail_pct else cc.FAIL
                out.append(Check(name, "voltage drop", verdict, f"{pct:.2f}% of {volts:g} V per conductor over {where}"))
            else:
                out.append(Check(name, "voltage drop", cc.CANNOT, "Needs the supply voltage of this group."))
    elif not (group.net == "dcc" and trip):
        text = (f"Current not known. {where} can take up to {low:.2f} A within {cw.lower_rating(run.awg)} "
                f"({together})")
        if group.net != "dcc":
            if volts:
                warn_pct = cwc.wire_drop_pct()[0]
                text += f", and up to {_max_amps_for_drop(volts * warn_pct / 100, run.awg, length_m):.2f} A " \
                        f"for a {warn_pct:g}% drop on {volts:g} V"
            else:
                text += "; the drop needs the supply voltage"
        out.append(Check(name, "gauge vs current", cc.CANNOT, text + "."))
    return out


def check_separation(routing: Routing) -> List[Check]:
    keep = float(routing.rules.get("keep_apart_in", 0.0))
    tol = float(routing.rules.get("cross_tolerance_deg", 10.0))
    out: List[Check] = []
    dcc = [r for r in routing.runs if routing.groups[r.group].net == "dcc"]
    # Low-voltage runs are picked by the group's net, as the DCC runs are, so a group whose id is not one of
    # the names in LOW_VOLTAGE is still checked (the id alone let such a group be skipped and read OK).
    low = [r for r in routing.runs if routing.groups[r.group].net in LOW_VOLTAGE or r.group in LOW_VOLTAGE]
    if not dcc or not low:
        return [Check("all runs", "separation", INFO,
                      "Nothing to compare: the file has no DCC run or no low-voltage run.")]
    for a in dcc:
        for b in low:
            for p1, p2 in _segments(a.path):
                for q1, q2 in _segments(b.path):
                    ang = _angle(p1, p2, q1, q2)
                    if _intersects(p1, p2, q1, q2):
                        if abs(90 - ang) > tol:
                            out.append(Check(f"{a.id} x {b.id}", "crossing", cc.WARN,
                                             f"cross at {ang:.0f} degrees; cross DCC at right angles"))
                    elif ang < 30 and _seg_distance(p1, p2, q1, q2) < keep:
                        out.append(Check(f"{a.id} x {b.id}", "separation", cc.WARN,
                                         f"{_seg_distance(p1, p2, q1, q2):.1f} in apart alongside DCC; keep {keep:g} in"))
    if not out:
        out.append(Check("all runs", "separation", cc.OK,
                         f"DCC stays {keep:g} in from logic, servo and USB runs alongside it and crosses them at right angles"))
    return out


def check_all(routing: Routing) -> List[Check]:
    out: List[Check] = []
    for run in routing.runs:
        out += check_run(routing, run)
    return out + check_separation(routing)


def worst(checks: Sequence[Check]) -> str:
    for v in (cc.FAIL, cc.WARN, cc.CANNOT, cc.OK, cc.SKIP, INFO):
        if any(c.verdict == v for c in checks):
            return v
    return cc.OK


# -- text -------------------------------------------------------------------------------------

def render_text(routing: Routing) -> str:
    lines = ["Test table wiring: proposed routes (PLAN geometry, not measured; do not wire from this)", ""]
    for run in routing.runs:
        g = routing.groups[run.group]
        length = run_length_in(routing, run)
        lines.append(f"{run.id:8} {g.id:6} {run.status:11} {run.awg or '-':>3} AWG  ~{length:5.0f} in "
                     f"({length / IN_PER_M:4.2f} m)  {run.title}")
    for item in routing.inside:
        lines.append(f"{item['id']:8} {item['group']:6} {item['status']:11}  inside the enclosure  {item['title']}")
    lines += ["", cc.describe_settings(cc.active_settings(), cc.active_source()), "Checks:"]
    for r in cc.settings_results():
        lines.append(f"  {r.verdict:12} {r.subject}: {r.check}: {r.text}")
    for c in check_all(routing):
        lines.append(f"  {c.verdict:12} {c.subject}: {c.check}: {c.text}")
    return "\n".join(lines)


# -- drawing ----------------------------------------------------------------------------------

S = 6.0                      # px per inch, as the track plan
LEGEND_NOTE_LINES = 6        # the notes under the legend (render_svg asserts the count)
WARN_COLOUR = "#B45309"      # the GUI's WARN colour
OX, OY = 40.0, 70.0          # table's north-west corner on the canvas
PLAN_OX, PLAN_OY = 52.0, 60.0   # the same corner in track-plan.svg


def _xy(p: Point) -> Tuple[float, float]:
    return OX + p[0] * S, OY + p[1] * S


def _track_paths() -> List[str]:
    """The plan's track and gap paths, moved onto this canvas."""
    if not TRACK_PLAN.exists():
        return []
    text = TRACK_PLAN.read_text()
    out = []
    for m in re.finditer(r'<path data-block="[^"]+"(?: data-turnout="[^"]+" data-leg="[^"]+")? stroke="[^"]+" d="([^"]+)"/>', text):
        out.append(f'<path d="{m.group(1)}" stroke="#9A9A94" stroke-width="3" fill="none"/>')
    gaps = re.search(r'<path data-gaps="true" d="([^"]+)"', text)
    if gaps:
        out.append(f'<path d="{gaps.group(1)}" stroke="#D85A30" stroke-width="2" fill="none"/>')
    return out


def _threshold_lines() -> List[Tuple[str, str]]:
    """(text, colour) lines for the SVG header: the thresholds in use, then each setting outside its
    recommended range in the WARN colour. Wrapped to fit the 1000 px canvas."""
    values, source = cc.active_settings(), cc.active_source()
    changed = [f"{s.name} = {values[s.name]:g} (default {s.default:g})" for s in cc.SETTINGS
               if values[s.name] != s.default]
    lines: List[Tuple[str, str]] = []
    if changed:
        lines.append((f"Thresholds: settings from {source}, changed:", "#555"))
        lines += [("    " + c, "#555") for c in changed]
    else:
        lines.append((cc.describe_settings(values, source), "#555"))
    for r in cc.settings_results():
        for i, part in enumerate(textwrap.wrap(r.text, 140)):
            lines.append((("WARN, setting out of range: " if i == 0 else "    ") + part, WARN_COLOUR))
    return lines


def render_svg(routing: Routing) -> str:
    w_in = float(routing.table.get("width_in", 96))
    d_in = float(routing.table.get("depth_in", 48))
    checks = check_all(routing)
    rows = len(routing.runs) + len(routing.inside)
    width, table_h = 1000, OY + d_in * S + 30
    used = {r.group for r in routing.runs} | {i.get("group") for i in routing.inside}
    legend = [g for g in routing.groups.values() if g.id in used]
    legend_bottom = OY + 6 + 18 + len(legend) * 34 + 6 + LEGEND_NOTE_LINES * 14
    list_top = max(table_h, legend_bottom) + 20
    header = _threshold_lines()
    shift = 14 * len(header)                 # the header grows; everything below moves down
    height = int(list_top + 34 + rows * 17 + 20 + shift)
    tspans = "".join(f'<tspan x="40" dy="{0 if i == 0 else 14}" fill="{colour}">{escape(text)}</tspan>'
                     for i, (text, colour) in enumerate(header))
    o: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'font-family="sans-serif" font-size="11">',
        f"  <title>KITT test table: proposed wiring routes, {escape(routing.stage_title)}</title>",
        f'  <rect width="{width}" height="{height}" fill="#ffffff"/>',
        f'  <text x="40" y="24" font-size="15" font-weight="bold">KITT test table wiring: {escape(routing.stage_title)}</text>',
        '  <text x="40" y="42" fill="#B03A2E" font-weight="bold">PROPOSAL, NOT MEASURED. DO NOT WIRE FROM THIS. '
        'Drawn on the 4\' x 8\' plan; dashed = placeholder.</text>',
        '  <text x="40" y="58" fill="#555">Generated from the routing TOML by '
        'services/pi_services/table_routing.py --write</text>',
        f'  <text x="40" y="72" xml:space="preserve">{tspans}</text>',
        f'  <g transform="translate(0,{shift})">',
        f'  <rect x="{OX}" y="{OY}" width="{w_in * S}" height="{d_in * S}" rx="4" fill="#F1EFE8" stroke="#888780"/>',
        f'  <g transform="translate({OX - PLAN_OX},{OY - PLAN_OY})">',
    ]
    o += ["    " + p for p in _track_paths()]
    o.append("  </g>")
    enc = routing.enclosure
    if enc:
        x, y = _xy((enc["x_in"], enc["y_in"]))
        dash = ' stroke-dasharray="5 3"' if enc.get("status") == "placeholder" else ""
        o.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{enc["w_in"] * S:.1f}" height="{enc["h_in"] * S:.1f}" '
                 f'fill="#FFFFFF" stroke="#2C2C2A" stroke-width="1.5"{dash}/>')
        o.append(f'  <text x="{x + 4:.1f}" y="{y + 14:.1f}" font-size="10" font-weight="bold">CONTROL</text>')
        o.append(f'  <text x="{x + 4:.1f}" y="{y + 26:.1f}" font-size="10">ENCLOSURE</text>')
        inside_txt = enc.get("contents", "")      # what sits inside is the file's to say, not the checker's
        if inside_txt:
            o.append(f'  <text x="{x + 4:.1f}" y="{y + 38:.1f}" font-size="9" fill="#555">{escape(inside_txt)}</text>')
        o.append(f'  <text x="{x + 4:.1f}" y="{y + 49:.1f}" font-size="9" fill="#555">(draft position)</text>')
        o.append(f'  <text x="{x + 4:.1f}" y="{y + 60:.1f}" font-size="9" fill="#555">front faces south</text>')
        for ex in enc.get("exits", []):
            g = routing.groups.get(ex.get("group", ""))
            ex_x, ex_y = _xy(tuple(ex["at"]))
            o.append(f'  <rect x="{ex_x - 4:.1f}" y="{ex_y - 4:.1f}" width="8" height="8" fill="#FFFFFF" '
                     f'stroke="{g.draw if g else "#2C2C2A"}" stroke-width="2" data-exit="{escape(ex["id"])}"/>')
    for label, p in (("B1", (5, 36)), ("B2", (88, 36)), ("B3", (48, -0.4)), ("B4", (48, 1.6)),
                     ("B5", (48, 47.4)), ("B6", (48, 41.1)), ("T1", (31, -0.4)), ("T2", (63, -0.4)),
                     ("T3", (63, 47.4)), ("T4", (31, 47.4))):
        x, y = _xy(p)
        o.append(f'  <text x="{x:.1f}" y="{y:.1f}" font-size="9" fill="#5F5E5A">{label}</text>')
    for hut in routing.huts:
        hx, hy = _xy((hut["x_in"], hut["y_in"]))
        dash = ' stroke-dasharray="4 2"' if hut.get("status") == "placeholder" else ""
        o.append(f'  <rect x="{hx:.1f}" y="{hy:.1f}" width="{hut["w_in"] * S:.1f}" height="{hut["h_in"] * S:.1f}" '
                 f'fill="#FFFFFF" stroke="#2C2C2A" stroke-width="1.2"{dash} data-hut="{escape(hut["id"])}"/>')
        o.append(f'  <text x="{hx + hut["w_in"] * S / 2:.1f}" y="{hy + hut["h_in"] * S / 2 + 3:.1f}" font-size="9" '
                 f'font-weight="bold" text-anchor="middle">{escape(hut["id"])}</text>')
    for run in routing.runs:
        g = routing.groups[run.group]
        pts = " ".join(f"{_xy(p)[0]:.1f},{_xy(p)[1]:.1f}" for p in run.path)
        dash = ' stroke-dasharray="7 4"' if run.status == "placeholder" else ""
        wide = 4 if g.net == "dcc" else 2.5
        o.append(f'  <polyline points="{pts}" fill="none" stroke="{g.draw}" stroke-width="{wide}"{dash} '
                 f'stroke-linejoin="round" data-run="{run.id}" data-group="{g.id}"/>')
        ex, ey = _xy(run.path[-1])
        o.append(f'  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="3" fill="{g.draw}"/>')
    for run in routing.runs:
        if not run.label:
            continue
        g = routing.groups[run.group]
        (ax, ay), (bx, by) = _xy(run.path[-2]), _xy(run.path[-1])
        mx, my = ax + (bx - ax) * run.label_at, ay + (by - ay) * run.label_at
        if abs(bx - ax) < 1:              # vertical: label beside it
            o.append(f'  <text x="{mx + 4:.1f}" y="{my:.1f}" font-size="9" fill="{g.draw}" font-weight="bold">{run.id}</text>')
        else:
            o.append(f'  <text x="{mx:.1f}" y="{my - 4:.1f}" font-size="9" fill="{g.draw}" font-weight="bold" '
                     f'text-anchor="middle">{run.id}</text>')
    # legend
    lx, ly = OX + w_in * S + 24, OY + 6
    o.append(f'  <text x="{lx}" y="{ly}" font-weight="bold">Groups (drawing colours)</text>')
    for i, g in enumerate(legend):
        y = ly + 18 + i * 34
        o.append(f'  <line x1="{lx}" y1="{y}" x2="{lx + 28}" y2="{y}" stroke="{g.draw}" stroke-width="4"/>')
        o.append(f'  <text x="{lx + 36}" y="{y + 4}">{escape(g.title)}</text>')
        o.append(f'  <text x="{lx + 36}" y="{y + 17}" fill="#555" font-size="10">clip: {escape(g.clip)}</text>')
    ry = ly + 18 + len(legend) * 34 + 6
    rules = routing.rules
    for i, t in enumerate((f"DCC keeps {rules.get('keep_apart_in', '?')} in from low-voltage runs",
                           "and crosses them at right angles.",
                           f"{rules.get('service_loop_in', '?')} in service loop at each end.",
                           "Squares = enclosure downspouts, one group each.",
                           f"Separation check: {worst(check_separation(routing))}",
                           (f"{routing.bus.get('kind', 'Bus')} chain: " + " > ".join(routing.bus.get("chain", [])))
                           if routing.bus.get("chain") else "")):
        o.append(f'  <text x="{lx}" y="{ry + i * 14}" font-size="10">{escape(t)}</text>')
    assert i + 1 == LEGEND_NOTE_LINES
    # wire list
    ty = list_top
    o.append(f'  <text x="40" y="{ty}" font-weight="bold">Wire list (lengths estimated from the plan, including service loops)</text>')
    head = ("Run", "Group", "Status", "AWG", "Length", "Insulation", "Check", "What it carries")
    cols = (40, 112, 160, 232, 266, 330, 470, 560)
    for c, h in zip(cols, head):
        o.append(f'  <text x="{c}" y="{ty + 18}" font-weight="bold" font-size="10">{h}</text>')
    y = ty + 34
    by_run: Dict[str, List[Check]] = {}
    for c in checks:
        by_run.setdefault(c.subject.split(" ")[0], []).append(c)
    for run in routing.runs:
        length = run_length_in(routing, run)
        verdict = worst(by_run.get(run.id, []))
        colour = "#B03A2E" if verdict in (cc.FAIL, cc.WARN) else "#2C2C2A"
        cells = (run.id, run.group, run.status, str(run.awg or "-"), f"{length / IN_PER_M:.2f} m",
                 run.colour[:24], verdict, run.title)
        for c, t in zip(cols, cells):
            fill = colour if c == 470 else "#2C2C2A"
            o.append(f'  <text x="{c}" y="{y}" font-size="10" fill="{fill}">{escape(t)}</text>')
        y += 17
    for item in routing.inside:
        cells = (item["id"], item["group"], item["status"], "-", "inside", "", "", item["title"])
        for c, t in zip(cols, cells):
            o.append(f'  <text x="{c}" y="{y}" font-size="10" fill="#555">{escape(t)}</text>')
        y += 17
    o.append("  </g>")
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--file", type=Path, required=True, help="routing TOML (none ships in the repo yet)")
    ap.add_argument("--stage", choices=STAGES, help="one stage only (default: every stage)")
    ap.add_argument("--write", action="store_true", help="regenerate each stage's SVG next to the TOML")
    ap.add_argument("--settings", default=None, help="a cirKITT settings file (default: "
                    "hardware/wiring/cirkitt-settings.toml when it exists)")
    args = ap.parse_args(argv)
    try:
        values, source = cc.settings_for_run(args.settings)
    except cc.SettingsError as exc:
        print(f"table_routing: {exc}", file=sys.stderr)
        return 2
    with cc.settings_in_use(values, source):          # source is repo-relative (settings_for_run)
        return _main(args)


def _main(args: argparse.Namespace) -> int:
    failed = False
    for stage in ([args.stage] if args.stage else STAGES):
        routing = load(args.file, stage)
        print(f"== stage {stage}: {routing.stage_title}")
        print(render_text(routing) + "\n")
        if args.write:
            out = svg_path(stage, args.file)
            out.write_text(render_svg(routing))
            print(f"wrote {out}\n")
        failed |= any(c.verdict == cc.FAIL for c in check_all(routing))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
