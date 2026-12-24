"""CROR signal aspects for KITT: the lamp table and the aspect choice (docs/cror-signals.md).

SAFETY. This module is the reference model of when a signal may show anything other than 439 Stop
(docs/cror-signals.md Parts 3 and 4). Trains and people driving by hand must obey the signals (D-626), so
the aspect chosen here is meant to gate movement too. That gate and the hand-drive speed cap are designed in
docs/cror-signals.md 3.9 (D-635: hand driving only from the Pi's Throttle, which refuses a speed above the
cap) and are not built here: this module only chooses aspects. It is not the live source of
aspects: on the layout EX-RAIL on the CSB1 chooses every aspect and sends it as a DCC signal packet, and the
turnout controller shows it after its own checks (D-001, D-228, D-320). The tests here prove the rules; a
later PR generates the EX-RAIL code from them. Nothing here sends a command, opens a port or drives a lamp: it takes readings and
returns an aspect.

The rules, in short:

- 439 Stop unless every proceed need is known, fresh and met: the route is requested and reserved for
  this move, every turnout on it is lined (sensed, D-249) in the wanted position, IR clear and route
  locked, every block up to the next signal is known clear, every district on the route is known live
  (D-412), and no conflicting signal is off.
- Stale, missing, unknown, unrecognised or future-dated input counts as not met. Unknown counts as
  occupied (D-001), fouled (IR rule) and dead (D-412).
- With every need met, the aspect comes from the route's speed (normal or Slow) and from what the next
  signal shows (table ``_TABLE``): 405, 409, 411, 431, 434 or 435.
- 438 Take or Leave Siding replaces 431 or 435 only, with a fresh special-instruction authorisation for
  this signal and every proceed need met. A route into a beer zone shows only 439 or 438, and there 438
  replaces any Slow aspect (D-649, D-669).
- A route through a beer zone arm, into the zone or out of it, also needs the zone node's fresh proof of the
  arm and the dead section (docs/cror-signals.md 3.2 row 11). That proof is necessary, never sufficient.
- The next signal's aspect is the more restrictive of what EX-RAIL set and what its controller reports
  shown; either one missing or stale counts as Stop.
- 436 Restricting and 437 Stop and Proceed are never chosen: nothing automatic enters an occupied block
  (D-001), and the developer exception X13 is not built.

Pure functions: no I/O, no clock (the caller passes ``now``), no device. Python 3.11. Standard library
only.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, Mapping, Optional, Tuple

# -- lamps and the aspect table ------------------------------------------------------------------

RED, YELLOW, GREEN = "R", "Y", "G"
COLOURS = (RED, YELLOW, GREEN)
HEADS = 3   # every KITT signal location: three heads, each with a red, a yellow and a green lamp


@dataclass(frozen=True)
class Lamp:
    """The one lit lamp of a head."""

    colour: str
    flashing: bool = False

    def __str__(self) -> str:
        return ("f" if self.flashing else "") + self.colour


@dataclass(frozen=True)
class Aspect:
    """A CROR aspect in its three-head form (docs/cror-signals.md 1.3, CROR version of January 28, 2025)."""

    rule: str
    name: str
    heads: Tuple[Lamp, Lamp, Lamp]
    dv: bool          # needs the DV plate or the lit DV marker
    used: bool        # chosen by KITT's logic (Part 3); False: covered in Part 1, never chosen

    @property
    def lamps(self) -> str:
        return "/".join(str(h) for h in self.heads)


def _heads(spec: str) -> Tuple[Lamp, Lamp, Lamp]:
    parts = spec.split("/")
    if len(parts) != HEADS:
        raise ValueError(f"{spec!r}: a KITT signal has {HEADS} heads")
    lamps = []
    for part in parts:
        flashing = part.startswith("f")
        colour = part[1:] if flashing else part
        if colour not in COLOURS:
            raise ValueError(f"{spec!r}: unknown lamp {part!r}")
        lamps.append(Lamp(colour, flashing))
    return (lamps[0], lamps[1], lamps[2])


# rule, name, three-head lamps, DV plate, used by KITT. First read from the CC BY 4.0 chart by Signalfanjack
# (Wikimedia Commons), then checked against the CROR, version of January 28, 2025 (D-614), which changed 438
# to R/R/fR. Open there: whether 425A's yellow flashes. 437 and 440 have no three-head colour-light form and
# are not in this table (docs/cror-signals.md 2.1).
_TABLE_ROWS = (
    ("405", "Clear", "G/R/R", False, True),
    ("406", "Clear to Limited", "Y/fG/R", False, False),
    ("407", "Clear to Medium", "Y/G/R", False, False),
    ("408", "Clear to Diverging", "Y/Y/R", True, False),
    ("409", "Clear to Slow", "Y/Y/R", False, True),
    ("410", "Clear to Restricting", "Y/R/fR", False, False),
    ("411", "Clear to Stop", "Y/R/R", False, True),
    ("412", "Advance Clear to Limited", "fY/fG/R", False, False),
    ("413", "Advance Clear to Medium", "fY/G/R", False, False),
    ("414", "Advance Clear to Slow", "fY/Y/R", False, False),
    ("414A", "Advance Clear to Diverging", "fY/Y/R", True, False),
    ("415", "Advance Clear to Stop", "fY/R/R", False, False),
    ("416", "Limited to Clear", "R/fG/R", False, False),
    ("417", "Limited to Limited", "R/fG/fG", False, False),
    ("418", "Limited to Medium", "R/fG/G", False, False),
    ("419", "Limited to Slow", "R/fG/fY", False, False),
    ("419A", "Limited to Diverging", "R/fG/fY", True, False),
    ("420", "Limited to Restricting", "R/fY/fR", False, False),
    ("421", "Limited to Stop", "R/fY/R", False, False),
    ("422", "Medium to Clear", "R/G/R", False, False),
    ("423", "Medium to Limited", "R/G/fG", False, False),
    ("424", "Medium to Medium", "R/G/G", False, False),
    ("425", "Medium to Slow", "R/G/fY", False, False),
    ("425A", "Medium to Diverging", "R/G/fY", True, False),
    ("426", "Medium to Restricting", "R/Y/fR", False, False),
    ("427", "Medium to Stop", "R/Y/R", False, False),
    ("428", "Diverging to Clear", "R/R/G", True, False),
    ("429", "Diverging to Stop", "R/R/fY", True, False),
    ("430", "Diverging", "R/R/Y", True, False),
    ("431", "Slow to Clear", "R/R/G", False, True),
    ("432", "Slow to Limited", "R/fY/fG", False, False),
    ("432A", "Diverging to Limited", "R/fY/fG", True, False),
    ("433", "Slow to Medium", "R/fY/G", False, False),
    ("433A", "Diverging to Medium", "R/fY/G", True, False),
    ("434", "Slow to Slow", "R/fY/fY", False, True),
    ("434A", "Diverging to Diverging", "R/fY/fY", True, False),
    ("435", "Slow to Stop", "R/R/fY", False, True),
    ("436", "Restricting", "R/R/Y", False, False),
    ("438", "Take or Leave Siding or Other Track", "R/R/fR", False, True),
    ("439", "Stop", "R/R/R", False, True),
)

ASPECTS: Dict[str, Aspect] = {
    rule: Aspect(rule, name, _heads(spec), dv, used) for rule, name, spec, dv, used in _TABLE_ROWS
}

STOP = "439"


def lamps(rule: str) -> Tuple[Lamp, Lamp, Lamp]:
    """The three lit lamps of ``rule``; an unknown rule gives Stop's lamps (dark or unknown is Stop)."""
    aspect = ASPECTS.get(rule) if type(rule) is str else None
    return (aspect or ASPECTS[STOP]).heads


# -- the next signal -----------------------------------------------------------------------------

NEXT_CLEAR = "next_clear"   # the next signal is passed at the route's normal speed
NEXT_SLOW = "next_slow"     # the next signal is passed at Slow speed
NEXT_STOP = "next_stop"     # the next signal must be approached prepared to stop

_NEXT_CLASS = {
    "405": NEXT_CLEAR, "409": NEXT_CLEAR, "411": NEXT_CLEAR,
    "431": NEXT_SLOW, "434": NEXT_SLOW, "435": NEXT_SLOW,
}
_RESTRICTIVENESS = {NEXT_CLEAR: 0, NEXT_SLOW: 1, NEXT_STOP: 2}


def next_class(rule: Optional[str]) -> str:
    """How a train must approach a signal showing ``rule``. Anything not listed, including 436, 438,
    439, a dark or unknown signal and an aspect KITT never chooses, counts as Stop."""
    if type(rule) is not str:
        return NEXT_STOP
    return _NEXT_CLASS.get(rule, NEXT_STOP)


def more_restrictive(*classes: str) -> str:
    """The most restrictive of several next-signal classes. No class, or an unknown one, is Stop."""
    if not classes:
        return NEXT_STOP
    best = NEXT_CLEAR
    for cls in classes:
        if type(cls) is not str or cls not in _RESTRICTIVENESS:
            return NEXT_STOP
        if _RESTRICTIVENESS[cls] > _RESTRICTIVENESS[best]:
            best = cls
    return best


# -- inputs --------------------------------------------------------------------------------------

NORMAL, SLOW = "normal", "slow"                 # route speed through the turnouts this signal governs
STRAIGHT, DIVERGING = "straight", "diverging"   # turnout positions
CLEAR, OCCUPIED, FOULED, UNKNOWN = "clear", "occupied", "fouled", "unknown"
LOCKED, LIVE, RESERVED, NONE, AUTHORISED = "locked", "live", "reserved", "none", "authorised"
PROVEN = "proven"   # a beer zone arm and its dead section (docs/cror-signals.md 3.2 row 11)


@dataclass(frozen=True)
class Reading:
    """One input: its value and when it was measured (seconds on the caller's monotonic clock).

    ``at`` is the time of the measurement at its source (the detector, the point contacts, the IR
    beam), not the time a report about it was written."""

    value: Optional[str]
    at: Optional[float]


MISSING = Reading(None, None)


@dataclass(frozen=True)
class MaxAge:
    """Oldest acceptable age of each kind of input, in seconds (docs/cror-signals.md 3.4)."""

    turnout: float = 2.5     # lined position, IR foul state, route lock
    block: float = 2.0       # occupancy, from the detector's reading
    district: float = 1.0    # DCC presence on the district (D-412)
    reservation: float = 2.5
    next_signal: float = 2.5
    special: float = 2.5     # a 438 special-instruction authorisation
    zone_arm: float = 2.5    # the zone node's arm and dead section proof (3.2 row 11)
    future_tolerance: float = 0.5   # a reading this far in the future is a clock fault: not fresh
                                    # (capped at MAX_FUTURE)


@dataclass(frozen=True)
class TurnoutInput:
    turnout: str
    wanted: str                 # STRAIGHT or DIVERGING
    lined: Reading = MISSING    # sensed position: STRAIGHT, DIVERGING or UNKNOWN (D-249: sensed, positive)
    foul: Reading = MISSING     # IR foul check: CLEAR, FOULED or UNKNOWN
    lock: Reading = MISSING     # route lock for this route: LOCKED, or anything else


@dataclass(frozen=True)
class BlockInput:
    block: str
    occupancy: Reading = MISSING    # CLEAR, OCCUPIED or UNKNOWN
    district: Reading = MISSING     # LIVE when the block's district has fresh DCC presence (D-412)


@dataclass(frozen=True)
class SignalInputs:
    """Everything the choice for one signal needs (docs/cror-signals.md 3.2)."""

    signal: str
    route_requested: bool = False
    speed: str = NORMAL                          # NORMAL or SLOW
    turnouts: Tuple[TurnoutInput, ...] = ()      # every turnout from this signal to the next, in the
                                                 # order a train meets them: the first is the signal's own
    blocks: Tuple[BlockInput, ...] = ()          # every block to the next signal (the overlap past
                                                 # it is held by EX-RAIL's RESERVE: ``reservation``)
    reservation: Reading = MISSING               # RESERVED: route and blocks reserved for this move
    conflicts: Reading = MISSING                 # NONE: no conflicting or opposing signal is off Stop
    next_set: Reading = MISSING                  # the aspect EX-RAIL set for the next signal
    next_reported: Reading = MISSING             # the aspect the next signal's controller reports shown
    special_438: Reading = MISSING               # AUTHORISED: show 438 here (special instruction)
    zone_entrance: bool = False                  # this route leads into a beer zone: only 439 or 438 (D-649);
                                                 # the signal's other routes are not limited (D-669)
    through_zone_arm: bool = False               # this route passes a beer zone arm, entry or exit
    zone_arm: Reading = MISSING                  # PROVEN: the zone node's frame says the arm is proven up and
                                                 # authorised for this route and loco, and the dead section is
                                                 # fed for this train; timed at the zone node's measurement
                                                 # (3.2 row 11). The arm's position alone is never proof (D-662).
                                                 # A route past more than one arm: PROVEN only when every arm and
                                                 # section on it is, each by a reading that is itself fresh
                                                 # and not future-dated; timed at the oldest of them


@dataclass(frozen=True)
class Decision:
    signal: str
    aspect: str
    reasons: Tuple[str, ...] = field(default=())   # why 439, empty when a proceed aspect is chosen

    @property
    def proceed(self) -> bool:
        return self.aspect != STOP


# -- the choice ----------------------------------------------------------------------------------

_TABLE = {
    (NORMAL, NEXT_CLEAR): "405",
    (NORMAL, NEXT_SLOW): "409",
    (NORMAL, NEXT_STOP): "411",
    (SLOW, NEXT_CLEAR): "431",
    (SLOW, NEXT_SLOW): "434",
    (SLOW, NEXT_STOP): "435",
}


def _number(x) -> bool:
    """A finite int or float; bool is refused (True is an int in Python)."""
    return type(x) in (int, float) and math.isfinite(x)


MAX_LIMIT = 10.0   # no age limit or window may exceed this (KITT LINK's own report limit)
MAX_FUTURE = 1.0   # the future tolerance may not exceed this


def _limit(x) -> bool:
    return _number(x) and 0 <= x <= MAX_LIMIT


def _fresh(reading: Reading, now: float, max_age: float, tolerance: float) -> bool:
    if not isinstance(reading, Reading) or type(reading.value) is not str or not _number(reading.at):
        return False
    if not (_number(now) and _limit(max_age) and _limit(tolerance)):
        return False
    age = now - reading.at
    return -tolerance <= age <= max_age


def _value(reading: Reading, now: float, max_age: float, tolerance: float) -> Optional[str]:
    """The reading's value (an exact str) if fresh, else None (stale or missing counts as unknown)."""
    return reading.value if _fresh(reading, now, max_age, tolerance) else None


def choose(inputs: SignalInputs, now: float, max_age: MaxAge = MaxAge()) -> Decision:
    """Choose the aspect for one signal. Returns 439 with reasons unless every proceed need is met.
    Malformed input gives 439 with a reason, not an exception."""
    if type(inputs) is not SignalInputs:
        return Decision(str(getattr(inputs, "signal", "?")), STOP, ("inputs not valid",))
    if type(max_age) is not MaxAge:
        return Decision(inputs.signal, STOP, ("age limits not valid",))
    if not _number(now):
        return Decision(inputs.signal, STOP, ("clock not valid",))
    if not all(_limit(getattr(max_age, f)) for f in
               ("turnout", "block", "district", "reservation", "next_signal", "special", "zone_arm",
                "future_tolerance")):
        return Decision(inputs.signal, STOP, ("age limits not valid",))
    if max_age.future_tolerance > MAX_FUTURE:
        return Decision(inputs.signal, STOP, ("future tolerance above its cap",))
    tol = max_age.future_tolerance
    reasons = []

    if not (type(inputs.turnouts) is tuple and all(
            isinstance(t, TurnoutInput) and type(t.turnout) is str for t in inputs.turnouts)):
        return Decision(inputs.signal, STOP, ("turnout inputs not valid",))
    if not (type(inputs.blocks) is tuple and all(
            isinstance(b, BlockInput) and type(b.block) is str for b in inputs.blocks)):
        return Decision(inputs.signal, STOP, ("block inputs not valid",))

    if inputs.route_requested is not True:
        reasons.append("no route requested")
    if type(inputs.speed) is not str or inputs.speed not in (NORMAL, SLOW):
        reasons.append(f"route speed {inputs.speed!r} not known")
    if not inputs.blocks:
        reasons.append("route has no blocks")
    if not inputs.turnouts:
        # Every KITT signal stands at a turnout (docs/cror-signals.md 2.3); block signals between
        # turnouts wait for Q10.
        reasons.append("route has no turnouts")
    names = [t.turnout for t in inputs.turnouts]
    if len(set(names)) != len(names):
        reasons.append("a turnout is listed twice on the route")

    for t in inputs.turnouts:
        if type(t.wanted) is not str or t.wanted not in (STRAIGHT, DIVERGING):
            reasons.append(f"{t.turnout}: wanted position {t.wanted!r} not known")
            continue
        lined = _value(t.lined, now, max_age.turnout, tol)
        if lined != t.wanted:
            reasons.append(f"{t.turnout}: not lined {t.wanted} ({lined or 'unknown or stale'})")
        foul = _value(t.foul, now, max_age.turnout, tol)
        if foul != CLEAR:
            reasons.append(f"{t.turnout}: IR {foul or 'unknown or stale'}")
        lock = _value(t.lock, now, max_age.turnout, tol)
        if lock != LOCKED:
            reasons.append(f"{t.turnout}: route lock {lock or 'unknown or stale'}")
    derived = SLOW if any(t.wanted == DIVERGING for t in inputs.turnouts) else NORMAL
    if inputs.speed != derived:
        reasons.append(f"route speed {inputs.speed!r} does not match its turnouts ({derived})")

    for b in inputs.blocks:
        occupancy = _value(b.occupancy, now, max_age.block, tol)
        if occupancy != CLEAR:
            reasons.append(f"{b.block}: {occupancy or 'unknown or stale'}")
        district = _value(b.district, now, max_age.district, tol)
        if district != LIVE:
            reasons.append(f"{b.block}: district {district or 'unknown or stale'}")

    if _value(inputs.reservation, now, max_age.reservation, tol) != RESERVED:
        reasons.append("route not reserved for this move")
    if _value(inputs.conflicts, now, max_age.reservation, tol) != NONE:
        reasons.append("a conflicting signal may be off")

    # Need 11 (docs/cror-signals.md 3.2 row 11): a route into a beer zone, or through a zone arm either way, needs
    # the arm and its dead section proven. Necessary, never sufficient: it lifts no other need, and the 438
    # authority does not stand in for it.
    if inputs.through_zone_arm is not True and inputs.through_zone_arm is not False:
        reasons.append("through_zone_arm must be True or False")
    if inputs.zone_entrance is not False or inputs.through_zone_arm is not False:
        arm = _value(inputs.zone_arm, now, max_age.zone_arm, tol)
        if arm != PROVEN:
            reasons.append(f"zone arm {arm or 'unknown or stale'}")

    if reasons:
        return Decision(inputs.signal, STOP, tuple(reasons))

    nxt = more_restrictive(next_class(_value(inputs.next_set, now, max_age.next_signal, tol)),
                           next_class(_value(inputs.next_reported, now, max_age.next_signal, tol)))
    aspect = _TABLE[(inputs.speed, nxt)]
    # 438 replaces the Slow aspects 431 and 435 (SI-1 and SI-3, 3.6); on a route into a beer zone it replaces
    # any Slow aspect, 434 included, since that route shows only 439 or 438 (D-649).
    # 438 only where the route leaves the signal's own turnout by the diverging leg, as each beer siding
    # does (docs/cror-signals.md 3.6); the first turnout of a route is the signal's own.
    authorised = (inputs.turnouts[0].wanted == DIVERGING
                  and _value(inputs.special_438, now, max_age.special, tol) == AUTHORISED)
    if inputs.zone_entrance is not False:
        # D-649: the signal into a beer zone shows only 439 or 438. The limit is per route (D-669): the entrance
        # turnout's facing signal shows its normal aspects on its other routes (docs/cror-signals.md 3.10).
        if inputs.zone_entrance is True and authorised and speed_of(aspect) == SLOW:
            return Decision(inputs.signal, "438")
        return Decision(inputs.signal, STOP, ("a route into a beer zone shows only 439 or 438 (D-649)",))
    if aspect in ("431", "435") and authorised:
        aspect = "438"
    return Decision(inputs.signal, aspect)


def choose_all(inputs: Mapping[str, SignalInputs], now: float,
               max_age: MaxAge = MaxAge()) -> Dict[str, Decision]:
    """Choose every signal. Each input set already holds its next signal's aspects. Raises TypeError if
    ``inputs`` is not a mapping (a caller with no inputs shows nothing, and a dark signal is Stop)."""
    if not isinstance(inputs, Mapping):
        raise TypeError("choose_all takes a mapping of signal name to SignalInputs")
    return {name: choose(inp, now, max_age) for name, inp in inputs.items()}


# -- the DCC code table (docs/cror-signals.md 4.2) -----------------------------------------------
#
# One extended accessory address per signal location; the packet's aspect value is the code below.
# DCC-EX sends values 0 to 31 only (5 bits), and NMRA S-9.2.1 makes 0 the absolute stop aspect. The
# Diverging family is not coded: each shows the same lamps as its non-DV partner (436 for 430) plus the
# DV marker, which would need its own address and its own node rules first (owner question Q2). The
# numbering is pinned by a test: a change here is a change to docs/cror-signals.md 4.2 and the firmware.

MAX_CODE = 31
CODES: Dict[int, str] = {0: STOP}
for _rule in (r for r, a in ASPECTS.items() if not a.dv and r != STOP):
    CODES[len(CODES)] = _rule
del _rule
RULE_CODES: Dict[str, int] = {rule: code for code, rule in CODES.items()}


def code_of(rule: str) -> int:
    """The DCC code for ``rule``; any rule without a code (a DV aspect, an unknown rule) sends 0, Stop."""
    return RULE_CODES.get(rule, 0) if type(rule) is str else 0


def rule_of(code) -> str:
    """The aspect a controller shows for a received ``code``; anything unknown is Stop."""
    if isinstance(code, bool) or not isinstance(code, int):
        return STOP
    return CODES.get(code, STOP)


# -- the turnout controller's own checks (docs/cror-signals.md 4.3) ------------------------------
#
# Reference for the controller firmware, which is not written yet (the board is not final, D-408, and
# the lamp driver waits for KQ-1). The controller only ever lowers an aspect to 439, never raises one.
#
# Each signal location gets a NodeConfig worked out from its routes (cror_layout): which point positions
# of its own turnout its routes use at each speed, and whether a beer special instruction lets it show
# 438. The controller then refuses any aspect whose speed does not fit the location, or whose speed does
# not fit the points as they are proven, instead of guessing the route from the aspect.

FACING, MAIN_LEG, SIDING_LEG = "F", "M", "S"
KINDS = (FACING, MAIN_LEG, SIDING_LEG)
MOVING, FAULT = "moving", "fault"
# The Clear family, 405 to 415: the train passes the signal at normal speed.
_NORMAL_RULES = frozenset(r for r in ASPECTS if r[:3].isdigit() and 405 <= int(r[:3]) <= 415)


def speed_of(rule: str) -> Optional[str]:
    """NORMAL for the Clear family (405 to 415), SLOW for every other proceed aspect (438 included),
    None for Stop or an unknown rule."""
    if type(rule) is not str or rule not in ASPECTS or rule == STOP:
        return None
    return NORMAL if rule in _NORMAL_RULES else SLOW


@dataclass(frozen=True)
class NodeConfig:
    """What one signal location may show (docs/cror-signals.md 4.3)."""

    kind: str                                   # F, M or S
    positions: Tuple[Tuple[str, str], ...]      # (speed, own-turnout position) pairs its routes use
    si_438: bool = False                        # a beer special instruction applies here (3.6)
    zone_position: Optional[str] = None         # own-points position that leads into a beer zone: there
                                                # only 439 or 438 may show (D-649)


def config_problems(config) -> Tuple[str, ...]:
    """Why ``config`` cannot be used, or () if it can. A pair that no KITT route can have is a problem:
    a normal-speed route over diverging own points (3.2: a route through a diverging turnout is Slow), a
    straight own position at a siding-leg signal, a diverging one at a main-leg signal."""
    if type(config) is not NodeConfig:
        return ("not a NodeConfig",)
    problems = []
    if type(config.kind) is not str or config.kind not in KINDS:
        problems.append(f"signal kind {config.kind!r} not known")
    if config.si_438 is not True and config.si_438 is not False:
        problems.append("si_438 must be True or False")
    if config.zone_position is not None:
        # The controller's zone rule: only at a facing signal, only on its diverging leg (each beer siding leaves
        # its turnout by the diverging leg, 3.6), and only where a route of the signal uses that position. It
        # exists only where no other route of the signal shares that own-points position (3.10).
        if type(config.zone_position) is not str or config.zone_position not in (STRAIGHT, DIVERGING):
            problems.append(f"zone position {config.zone_position!r} not known")
        elif config.zone_position != DIVERGING or config.kind != FACING:
            problems.append("a zone position is only a facing signal's diverging leg")
        elif type(config.positions) is tuple and not any(
                type(pair) is tuple and len(pair) == 2 and pair[1] == config.zone_position
                for pair in config.positions):
            problems.append("no route of this signal uses the zone position")
    if type(config.positions) is not tuple or not config.positions:
        return tuple(problems) + ("no route pairs",)
    for pair in config.positions:
        if not (type(pair) is tuple and len(pair) == 2 and all(type(v) is str for v in pair)):
            problems.append(f"pair {pair!r} not valid")
            continue
        speed, position = pair
        if speed not in (NORMAL, SLOW) or position not in (STRAIGHT, DIVERGING):
            problems.append(f"pair {pair!r} not known")
        elif speed == NORMAL and position == DIVERGING:
            problems.append("a normal-speed route over diverging own points")
        elif config.kind == SIDING_LEG and position == STRAIGHT:
            problems.append("a siding-leg signal with straight own points")
        elif config.kind == MAIN_LEG and position == DIVERGING:
            problems.append("a main-leg signal with diverging own points")
    return tuple(problems)


def node_config(kind: str, routes, si_438: bool = False, zone_position: Optional[str] = None) -> NodeConfig:
    """Build a NodeConfig from ``routes``: (own-turnout position, route speed) pairs, one per route, as
    cror_layout gives them (the first turnout of a route is the signal's own). Raises ValueError on any
    problem ``config_problems`` finds, so a wrong configuration is found before it reaches a controller."""
    pairs = set()
    for position, speed in routes:
        pairs.add((speed, position))
    config = NodeConfig(kind, tuple(sorted(pairs, key=repr)), si_438, zone_position)
    problems = config_problems(config)
    if problems:
        raise ValueError("; ".join(problems))
    return config


@dataclass(frozen=True)
class NodeWindow:
    """How long the controller trusts what it last received or measured, in seconds (4.4)."""

    aspect: float = 2.5      # 2.5 refresh periods of 1 s (test oval)
    district: float = 1.0    # valid decoded DCC packets on its own district (D-412, D-589)
    sensors: float = 0.5     # its own point contacts and IR beams


def node_shows(config: NodeConfig, code: Reading, district: Reading, ir: Reading, points: Reading,
               now: float, window: NodeWindow = NodeWindow()) -> Decision:
    """What a turnout controller shows on one signal of its turnout.

    ``code`` is the last DCC code received for the signal's address and when; ``district`` is LIVE with
    the time of the last valid decoded packet; ``ir`` is the turnout's IR state; ``points`` is the proven
    point position (STRAIGHT, DIVERGING, MOVING, UNKNOWN or FAULT)."""
    kind = config.kind if isinstance(config, NodeConfig) else None
    name = f"node {kind}"
    if config_problems(config):
        return Decision(name, STOP, ("signal configuration not valid",) + config_problems(config))
    if not _number(now):
        return Decision(name, STOP, ("clock not valid",))
    if not all(_limit(getattr(window, f, None)) for f in ("aspect", "district", "sensors")):
        return Decision(name, STOP, ("windows not valid",))
    tol = 0.0
    reasons = []
    received = code.value if (isinstance(code, Reading) and type(code.value) is int and
                              _fresh(Reading("", code.at), now, window.aspect, tol)) else None
    rule = rule_of(received)
    if received is None:
        reasons.append("no fresh aspect")
    elif rule == STOP and received != 0:
        reasons.append(f"code {received!r} not in the table")
    elif rule == STOP:
        reasons.append("Stop sent (code 0)")
    elif not ASPECTS[rule].used:
        reasons.append(f"aspect {rule} is never chosen by KITT")
    elif rule == "438" and config.si_438 is not True:
        reasons.append("438 has no special instruction at this signal")
    elif (rule not in (STOP, "438") and config.zone_position is not None
          and _value(points, now, window.sensors, tol) == config.zone_position):
        reasons.append("points lead into a beer zone: only 439 or 438 (D-649)")
    elif rule == "438" and kind == FACING and _value(points, now, window.sensors, tol) != DIVERGING:
        # a beer siding leaves its turnout by the diverging leg (docs/cror-signals.md 3.6)
        reasons.append("438 at a facing signal needs its points diverging")
    if _value(district, now, window.district, tol) != LIVE:
        reasons.append("district not proven live")
    if _value(ir, now, window.sensors, tol) != CLEAR:
        reasons.append("IR not clear")
    position = _value(points, now, window.sensors, tol)
    speed = speed_of(rule)
    if rule != STOP and speed is None:
        reasons.append(f"aspect {rule} has no speed")
    if speed == NORMAL and position == DIVERGING:
        reasons.append("a normal-speed aspect over diverging points")
    if speed is not None and (speed, position) not in config.positions:
        reasons.append(f"points {position or 'unknown or stale'} do not fit a {speed} route at this signal")
    if reasons:
        return Decision(name, STOP, tuple(reasons))
    return Decision(name, rule)
