"""USB isolators and RailSync in cirKITT's reports: what is missing must never read OK (D-001).

- **USB isolator** (SAFETY; D-327 item 2, D-451, D-267). A Raspberry Pi USB link to an EX-CSB1 or an Arduino
  Mega goes through a USB isolator. In the wiring files (cirkitt_erc) a path of wires with no isolator part in
  it is an ERROR, one through an isolator is OK, and one isolator for two boards is a WARN. In kitt-system.toml
  (cirkitt_checks, and cirkitt_erc for links with no bare wires) any path from the Pi to such a board, straight
  or through any other device, is CANNOT CHECK until an isolator is recorded in it: its own device, status
  known, with ``part`` an id of cirkitt_erc.USB_ISOLATOR_IDS. A title never makes a device an isolator. With one
  recorded the row reads NOT CHECKED, never OK. A USB link into a board is CANNOT CHECK too when its other end is
  no isolator, no supply feeding the board, and not behind an isolator from a known Pi: a Pi under another name
  is not missed. Not seen: such a Pi on a link that does not say USB, on the board's side of an isolator, or
  recorded as a supply (kind power) with only a power link.
- **RailSync** (D-440). Several EX-CSB1 that feed track: one is the command station, every other one is a
  booster and needs its RailSync input wired. Two or more with it open WARN.

In the wiring files an isolator is known by its exact part id (cirkitt_erc.USB_ISOLATOR_IDS), and its port
pins have names that begin "USB". Its rating, its speed switch, whether
it is fitted, and a 0 V wire around it are not checked here. Advice only; nothing here touches hardware.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import dataclasses
import difflib
import re
from typing import Dict, List, Mapping, Optional, Sequence, Set, Tuple

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls

RULE = "USB isolator"
DECISIONS = "D-327, D-451, D-267"
BOARD = re.compile(r"csb[\s_-]?1|(?<![a-z])mega|2560|arduino|command[\s_-]?station", re.IGNORECASE)
PI = re.compile(r"raspberry[\s_-]*pi|raspi|(?<![a-z])rpi", re.IGNORECASE)
PI_WORD = re.compile(r"(?<![a-z])pi(?![a-z])", re.IGNORECASE)
ISOLATOR_WORD = re.compile(r"(?<![a-z])iso(lator|lation)?(?![a-z])", re.IGNORECASE)
NOT_FITTED = re.compile(r"(\bnot|n't)[\s-]+(\w+\s+){0,2}(fitted|bought|ordered|installed|connected|arrived|in\s+line)\b|\b(unfitted|removed|"
                        r"bypassed|missing|absent|planned|on\s+order|to\s+(buy|order|be\s+\w+))\b", re.IGNORECASE)
FACT = ("the USB isolator in it: record the isolator as its own device in this path, with part = \""
        + "\" or \"".join(sorted(ce.USB_ISOLATOR_IDS)) + "\", and status = \"known\" once it is fitted")
WHO = ("which end is the Raspberry Pi (live = \"pi\" on that device), or the supply (kind = \"power\", with the power link "
       "out of it)")
Parts = Mapping[str, cm.Part]
Bare = Tuple[ls.Link, str, str]


# -- the system file ----------------------------------------------------------------------------

def _names(device: ls.Device) -> str:
    return f"{device.id} {device.title}"


def is_pi(device: ls.Device) -> bool:
    """A Raspberry Pi, by its live key, id or title; the bare word "pi" counts on a controller or a power device
    that is not named as a board (a "Pi temperature bar" is an output). A Pi's supply counts too: what it feeds
    shares the Pi's 0 V."""
    if device.live == "pi" or cc._is_pi(device) or PI.search(_names(device)):
        return True
    return device.kind in ("controller", "power") and bool(PI_WORD.search(_names(device))) and not BOARD.search(_names(device))


def _feeds(device: ls.Device, link: ls.Link) -> bool:
    """``link`` is ``device`` feeding something as a supply: a power link out of a device of kind power."""
    return device.kind == "power" and link.kind == "power" and link.src == device.id


def _other_thing(system: ls.System, ident: str, parts: Parts) -> str:
    """Why ``ident`` cannot be an isolator whatever its part id says, "" when nothing does: a board, a Pi or track
    by any recorded fact, or by an id or title that does not say it is an isolator."""
    device, elec = system.devices[ident], system.devices[ident].elec
    if device.live:
        return f"it has the live key \"{device.live}\""
    if device.kind == "track":
        return "it is a track section"
    if (_recorded_board(system, ident, parts) or elec.dcc_source is not None or cc.booster_outputs(system, ident)
            or cc._dcc_touched(system, ident)
            or any(getattr(elec, name) is not None for name in elec.__dataclass_fields__ if name.startswith("regulator_"))
            or any(link.dst == ident and link.elec.into in ("regulator", "5v") for link in system.links)):
        return "it is recorded as a board (a regulator or its input, track power, or a board's part)"
    for name in (device.id, device.title):
        if (BOARD.search(name) or PI.search(name) or PI_WORD.search(name)) and not ISOLATOR_WORD.search(name):
            return f"\"{name}\" names a board or a Pi"
    return ""


def _refused(system: ls.System, ident: str, parts: Parts) -> Optional[str]:
    """Why ``ident`` does not count as a fitted USB isolator: "" when it does, None when no part id says it is one.
    Every part id recorded for it (``part`` on the device, the placed part) must be one of USB_ISOLATOR_IDS, it and
    its links known, and it joins at most two devices (which side a third one is on is not recorded; its supply
    aside). A board or a Pi never counts (_other_thing). A part id that looks like a mistyped one is named. Words in the title or spec can only take it away ("not fitted"), never give it."""
    device = system.devices[ident]
    ids = {part for part in (device.part, parts[ident].id if ident in parts else "") if part}
    if not ids & ce.USB_ISOLATOR_IDS:
        known = sorted(ce.USB_ISOLATOR_IDS)
        if "isolat" in device.part.lower() or difflib.get_close_matches(device.part.lower(), known):
            return f"\"{device.part}\" is not a part id of an isolator known here ({', '.join(known)})"
        return None
    other = _other_thing(system, ident, parts)
    if other:
        return other
    links = system.links_of(ident)
    joined = {end for link in links for end in (link.src, link.dst) if not _feeds(system.devices[end], link)} - {ident}
    word = NOT_FITTED.search(f"{device.title} {device.spec}")
    if not ids <= ce.USB_ISOLATOR_IDS:
        return "another part id is recorded or placed for it"
    if device.status != ls.KNOWN:
        return "its status is a placeholder"
    if any(link.status != ls.KNOWN for link in links):
        return "one of its links is a placeholder"
    if word:
        return f"its title or spec says \"{word.group(0)}\""
    return f"it joins {len(joined)} devices, so which are behind it is not known" if len(joined) > 2 else ""


def refusals(system: ls.System, parts: Optional[Parts] = None) -> List[str]:
    """Each device whose part is a USB isolator but that does not count as one, and why."""
    why = ((device.title, _refused(system, ident, parts or {})) for ident, device in system.devices.items())
    return [f"{title}: not counted as a fitted USB isolator, because {reason}" for title, reason in why if reason]


def _recorded_board(system: ls.System, ident: str, parts: Parts) -> bool:
    """A board by a recorded fact: it makes track power, has its own regulator or a board's live key, or is placed
    or recorded as such a part."""
    device = system.devices[ident]
    return bool((ident in parts and is_board_part(parts[ident])) or device.live in ("csb1", "mega")
                or device.elec.regulator_v is not None or BOARD.search(device.part) or cc._booster_source(system, ident))


def is_board(link: ls.Link, device: ls.Device, recorded: bool) -> bool:
    """Is ``device``, on ``link``, an EX-CSB1 or an Arduino Mega, or a board that may be one? One ``recorded`` as
    such (_recorded_board), or one whose id or title says so, of any kind (a supply named after its board is not one
    on a power link out of it)."""
    if recorded:
        return True
    if device.live == "pi" or device.id == "pi" or _feeds(device, link):
        return False
    return bool(BOARD.search(_names(device)))


def _is_usb(link: ls.Link) -> bool:
    return link.elec.into == "usb" or "usb" in f"{link.name} {link.label}".lower()


class _View:
    """One reading of a system: the links at each device, and which devices are isolators, Pis and boards."""

    def __init__(self, system: ls.System, parts: Optional[Parts]) -> None:
        parts = parts or {}
        self.devices = system.devices
        self.links = [link for link in system.links if link.elec.net != "ac"]        # mains is no USB path
        self.at: Dict[str, List[ls.Link]] = {ident: [] for ident in system.devices}
        for link in self.links:
            for ident in dict.fromkeys((link.src, link.dst)):
                self.at[ident].append(link)
        self.isolators = {ident for ident in system.devices if _refused(system, ident, parts) == ""}
        self.pis = {ident for ident, device in system.devices.items() if is_pi(device) and ident not in self.isolators}
        self.recorded = {ident for ident in system.devices if _recorded_board(system, ident, parts)}

    def board(self, link: ls.Link, ident: str) -> bool:
        return is_board(link, self.devices[ident], ident in self.recorded)

    def reach(self, start: str) -> Tuple[List[Tuple[ls.Link, str]], Set[str], Set[str]]:
        """What ``start`` is joined to with no isolator in between: ([(link, board on it)], isolators met,
        known Pis met). Every logic link and every USB link is followed in both directions and any other power
        link downstream only (a shared supply is not a USB path). The walk stops at boards and isolators."""
        boards: List[Tuple[ls.Link, str]] = []
        isolators: Set[str] = set()
        pis: Set[str] = set()
        todo, seen = [start], {start}
        while todo:
            node = todo.pop()
            for link in self.at[node]:
                other = link.dst if link.src == node else link.src
                if other in self.isolators:
                    if not _feeds(self.devices[node], link):         # a supply of the isolator is not behind it
                        isolators.add(other)
                    continue
                if other in self.pis:
                    pis.add(other)
                if self.board(link, other):
                    boards.append((link, other))
                elif other not in seen and (link.kind == "logic" or link.src == node or _is_usb(link)):
                    seen.add(other)
                    todo.append(other)
        return boards, isolators, pis

    def behind_isolator(self, isolators: Set[str]) -> bool:
        """Is a known Pi, not only its supply, joined to one of ``isolators``, straight or through more of them?"""
        todo, seen = list(isolators), set(isolators)
        while todo:
            _, more, pis = self.reach(todo.pop())
            if any(self.devices[pi].kind != "power" or self.devices[pi].live == "pi" for pi in pis):
                return True
            todo += more - seen
            seen |= more
        return False

    def no_host(self, link: ls.Link, other: str) -> bool:
        """``other``, at the far end of a USB link into a board, is no isolator, no supply feeding the board and not
        behind an isolator from a known Pi: whatever it is called, it may be the Pi."""
        if other in self.isolators or _feeds(self.devices[other], link):
            return False
        _, isolators, pis = self.reach(other)
        return bool(pis) or not self.behind_isolator(isolators)


def bare_links(system: ls.System, parts: Optional[Parts] = None) -> List[Bare]:
    """(link, Pi, board) for every link at a board that is_board knows, reached from a Pi with no isolator
    recorded on the way, whatever lies between; then every USB link of a board whose other end is not known
    (no_host), with that other end in the Pi's place. ``parts``: the placed parts, if known."""
    view = _View(system, parts)
    out: Dict[int, Bare] = {}
    for pi in sorted(view.pis, key=lambda ident: (view.devices[ident].kind == "power", list(view.devices).index(ident))):
        for link, board in view.reach(pi)[0]:
            if board != pi:
                out.setdefault(id(link), (link, pi, board))
    for link in view.links:
        if _is_usb(link) and id(link) not in out:
            for board, other in ((link.dst, link.src), (link.src, link.dst)):
                if board != other and view.board(link, board) and view.no_host(link, other):
                    out.setdefault(id(link), (link, other, board))
    return list(out.values())


def unisolated(link: ls.Link, bare: Sequence[Bare]) -> bool:
    """A power link into a board's rail that comes, or may come, from a Pi with no isolator recorded in it: one of
    the ``bare`` links joins the same two devices (a device with a rail is always a board here)."""
    return any({link.src, link.dst} == {b.src, b.dst} for b, _, _ in bare)


def fact(system: ls.System, link: ls.Link) -> str:
    return f"{cc.describe(system, link)}: {FACT}"


def system_rows(system: ls.System, bare: Optional[Sequence[Bare]] = None) -> List[cc.Result]:
    """CANNOT CHECK for each of the ``bare`` links (bare_links) and for an isolator with no Pi recorded behind it;
    NOT CHECKED for each isolator recorded between a Pi and a board (cirkitt_checks)."""
    bare = bare_links(system) if bare is None else bare
    view, rows, refused = _View(system, None), [], refusals(system)
    needs = f"A Pi USB link to an EX-CSB1 or a Mega goes through one ({DECISIONS})."
    for link, host, board in bare:
        who, name = system.devices[host].title, system.devices[board].title
        if host in view.pis:
            text = f"{name} is reached from {who} with no USB isolator recorded on the way. {needs}"
            if view.devices[host].kind == "power":
                text += f" {who} is named after the Pi: what it feeds shares the Pi's 0 V."
            if not _is_usb(link):
                text += " If this link has no copper in it (WiFi), that cannot be recorded here: check it by hand."
            missing = [fact(system, link)]
        else:
            text = (f"{name} has a USB link to {who}, which may be the Pi: it is not recorded as one, as a supply feeding "
                    f"the board, or as an isolator, and no USB isolator is recorded between it and a Pi. {needs}")
            missing = [f"{cc.describe(system, link)}: {WHO}", fact(system, link)]
        rows.append(cc.Result(cc.describe(system, link), RULE, cc.CANNOT, text, missing + refused))
    known = {id(link) for link, _, _ in bare}
    for ident in (i for i in system.devices if i in view.isolators):
        behind = dict.fromkeys(system.devices[board].title for link, board in view.reach(ident)[0]
                               if id(link) not in known)
        if not behind:
            continue
        title, boards = system.devices[ident].title, ", ".join(behind)
        if view.behind_isolator({ident}):
            rows.append(cc.Result(title, RULE, cc.SKIP,
                                  f"Recorded in front of {boards}. Its rating, its speed switch, whether it is fitted and "
                                  "a 0 V wire around it are not checked here."))
        else:
            rows.append(cc.Result(title, RULE, cc.CANNOT,
                                  f"An isolator is recorded at {boards}, but no Raspberry Pi is recorded beyond it, so which "
                                  "boards it protects is not known.", [f"{title}: {WHO}"]))
    return rows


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


def _without_planned(wiring: cm.Wiring) -> cm.Wiring:
    """The wiring with its planned wires left out, and the wires on a planned part that is not a board (an isolator,
    a hub): the USB paths that are left stand on nothing that is only planned."""
    out = {p.id for p in wiring.places.values() if p.status == cm.PLANNED and not is_board_part(wiring.part_of(p.id))}
    return dataclasses.replace(wiring, wires=tuple(
        w for w in wiring.wires if w.status != cm.PLANNED and not out & {w.a[0], w.b[0]}))


def check_isolators(wiring: cm.Wiring) -> List[ce.Finding]:
    found: List[ce.Finding] = []
    fitted = _without_planned(wiring)
    fitted_nets = ce._pi_nets(fitted)
    bare: Set[Tuple[str, str]] = set()
    nets = ce._pi_nets(wiring)
    placed = {place.id: wiring.part_of(place.id) for place in wiring.places.values()}
    for pi in wiring.places.values():
        if not ce.is_pi_part(pi.part):
            continue
        tied, visited = ce._usb_paths(wiring, pi.id, nets)
        behind = _behind_isolators(wiring, nets, [net for net, _ in visited])
        there = _behind_isolators(fitted, fitted_nets, [net for net, _ in ce._usb_paths(fitted, pi.id, fitted_nets)[1]])
        shares: Dict[str, List[str]] = {}
        for place in wiring.places.values():
            if place.id in behind and is_board_part(wiring.part_of(place.id)):
                shares.setdefault(behind[place.id], []).append(place.title)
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
                refused = _refused(wiring.system, iso.id, placed) if iso.id in wiring.system.devices else ""
                if refused:
                    found.append(ce.Finding(ce.CANNOT, RULE, place.id,
                                            f"{name} is drawn behind {iso.ref} {iso.title}, which kitt-system.toml does not "
                                            f"show as a fitted USB isolator ({DECISIONS}), because {refused}."))
                    continue
                # A design value is never a fitted isolator (D-451, D-001). Neither is one on planned wires, nor one
                # with a planned wire or part anywhere on the USB path from the Pi to the board.
                if there.get(place.id) != iso.id or cm.PLANNED in [iso.status] + [
                        w.status for w in wiring.wires if iso.id in (w.a[0], w.b[0])]:
                    found.append(ce.Finding(ce.CANNOT, RULE, place.id,
                                            f"{name} is drawn behind {iso.ref} {iso.title}, but the isolator, a part or a wire "
                                            f"on that USB path is planned, not recorded as fitted ({DECISIONS})."))
                    continue
                if len(shares[iso.id]) > 1:
                    found.append(ce.Finding(ce.WARN, RULE, place.id,
                                            f"USB isolator {iso.ref} {iso.title} is shared by {', '.join(shares[iso.id])}: "
                                            "they are joined to each other behind it. Each board's USB link has an "
                                            "isolator of its own (D-327 item 2)."))
                    continue
                found.append(ce.Finding(ce.OK, RULE, place.id,
                                        f"{name} is drawn behind USB isolator {iso.ref} {iso.title}. Its rating, its "
                                        "speed switch, whether it is fitted and a 0 V wire around it are not checked "
                                        "here."))
    pairs = dict.fromkeys((pi, board) for _, pi, board in bare_links(wiring.system, placed))
    why = "".join(f" {reason}." for reason in refusals(wiring.system, placed))
    for pi, board in pairs:
        if (pi, board) not in bare:
            found.append(ce.Finding(ce.CANNOT, RULE, f"link {pi} - {board}",
                                    f"kitt-system.toml joins {pi} to {board}, straight or through another "
                                    f"device, with no USB isolator recorded as fitted ({DECISIONS}). Missing: {FACT}, "
                                    f"and its wires.{why}"))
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
