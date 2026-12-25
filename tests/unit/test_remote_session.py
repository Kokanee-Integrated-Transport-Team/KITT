"""S57: a remote KITT LINK session is view only in every mode (D-497, widening D-375); a running
screen-sharing server counts as remote (D-496); every stop stays (D-495). Unit tests only: no hardware."""

from __future__ import annotations

import ast
import json
import os
import pathlib
import tempfile
import unittest

from services.pi_services import admin_token as at
from services.pi_services import kitt_admin as ka
from services.pi_services import link_admin as lad
from services.pi_services import remote_session as rs
from services.pi_services import throttle_gui as tg
from services.pi_services import throttle_modes as tm
from tests.unit import test_kitt_admin as tka
from tests.unit import test_throttle as tt

PI = pathlib.Path(__file__).resolve().parents[2] / "services" / "pi_services"


def fake_proc(root: pathlib.Path, procs) -> pathlib.Path:
    """procs: {pid: (comm, ppid)}. Writes /proc/<pid>/stat and /proc/<pid>/comm."""
    for pid, (comm, ppid) in procs.items():
        folder = root / str(pid)
        folder.mkdir(parents=True)
        (folder / "stat").write_text(f"{pid} ({comm}) S {ppid} 0 0\n", encoding="utf-8")
        (folder / "comm").write_text(comm[:15] + "\n", encoding="utf-8")
    return root


class DetectionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name) / "proc"

    def local(self):
        return fake_proc(self.root, {500: ("python3", 400), 400: ("bash", 300), 300: ("lxterminal", 1)})

    def test_each_remote_variable_gives_a_reason(self) -> None:
        proc = self.local()
        for name in rs._REMOTE_ENV:
            with self.subTest(name=name):
                self.assertIn(name, rs.remote_reason({name: "x"}, proc, pid=500))

    def test_each_remote_parent_gives_a_reason(self) -> None:
        for parent in ("sshd", "tmux: server", "mosh-server", "SCREEN"):
            with self.subTest(parent=parent):
                root = fake_proc(pathlib.Path(self.tmp.name) / parent.replace(":", "").replace(" ", "_"),
                                 {500: ("python3", 400), 400: (parent, 1)})
                self.assertIn(parent, rs.remote_reason({}, root, pid=500))

    def test_a_running_screen_sharing_server_with_no_viewer_is_remote(self) -> None:
        for server in sorted(rs.SCREEN_SHARE_SERVERS):
            with self.subTest(server=server):
                root = fake_proc(pathlib.Path(self.tmp.name) / server,
                                 {500: ("python3", 1), 900: (server, 1)})    # 15-character comm
                reason = rs.remote_reason({}, root, pid=500)
                self.assertIn("screen-sharing server", reason)
                self.assertIn(server[:15], reason)

    def test_local_session_gives_none(self) -> None:
        self.assertIsNone(rs.remote_reason({}, self.local(), pid=500))

    def test_unreadable_own_entry_is_remote(self) -> None:
        reason = rs.remote_reason({}, self.local(), pid=777)
        self.assertIn("unknown", reason)

    def test_unlistable_proc_is_remote(self) -> None:
        self.assertIn("unknown", rs.screen_share_server(pathlib.Path(self.tmp.name) / "missing"))

    def test_a_detector_error_is_remote(self) -> None:
        class Broken(dict):
            def get(self, *_):
                raise RuntimeError("boom")
        self.assertIn("unknown", rs.remote_reason(Broken(), self.local(), pid=500))

    def test_raspberry_pi_connect_names_are_pinned_unverified(self) -> None:
        source = (PI / "remote_session.py").read_text(encoding="utf-8")
        self.assertIn("UNVERIFIED", source)
        self.assertIn("wayvnc", rs.SCREEN_SHARE_SERVERS)

    def test_supervised_drive_keeps_the_moved_names(self) -> None:
        from services.pi_services import supervised_drive as sd   # imported here: it needs POSIX signals

        self.assertIs(sd.remote_ancestor, rs.remote_ancestor)
        self.assertIs(sd.REMOTE_PARENTS, rs.REMOTE_PARENTS)


class Remote:
    """An injectable detector: local (None) until ``reason`` is set."""

    def __init__(self, reason=None) -> None:
        self.reason = reason
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if isinstance(self.reason, Exception):
            raise self.reason
        return self.reason


class SessionViewOnlyTests(tka.AdminBase):
    """A Console as in test_kitt_admin's ConsoleTests, with a remote stub."""

    text = tka.ConsoleTests.text

    def setUp(self) -> None:
        super().setUp()
        self.orders = []
        self.names = ["Sam Lee", "Alex Chen", "Jordan"]

        def order(qty, name, new):
            self.orders.append((qty, name, new))
            return f"Ordered {qty} for {name}."

        self.data = ka.ConsoleData(status=lambda: "CSB1: power on", locos=lambda: ["6313"],
                                   users=lambda: list(self.names), order=order, stats=lambda: "3 orders")
        self.remote = Remote()
        self.marker = pathlib.Path(self.tmp.name)
        self.s = ka.AdminSession(user="tester", audit=self.audit, pam=self.pam, group=tka.in_sudo,
                                 clock=self.clock, wall=lambda: 1_800_000_000.0, remote=self.remote,
                                 marker_folder=self.marker, token_path=pathlib.Path(self.tmp.name) / "proof.json")
        self.c = ka.Console(self.s, self.data)

    def events(self):
        return [r["event"] for r in self.records()]

    def test_default_detector_is_remote_reason(self) -> None:
        self.assertIs(ka.AdminSession(user="x", audit=None)._remote, rs.remote_reason)

    def test_local_session_keeps_every_right(self) -> None:
        self.assertFalse(self.s.read_only())
        self.c.feed("order 2 Sam Lee")
        self.assertEqual(self.orders, [(2, "Sam Lee", False)])

    def assert_order_refused(self) -> None:
        result = self.c.feed("order 2 Sam Lee")
        self.assertIn("D-497", self.text(result))
        self.assertEqual(self.orders, [])

    def test_order_refused_remotely_in_normal_mode(self) -> None:
        self.remote.reason = "SSH_CONNECTION is set"
        self.assert_order_refused()
        self.assertIn("output_refused", self.events())

    def test_order_refused_remotely_in_admin_and_developer_mode(self) -> None:
        self.remote.reason = "tmux among this program's parent processes"
        for word in ("admin", "dev"):
            with self.subTest(mode=word):
                self.c.feed(word)
                result = self.c.feed(tka.GOOD)
                self.assertIn("VIEW ONLY", self.text(result))
                self.assertIn("D-497", self.text(result))
                self.assert_order_refused()
        self.assertFalse(self.s._token)                           # a remote session never has a proof
        self.assertFalse((pathlib.Path(self.tmp.name) / "proof.json").exists())

    def test_pending_yes_is_refused_when_the_session_turns_remote(self) -> None:
        self.c.feed("order 1 New Person")                          # asks for yes
        self.remote.reason = "screen-sharing server wayvnc is running"
        result = self.c.feed("yes")
        self.assertIn("D-497", self.text(result))
        self.assertEqual(self.orders, [])

    def test_views_still_work_and_whoami_says_view_only(self) -> None:
        self.remote.reason = "STY is set"
        for word in ("help", "status", "locos", "users", "stats"):
            self.assertNotIn("Refused", self.text(self.c.feed(word)), word)
        self.assertIn("view only: remote", self.text(self.c.feed("whoami")))
        self.assertIn("View only", self.text(self.c.feed("status")))

    def test_latch_mid_session_returns_view_only_once_and_writes_marker(self) -> None:
        self.c.feed("dev")
        self.c.feed(tka.GOOD)
        self.assertTrue(self.s.is_developer())
        self.remote.reason = "screen-sharing server wayvnc is running"
        self.clock.t += ka.REMOTE_CHECK_S
        result = self.c.poll()
        self.assertEqual(result.action, ka.ACTION_VIEW_ONLY)
        again = self.c.poll()
        self.assertTrue(again is None or again.action != ka.ACTION_VIEW_ONLY)    # once per latch
        self.assertEqual(self.events().count("view_only"), 1)
        record = json.loads((self.marker / at.VIEW_ONLY_FILE).read_text())
        self.assertEqual(record["pid"], os.getpid())
        self.assertFalse(self.s._token)                           # the proof is gone: throttle debug ends
        self.remote.reason = None                                 # viewer gone: the latch stays
        self.clock.t += ka.REMOTE_CHECK_S
        self.c.feed("exit")
        self.assertTrue(self.s.read_only())
        self.s.leave()
        self.assertTrue(self.s.read_only())

    def test_latch_without_a_marker_folder_fails_closed(self) -> None:
        self.s.marker_folder = None
        self.remote.reason = "SSH_CONNECTION is set"
        self.s.check_remote(force=True)
        self.assertIn("No private runtime folder", self.s.marker_problem)
        self.assertIn("view_only_marker_failed", self.events())

    def test_a_detector_that_raises_is_view_only(self) -> None:
        self.remote.reason = RuntimeError("no /proc")
        self.assertIn("D-497", self.s.may_output("MUTE"))


class MarkerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = pathlib.Path(self.tmp.name)

    @unittest.skipUnless(os.name == "posix", "POSIX file modes and uids")
    def test_marker_names_the_opener(self) -> None:
        at.write_view_only(self.folder, 4242, "SSH_TTY is set")
        if hasattr(os, "getuid"):
            self.assertEqual((self.folder / at.VIEW_ONLY_FILE).stat().st_mode & 0o777, 0o600)
            self.assertEqual(at.view_only(self.folder, 4242, lambda pid: True), "SSH_TTY is set")
        self.assertEqual(at.view_only(self.folder, 4243, lambda pid: True), "")
        self.assertEqual(at.view_only(self.folder, 4242, lambda pid: False), "")
        self.assertTrue(at.clear_view_only(self.folder, 4242))
        self.assertEqual(at.view_only(self.folder, 4242, lambda pid: True), "")

    @unittest.skipUnless(os.name == "posix", "POSIX file modes and uids")
    def test_damaged_or_open_marker_fails_closed(self) -> None:
        path = self.folder / at.VIEW_ONLY_FILE
        path.write_text("{not json")
        os.chmod(path, 0o600)
        self.assertIn("damaged", at.view_only(self.folder, 1, lambda pid: True))
        os.chmod(path, 0o644)
        self.assertIn("other users", at.view_only(self.folder, 1, lambda pid: True))

    def test_link_pid_is_taken_from_the_environment(self) -> None:
        env = {at.LINK_PID_ENV: "321"}
        self.assertEqual(at.take_link_pid(env), 321)
        self.assertNotIn(at.LINK_PID_ENV, env)
        self.assertEqual(at.take_link_pid({}), 0)


class ThrottleViewOnlyTests(unittest.TestCase):
    def setUp(self) -> None:
        tt.SessionTests.setUp(self)
        self.addCleanup(self.tmp.cleanup)
        self.marker = ""
        self.session.view_only_check = lambda: self.marker
        self.session.ir_clear = dict(tt.IR_FITTED)

    feed = tt.SessionTests.feed
    place = tt.SessionTests.place

    def commands(self):
        return [c for _, c, _ in self.session.sent]

    def assert_everything_refused(self) -> None:
        for name, call in (("speed", lambda: self.session.set_speed(6313, 20, True)),
                           ("function", lambda: self.session.function(6313, 8, True)),
                           ("turnout", lambda: self.session.turnout("T1", True)),
                           ("raw", lambda: self.session.raw("<t 6313 20 1>", "CONFIRM")),
                           ("add loco", lambda: self.session.add_loco(645)),
                           ("interlock off", lambda: self.session.set_interlock(False, tt.GOOD)),
                           ("row rules", lambda: self.session.set_row_rules(False)),
                           ("override halt", lambda: self.session.override_halt("CONFIRM")),
                           ("release", lambda: self.session.release_from_order("CONFIRM")),
                           ("semi", lambda: self.session.choose(tm.SEMI)),
                           ("full", lambda: self.session.choose(tm.FULL, tt.GOOD)),
                           ("debug", lambda: self.session.choose(tm.DEBUG, tt.GOOD, "CONFIRM"))):
            with self.subTest(action=name):
                ok, text = call()
                self.assertFalse(ok)
                self.assertIn("D-497", text)
        self.assertIsNone(self.session.mode)

    def test_full_control_stops_at_once_when_the_marker_appears(self) -> None:
        self.place(c6313=("west_curve", "south_main"))
        self.assertTrue(self.session.choose(tm.FULL, tt.GOOD)[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.marker = "SSH_CONNECTION is set"                    # no clock step: no 2 s cache
        self.assert_everything_refused()
        self.assertIn(tm.cmd_speed(6313, 0, True), self.commands())
        self.assertFalse(self.session.full_unlocked)
        audit = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(any("D-497" in json.dumps(r) for r in audit))

    def test_debug_stops_every_driven_loco(self) -> None:
        self.place(c6313=("west_curve", "south_main"), c645=("west_curve", "south_main"))
        self.assertTrue(self.session.choose(tm.DEBUG, tt.GOOD, "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(645)[0])
        self.marker = "screen-sharing server wayvnc is running"
        self.clock.t += at.CHECK_S                                # tick reads the marker every CHECK_S
        self.assertIn("VIEW ONLY", self.session.tick())
        self.assertIn(tm.cmd_speed(645, 0, True), self.commands())
        self.assertEqual(self.session.extra, [])
        self.assertIsNone(self.session.mode)

    def test_stop_and_estop_still_work(self) -> None:
        self.marker = "TMUX is set"
        self.assertTrue(self.session.stop(6313)[0])
        self.assertTrue(self.session.estop()[0])

    def test_a_check_that_raises_is_view_only(self) -> None:
        def broken():
            raise OSError("gone")
        self.session.view_only_check = broken
        self.assertIn("D-497", self.session.set_speed(6313, 20, True)[1])

    def test_window_without_opener_is_unchanged(self) -> None:
        self.session.view_only_check = None
        self.assertEqual(self.session.view_only_refusal(), "")

    def test_view_only_latches_for_the_life_of_the_window(self) -> None:
        self.marker = "SSH_CONNECTION is set"
        self.assertIn("D-497", self.session.view_only_refusal())
        self.marker = ""                                         # KITT LINK closed: marker gone
        self.clock.t += at.CHECK_S
        self.assert_everything_refused()

    def test_own_remote_check_covers_a_window_from_a_shell(self) -> None:
        self.session.view_only_check = None
        self.session.remote_check = lambda: "sshd among this program's parent processes"
        self.assert_everything_refused()

    def test_own_remote_check_that_raises_is_view_only(self) -> None:
        def broken():
            raise OSError("gone")
        self.session.remote_check = broken
        self.assertIn("D-497", self.session.view_only_refusal())

    def test_clear_stop_is_refused_while_view_only(self) -> None:
        self.assertTrue(self.session.estop()[0])
        self.marker = "TMUX is set"
        ok, text = self.session.clear_stop("ON")
        self.assertFalse(ok)
        self.assertIn("D-497", text)
        self.assertTrue(self.session.stop_latch)

    def test_marker_check_fails_closed_without_a_private_folder(self) -> None:
        self.assertIsNone(tg.marker_check(0, None))
        self.assertTrue(tg.marker_check(4242, None)())
        folder = pathlib.Path(self.tmp.name)
        self.assertEqual(tg.marker_check(4242, folder / at.FILE_NAME)(), "")

    def test_unusable_marker_says_local_cannot_be_confirmed(self) -> None:
        # The marker folder cannot be used: still view only (D-001), but the text does not call it remote.
        self.marker = "no private runtime folder ($XDG_RUNTIME_DIR) to read KITT LINK's view-only marker"
        why = self.session.view_only_refusal()
        self.assertIn("KITT cannot confirm this session is local", why)
        self.assertNotIn("session is remote", why)
        self.assertEqual(tg.session_text("SSH_CONNECTION is set"), "this session is remote")
        self.assertEqual(tg.session_text("the view-only marker is damaged"),
                         "KITT cannot confirm this session is local")


def _functions(name: str):
    tree = ast.parse((PI / name).read_text(encoding="utf-8"))
    return {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}, tree


class GuiGateTests(unittest.TestCase):
    """Static: every KITT LINK path that sends or changes state calls the D-497 gate; stops never do."""

    GATED = ("start_lap", "run_selected", "mute_toggled", "open_throttle", "halt_ack_clicked", "eye_apply",
             "eye_clicked", "roster_edit", "admin_allowed", "console_order", "acknowledge_alarms",
             "acknowledge_stops")
    ORDERS = ("place", "cancel", "requeue", "answer", "switch_place")

    def setUp(self) -> None:
        self.fns, self.tree = _functions("link_monitor_gui.py")

    def calls(self, fn, name: str) -> int:
        return sum(1 for n in ast.walk(fn) if isinstance(n, ast.Call) and ast.unparse(n.func).endswith(name))

    def test_each_refused_path_calls_the_gate(self) -> None:
        for name in self.GATED:
            with self.subTest(path=name):
                self.assertGreaterEqual(self.calls(self.fns[name], "may_output"), 1)

    def test_orders_tab_paths_call_the_gate(self) -> None:
        cls = next(n for n in ast.walk(self.tree) if isinstance(n, ast.ClassDef) and n.name == "OrdersTab")
        methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
        self.assertIn("'may_output'", ast.unparse(methods["refused"]))
        for name in self.ORDERS:
            with self.subTest(path=name):
                self.assertGreaterEqual(self.calls(methods[name], "self.refused"), 1)
        # place: at the start, and again after each question, before the later queue.place calls
        self.assertGreaterEqual(self.calls(methods["place"], "self.refused"), 3)
        # requeue: at the start, and again after its question (D-497)
        self.assertGreaterEqual(self.calls(methods["requeue"], "self.refused"), 2)
        # a place's switch: the module asks the gate again just before it writes
        self.assertIn("self.session.may_output", ast.unparse(methods["switch_place"]))
        # Cancel beside a clock goes through cancel, which asks before and after its question
        self.assertEqual(self.calls(methods["cancel_clock"], "self.cancel"), 1)
        self.assertGreaterEqual(self.calls(methods["cancel"], "self.refused"), 2)

    def test_acknowledging_passes_the_gate_on(self) -> None:
        """The alarm log and stop_ack.json are written by modules that ask session.may_output themselves."""
        for name in ("acknowledge_alarms", "acknowledge_stops"):
            call = next(n for n in ast.walk(self.fns[name]) if isinstance(n, ast.Call)
                        and ast.unparse(n.func) == f"panels.{name}")
            self.assertEqual(ast.unparse(call.args[-1]), "session.may_output")

    def test_lap_input_needs_developer_and_not_read_only(self) -> None:
        source = (PI / "link_monitor_gui.py").read_text(encoding="utf-8")
        self.assertIn("set_input_enabled(session.is_developer() and not session.read_only())", source)
        self.assertIn("lad.lap_key(session.is_developer() and not session.read_only()", source)

    def test_view_only_stops_the_laps(self) -> None:
        self.assertGreaterEqual(self.calls(self.fns["console_show"], "ldb.stop_laps"), 1)
        self.assertIn("ACTION_VIEW_ONLY", ast.unparse(self.fns["console_show"]))

    def test_stops_never_call_the_gate(self) -> None:
        self.assertEqual(self.calls(self.fns["stop_lap"], "may_output"), 0)
        throttle, _ = _functions("throttle_gui.py")
        for name in ("stop", "estop", "leave"):
            with self.subTest(stop=name):
                self.assertNotIn("view_only", ast.unparse(throttle[name]))
        # clear_stop lifts the EMERGENCY STOP latch: not a stop, so it is gated (D-497)
        self.assertIn("view_only_refusal", ast.unparse(throttle["clear_stop"]))

    def test_console_order_and_place_call_the_gate(self) -> None:
        fns, _ = _functions("kitt_admin.py")
        for name in ("_order", "_place"):
            self.assertIn("may_output", ast.unparse(fns[name]))

    def test_banner_shows_view_only(self) -> None:
        self.assertIn("VIEW ONLY, REMOTE (D-497)", lad.banner_text("pi", 600, developer=True, read_only=True))
        self.assertNotIn("VIEW ONLY", lad.banner_text("pi", 600))


if __name__ == "__main__":
    unittest.main()
