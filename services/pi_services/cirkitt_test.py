"""cirKITT Designer's Test panel (docs/cirkitt-designer.md 5.4): PASSIVE commissioning.

A person does each step at the layout; KITT only watches what KITT LINK already hears (LIVE's
in-memory state) or takes a reading the person types. Nothing is sent to any board, no port is
opened, no process is started and no traffic is added. cirKITT is advice only (D-229). Steps are made
from the device inventory (``inventory.toml``: items that are ``installed`` or ``tested``), the wiring
files and the layout's ``occupancy.toml``:

- a block detector: the block reads CLEAR with nothing on it; it changes to OCCUPIED after a loco or
  a resistor wheelset is put on it (and no other detector changes meanwhile); it goes back to CLEAR
  when it is lifted off (docs/commissioning.md). These need DCC on the rails;
- an RFID reader on a serial pin: a tag is read after a tagged loco passes it;
- each of the item's wires whose gauge and length are recorded: its resistance, typed from a meter,
  against gauge x length (open or far too high fails). A planned wire (a design value, not installed) gets
  the step refused: a reading cannot pass against a number nobody measured;
- otherwise a by-eye step the person answers yes or no, with a note.

Readings (review/cirkitt-status-2026-12-22.md 1.6.2; D-001: unproven is unsafe). A watch step passes
only on a report whose MONOTONIC stamp (``mono``, ``since_mono``, ``tag.mono``) is at or after both the
Start press and the base stamp (the newest power report, or a CSB1 fault ending later), with power
proven ON for every output as power_on() says (a bare ON plus every entry ON; D-440), not after now
and not after the watch window. Any later power report moves that base forward, which can only fail
or delay a step (it fails safe). A report with no monotonic stamp, or from before Start or before
this power-on, never passes, so a reading taken before Start cannot become commissioning evidence.
A detector step fails if ANY other detector changed state after Start, whatever it reads now (a
change and back within one poll, or OCCUPIED before Start and CLEAR after, both fail it). Watch
results keep the power-on they were taken under, and Mark tested and Confirm accept them only from
the power-on that is running now. Wall-clock times are for display only, in UTC
(D-358).

Stage changes follow the owner's rules: ``installed`` -> ``tested`` once every step of the item has
passed in this session, with the steps' evidence; ``tested`` -> ``confirmed`` only with the OWNER's
name and the owner's own evidence, never from readings alone. Every stage change, Save and Export
first asks ``Recorder.guard`` (KITT LINK: developer mode, D-217 and X12, then ``may_output``, so a
remote view-only session, D-497, is refused). Each stage change then writes one strict line to the
admin audit (``session.audit(..., strict=True)``, the {ts, user, event} shape, Q-036) under the
session's user; if it cannot be written, nothing changes. There is no separate audit file. Changes
are never written into the repository: they go into a test draft (copies of inventory.toml and
occupancy.toml, edited as text so every comment stays) and are exported as a patch outside every git
working tree, like the editor's. A detector confirmed working is also marked commissioned in the
draft occupancy.toml. An RFID reader is refused at confirm: readers are commissioned through
``[[rfid_readers]]``, which this panel does not write yet. A detector the panel does not model (not a
``mega:`` detectors channel, R5 open) gets a by-eye step with the power note and is refused at confirm.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import datetime
import difflib
import json
import pathlib
import re
import tomllib
from dataclasses import dataclass, field, replace
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from services.pi_services import cirkitt_edit as ed
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_wire as cw
from services.pi_services import kitt_inventory as ki
from services.pi_services import link_sensors as lsens
from services.pi_services import link_layout as lay
from services.pi_services import occupancy as occ

WATCH_TIMEOUT_S = 30.0          # a watch step fails if what it waits for has not happened by then
CONTINUITY_FACTOR = 1.5          # a measured wire may be this many times its expected resistance ...
CONTACT_OHM = 0.2                # ... plus this much for meter leads and terminals
PASS, FAIL, WAITING, NOT_RUN = "PASS", "FAIL", "WAITING", "NOT RUN"
TESTABLE = ("installed", "tested")
AUDIT_EVENT = "cirkitt_stage_change"
MARK_TESTED, CONFIRM, SAVE, EXPORT = ("Test: mark item tested", "Test: owner confirms working",
                                      "Test: save test draft", "Test: export patch")
ANSWER = "Test: record a reading or a by-eye answer"
SETTLE_S = 0.5                  # a detector report must stand this long (one poll) before it passes a step;
                                # a neighbour changing within it fails the step (other_changed); a change after
                                # the PASS is not watched (the next Start begins a new watch)
POWER_NOTE = ("Needs DCC on the rails (docs/commissioning.md): only when track power is allowed, never "
              "while the power ban stands.")
COMMAND_STATION = "command"     # the only station value allowed (D-630 as an allow-list, D-001)
DISTRICT_FILES = (ki.DEFAULT_INVENTORY.parent / "kitt-system.toml", ki.DEFAULT_INVENTORY)
DISTRICT_SCHEMA = ("a [[districts]] table in hardware/wiring/kitt-system.toml or inventory.toml with name, "
                   "station = \"command\" or \"booster\", and detectors = [\"mega:B1\", ...] (D-440 data)")


@dataclass(frozen=True)
class DistrictMap:
    """Which district lists each detector sensor (D-440 data; names as renamed under D-589 PQ-123).
    ``by_sensor``: "mega:B1" -> ((district name, station), ...). ``problem``: why the data cannot be
    trusted at all (then every detector step is refused)."""
    by_sensor: Dict[str, Tuple[Tuple[str, str], ...]] = field(default_factory=dict)
    problem: str = ""


def district_refusal(channel: str, districts: Optional[DistrictMap], duplicates: Sequence[str] = ()) -> str:
    """Why a detector's watch steps are refused (D-630), or "". An ALLOW-LIST: only a detector listed by
    exactly one district whose station is exactly "command" (the command station CSB1) is allowed. A
    booster district (D-440 A1, A2, whatever their names after D-589), PROG, a typo, an unrecorded
    district, a detector listed twice, or a sensor on two blocks (``duplicates``) is refused, naming why."""
    sensor = f"mega:{channel}"
    if channel in duplicates:
        return f"Refused (D-630): {sensor} is listed on more than one block in occupancy.toml."
    if districts is None or districts.problem:
        why = districts.problem if districts is not None else "no district data was read"
        return f"Refused (D-630): the district data cannot be used ({why})."
    found = districts.by_sensor.get(sensor, ())
    if not found:
        return (f"Refused (D-630): no district is recorded for {sensor}: the missing fact is {DISTRICT_SCHEMA}, "
                "so KITT LINK cannot tell whether its track power is seen.")
    if len(found) > 1:
        return f"Refused (D-630): {sensor} is listed by more than one district ({', '.join(n for n, _ in found)})."
    name, station = found[0]
    if station != COMMAND_STATION:
        return (f"Refused (D-630): {sensor} is on district {name}, station {station!r}; only a command station "
                "district (station = \"command\") is allowed. KITT LINK does not see a booster's power or trips "
                "(D-440, D-441, D-589).")
    return ""


class TestError(ValueError):
    """A stage change, Save or Export was refused; nothing was recorded or written."""


@dataclass(frozen=True)
class Recorder:
    """What KITT LINK's admin session lends the panel. ``guard(what)``: "" or the refusal text
    (link_admin.cirkitt_output_refused: developer mode, then may_output). ``audit``: session.audit,
    called with strict=True (raises OSError if the line cannot be written). ``user()``: the session's user."""
    guard: Callable[[str], str]
    audit: Callable[..., None]
    user: Callable[[], str]


def refused(recorder: Optional[Recorder], what: str) -> str:
    """"" if ``what`` may go ahead, else why not. No recorder (no admin session) is a refusal."""
    if recorder is None:
        return f"Refused: {what}. No KITT LINK admin session: developer mode and the audit are not available."
    return recorder.guard(what)


@dataclass(frozen=True)
class Step:
    id: str                     # "bd20_b1:occupied"
    item: str
    kind: str                   # "watch" | "typed" | "manual"
    title: str
    do: str                     # what the person does
    expect: str                 # what KITT must see (or what the reading must be)
    channel: str = ""           # watch steps: "occ:B1" or "tag"
    want: str = ""              # watch steps: "CLEAR", "OCCUPIED", "TAG"
    others: Tuple[str, ...] = ()   # other detector channels that must not change meanwhile
    expected_ohm: Optional[float] = None
    refusal: str = ""           # why the step can never pass here (D-630, or a planned wire), or ""


@dataclass
class Outcome:
    result: str                 # PASS / FAIL
    when: str                   # UTC
    evidence: str
    power_mono: Optional[float] = None   # watch steps: the power-on stamp the result was taken under


# -- steps ------------------------------------------------------------------------------------

def detector_channel(item: ki.Item) -> Optional[str]:
    """The Mega detector channel. Detectors on other boards (D-213, D-408) are not modelled yet (R5):
    they get a by-eye step only and are never commissioned from here."""
    for use in item.pins:
        if use.board == "mega" and use.firmware.startswith("detectors:"):
            return use.firmware.split(":", 1)[1]
    return None


def is_reader(item: ki.Item) -> bool:
    """A reader KITT LINK hears on a serial pin (it gets a tag step)."""
    return any(use.role == "serial-rx" for use in item.pins) and "rfid" in (item.id + item.title).lower()


def looks_like_reader(item: ki.Item) -> bool:
    """Any RFID reader, serial or not (the D-409 readers are on SPI): by pin role, kind, device or name."""
    text = " ".join((item.id, item.title, getattr(item, "kind", ""), getattr(item, "device", ""))).lower()
    return is_reader(item) or "rfid" in text or "pn532" in text


def looks_like_detector(item: ki.Item) -> bool:
    """Any block detector, modelled or not: a mega detectors channel, or the kind, device or name says so."""
    text = " ".join((item.id, item.title, getattr(item, "kind", ""), getattr(item, "device", ""))).lower()
    return detector_channel(item) is not None or "detector" in text or "bd20" in text or item.id.startswith("det_")


def steps_for(inv: ki.Inventory, wiring: Optional[cm.Wiring], detectors: Dict[str, str],
              districts: Optional[DistrictMap] = None, duplicates: Sequence[str] = ()) -> List[Step]:
    """``detectors``: Mega channel -> block name (from occupancy.toml). ``districts``: Mega channel ->
    district (D-440, from occupancy.toml); a booster or unrecorded district refuses the watch steps (D-630)."""
    out: List[Step] = []
    # every detector channel the inventory or occupancy.toml knows; watch() also checks every occ: key heard
    channels = sorted({ch for item in inv.items if (ch := detector_channel(item))} | set(detectors))
    for item in sorted(inv.items, key=lambda i: i.id):
        if item.stage not in TESTABLE:
            continue
        own: List[Step] = []
        channel = detector_channel(item)
        if channel:
            block = detectors.get(channel, f"the block on channel {channel}")
            others = tuple(f"occ:{c}" for c in channels if c != channel)
            key = f"occ:{channel}"
            refusal = district_refusal(channel, districts, duplicates)
            note = "" if refusal else f"District {districts.by_sensor[f'mega:{channel}'][0][0]} (command station CSB1)."
            own += [
                Step(f"{item.id}:clear", item.id, "watch", f"{block} reads CLEAR",
                     f"{POWER_NOTE} {note} Make sure nothing is on {block} (check by eye), then press Start.",
                     f"{key} reports CLEAR after Start, with the command station CSB1 reporting power ON, and no other detector "
                     "changes.", key, "CLEAR", others, refusal=refusal),
                Step(f"{item.id}:occupied", item.id, "watch", f"{block} reads OCCUPIED",
                     f"{POWER_NOTE} {note} Press Start, then put one loco or a resistor wheelset on {block} only.",
                     f"{key} changes to OCCUPIED with the command station CSB1 reporting power ON, and no other detector changes.",
                     key, "OCCUPIED", others, refusal=refusal),
                Step(f"{item.id}:clear-again", item.id, "watch", f"{block} back to CLEAR",
                     f"{POWER_NOTE} {note} Press Start, then lift it off {block}.",
                     f"{key} changes back to CLEAR with the command station CSB1 reporting power ON, and no other detector changes.",
                     key, "CLEAR", others, refusal=refusal),
            ]
            if refusal:                       # a refused step says only why: no instructions to follow
                own = [replace(s, do=refusal) for s in own]
        elif is_reader(item):
            own.append(Step(f"{item.id}:tag", item.id, "watch", "a tag is read",
                            f"{POWER_NOTE} Press Start, then pass a tagged loco slowly over {item.title}.",
                            "A TAG line arrives (KITT LINK cannot tell readers apart yet: one at a time).", "tag", "TAG"))
        if wiring is not None and item.place in wiring.places:
            for wire in wiring.wires:
                if item.place not in (wire.a[0], wire.b[0]):
                    continue
                if wire.status == cm.PLANNED:
                    why = (f"Refused: wire {wire.id} is planned, not installed. Fit it, then record its real gauge and "
                           "length in the wiring file with status known; its reading is judged against those.")
                    own.append(Step(f"{item.id}:wire:{wire.id}", item.id, "typed", f"wire {wire.id} continuity",
                                    why, why, refusal=why))
                elif wire.awg is not None and wire.length_m is not None:
                    ohm = cw.ohm_per_m(wire.awg) * wire.length_m
                    own.append(Step(f"{item.id}:wire:{wire.id}", item.id, "typed", f"wire {wire.id} continuity",
                                    f"Power OFF. Meter wire {wire.id} end to end ({cm.describe_pin(wiring, wire.a)} to "
                                    f"{cm.describe_pin(wiring, wire.b)}) and type the reading in ohms.",
                                    f"About {ohm:.3f} ohm ({wire.awg} AWG x {wire.length_m:g} m); open or more than "
                                    f"{ohm * CONTINUITY_FACTOR + CONTACT_OHM:.2f} ohm fails.", expected_ohm=ohm))
        if not channel and looks_like_detector(item):
            why = (f"Refused (D-630, R5): {item.title} is a detector the panel does not model (no Mega detectors "
                   "channel), so its district cannot be checked; no step can pass for it here.")
            own.append(Step(f"{item.id}:by-eye", item.id, "manual", f"{item.title} works", why, why, refusal=why))
        if not own:
            own.append(Step(f"{item.id}:by-eye", item.id, "manual", f"{item.title} works",
                            f"Check {item.title} against its wiring and that it does its job.",
                            "Answer yes or no, and say what you saw in the note."))
        out += own
    return out


# -- watching: monotonic stamps from this power-on only ---------------------------------------

def power_on(state) -> Tuple[Optional[float], str]:
    """(base stamp, "") when the command station CSB1's power is proven ON for every output, else
    (None, why). Proven means: the bare ``<p1>`` entry (all tracks) is ON and every other entry it
    reported (letters, or names such as MAIN and PROG in the power-on burst) is ON too, so a report of
    one letter or of names only never passes (D-440: which output a name means is open); no CSB1 track
    alert now; the CSB1 view live (LIVE's checks, cirkitt_live.current_status); and a monotonic stamp.
    KITT LINK does not map a block to its track yet, so any output OFF refuses: a BD20 on an unpowered
    track reads CLEAR. The base is the LATEST of the power stamp and the time any CSB1 alert:* reading
    last changed (a fault that began and ended inside the window moves the base past it), so a CLEAR
    reported during a fault never passes. Any later power line or alert moves the base forward, which
    only fails or delays a step (fails safe). The booster CSB1's districts are not seen here (D-440,
    D-441, D-589): detectors on them are refused before this is asked (district_refusal, D-630)."""
    power = state.last.power
    tracks = getattr(state.last, "power_tracks", {}) or {}
    if power is None:
        return None, "track power not seen"
    if "" in tracks and tracks[""] != "ON":
        return None, f"not every track is reported ON (all {tracks['']})"
    if tracks.get("") != "ON":
        named = ", ".join(f"{t} {v}" for t, v in tracks.items() if t) or power.value
        names = [t for t in tracks if t]
        if names and all(not (len(t) == 1 and "A" <= t <= "H") for t in names):
            return None, f"power was reported only by track name ({named}), not for every track (D-440)"
        return None, f"no ON for all tracks (a bare <p1>) since the last reset ({named})"
    if any(value != "ON" for value in tracks.values()):
        off = ", ".join(f"{t or 'all'} {v}" for t, v in tracks.items())
        return None, f"not every track is reported ON ({off})"
    before = getattr(state.last, "power_before_bare", {}) or {}
    stale = [f"{t} {v}" for t, v in before.items() if v != "ON" and tracks.get(t) != "ON"]
    if stale:        # '<p1 A> <p0 B> <p1>': B was OFF just before the bare entry and not reported ON since
        return None, f"a track was reported OFF just before the bare entry and not ON since ({', '.join(stale)})"
    alerts = state.sensors.faults("csb1")
    if alerts:
        return None, f"the CSB1 reports {alerts[0]}"
    view, reason = state.board_view("csb1", power)
    if view != "live":
        return None, f"the CSB1 view is not live ({reason or view})"
    if power.mono is None:
        return None, "the power report has no monotonic stamp"
    base = power.mono
    for key, seen in (getattr(state.sensors, "readings", None) or {}).items():
        if str(key).startswith("alert:"):
            if seen.since_mono is None:
                return None, f"when the CSB1's {key} last changed is not known (no monotonic stamp)"
            base = max(base, seen.since_mono)
    return base, ""


def _fresh(stamp: Optional[float], base: float, now: float, started: float) -> bool:
    """A monotonic stamp at or after ``base`` (Start, and this power-on), not after now, and inside the
    watch window (a late tick cannot pass a step on a report that came after the window closed)."""
    return stamp is not None and base <= stamp <= min(now, started + WATCH_TIMEOUT_S)


MEGA_RECOVERY = ("restart mega-feed after KITT LINK has started, wait for its READY and the first OCC reports, "
                 f"at least {lsens.MEGA_SILENCE_S:g} s after READY, then press Start")


def mega_gap(state, started: float, now: Optional[float] = None) -> str:
    """Why the Mega's detector reports may have a gap since Start, or "" when the view was live the whole
    window (D-001: unknown is occupied). A gap: the Mega view not live now, the Mega link (re)opened after
    Start or less than MEGA_SILENCE_S before it (R7-M1) or its open time not known, a Mega READY line
    (a restart) after Start or less than MEGA_SILENCE_S before it (F256-S1: the first report after it can
    come after Start, so a state from before Start would read as a change) or with no stamp, no stamped
    rfid line, or an rfid silence longer than MEGA_SILENCE_S ending at or after Start or still running at
    ``now`` (R7-S1: a lost or garbled READY, a hung Mega).
    Detector changes inside a gap are never received, so neither the step's own detector nor a
    neighbour can be trusted for the window."""
    reason = state.blind_reason("rfid")
    if reason:
        return f"the Mega view is not live ({reason})"
    if not state.usb_watching("rfid"):
        link = (getattr(state.last, "links", None) or {}).get("rfid")
        if link is None or link.value != "open":
            return f"the Mega link is not open in a tapped program ({MEGA_RECOVERY})"
        if link.mono is None:
            return f"when the Mega link opened is not known (no monotonic stamp; {MEGA_RECOVERY})"
        if link.mono >= started:
            return f"the Mega link opened {link.mono - started:.1f} s after Start"
        if link.mono > started - lsens.MEGA_SILENCE_S:
            return (f"the Mega link opened {started - link.mono:.1f} s before Start, less than one report "
                    f"period ({lsens.MEGA_SILENCE_S:g} s), so the detectors' state at Start is not known")
    ready = state.sensors.reading("mega:ready")
    if ready is not None:
        if ready.mono is None:
            return f"a Mega READY line has no stamp ({MEGA_RECOVERY})"
        if ready.mono >= started:
            return "the Mega restarted (READY) after Start"
        if ready.mono > started - lsens.MEGA_SILENCE_S:
            return (f"the Mega restarted (READY) {started - ready.mono:.1f} s before Start, less than one report "
                    f"period ({lsens.MEGA_SILENCE_S:g} s), so the detectors' state at Start is not known")
    heard = state.sensors.heard_mono("rfid")
    if heard is None:
        return "no stamped Mega line has been heard"
    if now is not None and now - heard > lsens.MEGA_SILENCE_S:
        return f"no Mega line for {now - heard:.1f} s (a hung or restarting Mega)"
    gap_end = state.sensors.rx_gap_end("rfid")
    if gap_end is not None and gap_end >= started:
        return (f"the Mega was silent for more than {lsens.MEGA_SILENCE_S:g} s, up to "
                f"{gap_end - started:.1f} s after Start (a hung or restarting Mega, or a lost READY)")
    return ""


def other_changed(state, step: Step, started: float, now: float) -> str:
    """Why the step fails because another detector changed state after Start, or "". Any change counts,
    whatever it reads now; a change time not known (no since_mono) or stamped after now fails too."""
    heard = {k for k in (getattr(state.sensors, "readings", None) or {}) if str(k).startswith("occ:")}
    for other in sorted(set(step.others) | heard - {step.channel}):
        seen = state.sensors.reading(other)
        if seen is None:
            continue
        if seen.since_mono is None:
            return f"{other} reads {seen.value}, and when it changed is not known (no monotonic stamp)"
        if seen.since_mono >= started or seen.since_mono > now:
            return f"{other} changed to {seen.value} {seen.since_mono - started:.1f} s after Start"
    return ""


def watch(step: Step, state, started: float, now: float) -> Tuple[str, str]:
    """(PASS / FAIL / WAITING, evidence) for a watch step. ``started`` and ``now`` are MONOTONIC (KITT
    LINK's live_source gives mono_clock()). Reads KITT LINK's in-memory state only."""
    if step.refusal:
        return FAIL, step.refusal
    if step.channel != "tag":
        # V7-N1: the Mega view is sampled on every tick, power proven or not. A gap seen while power is off
        # fails the step at once (the panel keeps a FAIL), so it is not forgotten when power returns.
        gap = mega_gap(state, started, now)
        if gap:
            return FAIL, f"{gap}: detector changes in the window may be missing, so the step cannot pass"
    base_on, why_not = power_on(state)
    base = None if base_on is None else max(started, base_on)
    if base is not None and step.channel == "tag":
        tag = state.last.tag
        if tag is not None and _fresh(tag.mono, base, now, started):
            return PASS, f"TAG {tag.value} read {tag.mono - started:.1f} s after Start ({utc_clock(tag.ts)})"
    elif base is not None:
        reading = state.sensors.reading(step.channel)
        # V7-N3: judge only what KITT LINK has read: a step passes only when rfid lines up to SETTLE_S past
        # its evidence have been ingested (a report still in the socket is not yet seen)
        heard = state.sensors.heard_mono("rfid")
        if step.channel != "tag":
            why = other_changed(state, step, started, now)
            if why:
                return FAIL, why
        if step.id.endswith(":clear") and reading is not None:
            # the block must stay empty from Start: OCCUPIED now (or unstamped), or a CLEAR that began after
            # Start with an earlier value (an OCCUPIED blip between ticks), fails the step
            previous = (getattr(state.sensors, "previous", None) or {}).get(step.channel)
            if reading.since_mono is None:
                return FAIL, f"{step.channel} reads {reading.value}, and when it changed is not known"
            if reading.value == "OCCUPIED" and reading.since_mono >= started:
                return FAIL, f"{step.channel} went OCCUPIED after Start: the block must stay empty"
            if reading.since_mono >= started and previous is not None:
                return FAIL, (f"{step.channel} was {previous.value} after Start (changed back at "
                              f"{reading.since_mono - started:.1f} s): the block must stay empty")
        if reading is not None and reading.value == step.want:
            # settle: a detector step passes only SETTLE_S after the report, so a neighbour changing within
            # SETTLE_S of it is caught by other_changed. A change after the PASS (before the next Start) is not.
            if step.want == "CLEAR" and step.id.endswith(":clear") and _fresh(reading.mono, base, now, started) \
                    and now - reading.mono >= SETTLE_S and heard is not None and heard >= base + SETTLE_S:
                return PASS, (f"{step.channel} CLEAR reported {reading.mono - started:.1f} s after Start "
                              f"({utc_clock(reading.ts)})")
            if _fresh(reading.since_mono, base, now, started) and now - reading.since_mono >= SETTLE_S \
                    and heard is not None and heard >= reading.since_mono + SETTLE_S:
                return PASS, (f"{step.channel} changed to {step.want} {reading.since_mono - started:.1f} s after "
                              f"Start ({utc_clock(reading.since)})")
    if now - started > WATCH_TIMEOUT_S:
        heard = state.sensors.reading(step.channel) if step.channel != "tag" else state.last.tag
        last = f"last report: {heard.value}" if heard is not None else "nothing reported"
        power = f"; {why_not}" if why_not else ""
        if step.channel != "tag" and heard is not None and heard.value == step.want and base is not None:
            stamp = heard.mono if step.id.endswith(":clear") else heard.since_mono
            if stamp is not None and started + WATCH_TIMEOUT_S - SETTLE_S <= stamp <= started + WATCH_TIMEOUT_S:
                return FAIL, (f"seen, not settled: {step.channel} {step.want} came "
                              f"{stamp - started:.1f} s after Start, in the window's last {SETTLE_S:g} s")
        return FAIL, f"not seen within {WATCH_TIMEOUT_S:.0f} s ({last}{power})"
    return WAITING, ""


def check_reading(step: Step, measured_ohm: Optional[float]) -> Tuple[str, str]:
    """A typed continuity reading: PASS / FAIL with the evidence. ``None`` means open."""
    if step.refusal:
        return FAIL, step.refusal
    if measured_ohm is None:
        return FAIL, "open circuit"
    limit = (step.expected_ohm or 0.0) * CONTINUITY_FACTOR + CONTACT_OHM
    verdict = PASS if 0 <= measured_ohm <= limit else FAIL
    return verdict, f"measured {measured_ohm:g} ohm, expected about {step.expected_ohm:.3f} (limit {limit:.2f})"


def utc_clock(ts: float) -> str:
    """A wall-clock stamp for display only: 'HH:MM:SS UTC' (D-358)."""
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%H:%M:%S UTC")


def utc_now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc)


def utc_text(when: Optional[datetime.datetime] = None) -> str:
    return (when or utc_now()).strftime("%Y-%m-%dT%H:%M:%SZ")


# -- the test draft: stage changes as text edits, audit, patch -------------------------------

def _block(text: str, header: str, key: str, value: str) -> Tuple[int, int]:
    """(start, end) of the ``[[header]]`` table whose ``key = "value"`` line it holds."""
    pattern = re.compile(rf'^\[\[{re.escape(header)}\]\]\s*$', re.M)
    starts = [m.start() for m in pattern.finditer(text)] + [len(text)]
    for begin, end in zip(starts, starts[1:]):
        chunk = text[begin:end]
        body = chunk.find("\n") + 1                     # after this table's own [[header]] line
        nxt = re.search(r"^\[", chunk[body:], re.M) if body else None
        if nxt:
            end = begin + body + nxt.start()
            chunk = text[begin:end]
        if re.search(rf'^{re.escape(key)}\s*=\s*"{re.escape(value)}"\s*$', chunk, re.M):
            return begin, end
    raise TestError(f"no [[{header}]] with {key} = {value!r}")


def _set_line(chunk: str, key: str, rendered: str, after: str) -> str:
    """Replace ``key = ...`` (one line) in a table's text, or add it after the ``after`` key's line."""
    line = f"{key} = {rendered}"
    pattern = re.compile(rf"^{re.escape(key)}\s*=.*$", re.M)
    if pattern.search(chunk):
        return pattern.sub(lambda _m: line, chunk, count=1)
    anchor = re.search(rf"^{re.escape(after)}\s*=.*$", chunk, re.M)
    if anchor is None:
        raise TestError(f"cannot place {key} in the table")
    return chunk[:anchor.end()] + "\n" + line + chunk[anchor.end():]


def _toml_string(text: str) -> str:
    from services.pi_services import cirkitt_toml as ct
    return ct.value(text)


def set_stage(inventory_text: str, item: str, stage: str, date: str, evidence: str) -> str:
    begin, end = _block(inventory_text, "items", "id", item)
    chunk = inventory_text[begin:end]
    chunk = _set_line(chunk, "stage", _toml_string(stage), "kind")
    chunk = _set_line(chunk, "stage_date", _toml_string(date), "stage")
    chunk = _set_line(chunk, "evidence", _toml_string(evidence), "stage_date")
    new = inventory_text[:begin] + chunk + inventory_text[end:]
    inv = ki.parse(tomllib.loads(new))                 # must still read, and say what was meant
    got = inv.item(item)
    if got is None or got.stage != stage:
        raise TestError(f"the edited inventory does not show {item} as {stage}")
    return new


def set_commissioned(occupancy_text: str, sensor: str, date: str) -> str:
    begin, end = _block(occupancy_text, "detectors", "sensor", sensor)
    chunk = occupancy_text[begin:end]
    chunk = _set_line(chunk, "commissioned", "true", "sensor")
    chunk = _set_line(chunk, "date", _toml_string(date), "commissioned")
    new = occupancy_text[:begin] + chunk + occupancy_text[end:]
    tomllib.loads(new)
    return new


@dataclass
class TestDraft:
    inventory_path: pathlib.Path
    occupancy_path: pathlib.Path
    inventory_text: str                  # the draft (starts as the repository file)
    occupancy_text: str
    inventory_base: str = ""
    occupancy_base: str = ""
    changes: List[Dict[str, str]] = field(default_factory=list)

    def inventory(self) -> ki.Inventory:
        return ki.parse(tomllib.loads(self.inventory_text))

    def change_stage(self, item: str, to: str, evidence: str, recorder: Optional[Recorder],
                     owner: str = "", step_results: Optional[Dict[str, Outcome]] = None,
                     steps: Sequence[Step] = (), sensor: str = "",
                     when: Optional[datetime.datetime] = None, power_mono: Optional[float] = None) -> Dict[str, str]:
        """installed -> tested (every step passed), or tested -> confirmed (the owner's name and evidence).
        The guard is asked first (developer mode, D-497); then the strict audit line is written; if
        either refuses, nothing changes. ``when``: the UTC time (tests). ``power_mono``: the power-on
        running now (power_on); a watch result taken under another power-on does not count."""
        why = refused(recorder, CONFIRM if to == "confirmed" else MARK_TESTED)
        if why:
            raise TestError(why)
        current = self.inventory().item(item)
        if current is None:
            raise TestError(f"{item} is not in the inventory")
        evidence = evidence.strip()
        if to == "tested":
            if current.stage != "installed":
                raise TestError(f"{item} is {current.stage}: only an installed item becomes tested")
            mine = [s for s in steps if s.item == item]
            if not mine:
                raise TestError(f"{item} has no steps")
            missing = _not_passed(mine, step_results, power_mono)
            if missing:
                raise TestError("every step must pass first (watch steps under this power-on); not yet: "
                                + ", ".join(missing))
            evidence = evidence or "; ".join(f"{s.title}: {step_results[s.id].evidence}" for s in mine)
        elif to == "confirmed":
            if current.stage != "tested":
                raise TestError(f"{item} is {current.stage}: only a tested item can be confirmed working")
            if looks_like_reader(current):
                raise TestError(f"{item} is an RFID reader: readers are commissioned through [[rfid_readers]] in "
                                "occupancy.toml, which the Test panel does not write yet")
            if looks_like_detector(current) and detector_channel(current) is None:
                raise TestError(f"{item} is a detector the Test panel does not model yet (R5): it cannot be "
                                "confirmed working here")
            if detector_channel(current) is not None:
                watch_steps = [s for s in steps if s.item == item and s.kind == "watch"]
                missing = _not_passed(watch_steps, step_results, power_mono) if watch_steps else ["its watch steps"]
                if missing:
                    raise TestError("a detector is confirmed only after its CLEAR, OCCUPIED and CLEAR steps "
                                    "passed under this power-on; not yet: " + ", ".join(missing))
            if not owner.strip() or not evidence:
                raise TestError("confirmed working needs the owner's name and the owner's own evidence")
            evidence = f"{evidence} (confirmed by {owner.strip()})"
        else:
            raise TestError("the Test panel moves an item to tested or confirmed only")
        channel = detector_channel(current)
        derived = f"mega:{channel}" if channel and to == "confirmed" else ""
        if sensor and sensor != derived:
            raise TestError(f"{item} commissions {derived or 'no detector'}, not {sensor}")
        sensor = derived                                   # always from the item itself
        when = when or utc_now()
        date = when.astimezone(datetime.timezone.utc).date().isoformat()     # UTC date (D-358)
        new_inventory = set_stage(self.inventory_text, item, to, date, evidence)
        new_occupancy = self.occupancy_text
        if to == "confirmed" and sensor:
            new_occupancy = set_commissioned(self.occupancy_text, sensor, date)
        line = {"utc": utc_text(when.astimezone(datetime.timezone.utc)), "item": item, "from": current.stage,
                "to": to, "evidence": evidence, "owner": owner.strip(),
                "commissioned": sensor if new_occupancy != self.occupancy_text else ""}
        try:
            recorder.audit(AUDIT_EVENT, strict=True, **line)       # session.audit adds ts and user
        except OSError as exc:
            raise TestError(f"the audit line could not be written ({exc}): nothing was recorded") from exc
        self.inventory_text, self.occupancy_text = new_inventory, new_occupancy
        line = dict(line, who=recorder.user())
        self.changes.append(line)
        return line

    def diff(self) -> str:
        out = []
        for path, base, new in ((self.inventory_path, self.inventory_base, self.inventory_text),
                                (self.occupancy_path, self.occupancy_base, self.occupancy_text)):
            if base != new:
                rel = ed._rel(path)
                out += difflib.unified_diff(base.splitlines(True), new.splitlines(True),
                                            fromfile=f"a/{rel}", tofile=f"b/{rel}")
        return "".join(out)

    def export_patch(self, path: pathlib.Path, recorder: Optional[Recorder]) -> pathlib.Path:
        """Asks the guard first (developer mode, D-497); then outside every git working tree only."""
        why = refused(recorder, EXPORT)
        if why:
            raise TestError(why)
        target = ed.check_patch_path(path)            # outside every git working tree, .patch or .diff
        ed._write(target, self.diff())
        return target

    def save(self, folder: pathlib.Path, recorder: Optional[Recorder]) -> pathlib.Path:
        """Asks the guard first (developer mode, D-497)."""
        why = refused(recorder, SAVE)
        if why:
            raise TestError(why)
        folder.mkdir(parents=True, exist_ok=True)
        ed._write(folder / "inventory.toml", self.inventory_text)
        ed._write(folder / "occupancy.toml", self.occupancy_text)
        record = {"changes": self.changes, "inventory_base": ed._digest(self.inventory_base),
                  "occupancy_base": ed._digest(self.occupancy_base)}
        ed._write(folder / "test.json", json.dumps(record, indent=2) + "\n")
        return folder


def _not_passed(steps: Sequence[Step], results: Optional[Dict[str, Outcome]],
                power_mono: Optional[float]) -> List[str]:
    """Titles of the steps without a PASS; a watch step's PASS counts only under the power-on running now."""
    out = []
    for s in steps:
        got = (results or {}).get(s.id)
        if s.refusal:
            out.append(f"{s.title} (refused: {s.refusal})")
        elif got is None or got.result != PASS:
            out.append(s.title)
        elif s.kind == "watch" and (power_mono is None or got.power_mono != power_mono):
            out.append(f"{s.title} (not under this power-on)")
    return out


def start_draft(inventory_path: pathlib.Path = ki.DEFAULT_INVENTORY,
                layout: pathlib.Path = lay.DEFAULT_LAYOUT) -> TestDraft:
    occupancy_path = pathlib.Path(layout) / occ.CONFIG_FILE
    inv_text = pathlib.Path(inventory_path).read_text(encoding="utf-8")
    occ_text = occupancy_path.read_text(encoding="utf-8")
    return TestDraft(pathlib.Path(inventory_path), occupancy_path, inv_text, occ_text, inv_text, occ_text)


def detector_districts(files: Sequence[pathlib.Path] = DISTRICT_FILES) -> DistrictMap:
    """The D-440 district map, read against the stated schema (DISTRICT_SCHEMA): every [[districts]] table in
    ``files``. The D-440 data PR has not fixed the shape yet; until it lands nothing is listed, so every
    detector step is refused (fails safe). A file that cannot be read, or an entry that is not a table or
    has the wrong types, makes the whole map unusable, with the reason. Never raises."""
    by_sensor: Dict[str, List[Tuple[str, str]]] = {}
    for path in files:
        try:
            data = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            return DistrictMap({}, f"{pathlib.Path(path).name} cannot be read: {type(exc).__name__}")
        entries = data.get("districts", [])
        if not isinstance(entries, list):
            return DistrictMap({}, f"{pathlib.Path(path).name}: districts is not a list of tables")
        for entry in entries:
            if not isinstance(entry, dict):
                return DistrictMap({}, f"{pathlib.Path(path).name}: a districts entry is not a table")
            name, station, sensors = entry.get("name"), entry.get("station"), entry.get("detectors", [])
            if not isinstance(name, str) or not isinstance(station, str) or not isinstance(sensors, list) \
                    or not all(isinstance(x, str) for x in sensors):
                return DistrictMap({}, f"{pathlib.Path(path).name}: a districts entry does not match the schema")
            for sensor in sensors:
                by_sensor.setdefault(sensor.strip(), []).append((name.strip(), station))   # station: exact
    return DistrictMap({k: tuple(v) for k, v in by_sensor.items()})


def _detector_entries(layout: pathlib.Path) -> List[dict]:
    try:
        data = tomllib.loads((pathlib.Path(layout) / occ.CONFIG_FILE).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
        return []
    entries = data.get("detectors", [])
    return [e for e in entries if isinstance(e, dict)] if isinstance(entries, list) else []


def duplicate_detectors(layout: pathlib.Path = lay.DEFAULT_LAYOUT) -> List[str]:
    """Mega channels listed on more than one [[detectors]] entry (one sensor on two blocks): refused. Never raises."""
    seen: Dict[str, int] = {}
    for entry in _detector_entries(layout):
        sensor = str(entry.get("sensor", ""))
        if sensor.startswith("mega:"):
            seen[sensor.split(":", 1)[1]] = seen.get(sensor.split(":", 1)[1], 0) + 1
    return sorted(c for c, n in seen.items() if n > 1)


def detector_blocks(layout: pathlib.Path = lay.DEFAULT_LAYOUT) -> Dict[str, str]:
    """Mega channel -> block name, from the layout's occupancy.toml ({} if it cannot be read or does not
    parse: the steps then name the channel only). Never raises."""
    try:
        config = occ.load_config(pathlib.Path(layout) / occ.CONFIG_FILE)
        return {d.sensor.split(":", 1)[1]: block for block, d in config.detectors.items()
                if d.sensor.startswith("mega:")}
    except Exception:                      # a malformed entry must not stop the panel; steps are refused anyway
        return {}
