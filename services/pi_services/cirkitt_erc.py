"""Cirkitt Designer's electrical rules check (ERC) over KITT's wiring files.

Checks the nets that the wires make (cirkitt_model.py), in the spirit of KiCad's ERC, with each
pin's electrical type from the parts library:

- one net, one name: the wires of a net must not carry different net names;
- no fights: two outputs or two supplies on one net;
- nothing floating: an input with nothing that drives it; a supply input with no supply; an
  open-collector output with no pull-up (a BD20's LOGIC needs one). A pull-up is a pin in the place's
  ``pullups`` (INPUT_PULLUP) or a resistor whose other end is on a net a supply (power_out) pin drives;
  a resistor with a free end is no pull-up, and one returned to ground or a passive-only net is a pull-down;
- no-connect pins stay unconnected; a wire joins two different pins;
- the system level and the wiring agree: the wires that say they detail a link in
  kitt-system.toml must join that link's two devices;
- D-267 (SAFETY), checked first: nothing is wired to a Raspberry Pi's header pins. A wire may end only on
  the Pi's USB-A host ports (to a USB pin of another part), its USB-C power input (to a Pi power supply
  part) or its fan, PCIe (J20) and RTC battery connectors (to the matching accessory part), and every
  other pin on that net must be of a part allowed there.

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
import pathlib
import sys
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Set, Tuple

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
# The Pi pins a wire may end on, by connector in hardware/parts/raspberry-pi-5.toml, and the part id prefixes
# allowed at the other end (every other pin on the net, bridges included, apart from the Pi's own pins):
#   USB_A (USB_1 to USB_4): a USB pin of another part ("usb", see _allowed);
#   USB_C (PWR_IN, GND): a power supply for the Pi;
#   FAN: a fan or cooler; J20 (PCIe): an NVMe base; OTHER, RTC_BAT only: an RTC battery.
# Every other Pi pin (the J8 header, the debug UART, HDMI, ...) is refused whatever is at the other end. No
# accessory part file exists yet, so today every wire on PWR_IN, GND, FAN, J20 or RTC_BAT reads ERROR until
# one is added: the safe default. A HAT on J8 is a wire to Pi header pins, so it is refused too.
PI_CONNECTORS = {
    "USB_A": (("USB_1", "USB_2", "USB_3", "USB_4"), "usb"),
    "USB_C": (("PWR_IN", "GND"), ("raspberry-pi-psu",)),
    "FAN": (("FAN_5V", "FAN_PWM", "FAN_GND", "FAN_TACH"), ("raspberry-pi-cooler", "raspberry-pi-fan")),
    "J20": (("PCIE_5V_1", "PCIE_5V_2", "PCIE_GND_3", "PCIE_CLK_P", "PCIE_CLK_N", "PCIE_GND_6", "PCIE_RX_P",
             "PCIE_RX_N", "PCIE_GND_9", "PCIE_TX_P", "PCIE_TX_N", "PCIE_GND_12", "PCIE_PWR_EN", "PCIE_DET_WAKE",
             "PCIE_CLKREQ_N", "PCIE_RST_B"), ("raspberry-pi-nvme",)),
    "RTC_BAT": (("RTC_BAT",), ("raspberry-pi-rtc-battery",)),
}
PI_PIN_CONNECTOR = {pin: conn for conn, (pins, _) in PI_CONNECTORS.items() for pin in pins}
PI_USB_PINS = frozenset(PI_CONNECTORS["USB_A"][0] + PI_CONNECTORS["USB_C"][0])
PI_ACCESSORY_PREFIXES = tuple(p for _, allowed in PI_CONNECTORS.values() if allowed != "usb" for p in allowed)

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


def check_nets(wiring: cm.Wiring) -> List[Finding]:
    found: List[Finding] = []
    nets = wiring.nets()
    net_of: Dict[cm.PinRef, cm.Net] = {ref: net for net in nets for ref in net.pins}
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
                # A resistor is a pull-up only when its other end is on a net that a supply drives.
                ends = [net_of.get((ref[0], pin.name)) for pin in wiring.part_of(ref[0]).pins if pin.name != ref[1]]
                others = [end for end in ends if end is not None and end is not net]
                if any(cm.pins_of_type(wiring, end, ("power_out",)) for end in others):
                    pulled.append(ref)
                elif others:
                    notes.append(f"{cm.describe_pin(wiring, ref)} is a pull-down: its other end is on "
                                 f"{', '.join(end.name for end in others)}, which no supply drives")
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
    for ref in list(adjacency):
        for x, y in wiring.part_of(ref[0]).bridges:
            if ref[1] in (x, y):
                other = (ref[0], y if ref[1] == x else x)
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
    return found


def is_pi_accessory(part_id: str) -> bool:
    return part_id.startswith(PI_ACCESSORY_PREFIXES)


def is_pi_part(part_id: str) -> bool:
    """A Raspberry Pi board (any model: "raspberry-pi-5", "raspberry-pi-4", ...), not one of its accessories."""
    return part_id.startswith("raspberry-pi") and not is_pi_accessory(part_id)


def _allowed(wiring: cm.Wiring, connector: str, ref: cm.PinRef) -> bool:
    """May ``ref`` (a pin of another part) be joined to a Pi pin of ``connector``?"""
    part_id = wiring.places[ref[0]].part
    if is_pi_part(part_id):
        return False                                  # another Pi is another board
    allowed = PI_CONNECTORS[connector][1]
    if allowed == "usb":
        return ref[1].upper().startswith("USB") and not is_pi_accessory(part_id)
    return part_id.startswith(allowed)


def pi_header_ends(wiring: cm.Wiring) -> List[Tuple[str, cm.PinRef, cm.PinRef]]:
    """(wire id, Pi pin, offending pin) for every D-267 violation: a wire end on a Pi pin outside the allowed
    connectors, or a pin joined to an allowed Pi pin (directly by the wire, or anywhere on its net through other
    wires and bridges) that is not of a part allowed there. Every violation is listed, so the editor can refuse
    any change that adds one and export can refuse a draft holding one."""
    net_of: Dict[cm.PinRef, cm.Net] = {ref: net for net in wiring.nets() for ref in net.pins}
    pi_ends: Dict[cm.PinRef, List[str]] = {}
    for wire in wiring.wires:
        for ref in (wire.a, wire.b):
            if is_pi_part(wiring.places[ref[0]].part):
                pi_ends.setdefault(ref, []).append(wire.id)
    out: List[Tuple[str, cm.PinRef, cm.PinRef]] = []
    for wire in wiring.wires:
        for ref, other in ((wire.a, wire.b), (wire.b, wire.a)):
            if ref not in pi_ends:
                continue
            connector = PI_PIN_CONNECTOR.get(ref[1])
            if connector is None or other[0] == ref[0] or not _allowed(wiring, connector, other):
                out.append((wire.id, ref, other))
                continue
            net = net_of.get(ref)
            # The connectors with a wire on this Pi's pins of the net (one ground conductor joins GND, FAN_GND
            # and the PCIe grounds, so a supply on GND and a cooler on FAN_GND may share it).
            here = {PI_PIN_CONNECTOR.get(p[1]) for p in (net.pins if net else ()) if p in pi_ends and p[0] == ref[0]}
            for pin in (net.pins if net else ()):
                if pin[0] != ref[0] and pin != other and not any(c and _allowed(wiring, c, pin) for c in here):
                    out.append((wire.id, ref, pin))
    return list(dict.fromkeys(out))


def describe_pi_violation(wiring: cm.Wiring, ref: cm.PinRef, other: cm.PinRef) -> str:
    pin, joined = cm.describe_pin(wiring, ref), cm.describe_pin(wiring, other)
    if ref[1] not in PI_PIN_CONNECTOR:
        what = f"{pin} is a Raspberry Pi pin that is not a USB port or an accessory connector (wired to {joined})"
    else:
        what = f"{pin} is joined to {joined}, which is not allowed on the Pi's {PI_PIN_CONNECTOR[ref[1]]} connector"
    return f"{what}: {PI_HEADER_RULE}; {PI_RULE_DETAIL}."


def check_pi_header(wiring: cm.Wiring) -> List[Finding]:
    return [Finding(ERROR, "D-267", wire_id, describe_pi_violation(wiring, ref, other))
            for wire_id, ref, other in pi_header_ends(wiring)]


def run_erc(wiring: cm.Wiring) -> List[Finding]:
    return check_pi_header(wiring) + check_nets(wiring) + check_links(wiring)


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
