"""KITT LINK's side of the occupancy engine (occupancy.py): it feeds the engine what the boards said,
keeps the HALT latch, and shares the newest report with the Throttle window. VIEW ONLY: it reads the
tapped lines KITT LINK already has and writes two small files in services/data. It never opens a
device and never sends anything to a board.

- Detector lines: CSB1 ``<Q n>`` / ``<q n>`` for a detector ``csb1:<n>``, and the Mega's
  ``OCC <channel> OCCUPIED|CLEAR`` for a detector ``mega:<channel>`` (occupancy.toml). Lines reloaded
  from the log when KITT LINK starts are history only (D-310): they give no reading, so every detected
  block is UNKNOWN until a live report arrives, and they never halt.
- RFID: ``TAG <hex>`` from the reader link, for a reader occupancy.toml places (none on the test
  track yet). The tag's loco comes from the roster (``tag``) or the layout's ``[rfid.tags]``.
- Trains: every loco the CSB1 reported lately (speed step and direction bit).
- Turnouts: as the CSB1 reported them. A turnout shown "closed (assumed)" counts as UNKNOWN here:
  the engine never takes an assumption as a fact.
- The CSB1 reports a sensor only when it changes, so its detectors' readings never go stale by time.
  While KITT LINK cannot see the CSB1 link (``MonitorState.blind_reason``: no usbmon, the port held by
  a program it does not tap, or not open), every ``csb1:<n>`` detector's reading is void (UNKNOWN). Once
  the link is visible again, each detector counts again from its next report (a first report never
  halts). Only for a live tap (``watch_csb1``): a demo or a replay has no link to lose.
- The proofs a detector's CLEAR needs (occupancy.py: ``Inputs.power``, ``Inputs.live``; D-001, D-395,
  D-630). Track power: ``track_power`` says ON only when the command station CSB1 reported power ON for
  every output and that view is live, OFF only when it reported every track OFF, else not known. District
  live: KITT LINK has NO source for it today (nothing on the Pi proves a district has DCC on its rails,
  and the booster's districts are not seen at all), so ``feed`` passes none unless its caller gives
  some, and no caller does. Until a real proof exists every detector's CLEAR reads UNKNOWN, in a demo
  too. Do not add a default, a flag or a demo switch that supplies one.

Files (both in KITT LINK's data folder, services/data, which git ignores):
- ``occupancy_halt.json``: the HALT latch, so a restart of KITT LINK does not forget a halt nobody
  acknowledged. Cleared only by ``Tracker.acknowledge`` (admin mode).
- ``occupancy_report.json``: the newest report (blocks, trains, warnings, halt), rewritten at least
  every ``REPORT_EVERY_S``. The Throttle window reads it (``read_report``) for the halt banner and the
  occupancy of the blocks ahead. It also lists ``approaching``: the blocks KITT LINK draws as the next
  block ahead of a train (link_locos.next_block), for the block occupancy lights (block_lights.py).
- Clocks (D-358): the engine's hold-off, coasting, stale and RFID-pair windows run on the monotonic clock
  (``time.monotonic()``): ``feed`` and the admin calls take it as ``now``, and each tapped line's ``mono``
  stamp is its time. A wall-clock step (NTP, a manual set) therefore cannot clear a block early or keep a
  stale reading alive. The wall clock (``wall``) is kept for what is only shown or stored: the shared
  report's ``ts``, the halt's ``since``, and the audit record's ``ts``. Which locos are active
  (link_locos) is judged on the monotonic ``now`` too (audit S5). A line with no ``mono`` stamp is
  placed by its wall-clock age, never later than ``now``.
- The shared report's freshness (D-358, audit S3): the report also holds ``mono`` (KITT LINK's monotonic
  clock when it was written; CLOCK_MONOTONIC is one clock for every process on the Pi) and ``boot`` (the
  Linux boot id). ``read_report`` judges its age on ``mono``, and only when ``boot`` is this boot's id.
  Another boot, a missing stamp, or an age below -1 s means stale: every block UNKNOWN (D-001, D-310).

Python 3.11 compatible. Standard library only. No GTK.
"""

from __future__ import annotations

import json
import math
import os
import pathlib
import re
import tempfile
from dataclasses import replace
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from services.pi_services import dispatch_map as dm
from services.pi_services import occupancy as oc
from services.pi_services.dccex_serial import parse_sensor_event
from services.utils import kitt_time as kt

HALT_FILE = "occupancy_halt.json"
REPORT_FILE = "occupancy_report.json"
REPORT_EVERY_S = 2.0            # the report is rewritten at least this often, so a reader can tell it is live
APPROACHING_KEY = "approaching"  # the report file's list of blocks a train is about to enter (block_lights.py)
REPORT_STALE_S = 10.0           # older than this: KITT LINK is not updating it (closed or stuck)
REPORT_AHEAD_S = 1.0            # dated more than this after the reader's monotonic now: stale
MONO_KEY = "mono"               # the report file's monotonic stamp (time.monotonic() when written)
BOOT_KEY = "boot"               # the report file's Linux boot id when written

_OCC_RE = re.compile(r"^OCC ([A-Za-z][A-Za-z0-9_-]{0,31}) (OCCUPIED|CLEAR)$")
_TAG_RE = re.compile(r"^TAG ([0-9A-Fa-f]{10})$")


def write_json_atomic(path: pathlib.Path, data) -> None:
    """A whole new file replaces the old one, so a reader never sees half a file. Raises OSError."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=1, sort_keys=True)
            fh.write("\n")
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def load_halt(data_dir: Optional[pathlib.Path]) -> Optional[oc.Halt]:
    """The HALT latch saved by KITT LINK, or None (none saved, or the file is damaged)."""
    if data_dir is None:
        return None
    try:
        raw = json.loads((pathlib.Path(data_dir) / HALT_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return oc.halt_from_dict(raw.get("halt") if isinstance(raw, dict) else None)


def this_boot() -> Optional[str]:
    """This boot's Linux boot id (None where there is none, e.g. Windows). Tests replace it."""
    return kt.boot_id()


def report_age(raw: Mapping, now: float) -> Tuple[Optional[float], str]:
    """(age in seconds, "") when the report's ``mono`` stamp can be compared with ``now`` (the reader's
    ``time.monotonic()``), else (None, why): no stamp or a non-finite one (NaN or infinity, which
    json.loads accepts and which would fail every age comparison), no boot id, another boot, or dated in the
    future."""
    mono, boot = raw.get(MONO_KEY), raw.get(BOOT_KEY)
    if (isinstance(mono, bool) or not isinstance(mono, (int, float)) or not math.isfinite(mono)
            or not isinstance(boot, str) or not boot):
        return None, "KITT LINK's occupancy report has no monotonic stamp"
    here = this_boot()
    if here is None or boot != here:
        return None, "KITT LINK's occupancy report is from another boot"
    age = now - float(mono)
    if age < -REPORT_AHEAD_S:
        return None, f"KITT LINK's occupancy report is dated {-age:.0f} s ahead"
    return age, ""


def read_report(data_dir: Optional[pathlib.Path], now: float) -> Tuple[Optional[oc.Report], str]:
    """(report, problem) from KITT LINK's shared file. ``now`` is the reader's ``time.monotonic()``. A
    report older than REPORT_STALE_S, from another boot, without its ``mono`` and ``boot`` stamps, or dated
    more than REPORT_AHEAD_S ahead comes back with every block UNKNOWN (nobody is watching the detectors),
    keeping its HALT: a latched halt holds until an admin acknowledges it. (None, why) when there is no
    usable report."""
    if data_dir is None:
        return None, "no data folder"
    path = pathlib.Path(data_dir) / REPORT_FILE
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, "KITT LINK has not written an occupancy report (is it running?)"
    except (OSError, ValueError) as exc:
        return None, f"cannot read {REPORT_FILE}: {exc}"
    report = oc.report_from_dict(raw)
    if report is None:
        return None, f"{REPORT_FILE} is damaged"
    age, why = report_age(raw, now)
    if age is not None and age > REPORT_STALE_S:
        why = f"KITT LINK's occupancy report is {age:.0f} s old"
    if why:
        return blind(report, why), f"{why}: every block counts as UNKNOWN"
    return report, ""


def track_power(mstate) -> oc.TrackPower:
    """What KITT LINK can prove about track power from what the command station CSB1 said, for the
    engine (occupancy.Inputs.power). Never raises; anything it cannot decide is "not known" (D-001).

    ON: the cirKITT Test panel's rule for a detector step, ``cirkitt_test.power_on`` (a bare ``<p1>`` with
    every reported output ON, no CSB1 track alert, the CSB1 view live, a monotonic stamp). ``since`` is
    its base stamp, so a reading reported before this power-on, or before a fault ended, does not count.
    OFF: the CSB1 reported every track OFF (a bare ``<p0>`` and nothing ON since), in a line heard in this
    run (a monotonic stamp, as for ON), and that view is live. A ``<p0>`` reloaded from the log is history
    only (D-310, A277-1): power may have come on while KITT LINK was not running.
    The engine uses OFF only to explain a CLEAR under a standing train without a halt; it never makes
    anything CLEAR. KITT LINK is not a safety device: nobody may take this as "the rails are dead".
    The booster CSB1's districts are not seen here at all (D-440): that is the district proof's job."""
    try:
        from services.pi_services import cirkitt_test     # here, not at the top: block_lights and mega_feed
        base, why = cirkitt_test.power_on(mstate)         # import this module and need none of cirKITT
        if base is not None:
            return oc.TrackPower(oc.POWER_ON, float(base))
        last = mstate.last
        tracks = getattr(last, "power_tracks", None) or {}
        if (last.power is not None and last.power.mono is not None and tracks.get("") == "OFF" and all(v == "OFF" for v in tracks.values())
                and mstate.board_view("csb1", last.power)[0] == "live"):
            return oc.TrackPower(oc.POWER_OFF, None, "the CSB1 reported every track OFF")
        return oc.TrackPower(oc.UNKNOWN, None, str(why))
    except Exception as exc:                 # a state it cannot read proves nothing, and must not stop KITT LINK
        return oc.TrackPower(oc.UNKNOWN, None, f"it cannot be checked: {type(exc).__name__}")


def blind(report: oc.Report, why: str) -> oc.Report:
    """``report`` with every block UNKNOWN (``why``), the trains' locations unknown, and its HALT kept."""
    blocks = {b: oc.BlockReport(b, oc.UNKNOWN, oc.UNKNOWN, why) for b in report.blocks}
    trains = {k: oc.TrainReport(k, t.cab, oc.UNKNOWN, None, (), None, t.facing, why) for k, t in report.trains.items()}
    return oc.Report(blocks, trains, (why,) + tuple(report.warnings), report.halt, report.ts)


# -- display helpers (text only; the GUI draws them) ---------------------------------------------

def halt_banner(report: Optional[oc.Report]) -> str:
    """The red banner's text while KITT is halted, else ""."""
    return report.halt.text if report is not None and report.halt is not None else ""


def unknown_text(report: Optional[oc.Report]) -> str:
    """"Occupancy unknown in N blocks: ..." with what it means, or ""."""
    if report is None:
        return ""
    line = oc.unknown_line(report)
    if not line:
        return ""
    return line + ". Driving by hand there is allowed with a warning; nothing automatic may use them."


def other_warnings(report: Optional[oc.Report]) -> List[str]:
    """The report's warnings other than the unknown-occupancy line (``unknown_text`` says that one)."""
    if report is None:
        return []
    return [w for w in report.warnings if not w.startswith("Occupancy unknown in ")]


def plan_marks(report: Optional[oc.Report]) -> Dict[str, Tuple[str, str]]:
    """block -> (state, source) for the plan drawing (link_plan.styled_svg ``occupancy``)."""
    if report is None:
        return {}
    return {b: (r.state, r.source) for b, r in report.blocks.items()}


# -- the tracker ----------------------------------------------------------------------------------

class Tracker:
    """The engine, fed from KITT LINK's MonitorState. One per KITT LINK window."""

    def __init__(self, diagram, config: oc.Config, data_dir: Optional[pathlib.Path] = None,
                 roster: Optional[Mapping[int, object]] = None, persist: bool = True, watch_csb1: bool = True) -> None:
        if diagram.signals is None:
            raise oc.OccupancyConfigError("the layout has no track connections (block_signals.toml)")
        self.diagram = diagram
        self.config = config
        self.topo = oc.Topo(diagram.signals, config)
        self.data_dir = pathlib.Path(data_dir) if data_dir is not None else None
        self.persist = persist and self.data_dir is not None
        self.watch_csb1 = watch_csb1
        self.csb1_blind = ""                      # why the CSB1 link cannot be seen now ("" while it can)
        self.state = oc.EngineState()
        saved = load_halt(self.data_dir)
        self._halt_serial: Optional[int] = None  # kept for callers that read it; no longer decides anything
        self._halt_wall = False                  # True while the latched halt's ``since`` is on the wall clock
        if saved is not None:                    # a halt nobody acknowledged before KITT LINK closed
            self.state.halt, self.state.serial = saved, saved.serial
            self._halt_serial = saved.serial
            self._halt_wall = True
        self._now = 0.0                          # monotonic: the engine's time at this call
        self._wall = 0.0                         # wall clock at the same moment: for display and files only
        self.report: Optional[oc.Report] = None
        self.error = ""
        self.seq = 0
        self.started = False
        self._last_saved: Optional[str] = None
        self._saved_ts = -1e18
        self._halt_saved = json.dumps(oc.halt_to_dict(self.state.halt), sort_keys=True)
        self._turnouts_now: Dict[str, Optional[str]] = {}    # as last fed, for a report after an admin change
        self._power = oc.TrackPower()                        # track power as proven at this feed (not known)
        self._live: Dict[str, float] = {}                    # district proofs given with this feed (none)
        self.approaching: Tuple[str, ...] = ()               # next block ahead of a train, as last fed
        self._csb1: Dict[int, str] = {}
        self._mega: Dict[str, str] = {}
        for block, det in config.detectors.items():
            kind, _, ident = det.sensor.partition(":")
            if kind == "csb1" and ident.isdigit():
                self._csb1[int(ident)] = block
            elif kind == "mega":
                self._mega[ident] = block
        placed = [r for r in config.readers.values() if r.block and not r.placeholder]
        at_reader = [r for r in placed if r.block == diagram.rfid_block]
        # The reader link carries one reader's TAG lines: the one in the layout's reader block, or the only one placed.
        self._reader = at_reader[0] if at_reader else placed[0] if len(placed) == 1 else None
        self._tags: Dict[str, int] = {}
        for tag, name in diagram.tags.items():
            if str(name).isdigit():
                self._tags[tag.upper()] = int(name)
        for cab, entry in (roster or {}).items():
            tag = str(getattr(entry, "tag", "") or "").upper()
            if tag:
                self._tags[tag] = int(cab)

    @classmethod
    def build(cls, diagram, folder: pathlib.Path, demo: bool, data_dir: Optional[pathlib.Path],
              roster: Optional[Mapping[int, object]] = None, persist: bool = True,
              watch_csb1: bool = True) -> Tuple[Optional["Tracker"], str]:
        """(tracker, problem). ``demo``: made-up detectors on every block, as the demo wiring has.
        ``watch_csb1``: void the CSB1 detectors while the CSB1 link cannot be seen (a live tap only)."""
        if diagram is None:
            return None, "no layout loaded"
        try:
            dm.refuse_planned(diagram, "The occupancy engine")
        except dm.PlannedLayoutError as exc:
            return None, f"occupancy not tracked: {exc}"
        try:
            config = oc.load_config(pathlib.Path(folder) / oc.CONFIG_FILE, list(diagram.blocks), list(diagram.turnouts))
            if demo:
                config = config.with_demo_detectors(
                    {b: f"csb1:{info.sensor}" for b, info in diagram.blocks.items() if info.sensor is not None},
                    diagram.rfid_block)
            return cls(diagram, config, data_dir, roster, persist, watch_csb1), ""
        except oc.OccupancyConfigError as exc:
            return None, f"occupancy not tracked: {exc}"

    def _clocks(self, now: float, wall: Optional[float]) -> None:
        """Note this call's monotonic ``now`` and its wall clock (``now`` itself when not given: tests
        and callers with one clock)."""
        self._now = float(now)
        self._wall = self._now if wall is None else float(wall)

    def _at(self, event) -> float:
        """The engine's (monotonic) time for one tapped line: its ``mono`` stamp; for a line with none,
        or one reloaded from the log, its wall-clock age counted back from ``now``, and never later than
        ``now``: a line dated after the wall clock (a boot before NTP sync) must not look fresher than now."""
        mono = getattr(event, "mono", None)
        if mono is not None and not event.history:
            return float(mono)
        return min(event.ts + (self._now - self._wall), self._now)

    def _stamp(self, report: Optional[oc.Report]) -> Optional[oc.Report]:
        """``report`` with the wall clock where it is shown or stored: its ``ts`` and the halt's
        ``since``. A new halt's ``since`` (monotonic, from the engine) is turned into wall-clock time
        once, in the state too; the engine only copies it, it never times anything with it. A latched
        halt that gets another reason keeps its ``since`` (already wall clock) under a new serial, so the
        test is whether a halt was latched before, not the serial."""
        if report is None:
            return None
        halt = self.state.halt
        if halt is None:
            self._halt_wall = False
        elif not self._halt_wall:
            halt = replace(halt, since=self._wall - (self._now - halt.since))
            self.state.halt = halt
            self._halt_wall = True
        if halt is not None:
            self._halt_serial = halt.serial
        return oc.Report(report.blocks, report.trains, report.warnings,
                         halt if report.halt is not None else None, self._wall)

    # what the boards said
    def _parse(self, event) -> Tuple[Optional[oc.DetectorReading], Optional[oc.RfidRead], bool]:
        """(detector reading, RFID read, CSB1 restart) for one tapped event."""
        if event.dir != "rx":
            return None, None, False
        line = event.line.strip()
        if event.link == "csb1":
            if line.startswith("<iDCC-EX"):
                return None, None, True
            found = parse_sensor_event(line)
            if found is not None and found[0] in self._csb1:
                return oc.DetectorReading(self._csb1[found[0]], found[1] == "ACTIVE", self._at(event)), None, False
            return None, None, False
        if event.link == "rfid":
            occ = _OCC_RE.match(line)
            if occ:
                block = self._mega.get(occ.group(1))
                if block is not None:
                    return oc.DetectorReading(block, occ.group(2) == "OCCUPIED", self._at(event)), None, False
                return None, None, False
            tag = _TAG_RE.match(line)
            if tag and self._reader is not None:
                cab = self._tags.get(tag.group(1).upper())
                if cab is not None:
                    return None, oc.RfidRead(self._reader.id, cab, self._at(event)), False
        return None, None, False

    def _new_events(self, mstate) -> Tuple[List[object], bool]:
        """Events since the last feed, in order, and whether some were lost (the panes overflowed)."""
        events = [e for pane in mstate.panes.values() for e in pane if e.seq > self.seq]
        events.sort(key=lambda e: e.seq)
        lost = len(events) < mstate.seq - self.seq
        self.seq = mstate.seq
        return events, lost

    def _trains(self, mstate, now: float) -> Tuple[oc.TrainIn, ...]:
        out = []
        for seen in mstate.locos.active(now):
            st = seen.state
            if st is None:
                out.append(oc.TrainIn(seen.cab))                  # commanded, not reported: may be moving
            else:
                out.append(oc.TrainIn(seen.cab, 0 if st.estop else st.speed_step, st.forward))
        return tuple(out)

    @staticmethod
    def _turnouts(layout) -> Dict[str, Optional[str]]:
        if layout is None:
            return {}
        return {name: None if seen is None or seen.assumed else oc.DIVERGING if seen.thrown else oc.STRAIGHT
                for name, seen in layout.turnouts.items()}

    def feed(self, mstate, now: float, approaching: Sequence[str] = (),
             wall: Optional[float] = None, live: Optional[Mapping[str, float]] = None) -> Optional[oc.Report]:
        """Apply what arrived since the last call; returns the new report. Never raises for bad data:
        a problem is kept in ``error`` and the last report stays. ``approaching``: the blocks KITT LINK
        shows as the next block ahead of a train; only saved with the report, never fed to the engine.
        ``now``: the monotonic clock (``time.monotonic()``), which the engine times its windows on.
        ``wall``: the wall clock (``time.time()``) at the same moment, for the report's ``ts`` only;
        ``now`` when not given. Which locos are active is judged on ``now`` (audit S5).
        ``live``: detector block -> the monotonic time since which that detector's own district is PROVEN
        live (occupancy.Inputs.live). None, the default, is no proof for any block, and it is what KITT
        LINK passes: it has no source for one today, so no detector's CLEAR is trusted (D-395, D-630).
        GATE: nothing may pass one before A277-2 is fixed (see ``occupancy.Inputs.live``).
        Track power is proven from ``mstate`` on every call (``track_power``)."""
        try:
            self._clocks(now, wall)
            self._power = track_power(mstate)
            self._live = dict(live) if isinstance(live, Mapping) else {}
            self.approaching = tuple(sorted({str(b) for b in approaching if b}))
            events, lost = self._new_events(mstate)
            first = not self.started
            self.started = True
            trains = self._trains(mstate, self._now)      # loco activity on the monotonic clock (audit S5)
            turnouts = self._turnouts(mstate.layout)
            self._turnouts_now = turnouts
            if first and not lost:               # lines reloaded from the log, then live ones (or a replay)
                old = [e for e in events if e.history]
                events = [e for e in events if not e.history]
            else:
                old, events = (events, []) if lost else ([], events)
            if first or lost:
                # Readings reloaded from the log (or after missed lines): each detector's newest reading
                # counts as its first report, which never halts. RFID reads from then are not used.
                latest: Dict[str, oc.DetectorReading] = {}
                for event in old:
                    if event.history:            # D-310: a reloaded reading is history, never the block's state
                        continue
                    reading, _, restart = self._parse(event)
                    if restart:
                        latest = {b: r for b, r in latest.items() if b not in self._csb1.values()}
                    elif reading is not None:
                        latest[reading.block] = reading
                resets = tuple(self.config.detectors) if lost else ()
                inputs = oc.Inputs(tuple(latest.values()), (), turnouts, trains, resets)
                self.state, report = oc.update(self.topo, self.state, inputs, now)
                self.report = self._stamp(report)
                self.error = "some tapped lines were missed: detector readings restarted" if lost and not first else ""
            chunk_d: List[oc.DetectorReading] = []
            chunk_r: List[oc.RfidRead] = []
            resets: Tuple[str, ...] = ()
            blind = mstate.blind_reason("csb1") if self.watch_csb1 and self._csb1 else ""
            if blind:                            # the CSB1 link is not seen: its detectors' readings are void
                resets = tuple(self._csb1.values())
                events = [e for e in events if e.link != "csb1"]
            self.csb1_blind = blind
            for event in events:
                reading, read, restart = self._parse(event)
                if restart:                      # the CSB1 restarted: its sensors' readings are void from here
                    self._apply(chunk_d, chunk_r, resets, turnouts, trains, now)
                    chunk_d, chunk_r = [], []
                    resets = tuple(self._csb1.values())
                elif reading is not None:
                    chunk_d.append(reading)
                elif read is not None:
                    chunk_r.append(read)
            self._apply(chunk_d, chunk_r, resets, turnouts, trains, now)
            if not (first or lost):
                self.error = ""
            self._save(now)
        except (OSError, ValueError, KeyError, TypeError) as exc:      # never take KITT LINK down
            self.error = f"occupancy engine: {exc}"
        return self.report

    def _apply(self, detectors, reads, resets, turnouts, trains, now: float) -> None:
        inputs = oc.Inputs(tuple(detectors), tuple(reads), turnouts, trains, tuple(resets), self._power, self._live)
        self.state, report = oc.update(self.topo, self.state, inputs, now)
        self.report = self._with_blind(self._stamp(report))

    def _with_blind(self, report: Optional[oc.Report]) -> Optional[oc.Report]:
        """The report with the "CSB1 link not visible" warning first, while it cannot be seen."""
        if not self.csb1_blind or report is None:
            return report
        why = f"CSB1 link not visible ({self.csb1_blind}): its detectors count as UNKNOWN"
        return oc.Report(report.blocks, report.trains, (why,) + tuple(report.warnings), report.halt, report.ts)

    # the latch and the shared report
    def _save(self, now: float) -> None:
        if not self.persist or self.report is None:
            return
        halt = json.dumps(oc.halt_to_dict(self.state.halt), sort_keys=True)
        if halt != self._halt_saved:
            write_json_atomic(self.data_dir / HALT_FILE, {"halt": oc.halt_to_dict(self.state.halt)})
            self._halt_saved = halt
        body = oc.report_to_dict(self.report)
        body[APPROACHING_KEY] = list(self.approaching)
        stamped = dict(body)
        body.pop("ts", None)
        text = json.dumps(body, sort_keys=True)
        if text != self._last_saved or now - self._saved_ts >= REPORT_EVERY_S:
            stamped[MONO_KEY], stamped[BOOT_KEY] = now, this_boot()   # the reader judges age on these
            write_json_atomic(self.data_dir / REPORT_FILE, stamped)
            self._last_saved, self._saved_ts = text, now

    def acknowledge(self, admin: bool, by: str, now: float, note: str = "",
                    log: Optional[Callable[[dict], None]] = None,
                    wall: Optional[float] = None) -> Tuple[bool, str, Optional[dict]]:
        """Clear the HALT latch (admin mode only). Returns (ok, message, audit record). ``log`` writes the
        record to the admin audit log BEFORE the latch is cleared: if it raises OSError, nothing is
        changed and the halt stays latched (logged or not done). Without ``log`` the caller writes it.
        ``now`` and ``wall`` as for ``feed`` (in every admin call below too)."""
        self._clocks(now, wall)
        return self._admin_change(oc.acknowledge_halt(self.topo, self.state, admin, by, now, note), now, log,
                                  "KITT stays halted.")

    # an admin's check by eye (Monitor tab, admin mode): logged or not done, like acknowledge
    def confirm_clear(self, block: str, admin: bool, by: str, now: float,
                      log: Optional[Callable[[dict], None]] = None,
                      wall: Optional[float] = None) -> Tuple[bool, str, Optional[dict]]:
        """An admin has looked: ``block`` is empty (occupancy.confirm_clear). Kept until KITT LINK closes."""
        self._clocks(now, wall)
        return self._admin_change(oc.confirm_clear(self.topo, self.state, block, admin, by, now), now, log,
                                  f"{block} is not confirmed clear.")

    def place_train(self, cab: int, block: str, direction: Optional[str], admin: bool, by: str, now: float,
                    log: Optional[Callable[[dict], None]] = None,
                    wall: Optional[float] = None) -> Tuple[bool, str, Optional[dict]]:
        """An admin has looked: loco ``cab`` is in ``block``, heading ``direction`` (CW, CCW or None for
        not known) (occupancy.place_train)."""
        self._clocks(now, wall)
        ok, message, record = self._admin_change(
            oc.place_train(self.topo, self.state, cab, block, admin, by, now, direction or None), now, log,
            f"{cab} is not placed.")
        placed = self.state.trains.get(str(cab))
        if ok and placed is not None and (placed.speed is None or placed.speed > 0):
            message += (f" The CSB1 has not reported {cab} stopped, so KITT counts it as possibly moving: every "
                        f"block it could reach stays occupied until the CSB1 reports it at speed 0.")
        return ok, message, record

    def drop_train(self, key: str, admin: bool, by: str, now: float,
                   log: Optional[Callable[[dict], None]] = None,
                   wall: Optional[float] = None) -> Tuple[bool, str, Optional[dict]]:
        """An admin has looked: the unidentified train ``key`` ("?2") is not on the track
        (occupancy.drop_train)."""
        self._clocks(now, wall)
        return self._admin_change(oc.drop_train(self.state, key, admin, by, now), now, log,
                                  f"KITT still tracks {key}.")

    def unidentified(self) -> List[Tuple[str, List[str]]]:
        """[(key, blocks it may be in)] for every unidentified train KITT tracks ("?1" ...), for the
        "not on the track" choice."""
        return [(tr.key, sorted(tr.footprint())) for tr in self.state.trains.values() if tr.ghost]

    def _admin_change(self, result, now: float, log: Optional[Callable[[dict], None]],
                      unchanged: str) -> Tuple[bool, str, Optional[dict]]:
        """Apply an admin call's (new state, ok, message, audit record). The record is written with ``log``
        first; if that raises OSError nothing changes ("logged or not done")."""
        new, ok, message, record = result
        if not ok:
            return False, message, None
        if record is not None and "ts" in record:
            record = dict(record, ts=self._wall)       # the audit record's time is the wall clock
        if log is not None and record is not None:
            try:
                log(record)
            except OSError as exc:
                return False, f"Cannot write the admin audit log ({exc}), so nothing was changed: {unchanged}", None
        self.state = new
        self.report = self._with_blind(self._stamp(oc.report(self.topo, self.state, now, self._turnouts_now)))
        try:
            self._save(now)
        except OSError as exc:
            message += f" (could not save it: {exc})"
        return True, message, record
