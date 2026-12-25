"""cirKITT Designer: checks over each turnout's driver abstraction (scope section 6, backlog item 8).

A turnout in a wiring file (``[[turnout]]``, read by cirkitt_model.parse_turnout) names its driver
(any controller type, D-204), its point position feedback, its actuator's power and its IR foul
sensors. These checks read those facts and give each turnout one row per check:

- ``driver``: the driver type and the controller's output pins. The pin count must suit the type (a
  servo one signal pin, a stall motor or a solenoid pair two); a pin recorded twice, or a pin that
  cannot drive (an input, a power pin, no_connect), FAILs; a passive pin WARNs (it drives only through
  the part behind it). ``other`` is allowed (D-204) and is checked for its pins only. A servo part as
  the actuator of a turnout whose driver_type is not servo WARNs, and its power is checked as a servo's.
- ``point feedback``: D-204 asks for a point position sensor on every turnout and D-567 JQ-4 makes it
  microswitch contacts on the tie-bar side of the linkage (not reeds). Fewer than two separate
  switches (counted by place: the NO and NC pins of one SPDT are one switch) cannot tell the far
  position from mid-travel, which D-001 treats as ambiguous (STOP): FAIL. A contact recorded twice
  also FAILs. A contact whose part is not a confirmed contact part reads CANNOT CHECK.
- ``actuator power``: the actuator is required, and its power is a supply input (power_in, not a
  ground) on the actuator place, else FAIL. A servo (driver_type servo, or a servo part as the
  actuator) is powered only during a move and the Peco over-centre spring holds the blades between
  moves (D-579). A servo on a supply that is always on, or with no spring, FAILs; a switch that is the
  actuator, the controller, or a servo, contact or foul sensor part FAILs; a switched supply with no
  switching place recorded is CANNOT CHECK. The switching part and its pin still need their datasheet
  check before the build (D-579, D-527), so an OK row says so. Supply rules for the other types are
  NOT CHECKED (outside these checks, said in the row).
- ``foul sensor``: the IR foul check comes before any throw (D-001, D-204). The beams are a 38 kHz
  pair, a TSSP4038 receiver and a TSAL6200 emitter (D-416): OK needs a confirmed receiver and a
  confirmed emitter; a place whose part is neither reads CANNOT CHECK. cirKITT models the sensors and
  their wiring; the check itself runs outside cirKITT (scope section 6).
- ``wiring``: each driver pin must reach its own signal pin of the actuator, and each recorded contact
  pin its own input of the controller (the driver's place) that READ_PINS confirms can read it, with
  the contact's other leg on the controller's ground. These nets are checked against what may be on
  them, not against a list of bad pins: a supply or return pin, a pin of a board or supply that may be a
  rail (often typed passive), an output or another turnout's place FAILs, and a pin that is not followed
  (a resistor, a diode, another board's plain input) or a net named as a supply is CANNOT CHECK. A plain
  terminal, whose pins its part file joins, is a wire. A missing wire is CANNOT CHECK.
  The foul beam: each receiver's output sits on its own controller input by the same rule, its supply on
  a steady dc supply output, its ground on the controller's, and the emitter's pins are wired.
- ``double use``: a driver pin, actuator, switch, contact or foul sensor used twice, within one
  turnout or across turnouts, FAILs. A multi-channel switching part placed once and serving two
  turnouts FAILs too (fail-safe: place one per turnout, or confirm it another way).
- The servo supply switch must be a confirmed switching part (SWITCH_PARTS, empty until one passes its
  datasheet check): its output (power_out) on the actuator's power pin, its input (power_in) fed by a
  dc supply output, its control input on one controller output. Anything else on the power pin's net or
  the control input's net FAILs, as it can power the servo round the switch or hold the switch on, or is
  CANNOT CHECK when it is not followed. A part with more than one channel is CANNOT CHECK: the model
  records no channels.
- ``power-up``: D-204 asks that nothing moves at power-up. Not checked here: NOT CHECKED, said in the
  row. ``frog relay``: D-328 asks that the frog relay switches with the points; no frog is modelled yet,
  so NOT CHECKED, said in the row.

Point feedback counts only places whose part is a confirmed contact part. A place in two roles in one
turnout (a contact that is also the driver, say) FAILs the double use row. A placeholder turnout is
marked ``[placeholder]`` in every row.

A part is confirmed for a role only when it is listed in the sets below; a chosen model's part file
is added to the right set before it can read OK. Every row reads OK, WARN, FAIL, CANNOT CHECK (naming
the missing fact) or NOT CHECKED, never a silent pass. cirKITT is advice only: nothing here is sent
to hardware (D-229).

Text only. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import re
import sys
from typing import AbstractSet, Dict, Iterable, List, Mapping, Tuple

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm

DRIVING_PINS = ("output", "bidirectional", "tri_state", "open_collector", "open_emitter")
NOT_DRIVING = ("input", "power_in", "power_out", "no_connect")

# Parts confirmed for each role. A part not listed is not confirmed, so its row is not OK.
SERVO_PARTS = frozenset({"servo-hobby"})
CONTACT_PARTS = frozenset({"microswitch-spdt"})
FOUL_RECEIVER_PARTS = frozenset({"ir-foul-sensor"})       # D-416: TSSP4038 receiver
FOUL_EMITTER_PARTS = frozenset({"ir-foul-emitter"})       # D-416: TSAL6200 emitter
TURNOUT_PARTS = SERVO_PARTS | CONTACT_PARTS | FOUL_RECEIVER_PARTS | FOUL_EMITTER_PARTS
# Switching parts for a servo supply (D-579). None is confirmed yet: the switching part and its pin need
# their datasheet check first (D-527), so a servo's power row cannot read OK until one is added here.
SWITCH_PARTS: frozenset = frozenset()
SIGNAL_IN = ("input", "bidirectional", "passive")         # an actuator's signal pin (not its supply)
CONTROLLER_IN = ("input", "bidirectional")                # a controller pin that can read a contact

# R268-A2: the pins confirmed able to read a contact or a beam receiver, and to drive, by controller part. A
# pin type alone does not say so: RESET, AREF, OE and the I2C and serial pins are typed input or bidirectional
# too. From the part files: the Mega's D0 and D1 are in use by its USB link; a Maestro channel is a servo
# pulse, a digital output or an analog input (G p.32); a PCA9685 only drives. A part not listed has no
# confirmed input and no confirmed output, so a row that rests on one is CANNOT CHECK, never OK (T268-1). D-204
# allows any controller type: its part is added here once its pins are confirmed.
_MEGA_IO = frozenset([f"D{n}" for n in range(2, 54)] + [f"A{n}" for n in range(16)])
_MAESTRO_IO = frozenset(f"CH{n}_SIG" for n in range(12))
READ_PINS: Mapping[str, AbstractSet[str]] = {
    "arduino-mega-2560": _MEGA_IO, "pololu-mini-maestro-12": _MAESTRO_IO,
    "adafruit-pca9685-815": frozenset(), "nxp-pca9685": frozenset()}
DRIVE_PINS: Mapping[str, AbstractSet[str]] = {
    "arduino-mega-2560": _MEGA_IO, "pololu-mini-maestro-12": _MAESTRO_IO,
    "adafruit-pca9685-815": frozenset(f"CH{n}_PWM" for n in range(16)),
    "nxp-pca9685": frozenset(f"LED{n}" for n in range(16))}
# R268-A3: the pins a contact closes to, by contact part.
CONTACT_LEGS: Mapping[str, Mapping[str, Tuple[str, ...]]] = {
    "microswitch-spdt": {"COM": ("NO", "NC"), "NO": ("COM",), "NC": ("COM",)}}
# R268-A4: the beam receiver's output pin, by receiver part.
FOUL_OUT: Mapping[str, str] = {"ir-foul-sensor": "OUT"}
# A net name that says supply or ground, for a net that shows no such pin.
_SUPPLY_NAME = re.compile(r"(^|[^A-Z0-9])(GND|GROUND|RETURN|VCC|VDD|VSS|VEE|VIN|VBUS|VSRV|TRACK|V_POS|V_NEG|V[+-]"
                          r"|\d+(\.\d+)? ?V\d*)($|[^A-Z0-9])")


def _nets(wiring: cm.Wiring) -> Dict[cm.PinRef, cm.Net]:
    return {ref: net for net in wiring.nets() for ref in net.pins}


def _subject(turnout: cm.Turnout) -> str:
    text = f"turnout {turnout.id} {turnout.title}" if turnout.title != turnout.id else f"turnout {turnout.id}"
    return text + " [placeholder]" if turnout.status == cm.ls.PLACEHOLDER else text


def _need(turnout: cm.Turnout, fact: str) -> str:
    return f"{turnout.id}: {fact}"


def _part(wiring: cm.Wiring, place: str) -> str:
    return wiring.places[place].part


def _name(wiring: cm.Wiring, place: str) -> str:
    return f"{wiring.places[place].ref} {wiring.places[place].title} ({_part(wiring, place)})"


def _servo_actuator(wiring: cm.Wiring, turnout: cm.Turnout) -> bool:
    return turnout.actuator is not None and _part(wiring, turnout.actuator) in SERVO_PARTS


def _is_servo(wiring: cm.Wiring, turnout: cm.Turnout) -> bool:
    return turnout.driver_type == "servo" or _servo_actuator(wiring, turnout)


def _is_ground(pin: str) -> bool:
    name = pin.upper()
    return name.startswith("GND") or name in ("VSS", "0V", "V-", "NEG")


def _pin_name(wiring: cm.Wiring, place: str, pin: str) -> str:
    return f"{wiring.places[place].ref} {pin}"


def _is_return(wiring: cm.Wiring, ref: cm.PinRef) -> bool:
    """A ground or return pin: the ERC's own test (GND or NEG in the name, or a dc port's minus), or VSS, 0V, V-."""
    return ce._return_pin(wiring.part_of(ref[0]), ref[1]) or _is_ground(ref[1])


def _same_conductor(wiring: cm.Wiring, ref: cm.PinRef) -> List[cm.PinRef]:
    """``ref`` and the pins of its own place that the part's bridges join to it."""
    conductor = ce._conductors(wiring.part_of(ref[0]))
    return [(ref[0], name) for name, c in conductor.items() if c == conductor[ref[1]]]


def _is_supply_or_return(wiring: cm.Wiring, ref: cm.PinRef) -> bool:
    return any(wiring.pin(r).type in ("power_in", "power_out") or _is_return(wiring, r)
               for r in _same_conductor(wiring, ref))


def _powered(part: cm.Part) -> bool:
    """A board or a supply: any of its passive pins may be a rail (R268-V1: the PCA9685's servo rail is)."""
    return bool(part.drives or part.loads) or any(pin.type in ("power_in", "power_out") for pin in part.pins)


def _terminal(wiring: cm.Wiring, place: str) -> bool:
    """A plain terminal: two or more passive pins that its own bridges make one conductor, none named as a supply.
    All of it is on the one net, so whatever is wired to it is looked at too."""
    part = wiring.part_of(place)
    return (len(part.pins) > 1 and not _powered(part) and all(pin.type == "passive" for pin in part.pins)
            and len(set(ce._conductors(part).values())) == 1
            and not any(_is_return(wiring, (place, pin.name)) or _SUPPLY_NAME.search(pin.name.upper())
                        for pin in part.pins))


def _unlisted_outputs(wiring: cm.Wiring, refs: Iterable[cm.PinRef]) -> List[str]:
    """The parts of ``refs`` with no confirmed output list, so their pins may not be turnout outputs (T268-1)."""
    return list(dict.fromkeys(_name(wiring, place) for place, _ in refs if _part(wiring, place) not in DRIVE_PINS))


def _roles(wiring: cm.Wiring) -> Dict[str, List[str]]:
    """Each place a turnout uses (its driver's place aside) -> what for."""
    used: Dict[str, List[str]] = {}
    for t in wiring.turnouts:
        roles = [(t.actuator, "actuator"), (t.switch, "switch")] + [(p, "contact") for p, _ in t.feedback]
        for p, role in roles + [(p, "foul sensor") for p in t.foul_sensors]:
            if p is not None:
                used.setdefault(p, []).append(f"{t.id} {role}")
    return used


Extras = List[Tuple[cm.PinRef, str]]


def _extras(wiring: cm.Wiring, net: cm.Net, allowed: AbstractSet[cm.PinRef]) -> Tuple[Extras, Extras]:
    """The pins on ``net`` that ``allowed`` does not name, as (wrong, unknown), each with its text. Only what is
    expected may be on a turnout's nets (R268-A1, V1, V2): a pin type alone does not show a supply, as a rail or
    return pin is often typed passive. ``wrong`` can supply, hold or drive the net; ``unknown`` is a pin these
    checks do not follow (a resistor, a diode, another board's plain input), so the caller cannot say OK."""
    used = _roles(wiring)
    drivers = {r: t.id for t in wiring.turnouts for ref in t.driver for r in _same_conductor(wiring, ref)}
    ends = {end for wire in wiring.wires for end in (wire.a, wire.b)}
    wrong: Extras = []
    unknown: Extras = []
    for ref in net.pins:
        place, pin = ref
        if ref in allowed:
            continue
        if ref not in ends and any(r in ends and r not in allowed for r in _same_conductor(wiring, ref)):
            continue                         # a bridged neighbour of a wired pin, which is named instead
        kind, name = wiring.pin(ref).type, _pin_name(wiring, place, pin)
        if ref in drivers:
            wrong.append((ref, f"{name} ({drivers[ref]} driver pin)"))
        elif place in used:
            wrong.append((ref, f"{name} ({', '.join(dict.fromkeys(used[place]))})"))
        elif _terminal(wiring, place):
            continue
        elif _is_supply_or_return(wiring, ref):
            wrong.append((ref, f"{name} ({kind}, a supply or ground)"))
        elif kind in DRIVING_PINS + ("no_connect",) or _part(wiring, place) in SERVO_PARTS | SWITCH_PARTS:
            wrong.append((ref, f"{name} ({kind})"))
        elif kind != "input" and _powered(wiring.part_of(place)):
            wrong.append((ref, f"{name} ({kind}, on a board or supply, so it may be a supply rail)"))
        else:
            unknown.append((ref, f"{name} ({kind})"))
    return wrong, unknown


def _texts(extras: Extras) -> str:
    return ", ".join(dict.fromkeys(text for _, text in extras))


def _named_supply(wiring: cm.Wiring, net: cm.Net, supply: bool = False) -> str:
    """Why this net's name points at a supply its wires do not show, else empty. Nets are joined by wires only,
    never by name, so a name used for a supply elsewhere may be a wire that is not drawn. ``supply`` is for the
    servo's power net, where a supply name of its own is right."""
    for name in net.names:
        if not supply and _SUPPLY_NAME.search(name.upper()):
            return f"its net is named {name}, a supply or ground name"
        for other in wiring.nets():
            if name in other.names and set(other.pins) != set(net.pins) and any(
                    _is_supply_or_return(wiring, ref) for ref in other.pins):
                return f"a separate net that holds a supply or ground has the same name, {name}"
    return ""


def check_driver(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "driver"
    missing = []
    if turnout.driver_type is None:
        missing.append(_need(turnout, "driver_type (" + ", ".join(cm.DRIVER_TYPES) + ")"))
    if not turnout.driver:
        missing.append(_need(turnout, "driver (the controller's output pins, place:PIN)"))
    if missing:
        return cc.Result(subject, check, cc.CANNOT, "The driver is not recorded (D-204: any controller type).", missing)
    if len(set(turnout.driver)) < len(turnout.driver):
        return cc.Result(subject, check, cc.FAIL, "A driver pin is recorded twice; each output needs its own pin.")
    pins = [(ref, wiring.pin(ref)) for ref in turnout.driver]
    wanted = cm.DRIVER_PINS.get(turnout.driver_type)
    if wanted is not None and len(pins) != wanted:
        return cc.Result(subject, check, cc.FAIL,
                         f"A {turnout.driver_type} driver needs {wanted} output pin(s); {len(pins)} recorded.")
    bad = [cm.describe_pin(wiring, ref) + f" ({pin.type})" for ref, pin in pins if pin.type in NOT_DRIVING
           or (_part(wiring, ref[0]) not in DRIVE_PINS and _is_supply_or_return(wiring, ref))]
    if bad:
        return cc.Result(subject, check, cc.FAIL, "These driver pins cannot drive: " + "; ".join(bad) + ".")
    other = [cm.describe_pin(wiring, ref) for ref, pin in pins if pin.type in DRIVING_PINS
             and ref[1] not in DRIVE_PINS.get(_part(wiring, ref[0]), (ref[1],))]
    if other:
        return cc.Result(subject, check, cc.FAIL, "These driver pins have another job on their board (serial, I2C "
                         "or status), so they are not turnout outputs: " + "; ".join(other) + ".")
    mismatch = ""
    if turnout.driver_type != "servo" and _servo_actuator(wiring, turnout):
        mismatch = (f"The actuator {_name(wiring, turnout.actuator)} is a servo part but driver_type is "
                    f"{turnout.driver_type}; its power is checked as a servo's (D-579).")
    unlisted = _unlisted_outputs(wiring, turnout.driver)
    if unlisted:
        return cc.Result(subject, check, cc.CANNOT,
                         f"The driver's part has no confirmed list of output pins. {mismatch}".strip(),
                         [_need(turnout, f"which pins of {name} can drive a turnout (no confirmed list for the part)")
                          for name in unlisted])
    if mismatch:
        return cc.Result(subject, check, cc.WARN, mismatch)
    passive = [cm.describe_pin(wiring, ref) for ref, pin in pins if pin.type not in DRIVING_PINS]
    if passive:
        return cc.Result(subject, check, cc.WARN,
                         "These driver pins are passive, so they drive only through the part behind them: "
                         + "; ".join(passive) + ".")
    names = "; ".join(cm.describe_pin(wiring, ref) for ref, _ in pins)
    extra = " Type other: only its pins are checked." if turnout.driver_type == "other" else ""
    return cc.Result(subject, check, cc.OK, f"{turnout.driver_type} driven from {names}.{extra}")


def check_feedback(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "point feedback"
    if turnout.feedback_type not in (None, "microswitch"):
        return cc.Result(subject, check, cc.FAIL,
                         f"Point contacts are {turnout.feedback_type}; D-567 JQ-4 asks for microswitches.")
    if turnout.feedback_side not in (None, "tie_bar"):
        return cc.Result(subject, check, cc.FAIL,
                         "Point contacts are not on the tie-bar side of the linkage (D-567 JQ-4).")
    switches = list(dict.fromkeys(place for place, _ in turnout.feedback))
    if len(set(turnout.feedback)) < len(turnout.feedback):
        return cc.Result(subject, check, cc.FAIL,
                         "A point contact is recorded twice; each position needs its own microswitch.")
    confirmed = [p for p in switches if _part(wiring, p) in CONTACT_PARTS]
    if turnout.feedback and len(confirmed) < 2:
        return cc.Result(subject, check, cc.FAIL,
                         "Fewer than two separate confirmed microswitches: one switch (two pins of one switch "
                         "count as one), or a place that is not a confirmed contact part, cannot tell the other "
                         "position from mid-travel; D-001 treats an ambiguous sensor state as STOP. Record a "
                         "separate microswitch for each position.")
    missing = []
    if not turnout.feedback:
        missing.append(_need(turnout, "feedback (the point contacts' pins, one per position)"))
    if turnout.feedback_type is None:
        missing.append(_need(turnout, "feedback_type (microswitch, D-567 JQ-4)"))
    if turnout.feedback_side is None:
        missing.append(_need(turnout, "feedback_side (tie_bar, D-567 JQ-4)"))
    unconfirmed = [_name(wiring, p) for p in switches if _part(wiring, p) not in CONTACT_PARTS]
    if unconfirmed:
        missing.append(_need(turnout, "feedback on confirmed microswitch parts, not " + "; ".join(unconfirmed)))
    if missing:
        return cc.Result(subject, check, cc.CANNOT,
                         "D-204 asks for a point position sensor on every turnout; it is not fully recorded "
                         "or its parts are not confirmed as contacts.", missing)
    names = "; ".join(cm.describe_pin(wiring, ref) for ref in turnout.feedback)
    return cc.Result(subject, check, cc.OK, f"Microswitch contacts on the tie-bar side: {names}. They must be "
                     "two physical switches: the model cannot see one switch placed twice.")


def _check_switching(wiring: cm.Wiring, turnout: cm.Turnout, net: cm.Net) -> Tuple[str, List[str]]:
    """The servo supply's path (D-579): ``net``, the servo's power net, holds only the switch's output and the
    power pin; the switch's input has a dc supply output; its control input is on one controller output and
    nothing else. Returns (the first fault or empty, the missing facts)."""
    nets = _nets(wiring)
    switch, power = _name(wiring, turnout.switch), cm.describe_pin(wiring, turnout.power)
    controllers = {place for place, _ in turnout.driver}
    pins = [(turnout.switch, pin.name) for pin in wiring.part_of(turnout.switch).pins]
    inputs = [r for r in pins if wiring.pin(r).type == "power_in" and not _is_return(wiring, r)]
    outputs = [r for r in pins if wiring.pin(r).type == "power_out"]
    controls = [r for r in pins if wiring.pin(r).type == "input"]
    missing: List[str] = []

    # The servo's power net (NEW-5, R268-V2, A6b, A6c).
    wrong, unknown = _extras(wiring, net, set(_same_conductor(wiring, turnout.power)) | set(outputs))
    returns = [e for e in wrong if _is_return(wiring, e[0])]
    if returns:
        return f"{power} is on a ground or return pin ({_texts(returns)}), so the servo supply is shorted.", []
    servos = [e for e in wrong if e[0][0] != turnout.actuator and _part(wiring, e[0][0]) in SERVO_PARTS]
    bypass = [e for e in wrong if e not in servos]
    if bypass:
        return (f"Another output, supply or driven pin ({_texts(bypass)}) is wired straight to {power}, bypassing "
                "the switch, so the servo may always be powered (D-579)."), []
    if servos:
        shared = ", ".join(dict.fromkeys(_name(wiring, r[0]) for r, _ in servos))
        return (f"The switch {switch} also feeds {shared}; each turnout needs its own switch (D-579, D-527)."), []
    if unknown:
        missing.append(_need(turnout, f"what else is on the net of {power}: {_texts(unknown)} is not followed"))
    named = _named_supply(wiring, net, supply=True)
    if named:
        missing.append(_need(turnout, f"what the net of {power} joins: {named}"))

    # One channel only: which input and control belong to which output is not recorded (R268-A6e).
    if any(len({tuple(_same_conductor(wiring, r)) for r in group}) > 1 for group in (inputs, outputs, controls)):
        missing.append(_need(turnout, f"which input, output and control pin of the switch {switch} are one channel (the "
                                      "model records no channels)"))

    # The switch's supply input.
    fed = [nets[r] for r in inputs if r in nets]
    feeds = [r for n in fed for r in n.pins if r[0] != turnout.switch and _is_dc_output(wiring, r)]
    if not feeds:
        missing.append(_need(turnout, f"a wire from a dc supply output to an input of the switch {switch}"))
    elif all(_part(wiring, r[0]) in SWITCH_PARTS for r in feeds):
        missing.append(_need(turnout, f"a supply output feeding the switch {switch} (it is fed only by another "
                                      "switch's output, which is not followed)"))
    shorted = [r for n in fed for r in n.pins if _is_return(wiring, r) and any(r in (w.a, w.b) for w in wiring.wires)]
    if feeds and shorted:
        return (f"The supply input of the switch {switch} is on a ground or return pin "
                f"({', '.join(_pin_name(wiring, *r) for r in shorted)}), so its supply is shorted."), []

    # The control input (NEW-4, R268-V2, A6a, A6d): one controller output, never a turnout's driver pin.
    drivers = {r for t in wiring.turnouts for d in t.driver for r in _same_conductor(wiring, d)}
    driven = False
    for ref in controls:
        control = nets.get(ref)
        if control is None:
            continue
        own = [r for r in control.pins if r[0] in controllers and r not in drivers and wiring.pin(r).type in DRIVING_PINS
               and r[1] in DRIVE_PINS.get(_part(wiring, r[0]), (r[1],))]
        allowed = set(_same_conductor(wiring, ref)) | {r for o in own[:1] for r in _same_conductor(wiring, o)}
        wrong, unknown = _extras(wiring, control, allowed)
        if wrong and not own and all(r[0] not in controllers and wiring.pin(r).type in DRIVING_PINS
                                     and r not in drivers for r, _ in wrong) and len(wrong) == 1:
            missing.append(_need(turnout, f"the control input of the switch {switch} on the turnout's own controller; "
                                          f"{_texts(wrong)} is another board, which is not modelled yet"))
        elif wrong:
            return (f"The control input of the switch {switch} is also on {_texts(wrong)}, so the servo may be powered "
                    "when this turnout is not moving (D-579)."), []
        if unknown:
            missing.append(_need(turnout, f"what else is on the control input of the switch {switch}: {_texts(unknown)} "
                                          "is not followed"))
        named = _named_supply(wiring, control)
        if named:
            missing.append(_need(turnout, f"what the control input of the switch {switch} joins: {named}"))
        missing += [_need(turnout, f"which pins of {name} can drive the control input of the switch {switch} (no "
                                   "confirmed list for the part)") for name in _unlisted_outputs(wiring, own[:1])]
        driven = driven or bool(own)
    if not driven:
        missing.append(_need(turnout, f"a wire from a controller output to the control input of the switch {switch}"))
    return "", missing


def check_power(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "actuator power"
    servo = _is_servo(wiring, turnout)
    if turnout.driver_type is None and not servo:
        return cc.Result(subject, check, cc.CANNOT, "The supply rules depend on the driver type.",
                         [_need(turnout, "driver_type")])
    missing = []
    if turnout.actuator is None:
        missing.append(_need(turnout, "actuator (the servo, motor or solenoid place)"))
    if turnout.power is None:
        missing.append(_need(turnout, "power (the actuator's supply pin, place:PIN)"))
    if turnout.actuator is not None and turnout.power is not None:
        if turnout.power[0] != turnout.actuator:
            return cc.Result(subject, check, cc.FAIL,
                             f"The power pin {cm.describe_pin(wiring, turnout.power)} is not on the actuator "
                             f"{_name(wiring, turnout.actuator)}.")
        pin = wiring.pin(turnout.power)
        if pin.type != "power_in" or _is_return(wiring, turnout.power):
            return cc.Result(subject, check, cc.FAIL,
                             f"{cm.describe_pin(wiring, turnout.power)} ({pin.type}) is not the actuator's "
                             "supply input.")
    if not servo:
        if missing:
            return cc.Result(subject, check, cc.CANNOT, "The actuator or its supply is not recorded.", missing)
        return cc.Result(subject, check, cc.SKIP,
                         f"Supply rules for a {turnout.driver_type} are outside these checks; supply "
                         f"{cm.describe_pin(wiring, turnout.power)} is recorded.")
    if turnout.power_switched is False:
        return cc.Result(subject, check, cc.FAIL,
                         "The servo supply is always on; D-579 powers the servo only during a move.")
    if turnout.spring is not None and turnout.spring != "peco_over_centre":
        return cc.Result(subject, check, cc.FAIL,
                         "With the servo unpowered between moves, the Peco over-centre spring holds the blades "
                         f"(D-579); spring is recorded as {turnout.spring}.")
    if turnout.switch is not None:
        controllers = {place for place, _ in turnout.driver}
        if turnout.switch == turnout.actuator or turnout.switch in controllers:
            return cc.Result(subject, check, cc.FAIL,
                             f"The switch {_name(wiring, turnout.switch)} is the actuator or the controller "
                             "itself, not a separate switching part (D-579).")
        if _part(wiring, turnout.switch) in TURNOUT_PARTS:
            return cc.Result(subject, check, cc.FAIL,
                             f"The switch {_name(wiring, turnout.switch)} is a servo, contact or foul sensor "
                             "part, not a switching part (D-579).")
        if _part(wiring, turnout.switch) not in SWITCH_PARTS:
            missing.append(_need(turnout, f"switch on a confirmed switching part, not {_name(wiring, turnout.switch)}"))
        if turnout.power is not None:
            nets = _nets(wiring)
            net = nets.get(turnout.power)
            if net is None:
                missing.append(_need(turnout, f"a wire from the switch to {cm.describe_pin(wiring, turnout.power)}"))
            elif not any(p == turnout.switch and wiring.pin((p, n)).type == "power_out" for p, n in net.pins):
                return cc.Result(subject, check, cc.FAIL,
                                 f"{cm.describe_pin(wiring, turnout.power)} is not wired to an output of the switch "
                                 f"{_name(wiring, turnout.switch)}, so the servo supply is not switched (D-579).")
            else:
                fault, facts = _check_switching(wiring, turnout, net)
                if fault:
                    return cc.Result(subject, check, cc.FAIL, fault)
                missing += facts
    if not turnout.driver:
        missing.append(_need(turnout, "driver (to check that the switch is not the controller)"))
    if turnout.actuator is not None and not _servo_actuator(wiring, turnout):
        missing.append(_need(turnout, f"actuator on a confirmed servo part, not {_name(wiring, turnout.actuator)}"))
    if turnout.power_switched is None:
        missing.append(_need(turnout, "power_switched (true: on only during a move, D-579)"))
    elif turnout.switch is None:
        missing.append(_need(turnout, "switch (the place that switches the servo supply)"))
    if turnout.spring is None:
        missing.append(_need(turnout, "spring (peco_over_centre, D-579)"))
    if missing:
        return cc.Result(subject, check, cc.CANNOT, "The servo supply is not fully recorded (D-579).", missing)
    switch = wiring.places[turnout.switch]
    return cc.Result(subject, check, cc.OK,
                     f"Servo supply {cm.describe_pin(wiring, turnout.power)} switched by {switch.ref} {switch.title} "
                     "per move, its control input on a controller output; spring held. Nothing else is on either net "
                     "(a series diode or resistor there would read CANNOT CHECK). The switching part and its pin "
                     "still need a datasheet check before the build (D-579, D-527).")


def check_foul(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "foul sensor"
    if not turnout.foul_sensors:
        return cc.Result(subject, check, cc.CANNOT,
                         "No IR foul sensor is recorded; the foul check comes before any throw (D-001, D-204).",
                         [_need(turnout, "foul_sensors (the IR foul beam's receiver and emitter places, D-416)")])
    missing = []
    unconfirmed = [_name(wiring, p) for p in turnout.foul_sensors
                   if _part(wiring, p) not in FOUL_RECEIVER_PARTS | FOUL_EMITTER_PARTS]
    if unconfirmed:
        missing.append(_need(turnout, "foul_sensors on confirmed IR foul beam parts, not " + "; ".join(unconfirmed)))
    if not any(_part(wiring, p) in FOUL_RECEIVER_PARTS for p in turnout.foul_sensors):
        missing.append(_need(turnout, "the foul beam's receiver (TSSP4038, D-416)"))
    if not any(_part(wiring, p) in FOUL_EMITTER_PARTS for p in turnout.foul_sensors):
        missing.append(_need(turnout, "the foul beam's emitter (TSAL6200, D-416)"))
    if missing:
        return cc.Result(subject, check, cc.CANNOT,
                         "The IR foul beam is not fully recorded or its parts are not confirmed (D-416).", missing)
    names = "; ".join(f"{wiring.places[p].ref} {wiring.places[p].title}" for p in turnout.foul_sensors)
    return cc.Result(subject, check, cc.OK,
                     f"Foul beam modelled: {names}. Its wires are the wiring row's; the foul check itself runs "
                     "outside cirKITT.")


def _uses(turnout: cm.Turnout) -> List[Tuple[str, str]]:
    """What a turnout uses, one entry per use: (thing, role). A thing listed twice is a double use."""
    uses = [(f"pin {p}:{n}", "driver pin") for p, n in turnout.driver]
    uses += [(f"place {p}", "contact") for p in dict.fromkeys(place for place, _ in turnout.feedback)]
    uses += [(f"place {p}", "foul sensor") for p in turnout.foul_sensors]
    if turnout.actuator is not None:
        uses.append((f"place {turnout.actuator}", "actuator"))
    if turnout.switch is not None:
        uses.append((f"place {turnout.switch}", "switch"))
    return uses


def check_double_use(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "double use"
    users: Dict[str, List[str]] = {}
    for other in wiring.turnouts:
        for thing, role in _uses(other):
            users.setdefault(thing, []).append(f"{other.id} {role}")
        for place in dict.fromkeys(p for p, _ in other.driver):
            users.setdefault(f"place {place}", []).append(f"{other.id} driver place")
    twice = [f"{thing} ({', '.join(users[thing])})" for thing in dict.fromkeys(t for t, _ in _uses(turnout))
             if len(users[thing]) > 1 and any(not u.endswith("driver place") for u in users[thing])]
    for place in dict.fromkeys(p for p, _ in turnout.driver):
        if any(not u.endswith("driver place") for u in users[f"place {place}"]):
            twice.append(f"driver place {place} ({', '.join(users[f'place {place}'])})")
    roles: Dict[str, List[str]] = {}
    for place, _ in turnout.driver:
        roles.setdefault(place, []).append("driver")
    for thing, role in _uses(turnout):
        if thing.startswith("place "):
            roles.setdefault(thing[6:], []).append(role)
    twice += [f"place {place} in two roles ({', '.join(dict.fromkeys(r))})" for place, r in roles.items()
              if len(set(r)) > 1]
    if twice:
        return cc.Result(subject, check, cc.FAIL, "Used twice, within this turnout or by another: "
                         + "; ".join(twice) + ". Each turnout needs its own (D-527).")
    return cc.Result(subject, check, cc.OK,
                     "No driver pin, actuator, switch, contact or foul sensor of this turnout is used twice.")


def check_power_up(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    return cc.Result(_subject(turnout), "power-up", cc.SKIP,
                     "D-204: nothing moves at power-up. Not checked here (for example an output-enable pull-up "
                     "on the driver); check it on the build.")


def check_frog(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    return cc.Result(_subject(turnout), "frog relay", cc.SKIP,
                     "D-328: the frog relay switches with the points so a mismatched pair cannot short. The "
                     "turnout model records no frog yet: not checked here.")


def _check_reading(wiring: cm.Wiring, turnout: cm.Turnout, ref: cm.PinRef, what: str) -> Tuple[List[str], List[str]]:
    """One recorded contact pin or beam receiver output: it sits on its own confirmed input of the controller (the
    driver's place) with nothing else on the net. Returns (wrong, missing)."""
    net = _nets(wiring).get(ref)
    if net is None:
        return [], [_need(turnout, f"a wire from {what} to the controller")]
    controllers = {place for place, _ in turnout.driver}
    own = [r for r in net.pins if r[0] == ref[0] and r != ref]
    if own:
        return [f"{what} is joined to {', '.join(r[1] for r in own)} of the same part, so its reading can never "
                "change"], []
    allowed = {ref}
    inputs: Dict[str, str] = {}              # one entry per controller conductor on the net
    unlisted, no_input = [], []
    drivers = {r for t in wiring.turnouts for d in t.driver for r in _same_conductor(wiring, d)}
    for r in net.pins:
        if r[0] not in controllers or r in allowed or r in drivers:
            continue
        joined = _same_conductor(wiring, r)
        if any(wiring.pin(x).type in ("power_in", "power_out") or _is_return(wiring, x) for x in joined):
            continue                         # _extras names it as a supply or ground
        confirmed = READ_PINS.get(_part(wiring, r[0]))
        readable = [x for x in joined if wiring.pin(x).type in CONTROLLER_IN
                    and (confirmed is None or x[1] in confirmed)]
        if readable:
            allowed.update(joined)
            inputs[f"{r[0]}:{readable[0][1]}"] = _pin_name(wiring, *readable[0])
            if confirmed is None:
                unlisted.append(_name(wiring, r[0]))
        elif any(wiring.pin(x).type in CONTROLLER_IN for x in joined):
            allowed.update(joined)
            no_input.append(_pin_name(wiring, *r))
    wrong, unknown = _extras(wiring, net, allowed)
    if wrong:
        return [f"{what} must sit on its own input pin of the controller, but its net also holds {_texts(wrong)}"], []
    if no_input:
        return [f"{what} is on {', '.join(no_input)}, which is not an input pin confirmed to read a contact (reset, "
                "reference, serial, I2C and output-enable pins are not)"], []
    if not inputs:
        return [f"{what} is not wired to an input pin of the controller (the driver's own place; contacts read by "
                "another board are not modelled yet)"], []
    missing = []
    if len(inputs) > 1:
        missing.append(_need(turnout, f"one input pin for {what}: its net joins {', '.join(inputs.values())}"))
    if unlisted:
        missing.append(_need(turnout, f"which pins of {unlisted[0]} can read a contact (no confirmed list for the "
                                      "part)"))
    if unknown:
        missing.append(_need(turnout, f"what else is on the net of {what}: {_texts(unknown)} is not followed"))
    named = _named_supply(wiring, net)
    if named:
        missing.append(_need(turnout, f"what the net of {what} joins: {named}"))
    return [], missing


def _on_ground(wiring: cm.Wiring, turnout: cm.Turnout, net: cm.Net) -> bool:
    """On a return pin of the controller (the driver's place), so a level on it means something to its inputs."""
    controllers = {place for place, _ in turnout.driver}
    return (any(r[0] in controllers and _is_return(wiring, r) for r in net.pins)
            and not any(wiring.pin(r).type == "power_out" for r in net.pins))


def _steady_supply(wiring: cm.Wiring, net: cm.Net, ground: cm.Net) -> bool:
    """A dc supply output on ``net`` whose own return is on ``ground``. A DCC track output, or the output of a
    switching part (off between moves, D-579), is not a steady supply."""
    switches = {t.switch for t in wiring.turnouts}
    for ref in net.pins:
        part = wiring.part_of(ref[0])
        if not _is_dc_output(wiring, ref) or ref[0] in switches or part.id in SWITCH_PARTS:
            continue
        returns = [port.minus for port in part.drives if port.plus == ref[1]] or \
                  [pin.name for pin in part.pins if _is_return(wiring, (ref[0], pin.name))]
        if any((ref[0], name) in ground.pins for name in returns):
            return True
    return False


def _is_dc_output(wiring: cm.Wiring, ref: cm.PinRef) -> bool:
    return wiring.pin(ref).type == "power_out" and not any(
        ref[1] in (port.plus, port.minus) and port.kind != "dc" for port in wiring.part_of(ref[0]).drives)


def _check_beam(wiring: cm.Wiring, turnout: cm.Turnout) -> Tuple[List[str], List[str]]:
    """The IR foul beam's wires (R268-A4): each receiver's output on its own controller input, its supply and
    ground wired, and each emitter's pins wired. A receiver held at one level could read CLEAR for good (D-001);
    its active level is UNVERIFIED in the part file. Returns (wrong, missing)."""
    nets = _nets(wiring)
    wrong, missing = [], []
    if not turnout.foul_sensors:
        missing.append(_need(turnout, "foul_sensors, to check the foul beam's wires"))
    else:                                    # half a beam: the OK text would speak for a part not recorded (T268-5)
        missing += [_need(turnout, f"the foul beam's {role} in foul_sensors, to check its wires")
                    for role, parts in (("receiver", FOUL_RECEIVER_PARTS), ("emitter", FOUL_EMITTER_PARTS))
                    if not any(_part(wiring, place) in parts for place in turnout.foul_sensors)]
    for place in dict.fromkeys(turnout.foul_sensors):
        part, name = wiring.part_of(place), _name(wiring, place)
        if part.id in FOUL_EMITTER_PARTS:
            wired = [nets[(place, pin.name)].pins for pin in part.pins if (place, pin.name) in nets]
            missing += [_need(turnout, f"a wire to the beam emitter {name} {pin.name}") for pin in part.pins
                        if (place, pin.name) not in nets]
            if len(set(wired)) < len(wired):
                wrong.append(f"the beam emitter {name} has two pins on one net, so it cannot light")
            continue
        if part.id not in FOUL_RECEIVER_PARTS or part.id not in FOUL_OUT:
            missing.append(_need(turnout, f"which pin of {name} is a beam receiver's output (not a confirmed part)"))
            continue
        out = FOUL_OUT[part.id]
        w, m = _check_reading(wiring, turnout, (place, out), f"the beam receiver {name} {out}")
        wrong += w
        missing += m
        feeds = [(place, pin.name) for pin in part.pins if pin.type == "power_in"]
        grounds = [r for r in feeds if _is_return(wiring, r)]
        for ref in feeds:
            net = nets.get(ref)
            if net is None:
                missing.append(_need(turnout, f"a wire to the beam receiver {name} {ref[1]}"))
            elif ref in grounds:
                if any(wiring.pin(r).type == "power_out" for r in net.pins):
                    wrong.append(f"the beam receiver {name} {ref[1]} is on a supply output")
                elif not _on_ground(wiring, turnout, net):
                    missing.append(_need(turnout, f"the beam receiver {name} {ref[1]} on the controller's ground"))
            elif any(r not in feeds and _is_return(wiring, r) or r in grounds for r in net.pins):
                wrong.append(f"the beam receiver {name} {ref[1]} (its supply) is on a ground or return")
            elif not any(nets.get(g) is not None and _steady_supply(wiring, net, nets[g]) for g in grounds):
                missing.append(_need(turnout, f"a dc supply output, not switched with the servo, on the beam receiver "
                                              f"{name} {ref[1]}, with its return on the receiver's ground"))
    return wrong, missing


def _check_contact(wiring: cm.Wiring, turnout: cm.Turnout, place: str) -> Tuple[List[str], List[str]]:
    """Every recorded pin of one contact, and the leg each closes to (R268-A3). Returns (wrong, missing)."""
    nets = _nets(wiring)
    by_net: Dict[Tuple[cm.PinRef, ...], List[str]] = {}
    for pin in wiring.part_of(place).pins:
        if (place, pin.name) in nets:
            by_net.setdefault(nets[(place, pin.name)].pins, []).append(pin.name)
    joined = [names for names in by_net.values() if len(names) > 1]
    if joined:
        return [f"the contact {_name(wiring, place)} has {' and '.join(joined[0])} on one net, so its reading can "
                "never change"], []
    wrong, missing = [], []
    legs = CONTACT_LEGS.get(_part(wiring, place), {})
    for ref in dict.fromkeys(r for r in turnout.feedback if r[0] == place):
        w, m = _check_reading(wiring, turnout, ref, f"the contact {_name(wiring, place)} {ref[1]}")
        wrong += w
        missing += m
        others = [(place, leg) for leg in legs.get(ref[1], ()) if (place, leg) in nets]
        if not others:
            missing.append(_need(turnout, f"a wire from the other leg of the contact {_name(wiring, place)} {ref[1]} "
                                          f"({' or '.join(legs.get(ref[1], ('not known for this part',)))}) to the "
                                          "controller's ground"))
        missing += [_need(turnout, f"the contact leg {_pin_name(wiring, *leg)} on the controller's ground (its net "
                                   "does not reach a ground pin of the driver's board)")
                    for leg in others if not _on_ground(wiring, turnout, nets[leg])]
    return wrong, missing


def _check_drivers(wiring: cm.Wiring, turnout: cm.Turnout) -> Tuple[List[str], List[str]]:
    """Each driver pin reaches its own signal pin of the actuator and nothing else. Returns (wrong, missing)."""
    nets = _nets(wiring)
    wrong, missing = [], []
    for i, ref in enumerate(turnout.driver):
        net, own = nets.get(ref), _same_conductor(wiring, ref)
        reach = set(own) | set(net.pins if net is not None else ())
        shared = [r for j, r in enumerate(turnout.driver) if j != i and r in reach]
        if any(r in turnout.driver[:i] for r in shared):                     # R268-A5
            wrong.append(f"the driver pins {_pin_name(wiring, *shared[0])} and {_pin_name(wiring, *ref)} are on one "
                         "net; each needs its own signal pin of the actuator")
        if net is None:
            missing.append(_need(turnout, f"a wire from {cm.describe_pin(wiring, ref)} to the actuator"))
            continue
        if _is_supply_or_return(wiring, ref) or (_powered(wiring.part_of(ref[0])) and not any(
                wiring.pin(r).type in DRIVING_PINS for r in own)):
            wrong.append(f"{cm.describe_pin(wiring, ref)} is a supply, ground or passive pin of its board, not an "
                         "output")
            continue
        missing += [_need(turnout, f"which pins of {name} can drive a turnout (no confirmed list for the part)")
                    for name in _unlisted_outputs(wiring, [ref])]
        signals = [r for r in net.pins if r[0] == turnout.actuator and wiring.pin(r).type in SIGNAL_IN
                   and not _is_supply_or_return(wiring, r)]
        if not signals:
            wrong.append(f"{cm.describe_pin(wiring, ref)} is not wired to the signal pin of the actuator "
                         f"{_name(wiring, turnout.actuator)}")
            continue
        extra, unknown = _extras(wiring, net, set(own) | set(signals) | set(shared))
        if extra:
            wrong.append(f"{cm.describe_pin(wiring, ref)} also joins another actuator, output, supply or "
                         f"turnout place: {_texts(extra)}")
        if any(r not in _same_conductor(wiring, signals[0]) for r in signals):
            missing.append(_need(turnout, f"one actuator pin for {cm.describe_pin(wiring, ref)}: its net joins "
                                          + ", ".join(_pin_name(wiring, *r) for r in signals)))
        if unknown:
            missing.append(_need(turnout, f"what else is on the net of {cm.describe_pin(wiring, ref)}: "
                                          f"{_texts(unknown)} is not followed"))
        named = _named_supply(wiring, net)
        if named:
            missing.append(_need(turnout, f"what the net of {cm.describe_pin(wiring, ref)} joins: {named}"))
    return wrong, missing


def check_wiring(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    """Where wires are recorded: each driver pin reaches its own signal pin of the actuator, and each recorded
    contact pin sits on its own confirmed input of the controller (the driver's place), its other leg on the
    controller's ground. The foul beam's receiver sits on its own input too, with its supply, ground and
    emitter wired. Only those pins, and plain terminals, may be on these nets: a pin that can supply,
    hold or drive the net FAILs, and any other pin, or a missing wire, is CANNOT CHECK, never OK."""
    subject, check = _subject(turnout), "wiring"
    if not turnout.driver or turnout.actuator is None or not turnout.feedback:
        return cc.Result(subject, check, cc.CANNOT, "The driver, actuator and contacts are needed to check the wiring.",
                         [_need(turnout, "driver, actuator and feedback")])
    found = [_check_drivers(wiring, turnout)]
    found += [_check_contact(wiring, turnout, place) for place in dict.fromkeys(p for p, _ in turnout.feedback)]
    found.append(_check_beam(wiring, turnout))
    wrong = [text for w, _ in found for text in w]
    missing = [text for _, m in found for text in m]
    if wrong:
        return cc.Result(subject, check, cc.FAIL, "; ".join(wrong) + ".")
    if missing:
        return cc.Result(subject, check, cc.CANNOT,
                         "Wires are not recorded, or reach a pin these checks do not follow.", missing)
    return cc.Result(subject, check, cc.OK,
                     "The driver pins reach the actuator and each contact reaches the controller, its other "
                     "leg on the controller's ground; the foul beam's receiver reaches its own input, "
                     "and it and its emitter are wired. Pull-ups, the emitter's drive and series resistor, and the "
                     "receiver's active level are not checked.")


CHECKS = (check_driver, check_feedback, check_power, check_foul, check_wiring, check_double_use, check_power_up,
          check_frog)


def check_turnouts(wiring: cm.Wiring) -> List[cc.Result]:
    """One row per check per turnout, in file order."""
    return [check(wiring, turnout) for turnout in wiring.turnouts for check in CHECKS]


def main() -> int:
    results = check_turnouts(cm.load_wiring())
    if not results:
        print("No turnouts recorded in the wiring files.")
    for r in results:
        print(f"{r.verdict:13} {r.subject} [{r.check}] {r.text}")
        for fact in r.missing:
            print(f"{'':13}   record: {fact}")
    print("Advice only: nothing is sent to hardware (D-229).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
