"""Cirkitt Designer: checks over each turnout's driver abstraction (scope section 6, backlog item 8).

A turnout in a wiring file (``[[turnout]]``, read by cirkitt_model.parse_turnout) names its driver
(any controller type, D-204), its point position feedback, its actuator's power and its IR foul
sensors. These checks read those facts and give each turnout one row per check:

- ``driver``: the driver type and the controller's output pins. The pin count must suit the type (a
  servo one signal pin, a stall motor or a solenoid pair two); a pin that cannot drive (an input, a
  power pin, no_connect) FAILs, a passive pin WARNs (it drives only through the part behind it).
  ``other`` is allowed (D-204) and is checked for its pins only.
- ``point feedback``: D-204 asks for a point position sensor on every turnout and D-567 JQ-4 makes it
  microswitch contacts on the tie-bar side of the linkage (not reeds). Fewer than two separate
  switches (counted by place: the NO and NC pins of one SPDT are one switch) cannot tell the far
  position from mid-travel, which D-001 treats as ambiguous (STOP): FAIL. A contact recorded twice
  also FAILs.
- ``actuator power``: a servo is powered only during a move and the Peco over-centre spring holds the
  blades between moves (D-579). A servo on a supply that is always on, or with no spring, FAILs; a
  switched supply with no switching place recorded is CANNOT CHECK. The switching part and its pin
  still need their datasheet check before the build (D-579, D-527), so an OK row says so. Supply rules
  for the other types are NOT CHECKED (outside these checks, said in the row).
- ``foul sensor``: the IR foul check comes before any throw (D-001, D-204). Cirkitt models the
  sensors and their wiring; the check itself runs outside Cirkitt (scope section 6).

Every row reads OK, WARN, FAIL, CANNOT CHECK (naming the missing fact) or NOT CHECKED, never a
silent pass. Cirkitt is advice only: nothing here is sent to hardware (D-229).

Text only. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import sys
from typing import List

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_model as cm

DRIVING_PINS = ("output", "bidirectional", "tri_state", "open_collector", "open_emitter")
NOT_DRIVING = ("input", "power_in", "power_out", "no_connect")


def _subject(turnout: cm.Turnout) -> str:
    return f"turnout {turnout.id} {turnout.title}" if turnout.title != turnout.id else f"turnout {turnout.id}"


def _need(turnout: cm.Turnout, fact: str) -> str:
    return f"{turnout.id}: {fact}"


def check_driver(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "driver"
    missing = []
    if turnout.driver_type is None:
        missing.append(_need(turnout, "driver_type (" + ", ".join(cm.DRIVER_TYPES) + ")"))
    if not turnout.driver:
        missing.append(_need(turnout, "driver (the controller's output pins, place:PIN)"))
    if missing:
        return cc.Result(subject, check, cc.CANNOT, "The driver is not recorded (D-204: any controller type).", missing)
    pins = [(ref, wiring.pin(ref)) for ref in turnout.driver]
    wanted = cm.DRIVER_PINS.get(turnout.driver_type)
    if wanted is not None and len(pins) != wanted:
        return cc.Result(subject, check, cc.FAIL,
                         f"A {turnout.driver_type} driver needs {wanted} output pin(s); {len(pins)} recorded.")
    bad = [cm.describe_pin(wiring, ref) + f" ({pin.type})" for ref, pin in pins if pin.type in NOT_DRIVING]
    if bad:
        return cc.Result(subject, check, cc.FAIL, "These driver pins cannot drive: " + "; ".join(bad) + ".")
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
    if turnout.feedback and len(switches) < 2:
        return cc.Result(subject, check, cc.FAIL,
                         "The point contacts are on one switch, so they cannot tell the other position from "
                         "mid-travel; D-001 treats an ambiguous sensor state as STOP. Record a separate "
                         "microswitch for each position (two pins of one switch count as one).")
    missing = []
    if not turnout.feedback:
        missing.append(_need(turnout, "feedback (the point contacts' pins, one per position)"))
    if turnout.feedback_type is None:
        missing.append(_need(turnout, "feedback_type (microswitch, D-567 JQ-4)"))
    if turnout.feedback_side is None:
        missing.append(_need(turnout, "feedback_side (tie_bar, D-567 JQ-4)"))
    if missing:
        return cc.Result(subject, check, cc.CANNOT,
                         "D-204 asks for a point position sensor on every turnout; it is not fully recorded.", missing)
    names = "; ".join(cm.describe_pin(wiring, ref) for ref in turnout.feedback)
    return cc.Result(subject, check, cc.OK, f"Microswitch contacts on the tie-bar side: {names}.")


def check_power(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "actuator power"
    if turnout.driver_type is None:
        return cc.Result(subject, check, cc.CANNOT, "The supply rules depend on the driver type.",
                         [_need(turnout, "driver_type")])
    if turnout.driver_type != "servo":
        if turnout.power is None:
            return cc.Result(subject, check, cc.CANNOT, "The actuator's supply is not recorded.",
                             [_need(turnout, "power (the actuator's supply pin, place:PIN)")])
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
    missing = []
    if turnout.power is None:
        missing.append(_need(turnout, "power (the servo's supply pin, place:PIN)"))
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
                     "per move; spring held. The switching part and its pin still need a datasheet check "
                     "before the build (D-579, D-527).")


def check_foul(wiring: cm.Wiring, turnout: cm.Turnout) -> cc.Result:
    subject, check = _subject(turnout), "foul sensor"
    if not turnout.foul_sensors:
        return cc.Result(subject, check, cc.CANNOT,
                         "No IR foul sensor is recorded; the foul check comes before any throw (D-001, D-204).",
                         [_need(turnout, "foul_sensors (the IR foul sensors' places)")])
    names = "; ".join(f"{wiring.places[p].ref} {wiring.places[p].title}" for p in turnout.foul_sensors)
    return cc.Result(subject, check, cc.OK,
                     f"Foul sensors modelled: {names}. The foul check itself runs outside Cirkitt.")


CHECKS = (check_driver, check_feedback, check_power, check_foul)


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
