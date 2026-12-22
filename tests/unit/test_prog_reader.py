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
        self.reader = pr.ProgReader(lay.ProgConfig("B", 10), self.make, lambda: list(self.holders),
                                    lambda: self.drivers, usb=self.usb, clock=self.clock, say=self.said.append)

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
        self.tick()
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
        self.assertIsNone(self.tick())
        self.usb.lines = ["<* TRACK B NORMAL (after 20msec/20msec) 41mA *>", "<r 6313>"]
        self.holders = ["chromium"]
        self.tick()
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

    def _run(self, argv, holders=(), driver=False):
        import contextlib
        import io

        transports = []

        class Transport(FakeTransport):
            def __init__(self, *a, **k):
                super().__init__(["<r 6313>"])
                transports.append((a, k))

        out = io.StringIO()
        with unittest.mock.patch.object(pr.dcc, "SerialTransport", Transport), \
                unittest.mock.patch.object(pr, "_single_instance", lambda: 99), \
                unittest.mock.patch.object(pr, "port_holders", lambda dev: list(holders)), \
                unittest.mock.patch.object(pr, "kitt_driver_running", lambda: driver), \
                contextlib.redirect_stdout(out):
            code = pr.main(argv)
        return code, out.getvalue(), transports

    def test_arm_live_once_reads_when_the_port_is_free(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", "/nonexistent/ttyKITT"])
        self.assertEqual(code, 0)
        self.assertEqual(len(transports), 1)
        self.assertTrue(transports[0][1]["arm_live"])
        self.assertIn("loco 6313", out)

    def test_arm_live_once_leaves_a_held_port_alone(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", "/nonexistent/ttyKITT"],
                                          holders=["chromium"])
        self.assertEqual(code, 0)
        self.assertEqual(transports, [])

    def test_arm_live_once_leaves_the_port_alone_while_a_drive_runs(self) -> None:
        code, out, transports = self._run(["--arm-live", "--once", "--port", "/nonexistent/ttyKITT"], driver=True)
        self.assertEqual(transports, [])

    def test_a_second_reader_exits_without_reading(self) -> None:
        with unittest.mock.patch.object(pr, "_single_instance", lambda: None):
            import contextlib
            import io

            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(pr.main(["--arm-live", "--once", "--port", "/nonexistent/ttyKITT"]), 0)
            self.assertIn("already running", out.getvalue())


class DefaultClockTests(unittest.TestCase):
    """UL6 (audit row 50): the read timeout and busy retry are intervals, so they run on the monotonic clock."""

    def test_the_default_clock_is_monotonic(self) -> None:
        default = __import__("inspect").signature(pr.ProgReader.__init__).parameters["clock"].default
        self.assertIs(default, time.monotonic)


if __name__ == "__main__":
    unittest.main()
