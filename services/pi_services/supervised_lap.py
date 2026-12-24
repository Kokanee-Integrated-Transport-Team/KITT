"""Supervised live lap: one run of the lap test on real hardware, with a person watching. Loco 6313 by
default; with --loco, only a loco on the D-297 allowlist, LAP_ALLOWLIST (see "Other locos" below).

For early testing, before any occupancy sensor exists. It does not use the dispatcher, which stays
locked for unattended runs. Instead a person at the terminal confirms each step.

Named test-oval exception (D-315, CLAUDE.md "Named test-oval exceptions"): the oval's main loop has no occupancy
sensor, so the lap runs it on the operator's typed "main loop is clear" (MAIN_LOOP_CLEAR), on the test oval only
(--layout full is refused, D-316). Each use is logged in the run log: exception=D-315 with which loop, who typed
it, when and what was typed, once as it is typed (log_exception_use) and again on the run's end line (append_log).
It applies only once lined confirmation (D-249) is built and D-302 is lifted; until then the live lap is refused before any port opens (lap_scheduler.LIVE_LAP_REFUSED, D-302 and D-323). Everywhere else, and
for the dispatcher (which refuses no_occupancy_sensor), D-001 is unchanged: unknown counts as occupied.

1. Layout and names. Test track only, one person (M-01, D-316). --layout full is refused until the
   owner approves a full-layout lap.
2. Checklist: the loco on the main loop and stopped, loop clear, the person watches the whole lap.
3. The CSB1 serial port is opened. That may restart the CSB1 (CommandStation-EX 5.6.6 starts with
   track power OFF). A restart is detected and waited out. Everything the CSB1 prints is shown.
4. With track power off, leftover state is cleared: all power off (also undoes JOIN), every EX-RAIL
   task killed, every stored loco speed set to stop, the main-loop block freed. Power is never turned
   on with a remembered speed or an old lap task still in place.
5. Typing ON turns main-track power on (<1 MAIN>). It continues only if the CSB1 reports power on
   and no overload, fault or main-track power loss follows within a second. The CSB1 answers with one
   line per output and a summary (<p1 A>, <p0 B>, <p1 MAIN>): <p0 B> only says output B, which <1 MAIN>
   does not power, stays off, so it is not a power loss (see main_power_lost).
6. Typing GO sends </ START 101>. It continues only if the CSB1 reports loco 6313 changing (the lap
   turns the lights on at once) and does not reply with an error.
7. The run is watched for the expected time plus a margin, then the stop sequence runs.
   A short or overload during the lap gets FAULT_GRACE_S (5 s) to clear; then the stop sequence runs
   and track power is cut (FaultWatch).

Stopping: Ctrl-C, Ctrl-\\ (SIGQUIT), closing the terminal (SIGHUP), SIGTERM, SIGUSR1, SIGUSR2, SIGALRM, a
wrong answer, the end of input, a serial error, and the normal end all run the stop sequence: kill all
EX-RAIL tasks, emergency-stop all locos (sent while power is still on so decoders receive it), a short
pause, all track power off, free the main-loop block, bell/lights/horn off. Only the first stop signal
counts; later ones, and Ctrl-Z, are ignored for the whole run, so nothing can cut the stop sequence short.
Power-off is reported only when the CSB1 confirms it.

The stop never waits for the terminal (AUD-B2-01, AUD-B6-01, AUD-X-4). stop() sends every stop command and
reads for the power-off report before it says one word: nothing is printed or logged between two stop
commands. A live run's output goes through LapOutput: say() puts the line on a bounded queue and returns, and
a writer thread writes it, so a stopped, full, hung or closed terminal or pipe costs lines, never a command.
The serial port is used by the main thread only. LapTerminal turns off Ctrl-S for the run (no IXON), so a key
cannot freeze the output. A lap process that is killed outright (SIGKILL, out of memory, power lost) sends
nothing: track power stays on until it is cut by hand.

Only the exact commands in SUPERVISED_COMMANDS can be sent (SupervisedSerialTransport).

Other locos (owner request 2026-12-11): ROUTE(101) in the flashed sketch sends only 6313 into SEQUENCE(201),
and the CSB1 cannot be reflashed now. For any other allowlisted loco (--loco) the lap is started directly as a
task driving that loco: GO sends </ RESERVE 1> (the main-loop block, which ROUTE 101 would have taken),
then </ START <cab> 201>. The turnouts are NOT set (ROUTE 101 closes 1 and 2; nothing here may throw a
turnout without its IR foul sensor), so the checklist adds a by-eye check that turnouts 1 and 2 are
closed. Every per-loco command (momentum reset, functions off, mute, the start evidence <l cab ...>) is
built for the chosen loco by lap_plan(), and the allowed commands are exactly that plan's
(supervised_commands()). The module-level constants below stay those of 6313. A loco that is not on
LAP_ALLOWLIST (D-297: 6313, 645, 3176, 688, each with its cap and direction), or not in the roster, is
refused before anything is opened. Mute only for a loco whose roster entry has a checked mute
function.

KITT LINK's MUTE button (kitt_mute.py): while the lap reads the CSB1, it also checks its control socket.
A request changes only the lap loco's mute function (6313: F8, MUTE_ON / MUTE_OFF); a loco with no
checked mute function ignores it. Before power-on it replaces the answer sent at power-on. After that
it waits until the lap has visibly started, then is sent while the lap is watched, never between GO and the start evidence (the CSB1's reply to F8 is an <l 6313 ...> line, the
same kind of line that shows the lap started). Requests are ignored once the stop sequence has begun.

Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import datetime as dt
import logging
import os
import pathlib
import queue
import re
import shutil
import signal
import textwrap
import threading
import time
from dataclasses import dataclass
from typing import Callable, Dict, FrozenSet, List, Optional, Sequence, Tuple

from services.pi_services import dispatch_map as dm
from services.utils import kitt_time as kt
from services.pi_services import link_locos as llo

REPO = pathlib.Path(__file__).resolve().parents[2]
DEFAULT_LOG = REPO / "services" / "data" / "supervised_laps.log"

LAP_TARGET = "lap_test"
LAP_ROUTE = 101
LAP_SEQUENCE = 201     # the lap itself: ROUTE 101 sends 6313 into it; for another loco the Pi starts it directly
LAP_LOCO = 6313        # the default loco, and the only one ROUTE 101 drives
LAP_BLOCK = "main_loop"
LAP_BLOCK_ID = 1       # BLOCK_MAIN_LOOP in kitt/ex-csb1/myAutomation.ino
ROSTER = llo.ROSTER

POWER_ON = "<1 MAIN>"
POWER_OFF = "<0>"
START = f"</ START {LAP_ROUTE}>"
KILL_ALL = "</ KILL ALL>"
ESTOP_ALL = "<!>"
FREE_BLOCK = f"</ FREE {LAP_BLOCK_ID}>"
# For a loco other than 6313 only: the Pi takes the main-loop block itself before starting SEQUENCE 201
# (for 6313, ROUTE 101's IFRESERVE does it). Sequence 201 frees it at its end; the stop sequence's FREE_BLOCK
# frees it on every other path.
RESERVE_BLOCK = f"</ RESERVE {LAP_BLOCK_ID}>"
MUTE_FUNCTION = 8     # 6313's Tsunami2: F8 mutes all sound (docs/lap-test.md, "Loco 6313 decoder")

# Safe start (design: PR 107). Approved by the owner on 2026-12-12: "Yes, approve all four".
# In every clear step, with track power off: <t LOCO 0 1> for every roster loco puts it in the CSB1's table
# (CommandStation-EX 5.6.6: LocoSlot::getSlot creates it; DCC::setThrottle prints nothing when the speed does
# not change, so there is no answer to wait for). The <!> that follows sets every loco in the table to forward
# e-stop and reports each one (DCC::estopAll: broadcastLoco). The clear step checks that every roster loco's last
# report is forward e-stop. From power-on the CSB1 then keeps sending each of them a stop, which overrides a
# decoder that remembers its last speed (after a CSB1 restart <!> alone reaches no loco: the table is empty).
# It also leaves each loco at e-stop, so a later <t LOCO 0 1> (the drive's GO) is a change and is answered.
# These exact strings only; a new loco needs the owner's say-so.
SPEED_ZERO_APPROVED = "2026-12-12"
SPEED_ZERO_LOCOS = (6313, 3176, 645, 688)
SPEED_ZERO = tuple(f"<t {loco} 0 1>" for loco in SPEED_ZERO_LOCOS)
_LOCO_REPORT = re.compile(r"^<l (\d{1,5}) -?\d+ (\d{1,3}) -?\d+>$")
ESTOP_FORWARD_BYTE = 0x80 | 1        # forward, e-stop: what <!> leaves every loco in the table at
RESTART_TEXT = ("<iDCC-EX", "<* License")   # lines only a CSB1 start-up prints (unlike <p0 B> after <1 MAIN>)
PAUSE = None  # marker in STOP_SEQUENCE: wait ESTOP_PAUSE_S so e-stop packets reach the rails before power-off
CAB_MAX = 10239       # highest DCC long address


@dataclass(frozen=True)
class LapPlan:
    """Every command one supervised lap sends, for one loco. Exact strings only, never a pattern."""
    loco: int
    mute_function: Optional[int]     # the roster's checked mute function; None = no mute commands at all
    reserve: Optional[str]           # sent after GO, before ``start`` (other locos only)
    start: str                       # what GO sends
    momentum_reset: str
    functions_off: Tuple[str, ...]
    mute_on: Optional[str]
    mute_off: Optional[str]
    clear_sequence: Tuple[str, ...]  # before power-on, with power off
    stop_sequence: Tuple[Optional[str], ...]
    commands: FrozenSet[str]         # the transport's allowed commands: exactly the ones above

    @property
    def via_route(self) -> bool:
        """True for 6313: ROUTE 101 reserves the block, closes turnouts 1 and 2 and sends it into the lap."""
        return self.reserve is None


def _check_cab(loco) -> int:
    if isinstance(loco, bool) or not isinstance(loco, int) or not 1 <= loco <= CAB_MAX:
        raise ValueError(f"not a DCC loco address: {loco!r}")
    return loco


def lap_plan(loco: int = LAP_LOCO, mute_function: Optional[int] = None) -> LapPlan:
    """The commands for a lap with ``loco``. 6313 starts ROUTE 101 exactly as before; any other loco gets
    </ RESERVE 1> then </ START <loco> 201>. ``mute_function`` is the roster's checked mute (None: no mute)."""
    cab = _check_cab(loco)
    if mute_function is not None and (isinstance(mute_function, bool) or not isinstance(mute_function, int)
                                      or not 0 <= mute_function <= 68):
        raise ValueError(f"not a function number: {mute_function!r}")
    if cab == LAP_LOCO:
        reserve, start = None, START
    else:
        reserve, start = RESERVE_BLOCK, f"</ START {cab} {LAP_SEQUENCE}>"
    # Command-station momentum for the loco back to none (abrupt stops). Sequence 201 sets a gentle stop
    # for the lap and resets it only if it runs to the end, so an aborted lap would leave it behind.
    momentum_reset = f"<m {cab} 0 0>"
    functions_off = (f"<F {cab} 1 0>", f"<F {cab} 0 0>", f"<F {cab} 2 0>")  # bell, lights, horn
    mute_on = mute_off = None
    if mute_function is not None:
        mute_on, mute_off = f"<F {cab} {mute_function} 1>", f"<F {cab} {mute_function} 0>"
    clear = (POWER_OFF, KILL_ALL) + SPEED_ZERO + (ESTOP_ALL, momentum_reset, FREE_BLOCK)
    stop = (KILL_ALL, ESTOP_ALL, PAUSE, POWER_OFF, FREE_BLOCK, momentum_reset) + functions_off
    commands = frozenset(c for c in (POWER_ON, reserve, start, mute_on, mute_off) + clear + stop if c)
    return LapPlan(cab, mute_function, reserve, start, momentum_reset, functions_off, mute_on, mute_off,
                   clear, stop, commands)


def supervised_commands(loco: int = LAP_LOCO, mute_function: Optional[int] = None) -> FrozenSet[str]:
    """The exact commands a lap with ``loco`` may send (SupervisedSerialTransport's allowed_commands)."""
    return lap_plan(loco, mute_function).commands


# Loco 6313 with its F8 mute: the default lap, unchanged byte for byte. Kept as module constants.
DEFAULT_PLAN = lap_plan(LAP_LOCO, MUTE_FUNCTION)
MOMENTUM_RESET = DEFAULT_PLAN.momentum_reset
FUNCTIONS_OFF = DEFAULT_PLAN.functions_off
MUTE_ON = DEFAULT_PLAN.mute_on
MUTE_OFF = DEFAULT_PLAN.mute_off
CLEAR_SEQUENCE = DEFAULT_PLAN.clear_sequence
STOP_SEQUENCE = DEFAULT_PLAN.stop_sequence
SUPERVISED_COMMANDS = DEFAULT_PLAN.commands

PRELUDE_S = 7.0        # lights, bell and three horn blasts before the loco moves (SEQUENCE 201)
STOP_SETTLE_S = 2.0    # SEQUENCE 201 waits this long after STOP, then bell and lights off
END_HORN_S = 0.0       # no horn at the end of the lap (owner, 2026-12-12; was three blasts, 4.5 s)
MARGIN_S = 5.0
SETTLE_S = 3.0         # read time after opening the port, to catch the start of a CSB1 restart
RESTART_WAIT_S = 8.0   # after a restart marker, wait this long for the CSB1 to finish (STARTUP_DELAY 3 s)
CLEAR_READ_S = 1.0
RESTART_SETTLE_S = 0.25    # after ON is typed: read this long for CSB1 start-up lines before power-on
SPEED_ZERO_REPLY_S = 1.0   # after the clear step's <!>, every roster loco must be reported at e-stop within this
POWER_REPLY_S = 3.0    # wait this long for <p1 ...> after <1 MAIN>
POWER_WATCH_S = 1.0    # then watch this long for overload or fault messages
START_REPLY_S = 2.0    # wait this long for <l 6313 ...> after START
RESERVE_REPLY_S = 1.0  # other locos: read this long after </ RESERVE 1> for a refusal (<X>) before START
ESTOP_PAUSE_S = 0.3
POWER_OFF_CONFIRM_S = 1.0
PROGRESS_EVERY_S = 5.0
FAULT_GRACE_S = 5.0    # during the lap, a short may be retried by the CSB1 this long before the lap is stopped
OUTPUT_QUEUE_MAX = 256       # lines waiting for the terminal (LapOutput); more are dropped
OUTPUT_PROMPT_WAIT_S = 2.0   # before ON and GO: the lines before the question must be shown within this
OUTPUT_CLOSE_WAIT_S = 1.0    # at the end of a run: wait this long for the last lines, then leave them

RESTART_MARKERS = ("<iDCC-EX", "<* License", "<p0")
FAULT_WORDS = ("OVERLOAD", "FAULT", "ALERT")
POWER_LINE = re.compile(r"<p([0-9])(?:\s+([^\s>]+))?\s*>")   # <p1>, <p0 B>, <p1 MAIN>
MAIN_NAMES = ("MAIN", "JOIN")

log = logging.getLogger("kitt.supervised_lap")


class FaultWatch:
    """Tracks track faults reported during the lap ("<* TRACK A POWER OVERLOAD ... *>", "... FAULT PIN ...",
    "... ALERT FAULT *>"). On a short the CSB1 cuts power and retries with growing pauses (40 ms up to 10 s),
    reporting "<* TRACK A NORMAL ... *>" when the current is back to normal.

    A fault episode starts at the first fault. It ends only when the track has reported NORMAL and then
    stayed fault-free for FAULT_GRACE_S. If FAULT_GRACE_S passes from the start of the episode while the
    latest report is still a fault, the short has not cleared: expired() returns True and the lap is
    stopped (stop sequence, power off). A NORMAL report followed by another fault does not restart the
    clock, so a short that keeps coming back cannot run on."""

    def __init__(self, grace_s: float = FAULT_GRACE_S) -> None:
        self.grace_s = grace_s
        self.since: Optional[float] = None         # start of the current episode
        self.normal_since: Optional[float] = None  # last NORMAL report in the current episode
        self.episodes = 0                          # episodes that cleared on their own

    @staticmethod
    def is_fault(line: str) -> bool:
        return any(word in line.upper() for word in FAULT_WORDS)

    @staticmethod
    def is_normal(line: str) -> bool:
        up = line.upper()
        return "TRACK" in up and "NORMAL" in up and not FaultWatch.is_fault(line)

    def feed(self, line: str, now: float) -> Optional[str]:
        """Note one CSB1 line. Returns "fault" when a new episode starts, else None."""
        if self.is_fault(line):
            started = self.since is None
            if started:
                self.since = now
            self.normal_since = None
            return "fault" if started else None
        if self.since is not None and self.is_normal(line):
            self.normal_since = now
        return None

    def tick(self, now: float) -> Optional[str]:
        """Returns "cleared" when an episode has ended, "expired" when it ran out of time, else None."""
        if self.since is None:
            return None
        if self.normal_since is not None:
            if now - self.normal_since >= self.grace_s:
                self.since = self.normal_since = None
                self.episodes += 1
                return "cleared"
            return None
        if now - self.since >= self.grace_s:
            return "expired"
        return None


def main_power_lost(lines: Sequence[str]) -> bool:
    """True if the CSB1's power reports, read in order, show main-track power going off.

    <1 MAIN> is answered with one line per output and then a summary, for example <p1 A>, <p0 B>,
    <p1 MAIN>. Output B is not powered by <1 MAIN>, so <p0 B> is not a loss. <p0 X> is ignored only
    when the CSB1 has already named the outputs that are on (<p1 A>) and X is not one of them. Everything
    else is a loss: a bare <p0>, <p0 MAIN> or <p0 JOIN>, <p0 X> for an output reported on, <p0 X> before
    any output was named, and any state other than 0 or 1 (DCC++ used <p2> for an overload)."""
    on = set()
    for line in lines:
        m = POWER_LINE.match(line.strip())
        if m is None:
            continue
        state, track = m.group(1), (m.group(2) or "").upper()
        if state == "1":
            if track and track not in MAIN_NAMES:
                on.add(track)
            continue
        if state != "0" or not track or track in MAIN_NAMES or track in on or not on:
            return True
    return False


class Aborted(Exception):
    """The operator cancelled, or a check failed. The stop sequence runs if the port was open."""


class Hangup(BaseException):
    """A stop signal other than Ctrl-C during a run (SIGHUP, SIGTERM, SIGQUIT, ...): handled like Ctrl-C."""


class LapOutput:
    """say() for a live run, which never waits for the terminal (AUD-B2-01, AUD-X-4). A line goes on a bounded
    queue and say() returns; a daemon thread writes the lines with ``write``. If the terminal is stopped, full,
    hung or closed, the thread waits or fails there and lines are dropped once the queue is full (``dropped``,
    ``failed``): the lap's loop, its timers and its stop sequence go on.

    Why this cannot hang the caller: say() takes no lock that a blocked or interrupted writer could hold. The
    queue is a SimpleQueue, whose put() never blocks and is safe when a signal handler raises in the middle of
    the caller (a queue.Queue's lock could be left held by that). The bound and the "all written" count are plain
    counters, each changed by one thread only (say() is called from one thread, the lap's). The writer thread
    touches nothing but ``write``: never the serial port, which stays with the main thread. It blocks every
    signal for itself, so a stop signal is always delivered to the main thread, which runs the stop sequence, and
    never to a thread that is stuck in a write. It is a daemon thread, so one stuck in a write does not keep the
    program from ending."""

    def __init__(self, write: Callable[[str], None], maxsize: int = OUTPUT_QUEUE_MAX) -> None:
        self._write = write
        self._max = maxsize
        self._q: "queue.SimpleQueue[str]" = queue.SimpleQueue()
        self._queued = 0          # lines put on the queue (the caller's thread only)
        self._done = 0            # lines the writer is finished with, written or failed (the writer thread only)
        self._closing = False
        self._thread: Optional[threading.Thread] = None
        self.dropped = 0          # lines not queued: the queue was full
        self.failed = 0           # lines the writer could not write (a closed terminal, a broken pipe)

    def start(self) -> None:
        if self._thread is None:
            self._thread = threading.Thread(target=self._drain, name="lap-output", daemon=True)
            self._thread.start()

    def say(self, msg: str) -> None:
        """Queue one line. Never blocks and never raises for a full queue: the line is dropped and counted."""
        if self._queued - self._done >= self._max:
            self.dropped += 1
            return
        self._q.put(f"{msg}\n")
        self._queued += 1

    def wait_written(self, timeout_s: float) -> bool:
        """Wait up to ``timeout_s`` until the writer is finished with every queued line. False on timeout: the
        terminal is not taking output."""
        deadline = time.monotonic() + timeout_s
        while self._done < self._queued:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.01)
        return True

    def _drain(self) -> None:
        try:        # signals go to the main thread, never to this one (POSIX; elsewhere there is nothing to block)
            signal.pthread_sigmask(signal.SIG_BLOCK, signal.valid_signals())
        except (AttributeError, ValueError, OSError):
            pass
        while True:
            try:
                item = self._q.get(timeout=0.1)
            except queue.Empty:
                if self._closing:
                    return
                continue
            try:
                self._write(item)
            except Exception:
                self.failed += 1
            finally:
                self._done += 1

    def close(self, wait_s: float = OUTPUT_CLOSE_WAIT_S) -> bool:
        """Give the writer at most ``wait_s`` to finish, then leave it. True when every line that was queued was
        written; False when lines were left in the queue, dropped or failed (the terminal did not show them)."""
        written = self.wait_written(wait_s)
        self._closing = True
        return written and not self.dropped and not self.failed


def terminal_writer(stream) -> Callable[[str], None]:
    """What LapOutput's thread writes with, for ``stream`` (sys.stdout).

    A stream with a file descriptor is written with os.write on that descriptor, not through the stream object.
    A thread stuck in stream.write() holds the stream's lock; at the end of the program the interpreter flushes
    the stream, waits for that lock and never ends, so the exit code would be lost (run on Python 3.11: the
    program was still there after 8 s; with os.write it ended at once with its code). os.write holds nothing.
    A stream with no descriptor (a test's StringIO) is written as it is."""
    try:
        fd = stream.fileno()
    except Exception:
        fd = None
    if fd is None:
        def write_stream(text: str) -> None:
            stream.write(text)
            stream.flush()
        return write_stream
    encoding = getattr(stream, "encoding", None) or "utf-8"

    def write_fd(text: str) -> None:
        data = text.encode(encoding, errors="replace")
        while data:                         # a write may take only part: send the rest
            data = data[os.write(fd, data):]
    return write_fd


def lap_termios(attrs: Sequence, termios_mod=None) -> list:
    """The lap's terminal mode, from the current one: Ctrl-S and Ctrl-Q do nothing (no IXON, IXOFF), so a key
    cannot freeze the terminal's output (AUD-X-4). Everything else stays as it was: the questions are still
    answered a line at a time, Ctrl-C still sends SIGINT and Ctrl-\\ SIGQUIT, and both run the stop sequence."""
    if termios_mod is None:
        import termios as termios_mod
    t = termios_mod
    new = [attrs[0], attrs[1], attrs[2], attrs[3], attrs[4], attrs[5], list(attrs[6])]
    new[0] &= ~(t.IXON | t.IXOFF)
    return new


class LapTerminal:
    """Puts the terminal in the lap's mode (lap_termios) for a run and puts the old mode back afterwards. Both
    use TCSANOW, which does not wait for output to drain, so neither can hang on a stopped terminal."""

    def __init__(self, stream, termios_mod=None) -> None:
        self._stream = stream     # the terminal the person types at (sys.stdin)
        self._fd: Optional[int] = None
        self._t = termios_mod
        self._saved = None

    def enter(self) -> Optional[str]:
        """None when the mode is set, or why it could not be set. The run does not depend on it."""
        try:
            if self._t is None:
                import termios
                self._t = termios
            fd = self._stream.fileno()
            saved = self._t.tcgetattr(fd)
            self._t.tcsetattr(fd, self._t.TCSANOW, lap_termios(saved, self._t))
            self._fd, self._saved = fd, saved
        except Exception as exc:
            return f"{type(exc).__name__}: {exc}" if str(exc) else type(exc).__name__
        return None

    def restore(self) -> None:
        """Put the old mode back. Never raises for an ordinary error; may be called again."""
        saved, self._saved = self._saved, None
        if saved is None:
            return
        try:
            self._t.tcsetattr(self._fd, self._t.TCSANOW, saved)
        except Exception:
            pass


def check_lap_target(dmap: dm.DispatchMap) -> None:
    """The supervised run is only for the lap test: route 101, loco 6313, main-loop block 1."""
    target = dmap.targets.get(LAP_TARGET)
    if target is None or not target.enabled:
        raise Aborted(f"target {LAP_TARGET!r} is missing or disabled in the map")
    if target.ex_kind != "route" or target.ex_id != LAP_ROUTE:
        raise Aborted(f"target {LAP_TARGET!r} must be route {LAP_ROUTE} for a supervised run")
    if getattr(target, "loco", None) not in (None, LAP_LOCO):
        raise Aborted(f"target {LAP_TARGET!r} must be loco {LAP_LOCO} for a supervised run")
    block = dmap.blocks.get(LAP_BLOCK)
    if block is None or block.ex_id != LAP_BLOCK_ID:
        raise Aborted(f"block {LAP_BLOCK!r} must be EX-RAIL block {LAP_BLOCK_ID}")


def roster_locos(path=None) -> Dict[int, Optional[int]]:
    """{DCC address: checked mute function or None} for every loco in kitt/locos/roster.toml. Raises
    Aborted when the roster cannot be read, has a bad entry, or is empty: no lap without the roster."""
    path = ROSTER if path is None else pathlib.Path(path)
    roster, problem = llo.load_roster(path, overrides=None)
    if problem:
        raise Aborted(f"the loco roster cannot be used ({problem})")
    if not roster:
        raise Aborted(f"no locos in {path}")
    return {cab: entry.mute for cab, entry in roster.items()}


FORWARD = "forward"


@dataclass(frozen=True)
class LapLocoLimits:
    """One loco's owner-approved limits on the supervised lap. Changing any of them needs the owner's say-so."""
    cap: int                     # the top speed step (of 126) the loco may run at on the lap
    directions: Tuple[str, ...]  # the directions it may run in: (FORWARD,) is forward only
    decisions: str               # the owner decisions that set these limits


# The supervised lap drives only these locos (D-297, owner 2026-12-20: "explicit allow list. add 3176 and 688").
# The list is kept here, separate from kitt/locos/roster.toml: adding a loco to the roster never makes it a lap
# loco. Widening it (another loco, a higher cap, reverse) needs a new owner approval; do not change an entry
# without one. 6313: M-01, forward only to step 24. 645: M-01, step 60; M-01 allows reverse only with a
# separate approval, and none has been given, so forward only. 3176 and 688: D-301, forward only to step 24
# until each passes a recorded first test; widening after that test still needs a new owner approval.
# link_debug.LAP_LOCOS repeats the addresses for the Loco selector (the viewer never imports the lap); a test
# keeps the two equal.
LAP_ALLOWLIST: Dict[int, LapLocoLimits] = {
    6313: LapLocoLimits(24, (FORWARD,), "M-01, D-297"),
    645: LapLocoLimits(60, (FORWARD,), "M-01, D-297"),
    3176: LapLocoLimits(24, (FORWARD,), "D-297, D-301"),
    688: LapLocoLimits(24, (FORWARD,), "D-297, D-301"),
}
# What sequence 201 runs every loco at: FWD(LAP_SPEED) with LAP_SPEED 25 in kitt/ex-csb1/myAutomation.ino is
# DCC step 24, forward; the sequence has no REV. A test keeps these equal to the sketch.
LAP_SPEED_STEP = 24
LAP_DIRECTION = FORWARD


def lap_limit_refusal(loco) -> Optional[str]:
    """Why the lap may not drive ``loco`` under LAP_ALLOWLIST, or None when it may: the loco is on the list
    and the lap's speed step and direction are within its cap and directions."""
    if isinstance(loco, bool) or not isinstance(loco, int) or loco not in LAP_ALLOWLIST:
        return (f"loco {loco!r} is not on the supervised lap's allowlist (D-297); the lap runs only "
                f"{', '.join(str(c) for c in LAP_ALLOWLIST)}. Adding a loco needs a new owner approval")
    limits = LAP_ALLOWLIST[loco]
    if LAP_SPEED_STEP > limits.cap or LAP_DIRECTION not in limits.directions:
        return (f"the lap runs at step {LAP_SPEED_STEP} {LAP_DIRECTION}, outside loco {loco}'s limits "
                f"(up to step {limits.cap}, {' or '.join(limits.directions)} only; {limits.decisions})")
    return None


def plan_for(loco, roster: Dict[int, Optional[int]]) -> LapPlan:
    """The lap plan for ``loco``, only if it is on LAP_ALLOWLIST within its limits (D-297) and in the roster
    (``roster_locos()``, for its mute function). Raises Aborted otherwise."""
    refusal = lap_limit_refusal(loco)
    if refusal is not None:
        raise Aborted(refusal)
    if loco not in roster:
        raise Aborted(f"loco {loco!r} is not in kitt/locos/roster.toml; the lap runs only "
                      f"{', '.join(str(c) for c in LAP_ALLOWLIST if c in roster)}")
    return lap_plan(loco, roster[loco])


def roster_name(loco: int, path=None) -> str:
    """The roster name of ``loco`` (for example "BC Rail 645"), or "" when it has none or the roster cannot
    be read. For display only: which locos may run is decided by LAP_ALLOWLIST and plan_for() (D-297);
    roster_locos() only supplies the mute function."""
    path = ROSTER if path is None else pathlib.Path(path)
    try:
        roster, _ = llo.load_roster(path, overrides=None)
    except Exception:  # display only: a damaged roster is refused by roster_locos(), not here
        return ""
    entry = roster.get(loco)
    return str(getattr(entry, "name", "") or "").strip() if entry is not None else ""


def lap_loco_line(loco: int, name: str = "") -> str:
    """The lap terminal's first line: which loco this lap drives, e.g. "LAP LOCO: 645 (BC Rail 645)"."""
    return f"LAP LOCO: {loco} ({name})" if name else f"LAP LOCO: {loco}"


def on_prompt(loco: int) -> str:
    return f"Type ON to switch on track power for the lap with loco {loco} (anything else cancels): "


def go_prompt(loco: int) -> str:
    return f"Type GO to start the lap with loco {loco} (anything else cancels): "


def other_loco_note(line: str, loco: int) -> str:
    """For an <l N ...> line about a loco other than the lap's: a note saying it is the CSB1's status of a loco
    it already knows, which the lap ignores. "" for every other line (including the lap loco's own)."""
    match = re.match(r"^<l (\d{1,5}) ", line)
    if match is None or int(match.group(1)) == loco:
        return ""
    return f"  (the CSB1's status of loco {match.group(1)}, not the lap loco {loco}: ignored)"


def expected_run_s(lap_ms: int) -> float:
    return PRELUDE_S + lap_ms / 1000.0 + STOP_SETTLE_S + END_HORN_S


# ask(prompt, default) shows the prompt with `default` already typed in, so Enter accepts it.
Ask = Callable[[str, str], str]


def _name(ask: Ask, prompt: str) -> str:
    name = ask(prompt, "").strip()
    if not name or name.lower() == "unknown":
        raise Aborted("a name is required")
    return name


def _yes(ask: Ask, prompt: str) -> None:
    if ask(prompt + " (Y/N): ", "Y").strip().lower() not in ("y", "yes"):
        raise Aborted("checklist item not confirmed")


TURNOUT_ITEM = ("Turnouts 1 and 2 are closed: the main loop is lined (check by eye; the lap does not set them "
                "for this loco).")
# D-307 (owner, 2026-12-20): a parked loco that is not in the roster gets no speed 0 in the clear step, and a
# decoder with speed memory could move it at power-on.
ROSTER_ONLY_ITEM = ("Only roster locos are on the track (kitt/locos/roster.toml): any other loco is taken off "
                    "first.")


def checklist_items(loco: int = LAP_LOCO) -> Tuple[str, ...]:
    """The test-track checklist. A loco other than 6313 adds the turnout check: ROUTE 101 closes turnouts 1
    and 2 only for 6313, and the Pi never throws or closes a turnout (no IR foul sensor yet)."""
    items = (f"Loco {loco} is on the main loop and stopped.",)
    if loco != LAP_LOCO:
        items += (TURNOUT_ITEM,)
    return items + (ROSTER_ONLY_ITEM,
                    "The main loop is clear of people, hands, tools and other trains.",
                    "You will watch the whole lap, ready to press Ctrl-C or pull track power.")


TEST_CHECKLIST_ITEMS = checklist_items(LAP_LOCO)

# D-315: the typed statement that stands in for the main loop's missing occupancy sensor, on the test oval only.
MAIN_LOOP_CLEAR = "main loop is clear"
MAIN_LOOP = "test-oval-main"      # the loop it names: the oval's main loop, block 1 (the lap's </ RESERVE 1>)


@dataclass(frozen=True)
class LoopClear:
    """One use of the D-315 named exception: who typed "main loop is clear", when (UTC), for which loop, and the
    text as typed (ends stripped; only the phrase passes, in any case)."""
    by: str
    at: dt.datetime
    loop: str = MAIN_LOOP
    typed: str = MAIN_LOOP_CLEAR


def ask_main_loop_clear(ask: "Ask", name: str, wall: Callable[[], dt.datetime] = kt.utc_now) -> LoopClear:
    """D-315: the operator types "main loop is clear" (nothing pre-typed, --checked does not answer it).
    Anything else cancels before the port opens."""
    typed = ask(f'Look along the whole main loop. Type "{MAIN_LOOP_CLEAR}" if it is clear (D-315): ', "")
    if typed.strip().lower() != MAIN_LOOP_CLEAR:
        raise Aborted(f'"{MAIN_LOOP_CLEAR}" was not typed (D-315: the main loop has no occupancy sensor)')
    return LoopClear(name, wall().replace(microsecond=0), typed=typed.strip())


def log_exception_use(path: pathlib.Path, clear: LoopClear, layout: str = "test") -> None:
    """D-315: record the use in the run log as soon as "main loop is clear" is typed, before the port opens, so it
    is logged even if the run log's end-of-run line is never written. A use that cannot be logged is refused
    (Aborted), and nothing is opened. KITT LINK's lap list skips this line (it has no result)."""
    try:
        path = pathlib.Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(f"{kt.iso_utc(clear.at)} layout={layout} use{_exception_fields(clear)}\n")
    except OSError as exc:
        raise Aborted(f"the D-315 use could not be logged ({exc}); the main loop exception is used only when "
                      "logged") from exc
PORT_NOTE = "Opening the CSB1 port may restart it. A restart leaves track power off."


BULLET = "  \u2022 "
BULLET_INDENT = " " * len(BULLET)   # wrapped lines start under the bullet's text, never further left


def bullets(title: str, items: Sequence[str], width: Optional[int] = None) -> str:
    """A titled block of bullet lines with a blank line before it, for the terminal. A long item is
    wrapped to the terminal width with its later lines indented to line up with its text."""
    if width is None:
        width = shutil.get_terminal_size((100, 24)).columns
    width = max(40, min(width, 120))
    lines = [textwrap.fill(item, width=width, initial_indent=BULLET, subsequent_indent=BULLET_INDENT,
                           break_on_hyphens=False) for item in items]
    return "\n" + title + "\n" + "\n".join(lines)


TEST_CHECKLIST = bullets("Test track checklist:", TEST_CHECKLIST_ITEMS)


def checklist_text(loco: int = LAP_LOCO) -> str:
    return TEST_CHECKLIST if loco == LAP_LOCO else bullets("Test track checklist:", checklist_items(loco))


def no_mute_note(loco: int) -> str:
    return (f"No mute function known for {loco} (none checked in kitt/locos/roster.toml): its sound is left "
            "as it is, and KITT LINK's MUTE button does nothing on this lap.")


def ask_mute(ask: Ask, default: bool = False, loco: int = LAP_LOCO) -> bool:
    """Mute the loco's sound for this lap? The pre-typed answer is the saved MUTE setting (`default`, from
    KITT LINK's MUTE button or the last lap; N when nothing is saved). Anything but Y or N cancels."""
    answer = ask(f"Mute loco {loco}'s sound for this lap (Y/N): ", "Y" if default else "N").strip().lower()
    if answer in ("y", "yes"):
        return True
    if answer in ("n", "no"):
        return False
    raise Aborted("answer Y or N to mute")


def _mute(ask: Ask, say: Callable[[str], None], plan: "LapPlan", default: bool,
          on_mute: Optional[Callable[[bool], None]]) -> Optional[bool]:
    """The Mute answer, or None (no question) for a loco with no checked mute function."""
    if plan.mute_function is None:
        say(no_mute_note(plan.loco))
        return None
    mute = ask_mute(ask, default, plan.loco)
    if on_mute is not None:
        on_mute(mute)
    return mute


# D-316: M-01's "test track only" binds the supervised lap. --layout full is refused before anything opens until
# the owner approves a full-layout lap (CLAUDE.md: two people and an e-stop); only a PR the owner approves at its
# head sets this False. The full-layout branch below stays in place, unreachable while refused.
FULL_LAYOUT_REFUSED = True
FULL_LAYOUT_REFUSAL = ("--layout full is refused: the supervised lap is for the test track only (M-01, D-316) "
                       "until the owner approves a full-layout lap")


def preflight(ask: Ask, say: Callable[[str], None], *, layout: Optional[str] = None,
              name: Optional[str] = None, checked: bool = False, mute_default: bool = False,
              on_mute: Optional[Callable[[bool], None]] = None,
              plan: Optional[LapPlan] = None,
              on_clear: Optional[Callable[[LoopClear], None]] = None,
              wall: Callable[[], dt.datetime] = kt.utc_now) -> Tuple[str, List[str], Optional[bool]]:
    """Layout, names, checklist and mute. Returns (layout, names, mute). Raises Aborted. Opens nothing.

    layout and name are asked only when not given. On the test track (one person, CONTRIBUTING.md) the
    checklist is one statement answered once, and `checked` (the command line's --checked) answers it.
    The full-size layout is refused while FULL_LAYOUT_REFUSED (D-316); if allowed, it asks every item, one at
    a time, and refuses `checked`.
    on_mute(answer) is called as soon as the Mute question is answered (the command line saves it there).
    plan: the loco's LapPlan (default 6313). A loco with no checked mute function is not asked about mute
    (mute is None) and on_mute is not called. A loco other than 6313 adds the turnout check.
    On the test track the operator then types "main loop is clear" (D-315), even with --checked; on_clear(LoopClear)
    is called with who typed it and when, for the run log."""
    plan = DEFAULT_PLAN if plan is None else plan
    if layout is None:
        layout = ask("Which layout is this, test or full? ", "test").strip().lower()
    if layout not in ("test", "full"):
        raise Aborted("answer test or full")
    if layout == "full" and FULL_LAYOUT_REFUSED:
        raise Aborted(FULL_LAYOUT_REFUSAL)
    if layout == "full" and checked:
        raise Aborted("--checked is for the test track only; the full-size layout asks every item")
    if name is not None and name.strip() and name.strip().lower() != "unknown":
        names = [name.strip()]
    else:
        names = [_name(ask, "Your name: ")]
    if layout == "test":
        mute = _mute(ask, say, plan, mute_default, on_mute)
        say(checklist_text(plan.loco))
        say("\n" + PORT_NOTE)
        if checked:
            say(f"Confirmed on the command line (--checked) by {names[0]}.\n")
        else:
            _yes(ask, "All true? Open the port now")
        clear = ask_main_loop_clear(ask, names[0], wall)
        if on_clear is not None:
            on_clear(clear)
        return layout, names, mute
    if layout == "full":
        say(bullets("Full-size layout:", ("Two different people.", "An emergency stop within reach.")))
        second = _name(ask, "Second person's name: ")
        if second.lower() == names[0].lower():
            raise Aborted("the second person must be someone else")
        names.append(second)
        _yes(ask, "Is an emergency stop within reach")
    _yes(ask, f"Is loco {plan.loco} on the main loop and stopped")
    if not plan.via_route:
        _yes(ask, "Are turnouts 1 and 2 closed, so the main loop is lined (check by eye; the lap does not set "
                  "them for this loco)")
    _yes(ask, "Is the main loop clear of people, hands, tools and other trains")
    _yes(ask, "Will you watch the whole lap, ready to press Ctrl-C or pull track power")
    mute = _mute(ask, say, plan, mute_default, on_mute)
    say("\n" + PORT_NOTE)
    _yes(ask, "Open the port now")
    return layout, names, mute


# The signals that stop a run: Ctrl-C, closing the terminal, kill. A subclass may add more (HANDLED_SIGNALS).
RUN_SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
# The lap's own additions (AUD-B2-03, AUD-B6-V1). Each of these ends a program that does not handle it, at once
# and with no stop sequence: Ctrl-\ at the terminal (SIGQUIT), and SIGUSR1, SIGUSR2 and SIGALRM from kill. The lap
# treats them like Ctrl-C. Still not handled, because they cannot be or must not be: SIGKILL and SIGSTOP (cannot
# be caught), and the signals of a fault in the program itself (SIGSEGV, SIGBUS, SIGFPE, SIGILL, SIGABRT).
LAP_SIGNALS = RUN_SIGNALS + (signal.SIGQUIT, signal.SIGUSR1, signal.SIGUSR2, signal.SIGALRM)


class _RunSignals:
    """Signal handling for the whole run (main thread only). The first Ctrl-C raises KeyboardInterrupt and
    the first of the other handled signals (SIGHUP, SIGTERM, ...) raises Hangup; after that all of them are
    ignored. Ctrl-Z is ignored throughout. ``signals``: the handled set (default RUN_SIGNALS).
    ``caught`` records the first handled signal, so a run can still act on it if the exception it raised
    was caught and dropped somewhere: the supervised lap and drive check it after every print and in each
    wait, and raise it again (_raise_if_signalled)."""

    def __init__(self, signals: Sequence[int] = RUN_SIGNALS) -> None:
        self._signals = tuple(signals)
        self._previous = {}
        self._active = threading.current_thread() is threading.main_thread()
        self.caught: Optional[int] = None

    def _first(self, signum, frame) -> None:
        if self.caught is None:
            self.caught = signum
        self.ignore_all()
        raise KeyboardInterrupt if signum == signal.SIGINT else Hangup(signal.Signals(signum).name)

    def install(self) -> None:
        if not self._active:
            return
        for sig in self._signals:
            self._previous[sig] = signal.signal(sig, self._first)
        self._previous[signal.SIGTSTP] = signal.signal(signal.SIGTSTP, signal.SIG_IGN)

    def ignore_all(self) -> None:
        if not self._active:
            return
        for sig in self._signals:
            signal.signal(sig, signal.SIG_IGN)

    def restore(self) -> None:
        for sig, handler in self._previous.items():
            signal.signal(sig, handler)
        self._previous.clear()


class SupervisedLap:
    """Runs the hardware part of one supervised lap on a transport that can be opened."""

    # Signals that stop the run (see _RunSignals), and that the stop sequence ignores while it runs.
    HANDLED_SIGNALS: Tuple[int, ...] = LAP_SIGNALS

    def __init__(self, transport, lap_ms: int, *, ask: Ask, say: Callable[[str], None],
                 clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep,
                 logger: Optional[logging.Logger] = None, mute: Optional[bool] = None,
                 control=None, plan: Optional[LapPlan] = None, on_running=None) -> None:
        """plan: the loco's LapPlan (default: 6313, DEFAULT_PLAN). Only its commands are sent.

        say: shows one line. A live run passes LapOutput.say, which never waits for the terminal. Whatever is
        passed, stop() calls it only after the last stop command and the power-off read.

        mute: True sends MUTE_ON and False MUTE_OFF once track power is on, before GO; None sends neither.
        Muting touches only F8: the lap's speed, route and other functions are unchanged. A plan with no mute
        function takes only None, and MUTE button requests are then ignored.

        control: an object with ``poll() -> Optional[bool]`` (kitt_mute.ControlListener), polled while the lap
        reads the CSB1. A request from KITT LINK's MUTE button is only recorded there. It is sent at two
        safe points: at power-on (it replaces the answer), and once the lap has visibly started, while the
        lap is watched. It is never sent between GO and the start evidence, so the CSB1's reply to an F8
        change (an <l 6313 ...> line) can never be taken as the sign that the lap started. Requests are
        ignored once the stop sequence has begun."""
        self._plan = DEFAULT_PLAN if plan is None else plan
        if self._plan.mute_function is None and mute is not None:
            raise ValueError(f"loco {self._plan.loco} has no mute function; mute must be None")
        self._t = transport
        self._mute = mute
        self._control = control
        self._on_running = on_running   # told when this lap's train starts and stops (the track-power lamp)
        self._requested: Optional[bool] = None   # newest MUTE button request not yet applied
        self._live = False          # the lap has started and is being watched: requests are sent
        self._stopping = False
        self._lap_ms = lap_ms
        self._ask = ask
        self._say_raw = say
        self._clock = clock
        self._sleep = sleep
        self._log = logger or log
        self.opened = False
        self.restarted_on_open = False
        self.fault_episodes = 0
        self.stop_ok: Optional[bool] = None
        self.power_off_confirmed = False
        self.sent: List[str] = []
        self._run_signals: Optional[_RunSignals] = None

    def _report_running(self, running: bool) -> None:
        """Tell the track-power lamp whether this lap's train is known to be running. Never raises."""
        if self._on_running is None:
            return
        try:
            self._on_running(running)
        except Exception:
            pass

    def _say(self, msg: str) -> None:
        """Output errors (closed terminal, broken pipe) never stop the run or the stop sequence. A stop signal
        that lands while a line is written is never swallowed before the stop sequence: it is raised again."""
        try:
            self._say_raw(msg)
        except Exception:
            pass
        except BaseException:
            if not self._stopping:      # Ctrl-C, STOP LAP, SIGHUP, SIGTERM: the stop sequence must run
                raise
        self._raise_if_signalled()

    def _raise_if_signalled(self) -> None:
        """If a stop signal arrived but its exception was caught and dropped somewhere (output code, a
        library), raise it again, so the stop sequence runs. Not once the stop sequence has begun."""
        signals = self._run_signals
        if signals is None or signals.caught is None or self._stopping:
            return
        if signals.caught == signal.SIGINT:
            raise KeyboardInterrupt
        raise Hangup(signal.Signals(signals.caught).name)

    def _send(self, command: str) -> None:
        self._t.send_command(command)
        self.sent.append(command)
        self._say(f"  sent {command}")

    def _read_for(self, seconds: float, stop_when: Optional[Callable[[str], bool]] = None,
                  report: Optional[List[str]] = None) -> List[str]:
        """Show CSB1 output for up to `seconds`. Returns the lines read. Stops early on stop_when.
        ``report``: a list that takes the lines to show instead of saying them now (the stop sequence)."""
        lines = []
        deadline = self._clock() + seconds
        while True:
            self._raise_if_signalled()      # a stop signal ends every wait at once (not in the stop sequence)
            remaining = deadline - self._clock()
            if remaining <= 0:
                return lines
            line = self._t.read_line(min(0.5, remaining))
            self._poll_control()
            if line is None:
                continue
            lines.append(line)
            shown = f"  CSB1: {line}{other_loco_note(line, self._plan.loco)}"
            if report is None:
                self._say(shown)
            else:
                report.append(shown)
            if stop_when is not None and stop_when(line):
                return lines

    @property
    def plan(self) -> LapPlan:
        return self._plan

    @property
    def mute(self) -> Optional[bool]:
        """The mute as it stands on the CSB1: the answer, changed only by MUTE button requests actually sent."""
        return self._mute

    def _poll_control(self) -> None:
        """Record a MUTE button request, if one came in. Sends nothing (see _apply_mute). A broken control
        socket never stops the lap."""
        if self._control is None or self._stopping or self._plan.mute_function is None:
            return
        try:
            request = self._control.poll()
        except Exception:
            return
        if request is None or request == self._requested:
            return
        self._requested = request
        when = "now" if self._live else "once track power is on and the lap has started"
        self._say(f"  KITT LINK MUTE button: loco {self._plan.loco} sound {'muted' if request else 'on'} {when}.")

    def _apply_mute(self) -> None:
        """Send the newest MUTE button request while the lap is watched. Only MUTE_ON or MUTE_OFF. A failed
        send raises like any other send (the stop sequence then runs); the mute is recorded only once sent."""
        request = self._requested
        if not self._live or self._stopping or request is None:
            return
        self._requested = None
        if request == self._mute or self._plan.mute_function is None:
            return
        self._send(self._plan.mute_on if request else self._plan.mute_off)
        self._mute = request
        self._say(f"  Loco {self._plan.loco} sound {'muted' if request else 'on'} (F{self._plan.mute_function}). "
                  "Nothing else changed.")

    def stop(self) -> bool:
        """Send the whole stop sequence, carrying on past failures. Signals are ignored while it runs.
        Sets stop_ok and power_off_confirmed. Never raises.

        The commands come first (AUD-B2-01, AUD-B6-01): every stop command is written, in the order and with
        the pause of the plan's stop_sequence, then the port is read for the power-off report, then the lamp is
        told, and only then is anything said or logged. Nothing between two stop commands can wait for a
        terminal, a pipe or a log. What there is to say is kept in ``report`` until then."""
        self._stopping = True
        self._live = False
        ok = True
        power_off_sent = False
        report: List[str] = []
        failures: List[Tuple[str, BaseException]] = []
        saved = {}
        if threading.current_thread() is threading.main_thread():
            for sig in self.HANDLED_SIGNALS:
                saved[sig] = signal.signal(sig, signal.SIG_IGN)
        try:
            try:
                ok, power_off_sent = self._stop_commands(report, failures)
                if power_off_sent:
                    try:
                        lines = self._read_for(POWER_OFF_CONFIRM_S, stop_when=lambda line: line.startswith("<p0"),
                                               report=report)
                        self.power_off_confirmed = any(line.startswith("<p0") for line in lines)
                    except BaseException:
                        self.power_off_confirmed = False
            finally:
                self._report_running(False)   # the lamp is told only after the stop commands went out
            self.stop_ok = ok                 # the result is set before anything is said: lost output cannot change it
            for line in report:
                self._say(line)
            for command, exc in failures:
                try:
                    self._log.error("stop sequence: %s failed: %s", command, exc)
                except BaseException:
                    pass
            if not ok or not self.power_off_confirmed:
                self._say("STOP NOT CONFIRMED: pull track power by hand and check the train.")
        finally:
            for sig, handler in saved.items():
                signal.signal(sig, handler)
        return ok

    def _stop_commands(self, report: List[str], failures: List[Tuple[str, BaseException]]) -> Tuple[bool, bool]:
        """Write every stop command, in order. Says and logs nothing: what was sent and what failed goes in
        ``report`` and ``failures`` for stop() to show afterwards."""
        ok = True
        power_off_sent = False
        for command in self._plan.stop_sequence:
            if command is PAUSE:
                try:
                    self._sleep(ESTOP_PAUSE_S)
                except BaseException:
                    pass
                continue
            try:
                self._t.send_command(command)
                self.sent.append(command)
                power_off_sent = power_off_sent or command == POWER_OFF
                report.append(f"  sent {command}")
            except BaseException as exc:  # keep going: the later commands still help
                ok = False
                report.append(f"  could not send {command}: {exc}")
                failures.append((command, exc))
        return ok, power_off_sent

    def _clear_state(self) -> None:
        """With power off: power off, kill tasks, put every roster loco in the CSB1's table (SPEED_ZERO), stop
        every stored speed (<!>), reset the loco's momentum, free the block. Then every roster loco's last report
        must be forward e-stop within SPEED_ZERO_REPLY_S (<!> reports each loco in the table). Any failure
        aborts before power-on."""
        for command in self._plan.clear_sequence:
            try:
                self._send(command)
            except (KeyboardInterrupt, Hangup):
                raise                       # a stop signal, not a failed send: reported as the operator's stop
            except BaseException as exc:
                raise Aborted(f"could not clear leftover state ({command}: {exc}); power was not turned on") from exc
        last: Dict[int, int] = {}

        def all_stopped(line: str) -> bool:
            match = _LOCO_REPORT.match(line)
            if match:
                last[int(match.group(1))] = int(match.group(2))
            return all(last.get(cab) == ESTOP_FORWARD_BYTE for cab in SPEED_ZERO_LOCOS)

        lines = self._read_for(SPEED_ZERO_REPLY_S, stop_when=all_stopped)
        more = self._read_for(CLEAR_READ_S)        # anything still coming counts too: the LAST report decides
        for line in more:
            all_stopped(line)
        if any(line.startswith(RESTART_TEXT) for line in lines + more):
            raise Aborted("the CSB1 restarted during the clear step; power was not turned on")
        missing = [str(cab) for cab in SPEED_ZERO_LOCOS if last.get(cab) != ESTOP_FORWARD_BYTE]
        if missing:
            raise Aborted(f"the CSB1 did not report loco(s) {', '.join(missing)} stopped after <!> (the safe start); "
                          "power was not turned on")
        self._say(f"Every roster loco is stopped in the CSB1 ({', '.join(map(str, SPEED_ZERO_LOCOS))}). Track power "
                  "is still off.")

    def _drain(self, limit: int = 500) -> List[str]:
        """Every line already waiting from the CSB1, without waiting for more."""
        lines = []
        for _ in range(limit):
            line = self._t.read_line(0.0)
            if line is None:
                break
            lines.append(line)
            self._say(f"  CSB1: {line}{other_loco_note(line, self._plan.loco)}")
        return lines

    def _reserve_block(self) -> None:
        """A loco other than 6313: take the main-loop block (ROUTE 101's IFRESERVE does it only for 6313).
        DCC-EX's </ RESERVE n> is a forced reserve: it does not check whether the block is held, and it
        prints nothing when it works. Its only failure reply is <X> (an id it cannot take, or firmware
        without the command), which stops the lap here. The clear step before power-on (KILL ALL, FREE 1)
        is what makes sure no other task holds the block."""
        self._send(self._plan.reserve)
        replies = self._read_for(RESERVE_REPLY_S, stop_when=lambda line: line.startswith("<X"))
        if any(line.startswith("<X") for line in replies):
            raise Aborted(f"the CSB1 refused {self._plan.reserve} (<X>): the main-loop block was not reserved, "
                          "so the lap was not started")

    def run(self) -> str:
        """Open, clear, power on, start, watch, stop. Returns 'completed' or 'stop not confirmed', or raises.
        The stop sequence runs on every path once the port is open."""
        signals = _RunSignals(self.HANDLED_SIGNALS)
        self._run_signals = signals
        signals.install()
        try:
            self._t.open()
            self.opened = True
            try:
                return self._run_open()
            except BaseException:
                signals.ignore_all()
                self.stop()
                if self.stop_ok and self.power_off_confirmed:
                    self._say("Stopped: the stop sequence has run.")
                else:
                    self._say("The stop sequence has run, but the stop is NOT CONFIRMED.")
                raise
            finally:
                # The port is never closed without a finished stop sequence (AUD-B2-V4). A first stop signal
                # that lands in the lines above, between a failure and the signals being ignored, raises there
                # and skips stop(); its handler has by then ignored every handled signal, so this one runs.
                if self.stop_ok is None:
                    try:
                        signals.ignore_all()
                    except BaseException:
                        pass
                    self.stop()
                try:
                    self._t.close()
                except BaseException:
                    pass
        finally:
            signals.restore()

    def _power_on(self, prompt: str, typed: str) -> None:
        """Shared by the lap and the supervised drive: wait out a CSB1 restart, clear leftover state with
        power off, ask for ON, turn main-track power on and check it, then send the mute answer.
        ``prompt`` is the ON question; ``typed`` is the answer already typed after it ("" types nothing).
        Raises Aborted when a check fails."""
        boot = self._read_for(SETTLE_S)
        if any(line.startswith(RESTART_MARKERS) for line in boot):
            self.restarted_on_open = True
            self._say("The CSB1 is restarting (it restarts with track power off). Waiting for it to finish.")
            if not any(line.startswith("<p0") for line in boot):
                rest = self._read_for(RESTART_WAIT_S, stop_when=lambda line: line.startswith("<p0"))
                if not any(line.startswith("<p0") for line in rest):
                    raise Aborted("the CSB1 restarted but did not report ready (<p0>)")
        self._say("Clearing leftover tasks and speeds with track power off. The CSB1 may answer with the status "
                  f"of locos it already knows (<l N ...>); only loco {self._plan.loco} is this lap's.")
        self._clear_state()
        self._raise_if_signalled()          # never ask ON after a stop signal
        if self._ask(prompt, typed).strip() != "ON":
            raise Aborted("power-on not confirmed")
        # A CSB1 restart while ON was being typed would have forgotten the safe start: check before power-on.
        # A short read first, so start-up lines still arriving (a line only counts once it is complete) are seen.
        if any(line.startswith(RESTART_TEXT) for line in self._read_for(RESTART_SETTLE_S) + self._drain()):
            raise Aborted("the CSB1 restarted after the clear step; power was not turned on")
        self._send(POWER_ON)
        replies = self._read_for(POWER_REPLY_S, stop_when=lambda line: line.startswith("<p1"))
        if any(line.startswith(RESTART_TEXT) for line in replies):
            raise Aborted("the CSB1 restarted at power-on")
        if not any(line.startswith("<p1") for line in replies):
            raise Aborted("the CSB1 did not report track power on; the lap was not started")
        after = self._read_for(POWER_WATCH_S)
        if any(line.startswith(RESTART_TEXT) for line in after):
            raise Aborted("the CSB1 restarted at power-on")
        if any(word in line.upper() for line in replies + after for word in FAULT_WORDS):
            raise Aborted("the CSB1 reported an overload or fault after power-on")
        if main_power_lost(replies + after):
            raise Aborted("the CSB1 reported main-track power off after power-on")
        mute = self._mute if self._requested is None else self._requested   # a button press replaces the answer
        self._requested = None
        if mute is not None and self._plan.mute_function is not None:
            self._send(self._plan.mute_on if mute else self._plan.mute_off)
            self._mute = mute
            self._say(f"  Loco {self._plan.loco} sound {'muted' if mute else 'on'} (F{self._plan.mute_function}).")
            # The CSB1 answers an F8 change with an <l 6313 ...> line. Read it now, so it cannot be taken for
            # the sign that the lap started after GO.
            self._read_for(CLEAR_READ_S)

    def _run_open(self) -> str:
        self._power_on(on_prompt(self._plan.loco), "ON")
        self._raise_if_signalled()          # never ask GO after a stop signal
        if self._ask(go_prompt(self._plan.loco), "GO").strip() != "GO":
            raise Aborted("start not confirmed")
        if self._plan.reserve is not None:
            self._reserve_block()
        self._send(self._plan.start)
        evidence = f"<l {self._plan.loco} "
        started = self._read_for(START_REPLY_S, stop_when=lambda line: line.startswith(evidence)
                                 or line.startswith("<X"))
        if any(line.startswith("<X") for line in started):
            if self._plan.via_route:
                raise Aborted("the CSB1 rejected the start (<X>): is the sketch with ROUTE 101 flashed?")
            raise Aborted(f"the CSB1 rejected the start (<X>): is the sketch with SEQUENCE {LAP_SEQUENCE} flashed?")
        if not any(line.startswith(evidence) for line in started):
            if self._plan.via_route:
                raise Aborted("no sign the lap started (block 1 may be held, or the sketch is not flashed)")
            raise Aborted(f"no sign the lap started (no <l {self._plan.loco} ...> from the CSB1: is the sketch "
                          "flashed and the loco on the track?)")
        self._live = True     # the lap has started: from here a MUTE button request is sent while it is watched
        self._report_running(True)
        self._apply_mute()
        total = expected_run_s(self._lap_ms) + MARGIN_S
        self._say(f"Lap started. Watching for {total:.0f} s. Press Ctrl-C to stop the train at any time.")
        end = self._clock() + total
        next_note = self._clock() + PROGRESS_EVERY_S
        faults = FaultWatch()
        while self._clock() < end:
            self._raise_if_signalled()      # a stop signal ends the watch at once and the stop sequence runs
            lines = self._read_for(min(0.2, end - self._clock()))
            self._apply_mute()
            if any(line.startswith(RESTART_MARKERS[:2]) for line in lines):
                raise Aborted("the CSB1 restarted during the lap")
            now = self._clock()
            for line in lines:
                if faults.feed(line, now) == "fault":
                    self._say(f"  TRACK FAULT (short or overload). The CSB1 is retrying; the lap stops and track "
                              f"power is cut if it has not cleared within {faults.grace_s:.0f} s.")
            state = faults.tick(now)
            if state == "expired":
                raise Aborted(f"a short or overload on the track did not clear within {faults.grace_s:.0f} s")
            if state == "cleared":
                self._say("  Track fault cleared: back to normal for "
                          f"{faults.grace_s:.0f} s. The lap continues.")
            if now >= next_note and now < end:
                self._say(f"  {end - now:.0f} s left")
                next_note += PROGRESS_EVERY_S
        self.fault_episodes = faults.episodes + (1 if faults.since is not None else 0)
        self._say("Expected run time is over. Running the stop sequence.")
        ok = self.stop()
        if not (ok and self.power_off_confirmed):
            return "stop not confirmed"
        if self.fault_episodes:
            return f"completed after {self.fault_episodes} track fault(s) that cleared"
        return "completed"


def append_log(path: pathlib.Path, layout: str, names: Sequence[str], result: str, restarted: Optional[bool],
               wall: Callable[[], dt.datetime] = kt.utc_now, checklist: str = "typed",
               mute: Optional[bool] = None, loco: int = LAP_LOCO, clear: Optional[LoopClear] = None) -> None:
    """One line per run. ``loco=N`` is written only for a loco other than 6313, so 6313's lines are as before.
    ``clear``: the run used the D-315 named exception; the line ends with exception=D-315, the loop, who typed
    "main loop is clear" and when."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    restart = "unknown" if restarted is None else ("yes" if restarted else "no")
    other = "" if loco == LAP_LOCO else f" loco={loco}"
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(f"{kt.iso_utc(wall().replace(microsecond=0))} layout={layout} operators={'+'.join(names)}{other} "
                 f"checklist={checklist} mute={'unknown' if mute is None else ('Y' if mute else 'N')} "
                 f"result={result} csb1_restart_on_open={restart}{_exception_fields(clear)}\n")


def _exception_fields(clear: Optional[LoopClear]) -> str:
    """The run log's D-315 fields, or "" for a run that did not use the exception."""
    if clear is None:
        return ""
    by = "_".join(clear.by.split()) or "unknown"
    return (f" exception=D-315 loop={clear.loop} clear_typed_by={by} clear_typed_at={kt.iso_utc(clear.at)} "
            f'clear_typed="{clear.typed}"')
