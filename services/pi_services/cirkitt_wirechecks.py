"""cirKITT Designer: gauge and voltage-drop checks on every WIRE (pin to pin), run live while the wiring
is edited. The link-level checks (cirkitt_checks.py) look at a whole power link; these look at each
conductor in the wiring files.

Per wire:

- **current**: the wire's own ``current_a`` if recorded, else the current of the system link it
  details (cirkitt_checks.link_current: recorded, or worked out from the loads). Never guessed.
- **gauge vs current**: against the gauge's two ratings (cirkitt_wire.RATING_BASIS says what they are),
  derated as for links (cirkitt_wire.factor, from the bundle its link records).
- **gauge vs trip current** (DCC wires): the booster trip is the only overcurrent protection on track
  power, so the wire must be rated for the trip of its link (cirkitt_checks.dcc_trip): WARN above the
  lower rating, FAIL above the higher rating (by default; cirkitt_checks.heat_verdict), CANNOT CHECK
  without the gauge.
- **voltage drop on this conductor**: I x R(gauge) x length, one way, with copper's resistance at
  20 degC (as for links). A conductor running hot, at 60 degC, has about 16% more resistance than at
  20 degC, so a drop close to a threshold deserves a margin. A circuit has two conductors
  (out and back), so each gets half of the link's allowance (wire_drop_pct, wire_dcc_v): by default
  WARN above 1.5% and FAIL above 2.5% of the voltage on DC; on DCC at the booster's trip current, WARN
  above 0.25 V, FAIL above 0.5 V.
- **terminal gauge**: a part whose terminals take only some gauges (the EX-CSB1's track terminals: 16
  to 28 AWG, ``ratings.terminal_pins``) gets a WARN for a wire outside that range on those pins.
- **colour convention**: hardware/wiring/README.md says red/black for track power and yellow/black
  for accessories; a track (DCC) or accessory wire in another colour gets a WARN, never a refusal
  (D-334). An accessory wire is a DC power wire fed from the accessory supply (_is_accessory).

Results use cirkitt_checks' verdicts (OK, WARN, FAIL, CANNOT CHECK), and INFO for the colour note.
A mains wire is outside the low-voltage table: one on a mains link (net ``ac``, a link that leaves or enters
a mains-side device whatever its net, or a link above cirkitt_checks.MAINS_MIN_V), or one joined by its
pins to a mains-side device (D-612). Its checks still run, its OK rows are dropped, its WARN and FAIL rows
stay, a CANNOT CHECK row stays only for the wire's own gauge or length (the link's voltage, current and trip
are not asked for: those checks are out of scope), and it gets one ``mains`` NOT CHECKED row. A wire whose link
may be mains (cirkitt_checks.mains_doubt), or joined to a device or a pin that may be on mains, or whose link is
one of several power links between the same devices, reads no OK row and gets a CANNOT CHECK row saying why.
A wire whose status is ``planned`` (cirkitt_model.PLANNED: a design value, not installed, not measured) is
computed like any other, and says so: "OK if built as planned", "WARN as planned", "FAIL as planned", never a
bare OK. What its record does not give stays CANNOT CHECK, naming the fact.
The thresholds are the cirkitt_checks settings (D-334): defaults from docs/cirkitt-designer.md 9.5,
adjustable up to the loose end of their recommended ranges (D-578) and stricter. Advice only.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

from typing import Dict, List, Mapping, Optional, Set, Tuple

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

TRACK_COLOURS = ("red", "black")
ACCESSORY_COLOURS = ("yellow", "black")


def wire_drop_pct() -> Tuple[float, float]:
    """One conductor of a pair, on DC: half of each link-level drop setting (WARN, FAIL), in percent."""
    return cc.setting("dc_drop_warn_pct") / 2, cc.setting("dc_drop_fail_pct") / 2


def wire_dcc_v() -> Tuple[float, float]:
    """One conductor of a pair, on DCC at the trip current: half of each link-level setting (WARN, FAIL), in volts."""
    return cc.setting("dcc_drop_warn_v") / 2, cc.setting("dcc_drop_fail_v") / 2


def _is_accessory(system: ls.System, link: ls.Link) -> bool:
    """DC power from the accessory supply (signals, turnouts, lights): the link's source, or a supply
    above it, is named for accessories."""
    if link.kind != "power" or link.elec.net != "dc":
        return False
    devices = [system.devices[link.src]] + cc.upstream_supplies(system, link.src)
    return any("accessor" in d.title.lower() or "acc" in d.id.lower().split("_") for d in devices)


ORDER = {cc.FAIL: 0, cc.WARN: 1, cc.CANNOT: 2, cc.PLANNED_OK: 3, cc.OK: 4, cc.SKIP: 5}
PLANNED_TEXT = " On planned numbers: not installed, not measured."


def subject(wiring: cm.Wiring, wire: cm.Wire) -> str:
    return f"{wire.id} {cm.describe_pin(wiring, wire.a)} -> {cm.describe_pin(wiring, wire.b)}"


Sides = Tuple[Set[str], Set[str]]


def _links(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> List[ls.Link]:
    """Every system link between the two devices of the link the wire details, the most severe first (mains, may
    be mains, DCC, DC, no net, then logic links), never in file order (#261 R261-B9)."""
    system = wiring.system
    found = [l for l in system.links if (l.src, l.dst) == wire.link]
    if len(found) < 2:
        return found
    sides = cc.mains_sides(system) if sides is None else sides
    from services.pi_services import cirkitt_erc as ce     # here: it imports this package's checks first

    def rank(link: ls.Link) -> int:
        if ce.link_mains(wiring, link, sides[0]):
            return 0
        if cc.mains_unsure(system, link, sides):
            return 1
        return {"dcc": 2, "dc": 3}.get(link.elec.net, 4 if link.kind == "power" else 5)
    return sorted(found, key=rank)


def _link(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> Optional[ls.Link]:
    return next(iter(_links(wiring, wire, sides)), None)


def _power_links(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> List[ls.Link]:
    """The links the wire may detail that bring power: with more than one, its current and voltage cannot be told."""
    return [l for l in _links(wiring, wire, sides) if l.kind == "power" or l.elec.net in ("ac", "dc", "dcc")]


def wire_current(wiring: cm.Wiring, wire: cm.Wire, link: Optional[ls.Link] = None) -> Tuple[Optional[float], List[str]]:
    if wire.current_a is not None:
        return wire.current_a, []
    link = link if link is not None else _link(wiring, wire)
    if link is None:
        return None, [f"{wire.id}: its running current (current_a), or the system link it details (link)"]
    amps, missing = cc.link_current(wiring.system, link)
    if amps is None:
        return None, [f"{wire.id}: its running current (current_a)"] + missing
    return amps, []


def mains_reason(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> str:
    """Why ``wire`` is mains, "" when it is not: its link is mains (cirkitt_erc.link_mains: net, place or
    volts, as cirkitt_checks.mains_reason, read with the part files), or its net joins a pin of a mains-side
    device (a wire with no link, D-612 F1)."""
    from services.pi_services import cirkitt_erc as ce     # here: it imports this package's checks first
    sides = cc.mains_sides(wiring.system) if sides is None else sides
    link = _link(wiring, wire, sides)
    if link is not None:
        reason = ce.link_mains(wiring, link, sides[0])
        if reason:
            return reason
    for place, _pin, side, _why in _sided_pins(wiring, wire, sides):
        if side == "mains":
            return f"on the mains side, joined to {wiring.places[place].title}"
    return ""


def _sided_pins(wiring: cm.Wiring, wire: cm.Wire, sides) -> List[Tuple[str, str, str, str]]:
    """(place, pin, "mains" or "unknown", why) for each pin on the wire's net that is on mains by its place, or may
    be: the ERC's own split (cirkitt_erc.pin_sides), so the two never disagree (R3-N3, R261-A1, R261-V1)."""
    from services.pi_services import cirkitt_erc as ce     # here: it imports this package's checks first
    out: List[Tuple[str, str, str, str]] = []
    for place, pin in _net_pins(wiring, wire):
        side = ce.pin_sides(wiring.system, place, wiring.part_of(place), sides).get(pin)
        if side is not None:
            out.append((place, pin) + side)
    return out


def _net_pins(wiring: cm.Wiring, wire: cm.Wire) -> Tuple[cm.PinRef, ...]:
    """The pins on the wire's net. The nets are worked out once for a wiring and its wires, as mains_wires keeps its
    answer: they were worked out again for every wire and every question."""
    global _NETS_CACHE
    if _NETS_CACHE is None or _NETS_CACHE[0] is not wiring or _NETS_CACHE[1] is not wiring.wires:
        _NETS_CACHE = (wiring, wiring.wires, {wid: tuple(net.pins) for net in wiring.nets() for wid in net.wires})
    return _NETS_CACHE[2].get(wire.id, ())


_NETS_CACHE: Optional[Tuple[cm.Wiring, tuple, Dict[str, Tuple[cm.PinRef, ...]]]] = None


def mains_wires(wiring: Optional[cm.Wiring]) -> List[str]:
    """The ids of the wires that are mains (mains_reason) or may be (may_be_mains), for the animation's current
    colours (D-612 N4): neither is shaded against the low-voltage rating (#261 round 10)."""
    if wiring is None:
        return []
    global _MAINS_CACHE
    if _MAINS_CACHE is not None and _MAINS_CACHE[0] is wiring and _MAINS_CACHE[1] is wiring.wires:
        return list(_MAINS_CACHE[2])
    sides = cc.mains_sides(wiring.system)
    found = [wire.id for wire in wiring.wires
             if mains_reason(wiring, wire, sides) or any(need for _why, need in may_be_mains(wiring, wire, sides))]
    _MAINS_CACHE = (wiring, wiring.wires, tuple(found))         # the overlay asks on every render
    return found


_MAINS_CACHE: Optional[Tuple[cm.Wiring, tuple, Tuple[str, ...]]] = None


def _unsure_joined(wiring: cm.Wiring, wire: cm.Wire, sides: Sides) -> List[str]:
    """A wire whose net joins a pin of a device downstream of mains with no recorded voltage: what to record."""
    if not sides[1]:
        return []
    for place, _pin in _net_pins(wiring, wire):
        if place in sides[1]:
            return cc.mains_unsure_facts(wiring.system, place, sides)
    return []


def _doubtful_pins(wiring: cm.Wiring, wire: cm.Wire, sides: Sides) -> List[str]:
    """The pins on the wire's net that may be on mains though their device's voltage is known (a contact rated 120 V
    in a [[loads]] port, R261-A1; an unrated pin of a PSU, R261-V1): the fact that would settle each."""
    return list(dict.fromkeys(why for place, _pin, side, why in _sided_pins(wiring, wire, sides)
                              if side == "unknown" and place not in sides[1]))


DOUBTFUL_PIN_TEXT = "It is joined to a pin that may be on mains, so no row reads OK until that is settled."


def may_be_mains(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> List[Tuple[str, List[str]]]:
    """(why, the facts to record) for each reason a wire that is not mains (mains_reason) may be: its link is held
    in doubt (cirkitt_checks.mains_doubt: out of or into a device in doubt, Z261-2; through a fuse into a
    mains-side device, ruling 3), or failing that its net joins a device in doubt (#261 round 3 F4); and a pin on
    its net that may be on mains. The facts are [] where a reason does not apply. No row of such a wire reads OK."""
    sides = cc.mains_sides(wiring.system) if sides is None else sides
    chosen = _link(wiring, wire, sides)
    why, need = cc.mains_doubt(wiring.system, chosen, sides) if chosen is not None else ("", [])
    if not need:
        why, need = cc.MAINS_UNSURE_TEXT, _unsure_joined(wiring, wire, sides)
    return [(why, need), (DOUBTFUL_PIN_TEXT, _doubtful_pins(wiring, wire, sides))]


# Checks a mains wire is outside of: a CANNOT CHECK row for them keeps only the wire's own facts (M2).
MAINS_OUT_OF_SCOPE = ("wire current", "wire voltage drop", "wire at trip current")


def check_wire(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> List[cc.Result]:
    """The wire's rows. On a planned wire no row reads a bare OK (_as_planned)."""
    rows = _check_wire(wiring, wire, sides)
    return [_as_planned(r) for r in rows] if wire.status == cm.PLANNED else rows


def _as_planned(row: cc.Result) -> cc.Result:
    if row.verdict not in cc.AS_PLANNED:         # CANNOT CHECK and NOT CHECKED say nothing about the numbers
        return row
    verdict = cc.PLANNED_OK if row.verdict == cc.OK else row.verdict
    text = row.text if row.text.endswith(".") else row.text + "."
    return cc.Result(row.subject, row.check, verdict, text + PLANNED_TEXT, row.missing, True)


def _check_wire(wiring: cm.Wiring, wire: cm.Wire, sides: Optional[Sides] = None) -> List[cc.Result]:
    sides = cc.mains_sides(wiring.system) if sides is None else sides          # once per wire, or per run
    links, chosen = _power_links(wiring, wire, sides), _link(wiring, wire, sides)
    rows = _wire_rows(wiring, wire, chosen)
    for other in (l for l in links if l is not chosen):      # a WARN or FAIL on any link it may detail is kept
        rows += [r for r in _wire_rows(wiring, wire, other) if r.verdict in (cc.FAIL, cc.WARN) and r not in rows]
    # Mains: outside cirKITT's low-voltage AWG table, as the link check already says
    # (cirkitt_checks.run_checks); no current or drop row may read OK for it (S59, Q-012). The checks
    # still run, so a low-voltage wire tagged as mains keeps its WARN and FAIL rows.
    reason = mains_reason(wiring, wire, sides)
    if reason:
        own = (f"{wire.id}: wire gauge", f"{wire.id}: one-way length")
        kept: List[cc.Result] = []
        for r in rows:
            if r.verdict in (cc.FAIL, cc.WARN):
                kept.append(r)
            elif r.verdict == cc.CANNOT and r.check not in MAINS_OUT_OF_SCOPE:
                kept.append(r)
            elif r.verdict == cc.CANNOT:
                facts = [m for m in r.missing if m.startswith(own)]
                if facts:
                    kept.append(cc.Result(r.subject, r.check, r.verdict, "Needs the wire's own facts.", facts))
        rows = kept + [cc.Result(subject(wiring, wire), "mains", cc.SKIP, cc.mains_text(reason))]
        return rows
    for why, need in may_be_mains(wiring, wire, sides):
        if need:
            # It may be mains (D-612 review M2): no row reads OK, and it asks for the fact that settles it.
            rows = [r for r in rows if r.verdict != cc.OK]
            rows.append(cc.Result(subject(wiring, wire), "mains side", cc.CANNOT, why, need))
    if len(links) > 1:
        rows = [r for r in rows if r.verdict != cc.OK]
        rows.append(cc.Result(subject(wiring, wire), "link", cc.CANNOT,
                              f"{len(links)} power links join {wire.link[0]} to {wire.link[1]}, so its current and "
                              "voltage cannot be told: no row of it reads OK.",
                              [f"{wire.id}: which of them it details: " + "; ".join(cc.describe(wiring.system, l) for l in links)]))
    return rows


def _wire_rows(wiring: cm.Wiring, wire: cm.Wire, link: Optional[ls.Link]) -> List[cc.Result]:
    out: List[cc.Result] = []
    name = subject(wiring, wire)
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
    amps, missing = wire_current(wiring, wire, link)
    if wire.awg is None:
        missing = [f"{wire.id}: wire gauge (awg)"] + missing
    if missing:
        out.append(cc.Result(name, "wire current", cc.CANNOT, "Needs the gauge and the current.", missing))
    else:
        bundle = cc.circuit_bundle(link) if link is not None else None
        low, high = cw.ampacity(wire.awg, bundle)
        text = f"{cc._amps(amps)} on {wire.awg} AWG, {cw.rating_text(wire.awg, low, high)}" + cc._derated(wire.awg, bundle)
        verdict = cc.heat_verdict(amps, low, high)
        if verdict == cc.OK:
            out.append(cc.Result(name, "wire current", cc.OK, text))
        else:
            out.append(cc.Result(name, "wire current", verdict,
                                 text + f": above {cc.heat_limit(wire.awg, verdict)}. Use a heavier gauge."))
    # Gauge against the booster trip: the only overcurrent protection on track power.
    if net_kind == "dcc":
        out.append(_trip(wiring, wire, link, name))
    # Voltage drop on this conductor.
    out.append(_drop(wiring, wire, link, net_kind, name))
    # Colour convention for track and accessory power: a warning, never a refusal (D-334).
    if net_kind == "dcc":
        what, colours = "track power", TRACK_COLOURS
    elif link is not None and _is_accessory(wiring.system, link):
        what, colours = "accessory power", ACCESSORY_COLOURS
    else:
        what, colours = "", ()
    if colours and wire.colour:
        first = wire.colour.replace(",", "/").split("/")[0].strip().lower()
        if first not in colours:
            out.append(cc.Result(name, "colour convention", cc.WARN,
                                 f"{wire.colour} on {what}; hardware/wiring/README.md uses {'/'.join(colours)} "
                                 f"for {what}. Check the wire, or record its colour."))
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
    verdict = cc.heat_verdict(trip, low, high)
    if verdict == cc.OK:
        return cc.Result(name, "wire at trip current", cc.OK, text)
    if verdict == cc.WARN:
        return cc.Result(name, "wire at trip current", cc.WARN,
                         text + f": an overload under the trip runs it above {cc.heat_limit(wire.awg, cc.WARN)}. "
                         "Use a heavier gauge.")
    return cc.Result(name, "wire at trip current", cc.FAIL,
                     text + f": an overload under the trip, above {cc.heat_limit(wire.awg, cc.FAIL)}, can overheat it "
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
        warn_v, fail_v = wire_dcc_v()
        verdict = cc.OK if drop <= warn_v else cc.WARN if drop <= fail_v else cc.FAIL
        if verdict != cc.OK:
            text += (f" (one conductor's share: {warn_v:g} V, fail above {fail_v:g} V). "
                     "Shorter run or heavier gauge.")
        return cc.Result(name, "wire voltage drop", verdict, text)
    amps, lack = wire_current(wiring, wire, link)
    missing += lack
    if missing:
        return cc.Result(name, "wire voltage drop", cc.CANNOT, "Needs gauge, length, voltage and current.", missing)
    drop = amps * cw.ohm_per_m(wire.awg) * wire.length_m
    pct = drop / volts * 100
    text = (f"{drop:.3f} V ({pct:.2f}% of {volts:g} V) on this conductor at {cc._amps(amps)} over "
            f"{cw.metres_text(wire.length_m)} of {wire.awg} AWG")
    warn_pct, fail_pct = wire_drop_pct()
    verdict = cc.OK if pct <= warn_pct else cc.WARN if pct <= fail_pct else cc.FAIL
    if verdict != cc.OK:
        text += (f" (one conductor's share: {warn_pct:g}%, fail above {fail_pct:g}%). "
                 "Shorter run or heavier gauge.")
    return cc.Result(name, "wire voltage drop", verdict, text)


def run(wiring: Optional[cm.Wiring], settings: Optional[Mapping[str, object]] = None,
        settings_source: str = "", flag_settings: bool = True) -> List[cc.Result]:
    """Every wire's checks. ``settings`` are used for this run only (cirkitt_checks.settings_in_use).
    A setting outside its recommended range gets a WARN first (D-334), unless ``flag_settings`` is False
    because the link report beside it already has it."""
    if wiring is None:
        return []
    out: List[cc.Result] = []
    with cc.settings_in_use(settings, settings_source):
        if flag_settings:
            out += cc.settings_results()
        sides = cc.mains_sides(wiring.system)
        for wire in wiring.wires:
            out += check_wire(wiring, wire, sides)
    return out


def worst_by_wire(results: List[cc.Result]) -> Dict[str, str]:
    """Wire id -> its worst verdict (FAIL, WARN, CANNOT CHECK, OK, NOT CHECKED), for the schedule and the
    drawing. NOT CHECKED (a mains wire with no other row) ranks below OK and gets no halo."""
    worst: Dict[str, str] = {}
    for r in results:
        wire = r.subject.split(" ", 1)[0]
        if r.verdict not in ORDER or r.check == "setting out of range":   # notes and settings flags
            continue                                                       # do not colour a wire
        if wire not in worst or ORDER[r.verdict] < ORDER[worst[wire]]:
            worst[wire] = r.verdict
    return worst


SHORT_CHECKS = {"wire current": "current", "wire voltage drop": "drop", "wire at trip current": "trip"}


def shown_by_wire(results: List[cc.Result]) -> Dict[str, str]:
    """Wire id -> what the schedule's Checks column says: the worst verdict in words ("WARN as planned"), with
    the checks that cannot be done and the ones that pass: "CANNOT CHECK trip, drop; current OK if built as
    planned"."""
    worst = worst_by_wire(results)
    out: Dict[str, str] = {}
    for wire, verdict in worst.items():
        rows = [r for r in results if r.subject.split(" ", 1)[0] == wire and r.verdict in ORDER
                and r.check != "setting out of range"]
        text = next(r.shown() for r in rows if r.verdict == verdict)

        def names(*verdicts: str) -> str:
            return ", ".join(dict.fromkeys(SHORT_CHECKS.get(r.check, r.check) for r in rows if r.verdict in verdicts))
        passed = names(cc.OK, cc.PLANNED_OK)
        if verdict == cc.CANNOT and passed:
            good = next(r for r in rows if r.verdict in (cc.OK, cc.PLANNED_OK))
            text += f" {names(cc.CANNOT)}; {passed} {good.shown()}"
        elif verdict in (cc.FAIL, cc.WARN) and names(cc.CANNOT):
            text = f"{names(verdict)} {text}; {cc.CANNOT} {names(cc.CANNOT)}"
        out[wire] = text
    return out
