"""cirKITT Designer's electrical rules check (ERC) over KITT's wiring files.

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
- voltage domains (D-612, SAFETY): a conductor that joins two domains (mains, DCC, or DC supplies of
  different voltages) is an ERROR naming both. A domain comes from a part's ``[[drives]]`` (DCC on both
  pins, DC on its plus, at its volts or the device's supply_v), from a mains-side device's pins, from the mains
  input of a low-voltage supply fed from mains, and from the system link a wire details (mains by net, place or
  volts, cirkitt_checks.mains_reason; DCC; DC at its voltage, except on a return pin; every link between the two
  devices, in any order). Each pin on a domain is compared with what its part file says it takes (a ``[[loads]]``
  port's kind and volts, and the pin's ``v_max``); on DC, a supply's plus on a return pin is an ERROR and an
  unrated output that nothing else drives is left alone. A domain is followed through a part that nothing in its
  file closes (a fuse, a switch): CANNOT CHECK when something behind it may not take it. Where the part file does not say,
  the check reads CANNOT CHECK naming the missing fact, never a silent pass (D-001). On mains every pin of a
  part that is not mains-side is compared, return pins, outputs and terminals included: ERROR when the part
  file rates the part for low voltage, CANNOT CHECK when it says nothing. DCC is compared with every pin it
  reaches, bridged pins included. A DC voltage not recorded, or a link whose voltage cannot be told
  (cirkitt_checks.mains_doubt: out of or into a device downstream of mains, or from a fuse or switch into a
  mains-side device), reads CANNOT CHECK. Line, neutral and earth are one mains domain here;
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
from typing import Dict, FrozenSet, Iterable, List, Optional, Sequence, Set, Tuple

from services.pi_services import cirkitt_checks as cc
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
                rests = [net] + [net_of[ref[0], pin.name] for ref in pulled if wiring.places[ref[0]].part == "resistor"
                                 for pin in wiring.part_of(ref[0]).pins if (ref[0], pin.name) in net_of]
                level, end = _planned_among(wiring, (wire for n in rests for wire in n.wires))
                found.append(Finding(level, "pull-up", subject, f"{_pins_text(wiring, collectors)} pulled up by "
                                     f"{_pins_text(wiring, pulled)}{end}"))
            else:
                found.append(Finding(WARN, "pull-up", subject, f"{_pins_text(wiring, collectors)} has no pull-up: "
                                     "the input will float when the output is off"
                                     + "".join(f"; {note}" for note in notes) + "."))
    return found


def _planned_among(wiring: cm.Wiring, ids: Iterable[str]) -> Tuple[str, str]:
    """The level and the text's ending for a pass that rests on these wires: OK and ".", or INFO naming the
    planned ones, which are not installed."""
    ids = set(ids)
    planned = [w.id for w in wiring.wires if w.id in ids and w.status == cm.PLANNED]
    return (INFO, f", as planned: {', '.join(planned)} not installed.") if planned else (OK, ".")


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
            level, end = _planned_among(wiring, (w.id for w in wires))
            found.append(Finding(level, "link detail", subject, f"wires {ids} join {src} to {dst}{end}"))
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
    planned = sum(1 for w in wiring.wires if w.status == cm.PLANNED)
    lines = [f"cirKITT Designer: electrical rules check ({', '.join(wiring.files) or 'no wiring files'})",
             f"{len(wiring.places)} parts placed, {len(wiring.wires)} wires ({planned} planned, {placeholder} placeholder), "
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


# -- voltage domains (D-612) -------------------------------------------------------------------

DOMAIN_RULE = "voltage domain"
# MAINS_RATED_V: the one line between a pin rated for mains and one that is not. A pin that is on or
# receives mains and is rated below it reads ERROR; at or above it, the rating is accepted. The value is the
# owner's answer to Q-225: 125 V (D-658), the usual printed rating of 120 V receptacles and relay contacts.
# Tests read this constant, so changing the value is this one line. cirkitt_checks.MAINS_MIN_V (30 V) is
# where mains starts.
MAINS_RATED_V = 125.0
DOMAIN_INPUTS = ("power_in", "input", "bidirectional", "tri_state")


@dataclass(frozen=True)
class _Domain:
    kind: str                     # mains | dcc | dc
    volts: Optional[float]
    origin: str                   # the pin or wire that brings it
    doubt: bool = False           # unknown because of the pin or the wire itself, not of the supply behind it
    held: bool = False            # unknown because of the device the wire's link enters: its fact is always named

    def name(self) -> str:
        if self.kind == "mains":
            return "mains"
        if self.kind == "dcc":
            return "DCC"
        if self.kind == "unknown":
            return "a voltage not recorded"
        return f"{self.volts:g} V DC" if self.volts is not None else "DC (voltage not recorded)"


def _same(a: _Domain, b: _Domain) -> Optional[bool]:
    """True: one domain; False: two; None: cannot tell (a DC voltage is not recorded)."""
    if "unknown" in (a.kind, b.kind):
        return None
    if a.kind != b.kind:
        return False
    if a.kind == "dc":
        if a.volts is None or b.volts is None:
            return None
        return abs(a.volts - b.volts) < 1e-6
    return True


def _unsure_root(system: ls.System, ident: str, mains: Set[str]) -> bool:
    """An unsure device fed straight from the mains side: where the doubt starts (#261 round 3 R3-N2)."""
    return any(cc.passes_mains(system, l, mains) for l in cc.power_feeds(system, ident))


def _mains_doubt(part: cm.Part, pin: cm.Pin) -> str:
    """For a pin that _pin_class does not put on mains: the fact that would settle whether it may be, "" when
    the part file settles it. A pin marked low voltage but rated MAINS_MIN_V or more is in doubt (R261-A1): the
    mark fits an SSR's 32 V control input and a 120 V relay contact alike. So is a pin marked low voltage only
    by a [[loads]] port or by its type, with no rating at all (#261 N261-3): a mains lamp's L in a [[loads]]
    port and a strip's outlet typed output have the same marks as an SSR's control input, so a part file that
    says less never reads cleaner than one that says more. Settled: a pin rated below MAINS_MIN_V, and a pin of
    a [[drives]] port (the part states it makes that DC or DCC output itself; its domain is that output)."""
    if _pin_class(part, pin) == "unknown":
        return f"part file {part.id}: whether pin {pin.name} is on mains or low voltage (v_max on the pin)"
    if pin.v_max is None and not any(pin.name in (port.plus, port.minus) for port in part.drives):
        return (f"part file {part.id}: whether pin {pin.name}, marked low voltage ({_marked_low(part, pin)}) and "
                "not rated, is a low-voltage pin or a mains contact (v_max on the pin)")
    if pin.v_max is not None and cc.MAINS_MIN_V <= pin.v_max < MAINS_RATED_V:
        return (f"part file {part.id}: whether pin {pin.name}, rated {pin.v_max:g} V and marked low voltage "
                f"({_marked_low(part, pin)}), is a low-voltage pin or a mains contact (a rating from "
                f"{cc.MAINS_MIN_V:g} V up to the {MAINS_RATED_V:g} V mains line does not say which: check its datasheet)")
    return ""


def _supply_input_sides(system: ls.System, ident: str, part: cm.Part, sides: Tuple[Set[str], Set[str]]
                        ) -> Dict[str, Tuple[str, str]]:
    """pin_sides for a low supply that is not mains-side itself: mains stops at it, but its own AC input is on
    mains whether or not the wiring file draws the outlet's wire (R261-V1). Its [[drives]] pins are its output; a
    part file with none has its power_out and return pins taken as that (the device records the voltage).
    A [[loads]] port with neither kind nor volts says only where its input current goes, so it marks nothing."""
    mains, unsure = sides
    feeds = cc.power_feeds(system, ident)
    on = any(cc.passes_mains(system, l, mains) for l in feeds)
    if feeds and not on and not any(l.src in unsure for l in feeds):
        return {}                                              # fed by low-voltage DC (a buck converter)
    title = system.devices[ident].title
    conductor = _conductors(part)
    output = {conductor[x] for port in part.drives for x in (port.plus, port.minus)} or {
        conductor[p.name] for p in part.pins if p.v_max is None and (p.type == "power_out" or _return_pin(part, p.name))}
    bare = {x for port in part.loads if not port.kind_stated and port.volts is None for x in (port.plus, port.minus)}
    out: Dict[str, Tuple[str, str]] = {}
    for pin in part.pins:
        if conductor[pin.name] in output or pin.type == "no_connect":
            continue
        if pin.v_max is not None and pin.v_max >= MAINS_RATED_V:
            out[pin.name] = (("mains", "the mains input of a low-voltage supply") if on else
                             ("unknown", f"what feeds {title}: pin {pin.name} is rated {pin.v_max:g} V in part file "
                                         f"{part.id} (its power link in, from a device whose voltage is recorded)"))
        elif pin.v_max is not None and pin.v_max >= cc.MAINS_MIN_V:
            out[pin.name] = ("unknown", f"part file {part.id}: whether pin {pin.name}, rated {pin.v_max:g} V, is the "
                                        "supply's mains input or low voltage (check its datasheet)")
        elif (pin.v_max is None and pin.type not in LOGIC_TYPES              # fed or not (#261 Z261-5)
              and (pin.name in bare or not _marked_low(part, pin))):
            out[pin.name] = ("unknown", f"part file {part.id}: whether pin {pin.name} is the supply's mains input or "
                                        "low voltage (v_max on the pin)")
    return out


def pin_sides(system: ls.System, ident: str, part: cm.Part, sides: Tuple[Set[str], Set[str]]
              ) -> Dict[str, Tuple[str, str]]:
    """Which pins of the part placed as system device ``ident`` are on mains, or may be: pin -> ("mains", why) or
    ("unknown", the fact to record). A pin left out is not on mains by its place. The ERC's domains and the wire
    checks (cirkitt_wirechecks) both read this, so they never disagree."""
    mains, unsure = sides
    out: Dict[str, Tuple[str, str]] = {}
    if ident in mains:
        for pin in part.pins:
            if _pin_class(part, pin) == "mains":                             # F3, R4-N1, R5-N2, R5-N3
                out[pin.name] = ("mains", "a mains-side device")
            elif _mains_doubt(part, pin):
                out[pin.name] = ("unknown", _mains_doubt(part, pin))
    elif ident in unsure:
        # The device where the doubt starts: every pin. A device further down: every pin its part file does not
        # settle as low voltage: rated MAINS_MIN_V or more (VR4-N1, VR5-N1, R261-A1), or with no mark and no rating
        # on a part with a DC output of its own (a strip with a USB port, R261-A3). Not the unrated pins of a board
        # (the Mega behind psu_mega, R3-N2): the wire checks still ask for the supply's voltage there.
        root = _unsure_root(system, ident, mains)
        fact = cc.mains_unsure_facts(system, ident, sides)[0]
        makes_dc = any(port.kind == "dc" for port in part.drives)
        for pin in part.pins:
            cls = _pin_class(part, pin)
            if (root or cls == "mains" or (makes_dc and cls == "unknown")
                    or (pin.v_max is not None and pin.v_max >= cc.MAINS_MIN_V)):
                out[pin.name] = ("unknown", fact)
    elif ident in system.devices and cc._low_supply(system.devices[ident]):
        out = _supply_input_sides(system, ident, part, sides)
    return out


def _passing(system: ls.System, ident: str) -> List[str]:
    """``ident`` and every device behind it, down to the low supplies, when cc.passes_low holds for it."""
    out = [ident]
    for feed in cc.power_feeds(system, ident):
        if not cc._low_supply(system.devices[feed.src]):
            out += [i for i in _passing(system, feed.src) if i not in out]
    return out


def link_mains(wiring: cm.Wiring, link: ls.Link, mains: Set[str]) -> str:
    """cirkitt_checks.mains_reason for a wire that details ``link``, read with the wiring files (Ron's ruling 3
    on #261). The link checks hold a dc link into a mains-side device in doubt when the device it leaves only
    passes a low supply's dc on by the system file (cc.through_low): a fuse holder, a switch, an e-stop. Here
    the part placed for that device is known. When it, or a device behind it, is placed as a part that is more
    than a way through (_only_passes: typed pins, a port), the files show a relay, an inverter or a board, and
    what leaves it into a mains-side device is mains by its place, as before (#261 N261-1): an ERROR on that
    wire stays an ERROR. The wire checks read this too, so the two never disagree."""
    system = wiring.system
    reason = cc.mains_reason(system, link, mains)
    if reason or not cc.through_low(system, link, mains):
        return reason
    for ident in _passing(system, link.src):
        place = wiring.places.get(ident)
        if place is not None and place.system and not _only_passes(wiring.parts[place.part]):
            return (f"on the mains side, at {system.devices[link.dst].title}: part file {place.part} does not show "
                    f"that {system.devices[ident].title} only passes its supply on")
    return ""


def _link_domain(wiring: cm.Wiring, link: ls.Link, wire: cm.Wire, sides: Tuple[Set[str], Set[str]]
                 ) -> Tuple[Optional[_Domain], Optional[_Domain]]:
    """(the doubt, the domain) that ``link`` gives a wire that details it; each may be None (no domain: a logic
    link, or the return of a DC link). A link held in doubt because of the device it ENTERS (a device in doubt,
    Z261-2; a mains-side device behind a fuse, ruling 3) leaves a device that is not in doubt, so the DC or DCC
    it states is given beside the doubt: a pin that does not take that voltage stays an ERROR whatever the far
    end adds, and the doubt only turns a pass into CANNOT CHECK. A link out of a device in doubt states nothing
    that can be judged: the doubt alone."""
    system = wiring.system
    origin = f"wire {wire.id} on link {link.src} -> {link.dst}"
    reason = link_mains(wiring, link, sides[0])
    if reason:
        return None, _Domain("mains", None, f"{origin} ({reason})")
    stated: Optional[_Domain] = None
    if link.elec.net == "dcc":
        stated = _Domain("dcc", link.elec.volts, origin)                       # R3-N5: the link's volts count
    elif link.elec.net == "dc" and not any(_is_return(wiring, r) for r in (wire.a, wire.b)):
        stated = _Domain("dc", cc.supply_volts(system, link), origin)          # None: CANNOT CHECK (M4)
    why, need = cc.mains_doubt(system, link, sides)
    if need:
        enters = why != cc.MAINS_UNSURE_TEXT               # the doubt is at the far end of the wire's own link
        return _Domain("unknown", None, need[0], doubt=enters, held=enters), stated if enters else None
    return None, stated


def _merged(doms: Sequence[_Domain]) -> List[_Domain]:
    """The distinct domains, a repeated one kept at its highest volts, in any order (R3-N5, R5-N4)."""
    distinct: List[_Domain] = []
    for dom in doms:
        same = next((i for i, d in enumerate(distinct) if _same(dom, d) is True), None)
        if same is None:
            distinct.append(dom)
        elif dom.volts is not None and (distinct[same].volts is None or dom.volts > distinct[same].volts):
            distinct[same] = dom
    return distinct


def _domains(wiring: cm.Wiring, groups: Dict[cm.PinRef, cm.PinRef], mains: Set[str], unsure: Set[str]
             ) -> Dict[cm.PinRef, List[_Domain]]:
    found: Dict[cm.PinRef, List[_Domain]] = {}

    def add(ref: cm.PinRef, dom: _Domain) -> None:
        if ref in groups:
            found.setdefault(groups[ref], []).append(dom)
    system = wiring.system
    for place in wiring.places.values():
        part = wiring.parts[place.part]
        on_mains: Set[str] = set()
        for name, (side, why) in pin_sides(system, place.id, part, (mains, unsure)).items():
            ref = (place.id, name)
            if side == "mains":
                on_mains.add(name)
                add(ref, _Domain("mains", None, f"{cm.describe_pin(wiring, ref)}, {why}"))
            else:
                add(ref, _Domain("unknown", None, why, doubt=place.id not in unsure))
        device = system.devices.get(place.id) if place.system else None
        for port in part.drives:
            volts = port.volts if port.volts is not None else (device.elec.supply_v if device is not None else None)
            for pin in ((port.plus, port.minus) if port.kind == "dcc" else (port.plus,)):
                if pin not in on_mains:                    # V3-N2: the DC output of a mixed-rated part
                    add((place.id, pin), _Domain(port.kind, volts, cm.describe_pin(wiring, (place.id, pin))))
    for wire in wiring.wires:
        if wire.link is None:
            continue
        # Two devices may be joined by more than one link (a 5 V supply and a logic link): every one of them is
        # read, never the first in the file (R261-B9). A logic link says nothing about a voltage.
        both = [_link_domain(wiring, l, wire, (mains, unsure)) for l in system.links if (l.src, l.dst) == wire.link]
        distinct = _merged([d for _doubt, d in both if d is not None])
        unknown_ = next((doubt for doubt, _d in both if doubt is not None), None)
        if unknown_ is not None:
            # A link held in doubt hides nothing that the pair's links state (#261 S2): it is judged below as
            # without the doubt, and beside a doubt a link stated as mains comes first, as the wire checks read it.
            add(wire.a, unknown_)
            distinct = [d for d in distinct if d.kind == "mains"] or distinct
        if len(distinct) == 1:
            add(wire.a, distinct[0])
        elif distinct and not any(_same(d, e) for d in distinct for e in found.get(groups[wire.a], [])):
            # Not settled by a source on the net either: which link it is changes the voltage.
            add(wire.a, _Domain("unknown", None, f"wire {wire.id}: which of the {len(distinct)} power links "
                                f"{wire.link[0]} -> {wire.link[1]} it details "
                                f"({', '.join(d.name() for d in distinct)})", doubt=True))
    return found


def _is_return(wiring: cm.Wiring, ref: cm.PinRef) -> bool:
    """A ground or return pin where it is placed: _return_pin, except a pin of a port that takes DCC (a track's
    second rail is the minus of its [[loads]] port, and no return)."""
    part = wiring.part_of(ref[0])
    if any(ref[1] in (p.plus, p.minus) and _load_kind(wiring, ref[0], p) == "dcc" for p in part.loads):
        return False
    return _return_pin(part, ref[1])


def _pin_against(wiring: cm.Wiring, ref: cm.PinRef, dom: _Domain) -> Optional[Tuple[str, str]]:
    """(level, text) for one input pin on ``dom``, or None when its part file says it takes that domain."""
    part, pin = wiring.part_of(ref[0]), wiring.pin(ref)
    where = cm.describe_pin(wiring, ref)
    net = f"{dom.name()} (from {dom.origin})"
    # A [[loads]] port says where the device's draw_a is taken from, not what voltage it takes: only its
    # volts, when recorded, are compared. A pin may be in more than one port: every one of them counts.
    ports = [p for p in part.loads if ref[1] in (p.plus, p.minus)]
    load = ports[0] if ports else None
    if load is not None and dom.kind in ("dc", "dcc"):
        ports = [p for p in ports if _load_kind(wiring, ref[0], p) == dom.kind]
        if not ports:
            takes = _load_kind(wiring, ref[0], load)
            how = "" if load.kind_stated else (', kind not stated: taken as DCC on a track' if takes == "dcc" else
                                               ', kind not stated: taken as DC; record kind = "dcc" if it takes DCC')
            return ERROR, (f"{where} is a {takes.upper()} input (part file {part.id}, [[loads]]{how}) on {net}. "
                           "Two voltage domains on one conductor: check the wiring.")
    if dom.kind == "dcc" and (ports or ref[1] in part.track_through):
        # Track power onto a pin that takes it: any track voltage only when the part file records no limit
        # (R261-B3), neither v_max on the pin nor volts on the port.
        limits = [p.volts for p in ports if p.volts is not None] + ([pin.v_max] if pin.v_max is not None else [])
        if not limits:
            return None
        if dom.volts is None:
            return CANNOT, (f"{where} on {dom.name()} (from {dom.origin}), rated up to {min(limits):g} V: needs the "
                            "track voltage (volts on its DCC link).")
        if dom.volts > min(limits) + 1e-6:
            return ERROR, (f"{where} is rated up to {min(limits):g} V (part file {part.id}) on {net} at "
                           f"{dom.volts:g} V. Too high a track voltage for it: check the wiring.")
        return None
    if dom.kind == "dc" and dom.volts is not None:
        stated = [p for p in ports if p.volts is not None]
        wrong = next((p for p in stated if abs(p.volts - dom.volts) >= 1e-6), None)
        if wrong is not None:
            return ERROR, (f"{where} takes {wrong.volts:g} V DC (part file {part.id}, [[loads]]) on {net}. "
                           "Two voltage domains on one conductor: check the wiring.")
        if stated and pin.v_max is None:
            return None                                     # else its v_max is compared below, too (R261-B5)
    if pin.v_max is not None:
        if dom.volts is None:
            fact = ("the track voltage (volts on its DCC link)" if dom.kind == "dcc"
                    else f"the voltage of {dom.origin} (supply_v or volts)")
            return CANNOT, f"{where} on {dom.name()} (from {dom.origin}), rated up to {pin.v_max:g} V: needs {fact}."
        if dom.volts > pin.v_max + 1e-6:
            return ERROR, (f"{where} is rated up to {pin.v_max:g} V (part file {part.id}) on {net}. "
                           "Two voltage domains on one conductor: check the wiring.")
        return None
    if load is not None:
        return CANNOT, (f"{where} on {net}: needs volts on the part file's [[loads]] port, or v_max on the pin "
                        f"(part file {part.id}).")
    ask = "v_max on the pin" if len(part.pins) < 2 else "v_max on the pin, or a [[loads]] port with its kind"
    return CANNOT, (f"{where} on {net}: part file {part.id} does not say what voltage pin {ref[1]} takes "
                    f"({ask}).")                                               # R3-N5: a fact that clears it


LOGIC_TYPES = ("input", "output", "bidirectional", "tri_state", "open_collector", "open_emitter")


def _marked_low(part: cm.Part, pin: cm.Pin) -> str:
    """What in the part file marks ``pin`` as low voltage ("" when nothing does)."""
    for port in part.drives:
        if pin.name in (port.plus, port.minus):
            return f"its {port.kind.upper()} output {port.plus}/{port.minus}"
    for port in part.loads:
        if pin.name in (port.plus, port.minus):
            return f"its low-voltage load {port.plus}/{port.minus} ([[loads]])"
    if pin.type in LOGIC_TYPES:
        return f"a logic pin ({pin.type})"
    if pin.v_max is not None and pin.v_max < cc.MAINS_MIN_V:
        return f"rated up to {pin.v_max:g} V"
    return ""


def _pin_class(part: cm.Part, pin: cm.Pin) -> str:
    """For a pin of a mains-side part: "mains", "low" or "unknown" (#261 round 5 R5-N2, R5-N3; round 6 R6-N2).
    A pin rated MAINS_RATED_V or more stays on mains whatever its port or type (a part-file mark never turns the
    check off; check_domains reports the conflict). Below that, a pin the part file marks low voltage is low (an
    SSR control input rated 32 V): mains onto it is an ERROR, and when it is rated MAINS_MIN_V or more, or is
    not rated and not a [[drives]] pin, nothing it is wired to reads OK either (_mains_doubt). An unmarked pin
    rated MAINS_MIN_V or more is on mains. An unmarked,
    unrated pin is on mains on a part with no low-voltage marks (an outlet, a strip), and unknown on a part
    that has them (a relay module's coil GND)."""
    if pin.v_max is not None and pin.v_max >= MAINS_RATED_V:
        return "mains"
    if _marked_low(part, pin):
        return "low"
    if pin.v_max is not None and pin.v_max >= cc.MAINS_MIN_V:
        return "mains"
    return "unknown" if any(_marked_low(part, p) for p in part.pins) else "mains"


def _mains_pins(part: cm.Part) -> List[str]:
    """The pins of a mains-side part that are on mains (_pin_class)."""
    return [p.name for p in part.pins if _pin_class(part, p) == "mains"]


mains_pins = _mains_pins


def _load_kind(wiring: cm.Wiring, place: str, load: cm.Port) -> str:
    """What a [[loads]] port takes: its kind when the part file states it; else DCC on a system device of
    kind track (its rails), DC elsewhere (#261 round 3 V-N1, F6, F7)."""
    if load.kind_stated:
        return load.kind
    device = wiring.system.devices.get(place) if wiring.places[place].system else None
    return "dcc" if device is not None and device.kind == "track" else "dc"


def _pin_on_mains(wiring: cm.Wiring, ref: cm.PinRef, dom: _Domain) -> Tuple[str, str]:
    """A pin of a part that is not mains-side, reached by mains: every pin, return pins and outputs included
    (review M1). ERROR when the part file shows it is not rated for mains; CANNOT CHECK when it does not say."""
    part, pin = wiring.part_of(ref[0]), wiring.pin(ref)
    where = f"{cm.describe_pin(wiring, ref)} on mains (from {dom.origin})"
    drive = next((p for p in part.drives if ref[1] in (p.plus, p.minus)), None)
    if drive is not None:                                                    # #261 round 3 F1
        return ERROR, (f"{where}: it is a pin of the {drive.kind.upper()} output {drive.plus}/{drive.minus} in part "
                       f"file {part.id}. A mains conductor on a low-voltage source: check the wiring.")
    if pin.v_max is not None:
        if pin.v_max >= MAINS_RATED_V:
            return CANNOT, f"{where}: rated {pin.v_max:g} V in part file {part.id}; whether it takes mains is not checked here."
        return ERROR, (f"{where}: part file {part.id}: pin {pin.name} rated up to {pin.v_max:g} V, below the "
                       f"{MAINS_RATED_V:g} V a pin on mains needs. Check the wiring.")
    own = _marked_low(part, pin)
    if own:
        return ERROR, (f"{where}: part file {part.id} marks pin {pin.name} as low voltage ({own}). "
                       "A mains conductor on a low-voltage pin: check the wiring.")
    if any(p.v_max is not None and p.v_max >= MAINS_RATED_V for p in part.pins):
        return CANNOT, (f"{where}: part file {part.id} has a mains-rated side but does not say whether pin "
                        f"{pin.name} is on it (v_max on the pin).")
    other = next(((p.name, _marked_low(part, p) or f"rated up to {p.v_max:g} V") for p in part.pins
                  if _marked_low(part, p) or (p.v_max is not None and p.v_max < MAINS_RATED_V)), None)
    if other is not None:                                                    # V3-N3: say it is another pin
        return ERROR, (f"{where}: pin {pin.name} has no rating of its own, and part file {part.id} rates no pin for "
                       f"mains and marks the part low voltage (for example pin {other[0]}: {other[1]}). "
                       "A mains conductor on a low-voltage part: check the wiring.")
    return CANNOT, (f"{where}: part file {part.id} does not say what voltage pin {ref[1]} takes (v_max). "
                    "A mains conductor on it may be a fault: check the wiring.")


Verdict = Tuple[str, str]


def _on_dcc(wiring: cm.Wiring, ref: cm.PinRef, dom: _Domain) -> Optional[Verdict]:
    """A pin that track power reaches: every pin (M5), bridged pins too (R6-N1)."""
    part = wiring.part_of(ref[0])
    drive = next((p for p in part.drives if ref[1] in (p.plus, p.minus)), None)
    if drive is not None and drive.kind == "dcc":
        return None                                        # the source of the domain
    if drive is not None:                                  # V-V5-N1: a DC supply's minus on track power
        return ERROR, (f"{cm.describe_pin(wiring, ref)} is a pin of the DC output {drive.plus}/"
                       f"{drive.minus} (part file {part.id}) on {dom.name()} (from {dom.origin}). "
                       "A DC supply joined to track power: check the wiring.")
    if wiring.pin(ref).type == "no_connect":
        return None                                        # check_nets: a wire on it is an ERROR
    return _pin_against(wiring, ref, dom)


def _dc_pluses(wiring: cm.Wiring, pins: Sequence[cm.PinRef]) -> List[Tuple[cm.PinRef, cm.Port]]:
    """The DC outputs whose plus is on this net."""
    return [(ref, port) for ref in pins for port in wiring.part_of(ref[0]).drives
            if port.kind == "dc" and port.plus == ref[1]]


def _board_ground(part: cm.Part, pin: str) -> bool:
    """The minus of a DC output that is also the part's own ground (a regulator, a board): the part has a
    low-voltage supply input, and every return pin it has is on this conductor. A supply that floats (its input
    is mains, or its input has a return of its own) may be put in series with another."""
    conductor = _conductors(part)
    return (any(p.type == "power_in" and p.v_max is not None and p.v_max < cc.MAINS_MIN_V for p in part.pins)
            and all(conductor[p.name] == conductor[pin] for p in part.pins if _return_pin(part, p.name)))


def _on_dc_return(wiring: cm.Wiring, ref: cm.PinRef, dom: _Domain, pins: Sequence[cm.PinRef]) -> Optional[Verdict]:
    """A return pin on a DC domain (R261-B7): a supply's plus on it is a short or reversed polarity."""
    part = wiring.part_of(ref[0])
    where, net = cm.describe_pin(wiring, ref), f"{dom.name()} (from {dom.origin})"
    pluses = _dc_pluses(wiring, pins)
    if not pluses:                                         # the domain is a wire's link: its plus or its return?
        if any(p.kind == "dc" and p.minus == r[1] for r in pins for p in wiring.part_of(r[0]).drives):
            return None                                    # a supply's minus is on the net: the return conductor
        return CANNOT, (f"{where} is a return pin on {net}: the check cannot tell whether that wire is the link's "
                        "plus or its return. Draw the supply it comes from.")
    own_minus = any(p.kind == "dc" and p.minus == ref[1] for p in part.drives)
    if own_minus and not _board_ground(part, ref[1]):
        return CANNOT, (f"{where} is the minus of a DC output (part file {part.id}) on {net}, another output's plus: "
                        "two supplies in series, whose voltages add up. That is not worked out here: check the wiring.")
    if all(any(p.kind == "dc" and _conductors(wiring.part_of(r[0]))[p.minus] == _conductors(wiring.part_of(r[0]))[r[1]]
               for p in wiring.part_of(r[0]).drives) for r, _port in pluses):
        return CANNOT, (f"{where} is a return pin on {net}, which is the plus of one output and the minus of another: "
                        "the check cannot tell which of them is its reference.")
    return ERROR, (f"{where} is a ground or return pin (part file {part.id}) on {net}. The plus of a supply on a "
                   "return is a short or reversed polarity: check the wiring.")


def _ways_through(part: cm.Part, pin: str) -> List[str]:
    """The pins that ``pin`` may be joined to inside the part, though no bridge says so: a fuse, a switch, a relay
    contact, a resistor (R261-B8). Both pins are passive, on different conductors, in no port, not a return and
    not a USB data port, and no pin of another type is on either conductor."""
    conductor = _conductors(part)
    ported = {conductor[x] for p in part.drives + part.loads for x in (p.plus, p.minus)}
    typed = {conductor[p.name] for p in part.pins if p.type != "passive"}
    open_ = [p.name for p in part.pins if conductor[p.name] not in ported | typed
             and not _return_pin(part, p.name) and not p.name.upper().startswith("USB")]
    return [q for q in open_ if conductor[q] != conductor[pin]] if pin in open_ else []


def _only_passes(part: cm.Part) -> bool:
    """A part that is nothing but a way through (a fuse, a resistor, an LED, a terminal strip): what counts is what
    is behind its pins, not the part."""
    return (len(part.pins) > 1 and all(p.type in ("passive", "no_connect") for p in part.pins)
            and not part.drives and not part.loads and not part.track_through)


USB_VOLTS = PI_SUPPLY_VOLTS[1]          # a USB port takes the 5 V its cable brings, whatever its pin records


def _on_dc(wiring: cm.Wiring, pins: Sequence[cm.PinRef], dom: _Domain,
           links: Optional[Set[Tuple[str, str]]]) -> List[Tuple[cm.PinRef, Verdict]]:
    """The verdicts on a DC net's pins; ``links``: the links its wires detail, None for a net that ``dom`` only
    reaches through a part (_behind). Judged: every return pin, supply and logic input, [[loads]] pin and rated
    pin of any type (R261-B4, B5, B7). An unrated pin of another type gets one CANNOT CHECK per conductor of its
    part, and only when no other pin on that conductor (joined by the part's bridges) was judged."""
    out: List[Tuple[cm.PinRef, Verdict]] = []
    pluses = _dc_pluses(wiring, pins)
    judged: Set[Tuple[str, str]] = set()                   # (place, conductor)
    returned: Set[str] = set()
    unrated: Dict[Tuple[str, str], cm.PinRef] = {}
    for ref in pins:
        part, pin = wiring.part_of(ref[0]), wiring.pin(ref)
        own = (ref[0], _conductors(part)[ref[1]])
        if pin.type == "no_connect":
            continue                                       # check_nets: a wire on it is an ERROR
        verdict: Optional[Verdict] = None
        shorted = next((p for r, p in pluses if r[0] == ref[0] and p.minus == ref[1]), None)
        plus = any(p.plus == ref[1] for p in part.drives)
        if shorted is not None:
            verdict = ERROR, (f"{cm.describe_pin(wiring, ref)} and pin {shorted.plus} of the same DC output (part file "
                              f"{part.id}) are on one net: a shorted supply. Check the wiring.")
            returned.add(ref[0])
        elif not plus and _is_return(wiring, ref):
            judged.add(own)
            if ref[0] in returned:
                continue                                   # one row per part: its grounds are one conductor
            verdict = _on_dc_return(wiring, ref, dom, pins)
            if verdict is not None:
                returned.add(ref[0])
        elif plus and pin.v_max is None:
            continue                                       # a source of the domain, or a fight (check_nets)
        elif (pin.v_max is not None or pin.type in DOMAIN_INPUTS
              or any(ref[1] in (p.plus, p.minus) for p in part.loads)):
            judged.add(own)
            verdict = _pin_against(wiring, ref, dom)
        elif pin.type in ("output", "power_out"):
            # It drives the net itself, unless a supply's plus is on it, the wire's link ends at the part, or the
            # voltage comes from another net.
            if pluses or links is None or (pin.type == "power_out" and links and all(src != ref[0] for src, _d in links)):
                unrated.setdefault(own, ref)
        elif not (_only_passes(part) or (ref[1].upper().startswith("USB") and dom.volts is not None
                                         and dom.volts <= USB_VOLTS)):
            unrated.setdefault(own, ref)
        if verdict is not None:
            out.append((ref, verdict))
    for own, ref in unrated.items():
        if own not in judged:
            out.append((ref, (CANNOT, f"{cm.describe_pin(wiring, ref)} on {dom.name()} (from {dom.origin}): part file "
                                      f"{wiring.part_of(ref[0]).id} does not say what voltage pin {ref[1]} takes (v_max "
                                      "on the pin).")))
    return out


def _behind(wiring: cm.Wiring, groups: Dict[cm.PinRef, cm.PinRef], members: Dict[cm.PinRef, List[cm.PinRef]],
            domains: Dict[cm.PinRef, List[_Domain]], start: cm.PinRef, dom: _Domain) -> List[Verdict]:
    """What ``dom`` may reach through parts that no bridge closes (_ways_through), one CANNOT CHECK per part it
    enters by (R261-B8). Quiet when every pin behind it takes the domain. A resistor in the path may hold a DC
    plus off its return (an LED, a pull-down); a path with none may be a short."""
    out: List[Verdict] = []
    entries = dict.fromkeys(ref for ref in sorted(members[start]) if _ways_through(wiring.part_of(ref[0]), ref[1]))
    for entry in entries:
        seen, todo, problem = {start}, [(entry, False)], ""
        while todo and not problem:
            ref, limited = todo.pop(0)
            part = wiring.part_of(ref[0])
            limited = limited or part.id == "resistor"
            for name in _ways_through(part, ref[1]):
                far = groups.get((ref[0], name))
                if far is None or far in seen:
                    continue
                seen.add(far)
                pins = sorted(members[far])
                known = [d for d in domains.get(far, []) if d.kind != "unknown"]
                other = next((d for d in known if _same(dom, d) is not True), None)
                if other is not None:
                    problem = f"the net at {cm.describe_pin(wiring, pins[0])} is on {other.name()} (from {other.origin})."
                    break
                if known:
                    continue                               # the same domain: that net is judged on its own
                if dom.kind == "dc" and any(_is_return(wiring, r) for r in pins):
                    if limited:
                        continue
                    problem = (f"{cm.describe_pin(wiring, next(r for r in pins if _is_return(wiring, r)))} is a return, with "
                               "no resistor in the path: a short, or a load whose part file has no [[loads]] port.")
                    break
                verdicts = (_on_dc(wiring, pins, dom, None) if dom.kind == "dc" else
                            [(r, v) for r in pins for v in [_on_dcc(wiring, r, dom)] if v is not None])
                worst = next((v for lv in (ERROR, CANNOT) for _r, v in verdicts if v[0] == lv), None)
                if worst is not None:
                    problem = worst[1]
                    break
                for r in pins:
                    if r != (ref[0], name) and _ways_through(wiring.part_of(r[0]), r[1]):
                        todo.insert(len(todo) if limited else 0, (r, limited))      # paths with no resistor first
        if problem:
            out.append((CANNOT, f"{cm.describe_pin(wiring, entry)} on {dom.name()} (from {dom.origin}): part file "
                                f"{wiring.part_of(entry[0]).id} does not say that the voltage stops there, and behind it: "
                                f"{problem}"))
    return out


def check_domains(wiring: cm.Wiring) -> List[Finding]:
    """D-612 (SAFETY): no conductor joins two voltage domains, and every pin a domain reaches takes it. A net
    with an unknown domain (downstream of mains, voltage not recorded) is still checked against the domains
    that are known, and an ERROR there stays ERROR; the unknown only turns a pass into CANNOT CHECK (R3-N1)."""
    found: List[Finding] = []
    groups, members = _closure(wiring)
    mains, unsure = cc.mains_sides(wiring.system)
    system = wiring.system
    # Mains-side parts that something feeds, whatever it is (R261-A5, B2): not the source (the outlet).
    fed = {l.dst for l in system.links if l.kind == "power" or l.elec.net == "ac" or l.src in mains}
    feeding = {l.src for l in system.links if l.kind == "power" or l.elec.net == "ac"}
    asked: Set[str] = set()                                # parts already asked for a mains rating (one row each)
    for place in wiring.places.values():                   # R5-N3: a mark that contradicts a mains rating
        if place.id not in mains:
            continue
        part = wiring.parts[place.part]
        for pin in part.pins:
            low = _marked_low(part, pin) if pin.v_max is not None and pin.v_max >= MAINS_RATED_V else ""   # R6-N2
            if low:
                found.append(Finding(WARN, DOMAIN_RULE, f"part file {part.id}",
                                     f"pin {pin.name} is rated {pin.v_max:g} V but marked low voltage ({low}); it is "
                                     "kept on mains. Check the part file."))
    checked = 0
    domains = _domains(wiring, groups, mains, unsure)
    for group, doms in domains.items():
        pins = sorted(members[group])
        subject = f"net at {cm.describe_pin(wiring, pins[0])}"
        unknown = sorted({d.origin for d in doms if d.kind == "unknown"})      # one fact per doubtful supply
        distinct = _merged([d for d in doms if d.kind != "unknown"])
        pairs = [(a, b) for i, a in enumerate(distinct) for b in distinct[i + 1:]]
        clash = next(((a, b) for a, b in pairs if _same(a, b) is False), None)
        if clash is not None:
            a, b = clash
            found.append(Finding(ERROR, DOMAIN_RULE, subject,
                                 f"joins {a.name()} (from {a.origin}) to {b.name()} (from {b.origin}). "
                                 "Two voltage domains on one conductor: check the wiring."))
            continue
        undecided = next(((a, b) for a, b in pairs if _same(a, b) is None), None)       # V-N3: not the set
        if undecided is not None:
            a, b = undecided
            found.append(Finding(CANNOT, DOMAIN_RULE, subject,
                                 f"{a.name()} (from {a.origin}) and {b.name()} (from {b.origin}): cannot tell "
                                 "whether they are one voltage; needs the supply voltage (supply_v or volts)."))
            continue
        before = len(found)
        if distinct and distinct[0].kind == "dc" and distinct[0].volts is None:
            if not unknown:                                # else the unknown row below asks for the same fact
                    found.append(Finding(CANNOT, DOMAIN_RULE, subject, f"{distinct[0].name()} (from {distinct[0].origin}): "
                                     "needs its voltage (supply_v on its supply, or volts on the link)."))   # M4
        elif distinct:
            dom = distinct[0]
            for ref in pins:
                part = wiring.part_of(ref[0])
                if dom.kind == "mains":
                    if ref[0] in mains:
                        pin = wiring.pin(ref)
                        cls = _pin_class(part, pin)
                        if cls == "mains":
                            if pin.v_max is None:
                                # Round 7 (the open choice, R6-N6): the source (a mains-side device that no link
                                # feeds: the outlet) is not reported. A part fed from mains (a strip, a
                                # terminal block, a receptacle) that does not rate a pin on mains gets one CANNOT
                                # CHECK per part, so a part file with no rating never reads cleaner than a rated one.
                                # A part no link feeds or leaves is asked too when another one's mains is on it.
                                source = ref[0] not in fed and (ref[0] in feeding or not any(
                                    r[0] in mains and r[0] != ref[0] and r[1] in mains_pins(wiring.part_of(r[0]))
                                    for r in pins))
                                if source or ref[0] in asked:
                                    continue
                                asked.add(ref[0])
                                unrated = ", ".join(p.name for p in part.pins
                                                    if p.v_max is None and _pin_class(part, p) == "mains")
                                verdict = (CANNOT, f"{cm.describe_pin(wiring, ref)} is on mains (from {dom.origin}): "
                                                   f"part file {part.id} does not rate pins {unrated} for mains (v_max "
                                                   "on each pin).")
                            else:
                                verdict = (CANNOT, f"{cm.describe_pin(wiring, ref)} is on mains (from {dom.origin}): rated "
                                               f"{pin.v_max:g} V in part file {part.id}; whether it takes mains is not "
                                               "checked here.") if pin.v_max >= MAINS_RATED_V else (ERROR, f"{cm.describe_pin(wiring, ref)} is on mains (from {dom.origin}), but "
                                              f"part file {part.id} rates it up to {pin.v_max:g} V, below the "
                                              f"{MAINS_RATED_V:g} V a pin on mains needs. Check the part or the wiring.")  # R5-N1
                        elif cls == "unknown":
                            verdict = (CANNOT, f"{cm.describe_pin(wiring, ref)} on mains (from {dom.origin}): part file "
                                               f"{part.id} does not say whether pin {pin.name} is on mains or low voltage "
                                               "(v_max on the pin).")
                        else:
                            verdict = _pin_on_mains(wiring, ref, dom)
                    else:
                        verdict = _pin_on_mains(wiring, ref, dom)             # every pin, drive pins too (M1, F1)
                else:
                    verdict = _on_dcc(wiring, ref, dom) if dom.kind == "dcc" else None         # DC: below
                if verdict is not None:
                    found.append(Finding(verdict[0], DOMAIN_RULE, subject, verdict[1]))
            more: List[Verdict] = []
            if dom.kind == "dc":
                links = {w.link for w in wiring.wires if w.link is not None and groups[w.a] == group}
                more = [verdict for _ref, verdict in _on_dc(wiring, pins, dom, links)]
            if dom.kind != "mains":                        # mains: the part it enters by has its own row already
                more += _behind(wiring, groups, members, domains, group, dom)
            found += [Finding(level, DOMAIN_RULE, subject, text) for level, text in more]
        held = sorted({d.origin for d in doms if d.held})   # Z261-2, ruling 3: named beside another CANNOT CHECK too
        if unknown and not any(f.level in (ERROR, CANNOT) for f in found[before:]):
            why = ("the voltage on it cannot be told" if all(d.doubt for d in doms if d.kind == "unknown")
                   else "downstream of mains with no recorded voltage")
            found.append(Finding(CANNOT, DOMAIN_RULE, subject, f"{why}: needs " + "; ".join(unknown) + "."))
        elif held and not any(f.level == ERROR for f in found[before:]):
            found.append(Finding(CANNOT, DOMAIN_RULE, subject, "the voltage on it cannot be told: needs "
                                                               + "; ".join(held) + "."))
        checked += 1
    if checked and not any(f.level in (ERROR, CANNOT) for f in found):
        found.append(Finding(OK, DOMAIN_RULE, "wiring", f"{checked} nets with a voltage domain: one domain each, "
                                                       "and every input on them takes it."))
    return found


_rules_above = run_erc


def run_erc(wiring: cm.Wiring) -> List[Finding]:       # noqa: F811
    """Every rule: the rules that the function of this name above lists, with the voltage-domain rule (D-612,
    SAFETY) put in after the D-267 rows, which stay first. The rule is added here, and its section sits here,
    so that the lines above this section stay as main has them: main and #261 both add a rule to this file,
    and placed like this they merge with no conflict and no rule lost."""
    first, rules = check_pi_header(wiring), _rules_above(wiring)
    at = len(first) if rules[:len(first)] == first else 0
    return rules[:at] + check_domains(wiring) + rules[at:]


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
