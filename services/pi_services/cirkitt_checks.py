"""Cirkitt Designer, first step: gauge, load and voltage-drop checks over KITT's wiring file.

Reads hardware/wiring/kitt-system.toml (the one wiring model, see docs/cirkitt-designer.md) and
checks every link that carries power, plus every resistor-and-LED link:

- wire current against the gauge's two ratings (cirkitt_wire.RATING_BASIS says what they are), derated
  by cirkitt_wire.factor: a link's bundle counts every wire with load current run together, its own
  out-and-back pair included (2 or fewer: a pair alone, derated only on an UNVERIFIED row);
- voltage drop out and back (DC: percent of the supply; DCC: volts at the booster's trip current);
- predicted short-circuit current at the far end of a DCC wire against the booster's trip current,
  over the whole feeder path from the booster output (every DCC link in the chain, not one wire);
- a DCC wire's gauge against the booster's trip current: on track power the booster trip is the only
  overcurrent protection, so the wire must be rated for it (docs/cirkitt-designer.md);
- a power link with no net recorded: CANNOT CHECK, since DC and DCC are checked differently;
- fuses against the wire they protect and the load they carry;
- resistor-and-LED current against the driving pin's limit, and the resistor's power;
- each supply's load against its rating, and a booster's trip current against its supply.

Every result is OK, WARN, FAIL, CANNOT CHECK (naming the facts that are missing) or NOT CHECKED
(outside these checks, such as mains wiring). A missing fact is never filled in with a guess. The
only assumption is stated where it is used: an LED whose forward voltage is not recorded is checked
over 1.8 to 3.2 V, the range of common indicator LEDs, worst case.

The thresholds are adjustable settings (D-334, see SETTINGS): the defaults are the values in
docs/cirkitt-designer.md 9.5, each setting has a recommended range, and a value set outside its range
is flagged on every report. Code limits (NEC 240.4(D), the NEC adjustment factors, the wire table and
the wiring-fault rules) are fixed and are not settings. Advice only: nothing here arms, allows or
switches anything.

    python3 -m services.pi_services.cirkitt_checks            # report on kitt-system.toml
    python3 -m services.pi_services.cirkitt_checks --json     # the same, as JSON
    python3 -m services.pi_services.cirkitt_checks --system other.toml
    python3 -m services.pi_services.cirkitt_checks --settings my-settings.toml   # a [settings] table

Exit status: 0 no FAIL, 1 at least one FAIL, 2 the file cannot be read.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import math
import pathlib
import sys
import tomllib
from dataclasses import asdict, dataclass, field
from typing import Dict, Iterator, List, Mapping, Optional, Sequence, Set, Tuple

from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

FAIL, WARN, OK, CANNOT, SKIP = "FAIL", "WARN", "OK", "CANNOT CHECK", "NOT CHECKED"
VERDICTS = (FAIL, WARN, OK, CANNOT, SKIP)

# -- settings (D-334) ---------------------------------------------------------------------------
# The check thresholds are adjustable settings. Each has a default (docs/cirkitt-designer.md 9.5), a
# recommended range proposed for the owner's approval, and hard limits. A value outside its recommended
# range is used and flagged on every report (settings_results). A value outside its hard limits, a
# name that is not a setting, or a fixed code limit is refused with SettingsError. Nothing is clamped.
#
# Fixed, NOT settings (code limits): the NEC 240.4(D) ceilings (cirkitt_wire.NEC_FUSE_MAX), the NEC
# adjustment factors (cirkitt_wire.NEC_ADJUST), the wire table (cirkitt_wire.AMPACITY) and the
# wiring-fault rules (dcc_faults). The per-wire limits in cirkitt_wirechecks are half the link limits,
# worked out from these settings, not settings of their own.


class SettingsError(ValueError):
    """A settings value that cannot be used."""


@dataclass(frozen=True)
class Setting:
    name: str
    default: float
    low: float           # recommended range, proposed for the owner's approval (D-334)
    high: float
    hard_low: float      # refused outside these
    hard_high: float
    unit: str
    stricter: str        # "lower" or "higher": the end of the range that makes the check stricter
    why: str


SETTINGS: Tuple[Setting, ...] = (
    Setting("dc_drop_warn_pct", 3.0, 1.0, 5.0, 0.1, 20.0, "% of supply", "lower",
            "DC voltage drop, out and back, that gives a WARN."),
    Setting("dc_drop_fail_pct", 5.0, 2.0, 8.0, 0.1, 20.0, "% of supply", "lower",
            "DC voltage drop, out and back, that gives a FAIL."),
    Setting("dcc_drop_warn_v", 0.5, 0.25, 1.0, 0.05, 5.0, "V", "lower",
            "DCC drop at the booster's trip current that gives a WARN."),
    Setting("dcc_drop_fail_v", 1.0, 0.5, 2.0, 0.05, 5.0, "V", "lower",
            "DCC drop at the booster's trip current that gives a FAIL."),
    Setting("short_margin", 2.0, 2.0, 4.0, 1.0, 10.0, "x trip current", "higher",
            "Predicted short current at the far end must be at least this times the trip current."),
    Setting("psu_warn_share", 0.8, 0.5, 0.9, 0.1, 1.0, "of supply rating", "lower",
            "Continuous load on a supply above this share gives a WARN; over 1.0 is always a FAIL."),
    Setting("resistor_derate", 0.5, 0.25, 0.5, 0.05, 1.0, "of resistor rating", "lower",
            "A resistor dissipating more than this share of its rating gives a WARN."),
    Setting("led_vf_min_v", 1.8, 1.5, 2.0, 0.5, 5.0, "V", "lower",
            "Lowest LED forward voltage assumed when Vf is not recorded; sets the worst-case current."),
    Setting("led_vf_max_v", 3.2, 3.0, 3.6, 0.5, 30.0, "V", "higher",
            "Highest LED forward voltage assumed when Vf is not recorded; shown only, no verdict uses it."),
    Setting("wire_heat_warn_share", 1.0, 0.5, 1.0, 0.1, 1.0, "of lower rating", "lower",
            "Wire current, or DCC trip current, above this share of the gauge's lower rating gives a WARN."),
    Setting("wire_heat_fail_share", 1.0, 0.5, 1.0, 0.1, 1.0, "of higher rating", "lower",
            "Wire current, or DCC trip current, above this share of the gauge's higher rating gives a FAIL."),
)
SETTING: Dict[str, Setting] = {s.name: s for s in SETTINGS}
DEFAULTS: Dict[str, float] = {s.name: s.default for s in SETTINGS}
ORDERED = (("dc_drop_warn_pct", "dc_drop_fail_pct"), ("dcc_drop_warn_v", "dcc_drop_fail_v"),
           ("led_vf_min_v", "led_vf_max_v"), ("wire_heat_warn_share", "wire_heat_fail_share"))
FIXED_LIMITS = {
    "nec_fuse_max": "cirkitt_wire.NEC_FUSE_MAX, the NEC 240.4(D) ceilings",
    "nec_adjust": "cirkitt_wire.NEC_ADJUST, the NEC adjustment factors",
    "ampacity": "cirkitt_wire.AMPACITY, the wire table",
    "dcc_faults": "cirkitt_checks.dcc_faults, the wiring-fault rules",
}
SETTINGS_FILE = pathlib.Path(ls.REPO) / "hardware" / "wiring" / "cirkitt-settings.toml"

_active: Dict[str, float] = dict(DEFAULTS)
_active_source = "the defaults"


def check_settings(values: Mapping[str, object]) -> Dict[str, float]:
    """The full settings (defaults plus ``values``), or SettingsError naming what cannot be used."""
    out = dict(DEFAULTS)
    for name, value in values.items():
        key = str(name).lower()
        if key in FIXED_LIMITS:
            raise SettingsError(f"{name} is a fixed code limit ({FIXED_LIMITS[key]}), not a setting")
        if key not in SETTING:
            raise SettingsError(f"{name} is not a Cirkitt setting (settings: {', '.join(SETTING)})")
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise SettingsError(f"{name} must be a number, not {value!r}")
        s = SETTING[key]
        if not s.hard_low <= value <= s.hard_high:
            raise SettingsError(f"{name} = {value:g} {s.unit} is outside the limits it can take "
                                f"({s.hard_low:g} to {s.hard_high:g} {s.unit}); it was not used")
        out[key] = float(value)
    for warn, fail in ORDERED:
        if out[fail] < out[warn]:
            raise SettingsError(f"{fail} = {out[fail]:g} is below {warn} = {out[warn]:g}; "
                                "it must be the same or higher")
    return out


def load_settings(path: "str | pathlib.Path") -> Dict[str, float]:
    """Read a settings file: one [settings] table of name = value. Anything else is refused."""
    try:
        data = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise SettingsError(f"{path}: {exc}") from exc
    other = sorted(set(data) - {"settings"})
    if other:
        raise SettingsError(f"{path}: only a [settings] table is read, not {', '.join(other)}")
    table = data.get("settings", {})
    if not isinstance(table, dict):
        raise SettingsError(f"{path}: settings must be a table")
    return check_settings(table)


def use_settings(values: Optional[Mapping[str, object]] = None, source: str = "") -> Dict[str, float]:
    """Use these settings from now on (None: the defaults); returns the settings in use before."""
    global _active, _active_source
    new = check_settings(values or {})
    old = dict(_active)
    _active, _active_source = new, source or ("the defaults" if not values else "settings given")
    return old


@contextlib.contextmanager
def settings_in_use(values: Optional[Mapping[str, object]], source: str = "") -> Iterator[None]:
    """Use ``values`` inside the block (None: leave the settings as they are)."""
    global _active, _active_source
    if values is None:
        yield
        return
    old, old_source = dict(_active), _active_source
    use_settings(values, source)
    try:
        yield
    finally:
        _active, _active_source = old, old_source


def setting(name: str) -> float:
    return _active[name]


def active_settings() -> Dict[str, float]:
    return dict(_active)


def settings_results() -> List["Result"]:
    """A WARN for every setting outside its recommended range, put on every report (D-334)."""
    out = []
    for s in SETTINGS:
        value = _active[s.name]
        if s.low <= value <= s.high:
            continue
        looser = value > s.high if s.stricter == "lower" else value < s.low
        out.append(Result("Cirkitt settings", "setting out of range", WARN,
                          f"{s.name} = {value:g} {s.unit}, outside the recommended {s.low:g} to {s.high:g} "
                          f"{s.unit} (default {s.default:g}, set in {_active_source}): "
                          f"{'less' if looser else 'more'} strict than the range."))
    return out


def heat_verdict(amps: float, low: float, high: float) -> str:
    """Wire heat: OK up to the warn share of the lower rating, WARN up to the fail share of the higher
    rating, FAIL above (defaults: the 60 degC and 75 degC ratings themselves)."""
    if amps <= low * setting("wire_heat_warn_share"):
        return OK
    if amps <= high * setting("wire_heat_fail_share"):
        return WARN
    return FAIL


def heat_limit(awg: int, verdict: str) -> str:
    """The limit a WARN or FAIL crossed, in words: 'the 60 degC rating', or '80% of the 60 degC rating'."""
    if verdict == WARN:
        share, words = setting("wire_heat_warn_share"), cw.lower_rating(awg)
    else:
        share, words = setting("wire_heat_fail_share"), cw.higher_rating(awg)
    return words if share == 1.0 else f"{share * 100:g}% of {words}"


@dataclass
class Result:
    subject: str              # "P9 EX-CSB1 -> Main track (oval) (track A)" or a device title
    check: str                # "wire current", "voltage drop", ...
    verdict: str
    text: str
    missing: List[str] = field(default_factory=list)   # facts to record, for CANNOT CHECK


@dataclass
class Report:
    source: str
    results: List[Result]
    settings: Dict[str, float] = field(default_factory=lambda: dict(DEFAULTS))   # the settings it was run with
    settings_source: str = "the defaults"

    def count(self, verdict: str) -> int:
        return sum(1 for r in self.results if r.verdict == verdict)

    def facts_to_record(self) -> List[str]:
        """Every missing fact once, in the order first met."""
        seen: Dict[str, None] = {}
        for r in self.results:
            for fact in r.missing:
                seen.setdefault(fact, None)
        return list(seen)


# -- the electrical picture -------------------------------------------------------------------

def _is_supply(device: ls.Device) -> bool:
    """A device that makes its own output voltage (its input current is not modelled)."""
    return device.elec.supply_v is not None or device.elec.supply_a is not None


def _incoming_power(system: ls.System, ident: str) -> List[ls.Link]:
    return [l for l in system.links if l.dst == ident and l.kind == "power" and l.elec.net != "ac"]


def _outgoing_power(system: ls.System, ident: str) -> List[ls.Link]:
    return [l for l in system.links if l.src == ident and l.kind == "power" and l.elec.net != "ac"]


def link_current(system: ls.System, link: ls.Link, _seen: Optional[Set[int]] = None
                 ) -> Tuple[Optional[float], List[str]]:
    """The running current through a power link: recorded, or the sum of the loads it feeds.
    Returns (amps, []) or (None, facts that are missing)."""
    if link.elec.current_a is not None:
        return link.elec.current_a, []
    if link.kind != "power" or link.elec.net == "ac":
        return None, [f"{describe(system, link)}: running current (current_a)"]
    seen = set() if _seen is None else _seen
    if id(link) in seen:
        return None, [f"{describe(system, link)}: running current (the power links form a loop)"]
    seen.add(id(link))
    dst = system.devices[link.dst]
    if link.elec.net == "dcc" and dst.kind != "track":
        # A feeder (through a detector's sense loop, say) carries its block's share of the track
        # current; the detector draws nothing from it.
        return None, [f"{describe(system, link)}: running current through this feeder (current_a)"]
    if dst.kind == "track":
        # A track's feeders carry parts of the same current, so they are not added up.
        if dst.elec.draw_a is not None:
            return dst.elec.draw_a, []
        return None, [f"{dst.title}: worst-case draw of the trains on it (draw_a), or current_a on the link"]
    if _is_supply(dst):
        # A supply fed by DC (a buck converter, say) draws on its input what its loads need at its own
        # voltage, divided by its efficiency. That is not worked out here, so it is never counted as 0 A.
        return None, [f"{describe(system, link)}: current into {dst.title}, a supply "
                      "(current_a on this link; its input current is not worked out from its loads)"]
    total, missing = 0.0, []
    if dst.elec.draw_a is not None:
        total += dst.elec.draw_a
    elif not _outgoing_power(system, dst.id) or dst.kind != "power":
        # A power device that only passes current on (an e-stop, a fuse block) draws nothing itself.
        missing.append(f"{dst.title}: its own worst-case draw (draw_a)")
    for out in _outgoing_power(system, dst.id):
        amps, lack = link_current(system, out, seen)
        if amps is None:
            missing += lack
        else:
            total += amps
    return (None, missing) if missing else (total, [])


def supply_volts(system: ls.System, link: ls.Link, _depth: int = 0) -> Optional[float]:
    """The link's voltage: recorded on the link, or the nearest supply upstream."""
    if link.elec.volts is not None:
        return link.elec.volts
    src = system.devices[link.src]
    if src.elec.supply_v is not None:
        return src.elec.supply_v
    if _depth > len(system.links):
        return None
    for up in _incoming_power(system, src.id):
        volts = supply_volts(system, up, _depth + 1)
        if volts is not None:
            return volts
    return None


def upstream_supplies(system: ls.System, ident: str) -> List[ls.Device]:
    """The supplies feeding a device: the first device upstream that is a supply, or that has no
    DC feed of its own (a supply whose rating is not recorded yet)."""
    found: List[ls.Device] = []
    stack, seen = [ident], set()
    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        device = system.devices[current]
        incoming = _incoming_power(system, current)
        if current != ident and (_is_supply(device) or not incoming):
            found.append(device)
            continue
        stack += [l.src for l in incoming]
    return found


# -- wording ----------------------------------------------------------------------------------

def _numbers(system: ls.System) -> Dict[int, str]:
    numbers: Dict[int, str] = {}
    for mode in ls.LINK_KINDS:
        for number, link in ls.wire_numbers(system, mode):
            numbers[id(link)] = number
    return numbers


def describe(system: ls.System, link: ls.Link) -> str:
    number = _numbers(system).get(id(link), "")
    text = f"{system.devices[link.src].title} -> {system.devices[link.dst].title} ({link.name})"
    if link.status == ls.PLACEHOLDER:
        text += " [placeholder]"
    return f"{number} {text}".strip()


def _amps(a: float) -> str:
    return f"{a * 1000:.1f} mA" if a < 1 else f"{a:.2f} A"


def _need(system: ls.System, link: ls.Link, names: Sequence[str]) -> List[str]:
    return [f"{describe(system, link)}: {name}" for name in names]


def circuit_bundle(link: ls.Link) -> Optional[int]:
    """Wires with load current run together on a link, its own out-and-back pair included: the bundle
    recorded on it (cirkitt_wire.factor treats 2 or fewer as the pair alone)."""
    return link.elec.bundle


def _derated(awg: int, bundle: Optional[int]) -> str:
    text = cw.bundle_text(awg, bundle)
    return f", {text}" if text else ""


def _untagged(link: ls.Link) -> bool:
    return link.kind == "power" and not link.elec.net


NO_NET_TEXT = ("A power link with no net: DC and DCC are checked differently, so its own checks and the DCC "
               "paths through it are not done.")


def _net_fact(system: ls.System, up: ls.Link) -> List[str]:
    return _need(system, up, ["net (dc or dcc): a power link into this DCC chain, so the chain is not traced past it"])


def trip_facts(system: ls.System, link: ls.Link) -> List[str]:
    """What to record so a DCC link's trip is known for certain: the net of every untagged power link
    into any node of its chains (its current and trip are unknown, so a trip found elsewhere does not
    cover it), and the booster output link at the root of each chain that has no trip_a, never the link
    under test (a trip copied onto a feeder would hide the other booster's). Empty when nothing is missing."""
    chains, _, untagged = _dcc_walk(system, link)
    facts: List[str] = []
    for up in untagged:
        for fact in _net_fact(system, up):
            if fact not in facts:
                facts.append(fact)
    if dcc_trip(system, link) is not None:
        return facts
    if not chains:
        return facts + _need(system, link, ["the booster output's trip current (trip_a)"])
    for chain in chains:
        if all(l.elec.trip_a is None for l in chain):
            root = chain[0]
            untagged = [u for u in _incoming_power(system, root.src) if _untagged(u)]
            if untagged:
                # The chain stops at a link with no net, not at a booster output: ask for that net first.
                need = [f for u in untagged for f in _net_fact(system, u)]
            else:
                need = _need(system, root, ["the booster output's trip current (trip_a)"])
            for fact in need:
                if fact not in facts:
                    facts.append(fact)
    return facts


# -- checks -----------------------------------------------------------------------------------

def check_net(system: ls.System, link: ls.Link) -> Optional[Result]:
    """A power link with no net recorded cannot be checked: DC and DCC links get different checks, and a
    DCC feeder's whole path is traced only through links recorded as DCC."""
    if not _untagged(link):
        return None
    return Result(describe(system, link), "net", CANNOT, NO_NET_TEXT, _need(system, link, ["net (dc or dcc)"]))


def check_wire_current(system: ls.System, link: ls.Link) -> Optional[Result]:
    if link.kind != "power" and link.elec.awg is None:
        return None
    subject = describe(system, link)
    if _untagged(link):
        need = _need(system, link, ["net (dc or dcc)"] + (["wire gauge (awg)"] if link.elec.awg is None else []))
        amps, lack = link_current(system, link)      # asks for current_a only when the loads do not give it
        need += [fact for fact in lack if fact not in need]
        return Result(subject, "wire current", CANNOT, NO_NET_TEXT, need)
    amps, missing = link_current(system, link)
    if link.elec.awg is None:
        missing = _need(system, link, ["wire gauge (awg)"]) + missing
    if missing:
        return Result(subject, "wire current", CANNOT, "Needs the gauge and the current.", missing)
    awg, bundle = link.elec.awg, circuit_bundle(link)
    low, high = cw.ampacity(awg, bundle)
    where = f"{_amps(amps)} on {awg} AWG, {cw.rating_text(awg, low, high)}" + _derated(awg, bundle)
    verdict = heat_verdict(amps, low, high)
    if verdict == OK:
        return Result(subject, "wire current", OK, where)
    return Result(subject, "wire current", verdict, where + f": above {heat_limit(awg, verdict)}. Use a heavier gauge.")


def _loop_ohm(link: ls.Link) -> float:
    return cw.ohm_per_m(link.elec.awg) * link.elec.length_m * 2


def _dcc_incoming(system: ls.System, link: ls.Link) -> List[ls.Link]:
    return [l for l in _incoming_power(system, link.src) if l.elec.net == "dcc"]


def _dcc_nodes(system: ls.System, link: ls.Link) -> List[str]:
    """Every node a DCC link's current flows through or from: its far end, and every device up its DCC
    links (a loop is cut where it closes)."""
    nodes: List[str] = []
    stack = [link.dst, link.src]
    while stack:
        node = stack.pop()
        if node in nodes:
            continue
        nodes.append(node)
        stack += [l.src for l in _incoming_power(system, node) if l.elec.net == "dcc"]
    return nodes


def _booster_outputs(system: ls.System, node: str) -> List[Tuple[str, str]]:
    """The booster outputs that feed ``node`` through DCC links: one per output (source device and output
    name), not per link, so two feeders from one output into a bus or a ring count once."""
    found: List[Tuple[str, str]] = []
    stack, seen = [node], set()
    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        for up in _incoming_power(system, current):
            if up.elec.net != "dcc":
                continue
            if not [l for l in _incoming_power(system, up.src) if l.elec.net == "dcc"]:
                key = (up.src, up.name)
                if key not in found:
                    found.append(key)
            else:
                stack.append(up.src)
    return found


def _is_power_source(device: ls.Device) -> bool:
    return device.kind == "power" or _is_supply(device)


def dcc_faults(system: ls.System, link: ls.Link) -> List[str]:
    """Wiring faults on a DCC link, checked at every node its current flows through or from (its own far
    end included): two or more booster outputs feeding one node, and a power link tagged with another
    net into a power-source node that DCC links feed (mixed nets). Each is a sentence naming the links."""
    faults: List[str] = []
    for node in _dcc_nodes(system, link):
        title = system.devices[node].title
        outputs = _booster_outputs(system, node)
        # Report where the outputs meet: a node whose own DCC feeds come from different outputs.
        feeds = []
        for up in _incoming_power(system, node):
            if up.elec.net == "dcc":
                root = not [l for l in _incoming_power(system, up.src) if l.elec.net == "dcc"]
                feeds.append(frozenset([(up.src, up.name)]) if root else frozenset(_booster_outputs(system, up.src)))
        if len(outputs) > 1 and len(set(feeds)) > 1:
            text = (f"{title} is fed by more than one booster output: "
                    + "; ".join(f"{system.devices[src].title} {name}" for src, name in outputs))
            if text not in faults:
                faults.append(text)
        fed_by_dcc = any(l.elec.net == "dcc" for l in _incoming_power(system, node))
        if fed_by_dcc and _is_power_source(system.devices[node]):
            for up in _incoming_power(system, node):
                if up.elec.net and up.elec.net != "dcc":
                    text = (f"{describe(system, up)} ({up.elec.net}) feeds {title}, which DCC links also feed: "
                            "track power and another net are joined")
                    if text not in faults:
                        faults.append(text)
    return faults


def dcc_notes(system: ls.System, link: ls.Link) -> List[str]:
    """Facts to record before a DCC link can be graded: a device that is not a power source (a block
    detector, say) with both a DCC feed and another net into it is one node here, so its supply terminal
    must be modelled as its own node before the joined nets can be told apart."""
    notes: List[str] = []
    for node in _dcc_nodes(system, link):
        device = system.devices[node]
        if _is_power_source(device):
            continue
        ins = _incoming_power(system, node)
        if any(l.elec.net == "dcc" for l in ins):
            for up in ins:
                if up.elec.net and up.elec.net not in ("dcc", "ac"):
                    note = (f"{describe(system, up)}: {device.title} has a DCC feed and a {up.elec.net} supply on "
                            "one node; model its supply terminal as its own node")
                    if note not in notes:
                        notes.append(note)
    return notes


def dcc_fault_result(system: ls.System, link: ls.Link, subject: str, check: str) -> Optional[Result]:
    """FAIL for a wiring fault on the DCC feed; CANNOT CHECK while a node must be split first; else None."""
    faults = dcc_faults(system, link)
    if faults:
        return Result(subject, check, FAIL, "Wiring fault: " + ". ".join(faults) + ".")
    notes = dcc_notes(system, link)
    if notes:
        return Result(subject, check, CANNOT, "A device on this DCC feed joins it to another net on one node.", notes)
    return None


def _fault_result(system: ls.System, link: ls.Link, check: str) -> Optional[Result]:
    return dcc_fault_result(system, link, describe(system, link), check)


def _dcc_walk(system: ls.System, link: ls.Link) -> Tuple[List[List[ls.Link]], bool, List[ls.Link]]:
    """(chains from a booster output to ``link``, whether a loop cut some path short, the power links
    with no net that feed into any chain). A booster output is a DCC link with no DCC link into its source.
    A path cut where a loop closes does not start at a booster, so it is not a chain."""
    chains: List[List[ls.Link]] = []
    untagged: List[ls.Link] = []
    looped = False

    def walk(current: ls.Link, below: List[ls.Link], seen: Set[int]) -> None:
        nonlocal looped
        path = [current] + below
        for up in _incoming_power(system, current.src):
            if _untagged(up) and all(up is not u for u in untagged):
                untagged.append(up)
        incoming = _dcc_incoming(system, current)
        ups = [u for u in incoming if id(u) not in seen]
        if len(ups) < len(incoming):
            looped = True
        if not incoming:
            chains.append(path)
        for up in ups:
            walk(up, path, seen | {id(up)})

    walk(link, [], {id(link)})
    return chains, looped, untagged


def dcc_chains(system: ls.System, link: ls.Link) -> List[List[ls.Link]]:
    """Every chain of DCC power links from a booster output down to ``link``, booster end first. A feeder
    hung off a bus is judged over the whole path a short current takes, not on its own wire
    (docs/cirkitt-designer.md)."""
    return _dcc_walk(system, link)[0]


def dcc_trip(system: ls.System, link: ls.Link) -> Optional[float]:
    """The booster trip current that protects a DCC link: its own trip_a, else the nearest one recorded
    up each feeder chain (the booster output's), the highest when chains disagree (the worst case).
    None when any chain has no trip recorded, or there is no chain: then it cannot be checked."""
    if link.elec.trip_a is not None:
        return link.elec.trip_a
    found = []
    for chain in dcc_chains(system, link):
        trips = [l.elec.trip_a for l in reversed(chain) if l.elec.trip_a is not None]
        if not trips:
            return None
        found.append(trips[0])
    return max(found) if found else None


def _dcc_path(system: ls.System, link: ls.Link) -> Tuple[Optional[float], List[ls.Link], List[str]]:
    """The worst-case (highest) loop resistance from the booster output to the far end of ``link``,
    the chain it runs through, and the facts missing on any link of any chain (gauge, length, a net on
    a power link feeding the chain, or a loop with no booster output)."""
    chains, looped, untagged = _dcc_walk(system, link)
    missing: List[str] = []
    for up in untagged:
        missing += _net_fact(system, up)
    if not chains:
        missing += _need(system, link, ["a booster output up its DCC links (they form a loop)"])
    elif looped:
        missing += _need(system, link, ["its DCC links form a loop: record which link the booster feeds"])
    worst, worst_chain = None, [link]
    for chain in chains:
        for l in chain:
            lack = [name for name, value in (("wire gauge (awg)", l.elec.awg),
                                             ("one-way length (length_m)", l.elec.length_m)) if value is None]
            for fact in _need(system, l, lack):
                if fact not in missing:
                    missing.append(fact)
        if any(l.elec.awg is None or l.elec.length_m is None for l in chain):
            continue
        ohm = sum(_loop_ohm(l) for l in chain)
        if worst is None or ohm > worst:
            worst, worst_chain = ohm, chain
    return (None, worst_chain, missing) if missing else (worst, worst_chain, [])


def _path_text(system: ls.System, chain: List[ls.Link], awg_text: str) -> str:
    if len(chain) == 1:
        return awg_text
    metres = sum(l.elec.length_m for l in chain)
    worst = max(chain, key=_loop_ohm)
    return (f"the {len(chain)} links from the booster output, {cw.metres_text(metres)} one way; the most "
            f"resistance is in {describe(system, worst)}, {cw.metres_text(worst.elec.length_m)} of {worst.elec.awg} AWG")


def check_voltage_drop(system: ls.System, link: ls.Link) -> Optional[Result]:
    if link.kind != "power":
        return None
    subject = describe(system, link)
    if _untagged(link):
        lack = [name for name, value in (("wire gauge (awg)", link.elec.awg),
                                         ("one-way length (length_m)", link.elec.length_m)) if value is None]
        return Result(subject, "voltage drop", CANNOT, NO_NET_TEXT, _need(system, link, ["net (dc or dcc)"] + lack))
    e = link.elec
    missing = _need(system, link, [name for name, value in (("wire gauge (awg)", e.awg),
                                                            ("one-way length (length_m)", e.length_m))
                                   if value is None])
    volts = supply_volts(system, link)
    if volts is None:
        missing += _need(system, link, ["voltage (volts on the link, or supply_v on its supply)"])
    if e.net == "dcc":
        fault = _fault_result(system, link, "voltage drop at trip current")
        if fault:
            return fault
        trip = dcc_trip(system, link)
        missing += [fact for fact in trip_facts(system, link) if fact not in missing]
        ohm, chain, lack = _dcc_path(system, link)
        missing += [fact for fact in lack if fact not in missing]
        if missing:
            return Result(subject, "voltage drop at trip current", CANNOT,
                          "Needs gauge, length, voltage and trip current, on every link from the booster.", missing)
        drop = trip * ohm
        text = (f"{drop:.2f} V lost out and back at {_amps(trip)} over "
                + _path_text(system, chain, f"{cw.metres_text(e.length_m)} of {e.awg} AWG"))
        verdict = OK if drop <= setting('dcc_drop_warn_v') else WARN if drop <= setting('dcc_drop_fail_v') else FAIL
        if verdict != OK:
            text += f" (limit {setting('dcc_drop_warn_v')} V, fail above {setting('dcc_drop_fail_v')} V). Shorter run or heavier gauge."
        return Result(subject, "voltage drop at trip current", verdict, text)
    amps, lack = link_current(system, link)
    missing += lack
    if missing:
        return Result(subject, "voltage drop", CANNOT, "Needs gauge, length, voltage and current.", missing)
    drop = amps * _loop_ohm(link)
    pct = drop / volts * 100
    text = (f"{drop:.3f} V ({pct:.1f}% of {volts:g} V) lost out and back at {_amps(amps)} over "
            f"{cw.metres_text(e.length_m)} of {e.awg} AWG")
    verdict = OK if pct <= setting('dc_drop_warn_pct') else WARN if pct <= setting('dc_drop_fail_pct') else FAIL
    if verdict != OK:
        text += f" (limit {setting('dc_drop_warn_pct'):g}%, fail above {setting('dc_drop_fail_pct'):g}%). Shorter run or heavier gauge."
    return Result(subject, "voltage drop", verdict, text)


def check_short(system: ls.System, link: ls.Link) -> Optional[Result]:
    """Predicted 'quarter test': a short at the far end of this wire must draw well over the trip
    current. Wire resistance only: rail, joiners, contacts and the supply's sag make the real short
    current lower, which is why the margin is two times."""
    if link.kind != "power" or link.elec.net != "dcc":
        return None
    subject = describe(system, link)
    fault = _fault_result(system, link, "short at the far end")
    if fault:
        return fault
    volts = supply_volts(system, link)
    trip = dcc_trip(system, link)
    ohm, chain, missing = _dcc_path(system, link)
    missing += [fact for fact in trip_facts(system, link) if fact not in missing]
    if volts is None:
        missing += _need(system, link, ["peak track voltage (volts, or supply_v on its supply)"])
    if missing:
        return Result(subject, "short at the far end", CANNOT,
                      "Needs gauge, length, voltage and trip current, on every link from the booster.", missing)
    amps = volts / ohm
    through = "the wire alone" if len(chain) == 1 else _path_text(system, chain, "")
    text = (f"a short at the far end would draw about {_amps(amps)} through {through}, "
            f"against a {_amps(trip)} trip (wiring only: rail and joiners not included)")
    if amps >= setting('short_margin') * trip:
        return Result(subject, "short at the far end", OK, text)
    if amps >= trip:
        return Result(subject, "short at the far end", WARN,
                      text + f": under {setting('short_margin'):g} x the trip current. Do the quarter test there.")
    return Result(subject, "short at the far end", FAIL, text + ": a short there may never trip the booster.")


def nec_ceiling_text(amps: float, awg: int, what: str) -> str:
    """The FAIL text when ``amps`` (a fuse, or a booster trip) is above NEC 240.4(D)'s ceiling for this
    gauge, else ''. The same wording for the fuse, the trip, per wire and per routing run."""
    ceiling = cw.NEC_FUSE_MAX.get(awg)
    if ceiling is None or amps <= ceiling:
        return ""
    return (f"{what} {_amps(amps)}, above the {_amps(ceiling)} that NEC 240.4(D) allows on {awg} AWG: it will not "
            "protect this wire (NEC is a US reference; the CEC governs in BC).")


def check_trip_vs_wire(system: ls.System, link: ls.Link) -> Optional[Result]:
    """On track power the booster trip is the only overcurrent protection, so each DCC wire must be
    rated for the trip current, as a fuse must be below the rating of the wire it protects
    (docs/cirkitt-designer.md). WARN above the gauge's lower rating, FAIL above its higher rating."""
    if link.kind != "power" or link.elec.net != "dcc":
        return None
    subject = describe(system, link)
    fault = _fault_result(system, link, "wire at trip current")
    if fault:
        return fault
    trip = dcc_trip(system, link)
    missing = _need(system, link, ["wire gauge (awg)"] if link.elec.awg is None else []) + trip_facts(system, link)
    if missing:
        return Result(subject, "wire at trip current", CANNOT, "Needs the gauge and the trip current.", missing)
    awg, bundle = link.elec.awg, circuit_bundle(link)
    over = nec_ceiling_text(trip, awg, "the booster trips at")
    if over:
        return Result(subject, "wire at trip current", FAIL, over)
    low, high = cw.ampacity(awg, bundle)
    text = (f"the booster trips at {_amps(trip)}, the only overcurrent protection on track power; "
            f"{awg} AWG is {cw.rating_text(awg, low, high)}" + _derated(awg, bundle))
    verdict = heat_verdict(trip, low, high)
    if verdict == OK:
        return Result(subject, "wire at trip current", OK, text)
    if verdict == WARN:
        return Result(subject, "wire at trip current", WARN,
                      text + f": an overload under the trip runs it above {heat_limit(awg, WARN)}. Use a heavier gauge.")
    return Result(subject, "wire at trip current", FAIL,
                  text + f": an overload under the trip, above {heat_limit(awg, FAIL)}, can overheat it without "
                  "tripping. Use a heavier gauge.")


def check_fuse(system: ls.System, link: ls.Link) -> Optional[Result]:
    e = link.elec
    if e.fuse_a is None:
        return None
    subject = describe(system, link)
    if _untagged(link):
        return Result(subject, "fuse", CANNOT, NO_NET_TEXT, _need(system, link, ["net (dc or dcc)"]))
    if e.awg is None:
        return Result(subject, "fuse", CANNOT, f"{_amps(e.fuse_a)} fuse: needs the wire gauge.",
                      _need(system, link, ["wire gauge (awg)"]))
    over = nec_ceiling_text(e.fuse_a, e.awg, "the fuse is")
    if over:
        return Result(subject, "fuse", FAIL, over)
    bundle = circuit_bundle(link)
    low, _ = cw.ampacity(e.awg, bundle)
    if e.fuse_a > low:
        how = cw.bundle_text(e.awg, bundle)
        unverified = cw.RATING_BASIS[e.awg] == cw.UNVERIFIED and "UNVERIFIED" not in how
        note = (f", {how}" if how else "") + (", source UNVERIFIED" if unverified else "")
        return Result(subject, "fuse", FAIL, f"{_amps(e.fuse_a)} fuse is above the {e.awg} AWG rating "
                      f"({low:.2f} A{note}): it will not protect this wire.")
    amps, missing = link_current(system, link)
    if amps is None:
        return Result(subject, "fuse", CANNOT, f"{_amps(e.fuse_a)} fuse protects the wire; needs the load to "
                      "check it will not blow in normal running.", missing)
    if e.fuse_a < amps:
        return Result(subject, "fuse", FAIL, f"{_amps(e.fuse_a)} fuse is below the load ({_amps(amps)}): "
                      "it will blow in normal running.")
    return Result(subject, "fuse", OK, f"{_amps(e.fuse_a)} fuse: above the load ({_amps(amps)}), within "
                  f"the wire's rating ({low:.2f} A).")


def check_led(system: ls.System, link: ls.Link) -> Optional[Result]:
    e = link.elec
    if e.resistor_ohm is None:
        return None
    subject = describe(system, link)
    if e.volts is None:
        return Result(subject, "resistor and LED", CANNOT, f"{e.resistor_ohm:g} ohm: needs the driving voltage.",
                      _need(system, link, ["driving voltage (volts)"]))
    if e.led_vf is not None:
        low_vf, high_vf, assumed = e.led_vf, e.led_vf, False
    else:
        (low_vf, high_vf), assumed = (setting('led_vf_min_v'), setting('led_vf_max_v')), True
    worst = max(0.0, (e.volts - low_vf) / e.resistor_ohm)
    least = max(0.0, (e.volts - high_vf) / e.resistor_ohm)
    shown = (f"{_amps(least)} to {_amps(worst)} (LED Vf not recorded: assumed {low_vf:g} to {high_vf:g} V)"
             if assumed else _amps(worst))
    text = f"{e.volts:g} V through {e.resistor_ohm:g} ohm: {shown}"
    problems, warnings, missing = [], [], []
    if e.pin_limit_a is not None:
        if worst > e.pin_limit_a:
            problems.append(f"above the pin's {_amps(e.pin_limit_a)} limit")
        else:
            text += f"; within the pin's {_amps(e.pin_limit_a)} limit"
    else:
        missing += _need(system, link, ["the driving pin's current limit (pin_limit_a)"])
    if e.led_if_a is not None:
        if worst > e.led_if_a:
            problems.append(f"above the LED's {_amps(e.led_if_a)} rating")
    watts = worst ** 2 * e.resistor_ohm
    if e.resistor_w is not None:
        if watts > e.resistor_w * setting('resistor_derate'):
            warnings.append(f"the resistor dissipates {watts * 1000:.0f} mW, over "
                            f"{setting('resistor_derate') * 100:g}% of its {e.resistor_w:g} W rating")
        else:
            text += f"; resistor {watts * 1000:.0f} mW of {e.resistor_w:g} W"
    else:
        text += f"; resistor dissipates {watts * 1000:.0f} mW (rating not recorded)"
    if assumed:
        missing += _need(system, link, ["the LED's forward voltage (led_vf) or part number"])
    if problems:
        return Result(subject, "resistor and LED", FAIL, text + ": " + "; ".join(problems) + ".", missing)
    if warnings:
        return Result(subject, "resistor and LED", WARN, text + ": " + "; ".join(warnings) + ".", missing)
    if e.pin_limit_a is None:
        return Result(subject, "resistor and LED", CANNOT, text + ".", missing)
    return Result(subject, "resistor and LED", OK, text + ".", missing)


def check_supply(system: ls.System, device: ls.Device) -> Optional[Result]:
    if device.kind != "power" or not _outgoing_power(system, device.id):
        return None
    if _incoming_power(system, device.id) and not _is_supply(device):
        return None    # fed by DC and no supply facts: it passes current on (an e-stop), it is not a supply
    subject = device.title + (" [placeholder]" if device.status == ls.PLACEHOLDER else "")
    missing = [] if device.elec.supply_a is not None else [f"{device.title}: current rating (supply_a)"]
    total = 0.0
    for out in _outgoing_power(system, device.id):
        amps, lack = link_current(system, out)
        if amps is None:
            missing += lack
        else:
            total += amps
    if missing:
        return Result(subject, "supply load", CANNOT, "Needs the supply's rating and every load it feeds.", missing)
    share = total / device.elec.supply_a
    text = f"{_amps(total)} of {_amps(device.elec.supply_a)} ({share * 100:.0f}%)"
    if share <= setting('psu_warn_share'):
        return Result(subject, "supply load", OK, text)
    if share <= 1.0:
        return Result(subject, "supply load", WARN, text + f": above {setting('psu_warn_share') * 100:.0f}% for continuous use.")
    return Result(subject, "supply load", FAIL, text + ": over the supply's rating.")


def check_trip_vs_supply(system: ls.System, link: ls.Link) -> Optional[Result]:
    """A supply weaker than the booster's trip current sags before the booster sees a short, so the
    short is never detected (DCC-EX guidance: lower the trip to about 90% of the supply)."""
    if link.elec.trip_a is None:
        return None
    subject = describe(system, link)
    supplies = upstream_supplies(system, link.src)
    if not supplies:
        return Result(subject, "supply vs trip current", CANNOT, "No supply found upstream of this output.",
                      [f"{system.devices[link.src].title}: the power link from its supply"])
    for supply in supplies:
        if supply.elec.supply_a is None:
            return Result(subject, "supply vs trip current", CANNOT,
                          f"{_amps(link.elec.trip_a)} trip: needs the rating of {supply.title}.",
                          [f"{supply.title}: current rating (supply_a)"])
        if supply.elec.supply_a < link.elec.trip_a:
            return Result(subject, "supply vs trip current", WARN,
                          f"{supply.title} is rated {_amps(supply.elec.supply_a)}, under the {_amps(link.elec.trip_a)} "
                          f"trip: a short may sag the supply instead of tripping. Lower the trip to about "
                          f"{_amps(0.9 * supply.elec.supply_a)} (90% of the supply) or fit a bigger supply.")
    return Result(subject, "supply vs trip current", OK,
                  f"{_amps(link.elec.trip_a)} trip is within the supply's rating.")


def run_checks(system: ls.System, source: str = "", settings: Optional[Mapping[str, object]] = None) -> Report:
    """Every check over ``system``. ``settings`` (name: value) are used for this run only; without them
    the settings in use (use_settings, or the defaults) apply. A setting outside its recommended range
    is flagged first on the report."""
    with settings_in_use(settings):
        return _run_checks(system, source)


def _run_checks(system: ls.System, source: str) -> Report:
    results: List[Result] = settings_results()
    for link in system.links:
        if link.kind == "power" and link.elec.net == "ac":
            results.append(Result(describe(system, link), "mains", SKIP,
                                  "Mains wiring follows the electrical code; it is outside these checks."))
            continue
        for check in (check_net, check_wire_current, check_voltage_drop, check_short, check_trip_vs_wire,
                      check_fuse, check_led, check_trip_vs_supply):
            result = check(system, link)
            if result is not None:
                results.append(result)
    for device in system.devices.values():
        result = check_supply(system, device)
        if result is not None:
            results.append(result)
    return Report(source, results, active_settings(), _active_source)


# -- output -----------------------------------------------------------------------------------

def settings_line(report: Report) -> str:
    changed = [f"{s.name} = {report.settings[s.name]:g} (default {s.default:g})" for s in SETTINGS
               if report.settings[s.name] != s.default]
    if not changed:
        return "Thresholds: the default settings (docs/cirkitt-designer.md 9.5, adjustable per D-334)."
    return f"Thresholds: settings from {report.settings_source}, changed: " + "; ".join(changed) + "."


def render_text(report: Report) -> str:
    lines = [f"Cirkitt Designer: gauge and load checks for {report.source}",
             settings_line(report),
             "Advice only. Nothing here was measured on the layout.",
             " · ".join(f"{v} {report.count(v)}" for v in VERDICTS), ""]
    for verdict in (FAIL, WARN, OK, SKIP):
        chosen = [r for r in report.results if r.verdict == verdict]
        if chosen:
            lines.append(f"== {verdict} ({len(chosen)})")
            for r in chosen:
                lines += [f"  {r.subject}", f"      {r.check}: {r.text}"]
            lines.append("")
    # CANNOT CHECK: one entry per wire or device, with every fact it still needs.
    grouped: Dict[str, Tuple[List[str], Dict[str, None]]] = {}
    for r in report.results:
        if r.verdict == CANNOT:
            checks, facts = grouped.setdefault(r.subject, ([], {}))
            checks.append(r.check)
            for fact in r.missing:
                facts.setdefault(fact, None)
    if grouped:
        lines.append(f"== {CANNOT} ({report.count(CANNOT)} checks on {len(grouped)} wires and devices)")
        for subject, (checks, facts) in grouped.items():
            lines.append(f"  {subject}: {', '.join(checks)}")
            for fact in facts:
                own, _, rest = fact.partition(": ")
                lines.append(f"      needs {rest}" if own == subject else f"      needs {fact}")
        lines.append("")
    lines.append(f"{len(report.facts_to_record())} facts to record in the wiring file "
                 "(hardware/wiring/README.md lists the fields).")
    return "\n".join(lines).rstrip() + "\n"


def render_json(report: Report) -> str:
    return json.dumps({"source": report.source,
                       "settings": report.settings,
                       "counts": {v: report.count(v) for v in VERDICTS},
                       "results": [asdict(r) for r in report.results],
                       "facts_to_record": report.facts_to_record()}, indent=2) + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--system", default=str(ls.DEFAULT_SYSTEM), help="the wiring file to check")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    parser.add_argument("--settings", default=None,
                        help=f"a settings file, one [settings] table (default: {SETTINGS_FILE.name} beside the "
                        "wiring files, when it exists)")
    args = parser.parse_args(argv)
    path = args.settings or (str(SETTINGS_FILE) if SETTINGS_FILE.exists() else None)
    if path is not None:
        try:
            use_settings(load_settings(path), path)
        except SettingsError as exc:
            print(f"cirkitt_checks: {exc}", file=sys.stderr)
            return 2
    try:
        system = ls.load_system(args.system)
    except ls.SystemError_ as exc:
        print(f"cirkitt_checks: {exc}", file=sys.stderr)
        return 2
    try:
        source = str(ls.pathlib.Path(args.system).resolve().relative_to(ls.REPO))
    except ValueError:
        source = args.system
    report = run_checks(system, source)
    sys.stdout.write(render_json(report) if args.json else render_text(report))
    return 1 if report.count(FAIL) else 0


if __name__ == "__main__":
    sys.exit(main())
