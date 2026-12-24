"""USB isolators and RailSync in Cirkitt's reports: what is missing must never read OK (D-001).

- **USB isolator** (SAFETY; D-327 item 2, D-451, D-267). A Raspberry Pi USB link to an EX-CSB1 or an Arduino
  Mega goes through a USB isolator. In the wiring files (cirkitt_erc) a path of wires with no isolator part in
  it is an ERROR, one through an isolator is OK, and a link of kitt-system.toml from the Pi straight to such a
  board, which no wires show bare, is CANNOT CHECK. In the system file alone (cirkitt_checks) a link says
  nothing of an isolator, so a direct link, or one through a hub or any other device, is CANNOT CHECK. To clear
  it, record the isolator as its own device between the two, with a title that begins "USB isolator".
- **RailSync** (D-440). Several EX-CSB1 that feed track: one is the command station, every other one is a
  booster and needs its RailSync input wired. Two or more with it open WARN.

In the wiring files an isolator is known by its exact part id (cirkitt_erc.USB_ISOLATOR_IDS), and its port
pins have names that begin "USB". Its rating, its speed switch, whether
it is fitted, and a 0 V wire around it are not checked here. Advice only; nothing here touches hardware.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import re
from typing import Dict, List, Mapping, Optional, Set, Tuple

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls

RULE = "USB isolator"
DECISIONS = "D-327, D-451, D-267"
BOARD = re.compile(r"csb[\s_-]?1|(?<![a-z])mega|2560|arduino|command station", re.IGNORECASE)
PI = re.compile(r"raspberry\s*pi|(?<![a-z])rpi|^pi([\s_-]?\d.*)?$", re.IGNORECASE)
ISOLATOR = re.compile(r"^(usb[\s_-]?)?isolator\b", re.IGNORECASE)
FACT = ("the USB isolator in it: record the isolator as its own device, titled \"USB isolator ...\", with one link "
        "from the Pi to it and one from it to the board")


# -- the system file ----------------------------------------------------------------------------

def is_pi(device: ls.Device) -> bool:
    return device.kind != "power" and (cc._is_pi(device) or bool(PI.search(device.id) or PI.search(device.title)))


def is_board(system: ls.System, link: ls.Link, ident: str, parts: Mapping[str, cm.Part]) -> bool:
    """Is ``ident``, on ``link``, an EX-CSB1 or an Arduino Mega? A device that makes track power, one placed as
    such a part, or one whose id or title says so, of any kind (a supply named after its board is not one, unless
    a logic link reaches it). An isolator is known by its title, which begins with the word."""
    device = system.devices[ident]
    if cc._booster_source(system, ident) or (ident in parts and is_board_part(parts[ident])):
        return True
    if is_pi(device) or ISOLATOR.search(device.title) or (device.kind == "power" and link.kind == "power"):
        return False
    return bool(BOARD.search(device.id) or BOARD.search(device.title))


def _is_usb(link: ls.Link) -> bool:
    return link.elec.into == "usb" or "usb" in f"{link.name} {link.label}".lower()


def bare_links(system: ls.System, parts: Optional[Mapping[str, cm.Part]] = None) -> List[Tuple[ls.Link, str, str]]:
    """(link, Pi, board) for every link that reaches a board from a Pi with no isolator recorded on the way: a
    board is one that is_board knows. From the Pi itself every link is followed, whatever its name (the Pi reaches
    other boards only by USB, D-267); beyond another device, every link of a hub and every link that says USB. ``parts``: the placed parts, if known."""
    parts = parts or {}
    out: List[Tuple[ls.Link, str, str]] = []
    for pi in (d.id for d in system.devices.values() if is_pi(d)):
        todo, seen = [pi], {pi}
        while todo:
            node = todo.pop()
            here = system.devices[node]
            hub = "hub" in f"{here.id} {here.title}".lower()
            for link in system.links:
                if node not in (link.src, link.dst) or not (node == pi or hub or _is_usb(link)):
                    continue
                other = link.dst if link.src == node else link.src
                device = system.devices[other]
                if is_board(system, link, other, parts):
                    if all(link is not l for l, _, _ in out):
                        out.append((link, pi, other))
                elif other not in seen and (device.kind != "power" or link.kind == "logic") and not (
                        ISOLATOR.search(device.title)
                        or (other in parts and parts[other].id in ce.USB_ISOLATOR_IDS)):
                    seen.add(other)
                    todo.append(other)
    return out


def fact(system: ls.System, link: ls.Link) -> str:
    return f"{cc.describe(system, link)}: {FACT}"


def system_rows(system: ls.System) -> List[cc.Result]:
    """One CANNOT CHECK row for each link that reaches a board from a Pi with no isolator (cirkitt_checks)."""
    return [cc.Result(cc.describe(system, link), RULE, cc.CANNOT,
                      f"A Pi USB link to an EX-CSB1 or a Mega goes through a USB isolator ({DECISIONS}); none is "
                      "recorded in this one.", [fact(system, link)]) for link, _, _ in bare_links(system)]


# -- the wiring files ---------------------------------------------------------------------------

def is_board_part(part: cm.Part) -> bool:
    return not ce.is_pi_part(part.id) and (bool(BOARD.search(part.id)) or any(p.kind == "dcc" for p in part.drives))


def _behind_isolators(wiring: cm.Wiring, nets: List[cm.Net], visited: List[cm.Net]) -> Dict[str, str]:
    """Places on a USB path beyond an isolator that hangs on one of the ``visited`` nets -> that isolator."""
    net_of = {ref: net for net in nets for ref in net.pins if net.wires}
    found: Dict[str, str] = {}
    todo = [(place, place) for net in visited for place, _ in net.pins
            if wiring.places[place].part in ce.USB_ISOLATOR_IDS]
    seen: Set[str] = set()
    while todo:
        place, isolator = todo.pop()
        if place in seen:
            continue
        seen.add(place)
        found.setdefault(place, isolator)
        for pin in wiring.part_of(place).pins:
            net = net_of.get((place, pin.name))
            if net is None or not pin.name.upper().startswith("USB") or any(net is v for v in visited):
                continue
            todo += [(other, isolator) for other, _ in net.pins if not ce.is_pi_part(wiring.places[other].part)]
    return found


def check_isolators(wiring: cm.Wiring) -> List[ce.Finding]:
    found: List[ce.Finding] = []
    bare: Set[Tuple[str, str]] = set()
    nets = ce._pi_nets(wiring)
    for pi in wiring.places.values():
        if not ce.is_pi_part(pi.part):
            continue
        tied, visited = ce._usb_paths(wiring, pi.id, nets)
        behind = _behind_isolators(wiring, nets, [net for net, _ in visited])
        for place in wiring.places.values():
            if not is_board_part(wiring.part_of(place.id)):
                continue
            name = f"{place.ref} {place.title}"
            if place.id in tied:
                bare.add((pi.id, place.id))
                found.append(ce.Finding(ce.ERROR, RULE, place.id,
                                        f"{name} is on {pi.id}:{tied[place.id]} by USB with no USB isolator in the "
                                        f"path: every USB link from the Pi to an EX-CSB1 or a Mega goes through one "
                                        f"({DECISIONS})."))
            elif place.id in behind:
                iso = wiring.places[behind[place.id]]
                found.append(ce.Finding(ce.OK, RULE, place.id,
                                        f"{name} is drawn behind USB isolator {iso.ref} {iso.title}. Its rating, its "
                                        "speed switch, whether it is fitted and a 0 V wire around it are not checked "
                                        "here."))
    parts = {place.id: wiring.part_of(place.id) for place in wiring.places.values()}
    pairs = dict.fromkeys((pi, board) for _, pi, board in bare_links(wiring.system, parts))
    for pi, board in pairs:
        if (pi, board) not in bare:
            found.append(ce.Finding(ce.CANNOT, RULE, f"link {pi} - {board}",
                                    f"kitt-system.toml links {pi} to {board} with no USB isolator recorded "
                                    f"({DECISIONS}): record the isolator as its own device between them, and its wires."))
    return found


def check_railsync(wiring: cm.Wiring) -> List[ce.Finding]:
    """Of the places that feed track and have a RailSync input, only the command station's may be open."""
    wired = {ref for wire in wiring.wires for ref in (wire.a, wire.b)}
    left_open = []
    for place in wiring.places.values():
        part = wiring.part_of(place.id)
        sync = [pin.name for pin in part.pins if pin.name.upper().startswith("RAILSYNC")]
        feeds = any((place.id, pin) in wired for port in part.drives if port.kind == "dcc"
                    for pin in (port.plus, port.minus))
        if sync and feeds and any((place.id, pin) not in wired for pin in sync):
            left_open.append(f"{place.ref} {place.title}")
    if len(left_open) < 2:
        return []
    return [ce.Finding(ce.WARN, "RailSync", ", ".join(left_open),
                       "each feeds track and has its RailSync input open (both wires are needed). Only one can be the "
                       "command station: a booster with no RailSync has no DCC to repeat (D-440).")]


def check(wiring: cm.Wiring) -> List[ce.Finding]:
    return check_isolators(wiring) + check_railsync(wiring)
