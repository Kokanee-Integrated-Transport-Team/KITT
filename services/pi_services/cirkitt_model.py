"""cirKITT Designer's wiring level: parts, pins, wires and nets, under KITT's one system model.

``hardware/wiring/kitt-system.toml`` stays the system level (devices and links, drawn by the System
and Wiring tabs). Its optional ``include`` lists wiring files in the same folder. Each wiring file
holds:

- ``[[place]]``: a part placed in the wiring. ``id`` is a system device (``csb1``) or a wiring-only
  item (a terminal strip, a gapped rail) with its own ``title``. ``part`` names a file in
  ``hardware/parts/``; ``ref`` is a stable reference designator (U2, TB1), never reused.
  ``pullups`` lists the part's pins that have a pull-up (the sketch's ``INPUT_PULLUP``, or a fitted
  resistor).
- ``[[wires]]``: one wire from ``place:PIN`` to ``place:PIN``, with ``net``, ``colour``, ``awg``,
  ``length_m``, ``current_a`` (when known or measured), ``status`` and, optionally,
  ``link = "<from> -> <to>"``: the system link this wire details. ``length_estimated = true`` marks a
  length worked out from a plan: it is shown with a mark, and the wire is measured before it is cut.

``status`` of a place or a wire says how sure the drawing is: ``placeholder`` (not known yet), ``planned``
(a design value with its source in the notes: not installed, not measured) or ``known`` (from KITT's notes,
not checked on the layout). ``planned`` counts as computable where only arithmetic is meant (gauge, load and
voltage drop, always shown "as planned") and is as strict as ``placeholder`` wherever something must be
fitted: it never proves an isolator, a test step or a build list. Turnouts and short records take only
``known`` and ``placeholder``.

Also in a wiring file:

- ``[[turnout]]``: a turnout and its driver abstraction (scope section 6, D-204): ``driver_type``
  (any controller type: ``servo``, ``stall_motor``, ``solenoid_pair`` or ``other``), ``driver`` (the
  controller's output pins, ``place:PIN``), ``actuator`` (the servo, motor or solenoid place),
  ``power`` (the actuator's supply pin), ``power_switched`` and ``switch`` (D-579), ``spring``,
  ``feedback`` with ``feedback_type`` and ``feedback_side`` (point contacts, D-567 JQ-4) and
  ``foul_sensors`` (the IR foul sensors' places), and ``blocks`` (the blocks its routes join). Every field is optional so
  a turnout can be drawn before its driver is chosen; the checks in cirkitt_turnout.py and the ERC's
  turnout short rule name what is missing. cirKITT only describes the turnout: nothing is sent to
  hardware (D-229).
- ``[[short]]``: a short found on the layout with some turnout positions (M-15: B5 with T3 and T4
  both closed): ``blocks``, ``turnouts`` (a table of turnout id = "closed" or "thrown"), ``source``
  (the record), ``fixed`` (what was done) and ``retested`` (the date a retest found no short,
  "YYYY-MM-DD", never in the future) (D-323). The ERC reads each one as ERROR until both ``fixed`` and
  ``retested`` are recorded.
- ``[[no_short]]``: a test that found no short with these turnout positions: ``turnouts`` and
  ``source`` (the test record). Every combination of positions of turnouts that share a block needs a
  ``[[short]]`` or a ``[[no_short]]`` (a test of one turnout alone cannot rule out a short that two
  make together). Blank text counts as missing.

Which board pin each device uses, the sketch constant behind it, and how far each device has got
(planned ... confirmed working) are the device inventory's (``hardware/wiring/inventory.toml``,
kitt_inventory.py, added by the device inventory work, PR 71), not repeated here: one fact, one place.

Nets are worked out from the wires (and from parts' ``bridges``), never typed twice. Bridges chain:
a part's bridges a-b, b-c and c-d make one conductor, so a wire on a and a wire on d are one net.
Design: docs/cirkitt-designer.md section 4.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import datetime
import math
import pathlib
import re
import tomllib
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

PARTS_DIR = ls.REPO / "hardware" / "parts"
PIN_TYPES = ("input", "output", "bidirectional", "tri_state", "passive", "power_in", "power_out",
             "open_collector", "open_emitter", "no_connect")
PLANNED = "planned"                       # a design value: not installed, not measured
# How sure the drawing is; how far the hardware has got is the inventory's stage (which has its own "planned").
STATUSES = (ls.KNOWN, PLANNED, ls.PLACEHOLDER)
RECORD_STATUSES = (ls.KNOWN, ls.PLACEHOLDER)     # turnouts, [[short]] and [[no_short]]: records of what is there
PinRef = Tuple[str, str]          # (place id, pin name)


class ModelError(ValueError):
    """A part or wiring file cannot be read or does not make sense."""


@dataclass(frozen=True)
class Pin:
    name: str
    number: str
    type: str
    i_max_a: Optional[float] = None
    v_min: Optional[float] = None
    v_max: Optional[float] = None
    notes: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Part:
    id: str
    title: str
    pins: Tuple[Pin, ...]
    bridges: Tuple[Tuple[str, str], ...] = ()
    datasheet: str = ""
    notes: Tuple[str, ...] = ()
    wire_awg: Optional[Tuple[int, int]] = None     # [ratings] wire_awg: the gauges its terminals take (thick, thin)
    terminal_pins: Tuple[str, ...] = ()           # [ratings] terminal_pins: the pins wire_awg applies to; () = all
    drives: Tuple[Port, ...] = ()                 # [[drives]]: pin pairs it drives (a supply, a booster output)
    loads: Tuple[Port, ...] = ()                  # [[loads]]: pin pairs its own draw_a is taken from
    track_through: Tuple[str, ...] = ()           # track_through: pins that are the user's own insulated track feeder
                                                  # passing through the part (a BD20's sense hole), no contact of its own

    def pin(self, name: str) -> Optional[Pin]:
        for pin in self.pins:
            if pin.name == name:
                return pin
        return None


@dataclass(frozen=True)
class Place:
    id: str
    title: str
    part: str
    ref: str
    system: bool                   # True when it is a device in kitt-system.toml
    pullups: Tuple[str, ...] = ()
    status: str = ls.KNOWN
    source: str = ""               # the wiring file it came from
    notes: Tuple[str, ...] = ()
    ohms: Optional[float] = None   # a placed resistor's value
    vf: Optional[float] = None     # a placed LED's forward voltage at if_a (its datasheet point)
    if_a: Optional[float] = None


@dataclass(frozen=True)
class Port:
    """A pair of a part's pins that is a SOURCE (``kind`` dc or dcc; ``volts`` a number, or None for "the
    device's supply": its own supply_v, else the voltage upstream of it) or a LOAD (the device's draw_a)."""
    plus: str
    minus: str
    kind: str = "dc"
    volts: Optional[float] = None
    kind_stated: bool = False          # kind written in the part file (else the default, dc)


@dataclass(frozen=True)
class Wire:
    id: str
    a: PinRef
    b: PinRef
    net: str = ""
    colour: str = ""
    awg: Optional[int] = None
    length_m: Optional[float] = None
    status: str = ls.PLACEHOLDER
    link: Optional[Tuple[str, str]] = None
    source: str = ""
    notes: Tuple[str, ...] = ()
    current_a: Optional[float] = None      # running current through this wire, when known or measured
    length_estimated: bool = False         # length_m comes from a plan, not from a tape measure


@dataclass(frozen=True)
class Net:
    name: str                      # the wires' net name, or "N?<first pin>" when no wire names it
    pins: Tuple[PinRef, ...]
    wires: Tuple[str, ...]
    names: Tuple[str, ...]         # every net name its wires use (more than one is an ERC error)


DRIVER_TYPES = ("servo", "stall_motor", "solenoid_pair", "other")   # D-204: any controller type
DRIVER_PINS = {"servo": 1, "stall_motor": 2, "solenoid_pair": 2}     # driver outputs each type needs
FEEDBACK_TYPES = ("microswitch", "reed", "other")
FEEDBACK_SIDES = ("tie_bar", "other")
SPRINGS = ("peco_over_centre", "none", "other")
TURNOUT_KEYS = ("id", "title", "driver_type", "driver", "actuator", "power", "power_switched", "switch", "spring",
                "feedback", "feedback_type", "feedback_side", "foul_sensors", "status", "notes", "blocks")


@dataclass(frozen=True)
class Turnout:
    """A turnout place and its driver abstraction. ``None`` or an empty tuple means not recorded."""
    id: str
    title: str
    driver_type: Optional[str] = None
    driver: Tuple[PinRef, ...] = ()          # the controller's output pin(s) that move it
    actuator: Optional[str] = None           # the servo, motor or solenoid place
    power: Optional[PinRef] = None           # the actuator's supply pin
    power_switched: Optional[bool] = None    # True: the supply is on only during a move (D-579)
    switch: Optional[str] = None             # the place that switches the supply
    spring: Optional[str] = None             # what holds the blades between moves
    feedback: Tuple[PinRef, ...] = ()        # point position contacts (normal, reverse)
    feedback_type: Optional[str] = None
    feedback_side: Optional[str] = None
    foul_sensors: Tuple[str, ...] = ()       # IR foul sensor places
    status: str = ls.PLACEHOLDER
    source: str = ""
    notes: Tuple[str, ...] = ()
    blocks: Tuple[str, ...] = ()             # the blocks its routes join (B5, B6)


TURNOUT_POSITIONS = ("closed", "thrown")
# The oval's turnouts and the blocks each one joins: the curve block it sits in, and the main and bypass its
# legs lead to (kitt/layouts/oval-4x8/README.md, "Blocks").
OVAL_BLOCKS = {"T1": frozenset({"B1", "B3", "B4"}), "T2": frozenset({"B2", "B3", "B4"}),
               "T3": frozenset({"B2", "B5", "B6"}), "T4": frozenset({"B1", "B5", "B6"})}
# The top-level names a wiring file and kitt-system.toml may use; any other is refused (R269-A8).
WIRING_TABLES = ("schema_version", "place", "wires", "turnout", "short", "no_short")
SYSTEM_TABLES = ("schema_version", "title", "width", "height", "include", "devices", "links")


@dataclass(frozen=True)
class Short:
    """A short found on the layout with these turnout positions (M-15). It counts as fixed only with both
    ``fixed`` (what was done) and ``retested`` (the date) recorded: text alone cannot prove a retest (W269-1)."""
    blocks: Tuple[str, ...]
    turnouts: Tuple[Tuple[str, str], ...]    # (turnout id, closed or thrown)
    source: str
    fixed: str = ""
    file: str = ""
    status: str = ls.PLACEHOLDER             # known once the record is checked; placeholder rows are marked
    retested: str = ""

    @property
    def is_fixed(self) -> bool:
        return bool(self.fixed and self.retested)


@dataclass
class Wiring:
    system: ls.System
    parts: Dict[str, Part]
    places: Dict[str, Place]
    wires: Tuple[Wire, ...]
    files: Tuple[str, ...] = ()
    turnouts: Tuple[Turnout, ...] = ()
    shorts: Tuple[Short, ...] = ()
    no_shorts: Tuple[Short, ...] = ()        # [[no_short]]: positions tested with no short

    def part_of(self, place: str) -> Part:
        return self.parts[self.places[place].part]

    def pin(self, ref: PinRef) -> Pin:
        found = self.part_of(ref[0]).pin(ref[1])
        assert found is not None
        return found

    def nets(self) -> List[Net]:
        return build_nets(self)


# -- reading ----------------------------------------------------------------------------------

def _text(raw: dict, key: str, where: str, default: Optional[str] = None) -> str:
    value = raw.get(key, default)
    if not isinstance(value, str) or (default is None and not value):
        raise ModelError(f"{where}: {key} must be text")
    return value


def _texts(raw: dict, key: str, where: str) -> Tuple[str, ...]:
    value = raw.get(key, [])
    if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
        raise ModelError(f"{where}: {key} must be a list of text")
    return tuple(value)


# A sanity range for a placed LED's vf, not a guess at any LED: anything outside it is a typing
# mistake, and far outside it the diode model overflows.
LED_VF_RANGE = (0.5, 30.0)


def _number(raw: dict, key: str, where: str) -> Optional[float]:
    if key not in raw:
        return None
    value = raw[key]
    if (isinstance(value, bool) or not isinstance(value, (int, float)) or not value > 0
            or not math.isfinite(value)):
        raise ModelError(f"{where}: {key} must be a number above 0")
    return float(value)


def _tables(data: object, key: str, where: str) -> List[dict]:
    """``key``'s array of tables ([[key]]), checked: a wrong shape (``[key]`` or ``key = ["x"]``) is a
    ModelError, never an AttributeError further on."""
    if not isinstance(data, dict):
        raise ModelError(f"{where}: must be a table")
    value = data.get(key, [])
    if not isinstance(value, list) or not all(isinstance(entry, dict) for entry in value):
        raise ModelError(f"{where}: {key} must be written [[{key}]] (a list of tables)")
    return value


def _read_toml(path: pathlib.Path) -> dict:
    try:
        with open(path, "rb") as f:
            return tomllib.load(f)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ModelError(f"cannot read {path}: {exc}") from exc


def parse_part(data: dict, where: str) -> Part:
    ident = _text(data, "id", where)
    pins: List[Pin] = []
    seen = set()
    for i, raw in enumerate(_tables(data, "pins", where)):
        at = f"{where} pins[{i}]"
        name = _text(raw, "name", at)
        if name in seen:
            raise ModelError(f"{at}: pin {name!r} is listed twice")
        seen.add(name)
        kind = _text(raw, "type", at)
        if kind not in PIN_TYPES:
            raise ModelError(f"{at}: type must be one of {', '.join(PIN_TYPES)}")
        pins.append(Pin(name, _text(raw, "number", at, name), kind, _number(raw, "i_max_a", at),
                        _number(raw, "v_min", at), _number(raw, "v_max", at), _texts(raw, "notes", at)))
    if not pins:
        raise ModelError(f"{where}: a part needs at least one pin")
    bridges = []
    bridges_raw = data.get("bridges", [])
    if not isinstance(bridges_raw, list):
        raise ModelError(f"{where}: bridges must be a list of pin pairs")
    for pair in bridges_raw:
        if (not isinstance(pair, list) or len(pair) != 2 or not all(isinstance(p, str) and p in seen for p in pair)):
            raise ModelError(f"{where}: each bridge must be two of the part's pin names")
        bridges.append((pair[0], pair[1]))
    track_through = _texts(data, "track_through", where)
    unknown = [p for p in track_through if p not in seen]
    if unknown:
        raise ModelError(f"{where}: track_through names pins the part does not have: {', '.join(unknown)}")
    ratings = data.get("ratings", {})
    if not isinstance(ratings, dict):
        raise ModelError(f"{where}: ratings must be a table")
    wire_awg = ratings.get("wire_awg")
    if wire_awg is not None:
        if (not isinstance(wire_awg, list) or len(wire_awg) != 2
                or not all(isinstance(g, int) and not isinstance(g, bool) for g in wire_awg)):
            raise ModelError(f"{where}: ratings.wire_awg must be [thickest, thinnest] gauges, e.g. [16, 28]")
        wire_awg = (min(wire_awg), max(wire_awg))
    terminal_pins = _texts(ratings, "terminal_pins", f"{where} ratings")
    unknown = [p for p in terminal_pins if p not in seen]
    if unknown:
        raise ModelError(f"{where}: ratings.terminal_pins names pins the part does not have: {', '.join(unknown)}")
    ports = {}
    for key in ("drives", "loads"):
        found = []
        for i, raw in enumerate(_tables(data, key, where)):
            at = f"{where} {key}[{i}]"
            plus, minus = _text(raw, "plus", at), _text(raw, "minus", at)
            if plus not in seen or minus not in seen or plus == minus:
                raise ModelError(f"{at}: plus and minus must be two of the part's pins")
            kind = _text(raw, "kind", at, "dc")
            if kind not in ("dc", "dcc"):
                raise ModelError(f"{at}: kind must be dc or dcc")
            found.append(Port(plus, minus, kind, _number(raw, "volts", at), "kind" in raw))
        ports[key] = tuple(found)
    return Part(ident, _text(data, "title", where), tuple(pins), tuple(bridges),
                _text(data, "datasheet", where, ""), _texts(data, "notes", where), wire_awg, terminal_pins,
                ports["drives"], ports["loads"], track_through)


def load_parts(folder: pathlib.Path = PARTS_DIR) -> Dict[str, Part]:
    parts: Dict[str, Part] = {}
    for path in sorted(folder.glob("*.toml")):
        part = parse_part(_read_toml(path), path.name)
        if part.id != path.stem:
            raise ModelError(f"{path.name}: id {part.id!r} must match the file name")
        parts[part.id] = part
    return parts


def _pin_ref(text: object, where: str) -> PinRef:
    if not isinstance(text, str) or text.count(":") != 1 or not all(text.split(":")):
        raise ModelError(f"{where}: a wire end must be written place:PIN, not {text!r}")
    place, pin = text.split(":")
    return place, pin


def _link_ref(text: object, where: str) -> Tuple[str, str]:
    if not isinstance(text, str) or text.count("->") != 1:
        raise ModelError(f"{where}: link must be written \"<from> -> <to>\"")
    src, dst = (s.strip() for s in text.split("->"))
    return src, dst


def _choice(raw: dict, key: str, where: str, allowed: Sequence[str]) -> Optional[str]:
    if key not in raw:
        return None
    value = raw[key]
    if value not in allowed:
        raise ModelError(f"{where}: {key} must be one of {', '.join(allowed)}")
    return value


def _place_name(value: object, where: str, key: str, places: Dict[str, Place]) -> str:
    if not isinstance(value, str) or value not in places:
        raise ModelError(f"{where}: {key} {value!r} is not placed in any wiring file")
    return value


def _placed_pin(value: object, where: str, key: str, places: Dict[str, Place], parts: Dict[str, Part]) -> PinRef:
    ref = _pin_ref(value, f"{where} {key}")
    _place_name(ref[0], where, key, places)
    if parts[places[ref[0]].part].pin(ref[1]) is None:
        raise ModelError(f"{where}: {key}: {places[ref[0]].part} has no pin {ref[1]!r}")
    return ref


def parse_turnout(raw: dict, where: str, source: str, places: Dict[str, Place],
                  parts: Dict[str, Part]) -> Turnout:
    """One [[turnout]] table. Names it uses must exist; facts it leaves out stay None."""
    ident = _text(raw, "id", where)
    unknown = sorted(set(raw) - set(TURNOUT_KEYS))
    if unknown:
        raise ModelError(f"{where}: unknown key(s) {', '.join(unknown)}; a turnout takes {', '.join(TURNOUT_KEYS)}")

    def pins(key: str) -> Tuple[PinRef, ...]:
        value = raw.get(key, [])
        if isinstance(value, str):
            value = [value]
        if not isinstance(value, list):
            raise ModelError(f"{where}: {key} must be place:PIN or a list of them")
        return tuple(_placed_pin(v, where, key, places, parts) for v in value)

    switched = raw.get("power_switched")
    if switched is not None and not isinstance(switched, bool):
        raise ModelError(f"{where}: power_switched must be true or false")
    status = _text(raw, "status", where, ls.PLACEHOLDER)
    if status not in RECORD_STATUSES:
        raise ModelError(f"{where}: status must be one of {', '.join(RECORD_STATUSES)}")
    return Turnout(
        ident, _text(raw, "title", where, ident), _choice(raw, "driver_type", where, DRIVER_TYPES), pins("driver"),
        _place_name(raw["actuator"], where, "actuator", places) if "actuator" in raw else None,
        _placed_pin(raw["power"], where, "power", places, parts) if "power" in raw else None,
        switched, _place_name(raw["switch"], where, "switch", places) if "switch" in raw else None,
        _choice(raw, "spring", where, SPRINGS), pins("feedback"),
        _choice(raw, "feedback_type", where, FEEDBACK_TYPES), _choice(raw, "feedback_side", where, FEEDBACK_SIDES),
        tuple(_place_name(v, where, "foul_sensors", places) for v in _texts(raw, "foul_sensors", where)),
        status, source, _texts(raw, "notes", where), _names(raw, "blocks", where))


def _names(raw: dict, key: str, where: str) -> Tuple[str, ...]:
    """A list of names, none blank (whitespace is not a fact)."""
    values = _texts(raw, key, where)
    if any(not v.strip() for v in values):
        raise ModelError(f"{where}: {key} must not hold a blank name")
    return tuple(v.strip() for v in values)


def _fact(raw: dict, key: str, where: str, required: bool) -> str:
    value = _text(raw, key, where, "")
    if required and not value.strip():
        raise ModelError(f"{where}: {key} must be text, not blank")
    return value.strip()


# Text that says there is no fix, or no test, yet (R269-A4). A list of words cannot prove a fix: it only
# keeps the plain ways of saying "not yet" out of ``fixed``. What makes a short fixed is ``retested`` (W269-1).
_PENDING_START = frozenset("tbd tba tbc todo to pending unknown unsure unclear untested unfixed unrepaired planned "
                           "will should must needs awaiting waiting later maybe soon n/a".split())
_NEGATIVE_START = frozenset("no not none nope never nothing false null nil n na cannot can't isn't hasn't partly "
                            "partially half".split())
_DONE = "(?:fixed|repaired|done|finished|completed?|started|tested|checked|measured|recorded|confirmed|known)"
_PENDING = re.compile(r"\b(?:tbd|todo|to do|pending|unfixed|untested|in progress|not yet|no fix|no test"
                      rf"|to be {_DONE}|(?:not|never)(?: been| yet| fully)* {_DONE})\b"
                      rf"|n't(?: been| yet| fully)* {_DONE}\b|\byet\W*$|^open\W*$")


def _says_not_done(text: str, first_word: bool) -> bool:
    """True when ``text`` says the thing is not done, or says nothing. ``first_word``: a leading "no" or "not"
    is enough (a fix); else only when it is the whole text ("no short found" is a test result)."""
    text = " ".join(text.replace("\u2019", "'").casefold().split())
    words = re.findall(r"n/a|[^\W_]+(?:'[^\W_]+)*", text)
    return (not any(c.isalpha() for c in text) or words[0] in _PENDING_START or bool(_PENDING.search(text))
            or (words[0] in _NEGATIVE_START and (first_word or len(words) == 1)))


_DATE = re.compile(r"(?<![0-9])[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])")


def _past_date(raw: dict, key: str, where: str, today: datetime.date) -> str:
    """A real calendar date written "YYYY-MM-DD" and not after ``today``, or "" when the key is missing or blank."""
    text = _fact(raw, key, where, False)
    if not text:
        return ""
    try:
        date = datetime.date.fromisoformat(text) if _DATE.fullmatch(text) else None
    except ValueError:
        date = None
    if date is None:
        raise ModelError(f"{where}: {key} {text!r} must be one real date written \"YYYY-MM-DD\"")
    if date > today:
        raise ModelError(f"{where}: {key} {text} is in the future (today is {today.isoformat()} UTC); record it only "
                         "once the retest is done")
    return text


def _same_name(name: str) -> str:
    return "".join(name.split()).casefold()


def _check_block_names(records: Iterable[Tuple[str, Sequence[str]]]) -> None:
    """Refuse two spellings of one block (B1 and b1): they would split its turnouts into two groups (R269-A7)."""
    seen = {_same_name(b): b for blocks in OVAL_BLOCKS.values() for b in blocks}
    for where, blocks in records:
        for block in blocks:
            first = seen.setdefault(_same_name(block), block)
            if first != block:
                raise ModelError(f"{where}: block {block!r} differs from {first!r} only by case or spaces; "
                                 "write one name for one block")


def _known_names(data: dict, allowed: Sequence[str], where: str) -> None:
    unknown = sorted(set(data) - set(allowed))
    if unknown:
        raise ModelError(f"{where}: unknown table(s) or key(s) {', '.join(unknown)}; this file takes "
                         f"{', '.join(allowed)}")


def parse_short(raw: dict, where: str, file: str, turnouts: Sequence[Turnout], today: datetime.date,
                tested: bool = False) -> Short:
    """One [[short]] (or, ``tested``, [[no_short]]) table: the turnouts it names must be recorded, each
    closed or thrown; a [[short]]'s blocks must be blocks those turnouts join, where they record them."""
    blocks = _names(raw, "blocks", where)
    if not blocks and not tested:
        raise ModelError(f"{where}: blocks must name the block(s) that short")
    positions = raw.get("turnouts")
    if not isinstance(positions, dict) or not positions:
        raise ModelError(f"{where}: turnouts must be a table of turnout id = closed or thrown")
    known = {t.id for t in turnouts}
    for ident, position in positions.items():
        if ident not in known:
            raise ModelError(f"{where}: turnout {ident!r} is not recorded in any [[turnout]]")
        if position not in TURNOUT_POSITIONS:
            raise ModelError(f"{where}: {ident} must be closed or thrown")
    joined = {b for t in turnouts if t.id in positions for b in t.blocks}
    if joined and not set(blocks) <= joined:
        raise ModelError(f"{where}: blocks {', '.join(sorted(set(blocks) - joined))} are not blocks its turnouts join")
    keys = {"blocks", "turnouts", "source", "status", "notes"} | (set() if tested else {"fixed", "retested"})
    unknown = sorted(set(raw) - keys)
    if unknown:
        raise ModelError(f"{where}: unknown key(s) {', '.join(unknown)}")
    status = _text(raw, "status", where, ls.PLACEHOLDER)
    if status not in RECORD_STATUSES:
        raise ModelError(f"{where}: status must be one of {', '.join(RECORD_STATUSES)}")
    source, fixed = _fact(raw, "source", where, True), "" if tested else _fact(raw, "fixed", where, False)
    retested = "" if tested else _past_date(raw, "retested", where, today)
    # Without a retest date the short stays an ERROR whatever fixed says, so "gaps cut, retest to do" may be
    # recorded; with one, text that says there is no fix contradicts it and is refused (words apart from a date).
    if fixed and retested and _says_not_done(_DATE.sub(" ", fixed), True):
        raise ModelError(f"{where}: fixed {fixed!r} does not name a fix, but retested is recorded; say what was done "
                         "and where it is recorded, or leave retested out until the retest is done")
    if tested and _says_not_done(source, False):
        raise ModelError(f"{where}: source {source!r} does not name a test; record a [[no_short]] only once the "
                         "test is done")
    return Short(blocks, tuple(sorted(positions.items())), source, fixed, file, status, retested)


def parse_wiring(system: ls.System, parts: Dict[str, Part], files: Sequence[Tuple[str, dict]],
                 today: Optional[datetime.date] = None) -> Wiring:
    """Build the wiring from (file name, parsed TOML) pairs, checking every name it uses. ``today`` (the UTC
    date when not given) is the last date a [[short]]'s ``retested`` may name."""
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    places: Dict[str, Place] = {}
    refs: Dict[str, str] = {}
    wires: List[Wire] = []
    wire_ids = set()
    raw_wires: List[Tuple[str, int, dict]] = []
    raw_turnouts: List[Tuple[str, int, dict]] = []
    raw_shorts: List[Tuple[str, int, dict]] = []
    raw_no_shorts: List[Tuple[str, int, dict]] = []
    for name, data in files:
        if data.get("schema_version") != 1:
            raise ModelError(f"{name}: schema_version must be 1")
        _known_names(data, WIRING_TABLES, name)
        for i, raw in enumerate(_tables(data, "place", name)):
            where = f"{name} place[{i}]"
            ident = _text(raw, "id", where)
            if ident in places:
                raise ModelError(f"{where}: {ident!r} is placed twice")
            part = _text(raw, "part", where)
            if part not in parts:
                raise ModelError(f"{where}: part {part!r} is not in hardware/parts/")
            ref = _text(raw, "ref", where)
            if ref in refs:
                raise ModelError(f"{where}: ref {ref} is already used by {refs[ref]}")
            refs[ref] = ident
            device = system.devices.get(ident)
            title = _text(raw, "title", where, device.title if device else None)
            status = _text(raw, "status", where, device.status if device else ls.PLACEHOLDER)
            if status not in STATUSES:
                raise ModelError(f"{where}: status must be one of {', '.join(STATUSES)}")
            pullups = _texts(raw, "pullups", where)
            for pin in pullups:
                if parts[part].pin(pin) is None:
                    raise ModelError(f"{where}: pull-up on {pin!r}, which {part} does not have")
            vf = _number(raw, "vf", where)
            if vf is not None and not LED_VF_RANGE[0] <= vf <= LED_VF_RANGE[1]:
                raise ModelError(f"{where}: vf must be from {LED_VF_RANGE[0]:g} to {LED_VF_RANGE[1]:g} V "
                                 "(an LED's forward voltage)")
            places[ident] = Place(ident, title, part, ref, device is not None, pullups, status, name,
                                  _texts(raw, "notes", where), _number(raw, "ohms", where), vf,
                                  _number(raw, "if_a", where))
        raw_wires += [(name, i, raw) for i, raw in enumerate(_tables(data, "wires", name))]
        raw_turnouts += [(name, i, raw) for i, raw in enumerate(_tables(data, "turnout", name))]
        raw_shorts += [(name, i, raw) for i, raw in enumerate(_tables(data, "short", name))]
        raw_no_shorts += [(name, i, raw) for i, raw in enumerate(_tables(data, "no_short", name))]
    for name, i, raw in raw_wires:
        where = f"{name} wires[{i}]"
        ident = _text(raw, "id", where)
        if ident in wire_ids:
            raise ModelError(f"{where}: wire {ident} is listed twice")
        wire_ids.add(ident)
        ends = (_pin_ref(raw.get("from"), where), _pin_ref(raw.get("to"), where))
        for place, pin in ends:
            if place not in places:
                raise ModelError(f"{where}: {place!r} is not placed in any wiring file")
            if parts[places[place].part].pin(pin) is None:
                raise ModelError(f"{where}: {places[place].part} has no pin {pin!r}")
        awg = raw.get("awg")
        if awg is not None and (not isinstance(awg, int) or isinstance(awg, bool) or awg not in cw.GAUGES):
            raise ModelError(f"{where}: awg must be one of {', '.join(map(str, cw.GAUGES))}")
        status = _text(raw, "status", where, ls.PLACEHOLDER)
        if status not in STATUSES:
            raise ModelError(f"{where}: status must be one of {', '.join(STATUSES)}")
        link = _link_ref(raw["link"], where) if "link" in raw else None
        if link is not None and not any((l.src, l.dst) == link for l in system.links):
            raise ModelError(f"{where}: there is no link {link[0]} -> {link[1]} in kitt-system.toml")
        length = _number(raw, "length_m", where)
        estimated = raw.get("length_estimated", False)
        if not isinstance(estimated, bool):
            raise ModelError(f"{where}: length_estimated must be true or false")
        if estimated and length is None:
            raise ModelError(f"{where}: length_estimated needs the length it is about (length_m)")
        wires.append(Wire(ident, ends[0], ends[1], _text(raw, "net", where, ""), _text(raw, "colour", where, ""),
                          awg, length, status, link, name, _texts(raw, "notes", where),
                          _number(raw, "current_a", where), estimated))
    turnouts: List[Turnout] = []
    for name, i, raw in raw_turnouts:
        turnout = parse_turnout(raw, f"{name} turnout[{i}]", name, places, parts)
        if any(t.id == turnout.id for t in turnouts):
            raise ModelError(f"{name} turnout[{i}]: turnout {turnout.id} is listed twice")
        turnouts.append(turnout)
    shorts = tuple(parse_short(raw, f"{name} short[{i}]", name, turnouts, today) for name, i, raw in raw_shorts)
    no_shorts = tuple(parse_short(raw, f"{name} no_short[{i}]", name, turnouts, today, tested=True)
                      for name, i, raw in raw_no_shorts)
    _check_block_names([(f"turnout {t.id}", t.blocks) for t in turnouts]
                       + [(f"{s.file} [[short]] ({s.source})", s.blocks) for s in shorts]
                       + [(f"{s.file} [[no_short]] ({s.source})", s.blocks) for s in no_shorts])
    return Wiring(system, parts, places, tuple(wires), tuple(name for name, _ in files), tuple(turnouts), shorts,
                  no_shorts)


def included_files(system_path: pathlib.Path = ls.DEFAULT_SYSTEM) -> List[pathlib.Path]:
    """The wiring files kitt-system.toml includes, in order."""
    system_path = pathlib.Path(system_path)
    data = _read_toml(system_path)
    _known_names(data, SYSTEM_TABLES, system_path.name)      # a [[short]] written here would be dropped
    includes = _texts(data, "include", system_path.name)
    paths = []
    for name in includes:
        path = system_path.parent / name
        if path.parent != system_path.parent:
            raise ModelError(f"{system_path.name}: include {name!r} must be a file in the same folder")
        paths.append(path)
    return paths


def load_system(system_path: pathlib.Path = ls.DEFAULT_SYSTEM) -> ls.System:
    try:
        return ls.load_system(pathlib.Path(system_path))
    except ls.SystemError_ as exc:
        raise ModelError(str(exc)) from exc


def load_wiring(system_path: pathlib.Path = ls.DEFAULT_SYSTEM, parts_dir: pathlib.Path = PARTS_DIR,
                today: Optional[datetime.date] = None) -> Wiring:
    """kitt-system.toml, the wiring files it includes, and the parts library (``today``: parse_wiring)."""
    system = load_system(system_path)
    files = [(path.name, _read_toml(path)) for path in included_files(system_path)]
    return parse_wiring(system, load_parts(parts_dir), files, today)


# -- nets -------------------------------------------------------------------------------------

def build_nets(wiring: Wiring) -> List[Net]:
    """Group pins joined by wires (or by a part's bridges) into nets."""
    parent: Dict[PinRef, PinRef] = {}

    def find(ref: PinRef) -> PinRef:
        parent.setdefault(ref, ref)
        while parent[ref] != ref:
            parent[ref] = parent[parent[ref]]
            ref = parent[ref]
        return ref

    def join(a: PinRef, b: PinRef) -> None:
        parent[find(a)] = find(b)

    for wire in wiring.wires:
        join(wire.a, wire.b)
    # Follow bridges from every pin reached so far, including pins reached through another bridge, so
    # chained bridges (a-b, b-c, c-d) join all their pins into one net.
    stack = list(parent)
    seen = set(stack)
    while stack:
        place, pin = stack.pop()
        for x, y in wiring.part_of(place).bridges:
            if pin in (x, y):
                join((place, x), (place, y))
                other = (place, y if pin == x else x)
                if other not in seen:
                    seen.add(other)
                    stack.append(other)
    groups: Dict[PinRef, List[PinRef]] = {}
    for ref in list(parent):
        groups.setdefault(find(ref), []).append(ref)
    nets = []
    for members in groups.values():
        member_set = set(members)
        wires = [w for w in wiring.wires if w.a in member_set]
        names = tuple(dict.fromkeys(w.net for w in wires if w.net))
        pins = tuple(sorted(members))
        nets.append(Net(names[0] if names else f"N?{pins[0][0]}:{pins[0][1]}", pins,
                        tuple(w.id for w in wires), names))
    return sorted(nets, key=lambda n: n.name)


def describe_pin(wiring: Wiring, ref: PinRef) -> str:
    place = wiring.places[ref[0]]
    return f"{place.ref} {place.title} {ref[1]}"


def pins_of_type(wiring: Wiring, net: Net, types: Iterable[str]) -> List[PinRef]:
    wanted = set(types)
    return [ref for ref in net.pins if wiring.pin(ref).type in wanted]
