"""The supervised lap's stop never waits for output (AUD-B2-01, AUD-B6-01, AUD-X-4), every signal that would end
the lap runs the stop sequence (AUD-B2-03, AUD-B6-V1), a stop signal that lands just after a failure cannot skip it
(AUD-B2-V4), and a stop is never reported as confirmed when it was not.

No hardware: a stand-in for the CSB1, a fake clock, and writers that block, raise or are closed. Every writer that
blocks gives up by itself after HOLD_S, and every wait in a test has its own limit, so a fault shows as a failed
test and never as a suite that hangs. The tests that need a pseudo-terminal or a second process are skipped where
those do not exist (Windows); CI runs them.
"""

import contextlib
import functools
import io
import logging
import os
import pathlib
import queue
import signal
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from unittest import mock

from services.pi_services import dccex_serial as dcc
from services.pi_services import lap_scheduler as ls
from services.pi_services import supervised_lap as sl

REPO = pathlib.Path(__file__).resolve().parents[2]
EXAMPLE_MAP = REPO / "services" / "dispatch" / "map.example.toml"
LAP_MS = 45000
HOLD_S = 4.0      # a writer that "blocks" gives up after this long, so no test can hang
QUICK_S = 2.0     # what must not wait for a blocked writer is done well within this (it takes milliseconds)

CLEAR = list(sl.CLEAR_SEQUENCE)
STOP = [c for c in sl.STOP_SEQUENCE if c is not None]
# The stop sequence as the port and the clock see it: each command, and the pause before power-off.
STOP_EVENTS = [("sleep", sl.ESTOP_PAUSE_S) if c is None else ("tx", c) for c in sl.STOP_SEQUENCE]

QUIET = logging.getLogger("kitt.test.lap_stop_first")
QUIET.addHandler(logging.NullHandler())
QUIET.propagate = False


class Clock:
    def __init__(self, now: float = 100.0) -> None:
        self.now = now

    def __call__(self) -> float:
        return self.now


class Port:
    """A stand-in for the CSB1 on the lap's transport. Every command, read hook and pause goes in ``events`` in
    the order it happened, so a test can see what came between two stop commands. Never opens anything."""

    def __init__(self, clock, events=None, *, off_reply=True, fail_on=(), during_lap=None, at=10.0) -> None:
        self.clock = clock
        self.events = [] if events is None else events
        self.off_reply = off_reply
        self.fail_on = set(fail_on)
        self.during_lap = during_lap     # called once, ``at`` seconds after the lap started
        self.at = at
        self.on_send = None              # called before each command is written
        self.lines = []
        self.sent = []
        self.times = {}                  # command -> when it was last written (real time)
        self.started = None
        self.opened = self.closed = False

    def open(self) -> None:
        self.opened = True

    def close(self) -> None:
        self.closed = True

    def send_command(self, command: str) -> None:
        if self.on_send is not None:
            self.on_send(command)
        if command in self.fail_on:
            raise dcc.LinkDown("simulated failure")
        self.sent.append(command)
        self.events.append(("tx", command))
        self.times[command] = time.monotonic()
        if command == sl.ESTOP_ALL:
            self.lines.extend(f"<l {cab} 0 {sl.ESTOP_FORWARD_BYTE} 0>" for cab in sl.SPEED_ZERO_LOCOS)
        elif command == sl.POWER_ON:
            self.lines.append("<p1 MAIN>")
        elif command == sl.START:
            self.started = self.clock.now
            self.lines.append("<l 6313 0 128 1>")
        elif command == sl.POWER_OFF and self.off_reply:
            self.lines.append("<p0>")

    def read_line(self, timeout: float):
        if self.lines:
            return self.lines.pop(0)
        if self.during_lap is not None and self.started is not None and self.clock.now - self.started >= self.at:
            hook, self.during_lap = self.during_lap, None
            hook()
        self.clock.now += timeout
        return None

    def stop_events(self):
        """Everything from the first stop command to the last one, in order."""
        first = max(i for i, e in enumerate(self.events) if e == ("tx", STOP[0]))
        last = max(i for i, e in enumerate(self.events) if e == ("tx", STOP[-1]))
        return self.events[first:last + 1]


def answers(*items):
    it = iter(items)
    return lambda prompt, default="": next(it)


def lap(port, clock, *replies, say=lambda msg: None, logger=QUIET, ask=None):
    return sl.SupervisedLap(port, LAP_MS, ask=ask or answers(*replies), say=say, clock=clock,
                            sleep=lambda s: port.events.append(("sleep", s)), logger=logger)


class Blocked:
    """A writer or say() that blocks, like a terminal stopped with Ctrl-S or a window that is not reading. It
    gives up HOLD_S after its first call (so a test cannot hang) or when ``release`` is set."""

    def __init__(self) -> None:
        self.release = threading.Event()
        self.entered = threading.Event()
        self.since = None
        self.got = []

    def __call__(self, text) -> None:
        if self.since is None:
            self.since = time.monotonic()
        self.entered.set()
        self.release.wait(max(0.0, self.since + HOLD_S - time.monotonic()))
        self.got.append(text)


def raises(exc):
    def write(text):
        raise exc
    return write


class LapOutputTests(unittest.TestCase):
    """LapOutput: the lap's say() for a live run. It never waits for the writer."""

    def test_say_returns_at_once_while_the_writer_is_blocked(self) -> None:
        blocked = Blocked()
        self.addCleanup(blocked.release.set)
        out = sl.LapOutput(blocked, maxsize=8)
        out.start()
        began = time.monotonic()
        for n in range(1000):
            out.say(f"line {n}")
        self.assertLess(time.monotonic() - began, QUICK_S)       # 1000 lines, none waited for the terminal
        self.assertTrue(blocked.entered.wait(QUICK_S))           # the writer thread is the one that is stuck
        self.assertGreaterEqual(out.dropped, 1000 - 8 - 1)       # the queue is bounded: the rest are counted
        self.assertFalse(out.wait_written(0.05))                 # "not everything was shown", with a limit
        began = time.monotonic()
        self.assertFalse(out.close(0.1))                         # close has a limit too
        self.assertLess(time.monotonic() - began, QUICK_S)
        blocked.release.set()
        self.assertTrue(out.wait_written(QUICK_S))
        self.assertEqual(blocked.got[0], "line 0\n")             # what was queued comes out in order
        self.assertEqual(blocked.got, [f"line {n}\n" for n in range(len(blocked.got))])

    def test_a_writer_that_raises_or_is_closed_costs_lines_only(self) -> None:
        for exc in (OSError(5, "Input/output error"), BrokenPipeError(32, "Broken pipe"),
                    ValueError("I/O operation on closed file"), BlockingIOError(11, "would block")):
            with self.subTest(exc=type(exc).__name__):
                out = sl.LapOutput(raises(exc))
                out.start()
                for n in range(5):
                    out.say(f"line {n}")                         # never raises
                self.assertTrue(out.wait_written(QUICK_S))       # the writer is finished with them: not stuck
                self.assertEqual((out.failed, out.dropped), (5, 0))
                self.assertFalse(out.close(0.1))                 # but they were not shown

    def test_everything_is_written_in_order_when_the_terminal_takes_it(self) -> None:
        got = []
        out = sl.LapOutput(got.append)
        out.start()
        out.start()                                              # a second start is the same thread
        for n in range(50):
            out.say(f"line {n}")
        self.assertTrue(out.close(QUICK_S))
        self.assertEqual(got, [f"line {n}\n" for n in range(50)])
        self.assertEqual((out.dropped, out.failed), (0, 0))
        out._thread.join(QUICK_S)
        self.assertFalse(out._thread.is_alive())                 # the writer ends once it is closed and idle

    def test_say_takes_no_lock_and_the_writer_is_a_daemon(self) -> None:
        # A queue.Queue's put() holds a lock that a signal handler raising in the main thread can leave held,
        # and the next say() (in the stop sequence) would then wait for ever. SimpleQueue.put has no such lock.
        out = sl.LapOutput(lambda text: None)
        self.addCleanup(out.close, 0.1)
        self.assertIsInstance(out._q, queue.SimpleQueue)
        out.start()
        self.assertTrue(out._thread.daemon)                      # a stuck writer does not keep the program alive

    def test_the_writer_thread_blocks_every_signal_so_the_main_thread_gets_them(self) -> None:
        calls = []

        def sigmask(how, signals):
            calls.append((threading.current_thread().name, how, set(signals)))

        with mock.patch.object(sl.signal, "pthread_sigmask", sigmask, create=True), \
                mock.patch.object(sl.signal, "SIG_BLOCK", "block", create=True), \
                mock.patch.object(sl.signal, "valid_signals", lambda: {signal.SIGINT, signal.SIGQUIT}, create=True):
            out = sl.LapOutput(lambda text: None)
            out.start()
            out.say("one")
            self.assertTrue(out.close(QUICK_S))
        self.assertEqual(calls, [("lap-output", "block", {signal.SIGINT, signal.SIGQUIT})])

    def test_terminal_writer_writes_to_the_descriptor_not_through_the_stream(self) -> None:
        class Stream:
            encoding = "utf-8"
            wrote = []

            def fileno(self):
                return 41

            def write(self, text):                               # must not be used: it holds the stream's lock
                self.wrote.append(text)

            def flush(self):
                self.wrote.append("flush")

        chunks = []

        def some(fd, data):                                      # a terminal that takes 3 bytes at a time
            chunks.append((fd, bytes(data[:3])))
            return len(data[:3])

        write = sl.terminal_writer(Stream())
        with mock.patch.object(sl.os, "write", some):
            write("  sent <0> \u2022\n")
        self.assertEqual(b"".join(c for _, c in chunks), "  sent <0> \u2022\n".encode("utf-8"))   # nothing lost
        self.assertEqual({fd for fd, _ in chunks}, {41})
        self.assertEqual(Stream.wrote, [])

    def test_terminal_writer_for_a_stream_without_a_descriptor(self) -> None:
        stream = io.StringIO()
        sl.terminal_writer(stream)("one\n")
        self.assertEqual(stream.getvalue(), "one\n")


class StopFirstTests(unittest.TestCase):
    """SupervisedLap.stop(): every stop command first, in order, with the pause; then the report."""

    def setUp(self) -> None:
        self.clock = Clock()
        self.events = []

    def say(self, msg) -> None:
        self.events.append(("say", msg))

    def logger(self) -> logging.Logger:
        events = self.events

        class Handler(logging.Handler):
            def emit(self, record):
                events.append(("log", record.getMessage()))

        log = logging.Logger("kitt.test.lap_stop_first.events")
        log.addHandler(Handler())
        return log

    def test_nothing_is_said_between_two_stop_commands(self) -> None:
        port = Port(self.clock, self.events)
        r = lap(port, self.clock, "ON", "GO", say=self.say)
        self.assertEqual(r.run(), "completed")
        self.assertEqual(port.stop_events(), STOP_EVENTS)        # only commands and the pause: no say, no log
        after = self.events[self.events.index(("tx", STOP[-1])) + 1:]
        self.assertEqual([m for kind, m in after if kind == "say"][:len(STOP)], [f"  sent {c}" for c in STOP])
        self.assertIn(("say", "  CSB1: <p0>"), after)            # the power-off report is shown afterwards too

    def test_stop_with_a_say_that_blocks_still_sends_every_command(self) -> None:
        # The audit's probe (AUD-B2-01): with a say() that blocks, only </ KILL ALL> left; <!> and <0> never did.
        blocked = Blocked()
        self.addCleanup(blocked.release.set)
        port = Port(self.clock, self.events)
        r = lap(port, self.clock, say=blocked)
        thread = threading.Thread(target=r.stop, daemon=True)
        thread.start()
        self.assertTrue(blocked.entered.wait(QUICK_S), "stop() never got as far as its report")
        self.assertEqual(port.sent, STOP)                        # all eight were written before the first word
        self.assertEqual(self.events, STOP_EVENTS)
        self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))   # and the result is already set
        self.assertTrue(thread.is_alive())                       # it is the report that waits, not a command
        blocked.release.set()
        thread.join(QUICK_S)
        self.assertFalse(thread.is_alive())

    def test_stop_with_a_say_that_raises_or_is_closed(self) -> None:
        for exc in (OSError(5, "Input/output error"), BrokenPipeError(32, "Broken pipe"),
                    ValueError("I/O operation on closed file"), KeyboardInterrupt()):
            with self.subTest(exc=type(exc).__name__):
                port = Port(Clock())
                r = lap(port, port.clock, say=raises(exc))
                self.assertTrue(r.stop())
                self.assertEqual(port.events, STOP_EVENTS)
                self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))

    def test_the_result_is_set_before_the_first_word(self) -> None:
        port = Port(self.clock, off_reply=False)
        seen = []
        r = lap(port, self.clock, say=lambda msg: seen.append((msg, r.stop_ok, r.power_off_confirmed)))
        self.assertTrue(r.stop())
        self.assertEqual(seen[0], (f"  sent {STOP[0]}", True, False))
        self.assertEqual(seen[-1][0], "STOP NOT CONFIRMED: pull track power by hand and check the train.")

    def test_a_command_that_fails_is_reported_and_logged_after_the_last_command(self) -> None:
        port = Port(self.clock, self.events, fail_on={sl.ESTOP_ALL})
        r = lap(port, self.clock, say=self.say, logger=self.logger())
        self.assertFalse(r.stop())
        rest = [c for c in STOP if c != sl.ESTOP_ALL]
        self.assertEqual(port.sent, rest)                        # the later commands still went out, in order
        last = self.events.index(("tx", STOP[-1]))
        self.assertEqual([e for e in self.events[:last + 1] if e[0] in ("say", "log")], [])
        said = [m for kind, m in self.events[last + 1:] if kind == "say"]
        self.assertIn(f"  could not send {sl.ESTOP_ALL}: simulated failure", said)
        self.assertLess(said.index(f"  sent {sl.KILL_ALL}"), said.index(f"  could not send {sl.ESTOP_ALL}: "
                                                                       "simulated failure"))   # in sequence order
        self.assertEqual(said[-1], "STOP NOT CONFIRMED: pull track power by hand and check the train.")
        self.assertIn(("log", f"stop sequence: {sl.ESTOP_ALL} failed: simulated failure"), self.events[last + 1:])
        self.assertIs(r.stop_ok, False)

    def test_a_blocked_log_does_not_hold_a_stop_command(self) -> None:
        blocked = Blocked()
        self.addCleanup(blocked.release.set)

        class Handler(logging.Handler):
            def emit(self, record):
                blocked(record.getMessage())

        log = logging.Logger("kitt.test.lap_stop_first.blocked")
        log.addHandler(Handler())
        port = Port(self.clock, self.events, fail_on={sl.KILL_ALL})
        r = lap(port, self.clock, logger=log)
        thread = threading.Thread(target=r.stop, daemon=True)
        thread.start()
        self.assertTrue(blocked.entered.wait(QUICK_S))
        self.assertEqual(port.sent, STOP[1:])                    # every command after the failed one was written
        blocked.release.set()
        thread.join(QUICK_S)
        self.assertFalse(thread.is_alive())

    # -- every way a stop starts

    def started_by(self, how, sig=None, say=None):
        """One lap that is stopped ``how``. Returns (port, lap, what run() raised or returned)."""
        port = Port(self.clock, self.events)
        replies = ["ON", "GO"]
        ask = None
        if how == "signal":
            def send_it():
                if signal.getsignal(sig) in (signal.SIG_DFL, signal.SIG_IGN, None):
                    raise AssertionError(f"signal {sig} is not handled by the lap")
                signal.raise_signal(sig)
            port.during_lap = send_it
        elif how == "key":                    # Ctrl-C or the STOP key, as the terminal delivers it
            def interrupt():
                raise KeyboardInterrupt
            port.during_lap = interrupt
        elif how == "wrong answer":
            replies = ["ON", "no"]
        elif how == "end of input":
            def ask(prompt, default=""):
                if "GO" in prompt:
                    raise EOFError
                return "ON"
        elif how == "serial error":
            port.fail_on = {sl.START}
        r = lap(port, self.clock, *replies, say=say or self.say, ask=ask)
        try:
            outcome = r.run()
        except BaseException as exc:          # noqa: BLE001 - the test looks at what was raised
            outcome = exc
        return port, r, outcome

    WAYS = (("key", KeyboardInterrupt), ("wrong answer", sl.Aborted), ("end of input", EOFError),
            ("serial error", dcc.LinkDown), ("normal end", str))

    def test_every_way_a_stop_starts_sends_the_commands_first(self) -> None:
        ways = list(self.WAYS) + [("signal", sig) for sig in sl.SupervisedLap.HANDLED_SIGNALS]
        for how, expect in ways:
            with self.subTest(how=how, expect=expect):
                self.events.clear()
                sig = expect if how == "signal" else None
                port, r, outcome = self.started_by(how, sig)
                if how == "signal":
                    expect = KeyboardInterrupt if sig == signal.SIGINT else sl.Hangup
                self.assertIsInstance(outcome, expect, outcome)
                self.assertEqual(port.stop_events(), STOP_EVENTS)
                self.assertEqual(port.sent[-len(STOP):], STOP)
                self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))
                self.assertTrue(port.closed)

    def test_every_way_a_stop_starts_with_a_terminal_that_is_stuck(self) -> None:
        # The real output path: LapOutput with a writer that blocks from the first line on.
        ways = list(self.WAYS) + [("signal", sig) for sig in sl.SupervisedLap.HANDLED_SIGNALS]
        for how, expect in ways:
            with self.subTest(how=how, expect=expect):
                self.events.clear()
                blocked = Blocked()
                self.addCleanup(blocked.release.set)
                out = sl.LapOutput(blocked)
                out.start()
                began = time.monotonic()
                port, r, outcome = self.started_by(how, expect if how == "signal" else None, say=out.say)
                self.assertLess(time.monotonic() - began, QUICK_S)       # the whole lap, stop included
                self.assertEqual(port.stop_events(), STOP_EVENTS)
                self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))
                self.assertFalse(out.close(0.0))                         # the lines were not shown, and it says so
                blocked.release.set()

    def test_a_second_stop_during_the_first_changes_nothing(self) -> None:
        for sig in sl.SupervisedLap.HANDLED_SIGNALS:
            with self.subTest(sig=sig):
                self.events.clear()
                port = Port(self.clock, self.events)
                seen = []

                def again(command, port=port, sig=sig, seen=seen):
                    if command in (sl.ESTOP_ALL, sl.POWER_OFF) and port.sent and port.sent[-1] in STOP:
                        seen.append(signal.getsignal(sig))
                        signal.raise_signal(sig)          # a second stop, in the middle of the first
                port.on_send = again

                def interrupt():
                    raise KeyboardInterrupt
                port.during_lap = interrupt
                r = lap(port, self.clock, "ON", "GO", say=self.say)
                with self.assertRaises(KeyboardInterrupt):
                    r.run()
                self.assertEqual(seen, [signal.SIG_IGN, signal.SIG_IGN])
                self.assertEqual(port.stop_events(), STOP_EVENTS)        # once, whole, in order
                self.assertEqual(port.sent.count(sl.POWER_OFF), 2)       # the clear step's and the stop's
                self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))


class SignalTests(unittest.TestCase):
    """AUD-B2-03, AUD-B6-V1: a signal that would end the lap runs the stop sequence instead. AUD-B2-V4."""

    def setUp(self) -> None:
        self.clock = Clock()

    def test_the_lap_handles_every_signal_a_key_or_kill_can_end_it_with(self) -> None:
        self.assertEqual(sl.LAP_SIGNALS, (signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT,
                                          signal.SIGUSR1, signal.SIGUSR2, signal.SIGALRM))
        self.assertEqual(sl.SupervisedLap.HANDLED_SIGNALS, sl.LAP_SIGNALS)
        self.assertEqual(len(set(sl.LAP_SIGNALS)), len(sl.LAP_SIGNALS))   # none twice: the old handler is kept once

    def test_each_signal_runs_the_stop_sequence_and_is_ignored_while_it_runs(self) -> None:
        for sig in (signal.SIGQUIT, signal.SIGUSR1, signal.SIGUSR2, signal.SIGALRM, signal.SIGHUP, signal.SIGTERM):
            with self.subTest(sig=sig):
                self.assertIn(sig, sl.SupervisedLap.HANDLED_SIGNALS)     # else the real signal would end the tests
                before = signal.getsignal(sig)
                port = Port(self.clock)
                port.during_lap = functools.partial(signal.raise_signal, sig)
                during = []
                port.on_send = lambda command, port=port, sig=sig: (
                    during.append(signal.getsignal(sig)) if command == sl.ESTOP_ALL and sl.START in port.sent
                    else None)
                r = lap(port, self.clock, "ON", "GO")
                with self.assertRaisesRegex(sl.Hangup, signal.Signals(sig).name):
                    r.run()
                self.assertEqual(port.sent, CLEAR + [sl.POWER_ON, sl.START] + STOP)
                self.assertEqual(during, [signal.SIG_IGN])               # nothing can cut the stop sequence short
                self.assertEqual(signal.getsignal(sig), before)          # and the old handler is back afterwards
                self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))

    def test_a_stop_signal_just_after_a_failure_cannot_skip_the_stop_sequence(self) -> None:
        # AUD-B2-V4: GO is refused with track power on; the first Ctrl-C lands before the signals are ignored.
        port = Port(self.clock)
        real, calls = sl._RunSignals.ignore_all, []

        def ignore_all(signals):
            calls.append(1)
            if len(calls) == 1:
                real(signals)                 # what the handler does before it raises
                raise KeyboardInterrupt
            real(signals)

        r = lap(port, self.clock, "ON", "no")
        with mock.patch.object(sl._RunSignals, "ignore_all", ignore_all):
            with self.assertRaises(KeyboardInterrupt):
                r.run()
        self.assertEqual(port.sent, CLEAR + [sl.POWER_ON] + STOP)        # the stop sequence ran all the same
        self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))
        self.assertTrue(port.closed)

    def test_the_port_is_not_closed_without_a_stop_sequence(self) -> None:
        port = Port(self.clock)
        order = []
        port.close = lambda: order.append(("close", list(port.sent[-len(STOP):])))
        r = lap(port, self.clock, "ON", "no")
        with mock.patch.object(sl._RunSignals, "ignore_all", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                r.run()
        self.assertEqual(order, [("close", STOP)])


class TruthfulResultTests(unittest.TestCase):
    """A stop is never reported as confirmed when it was not."""

    def setUp(self) -> None:
        self.clock = Clock()

    def cancelled(self, **port_kw):
        said = []
        port = Port(self.clock, **port_kw)
        r = lap(port, self.clock, "ON", "no", say=said.append)
        with self.assertRaises(sl.Aborted):
            r.run()
        return r, said

    def test_stopped_is_said_only_for_a_confirmed_stop(self) -> None:
        r, said = self.cancelled()
        self.assertEqual(said[-1], "Stopped: the stop sequence has run.")
        self.assertNotIn("STOP NOT CONFIRMED: pull track power by hand and check the train.", said)

    def test_power_off_not_reported_is_not_stopped(self) -> None:
        r, said = self.cancelled(off_reply=False)
        self.assertEqual(said[-2:], ["STOP NOT CONFIRMED: pull track power by hand and check the train.",
                                     "The stop sequence has run, but the stop is NOT CONFIRMED."])
        self.assertNotIn("Stopped: the stop sequence has run.", said)
        self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, False))

    def test_a_command_that_failed_is_not_stopped(self) -> None:
        r, said = self.cancelled(fail_on={sl.KILL_ALL})
        self.assertEqual(said[-1], "The stop sequence has run, but the stop is NOT CONFIRMED.")
        self.assertNotIn("Stopped: the stop sequence has run.", said)
        self.assertEqual((r.stop_ok, r.power_off_confirmed), (False, True))

    def test_a_stop_that_never_finished_reads_as_not_confirmed(self) -> None:
        port = Port(self.clock)
        r = lap(port, self.clock)
        self.assertIsNone(r.stop_ok)                             # before any stop: unknown, never "confirmed"
        self.assertFalse(r.power_off_confirmed)

        def boom(report, failures):
            raise RuntimeError("something else went wrong")
        r._stop_commands = boom
        with self.assertRaises(RuntimeError):
            r.stop()
        self.assertIsNone(r.stop_ok)                             # not set by a stop that did not finish


class FakeTermios:
    """The termios names the lap's terminal mode uses, with Linux values."""
    IXON, IXOFF, ICRNL = 0o2000, 0o10000, 0o400
    ISIG, ICANON, ECHO = 0o1, 0o2, 0o10
    VQUIT, VSUSP, VSTART, VSTOP = 1, 10, 8, 9
    TCSANOW, TCSADRAIN, TCSAFLUSH = 0, 1, 2

    def __init__(self, fail=None) -> None:
        self.fail = fail
        self.calls = []
        self.attrs = [self.IXON | self.IXOFF | self.ICRNL, 5, 0o277, self.ISIG | self.ICANON | self.ECHO, 15, 15,
                      [bytes([n + 1]) for n in range(32)]]

    def tcgetattr(self, fd):
        self.calls.append(("get", fd))
        if self.fail == "get":
            raise OSError(25, "Inappropriate ioctl for device")
        return [self.attrs[0], self.attrs[1], self.attrs[2], self.attrs[3], self.attrs[4], self.attrs[5],
                list(self.attrs[6])]

    def tcsetattr(self, fd, when, attrs):
        self.calls.append(("set", fd, when))
        if self.fail == "set":
            raise OSError(5, "Input/output error")
        self.attrs = attrs


class Stream:
    def __init__(self, fd) -> None:
        self.fd = fd

    def fileno(self):
        return self.fd


class LapTerminalTests(unittest.TestCase):
    """The lap's terminal mode: Ctrl-S cannot freeze the output (AUD-X-4). Nothing else changes."""

    def test_only_flow_control_is_turned_off(self) -> None:
        t = FakeTermios()
        old = t.tcgetattr(0)
        new = sl.lap_termios(old, t)
        self.assertEqual(new[0], t.ICRNL)                        # no IXON, no IXOFF; the other input flags stay
        self.assertEqual(new[1:6], old[1:6])                     # line at a time, echo, Ctrl-C: all as before
        self.assertEqual(new[6], old[6])                         # Ctrl-\ still sends SIGQUIT (the lap handles it)
        self.assertEqual(old[0], t.IXON | t.IXOFF | t.ICRNL)     # the saved mode is not changed in place
        self.assertIsNot(new[6], old[6])

    def test_enter_and_restore_do_not_wait_for_output_to_drain(self) -> None:
        t = FakeTermios()
        saved = t.tcgetattr(7)
        term = sl.LapTerminal(Stream(7), t)
        self.assertIsNone(term.enter())
        self.assertEqual(t.attrs[0] & (t.IXON | t.IXOFF), 0)
        term.restore()
        self.assertEqual(t.attrs, saved)
        self.assertEqual([c for c in t.calls if c[0] == "set"], [("set", 7, t.TCSANOW), ("set", 7, t.TCSANOW)])
        term.restore()                                           # again: nothing more is done
        self.assertEqual(len([c for c in t.calls if c[0] == "set"]), 2)

    def test_a_terminal_that_cannot_be_set_is_reported_and_the_lap_goes_on(self) -> None:
        for fail in ("get", "set"):
            with self.subTest(fail=fail):
                t = FakeTermios(fail)
                term = sl.LapTerminal(Stream(7), t)
                self.assertIn("OSError", term.enter())
                term.restore()                                   # nothing was saved: nothing is set
                self.assertEqual(len([c for c in t.calls if c[0] == "set"]), 1 if fail == "set" else 0)
        self.assertIn("UnsupportedOperation", sl.LapTerminal(io.StringIO(), FakeTermios()).enter())
        t = FakeTermios()
        term = sl.LapTerminal(Stream(7), t)
        self.assertIsNone(term.enter())
        t.fail = "set"
        term.restore()                                           # a failed restore never raises


@unittest.skipUnless(hasattr(os, "openpty") and sys.platform.startswith("linux"), "needs a pseudo-terminal (Linux)")
class RealTerminalTests(unittest.TestCase):
    """On a real pseudo-terminal: Ctrl-S stops the terminal's output, and the lap's stop does not wait for it."""

    def setUp(self) -> None:
        import termios
        self.termios = termios
        self.master, self.slave = os.openpty()
        self.addCleanup(self._close)
        attrs = termios.tcgetattr(self.slave)
        attrs[0] |= termios.IXON                                 # as a terminal has it: Ctrl-S stops the output
        termios.tcsetattr(self.slave, termios.TCSANOW, attrs)

    def _close(self) -> None:
        for fd in (self.master, self.slave):                     # closing the master ends any write still waiting
            try:
                os.close(fd)
            except OSError:
                pass

    def typed(self, data: bytes) -> None:
        os.write(self.master, data)
        time.sleep(0.3)                                          # the line discipline handles it a moment later

    def shown(self, wait_s: float = 1.0) -> bytes:
        import select
        data = b""
        while select.select([self.master], [], [], wait_s)[0]:
            data += os.read(self.master, 65536)
            wait_s = 0.2
        return data

    def test_the_stop_goes_out_while_the_terminal_is_stopped_with_ctrl_s(self) -> None:
        self.typed(b"\x13")                                      # Ctrl-S
        out = sl.LapOutput(sl.terminal_writer(Stream(self.slave)))
        out.start()
        clock = Clock()
        port = Port(clock)
        r = lap(port, clock, say=out.say)
        began = time.monotonic()
        self.assertTrue(r.stop())
        self.assertLess(time.monotonic() - began, QUICK_S)
        self.assertEqual(port.events, STOP_EVENTS)
        self.assertEqual((r.stop_ok, r.power_off_confirmed), (True, True))
        self.assertFalse(out.wait_written(0.5))                  # the terminal really is not taking the lines
        self.assertNotIn(b"sent", self.shown(0.3))
        self.typed(b"\x11")                                      # Ctrl-Q: the output comes back
        self.assertTrue(out.wait_written(QUICK_S))
        self.assertIn(b"  sent <0>", self.shown())

    def test_in_the_laps_mode_ctrl_s_does_not_stop_the_output(self) -> None:
        term = sl.LapTerminal(Stream(self.slave))
        self.assertIsNone(term.enter())
        self.assertEqual(self.termios.tcgetattr(self.slave)[0] & (self.termios.IXON | self.termios.IXOFF), 0)
        self.typed(b"\x13")
        out = sl.LapOutput(sl.terminal_writer(Stream(self.slave)))
        out.start()
        out.say("still shown")
        self.assertTrue(out.wait_written(QUICK_S))
        self.assertIn(b"still shown", self.shown())
        term.restore()
        self.assertTrue(self.termios.tcgetattr(self.slave)[0] & self.termios.IXON)   # the old mode is back

    def test_turning_flow_control_off_restarts_output_that_was_already_stopped(self) -> None:
        self.typed(b"\x13")                                      # Ctrl-S pressed during the checklist
        term = sl.LapTerminal(Stream(self.slave))
        self.assertIsNone(term.enter())
        out = sl.LapOutput(sl.terminal_writer(Stream(self.slave)))
        out.start()
        out.say("shown again")
        self.assertTrue(out.wait_written(QUICK_S))
        self.assertIn(b"shown again", self.shown())


class Screen(io.StringIO):
    """sys.stdout for a command-line test. It takes output until a line containing ``stuck_after`` has been
    written (or, with ``stuck_in_writer``, until the first line that LapOutput's thread writes); from then on
    every write blocks (Blocked) or, with ``error``, raises it."""

    def __init__(self, stuck_after=None, error=None, stuck_in_writer=False) -> None:
        super().__init__()
        self.stuck_after = stuck_after
        self.stuck_in_writer = stuck_in_writer
        self.error = error
        self.blocked = Blocked()
        self.stuck = False
        self.stuck_at = None

    def isatty(self) -> bool:
        return True

    def write(self, text):
        if self.stuck_in_writer and not self.stuck and threading.current_thread() is not threading.main_thread():
            self.stuck, self.stuck_at = True, time.monotonic()
        if self.stuck:
            if self.error is not None:
                raise self.error
            self.blocked(text)
            return len(text)
        if self.stuck_after is not None and self.stuck_after in text:
            self.stuck, self.stuck_at = True, time.monotonic()
        return super().write(text)


class FakeTty(io.StringIO):
    def isatty(self) -> bool:
        return True


class CommandLineTests(unittest.TestCase):
    """lap_scheduler supervised, as started from the command line, on a terminal that stops taking output."""

    PREFLIGHT = ["N", "y", sl.MAIN_LOOP_CLEAR]

    def setUp(self) -> None:
        patcher = mock.patch.dict(os.environ)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("DISPATCH_MAP_FILE", None)
        os.environ["KITT_OPERATOR"] = "Sam"
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.log = pathlib.Path(self.tmp.name) / "laps.log"
        self.clock = Clock(0.0)
        self.port = Port(self.clock)
        self.exits = []
        for target, name, value in ((ls, "LIVE_LAP_REFUSED", False),             # D-302, D-323: tested elsewhere
                                    (ls.rs, "remote_reason", lambda *a, **k: None),
                                    (ls, "_exit_now", self.exits.append)):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        control = mock.patch.object(ls.km, "ControlListener")                    # no MUTE socket in these tests
        control.start().return_value.poll.return_value = None
        self.addCleanup(control.stop)

    def run_cli(self, replies, screen, extra=()):
        self.addCleanup(screen.blocked.release.set)
        err = io.StringIO()
        with contextlib.ExitStack() as stack:
            stack.enter_context(contextlib.redirect_stdout(screen))
            stack.enter_context(contextlib.redirect_stderr(err))
            stack.enter_context(mock.patch.object(sys, "stdin", FakeTty()))
            stack.enter_context(mock.patch("builtins.input", answers(*replies)))
            # The fake terminal has nothing typed ahead to throw away (test_typed_ahead.py tests that).
            stack.enter_context(mock.patch.object(ls.ta, "discard_typed_ahead", lambda *a, **k: None))
            stack.enter_context(mock.patch.object(ls.dcc, "SupervisedSerialTransport", lambda *a, **k: self.port))
            stack.enter_context(mock.patch.object(
                ls.sl, "SupervisedLap", functools.partial(sl.SupervisedLap, clock=self.clock,
                                                          sleep=lambda s: self.port.events.append(("sleep", s)))))
            began = time.monotonic()
            code = ls.main(["supervised", "--map", str(EXAMPLE_MAP), "--port", "/dev/ttyKITT-test", "--log",
                            str(self.log), "--mute-state", str(pathlib.Path(self.tmp.name) / "mute.json"), *extra])
            self.took = time.monotonic() - began
        return code, err.getvalue()

    def interrupt_the_lap(self, screen=None) -> None:
        """Ctrl-C ten seconds into the lap; with ``screen``, not before that screen has stopped taking output."""
        def interrupt():
            limit = time.monotonic() + QUICK_S
            while screen is not None and not screen.stuck and time.monotonic() < limit:
                time.sleep(0.005)
            raise KeyboardInterrupt
        self.port.during_lap = interrupt

    def test_a_terminal_that_stops_mid_lap_holds_neither_the_stop_nor_the_exit_code(self) -> None:
        screen = Screen(stuck_after="Lap started")
        self.interrupt_the_lap(screen)
        code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 1)                                            # stopped by the operator
        self.assertTrue(screen.stuck)
        self.assertEqual(self.port.sent, CLEAR + [sl.POWER_ON, sl.MUTE_OFF, sl.START] + STOP)
        self.assertEqual(self.port.stop_events(), STOP_EVENTS)
        self.assertLess(self.port.times[STOP[-1]] - screen.stuck_at, QUICK_S)   # no command waited for the screen
        self.assertLess(self.took, HOLD_S)                                   # nor did the end of the program
        self.assertIn("result=stopped by operator (KeyboardInterrupt) ", self.log.read_text())
        self.assertNotIn("stop not confirmed", self.log.read_text())
        self.assertNotIn("Stopped by the operator", screen.getvalue())       # the lines really were not shown
        self.assertEqual(self.exits, [1])                                    # left without flushing that terminal
        self.assertTrue(self.port.closed)

    def test_an_unconfirmed_stop_on_a_stuck_terminal_is_logged_and_exits_2(self) -> None:
        screen = Screen(stuck_after="Lap started")
        self.port.off_reply = False
        self.interrupt_the_lap(screen)
        code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 2)
        self.assertEqual(self.port.stop_events(), STOP_EVENTS)
        self.assertIn("result=stopped by operator (KeyboardInterrupt); stop not confirmed ", self.log.read_text())
        self.assertEqual(self.exits, [2])

    def test_a_lap_that_runs_to_its_end_on_a_stuck_terminal(self) -> None:
        screen = Screen(stuck_after="Lap started")
        code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 0)                                            # the watch did not hang either
        self.assertEqual(self.port.stop_events(), STOP_EVENTS)
        self.assertLess(self.took, HOLD_S)
        self.assertIn("result=completed ", self.log.read_text())
        self.assertEqual(self.exits, [0])

    def test_a_terminal_that_is_closed_mid_lap(self) -> None:
        for error in (OSError(5, "Input/output error"), BrokenPipeError(32, "Broken pipe"),
                      ValueError("I/O operation on closed file")):
            with self.subTest(error=type(error).__name__):
                self.setUp()
                screen = Screen(stuck_after="Lap started", error=error)
                self.interrupt_the_lap(screen)
                code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
                self.assertEqual(code, 1)
                self.assertEqual(self.port.stop_events(), STOP_EVENTS)
                self.assertIn("result=stopped by operator (KeyboardInterrupt) ", self.log.read_text())
                self.assertEqual(self.exits, [])                             # nothing is stuck: an ordinary exit

    def test_a_question_is_not_asked_on_a_terminal_that_shows_nothing(self) -> None:
        screen = Screen(stuck_in_writer=True)                                # stuck from the lap's first line on
        with mock.patch.object(sl, "OUTPUT_PROMPT_WAIT_S", 0.2):
            code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 1)
        self.assertEqual(self.port.sent, CLEAR + STOP)                       # ON was never asked: no <1 MAIN>
        self.assertNotIn(sl.POWER_ON, self.port.sent)
        self.assertIn("result=cancelled: the terminal is not showing the lap's output, so the question was not "
                      "asked ", self.log.read_text())

    def test_on_a_working_terminal_everything_is_shown_and_the_exit_is_ordinary(self) -> None:
        screen = Screen()
        code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 0)
        shown = screen.getvalue()
        for line in [f"  sent {c}" for c in STOP] + ["  CSB1: <p0>", "The CSB1 confirmed track power is off."]:
            self.assertIn(line + "\n", shown)
        self.assertLess(shown.rindex(f"  sent {STOP[-1]}"), shown.index("The CSB1 confirmed track power is off."))
        self.assertNotIn("not shown", shown)
        self.assertEqual(self.exits, [])

    def test_nothing_is_printed_directly_while_the_port_is_open(self) -> None:
        screen = Screen()
        direct = []
        real_print = print

        def watched(*args, **kw):
            if self.port.opened and not self.port.closed:
                direct.append(args)
            real_print(*args, **kw)

        self.interrupt_the_lap()
        with mock.patch("builtins.print", watched):
            code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 1)
        self.assertEqual(direct, [])

    def test_the_log_is_written_before_the_last_lines_are_shown(self) -> None:
        screen = Screen()
        order = []
        real = sl.append_log
        screen_write = screen.write

        def write(text):
            if "confirmed track power is off" in text or "Stopped by the operator" in text:
                order.append("screen")
            return screen_write(text)
        screen.write = write
        self.interrupt_the_lap()
        with mock.patch.object(ls.sl, "append_log", lambda *a, **k: (order.append("log"), real(*a, **k))):
            code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 1)
        self.assertEqual(order, ["log", "screen", "screen"])

    def test_a_run_log_that_cannot_be_written_is_said_and_exits_2(self) -> None:
        screen = Screen()

        def no_log(*a, **k):
            raise OSError(28, "No space left on device")
        with mock.patch.object(ls.sl, "append_log", no_log):
            code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 2)
        self.assertEqual(self.port.stop_events(), STOP_EVENTS)
        self.assertIn("Could not write the lap log", screen.getvalue())
        self.assertIn("The CSB1 confirmed track power is off.", screen.getvalue())

    def test_a_log_line_during_the_run_goes_through_the_queue_not_straight_to_the_terminal(self) -> None:
        # main() sends log records to the terminal (stderr). One written by the stop sequence must not wait for it.
        blocked = Blocked()
        self.addCleanup(blocked.release.set)

        class Stuck(io.StringIO):
            def write(self, text):
                blocked(text)
                return len(text)

        handler = logging.StreamHandler(Stuck())
        root = logging.getLogger()
        before = list(root.handlers)
        root.handlers[:] = [handler]
        self.addCleanup(lambda: root.__setattr__("handlers", before))
        screen = Screen()
        self.port.fail_on = {sl.ESTOP_ALL}             # the clear step fails; the stop sequence logs its own failure
        with mock.patch.object(ls.logging, "basicConfig", lambda **k: None):
            code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)
        self.assertEqual(code, 2)
        self.assertLess(self.took, HOLD_S)
        self.assertFalse(blocked.entered.is_set())                           # nothing was written to it directly
        self.assertRegex(screen.getvalue(), r"stop sequence: <!> failed: simulated failure\n")
        self.assertEqual(root.handlers, [handler])                           # and main's handler is back

    def test_logging_through_leaves_other_handlers_alone(self) -> None:
        root = logging.getLogger()
        class Other(logging.Handler):         # not a stream handler: for example a test's own capture
            def emit(self, record):
                pass

        null, other = logging.NullHandler(), Other()
        stream = logging.StreamHandler(io.StringIO())
        stream.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
        before = list(root.handlers)
        self.addCleanup(lambda: root.__setattr__("handlers", before))
        root.handlers[:] = [null, stream, other]
        said = []
        with ls._logging_through(said.append):
            self.assertNotIn(stream, root.handlers)
            self.assertEqual(root.handlers[:2], [null, other])
            logging.getLogger("kitt.lapstop.through").error("one %s", "line")
        self.assertEqual(said, ["[ERROR] one line"])
        self.assertEqual(root.handlers, [null, stream, other])
        self.assertEqual(stream.stream.getvalue(), "")

    def test_the_terminal_mode_is_set_before_the_port_opens_and_put_back_at_the_end(self) -> None:
        order = []
        port = self.port
        port_open, port_close = port.open, port.close
        port.open = lambda: (order.append("open"), port_open())
        port.close = lambda: (order.append("close"), port_close())

        class Mode:
            def __init__(self, stream):
                order.append(("made for stdin", stream is sys.stdin))

            def enter(self):
                order.append("enter")
                return None

            def restore(self):
                order.append("restore")

        self.interrupt_the_lap()
        with mock.patch.object(ls.sl, "LapTerminal", Mode):
            code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], Screen())
        self.assertEqual(code, 1)
        self.assertEqual(order, [("made for stdin", True), "enter", "open", "close", "restore"])

    def test_a_terminal_mode_that_cannot_be_set_is_a_note_and_the_lap_runs(self) -> None:
        screen = Screen()
        code, _ = self.run_cli(self.PREFLIGHT + ["ON", "GO"], screen)       # FakeTty has no descriptor
        self.assertEqual(code, 0)
        self.assertIn("Note: Ctrl-S could not be turned off for this terminal (", screen.getvalue())


CHILD = textwrap.dedent('''
    import signal, sys, time
    sys.path.insert(0, sys.argv[1])
    from services.pi_services import supervised_lap as sl
    from tests.unit.test_lap_stop_first import Clock, Port, lap

    out = sl.LapOutput(sl.terminal_writer(sys.stdout))
    out.start()
    for n in range(4000):                      # far more than a pipe holds; nobody reads it
        out.say("x" * 200)
    time.sleep(0.5)                            # the writer thread is now stuck in its write
    clock = Clock()
    port = Port(clock)
    port.during_lap = lambda: signal.raise_signal(signal.SIGQUIT)
    r = lap(port, clock, "ON", "GO", say=out.say)
    try:
        r.run()
    except sl.Hangup:
        pass
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(repr((port.sent[-8:], r.stop_ok, r.power_off_confirmed, out.dropped > 0)))
    out.close(0.2)
    sys.exit(7)
''')


@unittest.skipUnless(os.name == "posix", "needs POSIX signals in a second process (Linux)")
class RealProcessTests(unittest.TestCase):
    """A whole process whose output nobody reads: the pipe is full, the writer thread is stuck in its write."""

    def test_the_stop_runs_and_the_program_ends_with_its_exit_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            script, result = pathlib.Path(tmp) / "child.py", pathlib.Path(tmp) / "result.txt"
            script.write_text(CHILD, encoding="utf-8")
            proc = subprocess.Popen([sys.executable, "-B", str(script), str(REPO), str(result)],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(REPO))
            try:
                try:
                    code = proc.wait(timeout=60)                 # stdout is never read
                except subprocess.TimeoutExpired:
                    self.fail("the program did not end: it hung with its output blocked")
                self.assertEqual(code, 7, proc.stderr.read().decode(errors="replace"))
                self.assertEqual(result.read_text(encoding="utf-8"), repr((STOP, True, True, True)))
            finally:
                proc.kill()
                proc.stdout.close()
                proc.stderr.close()


if __name__ == "__main__":
    unittest.main()
