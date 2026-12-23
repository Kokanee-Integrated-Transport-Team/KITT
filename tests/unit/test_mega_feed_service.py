"""The systemd user service that starts mega_feed (deploy/systemd/user/kitt-mega-feed.service) and its installer.

Nothing here opens a serial device, enables a service or talks to systemd: the installer runs with --dest in a
temporary directory and --no-reload, and mega_feed's main() is only run where it stops before the port.
"""

from __future__ import annotations

import os
import pathlib
import subprocess
import signal
import tempfile
import threading
import unittest
from unittest import mock

from services.pi_services import mega_feed as mf

REPO = pathlib.Path(__file__).resolve().parents[2]
USER_UNITS = REPO / "deploy" / "systemd" / "user"
UNIT = USER_UNITS / "kitt-mega-feed.service"
INSTALLER = USER_UNITS / "install-mega-feed.sh"
ENV_EXAMPLE = USER_UNITS / "mega-feed.env.example"
MEGA_FEED = REPO / "services" / "pi_services" / "mega_feed.py"
BY_ID = "/dev/serial/by-id/usb-Arduino__www.arduino.cc__0042_95736323632351F0B0B1-if00"
CH340 = "/dev/serial/by-id/usb-1a86_USB2.0-Serial-if00-port0"   # how a CH340 such as the EX-CSB1 appears


def unit_settings(text: str) -> dict:
    """{(section, key): [values]} from a systemd unit, comments left out."""
    settings: dict = {}
    section = ""
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1]
            continue
        key, _, value = line.partition("=")
        settings.setdefault((section, key.strip()), []).append(value.strip())
    return settings


class UnitTemplateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.settings = unit_settings(UNIT.read_text())

    def one(self, section: str, key: str) -> str:
        values = self.settings.get((section, key))
        self.assertIsNotNone(values, f"[{section}] {key}= missing")
        self.assertEqual(len(values), 1, f"[{section}] {key}= set more than once")
        return values[0]

    def test_it_runs_mega_feed_from_the_checkout_with_the_lamp(self) -> None:
        self.assertEqual(self.one("Service", "WorkingDirectory"), "@REPO@")
        exec_start = self.one("Service", "ExecStart").split()
        self.assertEqual(exec_start[:3], ["/usr/bin/python3", "-m", "services.pi_services.mega_feed"])
        self.assertNotIn("--no-lamp", exec_start)   # the lap's lamp needs the socket
        self.assertNotIn("--port", exec_start)      # the port is the one setting, from the environment file

    def test_the_port_comes_from_one_setting_and_never_a_tty_number(self) -> None:
        self.assertEqual(self.one("Service", "EnvironmentFile"), "%h/.config/kitt/mega-feed.env")  # no "-": required
        for (section, key), values in self.settings.items():
            for value in values:
                self.assertNotIn("/dev/tty", value, f"[{section}] {key}={value}")
        self.assertNotIn("ttyACM", UNIT.read_text())
        example = [line for line in ENV_EXAMPLE.read_text().splitlines() if line and not line.startswith("#")]
        self.assertEqual(len(example), 1)
        key, _, value = example[0].partition("=")
        self.assertEqual(key, mf.PORT_SETTING)
        self.assertTrue(value.startswith(mf.BY_ID_DIR), value)

    def test_it_restarts_only_on_failure_and_not_into_a_running_feed(self) -> None:
        self.assertEqual(self.one("Service", "Restart"), "on-failure")   # a stop by hand stays stopped
        self.assertGreaterEqual(float(self.one("Service", "RestartSec")), 2)
        self.assertEqual(self.one("Service", "RestartPreventExitStatus").split(),
                         [str(mf.EXIT_ALREADY_RUNNING), str(mf.EXIT_NO_PORT)])
        self.assertIn(("Unit", "StartLimitBurst"), self.settings)

    def test_it_is_a_user_service_started_at_login(self) -> None:
        self.assertEqual(self.one("Install", "WantedBy"), "default.target")
        for key in ("User", "Group"):
            self.assertNotIn(("Service", key), self.settings)   # runs as the owner, in their XDG_RUNTIME_DIR


class InstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.dest = pathlib.Path(self.dir.name) / "systemd" / "user"

    def tearDown(self) -> None:
        self.dir.cleanup()

    def install(self, *args: str) -> subprocess.CompletedProcess:
        env = dict(os.environ, HOME=self.dir.name, XDG_CONFIG_HOME=os.path.join(self.dir.name, "config"))
        return subprocess.run(["sh", str(INSTALLER), "--dest", str(self.dest), "--no-reload", *args],
                              capture_output=True, text=True, env=env, timeout=30)

    def test_it_writes_the_unit_for_this_checkout(self) -> None:
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        written = (self.dest / "kitt-mega-feed.service").read_text()
        self.assertNotIn("@REPO@", written)
        settings = unit_settings(written)
        self.assertEqual(settings[("Service", "WorkingDirectory")], [str(REPO)])
        self.assertIn("systemctl --user enable --now kitt-mega-feed.service", result.stdout)
        self.assertIn("KITT_MEGA_PORT", result.stdout)   # no ~/.config/kitt/mega-feed.env yet: it says so

    def test_it_says_nothing_about_the_port_once_the_setting_file_exists(self) -> None:
        envfile = pathlib.Path(self.dir.name) / ".config" / "kitt" / "mega-feed.env"
        envfile.parent.mkdir(parents=True)
        envfile.write_text(f"KITT_MEGA_PORT={BY_ID}\n")
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("KITT_MEGA_PORT", result.stdout)

    def test_it_refuses_a_folder_without_mega_feed(self) -> None:
        empty = pathlib.Path(self.dir.name) / "not-kitt"
        empty.mkdir()
        result = self.install("--repo", str(empty))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dest / "kitt-mega-feed.service").exists())

    def test_it_never_enables_or_starts_anything(self) -> None:
        for raw in INSTALLER.read_text().splitlines():
            line = raw.strip()
            if line.startswith(("#", "echo")):
                continue
            for word in ("enable", " start", "restart", "/dev/tty"):
                self.assertNotIn(word, line, f"installer runs: {line}")


class AlreadyRunningTests(unittest.TestCase):
    def test_a_second_feed_exits_with_the_status_systemd_does_not_restart(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lamp = os.path.join(tmp, "lamp.sock")
            running = mf.LampServer(lamp, mf.LampRelay(None))
            running.start()
            try:
                # main() stops at the lamp socket, before it would open the port.
                with mock.patch.dict(os.environ, {mf.PORT_SETTING: BY_ID}):
                    status = mf.main(["--lamp-socket", lamp, "--socket", os.path.join(tmp, "tap.sock")])
            finally:
                running.close()
        self.assertEqual(status, mf.EXIT_ALREADY_RUNNING)

    def test_a_live_lamp_socket_raises_feed_already_running(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lamp = os.path.join(tmp, "lamp.sock")
            running = mf.LampServer(lamp, mf.LampRelay(None))
            running.start()
            try:
                with self.assertRaises(mf.FeedAlreadyRunning):
                    mf.bind_lamp_socket(lamp)
            finally:
                running.close()


REAL_RUN = mf.run


class PortSettingTests(unittest.TestCase):
    """R-12: the Mega's port is one /dev/serial/by-id/ setting. No serial device is opened here: run() and
    os.open are replaced, and a refusal returns before anything else starts."""

    def setUp(self) -> None:
        saved = {sig: signal.getsignal(sig) for sig in (signal.SIGINT, signal.SIGTERM)}
        self.addCleanup(lambda: [signal.signal(sig, handler) for sig, handler in saved.items()])
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.calls: list = []
        patches = [mock.patch.object(mf, "run", lambda path, baud, tap, stop, relay=None: self.calls.append(path)),
                   mock.patch.object(mf, "LampServer", side_effect=AssertionError("the lamp server was started")),
                   mock.patch.object(mf.os, "open", side_effect=AssertionError("a port was opened")),
                   mock.patch.object(mf, "open_port", side_effect=AssertionError("a port was opened"))]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def main(self, environ: dict, lamp: bool = False) -> tuple:
        env = {k: v for k, v in os.environ.items() if k != mf.PORT_SETTING}
        env.update(environ)
        with mock.patch.dict(os.environ, env, clear=True), \
                mock.patch.object(mf.lt, "LinkTap") as link_tap, \
                mock.patch("sys.stderr") as stderr:
            args = ["--socket", os.path.join(self.dir.name, "tap.sock"), "--duration", "0.01"]
            status = mf.main(args if lamp else ["--no-lamp", *args])
        said = "".join(str(call.args[0]) for call in stderr.write.call_args_list if call.args)
        return status, said, link_tap

    def test_a_missing_setting_refuses_to_start_and_names_the_setting(self) -> None:
        for environ in ({}, {mf.PORT_SETTING: ""}, {mf.PORT_SETTING: "  "}):
            for lamp in (False, True):   # with the lamp on, the patched LampServer fails if it is reached
                with self.subTest(environ=environ, lamp=lamp):
                    status, said, link_tap = self.main(environ, lamp=lamp)
                    self.assertEqual(status, mf.EXIT_NO_PORT)
                    self.assertIn("KITT_MEGA_PORT", said)
                    link_tap.assert_not_called()
        for environ in ({},):
            with self.subTest(environ=environ):
                status, said, link_tap = self.main(environ)
                self.assertEqual(status, mf.EXIT_NO_PORT)
                self.assertIn("KITT_MEGA_PORT", said)
                self.assertIn("not started", said)
                link_tap.assert_not_called()   # it refuses before anything starts
        self.assertEqual(self.calls, [])

    def test_a_path_not_under_serial_by_id_is_refused(self) -> None:
        for bad in ("/dev/ttyACM0", "/dev/ttyUSB0", "ttyACM0", "/dev/serial/by-id/", "/dev/serial/by-id",
                    "/dev/serial/by-path/platform-xhci-hcd.0-usb-0:1:1.0", "/dev/serial/by-id/../../ttyACM0",
                    "/dev/serial/by-id/sub/usb-Arduino-if00", BY_ID + " ", BY_ID + "\n--no-lamp",
                    "/tmp/dev/serial/by-id/usb-Arduino-if00", CH340, "/dev/serial/by-id/usb-FTDI_FT232R-if00-port0"):
            with self.subTest(value=bad):
                status, said, link_tap = self.main({mf.PORT_SETTING: bad}, lamp=True)
                self.assertEqual(status, mf.EXIT_NO_PORT)
                self.assertIn("KITT_MEGA_PORT", said)
                link_tap.assert_not_called()
                with self.assertRaises(mf.PortSettingError):
                    mf.mega_port({mf.PORT_SETTING: bad})
        self.assertEqual(self.calls, [])

    def test_a_by_id_path_is_used_as_given(self) -> None:
        status, said, _ = self.main({mf.PORT_SETTING: BY_ID})
        self.assertEqual(status, 0, said)
        self.assertEqual(self.calls, [BY_ID])   # not resolved, not replaced
        self.assertEqual(mf.mega_port({mf.PORT_SETTING: BY_ID}), BY_ID)

    def test_there_is_no_port_option_and_no_default_port(self) -> None:
        with mock.patch("sys.stderr"), self.assertRaises(SystemExit):
            mf.main(["--port", BY_ID])
        self.assertFalse(hasattr(mf, "DEFAULT_PORT"))

    def test_the_ch340_name_is_refused_with_a_reason(self) -> None:
        with self.assertRaisesRegex(mf.PortSettingError, "not the Mega"):
            mf.mega_port({mf.PORT_SETTING: CH340})

    def test_run_checks_the_name_and_the_link_target_before_opening(self) -> None:
        events = []
        tap = mock.Mock()
        tap.emit.side_effect = lambda *a, **k: events.append(a)
        stop = threading.Event()
        with mock.patch.object(mf.lt, "safe_emit", side_effect=lambda t, *a: events.append(a)):
            REAL_RUN(CH340, 115200, tap, stop)                       # refused name: nothing opened
            with mock.patch.object(mf.os.path, "lexists", return_value=True), \
                    mock.patch.object(mf.os.path, "realpath", return_value="/dev/ttyUSB0"):
                REAL_RUN(BY_ID, 115200, tap, stop)                   # the link leads to a ttyUSB: not opened
        self.assertEqual([e[0] for e in events], ["refused", "refused"])
        self.assertIn("not the Mega", events[0][2])
        self.assertIn("/dev/ttyUSB0", events[1][2])

    def test_the_feed_code_names_no_tty_port(self) -> None:
        source = MEGA_FEED.read_text().replace('MEGA_TTY_PREFIX = "/dev/ttyACM"', "")   # the family check
        self.assertNotIn("ttyACM0", source)
        self.assertNotIn("ttyUSB", source)
        self.assertNotIn('"/dev/tty', source)   # no port name as a string, other than the family prefix
        self.assertEqual(source.count("ttyACM"), source.count("ttyACM*"))   # only the family, in messages


if __name__ == "__main__":
    unittest.main()
