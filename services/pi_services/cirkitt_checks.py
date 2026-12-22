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
- a power link with no net recorded: CANNOT CHECK, since DC and DCC are checked differently; one into
  any node of a DCC link's feed, its far node included, or out of any DCC-fed node on it, makes that
  link's trip rows CANNOT CHECK too;
- wiring faults on a DCC feed, FAIL on the trip, short and drop rows of every DCC link into or above the
  node: two or more booster outputs feeding one node, and a power link of another net (dc, ac or logic)
  into or out of a DCC-fed node (that link also FAILs on its "net" row). A booster output is told apart
  by its recorded output terminal (``output``, e.g. OUT_1) with its trip_a, never by the link name (free
  text): with no output recorded, each booster output link counts as its own output, and links with
  different trip_a are never one output. Two outputs meeting below a link FAIL it too. A device with its
  own supply terminal (kind sensor, controller or output, not a power source), or a DCC-fed supply with
  supply_v feeding another net out, reads CANNOT CHECK instead, until that terminal is its own node; a
  link of another net taken from a DCC-fed node is not graded against a supply above the DCC link;
- fuses against the wire they protect and the load they carry;
- resistor-and-LED current against the driving pin's limit, and the resistor's power;
- each supply's load against its rating, and a booster's trip current against its supply.

Every result is OK, WARN, FAIL, CANNOT CHECK (naming the facts that are missing) or NOT CHECKED
(outside these checks, such as mains wiring). A missing fact is never filled in with a guess. The
only assumption is stated where it is used: an LED whose forward voltage is not recorded is checked
over 1.8 to 3.2 V, the range of common indicator LEDs, worst case.

The thresholds are the ones recommended in docs/cirkitt-designer.md (decision 9.5); the owner has
not decided them yet. Advice only: nothing here arms, allows or switches anything.

    python3 -m services.pi_services.cirkitt_checks            # report on kitt-system.toml
    python3 -m services.pi_services.cirkitt_checks --json     # the same, as JSON
    python3 -m services.pi_services.cirkitt_checks --system other.toml

Exit status: 0 no FAIL, 1 at least one FAIL, 2 the file cannot be read.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Sequence, Set, Tuple

from services.pi_services import cirkitt_wire as cw
from services.pi_services import link_system as ls

FAIL, WARN, OK, CANNOT, SKIP = "FAIL", "WARN", "OK", "CANNOT CHECK", "NOT CHECKED"
VERDICTS = (FAIL, WARN, OK, CANNOT, SKIP)

# Thresholds recommended in docs/cirkitt-designer.md 9.5, waiting for the owner's decision.
DROP_WARN_PCT, DROP_FAIL_PCT = 3.0, 5.0          # DC: voltage drop as a share of the supply
DCC_DROP_WARN_V, DCC_DROP_FAIL_V = 0.5, 1.0       # DCC: drop at the booster's trip current
SHORT_MARGIN = 2.0                                 # predicted short current >= 2 x trip current
PSU_WARN_SHARE = 0.8                               # continuous load above 80% of a supply's rating
RESISTOR_DERATE = 0.5                              # a resistor runs at no more than half its rating
LED_VF_RANGE = (1.8, 3.2)                          # common indicator LEDs, used only when Vf is missing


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
    return _need(system, up, ["net (dc or dcc): a power link joined to this DCC chain, so the chain is not traced past it"])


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
    if amps <= low:
        return Result(subject, "wire current", OK, where)
    if amps <= high:
        return Result(subject, "wire current", WARN, where + f": above {cw.lower_rating(awg)}. Use a heavier gauge.")
    return Result(subject, "wire current", FAIL, where + f": above {cw.higher_rating(awg)}. Use a heavier gauge.")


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


def _power_in(system: ls.System, ident: str) -> List[ls.Link]:
    """Every power link into ``ident``, mains (ac) included."""
    return [l for l in system.links if l.dst == ident and l.kind == "power"]


def _power_out(system: ls.System, ident: str) -> List[ls.Link]:
    """Every power link out of ``ident``, mains (ac) included."""
    return [l for l in system.links if l.src == ident and l.kind == "power"]


def _dcc_fed(system: ls.System, ident: str) -> bool:
    return any(l.elec.net == "dcc" for l in _incoming_power(system, ident))


def _is_root(system: ls.System, link: ls.Link) -> bool:
    """A booster output link: a DCC link with no DCC link into its source."""
    return link.elec.net == "dcc" and not _dcc_fed(system, link.src)


def output_identity(link: ls.Link) -> tuple:
    """Which booster output a root DCC link comes from, from recorded data only. With ``output``
    recorded (the output terminal, e.g. OUT_1), links from one device with the same output and the same
    trip_a are one output. Otherwise each link is its own output, since a link name is free text. Links
    with different trip_a are never one output."""
    if link.elec.output:
        return ("output", link.src, link.elec.output, link.elec.trip_a)
    return ("link", id(link))


def _output_text(system: ls.System, link: ls.Link) -> str:
    text = describe(system, link)
    return text + (f" output {link.elec.output}" if link.elec.output else "")


def _dcc_below(system: ls.System, link: ls.Link) -> List[str]:
    """Every node a DCC link's current flows on to: down its DCC links from its far end. Two booster
    outputs meeting there put circulating or back-fed current through this link too."""
    nodes: List[str] = []
    stack = [link.dst]
    while stack:
        node = stack.pop()
        if node in nodes:
            continue
        nodes.append(node)
        stack += [l.dst for l in _outgoing_power(system, node) if l.elec.net == "dcc"]
    return nodes


def _booster_outputs(system: ls.System, node: str) -> List[ls.Link]:
    """The booster outputs that feed ``node`` through DCC links, one root link per output identity
    (output_identity), so two feeders from one recorded output into a bus or a ring count once."""
    found: Dict[tuple, ls.Link] = {}
    stack, seen = [node], set()
    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        for up in _incoming_power(system, current):
            if up.elec.net != "dcc":
                continue
            if _is_root(system, up):
                found.setdefault(output_identity(up), up)
            else:
                stack.append(up.src)
    return list(found.values())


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
    """A DCC-fed supply (a rectifier or regulator with supply_v) may feed another net from a separate
    output terminal: its outgoing links of another net need that output modelled, not a FAIL."""
    return _split_node(device) or _is_supply(device)


def _mixed_net_faults(system: ls.System, node: str) -> List[str]:
    """Power links of another net (dc, ac, logic) into or out of a DCC-fed node that cannot be split."""
    if not _dcc_fed(system, node) or _split_node(system.devices[node]):
        return []
    title = system.devices[node].title
    faults = [f"{describe(system, up)} ({up.elec.net}) feeds {title}, which DCC links also feed: "
              "track power and another net are joined" for up in _power_in(system, node) if _other_net(up)]
    if not _is_supply(system.devices[node]):
        faults += [f"{describe(system, out)} ({out.elec.net}) is taken from {title}, which DCC links feed: "
                   "track power and another net are joined" for out in _power_out(system, node) if _other_net(out)]
    return faults


def dcc_faults(system: ls.System, link: ls.Link) -> List[str]:
    """Wiring faults on a DCC link, checked at every node its current flows through or from (its own far
    end included): two or more booster outputs feeding one node (outputs told apart by output_identity),
    checked below the link too, since current between the outputs flows through every link above where
    they meet; and a power link of another net (dc, ac or logic) into or out of a DCC-fed node, unless the
    node is a device with its own supply terminal, or a supply feeding another net out (dcc_notes). Each is
    a sentence naming the links."""
    faults: List[str] = []
    above = _dcc_nodes(system, link)
    for node in above + [n for n in _dcc_below(system, link) if n not in above]:
        title = system.devices[node].title
        outputs = _booster_outputs(system, node)
        # Report where the outputs meet: a node whose own DCC feeds come from different outputs.
        feeds = set()
        for up in _incoming_power(system, node):
            if up.elec.net == "dcc":
                ups = [up] if _is_root(system, up) else _booster_outputs(system, up.src)
                feeds.add(frozenset(output_identity(u) for u in ups))
        if len(outputs) > 1 and len(feeds) > 1:
            text = (f"{title} is fed by more than one booster output: "
                    + "; ".join(_output_text(system, out) for out in outputs))
            if text not in faults:
                faults.append(text)
        for text in (_mixed_net_faults(system, node) if node in above else []):
            if text not in faults:
                faults.append(text)
    return faults


def dcc_notes(system: ls.System, link: ls.Link) -> List[str]:
    """Facts to record before a DCC link can be graded: a device with its own supply terminal (a block
    detector, say) with both a DCC feed and a power link of another net is one node here, so its supply
    terminal must be modelled as its own node before the joined nets can be told apart."""
    notes: List[str] = []
    for node in _dcc_nodes(system, link):
        device = system.devices[node]
        if not _dcc_fed(system, node) or not _split_out(device):
            continue
        ins = _power_in(system, node) if _split_node(device) else []
        for other in ins + _power_out(system, node):
            if _other_net(other):
                note = (f"{describe(system, other)}: {device.title} has a DCC feed and a {other.elec.net} link on "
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


def check_mixed_net(system: ls.System, link: ls.Link) -> Optional[Result]:
    """A power link of another net (dc, ac or logic) into or out of a DCC-fed node: FAIL, or CANNOT CHECK
    when the node is a device with its own supply terminal that must be split first."""
    if link.kind != "power" or not _other_net(link):
        return None
    for node in (link.src, link.dst):
        if not _dcc_fed(system, node):
            continue
        title = system.devices[node].title
        if _split_node(system.devices[node]) or (node == link.src and _is_supply(system.devices[node])):
            return Result(describe(system, link), "net", CANNOT,
                          f"{title} has a DCC feed and this {link.elec.net} link on one node.",
                          _need(system, link, [f"{title}: model its supply terminal as its own node"]))
        return Result(describe(system, link), "net", FAIL,
                      f"Wiring fault: a {link.elec.net} link joined to {title}, which DCC links feed: "
                      "track power and another net are joined.")
    return None


def _fault_result(system: ls.System, link: ls.Link, check: str) -> Optional[Result]:
    return dcc_fault_result(system, link, describe(system, link), check)


def _dcc_walk(system: ls.System, link: ls.Link) -> Tuple[List[List[ls.Link]], bool, List[ls.Link]]:
    """(chains from a booster output to ``link``, whether a loop cut some path short, the power links
    with no net that feed into any chain or into its far node). A booster output is a DCC link with no DCC
    link into its source.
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

    # The far node too: an untagged power link into it may be another supply on this link's wire.
    untagged += [up for up in _incoming_power(system, link.dst) if up is not link and _untagged(up)]
    walk(link, [], {id(link)})
    # And an untagged power link out of any DCC-fed node: it may take track power to a load of another net.
    for node in _dcc_nodes(system, link):
        if _dcc_fed(system, node):
            untagged += [out for out in _outgoing_power(system, node)
                         if _untagged(out) and all(out is not u for u in untagged)]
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
        verdict = OK if drop <= DCC_DROP_WARN_V else WARN if drop <= DCC_DROP_FAIL_V else FAIL
        if verdict != OK:
            text += f" (limit {DCC_DROP_WARN_V} V, fail above {DCC_DROP_FAIL_V} V). Shorter run or heavier gauge."
        return Result(subject, "voltage drop at trip current", verdict, text)
    amps, lack = link_current(system, link)
    missing += lack
    if missing:
        return Result(subject, "voltage drop", CANNOT, "Needs gauge, length, voltage and current.", missing)
    drop = amps * _loop_ohm(link)
    pct = drop / volts * 100
    text = (f"{drop:.3f} V ({pct:.1f}% of {volts:g} V) lost out and back at {_amps(amps)} over "
            f"{cw.metres_text(e.length_m)} of {e.awg} AWG")
    verdict = OK if pct <= DROP_WARN_PCT else WARN if pct <= DROP_FAIL_PCT else FAIL
    if verdict != OK:
        text += f" (limit {DROP_WARN_PCT:g}%, fail above {DROP_FAIL_PCT:g}%). Shorter run or heavier gauge."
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
    if amps >= SHORT_MARGIN * trip:
        return Result(subject, "short at the far end", OK, text)
    if amps >= trip:
        return Result(subject, "short at the far end", WARN,
                      text + f": under {SHORT_MARGIN:g} x the trip current. Do the quarter test there.")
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
    if trip <= low:
        return Result(subject, "wire at trip current", OK, text)
    if trip <= high:
        return Result(subject, "wire at trip current", WARN,
                      text + f": an overload under the trip runs it above {cw.lower_rating(awg)}. Use a heavier gauge.")
    return Result(subject, "wire at trip current", FAIL,
                  text + f": an overload under the trip, above {cw.higher_rating(awg)}, can overheat it without "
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
        (low_vf, high_vf), assumed = LED_VF_RANGE, True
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
        if watts > e.resistor_w * RESISTOR_DERATE:
            warnings.append(f"the resistor dissipates {watts * 1000:.0f} mW, over half its {e.resistor_w:g} W rating")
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
    if share <= PSU_WARN_SHARE:
        return Result(subject, "supply load", OK, text)
    if share <= 1.0:
        return Result(subject, "supply load", WARN, text + f": above {PSU_WARN_SHARE * 100:.0f}% for continuous use.")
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


def run_checks(system: ls.System, source: str = "") -> Report:
    results: List[Result] = []
    for link in system.links:
        mixed = check_mixed_net(system, link)
        if mixed is not None:
            results.append(mixed)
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
    return Report(source, results)


# -- output -----------------------------------------------------------------------------------

def render_text(report: Report) -> str:
    lines = [f"Cirkitt Designer: gauge and load checks for {report.source}",
             "Thresholds as recommended in docs/cirkitt-designer.md (9.5), not yet decided by the owner.",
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
                       "counts": {v: report.count(v) for v in VERDICTS},
                       "results": [asdict(r) for r in report.results],
                       "facts_to_record": report.facts_to_record()}, indent=2) + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--system", default=str(ls.DEFAULT_SYSTEM), help="the wiring file to check")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)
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
