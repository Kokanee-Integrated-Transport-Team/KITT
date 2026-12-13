"""The layout's lights for KITT LINK's Sensors tab (owner, 2026-12-12: "add lights to the sensors tab").

VIEW ONLY: nothing here switches a light. It shows only what a board has reported, never a guess:
- **Track-power lamp** (kitt_mega): mega_feed sends a letter every second (G green, B green blinking,
  R red, F red flashing, Y yellow, O dark) and the Mega answers each with ``OK green`` ... ``OK dark``.
  It prints ``WATCHDOG flash`` when no letter came for 3 s (the lamp then flashes red). KITT LINK shows the
  newest answer: **live** while it is fresh, **last known** (with its age) when it is not, and **unknown**
  when nothing was seen or the Mega restarted since.
- **Every other light** the inventory lists (``kind = "light"``), by its stage: not built (planned or
  acquired), not commissioned (installed or tested), or built but not readable by KITT LINK.
- **Planned lights not in the inventory yet** (the Pi temperature bar, the block occupancy lights, the hut
  street lamps, EPICAC's rows), as placeholders that name where they are coming from. Each disappears by
  itself once an inventory light covers it.

Python 3.11 compatible. Standard library only. No GTK, no device.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable, List, Mapping, Optional, Sequence, Tuple

LAMP_KEY = "light:lamp"                    # the Mega's newest lamp answer (rx)
LAMP_ASKED_KEY = "light:lamp:asked"        # the newest lamp letter mega_feed sent (tx)
LAMP_LIVE_S = 5.0                          # the Pi repeats its letter every second; the Mega answers each

LAMP_STATES = {
    "green": "green steady: track power on",
    "blink": "green blinking: track power on, a train running",
    "red": "red steady: track power off",
    "flash": "red flashing: track power unknown",
    "yellow": "yellow steady: track short",
    "dark": "all dark",
    "watchdog": "red flashing: the Mega's watchdog (no letter from the Pi for 3 s)",
}
LAMP_LETTERS = {"G": "green steady", "B": "green blinking", "R": "red steady", "F": "red flashing",
                "Y": "yellow steady", "O": "all dark"}
_OK_RE = re.compile(r"^OK (green|blink|red|flash|yellow|dark)$")

# Health words (link_system's): live, last known, unknown, not built.
LIVE, LAST_KNOWN, UNKNOWN, NOT_BUILT, UNREADABLE = "ok", "stale", "waiting", "placeholder", "unwatched"

# Planned lights the inventory does not list yet: (key, name, where, why, words that mean an inventory light
# covers it). Names and sources only; nothing about their state is claimed.
PLANNED: Tuple[Tuple[str, str, str, str, Tuple[str, ...]], ...] = (
    ("light:pi_temp_bar", "Pi temperature bar", "Mega (planned)",
     "not built: the Mega side is kitt_mega 2 (PR 109); the Pi side (pi_temp_bar.py) works out the level but "
     "nothing sends it yet", ("temperature", "pi_temp")),
    ("light:hut_lamps", "Hut street lamps", "huts (planned)", "not built: planned with the block huts",
     ("street",)),
    ("light:epicac", "EPICAC activity lights (rows)", "planned", "not built: EPICAC design, PRs 87 and 102",
     ("epicac",)),
)
OCC_WORDS = ("occupancy light", "occ_light", "block_light")
INVENTORY_NOTES = {"signal_heads": "Trackside signals: CROR design in PR 129 (owner approval pending)."}
LAMP_ITEMS = ("lamp_green", "lamp_red", "lamp_yellow")


def lamp_reading(line: str) -> Optional[str]:
    """The lamp state a Mega line reports ("green" ... "dark", "watchdog"), or None."""
    line = line.strip()
    if line == "WATCHDOG flash":
        return "watchdog"
    match = _OK_RE.match(line)
    return match.group(1) if match else None


def lamp_letter(line: str) -> Optional[str]:
    """A lamp letter mega_feed sent ("G" ...), or None."""
    line = line.strip()
    return line if line in LAMP_LETTERS else None


@dataclass
class LightRow:
    key: str
    name: str
    where: str
    health: str
    now: str
    details: List[str] = field(default_factory=list)


def _age(fmt_age, now: float, ts: float) -> str:
    return fmt_age(now - ts)


def lamp_row(now: float, fmt_age, answer, asked, ready, items: Sequence) -> LightRow:
    """The track-power lamp. ``answer`` / ``asked`` / ``ready``: the newest lamp answer, lamp letter and Mega
    READY line (objects with ``value`` and ``ts``, or None)."""
    pins = ", ".join(f"{i.title.split(',')[-1].strip()} on {'/'.join(p.pin for p in i.pins)}"
                     for i in items if i.id in LAMP_ITEMS and i.pins)
    details = [f"LEDs: {pins}" if pins else "LEDs: not in the inventory",
               "Shown from the Mega's own answer to each letter (OK green ...), never from what was asked."]
    if asked is not None:
        details.append(f"Last letter sent by mega_feed: {asked.value} ({LAMP_LETTERS.get(asked.value, '?')}) "
                       f"{_age(fmt_age, now, asked.ts)}")
    restarted = ready is not None and (answer is None or ready.ts > answer.ts)
    if answer is None or restarted:
        if restarted:
            text = f"unknown: the Mega restarted {_age(fmt_age, now, ready.ts)} and has not answered a letter since"
        elif asked is not None:
            text = "unknown: letters sent, no answer seen (is the Mega running kitt_mega?)"
        else:
            text = "unknown: no lamp letter or answer seen (mega_feed sends them while it serves the lamp)"
        return LightRow(LAMP_KEY, "Track-power lamp", "Mega D33 / D32 / D31", UNKNOWN, text, details)
    state = LAMP_STATES.get(answer.value, answer.value)
    age = now - answer.ts
    if age <= LAMP_LIVE_S:
        return LightRow(LAMP_KEY, "Track-power lamp", "Mega D33 / D32 / D31", LIVE, state, details)
    return LightRow(LAMP_KEY, "Track-power lamp", "Mega D33 / D32 / D31", LAST_KNOWN,
                    f"last known {_age(fmt_age, now, answer.ts)}: {state}", details)


def _stage_health(stage: str) -> Tuple[str, str]:
    if stage in ("planned", "acquired", ""):
        return NOT_BUILT, f"not built ({stage or 'planned'})"
    if stage in ("installed", "tested"):
        return NOT_BUILT, f"not commissioned ({stage})"
    return UNREADABLE, "built; KITT LINK can't read it"


def _covered(items: Sequence, words: Iterable[str]) -> bool:
    words = [w.lower() for w in words]
    return any(any(w in f"{i.id} {i.title}".lower() for w in words) for i in items)


def light_rows(now: float, fmt_age, book, items: Sequence = (), blocks: Sequence[Tuple[str, str]] = ()
               ) -> List[LightRow]:
    """Every light, in order: the track-power lamp, the inventory's other lights, then planned placeholders.
    ``book``: link_sensors.SensorBook (duck-typed: ``reading(key)``). ``items``: inventory items with
    ``kind == "light"``. ``blocks``: (name, title) of the layout's blocks, for the block occupancy lights."""
    rows = [lamp_row(now, fmt_age, book.reading(LAMP_KEY), book.reading(LAMP_ASKED_KEY),
                     book.reading("mega:ready"), items)]
    for item in items:
        if item.id in LAMP_ITEMS:
            continue
        health, text = _stage_health(item.stage)
        board = item.board if item.board not in ("", "?") else "board not chosen"
        details = [f"Inventory: {item.id}, stage {item.stage or '?'}"]
        if item.id in INVENTORY_NOTES:
            details.append(INVENTORY_NOTES[item.id])
        details += list(item.notes)
        rows.append(LightRow(f"light:{item.id}", item.title, board, health, text, details))
    if not _covered(items, OCC_WORDS):
        for name, title in blocks:
            rows.append(LightRow(f"light:occ:{name}", f"{title} occupancy lights (1-5)", "trackside (planned)",
                                 NOT_BUILT, "not built: block occupancy lights, PRs 117 and 133",
                                 ["Five status lights per block (owner design). Nothing is wired or flashed yet."]))
    for key, name, where, why, words in PLANNED:
        if not _covered(items, words):
            rows.append(LightRow(key, name, where, NOT_BUILT, why, ["Planned; not in the inventory yet."]))
    return rows


def block_list(diagram) -> List[Tuple[str, str]]:
    """(name, title) of a layout's blocks, for the occupancy-light placeholders ([] with no layout)."""
    if diagram is None:
        return []
    return [(name, info.title) for name, info in diagram.blocks.items()]


class _NoReadings:
    def reading(self, _key):
        return None


def light_keys(items: Sequence = (), blocks: Sequence[Tuple[str, str]] = ()) -> List[LightRow]:
    """The rows light_rows would give with nothing reported: the keys and names, for the sensor index."""
    return light_rows(0.0, lambda _s: "", _NoReadings(), items, blocks)


_INVENTORY: List[List] = []


def inventory_lights() -> List:
    """The inventory's lights, read once per KITT LINK run (never raises: an unreadable inventory gives
    none; a later edit shows after a restart, as for the other configuration files)."""
    if not _INVENTORY:
        try:
            from services.pi_services import kitt_inventory as ki
            _INVENTORY.append([i for i in ki.load().items if i.kind == "light"])
        except (ImportError, OSError, ValueError):
            _INVENTORY.append([])
    return _INVENTORY[0]
