"""KITT LINK's stop panel: why the layout stopped, where, the first step, and who was called. VIEW ONLY.

It stops, resets, restarts and calls nothing. It turns two things into text:

- the listed alarms of link_alarms.py that mean a stop (``SEEN``), and
- ``services/data/stop_status.json``, which a later program writes (stop buttons, hatches, lifts and the
  operator call). NOTHING WRITES IT TODAY, so the panel says "source not built".

``stop_status.json`` (read with link_records.read_record, current for ``LIMIT_S``; replaced whole)::

    {"version": 1, "mono": 812.4, "boot": "...", "at": "...", "writer": "...", "test": false,
     "stops": [{"id": "s-1", "reason": "hand-beam", "place": "Wall lift", "since": "2026-12-25T08:00:00Z"}],
     "calls": [{"stop": "s-1", "way": "message", "to": "operator on duty", "at": "...", "result": "sent"}]}

- ``id``: letters, digits, "." "_" "-", at most 64, never used again for another stop. A stop without a usable
  id is still shown, but its reminders cannot be ended here.
- ``reason``: a key of ``REASONS``. An unknown one is shown as "Stopped, reason not known".
- ``place``: a short name of a place on the layout.
- ``way``, ``to`` and ``result``: only the values in ``WAYS``, ``PEOPLE`` and ``RESULTS``. Anything else is
  shown as "not known", so a name, an address or a link is never on the screen.
- Only a FRESH record is "now". From an old one, stops are "last known", and no stop means "not known". A stop
  that was active when the record was lost comes back from its alarm (``Condition.raw``), as last known.

``stop_ack.json`` (KITT LINK writes it, the newest ``KEEP_ACKS``)::

    {"version": 1, "acks": {"s-1": {"at": "...", "by": "...", "since": "2026-12-25T08:00:00Z",
                                    "reason": "hand-beam", "place": "Wall lift"}}}

Only the later message program may read it, to end its reminders. No control program may read it: it is not a
reset. ``since`` is the stop's own start, "" if the record gave none: if it differs from the stop now shown, the
acknowledgement is for an earlier stop and does not count. This compares two texts and needs no clock (D-358).
``reason`` and ``place`` are what the person saw: if the record now gives the same id another reason or place
(a hand beam that became a machine fault), nobody has acknowledged that, and it does not count either.

Python 3.11 compatible. Standard library only. No GTK.
"""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
import time
from dataclasses import dataclass, replace
from typing import Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from services.pi_services import kitt_users as ku
from services.pi_services import link_records as lrec
from services.utils import kitt_time as kt

STATUS_FILE = "stop_status.json"
ACK_FILE = "stop_ack.json"
LIMIT_S = 10.0                 # a record older than this is not "now"
KEEP_ACKS = 200
PLACE_MAX, BY_MAX = 40, 80

NOT_KNOWN = "not known"
WAYS = ("lamps", "sounder", "message")
PEOPLE = ("room", "lounge", "operator on duty", "second operator")
RESULTS = ("sent", "failed")

# When the operator is called (the later message program), as in the table of reasons.
NOW, TWO_MIN, MESSAGE, SCREEN = "now", "2 min", "message", "screen"
BANNER_CALLS = (NOW, TWO_MIN)  # the others are on the panel only: no banner, no alarm

ALERT, BAD, WARN, DIM = "alert", "bad", "warn", "dim"      # colour roles, see the GUI

CONDITION = "stop:"            # an alarm key for a stop of the record: "stop:<id>"
TRUE, FALSE, UNKNOWN = "true", "false", "unknown"          # link_alarms.Condition.state
ACTIVE, CLEARED = "active", "cleared"                      # link_alarms.Alarm.state

DEMO_HEAD = "DEMO DATA, NOT REAL · "
NO_SOURCE = "Stop buttons, hatches and lifts: source not built."
ACK_TEXT = "Acknowledged: reminders end. Reset only at the machine."

_ID = re.compile(r"[A-Za-z0-9._-]{1,64}")
# A place is a short name. Anything like an address, a link or a telephone number is not shown.
_PRIVATE = re.compile(r"@|://|www\.|\w\.(?:com|ca|org|net)\b|(?:\d[\s().-]*){7}", re.IGNORECASE)


@dataclass(frozen=True)
class Reason:
    title: str
    first: str                 # the first step for the person who comes
    call: str                  # NOW, TWO_MIN, MESSAGE or SCREEN


_MACHINE_FIRST = "Press the station's stop before you reach in."
OTHER = "other"
NOT_CONFIRMED = "not-confirmed"
HALT = "halt"

REASONS: Dict[str, Reason] = {
    "short": Reason("Short circuit on the track",
                    "Switch track power off by hand if it is still on. Look for a derailment or metal on the rails.",
                    NOW),
    HALT: Reason("Occupancy HALT", "Look where every train stands. KITT LINK has stopped nothing itself.", NOW),
    NOT_CONFIRMED: Reason("Stop not confirmed", "Pull track power by hand and check the train.", NOW),
    "button": Reason("Stop button pressed", "Find out why before you release it. Then reset at the place.", NOW),
    "master": Reason("Master stop pressed",
                     "Remove the cause, set all throttles to 0, then reset at the cupboard.", NOW),
    "hand-beam": Reason("Hand beam blocked", "Look at the platform, keep hands out.", TWO_MIN),
    "fault": Reason("Machine fault", _MACHINE_FIRST, NOW),
    "can-missing": Reason("Can missing", "Find the can before anything runs.", NOW),
    "path": Reason("Machine or train in the path", _MACHINE_FIRST, NOW),
    "overdue": Reason("Train overdue", "Find the train. Look for a derailment.", NOW),
    "computer": Reason("Power or computer lost", "Confirm every train position before a run.", NOW),
    "hatch-half": Reason("Hatch half open", "Keep hands clear. Look what blocks the panel.", TWO_MIN),
    "hatch-reset": Reason("Hatch: RESET needed",
                          "Look that the opening is free, then press RESET at the hatch and RESET T.", MESSAGE),
    "hatch-shut": Reason("Hatch shut", "Nothing to do. The trains wait.", SCREEN),
    "not-taken": Reason("Can not taken", "Take the can from the tray.", MESSAGE),
    "fridge-empty": Reason("Fridge empty", "Refill the fridge.", MESSAGE),
    OTHER: Reason("Stopped, reason not known", _MACHINE_FIRST, NOW),
}

# What KITT LINK sees today: the alarm key before ":" -> (reason, place).
SEEN: Dict[str, Tuple[str, str]] = {
    "track-overload": ("short", "Track"),
    "occupancy-halt": (HALT, "Layout"),
    "stop-not-confirmed": (NOT_CONFIRMED, "Train"),
    "guardian": (NOT_CONFIRMED, "Train"),
}
# While one of these is active, KITT LINK cannot tell whether a train stopped.
BLIND: Dict[str, str] = {
    "csb1-blind": "command station silent",
    "mega-silent": "sensor board silent",
}


@dataclass(frozen=True)
class Call:
    way: str
    to: str
    at: str                    # UTC ISO text, "" if not known
    result: str


@dataclass(frozen=True)
class Stop:
    id: str                    # the record's id; the alarm's key for a stop KITT LINK sees itself
    reason: str                # a key of REASONS
    place: str
    title: str
    first: str
    since: str                 # UTC ISO text, "" if not known; shown with kt.fmt_ref
    sure: bool                 # known now; False means last known
    acked: str                 # "by <who>, <time>", "" if not acknowledged
    calls: Tuple[Call, ...]
    own: bool                  # seen by KITT LINK itself, not from the record
    ended: bool = False        # its alarm has cleared, but nobody has acknowledged it


@dataclass(frozen=True)
class StopView:
    stops: Tuple[Stop, ...]    # oldest first, no known start last
    unknown: Tuple[str, ...]   # why KITT LINK cannot tell whether a train stopped (values of BLIND)
    record: lrec.Record
    running: Optional[bool]    # a lap runs; None: not known
    test: bool
    demo: bool


# -- reading the record ---------------------------------------------------------------------------


def _clean(text: object, limit: int) -> str:
    """One line of printable text (no control or direction signs), cut to ``limit``. "" for another type."""
    if not isinstance(text, str):
        return ""
    line = " ".join("".join(c if c.isprintable() else " " for c in text).split())
    return line if len(line) <= limit else line[:limit - 1].rstrip() + "…"


def _place(value: object) -> str:
    if not isinstance(value, str) or _PRIVATE.search(value):
        return "Place " + NOT_KNOWN
    return _clean(value, PLACE_MAX) or "Place " + NOT_KNOWN


def _iso(value: object) -> str:
    """The time as UTC ISO text, or "" for one without a zone or one that is no time."""
    try:
        return kt.iso_utc(kt.parse_iso_utc(value))
    except (TypeError, ValueError, OverflowError):
        return ""


def _iso_at(seconds: object) -> str:
    """Unix seconds as UTC ISO text, or ""."""
    if type(seconds) not in (int, float):
        return ""
    try:
        return kt.iso_utc(dt.datetime.fromtimestamp(seconds, kt.UTC))
    except (ValueError, OverflowError, OSError):
        return ""


def _when(iso: str, wall: Optional[dt.datetime]) -> str:
    try:
        return kt.fmt_ref(kt.parse_iso_utc(iso), wall)
    except (TypeError, ValueError, OverflowError):
        return "time " + NOT_KNOWN


def _one_of(value: object, known: Sequence[str]) -> str:
    return value if isinstance(value, str) and value in known else NOT_KNOWN


def usable_id(value: object) -> bool:
    return isinstance(value, str) and _ID.fullmatch(value) is not None


def read_status(data_dir: Optional[pathlib.Path], now: float, boot: Optional[str] = None) -> lrec.Record:
    """stop_status.json. ``now`` is time.monotonic(). No data folder (demo, replay): MISSING."""
    if data_dir is None:
        return lrec.Record(lrec.MISSING, {}, "source not built")
    return checked(lrec.read_record(pathlib.Path(data_dir) / STATUS_FILE, now, LIMIT_S, boot))


def checked(record: lrec.Record) -> lrec.Record:
    """A record without its list of stops says nothing about stops: DAMAGED, never "no stop"."""
    if record.state in (lrec.FRESH, lrec.STALE) and not isinstance(record.data.get("stops"), list):
        return lrec.Record(lrec.DAMAGED, {}, "the record has no list of stops")
    return record


def _calls(data: Mapping, stop_id: str) -> Tuple[Call, ...]:
    calls = data.get("calls")
    if not isinstance(calls, list):
        return ()
    return tuple(Call(_one_of(c.get("way"), WAYS), _one_of(c.get("to"), PEOPLE), _iso(c.get("at")),
                      _one_of(c.get("result"), RESULTS))
                 for c in calls if isinstance(c, dict) and c.get("stop") == stop_id)


def _ack_text(stop_id: str, since: str, acks: Mapping, wall: Optional[dt.datetime],
              shown: Optional[Mapping[str, str]] = None) -> str:
    """ "by <who>, <time>" if the acknowledgement is for this very stop, else "". ``shown``: the stop's reason
    and place now; an acknowledgement that names another one was for what the stop was before."""
    ack = acks.get(stop_id) if isinstance(acks, Mapping) else None
    if not isinstance(ack, Mapping):
        return ""
    if any(name in ack and ack[name] != now for name, now in (shown or {}).items()):
        return ""                      # the same id, but not what the person saw
    if "since" in ack:
        if ack["since"] != since:
            return ""                  # the id was used again: an earlier stop was acknowledged
    elif since and _iso(ack.get("at")) and _order(_iso(ack["at"])) < _order(since):
        return ""                      # written while the record could not be read, before this stop
    return f"by {_clean(ack.get('by'), BY_MAX) or NOT_KNOWN}, {_when(_iso(ack.get('at')), wall)}"


def _record_stop(entry: object, record: lrec.Record, acks: Mapping, wall: Optional[dt.datetime]) -> Stop:
    """One entry of ``stops``. Whatever is wrong with it, it is shown: a stop is never dropped."""
    entry = entry if isinstance(entry, dict) else {}
    code = entry.get("reason")
    code = code if isinstance(code, str) and code in REASONS else OTHER
    place, since = _place(entry.get("place")), _iso(entry.get("since"))
    stop_id = entry.get("id")
    if usable_id(stop_id):
        acked = _ack_text(stop_id, since, acks, wall, {"reason": code, "place": place})
        calls = _calls(record.data, stop_id)
    else:                              # "?" is in no usable id, so it can never be mistaken for one
        stop_id, acked, calls = f"?{code}?{place}", "", ()
    reason = REASONS[code]
    return Stop(stop_id, code, place, reason.title, reason.first, since, record.state == lrec.FRESH, acked, calls,
                own=False)


# -- the view -------------------------------------------------------------------------------------


def _own_stop(alarm, wall: Optional[dt.datetime], record: lrec.Record) -> Stop:
    kind, _, which = alarm.key.partition(":")
    code, place = SEEN[kind]
    reason, acked = REASONS[code], ""
    if alarm.ack_by or alarm.ack_at is not None:
        acked = f"by {_clean(alarm.ack_by, BY_MAX) or NOT_KNOWN}, {_when(_iso_at(alarm.ack_at), wall)}"
    if code == "short" and which:
        place = _place(f"{place} {which}")
    ended = alarm.state == CLEARED
    return Stop(alarm.key, code, place, reason.title, reason.first, _iso_at(alarm.raised_at),
                not ended and not alarm.unsure, acked, _calls(record.data, alarm.key), own=True, ended=ended)


def _lost_stop(alarm, record: lrec.Record, acks: Mapping, wall: Optional[dt.datetime]) -> Stop:
    """A stop that the record no longer tells about, from what record_conditions gave its alarm."""
    stop_id, entry = alarm.key[len(CONDITION):], {}
    for raw in alarm.raw:
        try:
            found = json.loads(raw)
        except (TypeError, ValueError, RecursionError):
            continue
        if isinstance(found, dict) and found.get("id") == stop_id:
            entry = found
    stop = _record_stop({**entry, "id": stop_id}, record, acks, wall)
    return replace(stop, id=stop_id, sure=False)


def lost(view: StopView, why: str, lap_running: Optional[bool]) -> StopView:
    """``view`` when the stops could not be worked out: the same stops, none of them known now. A stop must not go
    from the screen because KITT LINK failed."""
    return replace(view, stops=tuple(replace(s, sure=False) for s in view.stops), running=lap_running, test=False,
                   record=lrec.Record(lrec.DAMAGED, {}, why))


def _order(iso: str) -> Tuple[bool, dt.datetime]:
    """Sort key: oldest first, a stop without a known start last."""
    return (False, kt.parse_iso_utc(iso)) if iso else (True, dt.datetime.max.replace(tzinfo=kt.UTC))


def view(alarms: Iterable, record: lrec.Record, lap_running: Optional[bool], acks: Mapping,
         wall: Optional[dt.datetime] = None) -> StopView:
    """What the panel shows. ``alarms``: link_alarms.Alarm (AlarmBook.alarms()). ``acks``: read_acks().
    ``wall`` is for display only (default: now)."""
    record = checked(record)
    listed = [a for a in alarms if a.listed]
    stops = [_own_stop(a, wall, record) for a in listed if a.key.partition(":")[0] in SEEN]
    told = [_record_stop(e, record, acks, wall) for e in record.data.get("stops", [])] \
        if record.state in (lrec.FRESH, lrec.STALE) else []
    ids = {s.id for s in told}
    if record.state != lrec.FRESH or not all(usable_id(s.id) for s in told):
        told += [_lost_stop(a, record, acks, wall) for a in listed
                 if a.key.startswith(CONDITION) and a.state == ACTIVE and a.key[len(CONDITION):] not in ids]
    unknown = tuple(text for kind, text in BLIND.items()
                    if any(a.key.partition(":")[0] == kind and a.state == ACTIVE for a in listed))
    return StopView(tuple(sorted(stops + told, key=lambda s: _order(s.since))), unknown, record,
                    lap_running if lap_running is None else bool(lap_running),
                    record.state == lrec.FRESH and record.data.get("test") is True, demo=False)


def _quiet(stop: Stop) -> bool:
    """On the panel only: no banner and no alarm."""
    return REASONS[stop.reason].call not in BANNER_CALLS


def _head(stop: Stop) -> str:
    """The first words. "STOPPED" only for a stop that is known now: after "not confirmed" the train may move."""
    if _quiet(stop):
        return "NOTE" if stop.sure else "LAST KNOWN"
    if stop.reason == NOT_CONFIRMED:
        return "STOP NOT CONFIRMED"
    if stop.ended:
        return "STOP SEEN EARLIER"
    return "STOPPED" if stop.sure else "LAST KNOWN STOP"


def banner(view: StopView) -> Tuple[str, str]:
    """(text, role) of the banner on every tab; ("", "") hides it. HALT has its own banner."""
    shown = [s for s in view.stops if s.reason != HALT and not _quiet(s)]
    shown.sort(key=lambda s: not s.sure)                     # known now before last known, each oldest first
    blind = " and ".join(view.unknown) if view.running else ""
    parts = []
    if blind and not (shown and shown[0].sure):
        parts.append(f"NOT KNOWN WHETHER STOPPED: {blind} during a run.")
    if shown:
        first, rest = shown[0], shown[1:]
        parts.append(f"{_head(first)}: {first.place.upper()}")
        if first.reason != NOT_CONFIRMED:                    # its title is already the first words
            parts.append(first.title)
        parts.append(f"First step: {first.first}")
        if rest:
            loud = first.reason != NOT_CONFIRMED and any(s.reason == NOT_CONFIRMED for s in rest)
            parts.append(f"and {len(rest)} more" + (", STOP NOT CONFIRMED" if loud else ""))
        if blind and first.sure:
            parts.append(f"Not known whether every train stopped: {blind}.")
    if not parts:
        return "", ""
    return (DEMO_HEAD if view.demo else "") + " · ".join(parts), ALERT if shown and shown[0].sure else WARN


def _call_line(call: Call, wall: Optional[dt.datetime]) -> Tuple[str, str]:
    way = "Call, way not known," if call.way == NOT_KNOWN else call.way.capitalize()
    to = "to: not known" if call.to == NOT_KNOWN else f"to {call.to}"
    when = _when(call.at, wall)
    if call.result == NOT_KNOWN:
        return f"{way} {to}, not known whether it was sent, {when}", WARN
    return f"{way} {to}, {call.result} {when}", BAD if call.result == "failed" else DIM


def _stop_lines(stop: Stop, view: StopView, wall: Optional[dt.datetime]) -> List[Tuple[str, str]]:
    out = [(f"{_head(stop)}: {stop.place} · {stop.title}", WARN if _quiet(stop) or not stop.sure else BAD),
           (f"First step: {stop.first}", ""),
           (f"Since {_when(stop.since, wall)}" if stop.since else "Since: not known", DIM)]
    if stop.ended:
        out.append(("The report of it has ended. That does not show that the layout is safe.", WARN))
    elif not stop.sure:
        out.append(("Not known now.", WARN))
    if stop.calls:
        out += [_call_line(call, wall) for call in stop.calls]
    elif view.record.state == lrec.MISSING:
        out.append(("Nobody was called by KITT: source not built.", DIM))
    elif view.record.state == lrec.FRESH and isinstance(view.record.data.get("calls"), list):
        out.append(("No call in the record.", DIM))
    else:
        out.append(("Calls: not known.", WARN))
    if stop.acked:
        out.append((f"{ACK_TEXT} ({stop.acked})", DIM))
    return out


def lines(view: StopView, wall: Optional[dt.datetime] = None) -> List[Tuple[str, str]]:
    """The panel, as (text, role); role "" is plain text."""
    out: List[Tuple[str, str]] = []
    if view.demo:
        out.append((DEMO_HEAD + "Stops", WARN))
    if view.test:
        out.append(("TEST: calls are held.", WARN))
    state, lost = view.record.state, any(not s.own for s in view.stops)
    if state in (lrec.STALE, lrec.DAMAGED):
        out.append((f"Stops: not known, {view.record.why}.", WARN))
    elif state == lrec.MISSING and lost:
        out.append(("Stops: not known, the record is gone.", WARN))
    blind = " and ".join(view.unknown)
    if blind and view.running:
        out.append((f"NOT KNOWN WHETHER STOPPED: {blind} during a run.", WARN))
    elif blind:
        run = "" if view.running is False else " Not known whether a run is on."
        out.append((f"Not known whether a train stopped: {blind}.{run}", WARN))
    for stop in view.stops:
        out += _stop_lines(stop, view, wall)
    if state == lrec.MISSING and not lost:
        out.append((NO_SOURCE if view.stops else f"No stop seen by KITT LINK. {NO_SOURCE}", DIM))
    elif state == lrec.FRESH and not view.stops:
        out.append(("No stop seen by KITT LINK. That does not show that the layout is safe.", DIM))
    return out


# -- alarms from the record -----------------------------------------------------------------------


def record_conditions(view: StopView, active_keys: Iterable[str]) -> List[dict]:
    """The fields of link_alarms.Condition for each stop of the record. ``active_keys``: the keys of the
    active alarms. A stop is over (FALSE) only when a FRESH record no longer has it and every entry of that
    record can be told apart; otherwise it is UNKNOWN."""
    fresh = view.record.state == lrec.FRESH
    told = [s for s in view.stops if not s.own]
    present: Dict[str, dict] = {}
    for stop in told:
        if _quiet(stop):
            continue
        raw = json.dumps({"id": stop.id, "reason": stop.reason, "place": stop.place, "since": stop.since},
                         ensure_ascii=False, sort_keys=True)
        present.setdefault(CONDITION + stop.id, {
            "key": CONDITION + stop.id, "state": TRUE if fresh and stop.sure else UNKNOWN,
            "text": f"{stop.place}: {stop.title}", "source": "stop record", "raw": (raw,)})
    gone = FALSE if fresh and all(usable_id(s.id) for s in told) else UNKNOWN
    for key in active_keys:
        if key.startswith(CONDITION) and key not in present:
            present[key] = {"key": key, "state": gone, "text": "", "source": "stop record", "raw": ()}
    return list(present.values())


# -- acknowledging --------------------------------------------------------------------------------


def _load_acks(data_dir: pathlib.Path) -> Tuple[dict, bool]:
    """(acknowledgements, may be replaced). A file of a later version is not ours to replace."""
    try:
        data = json.loads((pathlib.Path(data_dir) / ACK_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError):
        return {}, True
    if not isinstance(data, dict):
        return {}, True
    if type(data.get("version")) is not int or data["version"] != 1:
        return {}, "version" not in data
    acks = data.get("acks")
    if not isinstance(acks, dict):
        return {}, True
    return {k: v for k, v in acks.items() if usable_id(k) and isinstance(v, dict)}, True


def read_acks(data_dir: Optional[pathlib.Path]) -> dict:
    """{stop id: {"at", "by", "since"}}. Missing or damaged: none, so every stop counts as not acknowledged."""
    return {} if data_dir is None else _load_acks(data_dir)[0]


def _record_sinces(data_dir: pathlib.Path) -> Optional[Dict[str, Dict[str, str]]]:
    """{stop id: its since, reason and place} of the record as it is now, whatever its age, as the panel shows
    them; None if it cannot be read."""
    record = read_status(data_dir, 0.0)
    if record.state not in (lrec.FRESH, lrec.STALE):
        return None
    out: Dict[str, Dict[str, str]] = {}
    for entry in record.data["stops"]:
        if isinstance(entry, dict) and usable_id(entry.get("id")):
            code = entry.get("reason")
            out.setdefault(entry["id"], {"since": _iso(entry.get("since")),
                                         "reason": code if isinstance(code, str) and code in REASONS else OTHER,
                                         "place": _place(entry.get("place"))})
    return out


def acknowledge(data_dir: Optional[pathlib.Path], ids: Iterable[str], by: str, refused: Callable[[str], str],
                wall: Callable[[], float] = time.time) -> Tuple[bool, str]:
    """End the reminders for these stops of the record: (done, message). It resets nothing. ``refused`` is
    session.may_output, asked right before the write (a remote session is view only, D-497)."""
    if data_dir is None:
        return False, "Demo or replay: nothing was recorded."
    wanted = list(dict.fromkeys(ids))
    usable = [i for i in wanted if usable_id(i)]
    if not usable:
        return False, "Not acknowledged: no stop with a usable id."
    sinces = _record_sinces(data_dir)
    found = usable if sinces is None else [i for i in usable if i in sinces]
    if not found:
        return False, "Not acknowledged: the stop is no longer in the record."
    acks, replaceable = _load_acks(data_dir)
    if not replaceable:
        return False, "Not acknowledged: the acknowledgement file has an unknown format."
    entry = {"at": _iso_at(wall()), "by": _clean(by, BY_MAX) or NOT_KNOWN}
    for stop_id in found:
        acks.pop(stop_id, None)        # the newest is last: the order, not the clock, decides what is kept
        acks[stop_id] = entry if sinces is None else {**entry, **sinces[stop_id]}
    kept = dict(list(acks.items())[-max(KEEP_ACKS, len(found)):])
    why = refused("acknowledge a stop")
    if why:
        return False, why
    try:
        ku.atomic_write_text(pathlib.Path(data_dir) / ACK_FILE,
                             json.dumps({"version": 1, "acks": kept}, ensure_ascii=False, indent=1) + "\n")
    except OSError:
        return False, "Not acknowledged: the acknowledgement file cannot be written."
    if len(found) < len(wanted):
        return True, f"{ACK_TEXT} Only {len(found)} of {len(wanted)}: the others have no usable id or are gone."
    return True, ACK_TEXT


# -- demo -----------------------------------------------------------------------------------------


def demo_view() -> StopView:
    """Made-up stops for --demo-panels. Every heading says that they are not real."""
    at = "2026-12-25T08:00:00Z"
    data = {"version": 1, "test": False,
            "stops": [{"id": "demo-1", "reason": "hand-beam", "place": "Wall lift", "since": at},
                      {"id": "demo-2", "reason": "fridge-empty", "place": "Fridge", "since": "2026-12-25T08:01:00Z"}],
            "calls": [{"stop": "demo-1", "way": "lamps", "to": "room", "at": at, "result": "sent"},
                      {"stop": "demo-1", "way": "message", "to": "operator on duty", "at": at, "result": "failed"}]}
    return replace(view([], lrec.Record(lrec.FRESH, data), False, {}), demo=True)
