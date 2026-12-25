"""cirKITT Designer and the device inventory, side by side: one model, checked both ways.

The device inventory (``hardware/wiring/inventory.toml``, kitt_inventory.py) holds each device's
stage (planned ... confirmed working) and the pin assignment table. cirKITT's wiring files hold the
parts, places and wires. This module joins them and checks that they agree
(docs/cirkitt-designer.md 4.5, docs/inventory.md):

- an item's ``place`` is placed in the wiring files, and its ``item_pin`` is a pin of that place's part;
- a wire that lands on a board pin agrees with the assignment for it: the item's pin and the board
  pin it is assigned to are joined (through wires, a part's bridges, or a series resistor). Not wired
  yet is fine while the item is planned or acquired; from installed on, the wiring should show it;
- a block detector's ``commissioned`` in the layout's ``occupancy.toml`` (read by the occupancy
  engine) agrees with its stage: commissioned means confirmed working.

Results use cirkitt_erc's levels (ERROR, WARN, OK, CANNOT CHECK, INFO). Advice only.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import pathlib
from typing import Dict, List, Optional, Set, Tuple

from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import kitt_inventory as ki
from services.pi_services import link_layout as lay
from services.pi_services import occupancy as occ

DEFAULT_LAYOUT = lay.DEFAULT_LAYOUT
# Stage colours for badges (fill, text): planned grey, acquired blue, installed amber, tested purple,
# confirmed green, retired red (out of service, kept in the file as a record, D-206).
STAGE_RGB = {"planned": ((0.90, 0.90, 0.90), (0.35, 0.35, 0.35)),
             "acquired": ((0.85, 0.91, 0.98), (0.08, 0.30, 0.60)),
             "installed": ((1.00, 0.95, 0.84), (0.60, 0.33, 0.02)),
             "tested": ((0.93, 0.88, 0.97), (0.40, 0.16, 0.55)),
             "confirmed": ((0.89, 0.96, 0.90), (0.10, 0.45, 0.20)),
             "retired": ((0.98, 0.87, 0.87), (0.62, 0.11, 0.11))}
STAGE_HEX = {"planned": "#5F5F5F", "acquired": "#1565C0", "installed": "#B45309", "tested": "#6A1B9A",
             "confirmed": "#1A7F37", "retired": "#9E1C1C"}
RETIRED = "retired"
BADGE_REASON_CHARS = 40


def load(path: pathlib.Path = ki.DEFAULT_INVENTORY) -> Tuple[Optional[ki.Inventory], str]:
    """(inventory, "") or (None, why it cannot be read)."""
    try:
        return ki.load(path), ""
    except ki.InventoryError as exc:
        return None, str(exc)


def stage_by_place(inv: Optional[ki.Inventory]) -> Dict[str, ki.Item]:
    """The inventory item that names each cirKITT place. An item in service wins over a retired one for
    the same place; a place whose only item is retired gets that item, so it shows as retired."""
    if inv is None:
        return {}
    found = {item.place: item for item in inv.retired_items() if item.place}
    found.update({item.place: item for item in inv.active().items if item.place})
    return found


def stage_of(item: ki.Item) -> str:
    """The stage to show for an item: "retired" for a retired item, never the stage it had before."""
    return RETIRED if item.retired else item.stage


def badge_word(item: ki.Item) -> str:
    """The badge text on a box: the stage, or RETIRED with its reason (shortened to fit)."""
    if not item.retired:
        return item.stage.upper()
    reason = item.retired_reason
    if len(reason) > BADGE_REASON_CHARS:
        reason = reason[:BADGE_REASON_CHARS - 3].rstrip() + "..."
    return f"RETIRED: {reason}" if reason else "RETIRED"


def _graph(wiring: cm.Wiring) -> Dict[cm.PinRef, Set[cm.PinRef]]:
    """Pins joined by wires, a part's bridges, or through a resistor (a lamp LED's series resistor)."""
    adjacency: Dict[cm.PinRef, Set[cm.PinRef]] = {}

    def join(a: cm.PinRef, b: cm.PinRef) -> None:
        adjacency.setdefault(a, set()).add(b)
        adjacency.setdefault(b, set()).add(a)

    for wire in wiring.wires:
        join(wire.a, wire.b)
    # Follow bridges from every pin reached so far, including pins reached through another bridge, so
    # chained bridges (a-b, b-c, c-d) are one path.
    stack = list(adjacency)
    seen = set(stack)
    while stack:
        ref = stack.pop()
        part = wiring.part_of(ref[0])
        pairs = list(part.bridges) + ([(part.pins[0].name, part.pins[1].name)] if part.id == "resistor" else [])
        for x, y in pairs:
            if ref[1] in (x, y):
                join((ref[0], x), (ref[0], y))
                other = (ref[0], y if ref[1] == x else x)
                if other not in seen:
                    seen.add(other)
                    stack.append(other)
    return adjacency


def _reach(graph: Dict[cm.PinRef, Set[cm.PinRef]], start: cm.PinRef) -> Set[cm.PinRef]:
    seen, stack = {start}, [start]
    while stack:
        for nxt in graph.get(stack.pop(), ()):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def check_items(wiring: cm.Wiring, inv: ki.Inventory) -> List[ce.Finding]:
    found: List[ce.Finding] = []
    inv = inv.active()      # a retired item holds no pins and is not checked (D-206)
    graph = _graph(wiring)
    unplaced_boards: Set[str] = set()
    for item in inv.items:
        subject = f"item {item.id}"
        if not item.place:
            continue
        if item.place not in wiring.places:
            found.append(ce.Finding(ce.ERROR, "inventory place", subject,
                                    f"names place {item.place!r}, which no wiring file places."))
            continue
        part = wiring.part_of(item.place)
        for use in item.pins:
            if part.pin(use.item_pin) is None:
                found.append(ce.Finding(ce.ERROR, "inventory pin", subject,
                                        f"pin {use.item_pin!r} is not a pin of {part.id} ({item.place})."))
                continue
            if use.board not in wiring.places:
                unplaced_boards.add(use.board)
                continue
            board_part = wiring.part_of(use.board)
            if board_part.pin(use.pin) is None:
                found.append(ce.Finding(ce.ERROR, "inventory pin", subject,
                                        f"board pin {use.pin!r} is not a pin of {board_part.id} ({use.board})."))
                continue
            mine, board = (item.place, use.item_pin), (use.board, use.pin)
            reach = _reach(graph, mine)
            if board in reach:
                planned = [w.id for w in wiring.wires if w.status == cm.PLANNED and w.a in reach and w.b in reach]
                if planned and ki.STAGES.index(item.stage) >= ki.STAGES.index("installed"):
                    found.append(ce.Finding(ce.WARN, "wired as assigned", subject,
                                            f"is {ki.STAGE_LABELS[item.stage]}, but its wiring to {use.board}:{use.pin} is "
                                            f"only planned ({', '.join(planned)}), not installed. One of the two is wrong."))
                    continue
                found.append(ce.Finding(ce.INFO if planned else ce.OK, "wired as assigned", subject,
                                        f"{item.place}:{use.item_pin} reaches {use.board}:{use.pin} as assigned"
                                        + (f", as planned: {', '.join(planned)} not installed." if planned else ".")))
                continue
            other = sorted(ref for ref in reach if ref[0] == use.board)
            if other:
                found.append(ce.Finding(ce.ERROR, "wired as assigned", subject,
                                        f"{item.place}:{use.item_pin} is wired to {use.board}:{other[0][1]}, "
                                        f"but the inventory assigns {use.board}:{use.pin}."))
            elif ki.STAGES.index(item.stage) >= ki.STAGES.index("installed"):
                found.append(ce.Finding(ce.WARN, "wired as assigned", subject,
                                        f"is {ki.STAGE_LABELS[item.stage]}, but no wire joins "
                                        f"{item.place}:{use.item_pin} to {use.board}:{use.pin} in the wiring files."))
            else:
                found.append(ce.Finding(ce.INFO, "wired as assigned", subject,
                                        f"{item.stage}: not wired yet ({use.board}:{use.pin} assigned)."))
    for board in sorted(unplaced_boards):
        found.append(ce.Finding(ce.CANNOT, "wired as assigned", f"board {board}",
                                f"{board} is not placed in the wiring files yet, so wires to its pins cannot be "
                                "checked against the inventory."))
    return found


def _detector_item(inv: ki.Inventory, sensor: str) -> Optional[ki.Item]:
    """The item behind an occupancy.toml sensor ("mega:B1" -> the item with a Mega pin whose
    firmware name is detectors:B1)."""
    board, _, channel = sensor.partition(":")
    for item in inv.active().items:
        if any(use.board == board and use.firmware == f"detectors:{channel}" for use in item.pins):
            return item
    return None


def check_detectors(inv: ki.Inventory, layout: pathlib.Path = DEFAULT_LAYOUT) -> List[ce.Finding]:
    """commissioned (occupancy engine) against stage (inventory): one truth, two readers."""
    path = pathlib.Path(layout) / occ.CONFIG_FILE
    try:
        config = occ.load_config(path)
    except (occ.OccupancyConfigError, OSError) as exc:
        return [ce.Finding(ce.CANNOT, "detector stage", str(path), f"cannot read it: {exc}")]
    found: List[ce.Finding] = []
    for block, det in sorted(config.detectors.items()):
        subject = f"detector {det.sensor} ({block})"
        item = _detector_item(inv, det.sensor)
        if item is None and det.commissioned:
            # At least as severe as a commissioned detector below confirmed: nothing confirms it works.
            found.append(ce.Finding(ce.ERROR, "detector stage", subject,
                                    "occupancy.toml has it commissioned (trusted to say CLEAR), but it has no "
                                    "item in service in the inventory (a pin with firmware "
                                    f"detectors:{det.sensor.partition(':')[2]}), so nothing records it as "
                                    "confirmed working. The owner decides which file is wrong."))
        elif item is None:
            found.append(ce.Finding(ce.WARN, "detector stage", subject,
                                    "has no item in service in the inventory (a pin with firmware "
                                    f"detectors:{det.sensor.partition(':')[2]})."))
        elif det.commissioned and item.stage != "confirmed":
            found.append(ce.Finding(ce.ERROR, "detector stage", subject,
                                    f"occupancy.toml has it commissioned (trusted to say CLEAR), but the inventory "
                                    f"has {item.id} as {ki.STAGE_LABELS[item.stage]}"
                                    + (f": {item.evidence.rstrip('.')}." if item.evidence else ".")
                                    + " One of the two is wrong; the owner decides which."))
        elif item.stage == "confirmed" and not det.commissioned:
            found.append(ce.Finding(ce.WARN, "detector stage", subject,
                                    f"{item.id} is confirmed working in the inventory but not commissioned in "
                                    "occupancy.toml, so the occupancy engine does not trust it to say CLEAR."))
        else:
            found.append(ce.Finding(ce.OK, "detector stage", subject,
                                    f"{item.id} is {item.stage}; commissioned = {str(det.commissioned).lower()}."))
    return found


def cannot_read(problem: str) -> ce.Finding:
    """The CANNOT CHECK row for an unreadable inventory, so the checks it stops are not dropped in silence."""
    return ce.Finding(ce.CANNOT, "inventory", "inventory.toml",
                      f"cannot read it: {problem}. The inventory cross-checks did not run, including the check "
                      "that a detector commissioned in occupancy.toml is confirmed working.")


def run(wiring: Optional[cm.Wiring], inv: Optional[ki.Inventory], layout: pathlib.Path = DEFAULT_LAYOUT,
        problem: Optional[str] = None) -> List[ce.Finding]:
    """``problem``: why the inventory could not be read, when ``inv`` is None; it gives a CANNOT CHECK row,
    with 'no reason given' when it is empty. None: no inventory was asked for, so no row."""
    if inv is None:
        return [] if problem is None else [cannot_read(problem or "no reason given")]
    found = check_items(wiring, inv) if wiring is not None else []
    return found + check_detectors(inv, layout)
