"""Reads which loco is on the programming track, so nobody has to press R.

The CSB1 only says which loco is on the programming track when it is asked (<R>, answered <r 6313>
or <r -1>). This small service asks it, but only when that is both possible and useful:

- once each time the CSB1 port becomes free (no program has it open: not DecoderPro,
  not a KITT lap, not anything else), including at start-up;
- again, as soon as the port is free, after the CSB1 reports current on the programming track at
  power-on ("<* TRACK B NORMAL ... 41mA *>", seen passively over usbmon while another program has
  the port): something may have been put on it.

It never asks on a timer, so a loco on the programming track is not jolted every few seconds (a
decoder answers a read by pulsing its motor). A read holds the port for about a second when a decoder
answers and up to READ_TIMEOUT_S when none does, through
KITT's SerialTransport (flock, tap) opened in exclusive mode, so another program opening the port in that
time gets "port busy" instead of losing its replies. It does not read while a KITT lap, the
supervised drive, the dispatcher or the orchestrator is running. <R> is the only command it sends; the transport's
allowlist permits it (added 2026-12-09 at the owner's request).

It never runs armed by itself (audit of D-660, AUD-D2-V1). With --arm-live:

- it needs a terminal with a person at it, in a session at the layout; started at login, by a timer, with
  its input or output redirected, or from a remote session it refuses and opens nothing (D-324, D-497);
- every read needs YES typed at that terminal at that time, because each read opens the port (which can
  reset the board) and powers the programming track. Keys typed before the question are thrown away first
  (discard_typed_ahead), so a YES typed ahead never answers a later question; if they cannot be thrown away
  the answer is no. The terminal and the remote check are looked at again for every read (ReadConsole);
- the port has no default (D-545). --port must be a /dev/serial/by-id/ or /dev/kitt/ name, and before each
  open that name must lead to a ttyUSB device with the CSB1's USB id (csb1_refusal);
- when it cannot tell who holds the port (a process it may not inspect, or no /proc), the port counts as
  held (cannot_tell).

The answer goes to the KITT Link Monitor like any tapped command, and the monitor shows the loco on
the programming track in the plan.

    python3 -m services.pi_services.prog_reader --port /dev/kitt/csb1-serial     # dry run: says what it would do
    python3 -m services.pi_services.prog_reader --arm-live --once --port /dev/kitt/csb1-serial   # one read, after YES
    python3 -m services.pi_services.prog_reader --arm-live --port /dev/kitt/csb1-serial   # watches; asks before each read

Not a safety device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import argparse
import fcntl
import os
import pathlib
import re
import signal
import sys
import termios
import time
from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple

from services.pi_services import dccex_serial as dcc
from services.pi_services import link_layout as lay
from services.pi_services import link_tap as lt
from services.pi_services import link_usbmon as um
from services.pi_services import remote_session as rs
from services.utils import kitt_time as kt

# No default port (D-545): a kernel name such as /dev/ttyUSB0 can point at another board after a replug.
PORT_DIRS = ("/dev/serial/by-id/", "/dev/kitt/")   # the only places a --port name may be in
_PORT_NAME_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9_.:+-]*\Z")
_CSB1_TTY_RE = re.compile(r"\A/dev/(ttyUSB\d{1,3})\Z")   # the CSB1's CH340 adapter is a ttyUSB device
CSB1_USB_ID = um.CH340
SYS_TTY = "/sys/class/tty"
AUTOSTART_NAME = "kitt-prog-reader.desktop"       # the login autostart of earlier installs (removed from the repo)
EXIT_REFUSED = 2
READ_TIMEOUT_S = 10.0          # a read with nothing on the track takes a few seconds to give up
TICK_S = 1.0
_PROG_READ_RE = re.compile(r"^<r (-?\d{1,5})>$")
# KITT programs that may want the CSB1 port at any moment: never compete with them.
# Matched as module names (python3 -m services.pi_services.lap_scheduler), not file paths an editor has open.
_KITT_DRIVERS_RE = re.compile(rb"services\.pi_services\.(lap_scheduler|supervised_lap|supervised_drive|dispatcher|train_orchestrator)\b")
BUSY_RETRY_S = 30.0
OWN_READ_QUIET_S = 30.0        # after its own read, usbmon lines are not a reason to read again (AUD-B5-V3)


def port_setting_refusal(port: Optional[str]) -> Optional[str]:
    """Why ``port`` is not an acceptable name for the CSB1, or None. Looks at the text only."""
    if not port:
        return ("no --port: there is no default port (D-545). Give the CSB1's own name under "
                + " or ".join(PORT_DIRS))
    for folder in PORT_DIRS:
        if port.startswith(folder) and _PORT_NAME_RE.match(port[len(folder):]):
            return None
    return (f"--port {port!r} is not a name under {' or '.join(PORT_DIRS)}: a kernel name such as /dev/ttyUSB0 "
            "can be another board after a replug (D-545)")


def _resolve_link(port: str) -> Optional[str]:
    """Where the link ``port`` leads, or None when it is missing or is not a link."""
    try:
        return os.path.realpath(port) if os.path.islink(port) else None
    except OSError:
        return None


def usb_id_of_tty(name: str, sys_tty: str = SYS_TTY) -> Optional[Tuple[str, str]]:
    """(vendor, product) of the USB device behind the tty ``name``, from sysfs, or None if it cannot be read."""
    node = pathlib.Path(os.path.realpath(f"{sys_tty}/{name}/device"))
    for folder in [node, *node.parents][:8]:
        try:
            return ((folder / "idVendor").read_text().strip().lower(),
                    (folder / "idProduct").read_text().strip().lower())
        except OSError:
            continue
    return None


def count_usb(ids: Tuple[str, str] = CSB1_USB_ID, sys_usb: str = um.SYS_USB) -> Optional[int]:
    """How many attached USB devices have these vendor/product IDs, or None if sysfs cannot be listed."""
    try:
        entries = list(pathlib.Path(sys_usb).iterdir())
    except OSError:
        return None
    found = 0
    for entry in entries:
        try:
            if ((entry / "idVendor").read_text().strip().lower(),
                    (entry / "idProduct").read_text().strip().lower()) == ids:
                found += 1
        except OSError:
            continue
    return found


def csb1_refusal(port: Optional[str], resolve: Callable[[str], Optional[str]] = _resolve_link,
                 usb_id: Callable[[str], Optional[Tuple[str, str]]] = usb_id_of_tty,
                 count: Callable[[], Optional[int]] = count_usb) -> Optional[str]:
    """Why ``port`` may not be opened as the CSB1, or None. Reads links and sysfs only: nothing is opened or
    written. Checked before every open (D-545: identity before the first write).

    Not checked, because it needs the hardware: which of two EX-CSB1 (command station or booster) a /dev/kitt
    name leads to (that is the udev rule's job, keyed on the USB socket), and the board's own banner."""
    refusal = port_setting_refusal(port)
    if refusal:
        return refusal
    target = resolve(port)
    if target is None:
        return f"{port} is missing or is not a link made by udev: the CSB1 is not there under that name"
    tty = _CSB1_TTY_RE.match(target)
    if not tty:
        return f"{port} leads to {target}, not to a ttyUSB device: that is not the CSB1"
    found = usb_id(tty.group(1))
    if found != CSB1_USB_ID:
        seen = ":".join(found) if found else "unknown"
        return f"{port} leads to {target}, whose USB id is {seen}, not the CSB1's {':'.join(CSB1_USB_ID)}"
    attached = count()
    if attached is None or attached < 1:
        return f"could not count the attached USB devices with the CSB1's id: cannot tell that {port} is the CSB1"
    if attached > 1 and not port.startswith("/dev/kitt/"):
        return (f"{attached} USB devices with the CSB1's id are attached and they carry no serial number, so "
                f"{port} cannot tell them apart: use the /dev/kitt name made by a udev rule for the CSB1's USB "
                "socket (D-545)")
    return None


def cannot_tell(dev: str, proc_root: str = "/proc") -> Optional[str]:
    """Why it is not known who holds ``dev`` or whether a KITT driver runs, or None when every process could
    be inspected. A process that has gone is not a holder; one that may not be inspected could be (a process
    of root or of another account). Unknown counts as held (AUD-B1-04, AUD-B6-08, AUD-B7-V1)."""
    try:
        entries = [e for e in os.listdir(proc_root) if e.isdigit() and int(e) != os.getpid()]
    except OSError as exc:
        return f"could not list {proc_root} ({exc.__class__.__name__}): cannot tell who holds {dev}"
    hidden = []
    for entry in entries:
        try:
            for fd in os.listdir(f"{proc_root}/{entry}/fd"):
                try:
                    os.readlink(f"{proc_root}/{entry}/fd/{fd}")
                except FileNotFoundError:
                    continue                      # that descriptor was closed meanwhile
            with open(f"{proc_root}/{entry}/cmdline", "rb") as f:
                f.read(1)
        except (FileNotFoundError, ProcessLookupError):
            continue                              # the process has gone
        except OSError:
            hidden.append(entry)
    if hidden:
        return (f"{len(hidden)} process(es) could not be inspected (pid {', '.join(hidden[:5])}"
                + (", ..." if len(hidden) > 5 else "") + f"): cannot tell who holds {dev}")
    return None


def _is_tty(stream) -> bool:
    try:
        return bool(stream.isatty())
    except Exception:
        return False


def console_refusal(stdin, stdout, remote: Callable[[], Optional[str]] = rs.remote_reason) -> Optional[str]:
    """Why this session may not arm, or None. Armed needs a person at its console in this session (D-324)."""
    if not (_is_tty(stdin) and _is_tty(stdout)):
        return ("--arm-live needs a terminal with a person at it (D-324): it does not arm when started at login, "
                "by a timer or a service, or with its input or output redirected")
    reason = remote()
    if reason:
        return f"--arm-live does not arm from a remote session ({reason}) under D-497: run it at the layout"
    return None


def discard_typed_ahead(stdin=None, termios_mod=None) -> Optional[str]:
    """Throws away what was typed at the terminal and not read yet (tcflush TCIFLUSH): whole lines and a line
    not ended with Enter. Returns None when that was done, or why it could not be done. A terminal keeps a
    line typed ahead until the program next reads, so without this a YES typed during one read would answer
    the question for a later one, with nobody there (D-324: the YES is typed at that time)."""
    try:
        t = termios if termios_mod is None else termios_mod
        stream = sys.stdin if stdin is None else stdin
        t.tcflush(stream.fileno(), t.TCIFLUSH)
    except Exception as exc:  # noqa: BLE001 - any failure means the keys may still be there: the answer is no
        return f"{type(exc).__name__}: {exc}" if str(exc) else type(exc).__name__
    return None


def ask_yes(why: str, port: str, ask: Optional[Callable[[str], str]] = None, say: Callable[[str], None] = print,
            flush: Optional[Callable[[], Optional[str]]] = None) -> bool:
    """One typed YES for one read, at this console, now (D-324). Anything else, or no answer, is no.
    Keys typed before the question are thrown away first; if that fails, nothing is asked and the answer is no."""
    try:
        say(f"A read is due ({why}). It opens {port}, which can reset the board, and sends <R>, which powers the "
            "programming track; a decoder there pulses its motor. Answer YES only if you are at the layout, power "
            "is allowed today (D-215, D-451) and no lap or drive has just ended without power off confirmed.")
        failed = (flush or discard_typed_ahead)()       # immediately before the question, after its text
        if failed:
            say(f"could not throw away keys typed before this question ({failed}): not asked, so the answer is no")
            return False
        return (ask or input)("Type YES to read now, anything else to skip: ").strip() == "YES"
    except (EOFError, KeyboardInterrupt, OSError):
        return False


class ReadConsole:
    """The armed reader's console: the yes for each read, and the stop signals.

    The checks made once at start (a terminal, not a remote session) are made again for every read, before the
    question and after the answer: the watcher can sit for days, and a screen-sharing server started after it
    armed would let someone who is not at the layout type the YES (D-496, D-497).

    on_signal() is the handler for Ctrl-C, SIGTERM and SIGHUP. It sets ``stop``; while a question is open it
    also raises KeyboardInterrupt, which ends the question as a no. Without that, Python goes back to waiting
    for the line after the handler returns, and the program stays at a live question that looks stopped."""

    def __init__(self, port: str, say: Callable[[str], None], refusal: Callable[[], Optional[str]],
                 ask: Optional[Callable[[str], str]] = None,
                 flush: Optional[Callable[[], Optional[str]]] = None) -> None:
        self._port = port
        self._say = say
        self._refusal = refusal       # why this session may not arm now, or None (console_refusal)
        self._ask = ask
        self._flush = flush
        self._asking = False
        self.stop = False

    def on_signal(self, *_) -> None:
        self.stop = True
        if self._asking:
            raise KeyboardInterrupt

    def confirm(self, why: str) -> bool:
        """A person's yes for this one read. No when the session may not arm any more, when the answer is not
        YES, or when a stop was asked for at any time up to the end of the answer."""
        try:
            self._asking = True
            try:
                refusal = self._refusal()
                if refusal:
                    self._say(f"not asking: {refusal}")
                    return False
                if not ask_yes(why, self._port, ask=self._ask, say=self._say, flush=self._flush):
                    return False
                refusal = self._refusal()        # the answer took time: look again
                if refusal:
                    self._say(f"that YES does not count: {refusal}")
                    return False
            finally:
                self._asking = False
        except KeyboardInterrupt:
            return False
        if self.stop:
            self._say("stopping: that YES is not used")
            return False
        return True


def leftover_autostart(environ=os.environ) -> Optional[str]:
    """The path of an earlier install's login autostart entry, if it is still there. It is not removed here."""
    base = environ.get("XDG_CONFIG_HOME") or os.path.join(environ.get("HOME", ""), ".config")
    path = os.path.join(base, "autostart", AUTOSTART_NAME)
    return path if os.path.exists(path) else None


def port_holders(dev: str, proc_root: str = "/proc") -> List[str]:
    """Names of the programs that have ``dev`` open (from /proc/<pid>/fd links; the device is not opened)."""
    targets = {dev, os.path.realpath(dev)}
    names = []
    for entry in _pids(proc_root):
        try:
            fds = os.listdir(f"{proc_root}/{entry}/fd")
        except OSError:
            continue
        for fd in fds:
            try:
                if os.readlink(f"{proc_root}/{entry}/fd/{fd}") in targets:
                    names.append(_comm(proc_root, entry))
                    break
            except OSError:
                continue
    return names


def kitt_driver_running(proc_root: str = "/proc") -> bool:
    for entry in _pids(proc_root):
        try:
            with open(f"{proc_root}/{entry}/cmdline", "rb") as f:
                if _KITT_DRIVERS_RE.search(f.read(4096)):
                    return True
        except OSError:
            continue
    return False


def _pids(proc_root: str) -> List[str]:
    try:
        return [e for e in os.listdir(proc_root) if e.isdigit() and int(e) != os.getpid()]
    except OSError:
        return []


def _comm(proc_root: str, pid: str) -> str:
    try:
        with open(f"{proc_root}/{pid}/comm") as f:
            return f.read().strip() or pid
    except OSError:
        return pid


@dataclass
class ReadResult:
    ts: float                   # time.monotonic() when the read ended (UL6; not a wall time)
    cab: Optional[int]          # None: no answer in time
    why: str


class ProgReader:
    """Decides when to read and does it. Everything outside is injected so it is tested without a CSB1."""

    def __init__(self, prog: lay.ProgConfig, open_transport: Callable[[], object],
                 holders: Callable[[], List[str]], drivers: Callable[[], bool], usb=None,
                 clock: Callable[[], float] = time.monotonic, say: Callable[[str], None] = print, *,
                 confirm: Callable[[str], bool], identity: Callable[[], Optional[str]],
                 unknown: Callable[[], Optional[str]]) -> None:
        self._confirm = confirm       # a person's yes for this one read (D-324); no default: never assumed
        self._identity = identity     # why the port is not the CSB1, or None (D-545)
        self._unknown = unknown       # why it cannot tell who holds the port, or None
        self._blocked = ""            # the last reason said, so it is said once and not every tick
        self._quiet_until = 0.0       # usbmon lines until then come from its own read
        self.prog = prog
        self.track = prog.track
        self._open_transport = open_transport
        self._holders = holders
        self._drivers = drivers
        self._usb = usb
        self._clock = clock
        self._say = say
        self.was_free: Optional[bool] = None
        self.pending = ""            # why a read is due once the port is free ("" = none)
        self.results: List[ReadResult] = []
        self._retry_after = 0.0       # after finding the port busy, wait before trying again

    def watch(self, line: str) -> None:
        """A line the CSB1 sent to another program (from usbmon)."""
        mode = lay._TRACK_MODE_RE.match(line)
        if mode:
            if mode.group(2) == "PROG":
                self.track = mode.group(1)
            return
        current = lay._TRACK_CURRENT_RE.match(line)
        if current and current.group(1) == self.track and int(current.group(2)) >= self.prog.min_ma:
            self.pending = f"track {self.track} drew {current.group(2)} mA at power-on"
        elif _PROG_READ_RE.match(line):
            self.pending = ""        # another program just read it; nothing new to learn

    def tick(self) -> Optional[ReadResult]:
        now = self._clock()
        if self._usb is not None:
            for _, direction, line in self._usb.drain(now):
                if direction == "rx" and now >= self._quiet_until:
                    self.watch(line)
        if now < self._retry_after:
            return None
        blocked = self._why_not()
        if blocked and blocked != self._blocked:
            self._say(f"not reading: {blocked}")
        self._blocked = blocked
        free = not blocked
        why = ""
        if free and not self.was_free:
            why = "the port became free" if self.was_free is not None else "start-up, port free"
        elif free and self.pending:
            why = self.pending
        self.was_free = free
        if not why:
            return None
        if self.pending and why != self.pending:
            why = f"{why}; {self.pending}"
        if not self._confirm(why):
            self._say("no YES at the console: not read")
            self.pending = ""
            return None
        blocked = self._why_not()        # the answer took time: look again before the port is opened
        if blocked:
            self._say(f"not reading: {blocked}")
            self._blocked = blocked
            self.was_free = False
            return None
        result = self.read(why)
        if result is not None:
            self.pending = ""
        return result

    def _why_not(self) -> str:
        """Why the port must be left alone now ("" = free, known to be the CSB1, and nothing unknown)."""
        holders = self._holders()
        if holders:
            return f"the port is held by {', '.join(sorted(set(holders)))}"
        unknown = self._unknown()
        if unknown:
            return unknown
        if self._drivers():
            return "a KITT lap, drive, dispatcher or orchestrator is running"
        return self._identity() or ""

    def read(self, why: str) -> Optional[ReadResult]:
        """One <R>. Returns None when the port turned out to be busy (the read stays due)."""
        refusal = self._identity()
        if refusal:
            self._say(f"not read: {refusal}")
            self.was_free = False
            self._retry_after = self._clock() + BUSY_RETRY_S
            return None
        # Said before the port is opened: with no line after YES, a person types YES again (N275-1).
        self._say(f"reading now ({why}): this takes up to {READ_TIMEOUT_S:.0f} s. Do not type; anything typed "
                  "before the next question is thrown away.")
        transport = self._open_transport()
        try:
            transport.open()
        except (OSError, dcc.TransportError) as exc:
            self._say(f"port busy, will read when it is free ({exc})")
            self.was_free = False
            self._retry_after = self._clock() + BUSY_RETRY_S
            return None
        try:
            transport.send_command(dcc.format_read_loco())
            deadline = self._clock() + READ_TIMEOUT_S
            cab = None
            while cab is None:
                remaining = deadline - self._clock()
                if remaining <= 0:
                    break
                line = transport.read_line(remaining)
                if line is None:
                    break
                match = _PROG_READ_RE.match(line)
                if match:
                    cab = int(match.group(1))
        except dcc.TransportError as exc:
            self._say(f"read failed: {exc}")
            cab = None
        finally:
            transport.close()
        self._quiet_until = self._clock() + OWN_READ_QUIET_S
        result = ReadResult(self._clock(), cab, why)
        self.results.append(result)
        if cab is None:
            self._say(f"read ({why}): no answer within {READ_TIMEOUT_S:.0f} s")
        elif cab > 0:
            self._say(f"read ({why}): loco {cab} is on the programming track")
        else:
            self._say(f"read ({why}): nothing answered, the programming track looks empty")
        return result


def _single_instance() -> Optional[int]:
    """Hold a lock so only one reader runs. Returns the lock fd, or None if another reader runs."""
    path = pathlib.Path(lt.default_socket_path()).with_name("kitt-prog-reader.lock")
    fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_CLOEXEC, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        os.close(fd)
        return None
    return fd


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--arm-live", action="store_true",
                   help="really open the CSB1 port and send <R>, after YES typed at this terminal for each read")
    p.add_argument("--once", action="store_true", help="read once now if the port is free, then exit")
    p.add_argument("--port", default=None,
                   help="the CSB1's name under /dev/serial/by-id/ or /dev/kitt/ (no default; never /dev/ttyUSB0)")
    p.add_argument("--layout", default=str(lay.DEFAULT_LAYOUT), help="layout folder with diagram.toml [prog]")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        diagram = lay.load_layout(args.layout)
    except lay.LayoutError as exc:
        print(f"{args.layout}: {exc}", file=sys.stderr)
        return 2
    if diagram.prog is None:
        print(f"{args.layout}: diagram.toml has no [prog] table; nothing to read", file=sys.stderr)
        return 2

    def say(text: str) -> None:
        print(time.strftime("%H:%M:%SZ ", time.gmtime()) + text, flush=True)   # UTC (D-358)

    print(f"Times are UTC ({kt.VANCOUVER_REF} for reference).", flush=True)    # D-383

    leftover = leftover_autostart()
    if leftover:
        say(f"an old login autostart is still installed: delete {leftover}. It can no longer arm the reader.")

    if not args.arm_live:
        refusal = csb1_refusal(args.port)
        if refusal:
            say(f"dry run (no --arm-live): --arm-live would refuse: {refusal}. Nothing was opened.")
            return 0
        holders = port_holders(args.port)
        unknown = cannot_tell(args.port)
        state = f"held by {', '.join(holders)}" if holders else f"not known to be free ({unknown})" if unknown else "free"
        say(f"dry run (no --arm-live): port {args.port} {state}"
            + ("; a KITT lap/dispatcher is running" if kitt_driver_running() else "")
            + f". Would ask for YES, then send <R>, when free. Nothing was opened.")
        return 0

    refusal = console_refusal(sys.stdin, sys.stdout) or csb1_refusal(args.port)
    if refusal:
        say(f"refused: {refusal}. Nothing was opened or sent.")
        return EXIT_REFUSED

    lock = _single_instance()
    if lock is None:
        say("another prog_reader is already running")
        return 0

    def open_transport():
        return dcc.SerialTransport(args.port, 115200, command_timeout_s=2.0, arm_live=True, exclusive=True,
                                   tap=lt.LinkTap("csb1", program="prog_reader"))

    console = ReadConsole(args.port, say, lambda: console_refusal(sys.stdin, sys.stdout))
    reader = ProgReader(diagram.prog, open_transport, lambda: port_holders(args.port), kitt_driver_running,
                        usb=None if args.once else um.UsbmonCapture(), say=say, confirm=console.confirm,
                        identity=lambda: csb1_refusal(args.port), unknown=lambda: cannot_tell(args.port))
    if args.once:
        reader.tick()
        return 0
    for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(sig, console.on_signal)
    say(f"watching {args.port}: asks for YES when the port is free, and after power-on current on the PROG track")
    while not console.stop:
        reader.tick()
        if console.stop:
            break
        time.sleep(TICK_S)
    return 0


if __name__ == "__main__":
    sys.exit(main())
