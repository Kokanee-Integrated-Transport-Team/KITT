"""Cirkitt Designer: checks over each turnout's driver abstraction (scope section 6, backlog item 8).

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
  confirmed emitter; a place whose part is neither reads CANNOT CHECK. Cirkitt models the sensors and
  their wiring; the check itself runs outside Cirkitt (scope section 6).
- ``wiring``: where wires are recorded, each driver pin must reach the actuator's signal pin and no
  other actuator or supply, and each contact must reach an input pin of the controller (the driver's
  place), else FAIL; a missing wire is CANNOT CHECK.
- ``double use``: a driver pin, actuator, switch, contact or foul sensor used twice, within one
  turnout or across turnouts, FAILs. A multi-channel switching part placed once and serving two
  turnouts FAILs too (fail-safe: place one per turnout, or confirm it another way).
- The servo supply switch must be a confirmed switching part (SWITCH_PARTS, empty until one passes its
  datasheet check): its output (power_out) on the actuator's power pin, its input (power_in) fed by a
  supply output. A supply output wired straight to the power pin is an always-on bypass: FAIL.
- ``power-up``: D-204 asks that nothing moves at power-up. Not checked here: NOT CHECKED, said in the
  row. ``frog relay``: D-328 asks that the frog relay switches with the points; no frog is modelled yet,
  so NOT CHECKED, said in the row.

Point feedback counts only places whose part is a confirmed contact part. A place in two roles in one
turnout (a contact that is also the driver, say) FAILs the double use row. A placeholder turnout is
marked ``[placeholder]`` in every row.

A part is confirmed for a role only when it is listed in the sets below; a chosen model's part file
is added to the right set before it can read OK. Every row reads OK, WARN, FAIL, CANNOT CHECK (naming
the missing fact) or NOT CHECKED, never a silent pass. Cirkitt is advice only: nothing here is sent
to hardware (D-229).

Text only. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import sys
from typing import Dict, List, Tuple

from services.pi_services import cirkitt_checks as cc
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
    bad = [cm.describe_pin(wiring, ref) + f" ({pin.type})" for ref, pin in pins if pin.type in NOT_DRIVING]
    if bad:
        return cc.Result(subject, check, cc.FAIL, "These driver pins cannot drive: " + "; ".join(bad) + ".")
    if turnout.driver_type != "servo" and _servo_actuator(wiring, turnout):
        return cc.Result(subject, check, cc.WARN,
                         f"The actuator {_name(wiring, turnout.actuator)} is a servo part but driver_type is "
                         f"{turnout.driver_type}; its power is checked as a servo's (D-579).")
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
        if pin.type != "power_in" or _is_ground(pin.name):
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
                bypass = [_pin_name(wiring, p, n) for p, n in net.pins
                          if p != turnout.switch and wiring.pin((p, n)).type == "power_out"]
                if bypass:
                    return cc.Result(subject, check, cc.FAIL,
                                     f"Another output ({', '.join(bypass)}) is wired straight to "
                                     f"{cm.describe_pin(wiring, turnout.power)}, bypassing the switch, so the servo "
                                     "is always powered (D-579).")
                shared = [_name(wiring, p) for p in dict.fromkeys(p for p, _ in net.pins)
                          if p not in (turnout.actuator, turnout.switch, turnout.power[0]) and _part(wiring, p) in SERVO_PARTS]
                if shared:
                    return cc.Result(subject, check, cc.FAIL,
                                     f"The switch {_name(wiring, turnout.switch)} also feeds {', '.join(shared)}; "
                                     "each turnout needs its own switch (D-579, D-527).")
                inputs = [(turnout.switch, pin.name) for pin in wiring.part_of(turnout.switch).pins
                          if pin.type == "power_in"]
                feeds = [r for ref in inputs if nets.get(ref) is not None for r in nets[ref].pins
                         if r[0] != turnout.switch and wiring.pin(r).type == "power_out"]
                if not feeds:
                    missing.append(_need(turnout, f"a wire from a supply output to an input of the switch "
                                                  f"{_name(wiring, turnout.switch)}"))
                elif all(_part(wiring, r[0]) in SWITCH_PARTS for r in feeds):
                    missing.append(_need(turnout, f"a supply output feeding the switch {_name(wiring, turnout.switch)} "
                                                  "(it is fed only by another switch's output, which is not followed)"))
                # NEW-4: the control input must reach a controller output and must not be tied on.
                controls = [(turnout.switch, pin.name) for pin in wiring.part_of(turnout.switch).pins
                            if pin.type == "input"]
                tied = [_pin_name(wiring, p, n) for ref in controls if nets.get(ref) is not None
                        for p, n in nets[ref].pins
                        if wiring.pin((p, n)).type == "power_out" or (p, n) in inputs]
                if tied:
                    return cc.Result(subject, check, cc.FAIL,
                                     f"The control input of the switch {_name(wiring, turnout.switch)} is tied to "
                                     f"{', '.join(tied)}, so the switch is always on and the servo always powered "
                                     "(D-579).")
                if not any(nets.get(ref) is not None and any(p in controllers and wiring.pin((p, n)).type in DRIVING_PINS
                                                             for p, n in nets[ref].pins) for ref in controls):
                    missing.append(_need(turnout, f"a wire from a controller output to the control input of the "
                                                  f"switch {_name(wiring, turnout.switch)}"))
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
                     "per move, its control input on a controller output; spring held. A path through a "
                     "non-bridged part (a series diode or resistor) is not seen. The switching part and its pin "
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
                     f"Foul beam modelled: {names}. The foul check itself runs outside Cirkitt.")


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


def check_wiring(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    """Where wires are recorded: each driver pin reaches the actuator's signal pin and nothing else that drives
    or supplies, and each point contact sits on its own input pin of the controller (the driver's place). A
    missing wire is CANNOT CHECK, never OK."""
    subject, check = _subject(turnout), "wiring"
    if not turnout.driver or turnout.actuator is None or not turnout.feedback:
        return cc.Result(subject, check, cc.CANNOT, "The driver, actuator and contacts are needed to check the wiring.",
                         [_need(turnout, "driver, actuator and feedback")])
    nets = _nets(wiring)
    missing, wrong = [], []
    controllers = {place for place, _ in turnout.driver}
    used: Dict[str, List[str]] = {}
    for t in wiring.turnouts:
        roles = [(t.actuator, "actuator"), (t.switch, "switch")] + [(p, "contact") for p, _ in t.feedback]
        for p, role in roles + [(p, "foul sensor") for p in t.foul_sensors]:
            if p is not None:
                used.setdefault(p, []).append(f"{t.id} {role}")
    driver_refs = {ref: t.id for t in wiring.turnouts for ref in t.driver}
    for ref in turnout.driver:
        net = nets.get(ref)
        if net is None:
            missing.append(_need(turnout, f"a wire from {cm.describe_pin(wiring, ref)} to the actuator"))
        elif not any(p == turnout.actuator and wiring.pin((p, n)).type in SIGNAL_IN for p, n in net.pins):
            wrong.append(f"{cm.describe_pin(wiring, ref)} is not wired to the signal pin of the actuator "
                         f"{_name(wiring, turnout.actuator)}")
        else:
            # NEW-2: only this turnout's own driver pins and the actuator's signal pin may share the driver net.
            others = []
            for p, n in net.pins:
                kind = wiring.pin((p, n)).type
                if (p, n) in turnout.driver or (p == turnout.actuator and kind in SIGNAL_IN):
                    continue
                if p == turnout.actuator:
                    others.append(f"{_pin_name(wiring, p, n)} (the actuator's own {kind} pin)")
                elif (p, n) in driver_refs:
                    others.append(f"{_pin_name(wiring, p, n)} ({driver_refs[(p, n)]} driver pin)")
                elif p in used:
                    others.append(f"{_pin_name(wiring, p, n)} ({', '.join(dict.fromkeys(used[p]))})")
                elif (_part(wiring, p) in SERVO_PARTS or kind in DRIVING_PINS or kind in ("power_out", "power_in")
                      or _is_ground(n)):
                    others.append(f"{_pin_name(wiring, p, n)} ({kind})")
            if others:
                wrong.append(f"{cm.describe_pin(wiring, ref)} also joins another actuator, output, supply or "
                             "turnout place: " + ", ".join(others))
    for place in dict.fromkeys(p for p, _ in turnout.feedback):
        contact_nets = [nets[r] for r in turnout.feedback if r[0] == place and r in nets]
        if not contact_nets:
            missing.append(_need(turnout, f"a wire from the contact {_name(wiring, place)} to the controller"))
            continue
        # NEW-1: each contact sits on its own controller input that no driver pin, other contact or supply reaches.
        shared, inputs = [], []
        for net in contact_nets:
            for p, n in net.pins:
                if p == place:
                    continue
                kind = wiring.pin((p, n)).type
                if (p, n) in driver_refs:
                    shared.append(f"{_pin_name(wiring, p, n)} ({driver_refs[(p, n)]} driver pin)")
                elif p in used:
                    shared.append(f"{_pin_name(wiring, p, n)} ({', '.join(dict.fromkeys(used[p]))})")
                elif kind in ("power_out", "power_in") or _is_ground(n):
                    shared.append(f"{_pin_name(wiring, p, n)} ({kind}, a supply or ground)")
                elif p in controllers and kind in CONTROLLER_IN:
                    inputs.append((p, n))
                elif kind in DRIVING_PINS:
                    shared.append(f"{_pin_name(wiring, p, n)} ({kind})")
        if shared:
            wrong.append(f"the contact {_name(wiring, place)} must sit on its own input pin of the controller, "
                         "but its net also holds " + ", ".join(dict.fromkeys(shared)))
        elif not inputs:
            wrong.append(f"the contact {_name(wiring, place)} is not wired to an input pin of the controller "
                         "(the driver's own place; contacts read by another board are not modelled yet)")
    if wrong:
        return cc.Result(subject, check, cc.FAIL, "; ".join(wrong) + ".")
    if missing:
        return cc.Result(subject, check, cc.CANNOT, "Wires are not recorded.", missing)
    return cc.Result(subject, check, cc.OK, "The driver pins reach the actuator and each contact reaches the controller.")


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
