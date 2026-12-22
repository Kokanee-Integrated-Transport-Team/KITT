"""Cirkitt Designer: gauge and voltage-drop checks on every WIRE (pin to pin), run live while the wiring
is edited. The link-level checks (cirkitt_checks.py) look at a whole power link; these look at each
conductor in the wiring files.

Per wire:

- **current**: the wire's own ``current_a`` if recorded, else the current of the system link it
  details (cirkitt_checks.link_current: recorded, or worked out from the loads). Never guessed.
- **gauge vs current**: against the gauge's two ratings (cirkitt_wire.RATING_BASIS says what they are),
  derated as for links (cirkitt_wire.factor, from the bundle its link records).
- **gauge vs trip current** (DCC wires): the booster trip is the only overcurrent protection on track
  power, so the wire must be rated for the trip of its link (cirkitt_checks.dcc_trip): WARN above the
  lower rating, FAIL above the higher rating, CANNOT CHECK without the gauge.
- **voltage drop on this conductor**: I x R(gauge) x length, one way, with copper's resistance at
  20 degC (as for links). A conductor running hot, at 60 degC, has about 16% more resistance than at
  20 degC, so a drop close to a threshold deserves a margin. A circuit has two conductors
  (out and back), so each gets half of the link's allowance: WARN above 1.5% and FAIL above 2.5% of
  the voltage on DC; on DCC at the booster's trip current, WARN above 0.25 V, FAIL above 0.5 V.
- **terminal gauge**: a part whose terminals take only some gauges (the EX-CSB1's track terminals: 16
  to 28 AWG, ``ratings.terminal_pins``) gets a WARN for a wire outside that range on those pins.
- **colour convention**: hardware/wiring/README.md says red/black for track power; a DCC wire in
  another colour is noted (INFO), never refused (decision 9.5).

Results use cirkitt_checks' verdicts (OK, WARN, FAIL, CANNOT CHECK), and INFO for the colour note.
A wire on a link with net ``ac`` (mains) is outside the low-voltage table: its checks still run, its OK
rows are dropped, its WARN, FAIL and CANNOT CHECK rows stay, and it gets one ``mains`` NOT CHECKED row.
Thresholds as recommended in docs/cirkitt-designer.md 9.5, not yet decided by the owner. Advice only.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

# One conductor of a pair: half of each link-level allowance.
WIRE_DROP_WARN_PCT, WIRE_DROP_FAIL_PCT = cc.DROP_WARN_PCT / 2, cc.DROP_FAIL_PCT / 2
WIRE_DCC_WARN_V, WIRE_DCC_FAIL_V = cc.DCC_DROP_WARN_V / 2, cc.DCC_DROP_FAIL_V / 2
TRACK_COLOURS = ("red", "black")
ORDER = {cc.FAIL: 0, cc.WARN: 1, cc.CANNOT: 2, cc.OK: 3, cc.SKIP: 4}


def subject(wiring: cm.Wiring, wire: cm.Wire) -> str:
    return f"{wire.id} {cm.describe_pin(wiring, wire.a)} -> {cm.describe_pin(wiring, wire.b)}"


def _link(wiring: cm.Wiring, wire: cm.Wire) -> Optional[ls.Link]:
    if wire.link is None:
        return None
    return next((l for l in wiring.system.links if (l.src, l.dst) == wire.link), None)


def wire_current(wiring: cm.Wiring, wire: cm.Wire) -> Tuple[Optional[float], List[str]]:
    if wire.current_a is not None:
        return wire.current_a, []
    link = _link(wiring, wire)
    if link is None:
        return None, [f"{wire.id}: its running current (current_a), or the system link it details (link)"]
    amps, missing = cc.link_current(wiring.system, link)
    if amps is None:
        return None, [f"{wire.id}: its running current (current_a)"] + missing
    return amps, []


def check_wire(wiring: cm.Wiring, wire: cm.Wire) -> List[cc.Result]:
    rows = _wire_rows(wiring, wire)
    link = _link(wiring, wire)
    # Mains (AC): outside Cirkitt's low-voltage AWG table, as the link check already says
    # (cirkitt_checks.run_checks); no current or drop row may read OK for it (S59, Q-012). The checks
    # still run, so a low-voltage wire tagged with an ac link keeps its WARN and FAIL rows.
    if link is not None and link.elec.net == "ac":
        rows = [r for r in rows if r.verdict in (cc.FAIL, cc.WARN, cc.CANNOT)]
        rows.append(cc.Result(subject(wiring, wire), "mains", cc.SKIP,
                              "Mains wiring follows the electrical code; it is outside these checks."))
    return rows


def _wire_rows(wiring: cm.Wiring, wire: cm.Wire) -> List[cc.Result]:
    out: List[cc.Result] = []
    name = subject(wiring, wire)
    link = _link(wiring, wire)
    net_kind = link.elec.net if link is not None else ""
    # A wire of another net joined to a DCC-fed node: the wiring fault of its link, on the wire itself.
    mixed = cc.check_mixed_net(wiring.system, link) if link is not None else None
    if mixed is not None:
        out.append(cc.Result(name, mixed.check, mixed.verdict, mixed.text, mixed.missing))
    # Terminals that take only some gauges.
    if wire.awg is not None:
        for ref in (wire.a, wire.b):
            part = wiring.part_of(ref[0])
            if part.terminal_pins and ref[1] not in part.terminal_pins:
                continue                      # the gauge range is for its screw terminals only
            if part.wire_awg is not None and not part.wire_awg[0] <= wire.awg <= part.wire_awg[1]:
                place = wiring.places[ref[0]]
                out.append(cc.Result(name, "terminal gauge", cc.WARN,
                                     f"{place.ref} {place.title}'s terminals take {part.wire_awg[0]}-{part.wire_awg[1]} "
                                     f"AWG; {wire.awg} AWG is {'too thick' if wire.awg < part.wire_awg[0] else 'too thin'} "
                                     + ("for them. Join a short pigtail of a gauge they take, with a proper splice."
                                        if wire.awg < part.wire_awg[0] else "for them to clamp well. Use a ferrule.")))
    # A wire on a power link with no net: its link's checks are not done, so neither are its own.
    if link is not None and cc._untagged(link):
        need = [f"{cc.describe(wiring.system, link)}: net (dc or dcc)"]
        need += [f"{wire.id}: {fact}" for fact, value in (("wire gauge (awg)", wire.awg),
                                                          ("one-way length (length_m)", wire.length_m)) if value is None]
        out.append(cc.Result(name, "wire current", cc.CANNOT, cc.NO_NET_TEXT, need))
        out.append(cc.Result(name, "wire voltage drop", cc.CANNOT, cc.NO_NET_TEXT, need))
        return out
    # Current through it, against its gauge.
    amps, missing = wire_current(wiring, wire)
    if wire.awg is None:
        missing = [f"{wire.id}: wire gauge (awg)"] + missing
    if missing:
        out.append(cc.Result(name, "wire current", cc.CANNOT, "Needs the gauge and the current.", missing))
    else:
        bundle = cc.circuit_bundle(link) if link is not None else None
        low, high = cw.ampacity(wire.awg, bundle)
        text = f"{cc._amps(amps)} on {wire.awg} AWG, {cw.rating_text(wire.awg, low, high)}" + cc._derated(wire.awg, bundle)
        if amps <= low:
            out.append(cc.Result(name, "wire current", cc.OK, text))
        elif amps <= high:
            out.append(cc.Result(name, "wire current", cc.WARN,
                                 text + f": above {cw.lower_rating(wire.awg)}. Use a heavier gauge."))
        else:
            out.append(cc.Result(name, "wire current", cc.FAIL,
                                 text + f": above {cw.higher_rating(wire.awg)}. Use a heavier gauge."))
    # Gauge against the booster trip: the only overcurrent protection on track power.
    if net_kind == "dcc":
        out.append(_trip(wiring, wire, link, name))
    # Voltage drop on this conductor.
    out.append(_drop(wiring, wire, link, net_kind, name))
    # Colour convention for track power.
    if net_kind == "dcc" and wire.colour:
        first = wire.colour.replace(",", "/").split("/")[0].strip().lower()
        if first not in TRACK_COLOURS:
            out.append(cc.Result(name, "colour convention", ce.INFO,
                                 f"{wire.colour} on track power; hardware/wiring/README.md uses red/black for track "
                                 "power (a note, not a rule)."))
    return out


def _trip(wiring: cm.Wiring, wire: cm.Wire, link: ls.Link, name: str) -> cc.Result:
    fault = cc.dcc_fault_result(wiring.system, link, name, "wire at trip current")
    if fault:
        return fault
    trip = cc.dcc_trip(wiring.system, link)
    missing = [f"{wire.id}: wire gauge (awg)"] if wire.awg is None else []
    missing += cc.trip_facts(wiring.system, link)
    if missing:
        return cc.Result(name, "wire at trip current", cc.CANNOT, "Needs the gauge and the trip current.", missing)
    over = cc.nec_ceiling_text(trip, wire.awg, "the booster trips at")
    if over:
        return cc.Result(name, "wire at trip current", cc.FAIL, over)
    bundle = cc.circuit_bundle(link)
    low, high = cw.ampacity(wire.awg, bundle)
    text = (f"the booster trips at {cc._amps(trip)}, the only overcurrent protection on track power; "
            f"{wire.awg} AWG is {cw.rating_text(wire.awg, low, high)}" + cc._derated(wire.awg, bundle))
    if trip <= low:
        return cc.Result(name, "wire at trip current", cc.OK, text)
    if trip <= high:
        return cc.Result(name, "wire at trip current", cc.WARN,
                         text + f": an overload under the trip runs it above {cw.lower_rating(wire.awg)}. "
                         "Use a heavier gauge.")
    return cc.Result(name, "wire at trip current", cc.FAIL,
                     text + f": an overload under the trip, above {cw.higher_rating(wire.awg)}, can overheat it "
                     "without tripping. Use a heavier gauge.")


def _drop(wiring: cm.Wiring, wire: cm.Wire, link: Optional[ls.Link], net_kind: str, name: str) -> cc.Result:
    missing = [f"{wire.id}: {fact}" for fact, value in (("wire gauge (awg)", wire.awg),
                                                        ("one-way length (length_m)", wire.length_m)) if value is None]
    if link is None:
        missing.append(f"{wire.id}: the system link it details (link), for its voltage")
        return cc.Result(name, "wire voltage drop", cc.CANNOT, "Needs the gauge, the length and the link.", missing)
    volts = cc.supply_volts(wiring.system, link)
    if volts is None:
        missing.append(f"{wire.id}: the voltage of link {link.src} -> {link.dst} (volts, or supply_v on its supply)")
    if net_kind == "dcc":
        fault = cc.dcc_fault_result(wiring.system, link, name, "wire voltage drop")
        if fault:
            return fault
        trip = cc.dcc_trip(wiring.system, link)          # its own, or the booster output's up the chain
        missing += cc.trip_facts(wiring.system, link)
        if missing:
            return cc.Result(name, "wire voltage drop", cc.CANNOT, "Needs gauge, length, voltage and trip current.", missing)
        drop = trip * cw.ohm_per_m(wire.awg) * wire.length_m
        text = (f"{drop:.2f} V on this conductor at {cc._amps(trip)} (trip) over "
                f"{cw.metres_text(wire.length_m)} of {wire.awg} AWG")
        verdict = cc.OK if drop <= WIRE_DCC_WARN_V else cc.WARN if drop <= WIRE_DCC_FAIL_V else cc.FAIL
        if verdict != cc.OK:
            text += (f" (one conductor's share: {WIRE_DCC_WARN_V:g} V, fail above {WIRE_DCC_FAIL_V:g} V). "
                     "Shorter run or heavier gauge.")
        return cc.Result(name, "wire voltage drop", verdict, text)
    amps, lack = wire_current(wiring, wire)
    missing += lack
    if missing:
        return cc.Result(name, "wire voltage drop", cc.CANNOT, "Needs gauge, length, voltage and current.", missing)
    drop = amps * cw.ohm_per_m(wire.awg) * wire.length_m
    pct = drop / volts * 100
    text = (f"{drop:.3f} V ({pct:.2f}% of {volts:g} V) on this conductor at {cc._amps(amps)} over "
            f"{cw.metres_text(wire.length_m)} of {wire.awg} AWG")
    verdict = cc.OK if pct <= WIRE_DROP_WARN_PCT else cc.WARN if pct <= WIRE_DROP_FAIL_PCT else cc.FAIL
    if verdict != cc.OK:
        text += (f" (one conductor's share: {WIRE_DROP_WARN_PCT:g}%, fail above {WIRE_DROP_FAIL_PCT:g}%). "
                 "Shorter run or heavier gauge.")
    return cc.Result(name, "wire voltage drop", verdict, text)


def run(wiring: Optional[cm.Wiring]) -> List[cc.Result]:
    if wiring is None:
        return []
    out: List[cc.Result] = []
    for wire in wiring.wires:
        out += check_wire(wiring, wire)
    return out


def worst_by_wire(results: List[cc.Result]) -> Dict[str, str]:
    """Wire id -> its worst verdict (FAIL, WARN, CANNOT CHECK, OK, NOT CHECKED), for the schedule and the
    drawing. NOT CHECKED (a mains wire with no other row) ranks below OK and gets no halo."""
    worst: Dict[str, str] = {}
    for r in results:
        wire = r.subject.split(" ", 1)[0]
        if r.verdict not in ORDER:          # notes (INFO) do not colour a wire
            continue
        if wire not in worst or ORDER[r.verdict] < ORDER[worst[wire]]:
            worst[wire] = r.verdict
    return worst
