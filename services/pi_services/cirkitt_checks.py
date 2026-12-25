"""cirKITT Designer, first step: gauge, load and voltage-drop checks over KITT's wiring file.

Reads hardware/wiring/kitt-system.toml (the one wiring model, see docs/cirkitt-designer.md) and
checks every link with power on it, plus every resistor-and-LED link:

- wire current against the gauge's two ratings (cirkitt_wire.RATING_BASIS says what they are), derated
  by cirkitt_wire.factor: a link's bundle counts every wire with load current run together, its own
  out-and-back pair included (2 or fewer: a pair alone, derated only on an UNVERIFIED row);
- voltage drop out and back (DC: percent of the supply; DCC: volts at the booster's trip current);
- predicted short-circuit current at the far end of a DCC wire against the booster's trip current,
  over the whole feeder path from the booster output (every DCC link in the chain, not one wire);
- a DCC wire's gauge against the booster's trip current: on track power the booster trip is the only
  overcurrent protection, so the wire must be rated for it (docs/cirkitt-designer.md);
- a power link with no net recorded: CANNOT CHECK, since DC and DCC are checked differently; one in a DCC
  link's group (below) makes that link's trip rows CANNOT CHECK too, naming it;
- wiring faults over a DCC link's group, FAIL on its trip, short and drop rows: the group is every node
  joined to the link by power links tagged dcc or with no net, link direction ignored; it passes a device
  with its own supply terminal (kind sensor, controller or output, not a power source) over DCC links
  only, and stops at a booster (DCC links out, none in, not a track section). Two or more booster outputs
  in the group FAIL every DCC link in it. A power link of another net (dc, ac or logic) into or out of
  any node of the group with a DCC link FAILs (that link also FAILs on its "net" row, and its drop is not
  graded against a supply above the DCC link); at a device with its own supply terminal, or out of a
  supply with supply_v that is not a track section, it reads CANNOT CHECK until that terminal is its own
  node. A booster output is told apart by its recorded output terminal (``output``, e.g. OUT_1) with its
  trip_a, never by the link name (free text): with no output recorded, each booster output link counts
  as its own output, and links with different trip_a are never one output;
- DCC link direction: a chain up from a DCC link that does not start at a booster, or a DCC link in its
  group (or into a booster at its edge) from a track section with no DCC in, into a device that is not a
  track section, is most likely recorded the wrong way round: the trip, short and drop rows read CANNOT
  CHECK, naming the link to re-record (a drop that already FAILs over the chains known stays FAIL, with
  the facts listed);
- booster identity: a device recorded dcc_source = true is a booster whatever its link directions, and
  every DCC link at it counts as one of its outputs; false, never a booster. Unset, a device that is not a
  track section with DCC links out and none in is a booster; with a DCC link in it may or may not be one,
  so the trip, short and drop rows of its DCC group read CANNOT CHECK, naming dcc_source on it. Recorded
  false with DCC links out and none in contradicts itself and reads the same. A chain up from any DCC
  link in the group that does not reach a booster is named on every link of the group. A DCC link
  between two boosters is an output of each (FAIL), and the other DCC links out of either read CANNOT
  CHECK until their output terminal is recorded. A link of another kind (logic, say) with net dcc, dc or
  ac at a track section or a device of the group that is not a booster reads CANNOT CHECK on the group,
  naming its kind, and so does one out of a booster at the group's edge onto a track section or a
  non-booster device; a booster's signal input (between boosters, or from the rails into a booster) is
  not affected. A booster with another DCC link, in or out, in a group fed by more than one output (unless the
  two links record different output terminals), or whose group has any fault or fact of its own to
  record (another net, an untagged link, an ambiguous device, an unknown direction, a logic link with a
  power net), or with an
  untagged power link in or out, makes its DCC links CANNOT CHECK too. A DCC wire whose known trip
  already exceeds its gauge stays FAIL, with the missing facts listed;
- fuses against the wire they protect and the load current they pass;
- resistor-and-LED current against the driving pin's limit, and the resistor's power;
- each supply's load against its rating, and the trip currents of every booster output on a supply, added
  together with its other loads, against that supply;
- a link from the Raspberry Pi straight to an EX-CSB1 or a Mega: CANNOT CHECK, no USB isolator is recorded
  in it (cirkitt_usb; D-327, D-451);
- a board's own linear regulator (an Arduino's 5 V, regulator_v on the device): its input voltage
  against the cited absolute maximum (FAIL), recommended range and dropout (WARN); heat (input volts -
  output volts) x load against its recorded safe dissipation, WARN only (R-08); its load against its
  current rating; each supply on its 5 V rail against a tolerance of regulator_v (FAIL); and supplies
  that back-feed each other on the rail, leaving a Raspberry Pi feed to cirkitt_erc's D-267 rule;

Every result is OK, WARN, FAIL, CANNOT CHECK (naming the facts that are missing) or NOT CHECKED
(outside these checks, such as mains wiring). A missing fact is never filled in with a guess. The
only assumption is stated where it is used: an LED whose forward voltage is not recorded is checked
over led_vf_min_v to led_vf_max_v (1.8 to 3.2 V by default, the range of common indicator LEDs), worst
case.

The thresholds are adjustable settings (D-334, see SETTINGS): the defaults are the values in
docs/cirkitt-designer.md 9.5, and each setting has a recommended range. A value looser than its range
is refused (D-578); a stricter value outside the range is used and flagged on every report. Code limits (NEC 240.4(D), the NEC adjustment factors, the wire table and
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
from dataclasses import asdict, dataclass, field, replace
from typing import Dict, Iterator, List, Mapping, Optional, Sequence, Set, Tuple

from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

FAIL, WARN, OK, CANNOT, SKIP = "FAIL", "WARN", "OK", "CANNOT CHECK", "NOT CHECKED"
VERDICTS = (FAIL, WARN, OK, CANNOT, SKIP)
# Shown for a row worked out from planned numbers (cirkitt_wirechecks): never a bare OK. PLANNED_OK is a verdict of
# its own, so nothing that asks for OK takes it for one; a planned FAIL or WARN keeps its verdict (Result.planned
# is set) and only its words change.
PLANNED_OK = "OK if built as planned"
AS_PLANNED = {OK: PLANNED_OK, WARN: "WARN as planned", FAIL: "FAIL as planned"}

# -- settings (D-334) ---------------------------------------------------------------------------
# The check thresholds are adjustable settings. Each has a default (docs/cirkitt-designer.md 9.5), a
# recommended range (approved, D-557) and hard limits. On the loose side the hard limit is the range
# end (D-578): a looser value is refused. A stricter value outside the range is used and flagged on
# every report (settings_results). A value outside its hard limits, a name that is not a setting, or a
# fixed code limit is refused with SettingsError. Nothing is clamped.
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
    hard_low: float      # refused outside these; on the loose side the hard limit is the range end
                         # (D-578), so only a stricter value can be set outside the range
    hard_high: float
    unit: str
    stricter: str        # "lower" or "higher": the end of the range that makes the check stricter;
                         # "none" for a value shown only, which no verdict uses
    why: str


SETTINGS: Tuple[Setting, ...] = (
    Setting("dc_drop_warn_pct", 3.0, 1.0, 5.0, 0.1, 5.0, "% of supply", "lower",
            "DC voltage drop, out and back, that gives a WARN."),
    Setting("dc_drop_fail_pct", 5.0, 2.0, 8.0, 0.1, 8.0, "% of supply", "lower",
            "DC voltage drop, out and back, that gives a FAIL."),
    Setting("dcc_drop_warn_v", 0.5, 0.25, 1.0, 0.05, 1.0, "V", "lower",
            "DCC drop at the booster's trip current that gives a WARN."),
    Setting("dcc_drop_fail_v", 1.0, 0.5, 2.0, 0.05, 2.0, "V", "lower",
            "DCC drop at the booster's trip current that gives a FAIL."),
    Setting("short_margin", 2.0, 2.0, 4.0, 2.0, 10.0, "x trip current", "higher",
            "Predicted short current at the far end must be at least this times the trip current."),
    Setting("psu_warn_share", 0.8, 0.5, 0.9, 0.1, 0.9, "of supply rating", "lower",
            "Continuous load on a supply above this share gives a WARN; over 1.0 is always a FAIL."),
    Setting("resistor_derate", 0.5, 0.25, 0.5, 0.05, 0.5, "of resistor rating", "lower",
            "A resistor dissipating more than this share of its rating gives a WARN."),
    Setting("led_vf_min_v", 1.8, 1.5, 2.0, 0.5, 2.0, "V", "lower",
            "Lowest LED forward voltage assumed when Vf is not recorded; sets the worst-case current."),
    Setting("led_vf_max_v", 3.2, 3.0, 3.6, 0.5, 30.0, "V", "none",
            "Highest LED forward voltage assumed when Vf is not recorded; shown only, no verdict uses it."),
    Setting("wire_heat_warn_share", 1.0, 0.5, 1.0, 0.1, 1.0, "of lower rating", "lower",
            "Wire current, or DCC trip current, above this share of the gauge's lower rating gives a WARN."),
    Setting("wire_heat_fail_share", 1.0, 0.5, 1.0, 0.1, 1.0, "of higher rating", "lower",
            "Wire current, or DCC trip current, above this share of the gauge's higher rating gives a FAIL."),
    # From #120. The 0.5 default is #120's; the range and hard limits are proposed here, UNVERIFIED (D-527),
    # for the owner's approval (D-334). Over 1.0 is a WARN too, never a FAIL (R-08).
    Setting("regulator_warn_share", 0.5, 0.25, 0.75, 0.05, 0.75, "of regulator rating", "lower",
            "A board's own linear regulator dissipating more than this share of its recorded safe "
            "dissipation (regulator_w) gives a WARN."),
    # The 7 to 12 V range is the Mega's recommended VIN (Arduino Mega 2560 datasheet 2.1, p.5,
    # hardware/parts/arduino-mega-2560.toml:54); the 15 V hard high is the LD1117S50's absolute maximum input
    # (ST LD1117 Table 1, part file :25); the 6 V hard low is UNVERIFIED (D-527). Advice text only.
    Setting("regulator_example_v", 9.0, 7.0, 12.0, 6.0, 15.0, "V", "none",
            "Lower input voltage worked out as an example in the regulator advice; shown only, no verdict uses it."),
    # New in the #257 review round (G1). UNVERIFIED (D-527) and not approved by the owner (D-334): 5% is the
    # USB 4.75 to 5.25 V band; 10%, the loose hard limit (D-578), is 5.5 V on a 5 V rail.
    Setting("rail_v_tolerance_pct", 5.0, 2.0, 10.0, 0.5, 10.0, "% of regulator_v", "lower",
            "A supply on a board's regulated rail (USB or the 5V pin) further than this from regulator_v gives a FAIL."),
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
    seen: Dict[str, str] = {}
    for name, value in values.items():
        key = str(name).lower()
        if key in seen:
            raise SettingsError(f"{name} and {seen[key]} are the same setting; give it once")
        seen[key] = str(name)
        if key in FIXED_LIMITS:
            raise SettingsError(f"{name} is a fixed code limit ({FIXED_LIMITS[key]}), not a setting")
        if key not in SETTING:
            raise SettingsError(f"{name} is not a cirKITT setting (settings: {', '.join(SETTING)})")
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise SettingsError(f"{name} must be a number, not {value!r}")
        try:
            value = float(value)
        except OverflowError:
            raise SettingsError(f"{name} is too large a number to use") from None
        if not math.isfinite(value):
            raise SettingsError(f"{name} must be a number, not {value!r}")
        s = SETTING[key]
        if not s.hard_low <= value <= s.hard_high:
            raise SettingsError(f"{name} = {value:g} {s.unit} is outside the limits it can take "
                                f"({s.hard_low:g} to {s.hard_high:g} {s.unit}); it was not used")
        out[key] = float(value)
    for warn, fail in ORDERED:
        if out[fail] < out[warn]:
            hint = (f"; set {warn} as well, to {out[fail]:g} or lower (a value left out is its default)"
                    if fail in seen and warn not in seen else
                    f"; set {fail} as well, to {out[warn]:g} or higher (a value left out is its default)"
                    if warn in seen and fail not in seen else "")
            raise SettingsError(f"{fail} = {out[fail]:g} is below {warn} = {out[warn]:g}; "
                                f"it must be the same or higher{hint}")
    return out


def display_path(path: "str | pathlib.Path") -> str:
    """A settings file as reports name it: relative to the repository, else its file name only (never
    an absolute local path)."""
    p = pathlib.Path(path)
    try:
        return p.resolve().relative_to(pathlib.Path(ls.REPO).resolve()).as_posix()
    except (ValueError, OSError):
        return p.name


def load_settings(path: "str | pathlib.Path") -> Dict[str, float]:
    """Read a settings file: one [settings] table of name = value. Anything else is refused. Every
    refusal names the file (display_path)."""
    name = display_path(path)
    try:
        data = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))     # a BOM is allowed
    except OSError as exc:            # strerror only: the exception text repeats the absolute path
        raise SettingsError(f"{name}: {exc.strerror or type(exc).__name__}") from exc
    except (ValueError, RecursionError) as exc:      # bad bytes, bad TOML, an integer too long to read
        raise SettingsError(f"{name}: {exc}") from exc
    other = sorted(set(data) - {"settings"})
    if other:
        raise SettingsError(f"{name}: only a [settings] table is read, not {', '.join(other)}")
    table = data.get("settings", {})
    if not isinstance(table, dict):
        raise SettingsError(f"{name}: settings must be a table")
    try:
        return check_settings(table)
    except SettingsError as exc:
        raise SettingsError(f"{name}: {exc}") from None


def settings_for_run(path: "str | pathlib.Path | None" = None) -> Tuple[Dict[str, float], str]:
    """The settings for one run and where they came from: the file ``path``, else SETTINGS_FILE when it
    exists, else the defaults ({}, "the defaults"). Raises SettingsError for a file that cannot be used.
    Nothing is applied: pass the values to run_checks(settings=...) or settings_in_use."""
    if path is not None and not str(path).strip():
        raise SettingsError("--settings was given an empty path")
    chosen = path or (SETTINGS_FILE if SETTINGS_FILE.exists() else None)
    if chosen is None:
        return {}, "the defaults"
    return load_settings(chosen), display_path(chosen)


def use_settings(values: Optional[Mapping[str, object]] = None, source: str = "") -> Dict[str, float]:
    """Use these settings from now on (None: the defaults); returns the settings in use before."""
    global _active, _active_source
    new = check_settings(values or {})
    old = dict(_active)
    _active, _active_source = new, source or ("the defaults" if not values else "settings given")
    return old


@contextlib.contextmanager
def settings_in_use(values: Optional[Mapping[str, object]], source: str = "") -> Iterator[None]:
    """Use ``values`` inside the block (None: leave the settings as they are). ``values`` are merged
    with the defaults, not with the settings in use."""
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


def active_source() -> str:
    return _active_source


def settings_results() -> List["Result"]:
    """A WARN for every setting outside its recommended range, put on every report (D-334)."""
    out = []
    for s in SETTINGS:
        value = _active[s.name]
        if s.low <= value <= s.high:
            continue
        looser = value > s.high if s.stricter == "lower" else value < s.low
        label = ("shown only; no verdict uses it" if s.stricter == "none"
                 else f"{'less' if looser else 'more'} strict than the range")
        out.append(Result("cirKITT settings", "setting out of range", WARN,
                          f"{s.name} = {value:g} {s.unit}, outside the recommended {s.low:g} to {s.high:g} "
                          f"{s.unit} (default {s.default:g}, set in {_active_source}): {label}."))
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
    planned: bool = False     # worked out from planned numbers: not installed, not measured

    def shown(self) -> str:
        """The verdict as a person reads it: "FAIL as planned" for a row on planned numbers."""
        return AS_PLANNED.get(self.verdict, self.verdict) if self.planned else self.verdict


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
        # A feeder (through a detector's sense loop, say) has its block's share of the track
        # current; the detector draws nothing from it.
        return None, [f"{describe(system, link)}: running current through this feeder (current_a)"]
    if dst.kind == "track":
        # A track's feeders each pass part of the same current, so they are not added up.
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
        if up.elec.net == "dcc" and link.elec.net != "dcc":
            continue                     # track power is not this link's supply (a mixed-net fault)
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

_NUMBERS_CACHE: Dict[int, Tuple[ls.System, tuple, Dict[int, str]]] = {}


def _numbers(system: ls.System) -> Dict[int, str]:
    """Wire number of every link, by id(link). The last answer for a system is reused while its links
    (identity, order and kind, the only inputs of wire_numbers) are unchanged."""
    stamp = tuple((id(link), link.kind) for link in system.links)
    held = _NUMBERS_CACHE.get(id(system))
    if held is not None and held[0] is system and held[1] == stamp:
        return held[2]
    numbers: Dict[int, str] = {}
    for mode in ls.LINK_KINDS:
        for number, link in ls.wire_numbers(system, mode):
            numbers[id(link)] = number
    _NUMBERS_CACHE.clear()
    _NUMBERS_CACHE[id(system)] = (system, stamp, numbers)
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


# -- mains: by net, by place or by volts (D-612) ---------------------------------------------------

MAINS_MIN_V = 30.0       # a link or supply above this many volts is treated as mains: outside the low-voltage
                         # table. 30 V is the CSA C22.1 extra-low-voltage limit as remembered (UNVERIFIED); the
                         # IEC ELV limit is higher, so 30 V errs safe. If it is ever made a setting it may only
                         # be lowered, never raised (D-578).
MAINS_TEXT = "Mains wiring follows the electrical code; it is outside these checks."
MAINS_UNSURE_TEXT = ("Downstream of mains with no recorded voltage: it may be mains, so no row reads OK "
                     "until its voltage is recorded.")
MAINS_INTO_TEXT = ("It enters a device that is downstream of mains with no recorded voltage: that device may be on "
                   "mains, so no row of this link reads OK until its voltage is recorded.")
MAINS_THROUGH_TEXT = ("It enters a mains-side device from a device that records no voltage of its own: it may be the "
                      "low-voltage feed it looks like, or mains, so no row reads OK.")


def _low_supply(device: ls.Device) -> bool:
    """A supply whose recorded output is extra-low voltage (a PSU): mains stops at it."""
    return (not device.elec.mains and device.elec.supply_v is not None
            and device.elec.supply_v <= MAINS_MIN_V)


def power_feeds(system: ls.System, ident: str) -> List[ls.Link]:
    """The links that bring power into a device: power links, and links of any kind tagged ac."""
    return [l for l in system.links if l.dst == ident and (l.kind == "power" or l.elec.net == "ac")]


def _low_output(system: ls.System, link: ls.Link) -> bool:
    """A dc or dcc power link out of a low supply: at its supply_v, though the supply may be on the mains side
    itself (a strip with a USB port, a PSU whose ac return is drawn back to the outlet)."""
    return (link.kind == "power" and link.elec.net in ("dc", "dcc") and _low_supply(system.devices[link.src])
            and (link.elec.volts is None or link.elec.volts <= MAINS_MIN_V))


def _net_not_told(system: ls.System, link: ls.Link, mains: Set[str]) -> bool:
    """An untagged power link out of a low supply that is on the mains side: its low output, or its mains one."""
    return _untagged(link) and link.src in mains and _low_supply(system.devices[link.src])


def passes_mains(system: ls.System, link: ls.Link, mains: Set[str]) -> bool:
    """``link`` leaves the mains side and is not the low output of a low supply there."""
    return link.src in mains and not _low_output(system, link)


def _low_feed(system: ls.System, link: ls.Link) -> bool:
    """A dc power link straight from a supply that itself records a low supply_v, into a mains-side device (an
    inverter's battery side, a relay module's coil supply): it is not mains by its place (#261 R261-B2). Only
    that one link: with anything between the supply and the mains-side device (an e-stop, a fuse holder, a
    relay), the link that enters the mains-side device is mains by its place again (#261 N261-1), because a
    device that records no voltage of its own cannot vouch for what leaves it."""
    return link.kind == "power" and link.elec.net == "dc" and _low_supply(system.devices[link.src])


def _low_dc(link: ls.Link) -> bool:
    """A dc power link that records no volts above MAINS_MIN_V."""
    return (link.kind == "power" and link.elec.net == "dc"
            and (link.elec.volts is None or link.elec.volts <= MAINS_MIN_V))


def passes_low(system: ls.System, ident: str, mains: Set[str], _seen: Tuple[str, ...] = ()) -> List[ls.Device]:
    """The low supplies behind device ``ident`` when the file shows it only passes their dc on (a fuse holder, a
    switch or an e-stop drawn as a system device, Ron's ruling 3 on #261): a device of kind power with no supply
    facts of its own, not on the mains side, that draws nothing itself (no draw_a: a relay coil or an inverter
    draws), that no logic link controls (no logic link into it: a relay module has one) and that makes no DCC,
    whose every feed (power_feeds) is a dc power link, at MAINS_MIN_V or less when it records volts, from a
    supply that records a low supply_v or from another such device. [] when any of that fails: one feed of
    another sort (an ac link, an untagged or dcc link, more than MAINS_MIN_V, a source nothing vouches for, a
    loop) and the device vouches for nothing, as in #261 N261-1."""
    device = system.devices[ident]
    if (device.kind != "power" or _is_supply(device) or ident in mains or ident in _seen
            or device.elec.draw_a is not None or device.elec.dcc_source
            or any(l.dst == ident and l.kind == "logic" for l in system.links)):
        return []
    found: List[ls.Device] = []                            # stays empty for a device that nothing feeds
    for feed in power_feeds(system, ident):
        source = system.devices[feed.src]
        behind = [source] if _low_supply(source) else passes_low(system, feed.src, mains, _seen + (ident,))
        if not _low_dc(feed) or not behind:
            return []
        found += [d for d in behind if d not in found]
    return found


def through_low(system: ls.System, link: ls.Link, mains: Set[str]) -> List[ls.Device]:
    """The low supplies behind ``link`` when it is a dc power link into a mains-side device from a device that
    only passes a low supply's dc on (passes_low): [] otherwise. Such a link is not mains by its place and never
    reads OK: it is held in doubt (mains_doubt), because the device between records no voltage of its own."""
    if not _low_dc(link) or link.dst not in mains:
        return []
    return passes_low(system, link.src, mains)


def mains_sides(system: ls.System) -> Tuple[Set[str], Set[str]]:
    """(mains-side devices, devices downstream of mains whose voltage is not recorded). Whatever the tags:
    a device marked ``mains = true``, a supply above MAINS_MIN_V, or a device that an ac link leaves (the
    outlet, an inverter, a relay; supply_a or not, and whatever feeds it, #261 R261-B2) is mains-side. A device
    fed (by a power or ac link) from the mains side is mains-side too, unless it is a supply recording supply_v
    at or below MAINS_MIN_V; when it is a supply with no supply_v, or one of its power links out claims low
    voltage (net dc or dcc, or volts at or below MAINS_MIN_V), its voltage cannot be told and it is unsure. A
    low supply that an ac link leaves (a strip with a USB port) is mains-side, but its dc and dcc links are its
    low output and pass no mains on; an untagged power link out of it leaves the device it feeds unsure. Unsure
    passes downstream the same way."""
    mains: Set[str] = set()
    unsure: Set[str] = set()
    for ident, device in system.devices.items():
        if (device.elec.mains or (device.elec.supply_v is not None and device.elec.supply_v > MAINS_MIN_V)
                or any(l.src == ident and l.elec.net == "ac" for l in system.links)):
            mains.add(ident)
    changed = True
    while changed:
        changed = False
        for ident, device in system.devices.items():
            if ident in mains or ident in unsure or _low_supply(device):
                continue
            feeds = power_feeds(system, ident)
            passing = [l for l in feeds if passes_mains(system, l, mains)]
            if not passing and not any(l.src in unsure for l in feeds):
                continue
            outs = [l for l in system.links if l.src == ident and l.kind == "power"]
            claims_low = any(l.elec.net in ("dc", "dcc") or (l.elec.volts is not None and l.elec.volts <= MAINS_MIN_V)
                             for l in outs)
            sure = any(not _net_not_told(system, l, mains) for l in passing)
            if sure and not claims_low and not _is_supply(device):
                mains.add(ident)
            else:
                unsure.add(ident)
            changed = True
    return mains, unsure


def mains_devices(system: ls.System) -> Set[str]:
    """The mains-side devices (mains_sides)."""
    return mains_sides(system)[0]


def mains_unsure_facts(system: ls.System, ident: str, sides: Tuple[Set[str], Set[str]]) -> List[str]:
    """What to record about unsure device ``ident``: the voltage of the device where the doubt starts (the
    first unsure device fed from the mains side), or mains = true (#261 round 3 F8)."""
    mains, unsure = sides
    stack, seen = [ident], set()
    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        feeds = power_feeds(system, current)
        passing = [l for l in feeds if passes_mains(system, l, mains)]
        if passing:
            ident = current
            if all(_net_not_told(system, l, mains) for l in passing):
                return [_net_told(system, l) for l in passing]
            break
        stack += [l.src for l in feeds if l.src in unsure]
    device = system.devices[ident]
    return [f"{device.title}: its output voltage (supply_v), or mains = true if it passes mains on"]


def _net_told(system: ls.System, link: ls.Link) -> str:
    return (f"{describe(system, link)}: net (dc for its {system.devices[link.src].elec.supply_v:g} V output, or ac "
            "for its mains one)")


def mains_doubt(system: ls.System, link: ls.Link, sides: Optional[Tuple[Set[str], Set[str]]] = None
                ) -> Tuple[str, List[str]]:
    """(why, the facts to record) when ``link`` may be mains and its voltage cannot be told; ("", []) otherwise.
    A power link, or one tagged with a power net:
    - out of an unsure device (MAINS_UNSURE_TEXT). Volts on the link do not clear it: the link's tags are what
      is in doubt (#261 round 3 F5);
    - into an unsure device (MAINS_INTO_TEXT, #261 Z261-2), unless it is a dc power link straight from a supply
      that itself records a low supply_v (_low_feed, the one exemption a link into a mains-side device has);
    - into a mains-side device from a device that only passes a low supply's dc on (MAINS_THROUGH_TEXT,
      through_low; Ron's ruling 3 on #261): no fact in the file says what that device passes on, so the row
      asks for the feed to be drawn straight from the supply."""
    if link.kind != "power" and link.elec.net not in ("ac", "dc", "dcc"):
        return "", []
    sides = mains_sides(system) if sides is None else sides
    if mains_reason(system, link, sides[0]):
        return "", []
    if _net_not_told(system, link, sides[0]):
        return MAINS_UNSURE_TEXT, [_net_told(system, link)]
    if link.src in sides[1]:
        return MAINS_UNSURE_TEXT, mains_unsure_facts(system, link.src, sides)
    if link.dst in sides[1] and not _low_feed(system, link):
        return MAINS_INTO_TEXT, mains_unsure_facts(system, link.dst, sides)
    behind = through_low(system, link, sides[0])
    if behind:
        between, names = system.devices[link.src].title, ", ".join(d.title for d in behind)
        return MAINS_THROUGH_TEXT, [f"{describe(system, link)}: what {between} passes on ({between} records no voltage "
                                    f"of its own): draw this feed as a dc link straight from its supply ({names}), "
                                    f"and keep {between} in the wiring file"]
    return "", []


def mains_unsure(system: ls.System, link: ls.Link, sides: Optional[Tuple[Set[str], Set[str]]] = None) -> List[str]:
    """The facts to record when ``link`` may be mains and its voltage cannot be told (mains_doubt). [] otherwise."""
    return mains_doubt(system, link, sides)[1]


def mains_reason(system: ls.System, link: ls.Link, devices: Optional[Set[str]] = None) -> str:
    """Why ``link`` is mains, "" when it is not: its net (ac), its place (it leaves or enters a mains-side
    device, whatever its net or kind) or its volts (above MAINS_MIN_V). By place, not mains: the dc or dcc
    output of a low supply on the mains side, and a dc link straight from a supply that records a low supply_v
    into a mains-side device (_low_feed). A dc link into a mains-side device from a device that only passes such
    a supply's dc on (through_low) is not mains by its place either, but it is held in doubt (mains_doubt); a
    link from any other device into a mains-side one is mains. An untagged link out of a low supply on the mains
    side cannot be told (mains_doubt)."""
    if link.elec.net == "ac":
        return "net ac"
    devices = mains_devices(system) if devices is None else devices
    power = link.kind == "power" or link.elec.net in ("ac", "dc", "dcc")
    # A logic link into a relay is not mains; a low supply's own output, and its own dc link into an inverter, neither.
    ends = [link.src] if not (_low_output(system, link) or _net_not_told(system, link, devices)) else []
    ends += [link.dst] if power and not _low_feed(system, link) and not through_low(system, link, devices) else []
    for end in ends:
        if end in devices:
            return f"on the mains side, at {system.devices[end].title}"
    volts = supply_volts(system, link)
    if volts is not None and volts > MAINS_MIN_V:
        return f"{volts:g} V, above {MAINS_MIN_V:g} V"
    return ""


def mains_text(reason: str) -> str:
    return MAINS_TEXT if reason == "net ac" else f"Mains ({reason}). {MAINS_TEXT}"


NO_NET_TEXT = ("A power link with no net: DC and DCC are checked differently, so its own checks and the DCC "
               "paths through it are not done.")


def _net_fact(system: ls.System, up: ls.Link) -> List[str]:
    return _need(system, up, ["net (dc or dcc): a power link joined to this DCC chain, so the chain is not traced past it"])


def trip_facts(system: ls.System, link: ls.Link) -> List[str]:
    """What to record so a DCC link's trip is known for certain: the net of every untagged power link
    into any node of its chains (its current and trip are unknown, so a trip found elsewhere does not
    cover it), and the booster output link at the root of each chain that has no trip_a, never the link
    under test (a trip copied onto a feeder would hide the other booster's). Empty when nothing is missing."""
    chains, _, untagged, unrooted = _dcc_walk(system, link)
    facts: List[str] = direction_facts(system, link)
    for up in untagged:
        for fact in _net_fact(system, up):
            if fact not in facts:
                facts.append(fact)
    if dcc_trip(system, link) is not None:
        return facts
    if not chains:
        return facts + ([] if unrooted else _need(system, link, ["the booster output's trip current (trip_a)"]))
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


def _power_in(system: ls.System, ident: str) -> List[ls.Link]:
    """Every power link into ``ident``, mains (ac) included."""
    return [l for l in system.links if l.dst == ident and l.kind == "power"]


def _power_out(system: ls.System, ident: str) -> List[ls.Link]:
    """Every power link out of ``ident``, mains (ac) included."""
    return [l for l in system.links if l.src == ident and l.kind == "power"]


def _dcc_fed(system: ls.System, ident: str) -> bool:
    return any(l.elec.net == "dcc" for l in _incoming_power(system, ident))


def _dcc_touched(system: ls.System, ident: str) -> bool:
    """A DCC link at ``ident``, in either recorded direction."""
    return any(l.elec.net == "dcc" for l in _power_in(system, ident) + _power_out(system, ident))


def _direction_unknown(system: ls.System, link: ls.Link) -> bool:
    """A DCC link from a track section with no DCC link into it, into a device that is not a track
    section: most likely recorded the wrong way round, so its direction is not taken as fact."""
    return (link.elec.net == "dcc" and system.devices[link.src].kind == "track"
            and system.devices[link.dst].kind != "track" and not _dcc_fed(system, link.src))


def _booster_source(system: ls.System, ident: str) -> bool:
    """A booster (a command station or booster output stage): a device recorded dcc_source = true,
    whatever its link directions. Recorded false, never. Not recorded: a device that is not a track
    section with DCC links out and none in."""
    device = system.devices[ident]
    if device.elec.dcc_source is not None:
        return device.elec.dcc_source
    return (device.kind != "track" and not _dcc_fed(system, ident)
            and any(l.elec.net == "dcc" for l in _power_out(system, ident)))


def _ambiguous(system: ls.System, ident: str) -> bool:
    """A device that may or may not make DCC track power: dcc_source not recorded, not a track section,
    with a DCC link into it (DCC links both in and out, or a DCC link in that may be a booster output
    recorded the wrong way round); or recorded false (only passes or uses DCC) with DCC links out and none
    in, which contradicts itself. Its group cannot be graded until dcc_source is recorded rightly."""
    device = system.devices[ident]
    if device.kind == "track":
        return False
    if device.elec.dcc_source is False:
        # Recorded as only passing or using DCC, yet DCC links out and none in: the record contradicts itself.
        return not _dcc_fed(system, ident) and any(l.elec.net == "dcc" for l in _power_out(system, ident))
    return device.elec.dcc_source is None and _dcc_fed(system, ident)


def _is_root(system: ls.System, link: ls.Link) -> bool:
    """A booster output link: a DCC link out of a booster."""
    return link.elec.net == "dcc" and _booster_source(system, link.src)


def output_identity(link: ls.Link) -> tuple:
    """Which booster output a root DCC link comes from, from recorded data only. With ``output``
    recorded (the output terminal, e.g. OUT_1), links from one device with the same output and the same
    trip_a are one output. Otherwise each link is its own output, since a link name is free text. Links
    with different trip_a are never one output."""
    if link.elec.output:
        return ("output", link.src, _norm_output(link.elec.output), link.elec.trip_a)
    return ("link", id(link))


def _output_text(system: ls.System, link: ls.Link) -> str:
    text = describe(system, link)
    return text + (f" output {link.elec.output}" if link.elec.output else "")


def _is_power_source(device: ls.Device) -> bool:
    return device.kind == "power" or _is_supply(device)


# Devices with their own supply terminal (a sensor, controller or output board): a DCC feed through one
# and a supply into it may be two separate terminals, joined here only because a device is one node.
SUPPLY_TERMINAL_KINDS = ("sensor", "controller", "output")


def _split_node(device: ls.Device) -> bool:
    return not _is_power_source(device) and device.kind in SUPPLY_TERMINAL_KINDS


def _other_net(link: ls.Link) -> bool:
    return bool(link.elec.net) and link.elec.net != "dcc"


def _split_out(device: ls.Device) -> bool:
    """A DCC-fed power source with supply_v (a rectifier or regulator, never a track section) may feed
    another net from a separate output terminal: that output must be modelled, not FAILed."""
    return device.kind != "track" and device.elec.supply_v is not None


def dcc_group(system: ls.System, link: ls.Link) -> Tuple[List[str], List[str], List[str], List[ls.Link]]:
    """The DCC-connected group of ``link``, with link direction ignored: (its plain nodes, its devices with
    their own supply terminal, the boosters it stops at, its links). Plain nodes are joined by power links
    tagged dcc or with no net. A device with its own supply terminal (a block detector) passes DCC links
    only, so its other links stay out of the group and are asked about (dcc_notes). A booster (DCC links
    out, none in) is not passed through, so two outputs of one booster are not joined through it."""
    inner: List[str] = []
    split: List[str] = []
    edge: List[str] = []
    links: List[ls.Link] = [link]
    stack = [link.src, link.dst]
    while stack:
        node = stack.pop()
        if node in inner or node in split or node in edge:
            continue
        if _booster_source(system, node):
            edge.append(node)
            continue
        joins = ("dcc",) if _split_node(system.devices[node]) else ("dcc", "")
        (split if joins == ("dcc",) else inner).append(node)
        for other in _power_in(system, node) + _power_out(system, node):
            if other.elec.net in joins:
                if all(other is not k for k in links):
                    links.append(other)
                stack.append(other.src if other.dst == node else other.dst)
    return inner, split, edge, links


def group_untagged(system: ls.System, link: ls.Link) -> List[ls.Link]:
    """Power links with no net in ``link``'s DCC group or at a device of it with its own supply terminal,
    or into or out of a booster at its edge (not ``link`` itself): each may be another supply, a load of
    another net, or another output of that booster on this track power."""
    inner, split, edge, links = dcc_group(system, link)
    found = [l for l in links if l is not link and _untagged(l)]
    for node in split + edge:
        at = _incoming_power(system, node) + _outgoing_power(system, node)
        found += [l for l in at if l is not link and _untagged(l) and all(l is not f for f in found)]
    return found


DIRECTION_FACT = ("direction (from, to): this DCC link does not run from the booster side, so the feeder "
                  "path is not known; record it from the booster toward the track")
TOP_FACT = ("direction (from, to): the feeder chain up from here does not reach a booster; record this link "
            "from the booster toward the track (an upstream link may be recorded backwards)")
SOURCE_FACT = ("dcc_source: true if it makes DCC track power (a command station or booster output stage), "
               "false if it only passes or uses DCC (a detector, reverse-loop module or rectifier)")


def direction_facts(system: ls.System, link: ls.Link) -> List[str]:
    """What to record before a DCC link can be graded (_group_facts), siblings at a booster included."""
    return _group_facts(system, link, siblings=True)


def _sibling_issue(system: ls.System, other: ls.Link) -> Optional[str]:
    """Why the DCC group of ``other`` (another DCC link at a booster) cannot be graded on its own: more than
    one booster output, a wiring fault, a fact to record, or an untagged link. None when it is clear. It
    does not look at that group's own siblings, so it never recurses."""
    _, _, edge, links = dcc_group(system, other)
    if len(_group_outputs(system, edge, links)) > 1:
        return "is in a DCC group fed by more than one booster output; clear that fault first"
    faults, notes = _group_findings(system, other)
    if faults or notes or group_untagged(system, other) or _group_facts(system, other, siblings=False):
        return "is in a DCC group with a wiring fault or a missing fact of its own; clear that first"
    return None


def _same_output(a: str, b: str) -> bool:
    return _norm_output(a) == _norm_output(b)


def _norm_output(value: str) -> str:
    """An output terminal as recorded, compared without case or extra spaces ('MAIN', 'main ', 'Main')."""
    return " ".join(value.split()).upper()


def _group_facts(system: ls.System, link: ls.Link, siblings: bool) -> List[str]:
    """What to re-record before a DCC link's trip, short and drop can be graded: a DCC link in its group,
    or into a booster at its edge, whose direction is unknown (_direction_unknown), and the top link of any
    chain up from it that does not start at a booster; and every device in the group that may or may not
    be a booster (_ambiguous), naming the dcc_source field to record. Empty when all of it is plain."""
    facts: List[str] = []
    _, _, edge, links = dcc_group(system, link)
    # Into a booster at the group's edge too: until it is re-recorded, the booster may not be one.
    links = links + [l for node in edge for l in _incoming_power(system, node) if all(l is not k for k in links)]
    suspects = [l for l in links if _direction_unknown(system, l)]
    # The top of every chain up from any DCC link in the group, not only from this one: a chain that does
    # not reach a booster may be another booster recorded wrongly, feeding this group.
    tops: List[ls.Link] = []
    for l in [link] + [k for k in dcc_group(system, link)[3] if k.elec.net == "dcc" and k is not link]:
        tops += [t for t in _dcc_walk(system, l)[3] if all(t is not u for u in tops)]
    named = [(l, DIRECTION_FACT) for l in suspects] + [(l, TOP_FACT) for l in tops]
    for l, text in named:
        for fact in _need(system, l, [text]):
            if fact not in facts:
                facts.append(fact)
    # A device in the group that may be a booster: record which it is.
    inner, split, edge, links = dcc_group(system, link)
    for node in inner + split:
        if _ambiguous(system, node):
            fact = f"{system.devices[node].title}: {SOURCE_FACT}"
            if fact not in facts:
                facts.append(fact)
    # A link of another kind with a power net at a track section or a device of the group that is not a
    # booster: it may be track power recorded as a signal. A booster's signal input touches only boosters.
    for node in inner + split:
        for other in system.links:
            if (other.kind != "power" and other.elec.net in ("dcc", "dc", "ac") and node in (other.src, other.dst)
                    and not (other.src == node and _booster_source(system, other.dst))):
                # (one from here into a booster is its signal input, taken from the rails: it grades)
                fact = _need(system, other, [f"kind: a {other.kind} link with net {other.elec.net} on "
                                             f"{system.devices[node].title}; record it as a power link, or "
                                             "remove its net"])[0]
                if fact not in facts:
                    facts.append(fact)
    # The same at a booster at the group's edge, for such a link out of the booster onto a track section
    # or a device that is not a booster (it may be another output). One into the booster (its signal
    # input, taken from the rails or from another booster) is not affected.
    for node in edge:
        for other in system.links:
            if (other.kind != "power" and other.elec.net in ("dcc", "dc", "ac") and other.src == node
                    and not _booster_source(system, other.dst)):
                fact = _need(system, other, [f"kind: a {other.kind} link with net {other.elec.net} out of "
                                             f"{system.devices[node].title}; record it as a power link, or "
                                             "remove its net"])[0]
                if fact not in facts:
                    facts.append(fact)
    # A booster with another DCC link, in or out, in a group fed by more than one booster output: its own
    # outputs may be joined to that group, so links out of it cannot be graded until that fault is cleared,
    # unless the two links record different output terminals.
    for l in (links if siblings else []):
        if l.elec.net != "dcc" or l.src not in edge:
            continue
        booster = l.src
        for other in _power_in(system, booster) + _power_out(system, booster):
            far = other.dst if other.src == booster else other.src
            same = (other.src == booster and l.elec.output and other.elec.output
                    and _same_output(l.elec.output, other.elec.output))
            if other is l or other.elec.net != "dcc" or (_booster_source(system, far) and not same):
                continue                   # straight to another booster on another output: the rule below
            if (other.src == booster and l.elec.output and other.elec.output
                    and not _same_output(l.elec.output, other.elec.output)):
                continue                   # a different output of this booster
            issue = _sibling_issue(system, other)
            if issue:
                fact = _need(system, l, [f"wiring: {describe(system, other)} at {system.devices[booster].title} "
                                         + issue])[0]
                if fact not in facts:
                    facts.append(fact)
    # A booster that also has a DCC link with another booster: its outputs cannot be told apart until
    # each link out of it records its output terminal.
    for l in links:
        if l.elec.net != "dcc" or l.src not in edge or l.elec.output:
            continue
        for other in _power_in(system, l.src) + _power_out(system, l.src):
            ends = (other.src, other.dst)
            if (other is not l and other.elec.net == "dcc" and all(_booster_source(system, e) for e in ends)):
                peer = other.src if other.dst == l.src else other.dst
                fact = _need(system, l, [f"output (the output terminal): {system.devices[l.src].title} also has "
                                         f"a DCC link with booster {system.devices[peer].title} "
                                         f"({describe(system, other)})"])[0]
                if fact not in facts:
                    facts.append(fact)
    return facts


def _group_outputs(system: ls.System, edge: List[str], links: List[ls.Link]) -> Dict[tuple, ls.Link]:
    """The booster outputs among a DCC group's links, one per output identity."""
    outputs: Dict[tuple, ls.Link] = {}
    for l in links:
        if _is_root(system, l):
            outputs.setdefault(output_identity(l), l)
        if l.elec.net == "dcc" and l.dst in edge:
            # A DCC link into a booster, whatever its recorded direction, is on that booster's output side
            # (a booster's DCC signal input is recorded as a logic link). Between two boosters it is an
            # output of each, so two outputs are joined.
            outputs.setdefault(("into", id(l)), l)
    return outputs


def _and(words: List[str]) -> str:
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def _group_findings(system: ls.System, link: ls.Link) -> Tuple[List[str], List[str]]:
    """(wiring faults, facts to record) for ``link``'s DCC group: two or more booster outputs in the
    group, and power links of another net at any node of it."""
    inner, split, edge, links = dcc_group(system, link)
    faults: List[str] = []
    notes: List[str] = []
    outputs = _group_outputs(system, edge, links)
    if len(outputs) > 1:
        order = list(system.devices)
        titles = [system.devices[n].title for n in sorted(inner or split or edge, key=order.index)]
        where = (f"{titles[0]} is" if len(titles) == 1 else f"{_and(titles)}, joined by DCC links, are")
        faults.append(f"{where} fed by more than one booster output: "
                      + "; ".join(_output_text(system, out) for out in outputs.values()))
    for node in inner:
        if not _dcc_touched(system, node):
            continue
        device = system.devices[node]
        for up in _power_in(system, node):
            if _other_net(up):
                faults.append(f"{describe(system, up)} ({up.elec.net}) feeds {device.title}, which DCC links "
                              "also feed: track power and another net are joined")
        for out in _power_out(system, node):
            if not _other_net(out):
                continue
            if _split_out(device):
                notes.append(f"{describe(system, out)}: {device.title} has a DCC feed and a {out.elec.net} "
                             "output on one node; model its supply terminal as its own node")
            else:
                faults.append(f"{describe(system, out)} ({out.elec.net}) is taken from {device.title}, which "
                              "DCC links feed: track power and another net are joined")
    for node in split:
        device = system.devices[node]
        if not _dcc_touched(system, node):
            continue
        for other in _power_in(system, node) + _power_out(system, node):
            if _other_net(other):
                notes.append(f"{describe(system, other)}: {device.title} has a DCC feed and a {other.elec.net} "
                             "link on one node; model its supply terminal as its own node")
    return list(dict.fromkeys(faults)), list(dict.fromkeys(notes))


def dcc_faults(system: ls.System, link: ls.Link) -> List[str]:
    """Wiring faults on a DCC link, over its whole DCC group (dcc_group, direction ignored): two or more
    booster outputs in the group (told apart by output_identity), and a power link of another net (dc,
    ac or logic) into or out of any DCC node of it, unless that node has its own supply terminal or is a
    supply with supply_v feeding another net out (dcc_notes). Each is a sentence naming the links."""
    return _group_findings(system, link)[0]


def dcc_notes(system: ls.System, link: ls.Link) -> List[str]:
    """Facts to record before a DCC link can be graded: a device with its own supply terminal (a block
    detector, say), or a supply with supply_v feeding another net out, with both a DCC link and a link of
    another net is one node here, so its supply terminal must be modelled as its own node first."""
    return _group_findings(system, link)[1]


def dcc_fault_result(system: ls.System, link: ls.Link, subject: str, check: str) -> Optional[Result]:
    """FAIL for a wiring fault on the DCC feed; CANNOT CHECK while a node must be split first; else None."""
    faults, notes = _group_findings(system, link)
    if faults:
        return Result(subject, check, FAIL, "Wiring fault: " + ". ".join(faults) + ".")
    if notes:
        notes += [fact for fact in direction_facts(system, link) if fact not in notes]
        return Result(subject, check, CANNOT, "A device on this DCC feed joins it to another net on one node.", notes)
    return None


def check_mixed_net(system: ls.System, link: ls.Link) -> Optional[Result]:
    """A power link of another net (dc, ac or logic) at a node with DCC links (either direction, not a
    booster): FAIL when either end cannot be split; CANNOT CHECK when the node has its own supply
    terminal, or is a supply with supply_v and this link is its output."""
    if link.kind != "power" or not _other_net(link):
        return None
    cannot = None
    for node in (link.src, link.dst):
        if not _dcc_touched(system, node) or _booster_source(system, node):
            continue
        device = system.devices[node]
        if _split_node(device) or (node == link.src and _split_out(device)):
            cannot = cannot or Result(describe(system, link), "net", CANNOT,
                                      f"{device.title} has a DCC link and this {link.elec.net} link on one node.",
                                      _need(system, link,
                                            [f"{device.title}: model its supply terminal as its own node"]))
            continue
        return Result(describe(system, link), "net", FAIL,
                      f"Wiring fault: a {link.elec.net} link joined to {device.title}, which DCC links feed: "
                      "track power and another net are joined.")
    return cannot


def _fault_result(system: ls.System, link: ls.Link, check: str) -> Optional[Result]:
    return dcc_fault_result(system, link, describe(system, link), check)


def _dcc_walk(system: ls.System, link: ls.Link
              ) -> Tuple[List[List[ls.Link]], bool, List[ls.Link], List[ls.Link]]:
    """(chains from a booster output to ``link``, whether a loop cut some path short, the power links
    with no net that feed into any chain or sit in its DCC group). A booster output is a DCC link with no DCC
    link into its source.
    A path cut where a loop closes does not start at a booster, so it is not a chain. Fourth: the top link
    of each path up that ends at a device that is not a booster and has no untagged link into it (a link
    recorded the wrong way round): such a path is not a chain either."""
    chains: List[List[ls.Link]] = []
    untagged: List[ls.Link] = []
    unrooted: List[ls.Link] = []
    looped = False

    def walk(current: ls.Link, below: List[ls.Link], seen: Set[int]) -> None:
        nonlocal looped
        path = [current] + below
        for up in _incoming_power(system, current.src):
            if _untagged(up) and all(up is not u for u in untagged):
                untagged.append(up)
        if _booster_source(system, current.src):
            chains.append(path)
            return
        incoming = _dcc_incoming(system, current)
        ups = [u for u in incoming if id(u) not in seen]
        if len(ups) < len(incoming):
            looped = True
        if not incoming:
            if any(_untagged(u) for u in _incoming_power(system, current.src)):
                chains.append(path)      # stops at a link with no net: trip_facts asks for that net
            elif all(current is not u for u in unrooted):
                unrooted.append(current)
        for up in ups:
            walk(up, path, seen | {id(up)})

    walk(link, [], {id(link)})
    # Every power link with no net in or at the edge of the link's DCC group (dcc_group), either direction.
    untagged += [u for u in group_untagged(system, link) if all(u is not k for k in untagged)]
    return chains, looped, untagged, unrooted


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
    chains, looped, untagged, unrooted = _dcc_walk(system, link)
    missing: List[str] = []
    for up in untagged:
        missing += _net_fact(system, up)
    missing += [fact for fact in direction_facts(system, link) if fact not in missing]
    if not chains and not unrooted:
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
    # With facts missing, worst is the highest over the complete chains only: a lower bound.
    return worst, worst_chain, missing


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
        if missing and trip is not None and ohm is not None and trip * ohm > setting('dcc_drop_fail_v'):
            # The chains known in full already lose too much; what is missing can only add to it.
            return Result(subject, "voltage drop at trip current", FAIL,
                          f"at least {trip * ohm:.2f} V lost out and back at {_amps(trip)} over "
                          + _path_text(system, chain, f"{cw.metres_text(e.length_m)} of {e.awg} AWG")
                          + f" (fail above {setting('dcc_drop_fail_v')} V), before the facts listed are known."
                          " Shorter run or heavier gauge.", missing)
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
    if missing and link.elec.awg is not None and trip is not None:
        # The trip found already exceeds this gauge: what is missing could only raise it.
        verdict = check_trip_vs_wire_at(link, trip)
        if verdict.verdict == FAIL:
            return Result(subject, "wire at trip current", FAIL,
                          verdict.text + " Other facts are missing; see the list.", missing)
    if missing:
        return Result(subject, "wire at trip current", CANNOT, "Needs the gauge and the trip current.", missing)
    return Result(subject, "wire at trip current", *_trip_grade(link, trip))


def check_trip_vs_wire_at(link: ls.Link, trip: float) -> Result:
    verdict, text = _trip_grade(link, trip)
    return Result("", "wire at trip current", verdict, text)


def _trip_grade(link: ls.Link, trip: float) -> Tuple[str, str]:
    """(verdict, text) for a DCC wire of a known gauge against a trip current."""
    awg, bundle = link.elec.awg, circuit_bundle(link)
    over = nec_ceiling_text(trip, awg, "the booster trips at")
    if over:
        return FAIL, over
    low, high = cw.ampacity(awg, bundle)
    text = (f"the booster trips at {_amps(trip)}, the only overcurrent protection on track power; "
            f"{awg} AWG is {cw.rating_text(awg, low, high)}" + _derated(awg, bundle))
    verdict = heat_verdict(trip, low, high)
    if verdict == OK:
        return OK, text
    if verdict == WARN:
        return WARN, text + f": an overload under the trip runs it above {heat_limit(awg, WARN)}. Use a heavier gauge."
    return FAIL, (text + f": an overload under the trip, above {heat_limit(awg, FAIL)}, can overheat it without "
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


def _is_pi(device: ls.Device) -> bool:
    """The Raspberry Pi in kitt-system.toml (id "pi", or a title naming it). Back-feed into its USB port
    is cirkitt_erc's D-267 VBUS rule on the wiring files, so the rail check here does not repeat it."""
    return device.id == "pi" or "raspberry pi" in device.title.lower()


def _rail_advice(device: ls.Device, load: Optional[float], vin: float) -> str:
    """The safer ways to power a board whose regulator runs hot."""
    reg, example = device.elec.regulator_v, setting('regulator_example_v')
    lower = ""
    if load is not None and reg < example < vin:
        lower = f" (at {example:g} V in: {(example - reg) * load:.2f} W)"
    return (f"Safer: a regulated {reg:g} V supply on USB, with nothing else on the {reg:g} V rail and VBUS cut "
            f"on any data-only USB cable, so nothing back-feeds the Pi; or a lower input voltage into the "
            f"regulator{lower}.")


def _input_limits(device: ls.Device) -> List[str]:
    e = device.elec
    return [f"{device.title}: {what} ({name}), cited" for name, what, value in (
        ("regulator_vin_max", "its regulator's absolute maximum input", e.regulator_vin_max),
        ("regulator_vin_low", "its lowest recommended input", e.regulator_vin_low),
        ("regulator_vin_high", "its highest recommended input", e.regulator_vin_high),
        ("regulator_dropout_v", "its regulator's worst dropout", e.regulator_dropout_v)) if value is None]


def _regulator_input(system: ls.System, device: ls.Device, subject: str, link: ls.Link,
                     vin: Optional[float]) -> Result:
    """The input voltage into the regulator: FAIL above the cited absolute maximum, WARN outside the
    recommended range or within the dropout (G2, G4). Needs no load."""
    e, reg = device.elec, device.elec.regulator_v
    source = system.devices[link.src].title
    if vin is None:
        return Result(subject, "regulator input", CANNOT, f"Fed by {source} into the regulator: its voltage is not recorded.",
                      [f"{describe(system, link)}: the supply's voltage (supply_v, or volts on the link)"])
    if e.regulator_vin_max is not None and vin > e.regulator_vin_max:
        return Result(subject, "regulator input", FAIL,
                      f"{source} gives {vin:g} V into the regulator, above its {e.regulator_vin_max:g} V absolute "
                      "maximum input: it can destroy the regulator and the board.")
    warns = []
    if vin <= reg:
        warns.append(f"not above the regulator's {reg:g} V output, so it cannot regulate")
    elif e.regulator_dropout_v is not None and vin < reg + e.regulator_dropout_v:
        warns.append(f"below {reg:g} V plus its {e.regulator_dropout_v:g} V dropout, so the output sags below {reg:g} V")
    if e.regulator_vin_low is not None and vin < e.regulator_vin_low:
        warns.append(f"below the recommended {e.regulator_vin_low:g} V input")
    if e.regulator_vin_high is not None and vin > e.regulator_vin_high:
        warns.append(f"above the recommended {e.regulator_vin_high:g} V input, so the regulator runs hotter")
    missing = _input_limits(device)
    if warns:
        return Result(subject, "regulator input", WARN, f"{source} gives {vin:g} V: " + "; ".join(warns) + ".",
                      missing)
    if missing:
        return Result(subject, "regulator input", CANNOT,
                      f"{source} gives {vin:g} V; the regulator's input limits are not all recorded.", missing)
    return Result(subject, "regulator input", OK,
                  f"{source} gives {vin:g} V: within the recommended {e.regulator_vin_low:g} to "
                  f"{e.regulator_vin_high:g} V (absolute maximum {e.regulator_vin_max:g} V).")


def _regulator_heat(system: ls.System, device: ls.Device, subject: str, link: ls.Link, vin: float) -> List[Result]:
    """Heat (Vin - Vout) x load against regulator_w, WARN at most (R-08), and the load against regulator_a."""
    e, reg = device.elec, device.elec.regulator_v
    source = system.devices[link.src].title
    load, lack = link_current(system, link)
    if load is None:
        return [Result(subject, "regulator heat", CANNOT, f"Fed by {source} into the regulator: needs the load it feeds.",
                       list(lack))]
    out: List[Result] = []
    if e.regulator_a is None:
        out.append(Result(subject, "regulator current", CANNOT, f"{_amps(load)} from the regulator; its rating is not recorded.",
                          [f"{device.title}: its regulator's output current rating (regulator_a), cited"]))
    elif load > e.regulator_a:
        out.append(Result(subject, "regulator current", WARN,
                          f"{_amps(load)} of {_amps(e.regulator_a)}: above its output rating; it current-limits and "
                          "the board browns out."))
    else:
        out.append(Result(subject, "regulator current", OK, f"{_amps(load)} of {_amps(e.regulator_a)}."))
    heat = (vin - reg) * load
    text = f"({vin:g} V - {reg:g} V) x {_amps(load)} = {heat:.2f} W"
    if e.regulator_w is None:
        out.insert(0, Result(subject, "regulator heat", CANNOT,
                             f"{text}; the regulator's safe dissipation is not recorded. {_rail_advice(device, load, vin)}",
                             [f"{device.title}: its regulator's safe dissipation (regulator_w), cited"]))
        return out
    share, share_warn = heat / e.regulator_w, setting('regulator_warn_share')
    text += f" of {e.regulator_w:g} W ({share * 100:.0f}%)"
    if share <= share_warn:
        row = Result(subject, "regulator heat", OK, text + ".")
    elif share <= 1.0:
        row = Result(subject, "regulator heat", WARN,
                     f"{text}: above {share_warn * 100:.0f}% of its rating; it runs hot and may shut down and reset "
                     f"the board. {_rail_advice(device, load, vin)}")
    else:
        row = Result(subject, "regulator heat", WARN,
                     f"{text}: over its recorded rating; it may overheat and reset the board (WARN, not FAIL, until "
                     f"the rating is a published or measured figure, R-08). {_rail_advice(device, load, vin)}")
    return [row] + out


def _rail_volts(system: ls.System, device: ls.Device, subject: str, link: ls.Link, bare: Optional[Sequence[tuple]]) -> Result:
    """A supply straight onto the regulated rail must be regulator_v within rail_v_tolerance_pct (G1)."""
    reg, tol = device.elec.regulator_v, setting('rail_v_tolerance_pct')
    source, way = system.devices[link.src].title, ("USB" if link.elec.into == "usb" else f"the {reg:g}V pin")
    vin = supply_volts(system, link)
    if vin is None:
        return Result(subject, "rail voltage", CANNOT, f"{source} on {way}: its voltage is not recorded.",
                      [f"{describe(system, link)}: the supply's voltage (supply_v, or volts on the link)"])
    if abs(vin - reg) > reg * tol / 100:
        return Result(subject, "rail voltage", FAIL,
                      f"{source} puts {vin:g} V on {way}, outside {reg:g} V +/- {tol:g}%: the {reg:g} V rail feeds "
                      "the board's chips directly and can destroy them.")
    from services.pi_services import cirkitt_usb     # here, not at the top: it imports this module
    if cirkitt_usb.unisolated(link, cirkitt_usb.bare_links(system) if bare is None else bare):
        return Result(subject, "rail voltage", CANNOT,
                      f"{source} puts {vin:g} V on {way}, with no USB isolator recorded in the link (an EX-CSB1 or a "
                      "Mega on a Pi's USB needs one: D-327, D-451). Behind one, the rail gets the isolator's own supply, not the Pi's.", [cirkitt_usb.fact(system, link)])
    return Result(subject, "rail voltage", OK, f"{source} puts {vin:g} V on {way}, within {reg:g} V +/- {tol:g}%.")


def check_regulator(system: ls.System, device: ls.Device, bare: Optional[Sequence[tuple]] = None) -> List[Result]:
    """A board's own linear regulator (regulator_v). Into the regulator: the input voltage against its
    cited limits (FAIL above the absolute maximum), the heat (Vin - Vout) x load against its safe
    dissipation (WARN at most, R-08) and the load against its rating. Onto the rail (USB or the 5V pin):
    the voltage against regulator_v (FAIL outside rail_v_tolerance_pct). Back-feed: two supplies on the
    rail, a 5V-pin supply beside a regulator feed, or two regulator feeds WARN; USB plus a regulator feed
    is fine, because the board switches USB out. A Raspberry Pi on the rail is cirkitt_erc's case.
    ``bare``: cirkitt_usb.bare_links(system), read once for a whole run."""
    feeds = _incoming_power(system, device.id)
    subject = device.title + (" [placeholder]" if device.status == ls.PLACEHOLDER else "")
    reg = device.elec.regulator_v
    if reg is None:
        marked = [l for l in feeds if l.elec.into]
        return [Result(subject, "regulator input", CANNOT,
                       f"into is recorded on {len(marked)} power link(s), but the board has no regulator recorded.",
                       [f"{device.title}: its regulator's output voltage (regulator_v), or remove into"])] if marked else []
    results: List[Result] = []
    regs, usb, pin5, unknown = [], [], [], []
    for link in feeds:
        {"regulator": regs, "usb": usb, "5v": pin5}.get(link.elec.into, unknown).append(link)
    for link in unknown:
        results.append(Result(subject, "regulator input", CANNOT,
                              f"Fed by {system.devices[link.src].title}: which input it feeds is not recorded.",
                              [f"{describe(system, link)}: which input it feeds (into = \"regulator\" for VIN or "
                               f"the barrel jack, \"usb\" for USB VBUS, \"5v\" for the {reg:g}V pin)"]))
    for link in regs:
        vin = supply_volts(system, link)
        row = _regulator_input(system, device, subject, link, vin)
        results.append(row)
        if vin is not None and vin > reg and row.verdict != FAIL:
            heat = _regulator_heat(system, device, subject, link, vin)
            if row.missing:                            # input limits not all recorded: say the input is unchecked
                heat = [Result(r.subject, r.check, r.verdict, r.text + " The input voltage is not fully checked against "
                               "the regulator's limits (see the regulator input row).", r.missing)
                        if r.check == "regulator heat" else r for r in heat]
            results += heat
    for link in usb + pin5:
        results.append(_rail_volts(system, device, subject, link, bare))
    title = lambda links: ", ".join(system.devices[l.src].title for l in links)
    rail = usb + pin5
    others = [l for l in rail if not _is_pi(system.devices[l.src])]
    flagged = False
    if len(others) > 1:
        results.append(Result(subject, "regulated rail", WARN,
                              f"{len(others)} supplies feed the {reg:g} V rail directly ({title(others)}): they "
                              "back-feed each other. Cut VBUS on a data-only USB cable or feed the board one way."))
        flagged = True
    if pin5 and regs:
        results.append(Result(subject, "regulated rail", WARN,
                              f"{title(pin5)} on the {reg:g}V pin is in parallel with the regulator output fed by "
                              f"{title(regs)}: the board does not switch the {reg:g}V pin out, so they back-feed each "
                              "other. Feed the board one way."))
        flagged = True
    if len(regs) > 1:
        results.append(Result(subject, "regulated rail", WARN,
                              f"{len(regs)} supplies feed the regulator input ({title(regs)}): they back-feed each "
                              "other unless a diode isolates them. Feed the regulator from one supply."))
        flagged = True
    if usb and regs:
        # Round 2, N1: the board switches USB VBUS out only above about 6.6 V on VIN (part file :27, DERIVED);
        # below the recommended minimum USB stays joined to +5V beside the regulator output.
        low = device.elec.regulator_vin_low
        vins = [(l, supply_volts(system, l)) for l in regs]
        under = [l for l, v in vins if v is not None and low is not None and v < low]
        if under:
            results.append(Result(subject, "regulated rail", WARN,
                                  f"The regulator input from {title(under)} is below the recommended {low:g} V, so the "
                                  "board may not switch USB out: USB VBUS and the regulator output both feed the "
                                  f"{reg:g} V rail and back-feed each other. Raise the input or feed the board one way."))
            flagged = True
        elif low is None or any(v is None for _, v in vins):
            results.append(Result(subject, "regulated rail", CANNOT,
                                  "USB and the regulator both feed the board: whether it switches USB out depends on "
                                  "the regulator's input voltage.",
                                  ([f"{device.title}: its lowest recommended input (regulator_vin_low), cited"]
                                   if low is None else []) +
                                  [f"{describe(system, l)}: the supply's voltage" for l, v in vins if v is None]))
            flagged = True
    if len(rail) > len(others) and others:
        results.append(Result(subject, "regulated rail", SKIP,
                              "The Raspberry Pi feeds the rail over USB beside another rail supply: back-feed into "
                              "the Pi is checked by cirkitt_erc (D-267, the Pi USB VBUS rule) on the wiring files, "
                              "not here."))
        flagged = True
    if not flagged and unknown and len(feeds) > 1:
        results.append(Result(subject, "regulated rail", CANNOT,
                              f"More than one supply feeds {device.title}, and not every input is recorded: two on "
                              "its rail would back-feed each other.",
                              [f"{describe(system, l)}: which input it feeds (into)" for l in unknown]))
    elif not flagged and (rail or regs):
        how = "; the board switches USB out when the regulator is fed" if usb and regs else ""
        results.append(Result(subject, "regulated rail", OK,
                              f"No supplies back-feed each other on the {reg:g} V rail ({title(rail + regs)}){how}."))
    return results

def booster_outputs(system: ls.System, ident: str) -> List[ls.Link]:
    """The links that are track outputs of ``ident``: every DCC link out of it, every other power link out of
    it with a trip current recorded (its net is missing or wrong) or with no net into a track section, and, at a
    device recorded dcc_source = true, every DCC link into it (recorded the wrong way round)."""
    outs = [l for l in _outgoing_power(system, ident) if l.elec.net == "dcc" or l.elec.trip_a is not None
            or (_untagged(l) and system.devices[l.dst].kind == "track")]
    if system.devices[ident].elec.dcc_source:
        outs += [l for l in _incoming_power(system, ident) if l.elec.net == "dcc"]
    return outs


def supply_demand(system: ls.System, supply: ls.Device) -> Tuple[float, int, bool, List[str]]:
    """What ``supply`` must give with every booster output it feeds at its trip current and every other load at
    its running current: (known amps, booster outputs, True when two output links of one booster record no
    output terminal and so count apart, facts that are missing). A device's own draw is counted once, however
    many links feed it; a load's feed that records its running current is added as recorded. A booster behind an e-stop or fuse block counts, also one that is itself recorded as a supply;
    a running current on the way to a booster does not replace its trips. Behind another supply (a buck, say) the
    trips cannot be converted to this one, so a booster there is a missing fact."""
    def makes_track_power(ident: str) -> bool:
        return _booster_source(system, ident) or bool(booster_outputs(system, ident))

    def reaches_booster(ident: str, tried: Set[str]) -> bool:
        if ident in tried:
            return False
        tried.add(ident)
        return makes_track_power(ident) or any(reaches_booster(l.dst, tried) for l in _outgoing_power(system, ident))

    total, trips, missing = 0.0, {}, []
    apart: Dict[str, int] = {}
    todo, seen = [supply.id], set()
    while todo:
        device = system.devices[todo.pop()]
        if device.id in seen:
            continue
        seen.add(device.id)
        outputs, outs = booster_outputs(system, device.id), _outgoing_power(system, device.id)
        if device.id != supply.id:
            if device.elec.draw_a is not None:
                total += device.elec.draw_a
            elif device.kind != "power" or not outs or makes_track_power(device.id):
                missing.append(f"{device.title}: its own worst-case draw (draw_a)")
        for out in outputs:
            trips.setdefault(output_identity(out), out)
            if out.elec.net != "dcc":
                missing += _net_fact(system, out) if _untagged(out) else _need(system, out, [
                    f"net: a trip current (trip_a) is recorded on a {out.elec.net} link; correct the net to dcc, or "
                    "remove trip_a"])
            if not out.elec.output:
                apart[device.id] = apart.get(device.id, 0) + 1
        if _booster_source(system, device.id) and not outputs:
            missing.append(f"{device.title}: its track outputs (dcc links out of it, each with trip_a)")
        for out in outs:
            if any(out is l for l in outputs):
                continue
            behind = reaches_booster(out.dst, set())
            if _untagged(out) and makes_track_power(device.id):
                missing += _net_fact(system, out)
            elif _is_supply(system.devices[out.dst]) and not makes_track_power(out.dst):
                amps, lack = link_current(system, out)
                total += amps or 0.0
                missing += lack
                if behind:
                    missing.append(f"{describe(system, out)}: the current {system.devices[out.dst].title} takes with "
                                   "the booster behind it at its trip current (not worked out through another supply)")
            elif out.elec.current_a is not None and not behind:
                total += out.elec.current_a
            else:
                todo.append(out.dst)
    for out in trips.values():
        if out.elec.trip_a is None:
            missing += _need(system, out, ["the output's trip current (trip_a)"])
        else:
            total += out.elec.trip_a
    return total, len(trips), any(n > 1 for n in apart.values()), list(dict.fromkeys(missing))


def _rated_mains_side(system: ls.System, ident: str) -> List[ls.Device]:
    """The rated sources (a transformer, say) behind the ac links into ``ident``. Unrated mains is not one."""
    found: List[ls.Device] = []
    todo, seen = [l.src for l in _power_in(system, ident) if l.elec.net == "ac"], {ident}
    while todo:
        node = todo.pop()
        if node in seen:
            continue
        seen.add(node)
        if _is_supply(system.devices[node]):
            found.append(system.devices[node])
        else:
            todo += [l.src for l in _power_in(system, node)]
    return found


def supplies_above(system: ls.System, supplies: Sequence[ls.Device]) -> List[str]:
    """One missing fact for every supply that feeds another one, at any depth above ``supplies``: what the lower
    supply takes with the boosters behind it at their trips is not worked out here (its efficiency is not
    recorded), so the upper supply is never known to be enough (D-001)."""
    facts: List[str] = []
    todo, seen = list(supplies), {s.id for s in supplies}
    while todo:
        lower = todo.pop(0)
        for up in _incoming_power(system, lower.id):
            if _untagged(up):
                facts += _need(system, up, ["net (dc, or ac if it is mains)"])
        rated = _rated_mains_side(system, lower.id)
        above = upstream_supplies(system, lower.id) + rated
        if not above and _incoming_power(system, lower.id):
            facts.append(f"{lower.title}: the supply that feeds it (the power links into it form a loop)")
        for upper in above:
            facts.append(f"{upper.title}: the current {lower.title} takes from it with every booster behind it at its "
                         "trip current (not worked out through another supply: compare it with the rating by hand"
                         + (f"; if {upper.title} is the mains, record no supply_v or supply_a on it)" if upper in rated else ")"))
            if upper.id not in seen:
                seen.add(upper.id)
                todo.append(upper)
    return facts


def check_trip_vs_supply(system: ls.System, link: ls.Link) -> Optional[Result]:
    """A supply weaker than the booster's trip current sags before the booster sees a short, so the
    short is never detected (DCC-EX guidance: lower the trip to about 90% of the supply). The trip is taken
    with everything else on that supply (supply_demand): two outputs that each fit may not fit together. A supply
    that is fed by another supply never reads OK here (supplies_above)."""
    if link.elec.trip_a is None:
        return None
    subject = describe(system, link)
    supplies = upstream_supplies(system, link.src)
    if not supplies:
        return Result(subject, "supply vs trip current", CANNOT, "No supply found upstream of this output.",
                      [f"{system.devices[link.src].title}: the power link from its supply"])
    for supply in supplies:
        if supply.kind == "track":
            return Result(subject, "supply vs trip current", CANNOT,
                          f"{supply.title} is a track section, yet it is recorded as feeding this output: a DCC link is "
                          "probably recorded the wrong way round.",
                          [f"{supply.title}: the direction of its DCC link, and dcc_source on the booster"])
        if supply.elec.supply_a is None:
            return Result(subject, "supply vs trip current", CANNOT,
                          f"{_amps(link.elec.trip_a)} trip: needs the rating of {supply.title}.",
                          [f"{supply.title}: current rating (supply_a)"])
        if supply.elec.supply_a < link.elec.trip_a:
            return Result(subject, "supply vs trip current", WARN,
                          f"{supply.title} is rated {_amps(supply.elec.supply_a)}, under the {_amps(link.elec.trip_a)} "
                          f"trip: a short may sag the supply instead of tripping. Lower the trip to about "
                          f"{_amps(0.9 * supply.elec.supply_a)} (90% of the supply) or fit a bigger supply.")
    unknown: List[str] = []
    for supply in supplies:
        total, outputs, apart, missing = supply_demand(system, supply)
        if total > supply.elec.supply_a + 1e-9:
            count = "1 booster output" if outputs == 1 else f"{outputs} booster outputs"
            note = " Output links with no output terminal recorded (output) count as separate outputs." if apart else ""
            return Result(subject, "supply vs trip current", WARN,
                          f"{supply.title} is rated {_amps(supply.elec.supply_a)}, but it feeds {count}: at the trip "
                          f"current, with its other recorded loads, that is {_amps(total)}, and no output trips for "
                          f"it. Lower the trips or fit a bigger supply.{note}")
        unknown += missing
    unknown += supplies_above(system, supplies)
    if unknown:
        return Result(subject, "supply vs trip current", CANNOT,
                      f"{_amps(link.elec.trip_a)} trip alone is within the supply's rating; everything else on the "
                      "supply must be added.", list(dict.fromkeys(unknown)))
    return Result(subject, "supply vs trip current", OK,
                  f"{_amps(link.elec.trip_a)} trip, with everything else recorded on the supply, is within its rating.")


def run_checks(system: ls.System, source: str = "", settings: Optional[Mapping[str, object]] = None,
               settings_source: str = "") -> Report:
    """Every check over ``system``. ``settings`` (name: value), merged with the defaults, are used for
    this run only; without them the settings in use (use_settings, or the defaults) apply. A setting
    stricter than its recommended range gets a WARN on the report (render_text lists FAILs above it);
    a looser one is refused before the run (D-578)."""
    with settings_in_use(settings, settings_source):
        from services.pi_services import cirkitt_usb     # here, not at the top: it imports this module
        bare = cirkitt_usb.bare_links(system)
        report = _run_checks(system, source, bare)
    report.results.extend(cirkitt_usb.system_rows(system, bare))
    return report


def _run_checks(system: ls.System, source: str, bare: Sequence[tuple]) -> Report:
    results: List[Result] = settings_results()
    mains, unsure = mains_sides(system)
    checks = (check_net, check_wire_current, check_voltage_drop, check_short, check_trip_vs_wire,
              check_fuse, check_led, check_trip_vs_supply)
    for link in system.links:
        mixed = check_mixed_net(system, link)
        if mixed is not None:
            results.append(mixed)
        reason = mains_reason(system, link, mains)
        if reason:
            # Mains by net, place or volts, any kind (D-612 F6): no row reads OK. A link that is mains by
            # place or volts, or a non-power ac link, still runs its checks and keeps its WARN and FAIL rows.
            if not (link.kind == "power" and link.elec.net == "ac"):
                for check in checks:
                    result = check(system, link)
                    if result is not None and result.verdict in (FAIL, WARN):
                        results.append(result)
            results.append(Result(describe(system, link), "mains", SKIP, mains_text(reason)))
            continue
        why, need = mains_doubt(system, link, (mains, unsure))
        if need:
            # It may be mains (D-612 review M2): its checks run, no row reads OK, and it asks for its voltage.
            for check in checks:
                result = check(system, link)
                if result is not None and result.verdict != OK:
                    results.append(result)
            results.append(Result(describe(system, link), "mains side", CANNOT, why, need))
            continue
        for check in checks:
            result = check(system, link)
            if result is not None:
                results.append(result)
    for device in system.devices.values():
        result = check_supply(system, device)
        if result is not None:
            results.append(result)
        results += check_regulator(system, device, bare)
    return Report(source, results, active_settings(), _active_source)


# -- rows about a device rest on its links (#261 Z261-1) ----------------------------------------
# This section sits here, below the checks it wraps and the run that calls them, and gives check_supply,
# check_regulator and check_trip_vs_supply their final meaning by taking over their names, so that the
# functions above keep the text main has: main changed them after this branch left it, and a change inside
# their lines would not merge.

Sides = Tuple[Set[str], Set[str]]


def link_held(system: ls.System, link: ls.Link, sides: Sides) -> List[str]:
    """Why no row that rests on ``link`` may read OK, as facts for a CANNOT CHECK row: the link is mains
    (mains_reason: its own rows are NOT CHECKED) or may be (mains_doubt: its own rows are CANNOT CHECK, and
    these are the same facts). [] when the link is neither."""
    reason = mains_reason(system, link, sides[0])
    if reason:
        return [f"{describe(system, link)}: this link is mains ({reason}), which is outside these checks"]
    return mains_doubt(system, link, sides)[1]


def held_back(row: Result, facts: Sequence[str], what: str) -> Result:
    """``row`` when it does not read OK or no link it rests on is held (``facts`` empty); else the same row as
    CANNOT CHECK naming those facts. FAIL, WARN and CANNOT CHECK rows are never changed."""
    if row.verdict != OK or not facts:
        return row
    return Result(row.subject, row.check, CANNOT,
                  f"{row.text.rstrip('.')}. Not read as OK: {what} mains or may be mains (see that link's own rows).",
                  list(row.missing) + [f for f in dict.fromkeys(facts) if f not in row.missing])


_supply_row, _regulator_rows, _trip_row = check_supply, check_regulator, check_trip_vs_supply


def check_supply(system: ls.System, device: ls.Device, *, sides: Optional[Sides] = None) -> Optional[Result]:   # noqa: F811
    """The loads on a supply against its rating (the check_supply above). Its OK row is held back (held_back)
    when a power link out of the supply is mains or may be, links tagged ac included: the total then rests on a
    link these checks do not vouch for, or leaves a mains load out."""
    row = _supply_row(system, device)
    if row is None or row.verdict != OK:
        return row
    sides = mains_sides(system) if sides is None else sides
    facts = [f for l in _power_out(system, device.id) for f in link_held(system, l, sides)]
    return held_back(row, facts, "a power link out of this supply is")


def check_regulator(system: ls.System, device: ls.Device, bare: Optional[Sequence[tuple]] = None, *,           # noqa: F811
                    sides: Optional[Sides] = None) -> List[Result]:
    """A board's regulator rows (the check_regulator above), with every OK row that rests on a held link held
    back (held_back): a power link into the board, links tagged ac included, that is mains by its place or
    volts or may be mains (link_held). A row rests on the held links when the same check on the system without
    them does not give the same row: the regulator input, heat, current and rail voltage rows of a held feed.
    The regulated rail row rests on every power link into the board. FAIL, WARN and CANNOT CHECK rows stay as
    they are, and so do the rows of a feed that is not held (a dc link straight from a supply recording a low
    supply_v, whose own rows are checked too).
    ``bare`` (the USB links with no isolator, read once for a whole run) belongs to the check above and is passed on to
    it by name; ``sides`` (the mains sets) is keyword-only, so that neither list can be taken for the other (#261 S1)."""
    rows = _regulator_rows(system, device, bare=bare)
    if not any(row.verdict == OK for row in rows):
        return rows
    sides = mains_sides(system) if sides is None else sides
    held = [(l, link_held(system, l, sides)) for l in power_feeds(system, device.id)]
    facts = [f for _l, why in held for f in why]
    if not facts:
        return rows
    gone = {id(l) for l, why in held if why}
    without = replace(system, links=tuple(l for l in system.links if id(l) not in gone))
    same = [(r.check, r.text) for r in _regulator_rows(without, device, bare=bare) if r.verdict == OK and r.check != "regulated rail"]
    out: List[Result] = []
    for row in rows:
        if row.verdict == OK and (row.check, row.text) in same:
            same.remove((row.check, row.text))             # it reads the same without the held links
            out.append(row)
        else:
            out.append(held_back(row, facts, "a power link into the board is"))
    return out


def _links_on_supply(system: ls.System, ident: str) -> List[ls.Link]:
    """Every power link that takes its current from supply ``ident``, links tagged ac included: out of it and out of
    every device behind it, down to the next supply (whose own outputs are not this one's load)."""
    found: List[ls.Link] = []
    todo, seen = [ident], set()
    while todo:
        node = todo.pop()
        if node in seen or (node != ident and _is_supply(system.devices[node])):
            continue
        seen.add(node)
        outs = _power_out(system, node)
        found += outs
        todo += [l.dst for l in outs]
    return found


def check_trip_vs_supply(system: ls.System, link: ls.Link, *, sides: Optional[Sides] = None) -> Optional[Result]:   # noqa: F811
    """A booster's trip against its supply (the check_trip_vs_supply above, #278), with its OK row held back
    (held_back) when any power link that takes its current from that supply is mains or may be, links tagged ac
    included: the row says that everything else on the supply is counted, and such a load is left out of the sum or
    rests on a link these checks do not vouch for. FAIL, WARN and CANNOT CHECK rows stay as they are."""
    row = _trip_row(system, link)
    if row is None or row.verdict != OK:
        return row
    sides = mains_sides(system) if sides is None else sides
    facts = [f for supply in upstream_supplies(system, link.src) for l in _links_on_supply(system, supply.id)
             for f in link_held(system, l, sides)]
    return held_back(row, facts, "a power link on this supply is")


# -- output -----------------------------------------------------------------------------------

def settings_line(report: Report) -> str:
    return describe_settings(report.settings, report.settings_source)


def describe_settings(values: Mapping[str, float], source: str) -> str:
    """One line naming the thresholds in use: the defaults, or what was changed and where."""
    changed = [f"{s.name} = {values[s.name]:g} (default {s.default:g})" for s in SETTINGS
               if values[s.name] != s.default]
    if not changed:
        return "Thresholds: the default settings (docs/cirkitt-designer.md 9.5, adjustable per D-334)."
    return f"Thresholds: settings from {source}, changed: " + "; ".join(changed) + "."


def render_text(report: Report) -> str:
    lines = [f"cirKITT Designer: gauge and load checks for {report.source}",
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
                       "settings_source": report.settings_source,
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
    try:
        values, settings_source = settings_for_run(args.settings)     # applied to this run only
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
    report = run_checks(system, source, settings=values, settings_source=settings_source)
    sys.stdout.write(render_json(report) if args.json else render_text(report))
    return 1 if report.count(FAIL) else 0


if __name__ == "__main__":
    sys.exit(main())
