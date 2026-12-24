"""Cirkitt Designer's electrical rules check (ERC) over KITT's wiring files.

Checks the nets that the wires make (cirkitt_model.py), in the spirit of KiCad's ERC, with each
pin's electrical type from the parts library:

- one net, one name: the wires of a net must not carry different net names;
- no fights: two outputs or two supplies on one net;
- nothing floating: an input with nothing that drives it; a supply input with no supply; an
  open-collector output with no pull-up (a BD20's LOGIC needs one). A pull-up is a pin in the place's
  ``pullups`` (INPUT_PULLUP) or a resistor whose other end is on a dc supply (a power_out pin that is not
  a dcc track output) whose part's logic rail is fed through a chain that reaches a source, each feed with
  its return on the fed part's ground (a powered Pi's USB port or a fed hub counts for a USB-fed part),
  and which shares a ground (by pins and bridges) with the open-collector part; a rail shorted to its
  own return or to that ground is no pull-up and no feed;
  a resistor with a free end is no pull-up, and one returned to ground is a pull-down;
- no-connect pins stay unconnected; a wire joins two different pins;
- the system level and the wiring agree: the wires that say they detail a link in
  kitt-system.toml must join that link's two devices;
- D-267 (SAFETY), checked first: nothing is wired to a Raspberry Pi's header pins. A wire may end only on
  the Pi's USB-A host ports (to a USB device port of another part), its USB-C power input (PWR_IN from the
  5 V plus pin of a Pi supply part, GND from its minus) or its fan, PCIe (J20) and RTC battery connectors
  (to the matching pin of the matching accessory part). Every other pin on that net must be allowed there,
  and a net other than ground must not join two Pi connectors.
- turnout shorts (SAFETY, D-323, D-001): a short recorded on the layout with some turnout positions
  (``[[short]]``, such as M-15: B5 shorts with T3 and T4 both closed, B6 with both thrown, the shorts
  supervised_drive.py keeps every drive away from) is an ERROR until its fix (``fixed``) and the date of
  its retest (``retested``) are both recorded, then OK naming them. Each M-15 short with no matching ``[[short]]`` is CANNOT CHECK. A turnout
  whose ``blocks`` are missing or incomplete is CANNOT CHECK, and so is its group; turnouts that share a
  block need, for every combination of their positions, every block they join in a fixed ``[[short]]``
  or a ``[[no_short]]`` test record, else CANNOT CHECK naming the combinations. Unknown is never clear.

Pin assignments and the firmware cross-check (a sketch's pin constants) belong to the device
inventory (``hardware/wiring/inventory.toml`` and kitt_inventory.py, added by the device inventory work,
PR 71), which owns the pin table.

Results are ERROR, WARN, OK, CANNOT CHECK or INFO. Advice only: nothing here touches hardware.

    python3 -m services.pi_services.cirkitt_erc          # check kitt-system.toml and its wiring files
    python3 -m services.pi_services.cirkitt_erc --nets   # also list every net and its pins

Exit status: 0 no ERROR, 1 at least one ERROR, 2 a file cannot be read.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import argparse
import itertools
import pathlib
import re
import sys
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple

from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls

# D-267 (SAFETY): nothing is wired to the Raspberry Pi's header pins; the Pi connects to other boards only
# through its USB ports (D-333: a USB-to-serial adapter, not the debug UART). PI_HEADER_RULE is the same
# wording as the inventory rule (kitt_inventory.PI_HEADER_RULE, #168) and a test keeps them equal; the
# exact exceptions are in PI_RULE_DETAIL, used in the finding and editor texts.
PI_HEADER_RULE = "nothing is wired to the Raspberry Pi's header pins; the Pi connects only through its USB ports (D-267)"
PI_RULE_DETAIL = ("the Pi connects to other boards only through its USB-A host ports (J5 and a USB-to-serial adapter, "
                  "D-333); its USB-C port is its own power input only, from its own supply, never data (a data use "
                  "would make the Pi a USB device, against D-553); the fan, NVMe base and RTC battery connect only to "
                  "their own accessory parts")
# The Pi pins a wire may end on, by connector in hardware/parts/raspberry-pi-5.toml (a test keeps these lists
# equal to the part file's USB_A, USB_C, FAN and J20 connectors; RTC_BAT is in its OTHER connector). Every
# other Pi pin (the J8 header, the debug UART, HDMI, ...) is refused whatever is at the other end; a HAT on J8
# is a wire to Pi header pins, so it is refused too.
PI_CONNECTORS = {
    "USB_A": ("USB_1", "USB_2", "USB_3", "USB_4"),
    "USB_C": ("PWR_IN", "GND"),
    "FAN": ("FAN_5V", "FAN_PWM", "FAN_GND", "FAN_TACH"),
    "J20": ("PCIE_5V_1", "PCIE_5V_2", "PCIE_GND_3", "PCIE_CLK_P", "PCIE_CLK_N", "PCIE_GND_6", "PCIE_RX_P",
            "PCIE_RX_N", "PCIE_GND_9", "PCIE_TX_P", "PCIE_TX_N", "PCIE_GND_12", "PCIE_PWR_EN", "PCIE_DET_WAKE",
            "PCIE_CLKREQ_N", "PCIE_RST_B"),
    "RTC_BAT": ("RTC_BAT",),
}
PI_PIN_CONNECTOR = {pin: conn for conn, pins in PI_CONNECTORS.items() for pin in pins}
PI_USB_PINS = frozenset(PI_CONNECTORS["USB_A"] + PI_CONNECTORS["USB_C"])

# Parts are named by exact id: the parts library has no field that marks a Pi or a Pi accessory, and part
# files are not edited here. A part id that looks like a Pi or an accessory but is in none of these tables
# is a D-267 ERROR (D-001), so a new part file is added to the right table before it is wired. The pattern
# catches "raspberry-pi5", "raspberrypi-4b", "compute-module-5" and "rpi-cm5", and leaves out Pico boards
# themselves ("raspberry-pico", "rpi-pico", "raspberry-pi-pico-w"; RP2040 and RP2350 boards do not match),
# which are microcontrollers, not Pi computers. An accessory id such as "raspberry-pi-ups-pico" is caught. No supply, cooler, NVMe base or RTC battery
# part file exists yet, so today every wire on PWR_IN, GND, FAN, J20 or RTC_BAT reads ERROR: the safe default.
PI_BOARD_IDS = frozenset({"raspberry-pi-5", "raspberry-pi-4"})
# A Pi supply: PWR_IN only from the plus pin of one of its dc [[drives]] ports of about 5 V, GND only from
# that port's minus pin.
PI_SUPPLY_IDS = frozenset({"raspberry-pi-psu-27w"})
PI_SUPPLY_VOLTS = (4.75, 5.25)
# The other accessories, pin by pin: Pi pin -> the accessory pins allowed on it.
PI_ACCESSORY_PINS: Dict[str, Dict[str, FrozenSet[str]]] = {
    "raspberry-pi-cooler": {pin: frozenset({pin}) for pin in PI_CONNECTORS["FAN"]},
    "raspberry-pi-nvme-base": {pin: frozenset({pin, "PCIE_5V" if "5V" in pin else "PCIE_GND" if "GND" in pin else pin})
                               for pin in PI_CONNECTORS["J20"]},
    "raspberry-pi-rtc-battery": {"RTC_BAT": frozenset({"BAT_POS"})},
}
# A Pi USB-A host port joins only a USB device port: a part's single USB port pin ("USB": the Mega's USB-B,
# the CSB1's USB-C, a receiver's plug, the Maestro's Mini-B) or a hub's upstream port. A hub's downstream
# ports are host ports, and a power pin such as USB_VBUS is not a data port: both are refused.
USB_DEVICE_PINS = frozenset({"USB", "USB_UP"})
# USB isolators, by exact part id: an isolator on a Pi USB path separates the device's ground from the Pi's.
# No isolator part file exists yet (the Adafruit USB isolator, product 2107, is the expected one), so today
# every device on a Pi USB path shares the Pi ground.
USB_ISOLATOR_IDS = frozenset({"adafruit-usb-isolator-2107"})
PI_LOOKALIKE = re.compile(r"(^|-)(rpi|raspi|raspberry-?pi|compute-?module|pi-?\d|cm\d)")
PICO_BOARD = re.compile(r"^(raspberry-?(pi-?)?|rpi-?)pico([-a-z0-9]*)$")      # a Pico board itself only


def is_pi_lookalike(part_id: str) -> bool:
    """An id that looks like a Pi or a Pi accessory but is in none of the tables (a Pico is not one)."""
    name = part_id.lower().replace("_", "-")
    return (bool(PI_LOOKALIKE.search(name)) and not PICO_BOARD.match(name)
            and part_id not in PI_BOARD_IDS and part_id not in PI_SUPPLY_IDS and part_id not in PI_ACCESSORY_PINS)

ERROR, WARN, OK, CANNOT, INFO = "ERROR", "WARN", "OK", "CANNOT CHECK", "INFO"
LEVELS = (ERROR, WARN, OK, CANNOT, INFO)
DRIVERS = ("output", "power_out", "bidirectional", "tri_state", "open_collector", "open_emitter")


@dataclass
class Finding:
    level: str
    rule: str
    subject: str
    text: str


def _pins_text(wiring: cm.Wiring, refs: Sequence[cm.PinRef]) -> str:
    return ", ".join(cm.describe_pin(wiring, ref) for ref in refs)


def _return_pin(part: cm.Part, pin: str) -> bool:
    """A ground or return pin: named GND or NEG, or the minus of a dc port the part drives or loads."""
    return ("GND" in pin.upper() or "NEG" in pin.upper()
            or any(pin == port.minus for port in part.drives + part.loads if port.kind == "dc"))


# The power inputs that feed each part's logic rail (and the supply pins it makes from it), where a part
# has more than one power input. A part not listed here with one power input is fed by that input; with
# more than one, the check cannot tell and says so. A USB pin feeds when it is wired to a Raspberry Pi's
# USB port or to the downstream port of a hub that is itself fed. Maestro: VIN feeds the logic and the
# 5V (out) pin; VSRV_POS feeds the servos only (pololu-mini-maestro-12.toml notes, guide p.16 and p.91).
# Mega: VIN, the barrel jack or USB feed the 5 V rail. The Genesys hub is bus powered from its upstream port.
LOGIC_FEEDS: Dict[str, Tuple[str, ...]] = {
    "arduino-mega-2560": ("VIN", "JACK_POS", "USB"),
    "pololu-mini-maestro-12": ("VIN",),
    "usb-hub-genesys-0610": ("USB_UP",),
}


def _closure(wiring: cm.Wiring) -> Tuple[Dict[cm.PinRef, cm.PinRef], Dict[cm.PinRef, List[cm.PinRef]]]:
    """Each wired pin -> its group, with every part's bridges followed to the end, and each group's pins.
    Nets are compared by these groups, never by name: two separate nets can share a name."""
    parent: Dict[cm.PinRef, cm.PinRef] = {}

    def find(x: cm.PinRef) -> cm.PinRef:
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for wire in wiring.wires:
        parent[find(wire.a)] = find(wire.b)
    for place in {ref[0] for ref in list(parent)}:
        for x, y in wiring.part_of(place).bridges:
            parent[find((place, x))] = find((place, y))
    groups = {ref: find(ref) for ref in list(parent)}
    members: Dict[cm.PinRef, List[cm.PinRef]] = {}
    for ref, group in groups.items():
        members.setdefault(group, []).append(ref)
    return groups, members


def _unpowered(wiring: cm.Wiring, groups: Dict[cm.PinRef, cm.PinRef], members: Dict[cm.PinRef, List[cm.PinRef]],
               place: str, seen: frozenset = frozenset()) -> Optional[str]:
    """Why the part at ``place`` has no power on its logic rail, or None when a feed chain reaches a source.
    A part with no power input is a source. A part never feeds itself, and a dcc track output is no feed."""
    part = wiring.part_of(place)
    inputs = [pin.name for pin in part.pins if pin.type == "power_in"]
    feeds = LOGIC_FEEDS.get(part.id)
    if feeds is None:
        if not inputs:
            return None
        if len(inputs) > 1:
            return (f"is on a part whose file does not say which of {', '.join(inputs)} feeds it, "
                    "so the check cannot tell whether it is powered")
        feeds = tuple(inputs)
    seen = seen | {place}
    own_returns = {groups[(place, pin.name)] for pin in part.pins
                   if _return_pin(part, pin.name) and (place, pin.name) in groups}
    for feed in feeds:
        if (place, feed) not in groups:
            continue
        usb = part.pin(feed) is not None and part.pin(feed).type != "power_in"
        for ref in members[groups[(place, feed)]]:
            if ref[0] in seen:
                continue
            other = wiring.part_of(ref[0])
            if usb:
                # A USB cable brings its own ground; the Pi or hub upstream must itself be powered.
                upstream = (is_pi_part(other.id) and ref[1].startswith("USB_")) or ref[1].startswith("USB_DS")
                if upstream and _unpowered(wiring, groups, members, ref[0], seen) is None:
                    return None
                continue
            if wiring.pin(ref).type != "power_out":
                continue
            if any(ref[1] in (port.plus, port.minus) and port.kind != "dc" for port in other.drives):
                continue
            # A feed counts only when its return reaches this part's ground: the feeder's dc drives minus,
            # else its ground pins, must share a pin group with one of this part's return pins.
            ports = [port for port in other.drives if ref[1] == port.plus and port.kind == "dc"]
            feeder_returns = [(ref[0], port.minus) for port in ports] or \
                             [(ref[0], pin.name) for pin in other.pins if _return_pin(other, pin.name)]
            feeder_groups = {groups[r] for r in feeder_returns if r in groups}
            if not feeder_groups & own_returns:
                continue
            # A feed shorted to its own return or to the fed part's ground feeds nothing.
            if groups[(place, feed)] in own_returns | feeder_groups:
                continue
            if _unpowered(wiring, groups, members, ref[0], seen) is None:
                return None
    return "is on a part that nothing powers"


def _supply_problem(wiring: cm.Wiring, groups: Dict[cm.PinRef, cm.PinRef],
                    members: Dict[cm.PinRef, List[cm.PinRef]], supply: cm.PinRef,
                    collectors: Sequence[cm.PinRef]) -> Optional[str]:
    """Why this power_out pin is not a pull-up supply for these open-collector pins, or None when it is."""
    part = wiring.part_of(supply[0])
    for port in part.drives:
        if supply[1] in (port.plus, port.minus) and port.kind != "dc":
            return f"is a {port.kind} output, not a dc supply"
    unpowered = _unpowered(wiring, groups, members, supply[0])
    if unpowered is not None:
        return unpowered
    ports = [port for port in part.drives if supply[1] == port.plus and port.kind == "dc"]
    returns = [(supply[0], port.minus) for port in ports] or \
              [(supply[0], pin.name) for pin in part.pins if _return_pin(part, pin.name)]
    return_groups = {groups[ref] for ref in returns if ref in groups}
    if groups.get(supply) in return_groups:
        return "is shorted to its own return"
    for oc in collectors:
        oc_part = wiring.part_of(oc[0])
        grounds = {groups[(oc[0], pin.name)] for pin in oc_part.pins
                   if _return_pin(oc_part, pin.name) and (oc[0], pin.name) in groups}
        if groups.get(supply) in grounds:
            return f"is shorted to the ground of {cm.describe_pin(wiring, oc)}"
        if oc[0] == supply[0]:
            continue
        if not grounds & return_groups:
            return f"shares no ground with {cm.describe_pin(wiring, oc)}"
    return None


def check_nets(wiring: cm.Wiring) -> List[Finding]:
    found: List[Finding] = []
    nets = wiring.nets()
    net_of: Dict[cm.PinRef, cm.Net] = {ref: net for net in nets for ref in net.pins}
    groups, members = _closure(wiring)
    for wire in wiring.wires:
        if wire.a == wire.b:
            found.append(Finding(ERROR, "wire", wire.id, f"joins {cm.describe_pin(wiring, wire.a)} to itself."))
        for ref in (wire.a, wire.b):
            if wiring.pin(ref).type == "no_connect":
                found.append(Finding(ERROR, "no-connect", wire.id,
                                     f"{cm.describe_pin(wiring, ref)} must not be connected."))
    for net in nets:
        subject = f"net {net.name}"
        if len(net.names) > 1:
            found.append(Finding(ERROR, "net name", subject, f"its wires carry different names: {', '.join(net.names)}."))
        elif not net.names:
            found.append(Finding(INFO, "net name", subject, f"no wire names this net ({', '.join(net.wires)})."))
        supplies = cm.pins_of_type(wiring, net, ("power_out",))
        outputs = cm.pins_of_type(wiring, net, ("output",))
        if len(supplies) > 1:
            found.append(Finding(ERROR, "two supplies", subject, f"{_pins_text(wiring, supplies)} drive one net."))
        if len(outputs) > 1 or (outputs and supplies):
            found.append(Finding(ERROR, "two outputs", subject,
                                 f"{_pins_text(wiring, outputs + supplies)} fight over one net."))
        inputs = cm.pins_of_type(wiring, net, ("input",))
        if inputs and not cm.pins_of_type(wiring, net, DRIVERS):
            found.append(Finding(WARN, "floating input", subject,
                                 f"nothing drives {_pins_text(wiring, inputs)}."))
        loads = cm.pins_of_type(wiring, net, ("power_in",))
        if loads and not supplies:
            found.append(Finding(WARN, "no supply", subject, f"nothing supplies {_pins_text(wiring, loads)}."))
        collectors = cm.pins_of_type(wiring, net, ("open_collector",))
        if collectors:
            pulled = [ref for ref in net.pins if ref[1] in wiring.places[ref[0]].pullups]
            notes: List[str] = []
            for ref in net.pins:
                if wiring.places[ref[0]].part != "resistor":
                    continue
                # A resistor is a pull-up only when its other end is on a powered dc supply on a shared ground.
                ends = [net_of.get((ref[0], pin.name)) for pin in wiring.part_of(ref[0]).pins if pin.name != ref[1]]
                others = [end for end in ends if end is not None and end is not net]
                supplies_seen = [pin for end in others for pin in cm.pins_of_type(wiring, end, ("power_out",))]
                problems = {pin: _supply_problem(wiring, groups, members, pin, collectors)
                            for pin in supplies_seen}
                if any(problem is None for problem in problems.values()):
                    pulled.append(ref)
                elif problems:
                    notes.extend(f"{cm.describe_pin(wiring, ref)} goes to {cm.describe_pin(wiring, pin)}, which "
                                 f"{problem}" for pin, problem in problems.items())
                elif any(_return_pin(wiring.part_of(pin[0]), pin[1]) for end in others for pin in end.pins):
                    notes.append(f"{cm.describe_pin(wiring, ref)} is a pull-down: its other end is on "
                                 f"{', '.join(end.name for end in others)}")
                elif others:
                    notes.append(f"{cm.describe_pin(wiring, ref)} goes to {', '.join(end.name for end in others)}, "
                                 "which no supply drives, so it is not a pull-up")
                elif any(end is net for end in ends):
                    notes.append(f"{cm.describe_pin(wiring, ref)} has both ends on this net")
                else:
                    notes.append(f"{cm.describe_pin(wiring, ref)} has a free end, so it pulls nothing up")
            if pulled:
                found.append(Finding(OK, "pull-up", subject, f"{_pins_text(wiring, collectors)} pulled up by "
                                     f"{_pins_text(wiring, pulled)}."))
            else:
                found.append(Finding(WARN, "pull-up", subject, f"{_pins_text(wiring, collectors)} has no pull-up: "
                                     "the input will float when the output is off"
                                     + "".join(f"; {note}" for note in notes) + "."))
    return found


def _joined(wiring: cm.Wiring, wires: Sequence[cm.Wire], src: str, dst: str) -> bool:
    """Do these wires (and the parts' bridges) join a pin of src to a pin of dst?"""
    adjacency: Dict[cm.PinRef, Set[cm.PinRef]] = {}
    for wire in wires:
        adjacency.setdefault(wire.a, set()).add(wire.b)
        adjacency.setdefault(wire.b, set()).add(wire.a)
    # Follow bridges from every pin reached so far, including pins reached through another bridge, so
    # chained bridges (a-b, b-c, c-d) are one path.
    pending = list(adjacency)
    while pending:
        ref = pending.pop()
        for x, y in wiring.part_of(ref[0]).bridges:
            if ref[1] in (x, y):
                other = (ref[0], y if ref[1] == x else x)
                if other not in adjacency:
                    pending.append(other)
                adjacency.setdefault(ref, set()).add(other)
                adjacency.setdefault(other, set()).add(ref)
    start = [ref for ref in adjacency if ref[0] == src]
    seen, stack = set(start), list(start)
    while stack:
        ref = stack.pop()
        if ref[0] == dst:
            return True
        for nxt in adjacency.get(ref, ()):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return False


def check_links(wiring: cm.Wiring) -> List[Finding]:
    found: List[Finding] = []
    by_link: Dict[Tuple[str, str], List[cm.Wire]] = {}
    for wire in wiring.wires:
        if wire.link is not None:
            by_link.setdefault(wire.link, []).append(wire)
    for (src, dst), wires in by_link.items():
        subject = f"link {src} -> {dst}"
        ids = ", ".join(w.id for w in wires)
        if _joined(wiring, wires, src, dst):
            found.append(Finding(OK, "link detail", subject, f"wires {ids} join {src} to {dst}."))
        else:
            found.append(Finding(ERROR, "link detail", subject,
                                 f"wires {ids} say they detail this link but do not join {src} to {dst}."))
    undetailed = [l for l in wiring.system.links if (l.src, l.dst) not in by_link]
    if undetailed:
        found.append(Finding(INFO, "link detail", "kitt-system.toml",
                             f"{len(undetailed)} of {len(wiring.system.links)} links have no wires yet "
                             "(drawn as today, not detailed)."))
    from services.pi_services import cirkitt_usb     # here, not at the top: it imports this module
    return found + cirkitt_usb.check(wiring)


def is_pi_accessory(part_id: str) -> bool:
    return part_id in PI_SUPPLY_IDS or part_id in PI_ACCESSORY_PINS


def is_pi_part(part_id: str) -> bool:
    """A Raspberry Pi board, by exact id (PI_BOARD_IDS); never one of its accessories."""
    return part_id in PI_BOARD_IDS


def _is_ground(pin: str) -> bool:
    return "GND" in pin


def _allowed(wiring: cm.Wiring, pi_pin: str, ref: cm.PinRef) -> bool:
    """May ``ref`` (a pin of another part) be joined to the Pi pin ``pi_pin``? Pin by pin, never by part alone."""
    connector = PI_PIN_CONNECTOR.get(pi_pin)
    part = wiring.part_of(ref[0])
    if connector is None or is_pi_part(part.id):
        return False                                  # a header pin, or another Pi (another board)
    if connector == "USB_A":
        if wiring.pin(ref).type == "power_out" or ref[1] in {p.plus for p in part.drives}:
            return False                              # a supply back-feeding the Pi's port
        return ref[1] in USB_DEVICE_PINS and not is_pi_accessory(part.id)
    if connector == "USB_C":
        if part.id not in PI_SUPPLY_IDS:
            return False
        conductor = _conductors(part)
        five = _five_volt_ports(part)
        five_pins = {x for p in five for x in (p.plus, p.minus)}
        if any(ref[1] == p.plus for p in part.drives if p not in five) and ref[1] not in five_pins:
            return False                              # the plus of a port other than 5 V only (a 12 V plus bridged on)
        return conductor.get(ref[1]) in {conductor.get(p.plus if pi_pin == "PWR_IN" else p.minus) for p in five}
    return ref[1] in PI_ACCESSORY_PINS.get(part.id, {}).get(pi_pin, frozenset())


def _conductors(part: cm.Part) -> Dict[str, str]:
    """Each pin of ``part`` -> one name for the conductor it is on (pins joined by the part's bridges)."""
    parent = {pin.name: pin.name for pin in part.pins}

    def find(x: str) -> str:
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for x, y in part.bridges:
        parent[find(x)] = find(y)
    return {name: find(name) for name in list(parent)}


def _pi_nets(wiring: cm.Wiring) -> List[cm.Net]:
    """The nets of the wires with every part's bridges followed to the end (the full closure, as
    _conductors), so a foreign pin behind a chain of bridges is on the net. Used by the D-267 check only."""
    parent: Dict[cm.PinRef, cm.PinRef] = {}

    def find(x: cm.PinRef) -> cm.PinRef:
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for wire in wiring.wires:
        parent[find(wire.a)] = find(wire.b)
    for place in {ref[0] for ref in list(parent)}:
        for x, y in wiring.part_of(place).bridges:
            parent[find((place, x))] = find((place, y))
    groups: Dict[cm.PinRef, List[cm.PinRef]] = {}
    for ref in list(parent):
        groups.setdefault(find(ref), []).append(ref)
    nets = []
    for members in groups.values():
        pins = tuple(sorted(members))
        wires = tuple(w.id for w in wiring.wires if w.a in members)
        nets.append(cm.Net(f"N?{pins[0][0]}:{pins[0][1]}", pins, wires, ()))
    return nets


def _five_volt_ports(part: cm.Part) -> List[cm.Port]:
    """The dc drives ports of about 5 V: the ports a Pi supply may put on PWR_IN and GND."""
    return [p for p in part.drives if p.kind == "dc" and p.volts is not None
            and PI_SUPPLY_VOLTS[0] <= p.volts <= PI_SUPPLY_VOLTS[1]]


def _counts_on_net(wiring: cm.Wiring, ref: cm.PinRef, ends: Set[cm.PinRef]) -> bool:
    """Is ``ref`` (a pin of another part on a Pi net) checked? A wire end always is, and so is every pin of a part
    in no Pi table. Inside a Pi supply or accessory, a pin reached only through its bridges is checked when it
    is a source: a power_out pin or a drives port pin, apart from the accessory's own table pins (an RTC battery's
    cell on BAT_POS) and a supply's 5 V port pins (with power_out pins bridged to them, such as a second VBUS)."""
    part = wiring.part_of(ref[0])
    if ref in ends or not is_pi_accessory(part.id):
        return True
    pin = part.pin(ref[1])
    in_ports = {x for port in part.drives for x in (port.plus, port.minus)}
    power_out = pin is not None and pin.type == "power_out"
    if part.id in PI_SUPPLY_IDS:
        five = _five_volt_ports(part)
        five_pins = {x for port in five for x in (port.plus, port.minus)}
        if ref[1] in five_pins:
            return False
        other_ports = {x for port in part.drives if port not in five for x in (port.plus, port.minus)}
        conductor = _conductors(part)
        return ref[1] in other_ports or (power_out and conductor.get(ref[1]) not in {conductor.get(x) for x in five_pins})
    table = {x for pins in PI_ACCESSORY_PINS.get(part.id, {}).values() for x in pins}
    return (power_out or ref[1] in in_ports) and ref[1] not in table


def _wire_at(wiring: cm.Wiring, pin: cm.PinRef) -> str:
    """The wire that ends on ``pin``, else the pin itself, so two violations never share a key by accident."""
    return next((w.id for w in wiring.wires if pin in (w.a, w.b)), f"{pin[0]}:{pin[1]}")


def pi_header_ends(wiring: cm.Wiring) -> List[Tuple[str, cm.PinRef, cm.PinRef]]:
    """(wire id, Pi pin, offending pin) for every D-267 violation, so the editor can refuse any change that
    adds one (even to a draft that holds one already) and export can refuse a draft holding one:
    - a wire end on a Pi pin outside the allowed connectors, or whose other end is not allowed on that pin;
    - on every net with a Pi pin (other wires and bridges included): a pin of another part that no Pi pin of
      the net allows; Pi pins of two boards; on a ground net, a Pi pin that is not a ground; on any other
      net, more than one Pi conductor (bridged pins are one), or more than one other pin on a USB net;
    - a supply on PWR_IN and GND, by conductor and over every drives port: a plus on PWR_IN with its minus
      wired anywhere but the Pi's GND net, a minus on the GND net with its plus wired anywhere but PWR_IN, a
      split rail's COM on the GND net with its other rail wired, or a second supply.
    Nets here follow every part's bridges to the end (_pi_nets), so a pin behind a bridge chain counts."""
    out: List[Tuple[str, cm.PinRef, cm.PinRef]] = []
    for place in wiring.places.values():
        if is_pi_lookalike(place.part):
            out.append((place.id, (place.id, ""), (place.id, "")))     # placed, in no table: refused (D-001)
    for wire in wiring.wires:
        for ref, other in ((wire.a, wire.b), (wire.b, wire.a)):
            if not is_pi_part(wiring.places[ref[0]].part):
                continue
            conductor = _conductors(wiring.part_of(ref[0]))
            group = ([q for q, c in conductor.items() if c == conductor.get(ref[1])] if not _is_ground(ref[1])
                     else [ref[1]]) or [ref[1]]
            if other[0] == ref[0] or not any(_allowed(wiring, q, other) for q in group):
                out.append((wire.id, ref, other))
    all_nets = _pi_nets(wiring)
    ends = {ref for wire in wiring.wires for ref in (wire.a, wire.b)}
    for net in all_nets:
        pis = [p for p in net.pins if is_pi_part(wiring.places[p[0]].part)]
        if not pis:
            continue
        on_net = [w for w in wiring.wires if w.a in net.pins]

        def wire_of(pin: cm.PinRef) -> str:
            touching = [w.id for w in on_net if pin in (w.a, w.b)] or [w.id for w in on_net if w.a in pis or w.b in pis]
            return (touching or [w.id for w in on_net] or ["?"])[0]

        anchor = pis[0]
        bad = [p for p in pis if p[0] != anchor[0]]
        # Pins of other parts on the net (_counts_on_net says which pins inside a Pi supply or accessory count).
        foreign = [p for p in net.pins if p not in pis and _counts_on_net(wiring, p, ends)]
        if any(_is_ground(p[1]) for p in pis):
            bad += [p for p in pis if p[0] == anchor[0] and not _is_ground(p[1])]
            bad += [p for p in foreign if not any(_allowed(wiring, a[1], p) for a in pis)]
        else:
            # One conductor per net: the Pi's bridged pins (PCIE_5V_1 and PCIE_5V_2) are one; two conductors
            # on one net (a jumper on the accessory side, for example) are refused. The conductor allows the
            # union of what its pins allow.
            conductor = _conductors(wiring.part_of(anchor[0]))
            bad += [p for p in pis if p[0] == anchor[0]
                    and conductor.get(p[1], p[1]) != conductor.get(anchor[1], anchor[1])]
            bad += [p for p in foreign if not any(_allowed(wiring, a[1], p) for a in pis)]
            if PI_PIN_CONNECTOR.get(anchor[1]) in ("USB_A", "USB_C"):
                # One USB-A port joins one device; one supply on PWR_IN. Counted by conductor, so a supply's
                # bridged VBUS pins wired side by side are one.
                keys = list(dict.fromkeys((p[0], _conductors(wiring.part_of(p[0])).get(p[1], p[1])) for p in foreign))
                bad += [p for p in foreign
                        if (p[0], _conductors(wiring.part_of(p[0])).get(p[1], p[1])) in keys[1:]]
        out += [(wire_of(p), anchor, p) for p in dict.fromkeys(bad)]
    # Supplies, by conductor (bridged pins are one), over every drives port of the part, whatever its voltage:
    # a port whose plus is on PWR_IN has its minus on the Pi's GND net or unwired; a port whose minus is on the
    # GND net has its plus on PWR_IN or unwired; a port with its minus on PWR_IN or its plus on the GND net (a
    # split rail's COM) has its other pin unwired. One supply only on PWR_IN and GND.
    net_of = {ref: net for net in all_nets for ref in net.pins if net.wires}
    for place in wiring.places.values():
        if not is_pi_part(place.part):
            continue
        pwr, gnd = net_of.get((place.id, "PWR_IN")), net_of.get((place.id, "GND"))
        targets = [n for n in (pwr, gnd) if n is not None]
        supplies = list(dict.fromkeys(p[0] for n in targets for p in n.pins
                                      if wiring.places[p[0]].part in PI_SUPPLY_IDS))
        for extra in supplies[1:]:
            pin = next(p for n in targets for p in n.pins if p[0] == extra)
            out.append((_wire_at(wiring, pin), (place.id, "PWR_IN" if pwr and pin in pwr.pins else "GND"), pin))
        for sid in supplies[:1]:
            part = wiring.part_of(sid)
            conductor = _conductors(part)

            def where(pin_name: str) -> Tuple[Optional[cm.Net], cm.PinRef]:
                pins = [(sid, q) for q, c in conductor.items() if c == conductor.get(pin_name)]
                wired = [q for q in pins if q in net_of]
                hit = next((q for q in wired if q in ends), wired[0] if wired else (sid, pin_name))
                return (net_of[hit] if hit in net_of else None), hit
            for port in part.drives:
                (pn, phit), (mn, mhit) = where(port.plus), where(port.minus)
                checks = ((pwr is not None and pn is pwr, mn, gnd, mhit, "GND"),
                          (gnd is not None and mn is gnd, pn, pwr, phit, "PWR_IN"),
                          (pwr is not None and mn is pwr, pn, None, phit, "PWR_IN"),
                          (gnd is not None and pn is gnd, mn, None, mhit, "GND"))
                for on_pi, other_net, allowed_net, hit, pi_pin in checks:
                    if on_pi and other_net is not None and other_net is not allowed_net:
                        out.append((_wire_at(wiring, hit), (place.id, pi_pin), hit))
            # Port pairing: when the supply is on both PWR_IN and GND, one 5 V port has its plus on PWR_IN and
            # its minus on GND, by conductor; two 5 V ports, a split rail or a stacked supply are refused.
            on_pwr = {conductor.get(p[1]) for p in (pwr.pins if pwr else ()) if p[0] == sid}
            on_gnd = {conductor.get(p[1]) for p in (gnd.pins if gnd else ()) if p[0] == sid}
            if on_pwr and on_gnd and not any(conductor.get(port.plus) in on_pwr and conductor.get(port.minus) in on_gnd
                                             for port in _five_volt_ports(part)):
                pin = next((p for p in gnd.pins if p[0] == sid and p in ends),
                           next(p for p in gnd.pins if p[0] == sid))
                out.append((_wire_at(wiring, pin), (place.id, "GND"), pin))
            # Every wired conductor of a supply on PWR_IN or on the Pi's GND net: either its 5 V plus on PWR_IN,
            # or the minus of a 5 V port, on the Pi's GND net, whose plus is on PWR_IN or unwired. Anything else
            # (the lower minus of a stacked supply, a second port, a 12 V port bridged on, the far end of a
            # supply sitting on the Pi ground alone) is refused, wherever it is wired.
            if on_pwr or on_gnd:
                wired: Dict[str, List[cm.PinRef]] = {}
                for (q_place, q_pin), net in net_of.items():
                    if q_place == sid:
                        wired.setdefault(conductor.get(q_pin, q_pin), []).append((q_place, q_pin))
                good_minus = {conductor.get(port.minus) for port in _five_volt_ports(part)
                              if conductor.get(port.plus) in on_pwr or conductor.get(port.plus) not in wired} & on_gnd
                for c, pins in wired.items():
                    if c in on_pwr or c in good_minus:
                        continue
                    pin = next((q for q in pins if q in ends), pins[0])
                    out.append((_wire_at(wiring, pin), (place.id, "GND"), pin))
        # A listed accessory (not a supply) attached to this Pi has wires only on its table pins: an RTC battery's
        # BAT_NEG wired anywhere is refused, whether or not its part file declares the cell as a drives port.
        for other in wiring.places.values():
            table = PI_ACCESSORY_PINS.get(other.part)
            attached = [n for n in all_nets if n.wires and any(q[0] == place.id for q in n.pins)
                        and any(q[0] == other.id for q in n.pins)]
            if not table or not attached:
                continue
            allowed_pins = {x for pins in table.values() for x in pins}
            anchor = next(q for q in attached[0].pins if q[0] == place.id)
            for wire in wiring.wires:
                for end in (wire.a, wire.b):
                    if end[0] == other.id and end[1] not in allowed_pins:
                        out.append((wire.id, anchor, end))
        # Any part with a drives port whose plus is on a pin of this Pi (an RTC battery's cell on RTC_BAT, a
        # cooler declaring FAN_GND as a plus): its minus, if wired, is on the Pi's GND net.
        pi_nets = [n for n in all_nets if n.wires and any(q[0] == place.id for q in n.pins)]
        for other in wiring.places.values():
            if other.id == place.id or is_pi_part(other.part):
                continue
            part = wiring.part_of(other.id)
            conductor = _conductors(part)
            for port in part.drives:
                def net_with(pin_name: str) -> Tuple[Optional[cm.Net], cm.PinRef]:
                    pins = [(other.id, q) for q, c in conductor.items() if c == conductor.get(pin_name)]
                    for n in pi_nets + [n for n in all_nets if n.wires]:
                        hit = next((q for q in pins if q in n.pins), None)
                        if hit is not None:
                            return n, next((q for q in pins if q in n.pins and q in ends), hit)
                    return None, (other.id, pin_name)
                plus_net, _ = net_with(port.plus)
                minus_net, minus_hit = net_with(port.minus)
                if (plus_net is not None and plus_net in pi_nets and minus_net is not None
                        and (gnd is None or minus_net is not gnd)):
                    out.append((_wire_at(wiring, minus_hit), (place.id, "GND"), minus_hit))
    out += _usb_ground_ends(wiring, all_nets)
    return list(dict.fromkeys(out))


def _is_ground_pin(pin: cm.Pin) -> bool:
    """A device's ground: a pin named GND, or one whose part file notes say it is GND (the CSB1's PWR_IN_NEG)."""
    return "GND" in pin.name.upper() or any(note.upper().startswith("GND") for note in pin.notes)


def _usb_paths(wiring: cm.Wiring, pi_place: str, nets: List[cm.Net]) -> Tuple[Dict[str, str], List[Tuple[cm.Net, str]]]:
    """Walk this Pi's USB paths: (place -> the Pi USB port it hangs from, [(USB net visited, Pi USB port)]). USB is
    modelled as one pin, so the USB cable's ground, which joins the device's ground to the Pi's, is not a wire in
    the files. A hub passes the path on through its other USB pins; an isolator (USB_ISOLATOR_IDS) stops it."""
    net_of = {ref: net for net in nets for ref in net.pins if net.wires}
    todo = [(net_of[(pi_place, pin)], pin) for pin in PI_CONNECTORS["USB_A"] if (pi_place, pin) in net_of]
    visited: List[Tuple[cm.Net, str]] = []
    tied: Dict[str, str] = {}
    while todo:
        net, port = todo.pop(0)
        if any(net is n for n, _ in visited):
            continue
        visited.append((net, port))
        for place in dict.fromkeys(q[0] for q in net.pins):
            part = wiring.places[place].part
            if place == pi_place or place in tied or part in USB_ISOLATOR_IDS or is_pi_part(part):
                continue
            tied[place] = port
            for pin in wiring.part_of(place).pins:
                if pin.name.upper().startswith("USB") and (place, pin.name) in net_of:
                    todo.append((net_of[(place, pin.name)], port))
    return tied, visited


def usb_tied_places(wiring: cm.Wiring, pi_place: str, nets: Optional[List[cm.Net]] = None) -> List[str]:
    """The places on a USB path from this Pi's USB-A ports with no isolator between (see _usb_paths)."""
    return list(_usb_paths(wiring, pi_place, nets if nets is not None else _pi_nets(wiring))[0])


def _joined_conductors(part: cm.Part) -> Dict[str, str]:
    """Each drives-port conductor of ``part`` -> one name for the group its drives ports join (a stacked supply's
    cells are one group; two isolated ports are two)."""
    conductor = _conductors(part)
    parent: Dict[str, str] = {}

    def find(x: str) -> str:
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for port in part.drives:
        a, b = conductor.get(port.plus, port.plus), conductor.get(port.minus, port.minus)
        parent[find(a)] = find(b)
    return {c: find(c) for c in list(parent)}


def _usb_ground_ends(wiring: cm.Wiring, nets: List[cm.Net]) -> List[Tuple[str, cm.PinRef, cm.PinRef]]:
    """D-267 on the Pi's ground as the USB cables extend it: the Pi's GND net and the ground nets of every device
    on a Pi USB path with no isolator are one conductor. Refused: a drives port with a dcc pin on it (a track
    output); two conductors of one part on it that its drives ports join (a supply shorted through the USB
    grounds); and on every USB net of the path, a pin whose conductor is power_out or a drives plus (a supply,
    charger or 5 V rail back-feeding the Pi). These findings name the Pi USB port with a key of their own
    ("USB_n/GND", "USB_n/VBUS"), so they never stand in for another D-267 finding."""
    out: List[Tuple[str, cm.PinRef, cm.PinRef]] = []
    net_of = {ref: net for net in nets for ref in net.pins if net.wires}
    for pi in wiring.places.values():
        if not is_pi_part(pi.part):
            continue
        tied, visited = _usb_paths(wiring, pi.id, nets)
        fed: Set[Tuple[str, str]] = set()
        for net, port in visited:
            for ref in net.pins:
                if ref[0] == pi.id:
                    continue
                part = wiring.part_of(ref[0])
                conductor = _conductors(part)
                c = conductor.get(ref[1], ref[1])
                group = [q for q, cc in conductor.items() if cc == c] or [ref[1]]
                pluses = {port_.plus for port_ in part.drives}
                if ((ref[0], c) not in fed and any((part.pin(q) is not None and part.pin(q).type == "power_out")
                                                   or q in pluses for q in group)):
                    fed.add((ref[0], c))                  # one finding per conductor
                    out.append((_wire_at(wiring, ref), (pi.id, f"{port}/VBUS"), ref))
        # The ground the USB cables extend: the Pi's own ground pins and the ground nets of the places the walk
        # reached. Only pins reached from a tied place's ground carry a Pi USB port; a finding is reported on
        # those, naming that port, so a fault on the Pi's own GND net alone is left to the rules above.
        ground: Set[cm.PinRef] = {(pi.id, pin.name) for pin in wiring.part_of(pi.id).pins if _is_ground(pin.name)}
        port_of: Dict[cm.PinRef, str] = {}
        for place, port in tied.items():
            for pin in wiring.part_of(place).pins:
                if _is_ground_pin(pin):
                    port_of.setdefault((place, pin.name), port)
        for ref, port in list(port_of.items()):
            if ref in net_of:
                for q in net_of[ref].pins:
                    port_of.setdefault(q, port)
        for ref in list(ground):
            if ref in net_of:
                ground |= set(net_of[ref].pins)
        ground |= set(port_of)
        for place in wiring.places.values():
            if place.id == pi.id:
                continue
            part = wiring.part_of(place.id)
            conductor = _conductors(part)
            joined = _joined_conductors(part)
            hits: Dict[str, List[Tuple[cm.PinRef, bool]]] = {}
            seen: Set[str] = set()
            for port_ in part.drives:
                for name in (port_.plus, port_.minus):
                    c = conductor.get(name, name)
                    if c in seen:
                        continue
                    seen.add(c)
                    pins = [(place.id, q) for q, cc in conductor.items() if cc == c]
                    hit = next((q for q in pins if q in ground and q in net_of), None)
                    if hit is None:
                        continue
                    hits.setdefault(joined.get(c, c), []).append((hit, port_.kind == "dcc"))
            for group_hits in hits.values():
                for hit, dcc in group_hits:
                    if hit in port_of and (dcc or len(group_hits) > 1):
                        out.append((_wire_at(wiring, hit), (pi.id, f"{port_of[hit]}/GND"), hit))
    return out


def describe_pi_violation(wiring: cm.Wiring, ref: cm.PinRef, other: cm.PinRef) -> str:
    if ref[1] == "":
        place = wiring.places[ref[0]]
        return (f"{place.ref} {place.title} is part {place.part}, which looks like a Raspberry Pi or a Pi accessory "
                "but is in none of cirkitt_erc's Pi tables (PI_BOARD_IDS, PI_SUPPLY_IDS, PI_ACCESSORY_PINS): add it "
                f"to the right table before it is placed or wired (D-001): {PI_HEADER_RULE}; {PI_RULE_DETAIL}.")
    pin, joined = cm.describe_pin(wiring, ref), cm.describe_pin(wiring, other)
    if ref[1].endswith("/GND"):
        port = ref[1].split("/")[0]
        return (f"{joined} is on the Pi's ground through the USB cable on {ref[0]}:{port} (a device on a Pi USB "
                "path with no isolator shares the Pi's ground): a supply across two grounds or a track output on "
                f"ground is a short through the Pi: {PI_HEADER_RULE}; {PI_RULE_DETAIL}.")
    if ref[1].endswith("/VBUS"):
        port = ref[1].split("/")[0]
        return (f"{joined} is a power source on the USB path of {ref[0]}:{port} (power_out or a supply plus on a "
                f"USB net of the path): it can back-feed the Pi: {PI_HEADER_RULE}; {PI_RULE_DETAIL}.")
    if ref[1] not in PI_PIN_CONNECTOR:
        what = f"{pin} is a Raspberry Pi pin that is not a USB port or an accessory connector (joined to {joined})"
    else:
        what = (f"{pin} is joined to {joined}, which is not allowed on the Pi's {PI_PIN_CONNECTOR[ref[1]]} "
                "connector or on that net")
    return f"{what}: {PI_HEADER_RULE}; {PI_RULE_DETAIL}."


def check_pi_header(wiring: cm.Wiring) -> List[Finding]:
    found = [Finding(ERROR, "D-267", wire_id, describe_pi_violation(wiring, ref, other))
             for wire_id, ref, other in pi_header_ends(wiring)]
    return found


SHORT_RULE = "turnout short"


def _positions(short: cm.Short) -> str:
    return ", ".join(f"{ident} {position}" for ident, position in short.turnouts)


# M-15 (D-323): the shorts recorded on the oval's south straight. Each needs a matching [[short]].
M15 = (((("T3", "closed"), ("T4", "closed")), "B5"), ((("T3", "thrown"), ("T4", "thrown")), "B6"))
MAX_GROUP = 4      # turnouts sharing blocks; 2 ** n position combinations each need a record


def _groups(turnouts: Sequence[cm.Turnout], records: Sequence[cm.Short]) -> List[List[str]]:
    """Turnouts joined by a shared block, or named together in one [[short]] or [[no_short]]. A record that
    names a turnout with blocks also joins the turnouts it names that have none (G-blockless), and one that
    lists a block joins the turnouts it names to every turnout on that block (R269-A6)."""
    links = [{t.id} for t in turnouts]
    for a in turnouts:
        for b in turnouts:
            if set(a.blocks) & set(b.blocks):
                links.append({a.id, b.id})
    known = {t.id for t in turnouts}
    for r in records:
        link = {t for t, _ in r.turnouts} | {t.id for t in turnouts if set(t.blocks) & set(r.blocks)}
        if link & known:
            links.append(link)
    groups: List[Set[str]] = []
    for link in links:
        joined = [g for g in groups if g & link]
        for g in joined:
            groups.remove(g)
            link = link | g
        groups.append(set(link))
    return [sorted(g) for g in groups if g]


def _blocks_gap(turnout: cm.Turnout) -> str:
    """Why a turnout's blocks are not fully recorded, or "" (R269-A1, A3)."""
    if not turnout.blocks:
        return "record blocks (the blocks its routes join)"
    missing = cm.OVAL_BLOCKS.get(turnout.id, frozenset()) - set(turnout.blocks)
    if missing:
        return (f"blocks leaves out {', '.join(sorted(missing))}, which the layout map joins at {turnout.id} "
                "(kitt/layouts/oval-4x8/README.md)")
    if len(set(turnout.blocks)) < 2:
        return "blocks names one block only, and a turnout's routes join at least two; record the others"
    return ""


def _mark(subject: str, placeholder: bool) -> str:
    return subject + " [placeholder]" if placeholder else subject


def check_turnout_shorts(wiring: cm.Wiring) -> List[Finding]:
    """D-323 and M-15: shorts between blocks through turnout positions. Recorded and not fixed: ERROR."""
    found: List[Finding] = []
    status = {t.id: t.status for t in wiring.turnouts}
    for short in wiring.shorts:
        subject = _mark(f"{', '.join(short.blocks)} with {_positions(short)}", short.status == ls.PLACEHOLDER
                        or any(status.get(t) == ls.PLACEHOLDER for t, _ in short.turnouts))
        if short.is_fixed:
            found.append(Finding(OK, SHORT_RULE, subject, f"short recorded ({short.source}); fix recorded: "
                                 f"{short.fixed}; retested {short.retested}. supervised_drive.py keeps its own "
                                 "D-323 guard until the owner records the fix there."))
        else:
            found.append(Finding(ERROR, SHORT_RULE, subject,
                                 f"{', '.join(short.blocks)} shorts with {_positions(short)} ({short.source}). "
                                 "D-323: no train through these blocks and turnouts until the fix and its retest "
                                 "are recorded (fixed and retested on this [[short]])."
                                 + (f" Recorded so far: fixed: {short.fixed}; no retested date, so it is not known "
                                    "to be fixed." if short.fixed else "")
                                 + (f" Recorded so far: retested {short.retested}; no fixed text says what was done."
                                    if short.retested else "")))
    for positions, block in M15:
        if not any(short.turnouts == positions and block in short.blocks for short in wiring.shorts):
            text = ", ".join(f"{t} {p}" for t, p in positions)
            found.append(Finding(CANNOT, SHORT_RULE, f"M-15 {block}",
                                 f"M-15 records {block} shorting with {text}; no matching [[short]] (these "
                                 "positions, block " + block + ") is recorded. Record T3, T4 and this [[short]] "
                                 "(D-001, D-323)."))
    for test in wiring.no_shorts:
        # a test of other blocks than the short's does not contradict it (R269-A2)
        clash = [s for s in wiring.shorts if s.turnouts == test.turnouts
                 and (not test.blocks or set(test.blocks) & set(s.blocks))]
        if clash:
            placeholder = (any(r.status == ls.PLACEHOLDER for r in [test] + clash)
                           or any(status.get(t) == ls.PLACEHOLDER for t, _ in test.turnouts))
            found.append(Finding(CANNOT, SHORT_RULE, _mark(f"records for {_positions(test)}", placeholder),
                                 f"a [[no_short]] ({test.source}) and a [[short]] ({clash[0].source}) record the same "
                                 "positions for the same block(s); which one holds is not known (D-001)."))
    records = wiring.shorts + wiring.no_shorts
    gaps = {t.id: _blocks_gap(t) for t in wiring.turnouts}
    for turnout in wiring.turnouts:
        if gaps[turnout.id]:
            found.append(Finding(CANNOT, SHORT_RULE, _mark(f"turnout {turnout.id}", turnout.status == ls.PLACEHOLDER),
                                 f"not known to be free of shorts; {gaps[turnout.id]} "
                                 "(D-001: unknown is not clear)."))
    with_blocks = [t for t in wiring.turnouts if t.blocks]
    for group in _groups(with_blocks, records):
        mine = [r for r in records if {t for t, _ in r.turnouts} == set(group)]
        placeholder = (any(status.get(t) == ls.PLACEHOLDER for t in group)
                       or any(r.status == ls.PLACEHOLDER for r in mine))
        subject = _mark("turnouts " + ", ".join(group), placeholder)
        if len(group) > MAX_GROUP:
            found.append(Finding(CANNOT, SHORT_RULE, subject, f"more than {MAX_GROUP} turnouts share blocks; "
                                 "their position combinations are not checked here."))
            continue
        unfixed = [s for s in wiring.shorts if not s.is_fixed and {t for t, _ in s.turnouts} & set(group)]
        if unfixed:
            found.append(Finding(ERROR, SHORT_RULE, subject, "an unfixed short is recorded on these turnouts ("
                                 + "; ".join(_positions(s) for s in unfixed) + "); D-323 applies."))
            continue
        # A fixed [[short]] covers only the blocks it lists (R269-A2). A [[no_short]] covers its positions
        # only if it lists every other block the group's turnouts join (NB-noshort-blocks; no blocks: all).
        joined = {b for t in with_blocks if t.id in group for b in t.blocks}
        partial = False
        uncovered = []
        for combo in itertools.product(cm.TURNOUT_POSITIONS, repeat=len(group)):
            chosen = dict(zip(group, combo))
            # a record covers a combination only if it names every turnout of the group (B-subset)
            fixed = {b for s in wiring.shorts if dict(s.turnouts) == chosen for b in s.blocks}
            tests = [r for r in wiring.no_shorts if dict(r.turnouts) == chosen]
            if fixed >= joined or any(not r.blocks or set(r.blocks) | fixed >= joined for r in tests):
                continue
            partial = partial or bool(tests)
            uncovered.append(", ".join(f"{t} {p}" for t, p in chosen.items())
                             + (f" (only {', '.join(sorted(fixed))} fixed)" if fixed else ""))
        why = []
        if uncovered:
            why.append("no [[short]] or [[no_short]] record naming all of these turnouts, for every block they join ("
                       + ", ".join(sorted(joined)) + "), for: " + "; ".join(uncovered) + " (D-001: unknown is not "
                       "clear; a test of one turnout alone cannot rule out a short two make together).")
        if partial:
            why.append("A [[no_short]] that lists blocks covers nothing here unless it lists every block these "
                       "turnouts join, less those a fixed [[short]] at the same positions lists.")
        unknown = [t for t in group if gaps[t]]
        if unknown:
            why.append(f"The blocks of {', '.join(unknown)} are not fully recorded, so no record can cover this group.")
        # An oval turnout on one of these blocks that is not recorded is a turnout whose position nobody set.
        absent = sorted(t for t, blocks in cm.OVAL_BLOCKS.items() if t not in gaps and blocks & joined)
        if absent:
            why.append(f"The layout map (kitt/layouts/oval-4x8/README.md) also puts {', '.join(absent)} on these "
                       "blocks, with no [[turnout]] recorded.")
        if why:
            found.append(Finding(CANNOT, SHORT_RULE, subject, " ".join(why)))
        else:
            found.append(Finding(OK, SHORT_RULE, subject, "every combination of positions has a fixed [[short]] or a "
                                 "[[no_short]] record naming all of these turnouts, for every block they join. "
                                 "supervised_drive.py keeps its own D-323 guard until the owner records the fix "
                                 "there."))
    return found


def run_erc(wiring: cm.Wiring) -> List[Finding]:
    return check_pi_header(wiring) + check_turnout_shorts(wiring) + check_nets(wiring) + check_links(wiring)


def render(wiring: cm.Wiring, findings: List[Finding], nets: bool = False) -> str:
    counts = " · ".join(f"{level} {sum(1 for f in findings if f.level == level)}" for level in LEVELS)
    placeholder = sum(1 for w in wiring.wires if w.status == ls.PLACEHOLDER)
    lines = [f"Cirkitt Designer: electrical rules check ({', '.join(wiring.files) or 'no wiring files'})",
             f"{len(wiring.places)} parts placed, {len(wiring.wires)} wires ({placeholder} placeholder), "
             f"{len(wiring.nets())} nets. Advice only. Nothing here was measured on the layout.",
             counts, ""]
    for level in LEVELS:
        chosen = [f for f in findings if f.level == level]
        if chosen:
            lines.append(f"== {level} ({len(chosen)})")
            lines += [f"  {f.subject}: {f.rule}: {f.text}" for f in chosen]
            lines.append("")
    if nets:
        lines.append("== Nets")
        for net in wiring.nets():
            lines.append(f"  {net.name}: {_pins_text(wiring, net.pins)}  [wires {', '.join(net.wires)}]")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--system", default=str(ls.DEFAULT_SYSTEM), help="the system file whose wiring to check")
    parser.add_argument("--nets", action="store_true", help="list every net and its pins")
    args = parser.parse_args(argv)
    try:
        wiring = cm.load_wiring(pathlib.Path(args.system))
    except cm.ModelError as exc:
        print(f"cirkitt_erc: {exc}", file=sys.stderr)
        return 2
    findings = run_erc(wiring)
    from services.pi_services import cirkitt_inventory as cinv     # here, not at the top: it imports this module
    inventory, problem = cinv.load()
    if inventory is None:
        findings.append(Finding(CANNOT, "inventory", "inventory.toml", problem))
    else:
        findings += cinv.run(wiring, inventory)
    sys.stdout.write(render(wiring, findings, args.nets))
    return 1 if any(f.level == ERROR for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
