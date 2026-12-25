"""KITT LINK's Orders tab: the places beer is delivered to, their switches, and a clock for each order.
No GTK here; the time and the boot id are passed in, so all of it can be tested.

Records:

- ``kitt/beer_places.toml`` lists the places (the beer elevators), with the default of each switch and
  whether the machine is built. None is built today.
- ``beer_places.json`` (services/data, on the Pi only, not in git) holds the switch changes made on the
  screen: ``{"version": 1, "on": {"ELEV-UNLOAD-03": true}}``. A place that is not in it has its default.
  It is written whole or not at all. If it is damaged the defaults are shown, and nothing can be
  switched until the file is repaired or removed.
- The start of each order is kept in ``beer_queue.json`` (beer_orders.py): ``place``, ``started``,
  ``started_mono``, ``started_boot`` and ``ran_s``. Orders placed before these existed have none of
  them, and are shown as "place not chosen" and without a time.

An order to a place that is not built is accepted and waits in the queue. A switch only says whether
people can choose the place: it moves nothing. Switching needs admin mode and never works in a remote
session (D-497); it goes in the admin audit first, and is not done if that line cannot be written.

A time is shown only when it is known: the same start of the computer, and a stamp that is not ahead of
the clock. The time of day is never used for it, so setting the clock changes nothing. The distance is
not measured by anything yet.

Nothing here opens a serial port or talks to a board. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import dataclasses
import json
import math
import pathlib
import tomllib
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from services.pi_services import beer_orders as bo
from services.pi_services import kitt_users as ku

PLACES_TOML = ku.REPO / "kitt" / "beer_places.toml"
SWITCHES_FILE = "beer_places.json"
VERSION = 1
LOAD, UNLOAD = "load", "unload"
KIND_TEXT = {LOAD: "loading", UNLOAD: "unloading"}

SCALE = 87                       # HO: 1:87
AHEAD_S = 1.0                    # a start stamped just after "now" was read is not a stamp from the future
MAX_TEXT = 60                    # longest place text or name shown

NOT_BUILT = "not built yet"
SWITCHES_UNKNOWN = "Switches not known: defaults shown"
CHOOSE_FIRST = "Choose a place first."
NOT_CHOSEN = "place not chosen"
NOT_STARTED = "--:--"
TIME_UNKNOWN = "time not known"
LAYOUT_LABEL = "layout time"
NOT_MEASURED = "not measured yet"
ALL_TIME_DISTANCE = f"All-time distance: {NOT_MEASURED}"
NO_WAY_BACK = "how a can gets back to the fridge is not designed."
LOADED = f"Loaded: {NO_WAY_BACK}"
MAY_BE_LOADED = f"May be loaded: {NO_WAY_BACK}"        # released mid-order: nobody knows until someone looks
ADMIN_OFF = "Admin mode is off: nothing was changed."
DEMO_ORDERS = "Demo: nothing was recorded. Orders are off while the made-up panels are shown."
DEMO_NOT_RECORDED = "Demo or replay: nothing was recorded."
DEMO_HEADING = "DEMO DATA, NOT REAL · "
AUDIT_EVENT = "beer place switched"


# --------------------------------------------------------------------------------------------
# Places


@dataclass(frozen=True)
class Place:
    """One beer elevator. ``on``: people can choose it. ``exists``: the machine is built."""
    tag: str
    letter: str
    name: str
    kind: str                    # LOAD or UNLOAD
    phase: int
    on: bool
    exists: bool


def _short(text: object, limit: int = MAX_TEXT) -> str:
    """One line of at most ``limit`` characters."""
    line = " ".join(str(text).split())
    return line if len(line) <= limit else line[:limit - 1] + "…"


def _place(raw: object) -> Place:
    """One [[place]] table, checked. Raises ValueError with what is wrong."""
    if not isinstance(raw, dict):
        raise ValueError("a place is not a table")
    texts = {}
    for key in ("tag", "letter", "name", "kind"):
        value = raw.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > MAX_TEXT or not value.isprintable():
            raise ValueError(f"a place has no usable {key}")
        texts[key] = value.strip()
    if texts["kind"] not in KIND_TEXT:
        raise ValueError(f"{texts['tag']}: kind must be load or unload")
    phase = raw.get("phase")
    if type(phase) is not int or phase < 1:
        raise ValueError(f"{texts['tag']}: phase must be a whole number, 1 or more")
    for key in ("on", "exists"):
        if type(raw.get(key)) is not bool:
            raise ValueError(f"{texts['tag']}: {key} must be true or false")
    return Place(texts["tag"], texts["letter"], texts["name"], texts["kind"], phase, raw["on"], raw["exists"])


def _read_places(toml: pathlib.Path) -> Tuple[Place, ...]:
    """The places with their default switches. Raises OSError or ValueError."""
    raw = tomllib.loads(pathlib.Path(toml).read_text(encoding="utf-8"))
    if type(raw.get("version")) is not int or raw["version"] != VERSION:
        raise ValueError("unknown version")
    entries = raw.get("place")
    if not isinstance(entries, list) or not entries:
        raise ValueError("no places")
    places = tuple(_place(entry) for entry in entries)
    for what, values in (("tag", [p.tag for p in places]), ("letter", [p.letter for p in places])):
        if len({v.casefold() for v in values}) != len(values):
            raise ValueError(f"the same {what} twice")
    return places


def _read_switches(data_dir: Optional[pathlib.Path]) -> Tuple[Dict[str, bool], str]:
    """The switch changes made on the screen, and SWITCHES_UNKNOWN if the file is damaged. No file: none."""
    if data_dir is None:
        return {}, ""
    try:
        raw = json.loads((pathlib.Path(data_dir) / SWITCHES_FILE).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}, ""
    except (OSError, ValueError, RecursionError):
        return {}, SWITCHES_UNKNOWN
    if not isinstance(raw, dict) or type(raw.get("version")) is not int or raw["version"] != VERSION:
        return {}, SWITCHES_UNKNOWN
    switches = raw.get("on")
    if not isinstance(switches, dict) or any(type(v) is not bool for v in switches.values()):
        return {}, SWITCHES_UNKNOWN
    return switches, ""


def _switched(places: Sequence[Place], switches: Dict[str, bool]) -> Tuple[Place, ...]:
    return tuple(dataclasses.replace(p, on=switches.get(p.tag, p.on)) for p in places)


def load_places(toml: pathlib.Path = PLACES_TOML,
                data_dir: Optional[pathlib.Path] = None) -> Tuple[Tuple[Place, ...], str]:
    """(places, problem). Damaged switches: the defaults, and SWITCHES_UNKNOWN. A list that cannot be read:
    no places at all, and why. ``data_dir`` None (demo, replay): the defaults."""
    try:
        places = _read_places(toml)
    except (OSError, ValueError, RecursionError) as exc:       # TOMLDecodeError is a ValueError
        why = type(exc).__name__ if isinstance(exc, OSError) else _short(exc, 120)
        return (), f"Places not known: {pathlib.Path(toml).name} cannot be read ({why})"
    switches, problem = _read_switches(data_dir)
    return _switched(places, switches), problem


def _find(places: Sequence[Place], tag: str) -> Optional[Place]:
    return next((p for p in places if p.tag == tag), None)


def _on(places: Sequence[Place], kind: str) -> List[Place]:
    return [p for p in places if p.kind == kind and p.on]


def buttons(places: Sequence[Place]) -> List[Tuple[str, str]]:
    """(tag, text) of each place an order can go to now: the unloading places that are switched on."""
    return [(p.tag, f"{p.letter} · {p.name if p.exists else NOT_BUILT}") for p in _on(places, UNLOAD)]


def switch_text(place: Place) -> str:
    """The text beside a place's switch: "C · Beside the wye · unloading · phase 2 · not built yet"."""
    parts = [place.letter, place.name, KIND_TEXT[place.kind], f"phase {place.phase}"]
    return " · ".join(parts + ([] if place.exists else [NOT_BUILT]))


def only_place(places: Sequence[Place]) -> str:
    """The tag of the only unloading place that is on, or "" when there are several or none."""
    on = _on(places, UNLOAD)
    return on[0].tag if len(on) == 1 else ""


def still_picked(places: Sequence[Place], picked: str) -> str:
    """The place picked on the screen while an order can still go there; else the only place that is on, or ""."""
    return picked if picked and picked in [tag for tag, _ in buttons(places)] else only_place(places)


def letter_text(places: Sequence[Place], tag: str) -> str:
    """The place of an order in the queue: its letter, the tag of a place that is not in the list, or
    NOT_CHOSEN."""
    place = _find(places, tag)
    return NOT_CHOSEN if not tag else place.letter if place else _short(tag)


def place_refused(places: Sequence[Place], tag: str) -> str:
    """Why an order cannot go to ``tag``, or "". A place that is not built is not refused: the order waits
    in the queue."""
    if not places:
        return "The list of places cannot be read, so no place can be chosen."
    if not _on(places, UNLOAD):
        return "No unloading place is switched on."
    if not tag:
        return CHOOSE_FIRST
    place = _find(places, tag)
    if place is None:
        return f"There is no place {_short(tag)}."
    if place.kind != UNLOAD:
        return f"{place.letter} is a loading place: an order cannot go there."
    if not place.on:
        return f"{place.letter} is switched off. Choose another place."
    return ""


def order_text(places: Sequence[Place], tag: str) -> str:
    """What the answer to a new order says about its place: " To ELEV-UNLOAD-01 (B): not built yet." """
    if not tag:
        return " No place chosen."
    place = _find(places, tag)
    if place is None:
        return f" To {_short(tag)}: place not known."
    return f" To {place.tag} ({place.letter})" + ("." if place.exists else f": {NOT_BUILT}.")


# --------------------------------------------------------------------------------------------
# Switches


def _text(order: object, name: str) -> str:
    """A text field of an order; "" when it is missing (an old order) or not text."""
    value = getattr(order, name, "")
    return value if isinstance(value, str) else ""


def _go_there(ids: Sequence[int]) -> str:
    """"Order 12 goes there." or "Orders 12, 13 and 14 go there."; at most three numbers."""
    if len(ids) == 1:
        return f"Order {ids[0]} goes there."
    shown = [str(i) for i in ids[:3]]
    if len(ids) > 3:
        return f"Orders {', '.join(shown)} and {len(ids) - 3} more go there."
    return f"Orders {', '.join(shown[:-1])} and {shown[-1]} go there."


def switch_refused(places: Sequence[Place], state: Optional[bo.QueueState], tag: str, on: bool) -> str:
    """Why the place cannot be switched, or "". ``state``: the queue as read now, None if it cannot be read
    (then nothing is switched: an open order may go there)."""
    if state is None:
        return "The order queue cannot be read, so no place can be switched."
    place = _find(places, tag)
    if place is None:
        return f"There is no place {_short(tag)}."
    if place.on == on:
        return f"{place.letter} is already {'on' if on else 'off'}."
    if on:
        return ""
    if len(_on(places, place.kind)) == 1:
        return f"{place.letter} is the last {KIND_TEXT[place.kind]} place that is on. It stays on."
    going = [o.id for o in state.open_orders() if _text(o, "place") == tag]
    if going:
        return f"{place.letter} stays on. {_go_there(going)}"
    active = state.active()
    if place.kind == LOAD and active is not None:
        return f"{place.letter} stays on. Order {active.id} is with a train."
    return ""


def admin_refused(admin: Callable[[], bool], may_output: Callable[[str], str], what: str) -> str:
    """The ``refused`` of ``switch`` in KITT LINK: a remote session is view only (D-497), and switching needs
    admin mode. Both are asked every time."""
    return may_output(what) or ("" if admin() else ADMIN_OFF)


def switch(data_dir: Optional[pathlib.Path], places: Sequence[Place], state: Optional[bo.QueueState], tag: str,
           on: bool, by: str, refused: Callable[[str], str], log: Callable[..., None]) -> Tuple[bool, str]:
    """Switch one place on or off: (done, what to say). ``refused``: see ``admin_refused``. ``log``: the
    admin session's ``audit``, called with ``strict=True`` before the change (logged or not done). The
    switches are read again here, so a change made in another window is kept and counts for the refusals;
    pass a ``state`` that was loaded just now."""
    if data_dir is None:
        return False, DEMO_NOT_RECORDED
    switches, problem = _read_switches(data_dir)
    if problem:
        return False, f"{problem}. Nothing was changed: repair or remove {SWITCHES_FILE} first."
    now = _switched(places, switches)
    text = switch_refused(now, state, tag, on)
    if text:
        return False, text
    place = _find(now, tag)
    before, after = ("off", "on") if on else ("on", "off")
    text = refused(f"switch place {place.letter} {after}")
    if text:
        return False, text
    try:
        log(AUDIT_EVENT, strict=True, by=by, place=tag, before=before, after=after)
    except OSError as exc:
        return False, f"Cannot write the admin audit log ({exc}), so nothing was changed."
    data = {"version": VERSION, "on": dict(sorted({**switches, tag: on}.items()))}
    try:
        ku.atomic_write_text(pathlib.Path(data_dir) / SWITCHES_FILE, json.dumps(data, indent=2) + "\n")
    except OSError as exc:
        try:
            log(f"{AUDIT_EVENT}: not done", by=by, place=tag, reason=str(exc))
        except OSError:
            pass
        return False, f"Not switched: {SWITCHES_FILE} cannot be written ({exc})."
    said = f"{place.letter} ({place.name}) is switched {after}."
    return True, said + (f" It is {NOT_BUILT}: orders to it wait." if on and not place.exists
                         and place.kind == UNLOAD else "")


# --------------------------------------------------------------------------------------------
# Clocks


@dataclass(frozen=True)
class Clock:
    """The time of one order. ``layout``: the large text, m:ss (LAYOUT_LABEL beside it), NOT_STARTED or
    TIME_UNKNOWN. ``scale``: the small text under it."""
    order_id: int
    who: str
    layout: str
    scale: str
    note: str
    running: bool
    can_cancel: bool


def _number(value: object) -> Optional[float]:
    """A finite number, or None for anything else."""
    try:
        return float(value) if type(value) in (int, float) and math.isfinite(value) else None
    except OverflowError:                         # a whole number too large for a float
        return None


def scale_text(seconds: float) -> str:
    """The time at 1:87, the seconds x 87: 130 -> "3 h 08 min"."""
    value = _number(seconds)
    if value is None or value < 0:
        return "not known"
    minutes = int(value * SCALE // 60)
    return f"{minutes // 60} h {minutes % 60:02d} min" if minutes >= 60 else f"{minutes} min"


def distance_text(metres: Optional[float]) -> str:
    """A distance on the layout. None: nothing measures it yet."""
    if metres is None:
        return NOT_MEASURED
    value = _number(metres)
    return "not known" if value is None or value < 0 else f"{value:.1f} m"


def _elapsed(order: bo.QueuedOrder, now: float, boot: Optional[str]) -> Optional[float]:
    """Seconds since the order first started, or how long a finished one took; None when not known."""
    if not order.open:
        ran = _number(getattr(order, "ran_s", None))
        return ran if ran is not None and ran >= 0 else None
    start, here = _number(getattr(order, "started_mono", None)), _number(now)
    if start is None or here is None or not boot or _text(order, "started_boot") != boot:
        return None
    return max(0.0, here - start) if start - here <= AHEAD_S else None


def _loaded(order: bo.QueuedOrder) -> str:
    """Why the clock's Cancel is not offered: a can may be on the way. "" when none can be."""
    if (order.delivered == 0 and order.dispensing == 0
            and order.state not in (bo.DISPENSING, bo.CANCEL_PENDING, bo.RELEASED)):
        return ""
    return MAY_BE_LOADED if order.state == bo.RELEASED and order.delivered == 0 else LOADED


def cancel_refused(state: Optional[bo.QueueState], order_id: int) -> str:
    """Why the Cancel beside a clock may not cancel the order, or "". Asked again after the question: the
    order may have been loaded or finished while it was open. ``state``: the queue as read just now."""
    if state is None:
        return "The order queue cannot be read, so nothing was cancelled."
    order = state.orders.get(order_id)
    if order is None or not order.open:
        return f"Order {order_id} is no longer open."
    loaded = _loaded(order)
    return f"Order {order_id} was not cancelled. {loaded}" if loaded else ""


def no_clocks(known: bool) -> Tuple[str, str]:
    """(text, colour role) while there is no clock to show. ``known``: the queue could be read."""
    return ("No open orders.", "dim") if known else ("Orders not known: the queue cannot be read.", "warn")


def clock_label(clock: Clock) -> Tuple[str, str]:
    """(what stands beside the large time, the colour role of that time)."""
    if clock.layout == NOT_STARTED:
        return "not started", "dim"
    if clock.layout == TIME_UNKNOWN:
        return "", "warn"
    return LAYOUT_LABEL, "info" if clock.running else "dim"


def clock(order: bo.QueuedOrder, now: float, boot: Optional[str], places: Sequence[Place] = ()) -> Clock:
    """The clock of one order. ``now`` is time.monotonic() and ``boot`` kt.boot_id(). ``places`` gives the
    letter of its place."""
    waiting = order.state == bo.QUEUED
    seconds = None if waiting else _elapsed(order, now, boot)
    distance = f"distance {distance_text(None)}"
    if seconds is None:
        layout = NOT_STARTED if waiting else TIME_UNKNOWN
        scale = distance
    else:
        layout = f"{int(seconds) // 60}:{int(seconds) % 60:02d}"
        scale = f"1:{SCALE}: {scale_text(seconds)} · {distance}"
    tag = _text(order, "place")
    place = _find(places, tag)
    notes = [NOT_CHOSEN if not tag else f"to {place.letter} ({tag})" if place else f"to {_short(tag)}"]
    loaded = _loaded(order)
    if order.open and loaded:
        notes.append(loaded)
    who = bo.for_whom(_short(order.name), _text(order, "category"))
    return Clock(order.id, who, layout, scale, " · ".join(notes), order.open and seconds is not None,
                 order.open and not loaded)


def clocks(state: Optional[bo.QueueState], now: float, boot: Optional[str],
           places: Sequence[Place] = ()) -> List[Clock]:
    """The clocks of the open orders, in the order they will be served. None (the queue cannot be read): none."""
    return [] if state is None else [clock(o, now, boot, places) for o in bo.service_order(state)]


def demo_clocks(places: Sequence[Place] = ()) -> List[Clock]:
    """Made-up clocks for --demo-panels: one running, one loaded, one waiting. They cannot be cancelled."""
    def order(ident: int, name: str, qty: int, **values) -> bo.QueuedOrder:
        made = bo.QueuedOrder(ident, name, qty, ident)
        for key, value in values.items():
            setattr(made, key, value)
        return made

    now, boot, tag = 1000.0, "demo", "ELEV-UNLOAD-01"
    orders = [order(1, "Pat Example", 1, place=tag, state=bo.IN_PROGRESS, started_mono=now - 130, started_boot=boot),
              order(2, "Sam Sample", 2, place=tag, state=bo.IN_PROGRESS, delivered=1, started_mono=now - 415,
                    started_boot=boot),
              order(3, "Alex Moss", 1, place=tag)]
    return [dataclasses.replace(made, who=DEMO_HEADING + made.who, can_cancel=False)
            for made in (clock(o, now, boot, places) for o in orders)]
