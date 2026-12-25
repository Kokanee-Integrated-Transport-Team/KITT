"""KITT LINK's alarms: everything that is wrong, or was wrong, in one list (docs/kitt-link-alarms.md).

VIEW ONLY. This module turns what KITT LINK already holds (the MonitorState, the occupancy report, the
firmware check, the Pi's temperature, the lap and drive logs) into alarms. It opens no device and sends
nothing. Acknowledging an alarm writes one line to the alarm log and changes nothing on the layout.

KITT LINK is NOT A SAFETY DEVICE: "no alarms seen" never means that the layout is safe.

Two kinds of source:

- ``conditions()``: states that are TRUE, FALSE or UNKNOWN now (a Mega that is silent, a HALT). UNKNOWN
  never raises an alarm and never clears one: an active alarm becomes ``unsure`` ("ACTIVE, not known now").
- ``EventReader`` and ``log_happenings()``: things that happened once (a refused command, a stop that was not
  confirmed). They stay listed until somebody acknowledges them.

``AlarmBook`` keeps one row per key. An alarm raised again is the same row with a higher count and without
its acknowledgement.

The alarm log, ``services/data/alarms.jsonl`` (on the Pi only, not in git), has one JSON object per line and
only this module writes it:

    {"v":1,"at":"2026-12-25T05:48:12Z","ev":"raised|cleared|happened|ack","key":"track-overload:A",
     "ident":"","sev":"critical","text":"...","source":"...","raw":["..."],"by":"","note":""}

- When KITT LINK starts, the list is rebuilt from the log. Active alarms come back ``unsure`` until a live
  report says otherwise. Lines older than KEEP_DAYS are removed then, except those of alarms still listed.
- A line that cannot be written is kept in memory and tried again, and the ``alarm-log`` alarm says so.
- The wall clock is for display, the log and the 90 days only; every duration is monotonic (D-358).

Python 3.11 compatible. Standard library only. No GTK.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import pathlib
import re
import time
from dataclasses import dataclass, replace
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Tuple

from services.pi_services import kitt_users as ku
from services.pi_services import link_firmware as lfw
from services.pi_services import link_occupancy as lo
from services.pi_services import link_schedule as lsc
from services.pi_services import occupancy as oc
from services.utils import kitt_time as kt

CRITICAL, WARNING, INFO = "critical", "warning", "info"
ACTIVE, CLEARED, HAPPENED = "active", "cleared", "happened"
TRUE, FALSE, UNKNOWN = "true", "false", "unknown"
LOG_FILE, KEEP_DAYS, GRACE_S = "alarms.jsonl", 90, 10.0

LOG_VERSION = 1
DRIVE_LOG = "supervised_drives.log"      # supervised_drive.DEFAULT_LOG's name (the viewer never imports the drive)
REPEAT_LOG_S = 60.0                      # a repeated happening is logged at most this often
ASKED_S = 5.0                            # a banner or READY this soon after an open or a question is an answer
AHEAD_S = 1.0                            # a monotonic stamp more than this ahead of now is not believed
MAX_TEXT, MAX_NOTE, MAX_NAME, MAX_RAW = 400, 200, 80, 8
MAX_IDENTS = 5000                        # idents remembered per kind of live line
MAX_WAITING = 5000                       # log lines kept in memory while the log cannot be written
DAY_S = 86400.0

# Colour roles, drawn by the window: alert, bad, warn, good, info, dim.
DEMO_PREFIX = "DEMO DATA, NOT REAL · "
SOURCE_NOT_BUILT = ("Source not built: IR foul checks, turnout refusals, lifts, fridge, huts.", "dim")
CSB1, MEGA, OCCUPANCY, PI, LINK = ("EX-CSB1 (command station)", "Arduino Mega", "occupancy engine",
                                   "Raspberry Pi", "KITT LINK")
FIRMWARE, LAP, DRIVE = "firmware check", "supervised lap log", "supervised drive log"

ACK_DONE = "Acknowledged. Nothing on the layout was reset."
ACK_NO_LOG = "Not acknowledged: the alarm log cannot be written."
ACK_DEMO = "Demo or replay: nothing was recorded."
ACK_NOTHING = "Not acknowledged: no alarm in the list is waiting for it."


@dataclass(frozen=True)
class Kind:
    severity: str
    title: str
    todo: str       # what to do, one or two short sentences
    clears: str     # what clears it
    doc: str        # where the advice comes from


_ACK = "acknowledge"
_ALARMS_DOC = "docs/kitt-link-alarms.md, 3.1"

# By the part of the key before ":". Severities as proposed in docs/kitt-link-alarms.md 3.1.
KINDS: Dict[str, Kind] = {
    "track-overload": Kind(CRITICAL, "Track overload (short)",
                           "Cut track power by hand if it is not already off. Look for a derailment, metal on the "
                           "rails, or a turnout set so that a bypass shorts.",
                           "the CSB1 reports the track NORMAL, or a power change or restart that ends it",
                           "docs/lap-test.md, Supervised live lap"),
    "csb1-blind": Kind(WARNING, "Command station link not visible",
                       "See the reason on the Monitor tab. KITT LINK cannot see track power or the trains.",
                       "the link is visible again", "docs/link-monitor.md, What it cannot show"),
    "mega-silent": Kind(WARNING, "Mega link silent or down",
                        "Check that mega_feed is running, then the Mega's USB cable. Sensor readings are old.",
                        "a new line from the Mega", "docs/link-monitor.md, Starting mega_feed automatically"),
    "mega-gave-up": Kind(CRITICAL, "Mega not running: mega_feed gave up",
                         "The sensors and the track-power lamp are not working. With no lap running, press the "
                         "Mega's RESET button or replug its USB cable.",
                         "a new line from the Mega", _ALARMS_DOC),
    "firmware": Kind(WARNING, "Firmware not as expected",
                     "Readings may be wrong. See the Sensors tab, Board links.",
                     "the board reports the expected firmware", "docs/link-monitor.md, Firmware check"),
    "occupancy-halt": Kind(CRITICAL, "Occupancy HALT",
                           "Check the track by eye and find every train. KITT LINK has stopped nothing itself.",
                           "Acknowledge halt in admin mode, on the red banner (not the Acknowledge button here)",
                           "docs/link-monitor.md, Occupancy and the HALT banner"),
    "occupancy-unknown": Kind(WARNING, "Occupancy unknown",
                              "Nothing automatic may use these blocks. Check them by eye.",
                              "the occupancy engine knows every block again",
                              "docs/link-monitor.md, Occupancy and the HALT banner"),
    "occupancy-other": Kind(WARNING, "Occupancy engine warning",
                            "Check by eye, place the trains, and commission the detectors.",
                            "the occupancy engine no longer reports it", "docs/commissioning.md"),
    "pi-hot": Kind(WARNING, "Pi too hot", "Check the Pi's fan and airflow.",
                   "the temperature falls below the red LEDs", "docs/pi-temp-bar.md"),
    "pi-critical": Kind(CRITICAL, "Pi far too hot",
                        "Check the Pi's fan and airflow now. A hot Pi slows down and may stop.",
                        "the temperature falls below the blinking level", "docs/pi-temp-bar.md"),
    "pi-temp-unknown": Kind(WARNING, "Pi temperature not known",
                            "The temperature cannot be read or its settings file is damaged. Check the fan.",
                            "the temperature can be read again", "docs/pi-temp-bar.md"),
    "link-log": Kind(WARNING, "KITT LINK cannot save or follow everything",
                     "Read the reason. If a file cannot be written, the Pi's disk may be full.",
                     "the next good write or update", _ALARMS_DOC),
    "alarm-log": Kind(WARNING, "Alarm log not written",
                      "The Pi's disk may be full. The list works from memory until KITT LINK closes.",
                      "a write to the alarm log succeeds", "docs/kitt-link-alarms.md, 5"),
    "stop": Kind(CRITICAL, "Layout stopped",
                 "Find out why before anything is reset. Reset only at the machine.",
                 "the stop is no longer reported", _ALARMS_DOC),
    "csb1-refused": Kind(WARNING, "Command refused by the CSB1",
                         "See which command in the CSB1 pane: a program sent something the CSB1 refused.",
                         _ACK, _ALARMS_DOC),
    "csb1-restart": Kind(CRITICAL, "Command station restarted",
                         "Check the train and track power. The CSB1 does not remember speed or power.",
                         _ACK, _ALARMS_DOC),
    "mega-restart": Kind(INFO, "Mega reported READY", "Nothing, unless it keeps happening: then check its cable.",
                         _ACK, _ALARMS_DOC),
    "mega-reset": Kind(INFO, "Mega reset by mega_feed", "Nothing, unless it keeps happening: then check its cable.",
                       _ACK, _ALARMS_DOC),
    "lamp-watchdog": Kind(WARNING, "Track-power lamp got no letters",
                          "mega_feed stopped sending lamp letters. Check that it is running.",
                          _ACK, _ALARMS_DOC),
    "mega-byte": Kind(INFO, "The Mega did not understand a byte",
                      "Usually harmless. Many in a row: check the cable.", _ACK, _ALARMS_DOC),
    "rfid-error": Kind(INFO, "RFID reader error",
                       "Usually harmless. Many in a row: check the reader's cable.", _ACK, _ALARMS_DOC),
    "lines-lost": Kind(WARNING, "Lines missed by the alarm list",
                       "More lines came than KITT LINK keeps, so an alarm may be missing. Check the layout by eye.",
                       _ACK, "docs/link-monitor.md, What it cannot show"),
    "stop-not-confirmed": Kind(CRITICAL, "Stop not confirmed",
                               "Pull track power by hand and check the train.", _ACK,
                               "docs/supervised-drive.md, Automatic stops"),
    "guardian": Kind(CRITICAL, "The drive guardian took over",
                     "Pull track power by hand and check the train.", _ACK,
                     "docs/supervised-drive.md, The drive guardian"),
}
_OTHER = Kind(WARNING, "Unknown kind of alarm", "This version of KITT LINK does not know it. Check the layout by eye.",
              "not known", _ALARMS_DOC)

SEVERITIES = (CRITICAL, WARNING, INFO)
_STATE_ORDER = {ACTIVE: 0, HAPPENED: 1, CLEARED: 2}
# Read again from their own log at every start, so every one of their idents must be in the alarm log.
_REREAD = frozenset({"stop-not-confirmed", "guardian"})
_EVENTS = {"raised", "cleared", "happened", "ack"}
_GAVE_UP = "did not keep running"        # in mega_feed's link-down note after its last reset
_NOT_CONFIRMED = re.compile(r"\bstop not confirmed\b", re.I)
_READY = re.compile(r"READY(?: |$)")     # as link_sensors: a READY may be glued to a half line
_DRIVE_RE = re.compile(r"^(\S+) mode=(live|guardian) .*?\bloco=(\S+) .*?\bresult=(.*?)"
                       r"(?: power_off_confirmed=(\S+).*)?$")
_LAP_RE = re.compile(r"^(\S+) layout=.*?\bresult=(.*?) csb1_restart_on_open=")


def kind_of(key: str) -> Kind:
    return KINDS.get(str(key).split(":", 1)[0], _OTHER)


@dataclass(frozen=True)
class Condition:
    key: str
    state: str                       # TRUE, FALSE or UNKNOWN
    text: str = ""
    source: str = ""
    raw: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Happening:
    key: str
    ident: str                       # the line's time plus its text: one ident is raised once
    text: str
    source: str
    at: Optional[float]              # wall clock, for display; None when not known
    raw: Tuple[str, ...] = ()


@dataclass
class Seen:
    """What KITT LINK holds at one moment. ``report`` and ``occ_error``: the occupancy Tracker's; ``occ_problem``:
    why there is no Tracker. ``temp``: from ``temp_state``. ``lap_running``: None when not known."""
    state: object
    report: Optional[oc.Report] = None
    occ_problem: str = ""
    occ_error: str = ""
    temp: str = ""
    lap_running: Optional[bool] = None


@dataclass
class Alarm:
    key: str
    severity: str
    state: str                       # ACTIVE, CLEARED or HAPPENED
    text: str
    source: str
    first_at: Optional[float]        # wall clock, for display
    last_at: Optional[float]
    count: int = 1
    raw: Tuple[str, ...] = ()
    unsure: bool = False             # active, but its source does not say so now
    ack_by: str = ""
    ack_note: str = ""
    ack_at: Optional[float] = None

    @property
    def acked(self) -> bool:
        return bool(self.ack_by)

    @property
    def listed(self) -> bool:
        return self.state == ACTIVE or not self.acked


# -- conditions ----------------------------------------------------------------------------------

def temp_state(level, config) -> str:
    """"ok", "hot" (a red LED is lit) or "critical" (the top LED blinks) from a pi_temp_bar Level and its
    BarConfig; "" when either is not known."""
    if level is None or config is None:
        return ""
    if level.blink:
        return "critical"
    if level.lit > len(config.colours) or level.lit < 0:
        return ""
    return "hot" if "red" in config.colours[:level.lit] else "ok"


def _duration(seconds: float) -> str:
    if seconds < 120:
        return f"{seconds:.0f} s"
    return f"{seconds / 60:.0f} min" if seconds < 7200 else f"{seconds / 3600:.0f} h"


def _tracks(seen: Seen, now: float) -> List[Condition]:
    out = []
    for key, reading in sorted(seen.state.sensors.readings.items()):
        if not key.startswith("alert:"):
            continue
        track = key[len("alert:"):]
        state = UNKNOWN if reading.mono is None else FALSE if reading.value == "NORMAL" else TRUE
        out.append(Condition(f"track-overload:{track}", state, f"Track {track}: {reading.value}", CSB1,
                             (reading.raw,) if reading.raw else ()))
    return out


def _csb1_blind(seen: Seen, now: float) -> List[Condition]:
    why = seen.state.blind_reason("csb1")
    return [Condition("csb1-blind", TRUE if why else FALSE, f"The CSB1 link is not visible: {why}", LINK)]


def _mega_silent(seen: Seen, now: float) -> List[Condition]:
    firmware = seen.state.firmware
    heard = firmware.mega_rx_mono
    why = ""
    if firmware.mega_down:
        why = "The Mega link is down or closed"
    elif heard is None or not math.isfinite(heard):
        why = "No line from the Mega since KITT LINK started"
    elif now - heard > lfw.MEGA_SILENT_S:
        why = f"No line from the Mega for {_duration(now - heard)}"
    elif now - heard < -AHEAD_S:
        why = "The Mega's newest line is dated ahead, so its age is not known"
    return [Condition("mega-silent", TRUE if why else FALSE, why, MEGA)]


def _mega_gave_up(seen: Seen, now: float) -> List[Condition]:
    state, note = UNKNOWN, ""
    for event in seen.state.panes["rfid"]:
        if event.history:
            continue
        if event.dir == "rx":
            state = FALSE
        elif event.dir == "linkdown":
            state, note = (TRUE, event.note) if _GAVE_UP in event.note else (UNKNOWN, "")
    return [Condition("mega-gave-up", state, note, MEGA, (note,) if state == TRUE else ())]


def _firmware(seen: Seen, now: float) -> List[Condition]:
    out = []
    for check in seen.state.firmware.checks(now):
        if check.ts is not None and check.mono is None:
            state = UNKNOWN                                  # reloaded from the log: history only
        else:
            state = TRUE if check.attention else FALSE if check.status == lfw.MATCH else UNKNOWN
        out.append(Condition(check.key, state, check.text, FIRMWARE, (check.seen,) if check.seen else ()))
    return out


def _occupancy(seen: Seen, now: float) -> List[Condition]:
    report = seen.report
    # The engine keeps its last report after an error, so what is missing from it then proves nothing.
    gone = UNKNOWN if report is None or seen.occ_error else FALSE
    halt = report.halt if report is not None else None
    unknown = report.unknown_blocks() if report is not None else []
    other = lo.other_warnings(report) + ([seen.occ_problem] if seen.occ_problem else [])
    return [Condition("occupancy-halt", TRUE if halt is not None else gone,
                      " ".join(halt.reasons) if halt is not None else "", OCCUPANCY,
                      tuple(halt.reasons) if halt is not None else ()),
            Condition("occupancy-unknown", TRUE if unknown else gone, oc.unknown_line(report) if unknown else "",
                      OCCUPANCY),
            Condition("occupancy-other", TRUE if other else gone, "; ".join(other), OCCUPANCY, tuple(other))]


def _temperature(seen: Seen, now: float) -> List[Condition]:
    known = seen.temp in ("ok", "hot", "critical")
    hot = UNKNOWN if not known else FALSE if seen.temp == "ok" else TRUE         # critical is hot too
    critical = UNKNOWN if not known else TRUE if seen.temp == "critical" else FALSE
    return [Condition("pi-hot", hot, "The temperature bar is in the red", PI),
            Condition("pi-critical", critical, "The temperature bar's top LED blinks", PI),
            Condition("pi-temp-unknown", FALSE if known else TRUE, "The Pi's temperature cannot be read", PI)]


def _link_log(seen: Seen, now: float) -> List[Condition]:
    problems = tuple(p for p in (seen.state.log_error, seen.occ_error) if p)
    return [Condition("link-log", TRUE if problems else FALSE, "; ".join(problems), LINK)]


# (what works it out, whether it waits GRACE_S after KITT LINK starts)
_SOURCES = ((_tracks, False), (_csb1_blind, True), (_mega_silent, True), (_mega_gave_up, False), (_firmware, False),
            (_occupancy, False), (_temperature, True), (_link_log, False))


def conditions(seen: Seen, now: float, started: float) -> List[Condition]:
    """Every condition KITT LINK can judge now. ``now`` and ``started`` (when KITT LINK started) are
    time.monotonic(). A source that cannot be read gives no condition: its active alarms become unsure."""
    waiting = now < started + GRACE_S
    out: List[Condition] = []
    for source, graced in _SOURCES:
        try:
            found = source(seen, now)
        except (AttributeError, KeyError, IndexError, TypeError, ValueError):
            continue
        out += [replace(c, state=UNKNOWN) for c in found] if graced and waiting else found
    if waiting:
        # At a start the CSB1 link is not seen yet, and the occupancy engine warns about that too.
        out = [replace(c, state=UNKNOWN) if c.key == "occupancy-other" and c.state == TRUE
               and all(w.startswith("CSB1 link not visible") for w in c.raw) else c for c in out]
    return out


# -- happenings ----------------------------------------------------------------------------------

def _iso(ts: Optional[float]) -> str:
    try:
        return kt.iso_utc(dt.datetime.fromtimestamp(ts, kt.UTC))
    except (TypeError, ValueError, OverflowError, OSError):
        return ""


def _epoch(text: object, naive: dt.timezone = kt.UTC) -> Optional[float]:
    try:
        return kt.parse_iso_utc(text, naive=naive).timestamp()
    except (TypeError, ValueError, OverflowError, OSError):
        return None


def _happening(key: str, at: Optional[float], text: str, source: str, raw: Sequence[str] = (),
               stamp: str = "") -> Happening:
    """``stamp``: the time as the line gives it, for a line whose time cannot be read."""
    return Happening(key, f"{_iso(at) or stamp or 'time not known'} {text}", text, source, at, tuple(raw))


class EventReader:
    """Reads each new line of KITT LINK's panes once and says what happened. Lines reloaded from the log
    when KITT LINK starts are history: they raise nothing."""

    def __init__(self) -> None:
        self.seq = 0
        self._last_tx = ""                        # the newest command sent to the CSB1
        self._csb1_asked: Optional[float] = None  # monotonic: its port was opened, or <s> was sent
        self._mega_asked: Optional[float] = None  # monotonic: mega_feed asked "?"

    def read(self, state, lap_running: Optional[bool]) -> List[Happening]:
        if state.seq < self.seq:                  # another MonitorState: start again
            self.__init__()
        events = sorted((e for pane in state.panes.values() for e in pane if e.seq > self.seq), key=lambda e: e.seq)
        lost = state.seq - self.seq - len(events)
        self.seq = state.seq
        out: List[Happening] = []
        if lost > 0:
            out.append(_happening("lines-lost", events[0].ts if events else None,
                                  f"{lost} line{'s were' if lost != 1 else ' was'} not checked for alarms", LINK))
        for event in events:
            if not event.history:
                found = self._csb1(event, lap_running) if event.link == "csb1" else self._mega(event)
                if found is not None:
                    out.append(found)
        return out

    @staticmethod
    def _just(event, asked: Optional[float]) -> bool:
        """True when ``event`` came under ASKED_S after ``asked``. False when either time is not known."""
        return event.mono is not None and asked is not None and -AHEAD_S <= event.mono - asked < ASKED_S

    def _csb1(self, event, lap_running: Optional[bool]) -> Optional[Happening]:
        line = event.line.strip()
        if event.dir == "open" or (event.dir == "tx" and line == "<s>"):
            self._csb1_asked = event.mono
        if event.dir == "tx":
            self._last_tx = line
        if event.dir != "rx":
            return None
        if line == "<X>":
            before = f". Last command seen before it: {self._last_tx}" if self._last_tx else ""
            return _happening("csb1-refused", event.ts, f"The CSB1 refused a command{before}", CSB1, (line,))
        if line.startswith("<iDCC-EX") and lap_running is not False and not self._just(event, self._csb1_asked):
            during = "while a lap ran" if lap_running else "and it is not known whether a lap ran"
            return _happening("csb1-restart", event.ts, f"The CSB1 restarted {during}", CSB1, (line,))
        return None

    def _mega(self, event) -> Optional[Happening]:
        line = event.line.strip()
        if event.dir == "tx" and line == lfw.HELLO_QUERY:
            self._mega_asked = event.mono
        if event.dir == "linkdown" and lfw.RESET_NOTE_MARK in event.note:
            return _happening("mega-reset", event.ts, event.note, MEGA, (event.note,))
        if event.dir != "rx":
            return None
        if _READY.search(line):
            asked = self._just(event, self._mega_asked)
            return _happening("mega-restart", event.ts, "The Mega said READY after mega_feed asked: it may not have "
                              "restarted" if asked else "The Mega started or restarted", MEGA, (line,))
        for start, key, text in (("WATCHDOG flash", "lamp-watchdog", "The lamp got no letter for 3 s and flashes red"),
                                 ("BAD", "mega-byte", f"The Mega did not understand a byte ({line[3:].strip()})"),
                                 ("ERR", "rfid-error", f"RFID reader error ({line[3:].strip()})")):
            if line.startswith(start):
                return _happening(key, event.ts, text, MEGA, (line,))
        return None


def _lines(path: pathlib.Path) -> List[str]:
    """The file's lines, damaged bytes marked; none when it is missing or cannot be read."""
    try:
        return pathlib.Path(path).read_text(encoding="utf-8", errors="replace").split("\n")
    except OSError:
        return []


def _lap_results(path: pathlib.Path) -> List[Tuple[Optional[float], str]]:
    """(when, result) for each supervised lap. link_schedule reads the log; a file with a damaged byte, which
    it cannot read at all, is read line by line here so that an unconfirmed stop is not lost."""
    try:
        return [(run.when.timestamp(), run.result) for run in lsc.read_supervised(path)]
    except ValueError:
        found = (_LAP_RE.match(line.strip()) for line in _lines(path))
        return [(_epoch(m.group(1), kt.VANCOUVER), m.group(2)) for m in found if m]


def log_happenings(data_dir, wall: Callable[[], float] = time.time) -> List[Happening]:
    """Stops that were not confirmed and guardian takeovers, from the lap and drive logs, oldest first.
    ``wall`` is the wall clock (time.time). The same lines come back every time: AlarmBook raises each
    once. Lines over KEEP_DAYS old are left out. No operator's name is copied."""
    if data_dir is None:
        return []
    folder = pathlib.Path(data_dir)
    out = [_happening("stop-not-confirmed", at, f"Supervised lap: {result}", LAP)
           for at, result in _lap_results(folder / lsc.SUPERVISED_LOG) if _NOT_CONFIRMED.search(result)]
    for line in _lines(folder / DRIVE_LOG):
        match = _DRIVE_RE.match(line.strip())
        if match is None:
            continue
        stamp, mode, loco, result, confirmed = match.groups()
        at = _epoch(stamp)
        if mode == "guardian":
            off = "confirmed" if confirmed == "yes" else "NOT confirmed"
            out.append(_happening("guardian", at, f"Loco {loco}: {result}. Track power off was {off}", DRIVE,
                                  stamp=stamp))
        elif _NOT_CONFIRMED.search(result):
            out.append(_happening("stop-not-confirmed", at, f"Supervised drive of loco {loco}: {result}", DRIVE,
                                  stamp=stamp))
    oldest = wall() - KEEP_DAYS * DAY_S
    return sorted((h for h in out if h.at is None or h.at >= oldest), key=lambda h: (h.at is not None, h.at or 0.0))


# -- the book ------------------------------------------------------------------------------------

def _clean(text: object, limit: int = MAX_TEXT) -> str:
    """One printable line, cut to ``limit``, that can always be written as UTF-8."""
    line = " ".join(str(text if text is not None else "").encode("utf-8", "replace").decode("utf-8").split())
    line = "".join(c if c.isprintable() else "?" for c in line)
    return line if len(line) <= limit else line[:limit - 1] + "…"


def _clean_raw(raw: object) -> Tuple[str, ...]:
    if isinstance(raw, str):
        raw = (raw,)
    return tuple(_clean(r) for r in raw)[-MAX_RAW:] if isinstance(raw, (list, tuple)) else ()


@dataclass
class _Line:
    """One line of the alarm log. ``record`` is None when this version cannot read it."""
    text: str
    record: Optional[dict]
    at: Optional[float]


def _parse(text: str) -> _Line:
    try:
        record = json.loads(text)
    except (ValueError, RecursionError):
        record = None
    if (not isinstance(record, dict) or type(record.get("v")) is not int or record["v"] != LOG_VERSION
            or record.get("ev") not in _EVENTS or not isinstance(record.get("key"), str) or not record["key"]):
        return _Line(text, None, None)
    return _Line(text, record, _epoch(record.get("at")))


class AlarmBook:
    """The alarms, one row per key, and the alarm log. ``data_dir`` None (demo, replay, snapshot): memory only.
    Never raises for a damaged or unwritable log: ``problem`` says what is wrong, "" when nothing is."""

    def __init__(self, data_dir: Optional[pathlib.Path], wall: Callable[[], float] = time.time,
                 mono: Callable[[], float] = time.monotonic) -> None:
        self._path = pathlib.Path(data_dir) / LOG_FILE if data_dir is not None else None
        self._wall, self._mono = wall, mono
        self._rows: Dict[str, Alarm] = {}
        self._order: Dict[str, int] = {}                 # key -> when it last changed, counted, not timed
        self._changes = 0
        self._known: Dict[str, Dict[str, None]] = {}     # key -> idents already raised, oldest first
        self._logged: Dict[str, float] = {}              # key -> monotonic time its last happening was logged
        self._waiting: List[dict] = []                   # log lines not written yet
        self._half_line = False                          # the log ends in the middle of a line
        self._damage = ""                                # what could not be read at the start
        self._write_error = ""
        if self._path is not None:
            self._load()

    @property
    def problem(self) -> str:
        return " ".join(p for p in (self._write_error, self._damage) if p)

    # what the window reads
    def _sorted(self) -> List[Alarm]:
        def rank(alarm: Alarm):
            return (SEVERITIES.index(alarm.severity), alarm.acked, _STATE_ORDER[alarm.state], -self._order[alarm.key])
        return [replace(a) for a in sorted(self._rows.values(), key=rank)]

    def alarms(self) -> List[Alarm]:
        """The alarms to show: active, or not acknowledged yet. The worst first."""
        return [a for a in self._sorted() if a.listed]

    def history(self) -> List[Alarm]:
        """Every alarm in the log's period, newest first."""
        return sorted(self._sorted(), key=lambda a: -self._order[a.key])

    # one change to a row; the same steps live and when the log is read again
    def _touch(self, key: str) -> None:
        self._changes += 1
        self._order[key] = self._changes

    def _raise(self, key: str, state: str, severity: str, text: str, source: str, raw: Tuple[str, ...],
               at: Optional[float]) -> None:
        row = self._rows.get(key)
        if row is None:
            self._rows[key] = Alarm(key, severity, state, text, source, at, at, 1, raw)
        else:
            row.severity, row.state, row.text, row.source, row.last_at = severity, state, text, source, at
            row.raw = (row.raw + raw)[-MAX_RAW:] if state == HAPPENED else raw
            row.count += 1
            row.unsure, row.ack_by, row.ack_note, row.ack_at = False, "", "", None
        self._touch(key)

    def _clear(self, key: str) -> None:
        self._rows[key].state, self._rows[key].unsure = CLEARED, False
        self._touch(key)

    def _ack(self, key: str, by: str, note: str, at: Optional[float]) -> None:
        row = self._rows[key]
        row.ack_by, row.ack_note, row.ack_at = by or "not known", note, at
        self._touch(key)

    def _know(self, key: str, ident: str) -> None:
        idents = self._known.setdefault(key, {})
        idents[ident] = None
        if key not in _REREAD and len(idents) > MAX_IDENTS:
            del idents[next(iter(idents))]

    # the log
    def _load(self) -> None:
        try:
            text = self._path.read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            return
        except OSError as exc:
            self._damage = f"The alarm log cannot be read ({type(exc).__name__}), so earlier alarms are not known."
            return
        self._half_line = bool(text) and not text.endswith("\n")
        lines = [_parse(line) for line in text.split("\n") if line.strip()]
        for line in lines:
            if line.record is not None:
                self._replay(line.record, line.at)
        for row in self._rows.values():
            row.unsure = row.state == ACTIVE             # until a live report says so again
        damaged = sum(line.record is None for line in lines)
        if damaged:
            self._damage = (f"{damaged} line{'s' if damaged != 1 else ''} of the alarm log cannot be read: "
                            "an alarm may be missing.")
        self._trim(lines)

    def _replay(self, record: dict, at: Optional[float]) -> None:
        key, event = _clean(record["key"]), record["ev"]
        if event == "ack":
            if key in self._rows:
                self._ack(key, _clean(record.get("by"), MAX_NAME), _clean(record.get("note"), MAX_NOTE), at)
            return
        if event == "cleared" and key in self._rows:
            self._clear(key)
            self._rows[key].last_at = at
            return
        severity = record.get("sev") if record.get("sev") in SEVERITIES else kind_of(key).severity
        state = {"raised": ACTIVE, "cleared": CLEARED, "happened": HAPPENED}[event]
        self._raise(key, state, severity, _clean(record.get("text")) or kind_of(key).title,
                    _clean(record.get("source"), MAX_NAME), _clean_raw(record.get("raw")), at)
        if event == "happened" and isinstance(record.get("ident"), str):
            self._know(key, record["ident"])

    def _trim(self, lines: List[_Line]) -> None:
        """Remove lines over KEEP_DAYS old. Kept: lines that cannot be read or have no usable time, lines dated
        ahead, all lines of a listed alarm, and the line that raised an alarm whose later lines are kept.
        Nothing is removed when even the newest line is that old: then the clock is probably wrong."""
        oldest = self._wall() - KEEP_DAYS * DAY_S
        dated = [line.at for line in lines if line.at is not None]
        if not dated or dated[-1] < oldest:
            return
        drop: Dict[str, List[int]] = {}                  # key -> old lines that no kept line needs yet
        gone = set()
        for i, line in enumerate(lines):
            if line.record is None or line.at is None:
                continue
            key = _clean(line.record["key"])
            if key in self._rows and self._rows[key].listed:
                continue
            old = drop.setdefault(key, [])
            if line.record["ev"] in ("raised", "happened"):
                gone.update(old)
                old.clear()
            if line.at < oldest:
                old.append(i)
            else:
                old.clear()                              # what led to a kept line stays with it
        for old in drop.values():
            gone.update(old)
        if not gone:
            return
        try:
            ku.atomic_write_text(self._path, "".join(line.text + "\n" for i, line in enumerate(lines) if i not in gone))
            self._half_line = False
        except (OSError, ValueError) as exc:
            self._failed(exc)

    def _record(self, event: str, key: str, at: Optional[float] = None, ident: str = "", by: str = "",
                note: str = "", raw: Optional[Tuple[str, ...]] = None) -> dict:
        row = self._rows[key]
        return {"v": LOG_VERSION, "at": _iso(self._wall() if at is None else at), "ev": event, "key": key,
                "ident": ident, "sev": row.severity, "text": row.text, "source": row.source,
                "raw": list(row.raw if raw is None else raw),
                "by": by, "note": note}

    def _failed(self, exc: Exception) -> None:
        self._write_error = f"The alarm log cannot be written ({getattr(exc, 'strerror', None) or type(exc).__name__})."

    def _write(self, records: Sequence[dict]) -> bool:
        """All of ``records`` in the log, or none of them."""
        try:
            if self._half_line:                          # do not join a new line to a damaged one
                with open(self._path, "a", encoding="utf-8") as fh:
                    fh.write("\n")
                self._half_line = False
            ku.append_jsonl_all(self._path, records)
        except (OSError, ValueError) as exc:
            self._failed(exc)
            return False
        self._write_error = ""
        return True

    def _log(self, record: dict) -> None:
        if self._path is not None:
            self._waiting.append(record)
            del self._waiting[:-MAX_WAITING]

    def _flush(self) -> None:
        """Write what waits. While that fails the ``alarm-log`` alarm is active; it clears on a good write."""
        if self._path is None:
            return
        if self._waiting and self._write(self._waiting):
            self._waiting.clear()
        row = self._rows.get("alarm-log")
        active = row is not None and row.state == ACTIVE
        if self._write_error and active:
            row.text, row.last_at, row.unsure = self._write_error, self._wall(), False
        elif self._write_error:
            self._raise("alarm-log", ACTIVE, kind_of("alarm-log").severity, self._write_error, LINK, (), self._wall())
            self._log(self._record("raised", "alarm-log"))
        elif active and self._write([self._record("cleared", "alarm-log")]):
            self._clear("alarm-log")

    # what KITT LINK found
    def update(self, conditions: Iterable[Condition], happenings: Iterable[Happening] = ()) -> None:
        """Apply what was seen now. Call it about once a second, also with nothing new."""
        now = self._wall()
        found: Dict[str, Condition] = {}
        for c in conditions:
            key = _clean(c.key)
            state = c.state if c.state in (TRUE, FALSE) else UNKNOWN
            before = found.get(key)                      # one key given twice: true wins, then unknown
            if before is None or state == TRUE or (state == UNKNOWN and before.state == FALSE):
                found[key] = replace(c, key=key, state=state)
        for key, c in found.items():
            if key == "alarm-log":                       # this book alone knows
                continue
            row = self._rows.get(key)
            active = row is not None and row.state == ACTIVE
            if c.state == TRUE:
                text, source = _clean(c.text) or kind_of(key).title, _clean(c.source, MAX_NAME)
                if active:
                    row.text, row.source, row.raw = text, source, _clean_raw(c.raw)
                    row.last_at, row.unsure = now, False
                else:
                    self._raise(key, ACTIVE, kind_of(key).severity, text, source, _clean_raw(c.raw), now)
                    self._log(self._record("raised", key))
            elif active and c.state == FALSE:
                self._clear(key)
                self._log(self._record("cleared", key))
        for key, row in self._rows.items():
            if row.state == ACTIVE and key != "alarm-log" and (key not in found or found[key].state == UNKNOWN):
                row.unsure = True
        for h in happenings:
            self._happened(h, now)
        self._flush()

    def _happened(self, h: Happening, now: float) -> None:
        key, ident = _clean(h.key), _clean(h.ident, 2 * MAX_TEXT)
        if ident in self._known.get(key, ()):
            return
        self._know(key, ident)
        row = self._rows.get(key)
        fresh = row is None or row.acked                 # its log line must follow an acknowledgement
        at, raw = now if h.at is None else h.at, _clean_raw(h.raw)
        self._raise(key, HAPPENED, kind_of(key).severity, _clean(h.text) or kind_of(key).title,
                    _clean(h.source, MAX_NAME), raw, at)
        mono, last = self._mono(), self._logged.get(key)
        if fresh or key in _REREAD or last is None or not 0 <= mono - last < REPEAT_LOG_S:
            self._logged[key] = mono
            self._log(self._record("happened", key, at, ident, raw=raw))

    def acknowledge(self, keys: Iterable[str], by: str, note: str, refused: Callable[[str], str]) -> Tuple[bool, str]:
        """Mark alarms as seen by ``by``. Logged first, or not done. It changes this list only: nothing on the
        layout is reset, and an active alarm stays active. ``refused`` is asked just before the write (the
        session's may_output: a remote session is view only) and returns why not, or ""."""
        if self._path is None:
            return False, ACK_DEMO
        wanted = {_clean(k) for k in ([keys] if isinstance(keys, str) else keys)}
        rows = [k for k, row in self._rows.items() if k in wanted and not row.acked]
        if not rows:
            return False, ACK_NOTHING
        by, note, at = _clean(by, MAX_NAME) or "not known", _clean(note, MAX_NOTE), self._wall()
        records = [self._record("ack", key, at, by=by, note=note) for key in rows]
        why = refused("acknowledge an alarm")
        if why:
            return False, why
        if not self._write(self._waiting + records):
            self._flush()
            return False, ACK_NO_LOG
        self._waiting.clear()
        for key in rows:
            self._ack(key, by, note, at)
        return True, ACK_DONE


# -- what the window shows -----------------------------------------------------------------------

def header(alarms: Iterable[Alarm], checking: bool) -> Tuple[str, str]:
    """(text, role) for the alarm count along the top. Info is not counted. Never green: KITT LINK cannot
    know that nothing is wrong. ``checking``: some sources have not reported yet."""
    counted = [a for a in alarms if a.listed and a.severity in (CRITICAL, WARNING)]
    new = [a for a in counted if not a.acked]
    if new:
        role = "alert" if any(a.severity == CRITICAL for a in new) else "warn"
        return f"⚠ {len(new)} ALARM{'S' if len(new) != 1 else ''}", role
    if counted:
        return f"{len(counted)} active, acknowledged", "warn"
    return ("alarms: checking", "dim") if checking else ("no alarms seen", "dim")


def state_text(alarm: Alarm) -> str:
    """"ACTIVE", "ACTIVE, not known now", "CLEARED" or "HAPPENED", with "· ack" once acknowledged."""
    word = "ACTIVE, not known now" if alarm.state == ACTIVE and alarm.unsure else alarm.state.upper()
    return word + (" · ack" if alarm.acked else "")


def time_text(at: Optional[float], now: Optional[dt.datetime] = None) -> str:
    """A wall-clock time as KITT shows it (kitt_time.fmt_ref), or "time not known"."""
    try:
        return kt.fmt_ref(dt.datetime.fromtimestamp(at, kt.UTC), now)
    except (TypeError, ValueError, OverflowError, OSError):
        return "time not known"


def table_time(at: Optional[float], now: Optional[dt.datetime] = None) -> str:
    """A time for the table, UTC and short: "05:48:12Z", with the date when it is not today (as the dense link
    panes show times, D-358). The details give the same time with Vancouver's."""
    try:
        when = dt.datetime.fromtimestamp(at, kt.UTC)
    except (TypeError, ValueError, OverflowError, OSError):
        return "time not known"
    today = (now or kt.utc_now()).astimezone(kt.UTC).date()
    return f"{when:%H:%M:%S}Z" if when.date() == today else f"{when:%Y-%m-%d %H:%M}Z"


def detail(alarm: Alarm, now: Optional[dt.datetime] = None) -> List[Tuple[str, str]]:
    """The selected alarm's lines, as (text, role)."""
    kind = kind_of(alarm.key)
    demo = DEMO_PREFIX if alarm.text.startswith(DEMO_PREFIX) else ""
    role = {CRITICAL: "alert", WARNING: "warn", INFO: "info"}[alarm.severity]
    lines = [(f"{demo}{kind.title} · {alarm.severity.upper()} · {state_text(alarm)}", role),
             (alarm.text, "info")]
    if alarm.state == ACTIVE and alarm.unsure:
        lines.append(("Its source does not say now whether this is still so. It counts as active.", "warn"))
    lines += [(f"What to do: {kind.todo}", "info"),
              (f"Source: {alarm.source or 'not known'} · First seen: {time_text(alarm.first_at, now)} · "
               f"Last seen: {time_text(alarm.last_at, now)} · Raised {alarm.count} "
               f"time{'s' if alarm.count != 1 else ''}", "dim")]
    if alarm.raw:
        lines.append((f"Seen: {' · '.join(alarm.raw)}", "dim"))
    if kind.clears != _ACK:
        lines.append((f"Clears on: {kind.clears}", "dim"))
    if alarm.acked:
        note = f". Note: {alarm.ack_note}" if alarm.ack_note else ""
        lines.append((f"Acknowledged by {alarm.ack_by}, {time_text(alarm.ack_at, now)}{note}", "dim"))
    else:
        lines.append(("Acknowledged: not yet", "dim"))
    lines.append((f"See {kind.doc}", "dim"))
    return lines


def shown(alarms: Sequence[Alarm], history: Sequence[Alarm], everything: bool,
          severities: Iterable[str]) -> List[Alarm]:
    """The table's rows: the listed alarms, or (``everything``) the whole history, of the chosen severities."""
    wanted = set(severities)
    return [a for a in (history if everything else alarms) if a.severity in wanted]


def cells(alarm: Alarm, now: Optional[dt.datetime] = None) -> Tuple[Tuple[str, ...], str]:
    """One table row (severity, state, alarm, source, first seen, last seen, count) and its colour role."""
    quiet = alarm.acked or alarm.severity == INFO
    role = "dim" if quiet and alarm.state != ACTIVE else "warn" if alarm.acked or alarm.severity == WARNING \
        else "bad" if alarm.severity == CRITICAL else "info"
    return (alarm.severity.upper(), state_text(alarm), alarm.text, alarm.source, table_time(alarm.first_at, now),
            table_time(alarm.last_at, now), str(alarm.count)), role


def to_acknowledge(rows: Sequence[Alarm], picked: Iterable[str]) -> List[str]:
    """The keys the Acknowledge button would mark: the picked rows, or every row shown when none is picked,
    without those already acknowledged."""
    picked = set(picked)
    return [a.key for a in rows if not a.acked and (not picked or a.key in picked)]


def demo_alarms() -> List[Alarm]:
    """Made-up alarms for a demo, each marked as such. Nothing is written."""
    start = 1798177692.0                                 # 2026-12-25 05:48:12 UTC

    def alarm(key: str, state: str, text: str, source: str, after: float, lasted: float, **more) -> Alarm:
        return Alarm(key, kind_of(key).severity, state, DEMO_PREFIX + text, source, start + after,
                     start + after + lasted, **more)
    return [alarm("track-overload:A", ACTIVE, "Track A: OVERLOAD", CSB1, 0, 1, count=2,
                  raw=("<* TRACK A ALERT OVERLOAD *>",)),
            alarm("stop-not-confirmed", HAPPENED, "Supervised lap: stop not confirmed", LAP, 40, 0),
            alarm("occupancy-unknown", ACTIVE, "Occupancy unknown in 1 block: B5", OCCUPANCY, -492, 580),
            alarm("mega-silent", ACTIVE, "No line from the Mega for 2 min", MEGA, 109, 120, unsure=True,
                  ack_by="demo user", ack_note="cable checked", ack_at=start + 150),
            alarm("csb1-blind", CLEARED, "The CSB1 link is not visible: no program has the port open", LINK, -600, 90),
            alarm("mega-reset", HAPPENED, "The Mega was silent for 3 s: reset 1 of at most 3", MEGA, -494, 0)]
