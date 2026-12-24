"""Tests for prog_reader: when it reads the programming track, and that it sends only <R>.

No CSB1 and no serial port: the transport, the port holders and usbmon are fakes.
"""

import os
import tempfile
import time
import unittest

from services.pi_services import dccex_serial as dcc
from services.pi_services import link_layout as lay
from services.pi_services import prog_reader as pr


class FakeTransport:
    def __init__(self, replies, busy=False):
        self.replies = list(replies)
        self.busy = busy
        self.sent, self.opened, self.closed = [], 0, 0

    def open(self):
        if self.busy:
            raise BlockingIOError(11, "Resource temporarily unavailable")
        self.opened += 1

    def send_command(self, command):
        dcc.check_allowed(command)
        self.sent.append(command)

    def read_line(self, timeout):
        return self.replies.pop(0) if self.replies else None

    def close(self):
        self.closed += 1


class FakeUsb:
    def __init__(self):
        self.lines = []

    def drain(self, now):
        out, self.lines = [(now, "rx", line) for line in self.lines], []
        return out


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


class ReaderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.holders = []
        self.drivers = False
        self.transports = []
        self.replies = ["<p1>", "<r 6313>"]
        self.busy = False
        self.usb = FakeUsb()
        self.clock = Clock()
        self.said = []
        self.yes = True                 # what the person at the console answers
        self.asked = []
        self.not_csb1 = None            # why the port is not the CSB1 (None: it is)
        self.unknown = None             # why it cannot tell who holds the port (None: it can)
        self.reader = pr.ProgReader(lay.ProgConfig("B", 10), self.make, lambda: list(self.holders),
                                    lambda: self.drivers, usb=self.usb, clock=self.clock, say=self.said.append,
                                    confirm=self.confirm, identity=lambda: self.not_csb1,
                                    unknown=lambda: self.unknown)

    def confirm(self, why):
        self.asked.append(why)
        return self.yes

    def make(self):
        t = FakeTransport(self.replies, self.busy)
        self.transports.append(t)
        return t

    def tick(self, seconds=1.0):
        self.clock.t += seconds
        return self.reader.tick()

    def test_reads_once_at_start_when_the_port_is_free_and_not_again(self) -> None:
        result = self.tick()
        self.assertEqual((result.cab, result.why), (6313, "start-up, port free"))
        self.assertEqual(self.transports[0].sent, ["<R>"])
        self.assertEqual((self.transports[0].opened, self.transports[0].closed), (1, 1))
        for _ in range(30):                      # no timer: nothing more while nothing changes
            self.assertIsNone(self.tick())
        self.assertEqual(len(self.transports), 1)

    def test_never_while_another_program_or_a_kitt_lap_has_the_port(self) -> None:
        self.holders = ["chromium"]
        for _ in range(5):
            self.assertIsNone(self.tick())
        self.holders, self.drivers = [], True
        self.assertIsNone(self.tick())
        self.assertEqual(self.transports, [])
        self.drivers = False
        self.assertEqual(self.tick().why, "the port became free")    # the throttle disconnected

    def test_power_on_current_while_the_throttle_holds_the_port_makes_a_read_due(self) -> None:
        self.tick()                               # start-up read
        self.holders = ["chromium"]
        self.tick(pr.OWN_READ_QUIET_S)            # past the quiet time after its own read
        self.usb.lines = ["<= B PROG>", "<* TRACK B ALERT  803mA *>", "<* TRACK B NORMAL (after 20msec/20msec) 41mA *>"]
        self.assertIsNone(self.tick())            # due, but the port is held
        self.assertEqual(self.reader.pending, "track B drew 41 mA at power-on")
        self.replies[:] = ["<r 4014>"]
        self.holders = []
        result = self.tick()
        self.assertEqual(result.cab, 4014)
        self.assertIn("41 mA", result.why)
        self.assertEqual(self.reader.pending, "")

    def test_low_current_or_another_track_or_someone_elses_read_is_not_a_reason(self) -> None:
        self.tick()
        self.usb.lines = ["<* TRACK B NORMAL (after 20msec/20msec) 3mA *>", "<* TRACK A NORMAL (after 20msec/20msec) 80mA *>"]
        self.assertIsNone(self.tick(pr.OWN_READ_QUIET_S))
        self.usb.lines = ["<* TRACK B NORMAL (after 20msec/20msec) 41mA *>", "<r 6313>"]
        self.holders = ["chromium"]
        self.tick()
        self.assertEqual(self.reader.pending, "")

    # ---- the audit of D-660: a person's yes, unknown holders, identity, its own read ----

    def test_no_read_without_yes_at_the_console_and_it_does_not_ask_again(self) -> None:
        self.yes = False                          # D-324: each read needs a yes typed then
        self.assertIsNone(self.tick())
        self.assertEqual(self.asked, ["start-up, port free"])
        self.assertEqual(self.transports, [])     # nothing was opened
        self.assertIn("no YES", self.said[-1])
        for _ in range(40):
            self.assertIsNone(self.tick())
        self.assertEqual(len(self.asked), 1)      # not asked on a timer

    def test_every_read_asks_again(self) -> None:
        self.tick()
        self.holders = ["chromium"]
        self.tick()
        self.holders = []
        self.tick()
        self.assertEqual(self.asked, ["start-up, port free", "the port became free"])
        self.assertEqual(len(self.transports), 2)

    def test_the_port_is_looked_at_again_after_the_yes(self) -> None:
        def slow_yes(why):
            self.holders = ["decoderpro"]         # another program took the port while the person typed
            return True

        self.reader._confirm = slow_yes
        self.assertIsNone(self.tick())
        self.assertEqual(self.transports, [])
        self.assertIn("decoderpro", self.said[-1])

    def test_unknown_holder_counts_as_held(self) -> None:
        self.unknown = "1 process(es) could not be inspected (pid 77): cannot tell who holds the port"
        for _ in range(5):
            self.assertIsNone(self.tick())
        self.assertEqual((self.transports, self.asked), ([], []))
        self.assertEqual(len([s for s in self.said if "could not be inspected" in s]), 1)   # said once
        self.unknown = None
        self.assertEqual(self.tick().why, "the port became free")

    def test_a_port_that_is_not_the_csb1_is_never_opened(self) -> None:
        self.not_csb1 = "/dev/kitt/csb1-serial leads to /dev/ttyACM0"
        self.assertIsNone(self.tick())
        self.assertEqual((self.transports, self.asked), ([], []))
        self.not_csb1 = None
        self.reader._confirm = lambda why: setattr(self, "not_csb1", "replugged") or True
        self.assertIsNone(self.tick())            # the link changed while the person typed
        self.assertEqual(self.transports, [])

    def test_identity_is_checked_in_read_itself_before_the_open(self) -> None:
        self.not_csb1 = "not the CSB1"
        self.assertIsNone(self.reader.read("asked directly"))
        self.assertEqual(self.transports, [])
        self.assertIn("not read: not the CSB1", self.said)

    def test_its_own_read_does_not_make_another_read_due(self) -> None:
        usb = self.usb                            # AUD-B5-V3: the read powers the PROG output; no <r> comes back

        class Powering(FakeTransport):
            def send_command(self, command):
                super().send_command(command)
                usb.lines.append("<* TRACK B NORMAL (after 20msec/20msec) 41mA *>")

        def make():
            t = Powering([])
            self.transports.append(t)
            return t

        self.reader._open_transport = make
        self.assertIsNone(self.tick().cab)
        for _ in range(60):
            self.assertIsNone(self.tick())
        self.assertEqual(len(self.transports), 1)
        self.assertEqual(self.reader.pending, "")

    def test_busy_port_backs_off_and_no_answer_is_reported(self) -> None:
        self.busy = True
        self.assertIsNone(self.tick())
        self.assertIn("port busy", self.said[-1])
        self.busy = False
        for _ in range(10):
            self.assertIsNone(self.tick())        # waits BUSY_RETRY_S before trying again
        self.replies[:] = []
        result = self.tick(pr.BUSY_RETRY_S)
        self.assertIsNone(result.cab)
        self.assertIn("no answer", self.said[-1])

    def test_the_read_gives_up_at_the_deadline_even_if_other_lines_keep_coming(self) -> None:
        clock = self.clock

        class Chatty(FakeTransport):
            def read_line(self, timeout):
                clock.t += 4.0                    # each line takes 4 s, none is an <r ...> answer
                return "<p1>"

        self.make = lambda: Chatty([])            # noqa: E731
        self.reader._open_transport = self.make
        result = self.tick()
        self.assertIsNone(result.cab)
        self.assertIn("no answer", self.said[-1])

    def test_a_transport_error_is_reported_and_the_port_is_closed(self) -> None:
        transports = self.transports

        class Failing(FakeTransport):
            def send_command(self, command):
                raise dcc.TransportError("write failed")

        def make():
            t = Failing([])
            transports.append(t)
            return t

        self.reader._open_transport = make
        result = self.tick()
        self.assertIsNone(result.cab)
        self.assertIn("read failed: write failed", self.said)
        self.assertEqual(transports[0].closed, 1)

    def test_r_minus_one_means_the_programming_track_looks_empty(self) -> None:
        self.replies[:] = ["<r -1>"]
        result = self.tick()
        self.assertEqual(result.cab, -1)
        self.assertIn("looks empty", self.said[-1])

    def test_a_prog_change_in_watch_moves_the_watched_track(self) -> None:
        self.tick()
        self.reader.watch("<= A PROG>")
        self.assertEqual(self.reader.track, "A")
        self.reader.watch("<= B MAIN>")           # a MAIN assignment never moves it
        self.assertEqual(self.reader.track, "A")
        self.reader.watch("<* TRACK B NORMAL (after 20msec/20msec) 41mA *>")
        self.assertEqual(self.reader.pending, "")  # B is no longer the programming track
        self.reader.watch("<* TRACK A NORMAL (after 20msec/20msec) 41mA *>")
        self.assertEqual(self.reader.pending, "track A drew 41 mA at power-on")

    def test_dry_run_opens_nothing(self) -> None:
        import contextlib
        import io

        real_open = os.open

        def guarded(path, *a, **kw):
            if str(path).startswith("/dev"):
                raise AssertionError(f"dry run opened {path}")
            return real_open(path, *a, **kw)

        out = io.StringIO()
        with unittest.mock.patch.object(os, "open", guarded), contextlib.redirect_stdout(out):
            self.assertEqual(pr.main(["--port", "/nonexistent/ttyKITT"]), 0)
        self.assertIn("Nothing was opened", out.getvalue())


class HelperTests(unittest.TestCase):
    def test_holders_and_drivers_from_a_fake_proc(self) -> None:
        with tempfile.TemporaryDirectory() as proc:
            os.makedirs(f"{proc}/300/fd")
            with open(f"{proc}/300/comm", "w") as f:
                f.write("chromium\n")
            os.symlink("/nonexistent/ttyKITT", f"{proc}/300/fd/7")
            os.makedirs(f"{proc}/400/fd")
            with open(f"{proc}/400/cmdline", "wb") as f:
                f.write(b"nano\0services/pi_services/lap_scheduler.py\0")     # an editor: not a lap
            self.assertEqual(pr.port_holders("/nonexistent/ttyKITT", proc), ["chromium"])
            self.assertFalse(pr.kitt_driver_running(proc))
            with open(f"{proc}/400/cmdline", "wb") as f:
                f.write(b"python3\0-m\0services.pi_services.lap_scheduler\0supervised\0")
            self.assertTrue(pr.kitt_driver_running(proc))

    def test_a_starting_supervised_drive_counts_as_a_driver(self) -> None:
        with tempfile.TemporaryDirectory() as proc:
            os.makedirs(f"{proc}/500")
            with open(f"{proc}/500/cmdline", "wb") as f:
                f.write(b"python3\0-m\0services.pi_services.supervised_drive\0--arm-live\0")
            self.assertTrue(pr.kitt_driver_running(proc))


import unittest.mock  # noqa: E402  (used by the dry-run test)


class ExclusiveOpenTests(unittest.TestCase):
    """SerialTransport(exclusive=True) sets TIOCEXCL after the flock; the default does not. Mocked: no device."""

    def _open(self, exclusive):
        import termios

        calls = []
        attrs = [0, 0, 0, 0, 0, 0, [0] * 32]
        with unittest.mock.patch.object(dcc.os, "open", lambda *a, **k: 99), \
                unittest.mock.patch.object(dcc.fcntl, "flock", lambda *a: calls.append("flock")), \
                unittest.mock.patch.object(dcc.fcntl, "ioctl", lambda fd, req, *a: calls.append(("ioctl", req))), \
                unittest.mock.patch.object(termios, "tcgetattr", lambda fd: attrs), \
                unittest.mock.patch.object(termios, "tcsetattr", lambda *a: None), \
                unittest.mock.patch.object(termios, "tcflush", lambda *a: None):
            t = dcc.SerialTransport("/nonexistent/ttyKITT", arm_live=True, exclusive=exclusive)
            t._open_device()
        return calls

    def test_exclusive_only_when_asked(self) -> None:
        import termios

        self.assertEqual(self._open(True), ["flock", ("ioctl", termios.TIOCEXCL)])
        self.assertEqual(self._open(False), ["flock"])


class SingleInstanceTests(unittest.TestCase):
    def test_a_second_reader_does_not_get_the_lock(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sock = os.path.join(tmp, "link.sock")
            with unittest.mock.patch.object(pr.lt, "default_socket_path", lambda: sock):
                first = pr._single_instance()
                try:
                    self.assertIsNotNone(first)
                    self.assertIsNone(pr._single_instance())
                finally:
                    os.close(first)
                again = pr._single_instance()      # free again once the first holder is gone
                self.assertIsNotNone(again)
                os.close(again)


class MainFlagTests(unittest.TestCase):
    """--arm-live and --once, with the transport, the lock and the proc scan replaced: no port is opened."""

    PORT = "/dev/kitt/csb1-serial"

    def _run(self, argv, holders=(), driver=False, console=None, not_csb1=None, unknown=None, answer="YES"):
        import contextlib
        import io

        transports = []
        self.prompts = []

        def typed(prompt):
            self.prompts.append(prompt)
            return answer

        class Transport(FakeTransport):
            def __init__(self, *a, **k):
                super().__init__(["<r 6313>"])
                transports.append((a, k))

        out = io.StringIO()
        with unittest.mock.patch.object(pr.dcc, "SerialTransport", Transport), \
                unittest.mock.patch.object(pr, "_single_instance", lambda: 99), \
                unittest.mock.patch.object(pr, "port_holders", lambda dev: list(holders)), \
                unittest.mock.patch.object(pr, "kitt_driver_running", lambda: driver), \
                unittest.mock.patch.object(pr, "console_refusal", lambda *a, **k: console), \
                unittest.mock.patch.object(pr, "csb1_refusal", lambda port: not_csb1), \
                unittest.mock.patch.object(pr, "cannot_tell", lambda dev: unknown), \
                unittest.mock.patch.object(pr, "leftover_autostart", lambda: None), \
                unittest.mock.patch("builtins.input", typed), \
                contextlib.redirect_stdout(out):
            code = pr.main(argv)
        return code, out.getvalue(), transports

    def test_arm_live_once_reads_when_the_port_is_free(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT])
        self.assertEqual(code, 0)
        self.assertEqual(len(transports), 1)
        self.assertEqual(transports[0][0][0], self.PORT)
        self.assertTrue(transports[0][1]["arm_live"])
        self.assertIn("loco 6313", out)
        self.assertEqual(len(self.prompts), 1)    # the person was asked first
        self.assertLess(out.index("A read is due"), out.index("loco 6313"))

    def test_arm_live_once_does_not_read_without_a_typed_yes(self) -> None:
        for answer in ("", "y", "yes", "no", "YES please"):
            code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT], answer=answer)
            self.assertEqual((code, transports), (0, []), answer)
            self.assertIn("no YES", out)

    def test_arm_live_refuses_without_a_person_at_its_console(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT],
                                          console="--arm-live needs a terminal with a person at it (D-324)")
        self.assertEqual((code, transports, self.prompts), (pr.EXIT_REFUSED, [], []))
        self.assertIn("refused: --arm-live needs a terminal", out)
        self.assertIn("Nothing was opened or sent", out)

    def test_arm_live_refuses_a_port_that_is_not_the_csb1(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT], not_csb1="not the CSB1")
        self.assertEqual((code, transports, self.prompts), (pr.EXIT_REFUSED, [], []))

    def test_arm_live_once_leaves_the_port_alone_when_it_cannot_tell_who_holds_it(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT],
                                          unknown="2 process(es) could not be inspected")
        self.assertEqual((transports, self.prompts), ([], []))
        self.assertIn("not reading: 2 process(es) could not be inspected", out)

    def test_arm_live_once_leaves_a_held_port_alone(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT],
                                          holders=["chromium"])
        self.assertEqual(code, 0)
        self.assertEqual(transports, [])

    def test_arm_live_once_leaves_the_port_alone_while_a_drive_runs(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", self.PORT], driver=True)
        self.assertEqual(transports, [])

    def test_a_second_reader_exits_without_reading(self) -> None:
        with unittest.mock.patch.object(pr, "_single_instance", lambda: None), \
                unittest.mock.patch.object(pr, "console_refusal", lambda *a, **k: None), \
                unittest.mock.patch.object(pr, "csb1_refusal", lambda port: None):
            import contextlib
            import io

            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(pr.main(["--arm-live", "--once", "--port", self.PORT]), 0)
            self.assertIn("already running", out.getvalue())


class UnattendedStartTests(unittest.TestCase):
    """Nothing starts the reader armed with nobody there (AUD-D2-V1, AUD-B7-05). The real checks, not patched:
    only the transport is a fake, and it must never be built."""

    def _main(self, argv, stdin=None, stdout_tty=False):
        import contextlib
        import io

        class Out(io.StringIO):
            def isatty(self):
                return stdout_tty

        built = []
        out = Out()
        with unittest.mock.patch.object(pr.dcc, "SerialTransport", lambda *a, **k: built.append(a)), \
                unittest.mock.patch.object(pr, "_single_instance", lambda: 99), \
                unittest.mock.patch.object(pr, "leftover_autostart", lambda: None), \
                unittest.mock.patch.object(pr.sys, "stdin", stdin if stdin is not None else io.StringIO("YES\n")), \
                contextlib.redirect_stdout(out):
            code = pr.main(argv)
        return code, out.getvalue(), built

    def test_the_old_autostart_command_line_refuses(self) -> None:
        # What an entry left in ~/.config/autostart by an earlier install runs: no terminal, output to a log.
        code, out, built = self._main(["--arm-live"])
        self.assertEqual((code, built), (pr.EXIT_REFUSED, []))
        self.assertIn("needs a terminal with a person at it (D-324)", out)

    def test_a_piped_yes_is_not_a_person(self) -> None:
        code, out, built = self._main(["--arm-live", "--once", "--port", "/dev/kitt/csb1-serial"])
        self.assertEqual((code, built), (pr.EXIT_REFUSED, []))

    def test_console_refusal(self) -> None:
        class Tty:
            def __init__(self, tty):
                self.tty = tty

            def isatty(self):
                return self.tty

        local = lambda: None                      # noqa: E731
        self.assertIsNone(pr.console_refusal(Tty(True), Tty(True), remote=local))
        self.assertIn("D-324", pr.console_refusal(Tty(False), Tty(True), remote=local))
        self.assertIn("D-324", pr.console_refusal(Tty(True), Tty(False), remote=local))
        self.assertIn("D-324", pr.console_refusal(object(), Tty(True), remote=local))
        self.assertIn("D-497", pr.console_refusal(Tty(True), Tty(True), remote=lambda: "SSH_CONNECTION is set"))

    def test_ask_yes_takes_only_YES(self) -> None:
        said = []
        self.assertTrue(pr.ask_yes("why", "/dev/kitt/csb1-serial", ask=lambda p: " YES ", say=said.append))
        self.assertIn("powers the programming track", said[0])
        for answer in ("yes", "Y", "", "YES!", "NO"):
            self.assertFalse(pr.ask_yes("why", "p", ask=lambda p: answer, say=said.append), answer)

        def gone(prompt):
            raise EOFError

        self.assertFalse(pr.ask_yes("why", "p", ask=gone, say=said.append))

    def test_no_file_in_the_repo_starts_it_armed(self) -> None:
        import pathlib

        root = pathlib.Path(__file__).resolve().parents[2]
        self.assertFalse((root / "deploy" / "link-monitor" / pr.AUTOSTART_NAME).exists())
        for path in (root / "deploy").rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
                self.assertFalse("prog_reader" in text and "--arm-live" in text, f"{path} starts prog_reader armed")
                self.assertFalse("prog_reader" in text and "autostart" in text, f"{path} autostarts prog_reader")

    def test_a_leftover_autostart_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as home:
            self.assertIsNone(pr.leftover_autostart({"HOME": home}))
            os.makedirs(os.path.join(home, ".config", "autostart"))
            entry = os.path.join(home, ".config", "autostart", pr.AUTOSTART_NAME)
            with open(entry, "w") as f:
                f.write("[Desktop Entry]\n")
            self.assertEqual(pr.leftover_autostart({"HOME": home}), entry)
            self.assertIsNone(pr.leftover_autostart({"HOME": home, "XDG_CONFIG_HOME": os.path.join(home, "x")}))


class PortIdentityTests(unittest.TestCase):
    """D-545: no default port, a fixed name only, and the device behind it checked before any open."""

    KITT = "/dev/kitt/csb1-serial"
    BY_ID = "/dev/serial/by-id/usb-1a86_USB2.0-Serial-if00-port0"

    def refusal(self, port, target="/dev/ttyUSB0", usb=pr.CSB1_USB_ID, count=1):
        return pr.csb1_refusal(port, resolve=lambda p: target, usb_id=lambda name: usb, count=lambda: count)

    def test_there_is_no_default_port(self) -> None:
        self.assertIsNone(pr.build_parser().parse_args([]).port)
        self.assertFalse(hasattr(pr, "DEFAULT_PORT"))
        self.assertIn("no default port (D-545)", pr.csb1_refusal(None))
        self.assertIn("no default port (D-545)", pr.csb1_refusal(""))

    def test_only_a_by_id_or_kitt_name_is_accepted(self) -> None:
        self.assertIsNone(self.refusal(self.KITT))
        self.assertIsNone(self.refusal(self.BY_ID))
        for bad in ("/dev/ttyUSB0", "/dev/ttyACM0", "ttyUSB0", "/dev/kitt/", "/dev/kitt", "/dev/kitt/../ttyUSB0",
                    "/dev/kitt/sub/csb1", "/dev/serial/by-path/platform-usb-0:1:1.0", self.KITT + " ",
                    self.KITT + "\n", "/tmp/dev/kitt/csb1-serial", "/dev/kitt/..", "/dev/kitt/.hidden"):
            self.assertIn("D-545", self.refusal(bad) or "", bad)

    def test_the_name_must_lead_to_the_csb1(self) -> None:
        self.assertIn("missing or is not a link", self.refusal(self.KITT, target=None))
        for target in ("/dev/ttyACM0", "/dev/ttyS0", "/dev/ttyUSB0x", "/dev/ttyUSB0\n", "/tmp/ttyUSB0", "/dev/null"):
            self.assertIn("not to a ttyUSB device", self.refusal(self.KITT, target=target), target)
        self.assertIn("USB id is 0403:6001", self.refusal(self.KITT, usb=("0403", "6001")))
        self.assertIn("USB id is unknown", self.refusal(self.KITT, usb=None))
        self.assertIn("could not count", self.refusal(self.KITT, count=None))
        self.assertIn("could not count", self.refusal(self.KITT, count=0))

    def test_a_by_id_name_cannot_tell_two_csb1_apart(self) -> None:
        self.assertIn("cannot tell them apart", self.refusal(self.BY_ID, count=2))
        self.assertIsNone(self.refusal(self.KITT, count=2))     # the udev rule names the socket

    def test_a_name_that_is_not_a_link_does_not_resolve(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plain = os.path.join(tmp, "csb1-serial")
            open(plain, "w").close()
            self.assertIsNone(pr._resolve_link(plain))
            self.assertIsNone(pr._resolve_link(os.path.join(tmp, "missing")))

    def test_usb_id_and_count_from_a_fake_sysfs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dev = os.path.join(tmp, "usb1", "1-1")
            os.makedirs(os.path.join(dev, "1-1_1.0", "ttyUSB0", "tty", "ttyUSB0", "device"))
            for name, value in (("idVendor", "1A86\n"), ("idProduct", "7523\n")):
                with open(os.path.join(dev, name), "w") as f:
                    f.write(value)
            sys_tty = os.path.join(dev, "1-1_1.0", "ttyUSB0", "tty")
            self.assertEqual(pr.usb_id_of_tty("ttyUSB0", sys_tty), ("1a86", "7523"))
            self.assertEqual(pr.count_usb(sys_usb=os.path.join(tmp, "usb1")), 1)
            os.makedirs(os.path.join(tmp, "usb1", "1-2"))
            for name, value in (("idVendor", "1a86"), ("idProduct", "7523")):
                with open(os.path.join(tmp, "usb1", "1-2", name), "w") as f:
                    f.write(value)
            os.makedirs(os.path.join(tmp, "usb1", "1-3"))        # no id files: not counted
            self.assertEqual(pr.count_usb(sys_usb=os.path.join(tmp, "usb1")), 2)
            self.assertIsNone(pr.count_usb(sys_usb=os.path.join(tmp, "missing")))
        self.assertIsNone(pr.usb_id_of_tty("ttyUSB0", os.path.join(tmp, "gone")))


class CannotTellTests(unittest.TestCase):
    """AUD-B1-04, AUD-B6-08, AUD-B7-V1: a process that cannot be inspected is not read as 'port free'."""

    def test_a_readable_proc_is_known(self) -> None:
        with tempfile.TemporaryDirectory() as proc:
            os.makedirs(f"{proc}/300/fd")
            open(f"{proc}/300/cmdline", "wb").close()
            os.makedirs(f"{proc}/self")                      # not a pid: ignored
            self.assertIsNone(pr.cannot_tell("/dev/kitt/csb1-serial", proc))

    def test_no_proc_is_unknown(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn("could not list", pr.cannot_tell("/dev/kitt/csb1-serial", os.path.join(tmp, "none")))

    def test_an_unreadable_process_is_unknown_and_a_gone_one_is_not(self) -> None:
        with tempfile.TemporaryDirectory() as proc:
            for pid in ("300", "400", "500"):
                os.makedirs(f"{proc}/{pid}/fd")
                open(f"{proc}/{pid}/cmdline", "wb").close()
            real_listdir, real_open = os.listdir, open

            def listdir(path):
                if str(path).endswith("300/fd"):
                    raise PermissionError(13, "Permission denied")       # a process of root
                if str(path).endswith("500/fd"):
                    raise FileNotFoundError(2, "gone")                   # exited meanwhile
                return real_listdir(path)

            def opened(path, *a, **k):
                if str(path).endswith("400/cmdline"):
                    raise PermissionError(13, "Permission denied")       # hidepid
                return real_open(path, *a, **k)

            with unittest.mock.patch.object(pr.os, "listdir", listdir), \
                    unittest.mock.patch("builtins.open", opened):
                why = pr.cannot_tell("/dev/kitt/csb1-serial", proc)
            self.assertIn("2 process(es) could not be inspected", why)
            self.assertIn("300", why)
            self.assertIn("400", why)
            self.assertNotIn("500", why)


class DefaultClockTests(unittest.TestCase):
    """UL6 (audit row 50): the read timeout and busy retry are intervals, so they run on the monotonic clock."""

    def test_the_default_clock_is_monotonic(self) -> None:
        default = __import__("inspect").signature(pr.ProgReader.__init__).parameters["clock"].default
        self.assertIs(default, time.monotonic)


if __name__ == "__main__":
    unittest.main()
