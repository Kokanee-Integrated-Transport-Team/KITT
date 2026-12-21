"""Tests for the track-power lamp's belief: which CSB1 lines count as main-track power, and the letter sent.

No hardware. Nothing here opens a serial port; socket pairs stand in for mega_feed.
"""

import os
import pathlib
import socket
import time
import unittest
from unittest import mock

from services.pi_services import power_lamp as pl


class MainTrackPowerTests(unittest.TestCase):
    def test_main_track_on_and_off(self):
        self.assertIs(pl.main_track_power("<p1 MAIN>"), pl.Belief.ON)
        self.assertIs(pl.main_track_power("<p0 MAIN>"), pl.Belief.OFF)
        self.assertIs(pl.main_track_power("<p1>"), pl.Belief.ON)
        self.assertIs(pl.main_track_power("<p0>"), pl.Belief.OFF)

    def test_other_outputs_are_not_main_track(self):
        self.assertIsNone(pl.main_track_power("<p1 A>"))
        self.assertIsNone(pl.main_track_power("<p0 B>"))

    def test_join_and_lower_case_names_are_main_track(self):
        self.assertIs(pl.main_track_power("<p0 JOIN>"), pl.Belief.OFF)
        self.assertIs(pl.main_track_power("<p1 join>"), pl.Belief.ON)
        self.assertIs(pl.main_track_power("<p0 main>"), pl.Belief.OFF)

    def test_overload_is_unknown(self):
        self.assertIs(pl.main_track_power("<p2 MAIN>"), pl.Belief.UNKNOWN)

    def test_other_lines_are_not_power(self):
        self.assertIsNone(pl.main_track_power("<iDCC-EX V-5.0>"))
        self.assertIsNone(pl.main_track_power("<Q 1 2 3>"))
        self.assertIsNone(pl.main_track_power("garbage"))


class PowerBeliefTests(unittest.TestCase):
    def test_starts_unknown_and_flashes_red(self):
        belief = pl.PowerBelief()
        self.assertIs(belief.belief, pl.Belief.UNKNOWN)
        self.assertEqual(belief.letter(), "F")

    def test_follows_main_track_lines(self):
        belief = pl.PowerBelief()
        self.assertTrue(belief.feed("<p1 MAIN>"))
        self.assertEqual(belief.letter(), "G")
        self.assertFalse(belief.feed("<p1 MAIN>"))  # same state, no change
        self.assertTrue(belief.feed("<p0 MAIN>"))
        self.assertEqual(belief.letter(), "R")

    def test_join_and_lower_case_power_off_end_green(self):
        for line in ("<p0 JOIN>", "<p0 main>", "<p0 join>", "<p0>"):
            belief = pl.PowerBelief()
            belief.feed("<p1 MAIN>")
            belief.set_running(True)
            self.assertTrue(belief.feed(line), line)
            self.assertEqual(belief.letter(), "R", line)

    def test_an_output_that_main_does_not_power_is_ignored(self):
        # <1 MAIN> is answered <p1 A>, <p0 B>, <p1 MAIN>: B is not powered by it, so it is not a loss.
        belief = pl.PowerBelief()
        for line in ("<p1 A>", "<p0 B>", "<p1 MAIN>"):
            belief.feed(line)
        self.assertEqual(belief.letter(), "G")

    def test_an_output_reported_on_going_off_is_a_loss(self):
        belief = pl.PowerBelief()
        for line in ("<p1 A>", "<p1 MAIN>"):
            belief.feed(line)
        belief.set_running(True)
        self.assertTrue(belief.feed("<p0 a>"))
        self.assertEqual(belief.letter(), "R")

    def test_a_per_output_off_with_no_output_named_is_a_loss(self):
        belief = pl.PowerBelief()
        belief.feed("<p1 MAIN>")
        self.assertTrue(belief.feed("<p0 B>"))
        self.assertEqual(belief.letter(), "R")

    def test_an_overload_on_a_named_output_is_never_on(self):
        belief = pl.PowerBelief()
        for line in ("<p1 A>", "<p1 MAIN>", "<p2 A>"):
            belief.feed(line)
        self.assertEqual(belief.letter(), "F")

    def test_reset_forgets_the_outputs_that_were_on(self):
        belief = pl.PowerBelief()
        belief.feed("<p1 A>")
        belief.reset()
        belief.feed("<p1 MAIN>")
        self.assertTrue(belief.feed("<p0 B>"))   # nothing named any more: a loss

    def test_overload_is_never_shown_as_on(self):
        belief = pl.PowerBelief()
        belief.feed("<p1 MAIN>")
        belief.feed("<p2 MAIN>")
        self.assertEqual(belief.letter(), "F")

    def test_reset_goes_back_to_unknown(self):
        belief = pl.PowerBelief()
        belief.feed("<p1 MAIN>")
        belief.reset()
        self.assertEqual(belief.letter(), "F")


class FakeLamp:
    def __init__(self):
        self.shown = []

    def show(self, letter):
        self.shown.append(letter)


class FakeInner:
    def __init__(self):
        self.events = []

    def emit(self, direction, line="", note=""):
        self.events.append((direction, line, note))


class LampTapTests(unittest.TestCase):
    def test_passes_every_event_to_the_inner_tap(self):
        inner = FakeInner()
        tap = pl.LampTap(inner, FakeLamp())
        tap.emit("tx", "<1 MAIN>")
        tap.emit("rx", "<p1 MAIN>")
        self.assertEqual(inner.events, [("tx", "<1 MAIN>", ""), ("rx", "<p1 MAIN>", "")])

    def test_power_replies_drive_the_lamp_only_on_change(self):
        lamp = FakeLamp()
        tap = pl.LampTap(FakeInner(), lamp)
        for line in ("<p1 MAIN>", "<p1 MAIN>", "<p0 MAIN>"):
            tap.emit("rx", line)
        self.assertEqual(lamp.shown, ["G", "R"])

    def test_opening_closing_or_losing_the_link_is_unknown(self):
        lamp = FakeLamp()
        tap = pl.LampTap(FakeInner(), lamp)
        tap.emit("rx", "<p1 MAIN>")
        tap.emit("linkdown", "", "lost")
        tap.emit("rx", "<p1 MAIN>")
        tap.emit("close", "/dev/ttyUSB0")
        self.assertEqual(lamp.shown, ["G", "F", "G", "F"])

    def test_opening_the_port_resets_the_belief(self):
        lamp = FakeLamp()
        tap = pl.LampTap(FakeInner(), lamp)
        tap.emit("rx", "<p1 MAIN>")
        tap.emit("open", "/dev/ttyUSB0")
        self.assertEqual(lamp.shown, ["G", "F"])
        self.assertIs(tap.belief.belief, pl.Belief.UNKNOWN)

    def test_a_per_output_power_off_reaches_the_lamp_as_red(self):
        lamp = FakeLamp()
        tap = pl.LampTap(FakeInner(), lamp)
        for line in ("<p1 MAIN>", "<p0 JOIN>"):
            tap.emit("rx", line)
        self.assertEqual(lamp.shown, ["G", "R"])

    def test_a_failing_lamp_does_not_reach_the_transport(self):
        class BrokenLamp:
            def show(self, letter):
                raise RuntimeError("lamp broke")

        inner = FakeInner()
        tap = pl.LampTap(inner, BrokenLamp())
        tap.emit("rx", "<p1 MAIN>")
        self.assertEqual(inner.events, [("rx", "<p1 MAIN>", "")])

    def test_a_failing_inner_tap_does_not_stop_the_lamp(self):
        class BrokenInner:
            def emit(self, direction, line="", note=""):
                raise RuntimeError("tap broke")

        lamp = FakeLamp()
        tap = pl.LampTap(BrokenInner(), lamp)
        tap.emit("rx", "<p1 MAIN>")
        self.assertEqual(lamp.shown, ["G"])


class FeedLampTests(unittest.TestCase):
    """A socket pair stands in for mega_feed's lamp socket: 'theirs' plays mega_feed, 'ours' is the lamp's end."""

    def setUp(self):
        self.ours, self.theirs = socket.socketpair()
        self.theirs.settimeout(2)
        self.pending = b""
        self.connects = []
        self.lamp = pl.FeedLamp("fake.sock", connect_fn=self.connect, heartbeat_s=30)

    def connect(self, path):
        self.connects.append(path)
        return self.ours.dup()

    def tearDown(self):
        self.lamp.close()
        self.theirs.close()
        self.ours.close()

    def line(self, end=None):
        end = end or self.theirs
        while b"\n" not in self.pending:
            chunk = end.recv(64)
            if not chunk:
                raise AssertionError("socket closed")
            self.pending += chunk
        text, self.pending = self.pending.split(b"\n", 1)
        return text.decode()

    def assert_nothing_written(self):
        self.theirs.settimeout(0.3)
        try:
            with self.assertRaises(socket.timeout):
                self.theirs.recv(64)
        finally:
            self.theirs.settimeout(2)

    def test_opening_shows_unknown_then_each_change_once(self):
        self.lamp.open()
        self.assertEqual(self.connects, ["fake.sock"])
        self.assertEqual(self.line(), "F")
        self.lamp.show("G")
        self.assertEqual(self.line(), "G")
        self.lamp.show("G")  # no change, so nothing is written
        self.assert_nothing_written()
        self.lamp.show("R")
        self.assertEqual(self.line(), "R")

    def test_only_lamp_letters_are_sent(self):
        self.lamp.open()
        self.assertEqual(self.line(), "F")
        for junk in ("X", "<1>", "", "GG", "?"):
            self.lamp.show(junk)
        self.assert_nothing_written()

    def test_the_letter_is_repeated_while_open(self):
        lamp = pl.FeedLamp("fake.sock", connect_fn=self.connect, heartbeat_s=0.05)
        lamp.open()
        try:
            self.assertEqual([self.line(), self.line(), self.line()], ["F", "F", "F"])
        finally:
            lamp.close()

    def test_close_shows_unknown_and_disconnects(self):
        self.lamp.open()
        self.assertEqual(self.line(), "F")
        self.lamp.show("G")
        self.assertEqual(self.line(), "G")
        self.lamp.close()
        self.ours.close()   # the test's own copy; the lamp's copy is closed by close()
        self.assertEqual(self.line(), "F")
        self.assertEqual(self.theirs.recv(64), b"")   # end of file: mega_feed sees the client go

    def test_a_feed_that_is_not_running_raises_oserror_and_the_lamp_stays_quiet(self):
        def refused(path):
            raise ConnectionRefusedError("mega_feed is not running")

        lamp = pl.FeedLamp("fake.sock", connect_fn=refused)
        with self.assertRaises(OSError):
            lamp.open()
        lamp.show("G")  # must not raise: the lamp is simply not running
        lamp.close()

    def test_the_heartbeat_reconnects_after_the_feed_restarts(self):
        second_ours, second_theirs = socket.socketpair()
        second_theirs.settimeout(2)
        ends = [self.ours.dup(), second_ours]
        lamp = pl.FeedLamp("fake.sock", connect_fn=lambda path: ends.pop(0), heartbeat_s=0.05)
        try:
            lamp.open()
            self.assertEqual(self.line(), "F")
            lamp.show("G")
            self.theirs.close()   # mega_feed stops
            self.ours.close()
            got = b""
            while b"G\n" not in got:   # the next mega_feed gets the current letter from the heartbeat
                got += second_theirs.recv(64)
        finally:
            lamp.close()
            second_theirs.close()
        self.theirs, self.ours = socket.socketpair()   # for tearDown

    def test_show_and_close_never_wait_for_the_socket(self):
        class StuckSocket:
            """A mega_feed that never reads: every send hangs."""
            def settimeout(self, t):
                pass

            def sendall(self, data):
                time.sleep(2)

            def close(self):
                pass

        lamp = pl.FeedLamp("fake.sock", connect_fn=lambda path: StuckSocket(), heartbeat_s=30)
        lamp.open()
        start = time.monotonic()
        for letter in "GBRGF":
            lamp.show(letter)
        lamp.close()
        self.assertLess(time.monotonic() - start, 0.1)   # the stop sequence is never held up by the lamp

    def test_lamp_socket_path(self):
        with mock.patch.dict(os.environ, {pl.LAMP_SOCKET_ENV: "/x/y.sock"}):
            self.assertEqual(pl.lamp_socket_path(), "/x/y.sock")
        env = {k: v for k, v in os.environ.items() if k != pl.LAMP_SOCKET_ENV}
        env["XDG_RUNTIME_DIR"] = "/run/user/1234"
        with mock.patch.dict(os.environ, env, clear=True):
            self.assertEqual(pl.lamp_socket_path(), "/run/user/1234/kitt-mega-lamp.sock")

    def test_lamp_socket_path_run_user_and_tmp_fallbacks(self):
        env = {k: v for k, v in os.environ.items() if k not in (pl.LAMP_SOCKET_ENV, "XDG_RUNTIME_DIR")}
        with mock.patch.dict(os.environ, env, clear=True), \
                mock.patch.object(pl.os, "getuid", create=True, return_value=1234), \
                mock.patch.object(pl.os.path, "isdir", return_value=True):
            self.assertEqual(pl.lamp_socket_path(), os.path.join("/run/user/1234", "kitt-mega-lamp.sock"))
        with mock.patch.dict(os.environ, env, clear=True), \
                mock.patch.object(pl.os, "getuid", create=True, return_value=1234), \
                mock.patch.object(pl.os.path, "isdir", return_value=False):
            self.assertEqual(pl.lamp_socket_path(), "/tmp/kitt-mega-lamp-1234.sock")

    def test_nothing_here_opens_a_serial_port(self):
        source = pathlib.Path(pl.__file__).read_text()
        for name in ("os.open", "termios", "fcntl", "/dev/tty"):
            self.assertNotIn(name, source)


class RunningTests(unittest.TestCase):
    def test_green_blinks_only_while_a_train_is_known_running(self):
        belief = pl.PowerBelief()
        belief.feed("<p1 MAIN>")
        self.assertEqual(belief.letter(), "G")
        belief.set_running(True)
        self.assertEqual(belief.letter(), "B")
        belief.set_running(False)
        self.assertEqual(belief.letter(), "G")

    def test_running_does_not_show_while_unknown_or_off(self):
        belief = pl.PowerBelief()
        belief.set_running(True)
        self.assertEqual(belief.letter(), "F")
        belief.feed("<p0 MAIN>")
        self.assertEqual(belief.letter(), "R")

    def test_reset_clears_running(self):
        belief = pl.PowerBelief()
        belief.feed("<p1 MAIN>")
        belief.set_running(True)
        belief.reset()
        self.assertEqual(belief.letter(), "F")
        belief.feed("<p1 MAIN>")
        self.assertEqual(belief.letter(), "G")

    def test_running_reporter_blinks_green_then_back_to_solid(self):
        lamp = FakeLamp()
        belief = pl.PowerBelief()
        tap = pl.LampTap(FakeInner(), lamp, belief)
        report = pl.running_reporter(belief, lamp)
        tap.emit("rx", "<p1 MAIN>")
        report(True)
        report(False)
        self.assertEqual(lamp.shown, ["G", "B", "G"])

    def test_a_failing_lamp_does_not_stop_the_running_report(self):
        class BrokenLamp:
            def show(self, letter):
                raise RuntimeError("lamp broke")

        report = pl.running_reporter(pl.PowerBelief(), BrokenLamp())
        report(True)   # must not raise


if __name__ == "__main__":
    unittest.main()
