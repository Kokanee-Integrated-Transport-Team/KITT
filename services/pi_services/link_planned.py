"""The full layout view of KITT LINK: the planned full-size layout, PLANNED, NOT BUILT.

A planned layout folder (kitt/layouts/full-size-planned/) holds ``map.toml`` (the block names and the
phase each belongs to), ``diagram.toml`` (the turnouts, the places A to D, the planned trains and a text
drawing) and ``track-plan.svg``. Both TOML files say ``planned = true``.

Nothing in it exists, so it is kept apart from the layout KITT runs on:

- ``PlannedLayout`` is its own type. It has no EX-RAIL IDs, detector numbers, turnout IDs, tags or
  connections, and no state: every block is ``PLANNED``, whatever a board reports.
- The other loaders refuse the folder (dispatch_map.refuse_planned): the dispatcher, the supervised lap
  and drive, the Throttle window, the right-of-way plan and the occupancy engine never get it.
- No tapped line reaches this module. The trains are drawn only for ``--demo``, each with a DEMO mark.

This module only reads files and text. It never opens a serial port and has nothing to send.
Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import math
import pathlib
import re
import tomllib
import xml.etree.ElementTree as ET
from dataclasses import dataclass, replace
from typing import Dict, List, Mapping, Optional, Tuple

REPO = pathlib.Path(__file__).resolve().parents[2]
FULL_LAYOUT = REPO / "kitt" / "layouts" / "full-size-planned"
SCHEMA_VERSION = 1
PHASES = (1, 2, 3)

# The one thing the view says about any block. It is not one of link_layout's states, on purpose.
PLANNED = "planned, not built"
HEADING = "PLANNED, NOT BUILT"
DEMO_MARK = "DEMO"

VIEW_OVAL, VIEW_FULL = "oval", "full"
VIEWS = (VIEW_OVAL, VIEW_FULL)                       # the first is the default, always
VIEW_LABELS = {VIEW_OVAL: "Test oval", VIEW_FULL: "Full layout (planned)"}

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


@dataclass(frozen=True)
class PhaseStyle:
    """How a phase's track is drawn. The line style tells the phases apart without colour. The colours are
    none of the test oval's (link_plan): blue means occupied there."""

    colour: str
    width: str
    dash: str
    word: str


PHASE_STYLES: Mapping[int, PhaseStyle] = {
    1: PhaseStyle("#1F6F78", "5.5", "", "single line"),
    2: PhaseStyle("#4A5563", "7", "", "double line"),
    3: PhaseStyle("#8A5A2B", "5", "9 5", "dashed line"),
}
DEMO_COLOUR = "#8E24AA"


class PlannedError(ValueError):
    """The planned layout's folder is missing a file, or its files do not match."""


@dataclass(frozen=True)
class PlannedBlock:
    name: str
    phase: int
    about: str


@dataclass(frozen=True)
class Place:
    name: str
    block: str
    use: str


@dataclass(frozen=True)
class PlannedTrain:
    name: str
    phase: int
    demo_block: str


@dataclass(frozen=True)
class PlannedLayout:
    title: str
    blocks: Mapping[str, PlannedBlock]
    turnouts: Mapping[str, int]            # name -> the phase that lays it
    places: Mapping[str, Place]
    trains: Mapping[str, PlannedTrain]
    art: Tuple[str, ...]                   # the text drawing
    svg: str                               # the drawing, as in the file
    planned: bool = True                   # what dispatch_map.refuse_planned looks for

    def block_state(self, name: str) -> str:
        """Always PLANNED: a block that does not exist is never free, occupied or known."""
        if name not in self.blocks:
            raise KeyError(name)
        return PLANNED

    def count(self, phase: int) -> Tuple[int, int]:
        """(blocks, turnouts) once ``phase`` is built: each phase includes the ones before it."""
        return (sum(b.phase <= phase for b in self.blocks.values()),
                sum(p <= phase for p in self.turnouts.values()))

    def summary(self) -> str:
        """One line for the compact and plain views."""
        blocks, turnouts = self.count(PHASES[-1])
        return f"FULL LAYOUT | {HEADING} | {blocks} blocks, {turnouts} turnouts in {len(PHASES)} phases | no state to show"


def _read(path: pathlib.Path) -> dict:
    try:
        with open(path, "rb") as handle:
            data = tomllib.load(handle)
    except (OSError, ValueError) as exc:
        raise PlannedError(f"cannot read {path}: {exc}") from exc
    if data.get("planned") is not True:
        raise PlannedError(f"{path}: planned = true is required: only a layout that is not built is shown here")
    if data.get("schema_version") != SCHEMA_VERSION:
        raise PlannedError(f"{path}: schema_version must be {SCHEMA_VERSION}")
    return data


def _tables(data: dict, key: str, fields: Mapping[str, type], where: pathlib.Path) -> Dict[str, dict]:
    """[key.NAME] tables with exactly ``fields``. An ID, a detector or a tag is an unknown key: refused."""
    raw = data.get(key)
    if not isinstance(raw, dict) or not raw:
        raise PlannedError(f"{where}: [{key}.*] is required")
    for name, table in raw.items():
        if not isinstance(table, dict) or set(table) != set(fields):
            raise PlannedError(f"{where}: [{key}.{name}] takes exactly {', '.join(fields)}")
        for field, kind in fields.items():
            if type(table[field]) is not kind or table[field] == "":
                raise PlannedError(f"{where}: [{key}.{name}].{field} is not valid")
        if "phase" in fields and table["phase"] not in PHASES:
            raise PlannedError(f"{where}: [{key}.{name}].phase must be one of {PHASES}")
    return raw


def load_planned(folder=FULL_LAYOUT) -> PlannedLayout:
    """Read and check a planned layout folder. Refuses a folder that is not marked planned."""
    folder = pathlib.Path(folder)
    map_path, diagram_path = folder / "map.toml", folder / "diagram.toml"
    data, diagram = _read(map_path), _read(diagram_path)
    for path, table, allowed in ((map_path, data, {"blocks"}),
                                 (diagram_path, diagram, {"title", "plan", "turnouts", "places", "trains", "views"})):
        unknown = set(table) - allowed - {"schema_version", "planned"}
        if unknown:
            raise PlannedError(f"{path}: unknown key(s) {sorted(unknown)}")
    blocks = {n: PlannedBlock(n, t["phase"], t["about"])
              for n, t in _tables(data, "blocks", {"phase": int, "about": str}, map_path).items()}
    turnouts = {n: t["phase"] for n, t in _tables(diagram, "turnouts", {"phase": int}, diagram_path).items()}
    places = {n: Place(n, t["block"], t["use"])
              for n, t in _tables(diagram, "places", {"block": str, "use": str}, diagram_path).items()}
    trains = {n: PlannedTrain(n, t["phase"], t["demo_block"])
              for n, t in _tables(diagram, "trains", {"phase": int, "demo_block": str}, diagram_path).items()}
    for where, block in [(f"places.{p.name}", p.block) for p in places.values()] + \
                        [(f"trains.{t.name}", t.demo_block) for t in trains.values()]:
        if block not in blocks:
            raise PlannedError(f"{diagram_path}: [{where}]: block {block!r} is not in map.toml")
    views = diagram.get("views")
    if not isinstance(views, list) or len(views) != 1 or not isinstance(views[0], dict) \
            or set(views[0]) != {"art"} or not isinstance(views[0]["art"], str):
        raise PlannedError(f"{diagram_path}: needs exactly one [[views]] entry, with art")
    art = _art(views[0]["art"], blocks, turnouts, places, diagram_path)
    plan, title = diagram.get("plan"), diagram.get("title")
    if not isinstance(title, str) or not title:
        raise PlannedError(f"{diagram_path}: title is required")
    if not isinstance(plan, str) or not plan.endswith(".svg") or "/" in plan or "\\" in plan:
        raise PlannedError(f"{diagram_path}: plan must be the name of an .svg file in the layout folder")
    layout = PlannedLayout(title, blocks, turnouts, places, trains, art, "")
    layout = replace(layout, svg=_load_svg(folder / plan, layout))
    try:                                   # a drawing the window cannot style is refused here, not in the window
        styled_svg(layout, demo=True)
    except (KeyError, TypeError, ValueError) as exc:
        raise PlannedError(f"{folder / plan}: the drawing cannot be styled: {exc!r}") from exc
    return layout


def _art(text: str, blocks, turnouts, places, where: pathlib.Path) -> Tuple[str, ...]:
    rows = [row.rstrip() for row in text.strip("\n").split("\n")]
    joined = "\n".join(rows)
    if HEADING not in joined:
        raise PlannedError(f"{where}: the text drawing must say {HEADING}")
    missing = [n for n in list(blocks) + list(turnouts)
               if not re.search(rf"(?<![\w.]){re.escape(n)}(?![\w.])", joined)] + \
              [p for p in places if f"({p})" not in joined]
    if missing:
        raise PlannedError(f"{where}: the text drawing does not show {missing}")
    width = max(len(row) for row in rows)
    return tuple(row.ljust(width) for row in rows)


def _tag(name: str) -> str:
    return f"{{{SVG_NS}}}{name}"


def _load_svg(path: pathlib.Path, layout: PlannedLayout) -> str:
    """Read the drawing and check that it draws and names every block in its own phase, every turnout, every
    place and a spot for each demo train, and says that it is planned."""
    try:
        text = path.read_text(encoding="utf-8")
        root = ET.fromstring(text)
    except (OSError, ValueError, ET.ParseError) as exc:
        raise PlannedError(f"cannot read plan {path}: {exc}") from exc
    if root.tag != _tag("svg"):
        raise PlannedError(f"{path} is not an SVG drawing")
    for group in root.iter():
        phase = group.get("data-phase")
        if phase is None:
            continue
        if phase not in {str(p) for p in PHASES}:
            raise PlannedError(f"{path}: data-phase {phase!r} is not a phase")
        for el in group.iter():
            block = el.get("data-block")
            if block is not None and (block not in layout.blocks or str(layout.blocks[block].phase) != phase):
                raise PlannedError(f"{path}: data-block {block!r} is not a Phase {phase} block in map.toml")
    for attribute, wanted in (("data-block", layout.blocks), ("data-label", layout.blocks),
                              ("data-turnout", layout.turnouts), ("data-turnout-label", layout.turnouts),
                              ("data-place", layout.places),
                              ("data-train-anchor", {t.demo_block for t in layout.trains.values()})):
        drawn = [el.get(attribute) for el in root.iter() if el.get(attribute) is not None]
        if set(drawn) != set(wanted) or len(set(drawn)) != len(drawn):
            raise PlannedError(f"{path}: {attribute} must name each of {sorted(wanted)} once")
    if not any((el.text or "").strip() == HEADING for el in root.iter(_tag("text"))):
        raise PlannedError(f"{path}: the drawing must say {HEADING}")
    return text


def styled_svg(layout: PlannedLayout, demo: bool = False) -> str:
    """The drawing with each phase in its own line style. ``demo``: the planned trains too, each with a DEMO
    mark. There is no state to colour: the drawing is the same whatever any board reports."""
    root = ET.fromstring(layout.svg)
    for el in root.iter():
        phase = el.get("data-phase") or el.get("data-key-phase")
        if phase is None:
            continue
        style = PHASE_STYLES[int(phase)]
        el.set("stroke", style.colour)
        el.set("stroke-width", style.width)
        el.attrib.pop("stroke-dasharray", None)
        if style.dash:
            el.set("stroke-dasharray", style.dash)
    if demo:
        anchors = {el.get("data-train-anchor"): el for el in root.iter() if el.get("data-train-anchor")}
        layer = ET.SubElement(root, _tag("g"), {"data-demo-trains": "true"})
        for train in layout.trains.values():
            anchor = anchors[train.demo_block]
            x, y = float(anchor.get("cx")), float(anchor.get("cy"))
            if not (math.isfinite(x) and math.isfinite(y)):
                raise ValueError(f"data-train-anchor {train.demo_block}: cx and cy must be numbers")
            _demo_train(layer, x, y, train.name)
    return ET.tostring(root, encoding="unicode")


def _demo_train(parent: ET.Element, x: float, y: float, name: str) -> None:
    """A made-up train beside its block: a dashed box that starts with DEMO."""
    text = f"{DEMO_MARK} {name}"
    width = 8.6 * len(text) + 12
    ET.SubElement(parent, _tag("rect"), {"x": f"{x - width / 2:g}", "y": f"{y - 9:g}", "width": f"{width:g}",
                                         "height": "18", "rx": "3", "fill": "#FFFFFF", "stroke": DEMO_COLOUR,
                                         "stroke-width": "1.5", "stroke-dasharray": "4 2"})
    label = ET.SubElement(parent, _tag("text"), {"data-demo-train": name, "x": f"{x:g}", "y": f"{y + 4.5:g}",
                                                 "font-size": "12", "font-weight": "bold", "text-anchor": "middle",
                                                 "fill": DEMO_COLOUR})
    label.text = text


def key_lines(layout: PlannedLayout, demo: bool = False) -> List[Tuple[str, Optional[str], bool]]:
    """(text, colour or None, bold) lines for the Key button: every block by name, phase by phase."""
    out: List[Tuple[str, Optional[str], bool]] = [(f"{HEADING}. Every block: {PLANNED}.", "#B45309", True)]
    for phase in PHASES:
        style = PHASE_STYLES[phase]
        out.append((f"Phase {phase}, {style.word}", style.colour, True))
        out += [(f"{b.name}: {b.about}", None, False) for b in layout.blocks.values() if b.phase == phase]
    out.append((f"Places: {', '.join(f'{p.name} {p.use}' for p in layout.places.values())}", None, False))
    if demo:
        out.append((f"Trains with a {DEMO_MARK} mark are made up. No train runs on this layout.", DEMO_COLOUR, True))
    return out


def text_lines(layout: PlannedLayout, demo: bool = False) -> List[str]:
    """The text drawing for the terminal window, with the demo trains listed under it."""
    out = list(layout.art)
    if demo:
        out.append(f"{DEMO_MARK}, not real: " + ", ".join(f"{t.name} at {t.demo_block}" for t in layout.trains.values()))
    return out
