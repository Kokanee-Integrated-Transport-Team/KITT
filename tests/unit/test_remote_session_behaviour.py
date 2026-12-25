"""S57 (D-495, D-497): behavioural checks that a refused D-497 gate stops the action itself, not only
that the gate is called. KITT LINK's handlers are closures inside run_gui: each is compiled on its own
with fakes for the names it uses, so no GTK display is needed."""
from __future__ import annotations

import __future__
import ast
import os
import pathlib
import sys
import tempfile
import time
import types
import unittest
from types import SimpleNamespace
from unittest import mock

from services.pi_services import admin_token as at
from services.pi_services import kitt_admin as ka
from services.pi_services import beer_orders as bo
from services.pi_services import link_admin as lad
from services.pi_services import link_order_places as lop
from services.pi_services import remote_session as rs
from services.pi_services import throttle_gui as tg
from services.pi_services import throttle_modes as tm
from tests.unit import test_remote_session as trs
from tests.unit import test_throttle as tt

GUI = pathlib.Path(tg.__file__).with_name("link_monitor_gui.py")
REASON = "Refused: this session is remote (SSH_CONNECTION is set), so it is view only (D-497)."


def closure(name: str, ns: dict):
    """Compile run_gui's nested function ``name`` alone, with ``ns`` as its globals."""
    tree = ast.parse(GUI.read_text(encoding="utf-8"))
    run_gui = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "run_gui")
    fn = next(n for n in ast.walk(run_gui) if isinstance(n, ast.FunctionDef) and n.name == name)
    code = compile(ast.Module(body=[fn], type_ignores=[]), str(GUI), "exec",
                   flags=__future__.annotations.compiler_flag, dont_inherit=True)
    exec(code, ns)
    return ns[name]


class Recorder:
    """Any attribute is a function that records its call and returns ``returns.get(name)``."""

    def __init__(self, **returns) -> None:
        self.calls = []
        self.returns = returns

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)

        def call(*args, **kwargs):
            self.calls.append(name)
            return self.returns.get(name)
        return call


def gate(*answers):
    """A session whose may_output gives each answer in turn (the last one repeats)."""
    left = list(answers)
    asked = []

    def may_output(what):
        asked.append(what)
        return left.pop(0) if len(left) > 1 else left[0]
    return SimpleNamespace(may_output=may_output, asked=asked, is_developer=lambda: True, touch=lambda: None,
                           read_only=lambda: bool(answers[-1]), audit=Recorder().audit)


class LinkHandlerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.ldb, self.lm, self.terminal, self.refresh = Recorder(), Recorder(), Recorder(), Recorder()
        self.debug = {"starting": 0.0}
        self.scans = []

    def ns(self, session, **extra) -> dict:
        ns = {"time": time, "session": session, "debug": self.debug, "refresh": self.refresh.refresh,
              "clock": lambda: 0.0, "ldb": self.ldb, "lm": self.lm, "terminal": self.terminal,
              "scan_laps": lambda force=False: self.scans.append(force) or [], "ka": ka, "lad": lad}
        ns.update(extra)
        return ns

    def test_start_lap_refused_starts_no_lap(self) -> None:
        closure("start_lap", self.ns(gate(REASON)))(None)
        self.assertEqual((self.ldb.calls, self.lm.calls, self.terminal.calls, self.scans), ([], [], [], []))
        self.assertIn("D-497", self.debug["lap_note"])

    def test_run_selected_refused_starts_no_lap(self) -> None:
        started = []
        lro = SimpleNamespace(LAP="lap", run_rule=lambda route: ("lap", ""))
        ns = self.ns(gate(REASON), ui={"route": "r"}, route_by_key={"r": object()}, lro=lro,
                     start_lap=started.append)
        closure("run_selected", ns)(None)
        self.assertEqual(started, [])
        self.assertIn("D-497", self.debug["lap_note"])
        closure("run_selected", self.ns(gate(""), ui={"route": "r"}, route_by_key={"r": object()}, lro=lro,
                                        start_lap=started.append))(None)
        self.assertEqual(started, [None])                       # control: a local session starts it

    def mute(self, session):
        km, shown = Recorder(send_request=True), []
        ns = self.ns(session, km=km, show_mute=shown.append, mute_state_path=pathlib.Path("mute.json"))
        closure("mute_toggled", ns)(SimpleNamespace(get_active=lambda: True))
        return km, shown

    def test_mute_refused_sends_nothing_and_the_button_reverts(self) -> None:
        km, shown = self.mute(gate(REASON))
        self.assertEqual((km.calls, self.scans, shown), ([], [], [False]))
        self.assertIn("D-497", self.debug["mute_problem"])
        km, shown = self.mute(gate(""))                         # control: a local session saves and sends
        self.assertEqual(km.calls, ["write_state"])
        self.assertEqual(shown, [True])

    def console_order(self, session, live_dir=None, demo_panels=False):
        queue, changed = Recorder(place=SimpleNamespace(ok=True, message="Ordered.")), []
        ns = self.ns(session, queue=queue, users={}, pi_user="pi", orders_changed=lambda: changed.append(1),
                     lop=lop, live_dir=live_dir, demo_panels=demo_panels, bo=SimpleNamespace(CHOICE_PARTIAL="partial"))
        return closure("console_order", ns)(2, "Ron", False), queue, changed

    def test_console_order_refused_writes_no_order(self) -> None:
        (ok, text), queue, changed = self.console_order(gate(REASON))
        self.assertFalse(ok)
        self.assertIn("D-497", text)
        self.assertEqual((queue.calls, changed), ([], []))
        (ok, _), queue, _ = self.console_order(gate(""))
        self.assertTrue(ok)
        self.assertEqual(queue.calls, ["place"])

    def test_no_order_while_the_made_up_panels_are_shown(self) -> None:
        result, queue, changed = self.console_order(gate(""), demo_panels=True)
        self.assertEqual((result, queue.calls, changed), ((False, lop.DEMO_ORDERS), [], []))

    def test_console_order_needs_the_orders_tab_when_several_places_are_on(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (pathlib.Path(tmp) / lop.SWITCHES_FILE).write_text('{"version": 1, "on": {"ELEV-UNLOAD-03": true}}')
            (ok, text), queue, _ = self.console_order(gate(""), pathlib.Path(tmp))
        self.assertFalse(ok)
        self.assertEqual((text, queue.calls), ("Choose a place first. Order on the Orders tab.", []))

    def test_acknowledging_refused_writes_nothing(self) -> None:
        for name, args in (("acknowledge_alarms", (["a"], "")), ("acknowledge_stops", (["a"],))):
            panels = Recorder(**{name: (True, "Acknowledged.")})
            panels.view, shown = "view", []
            ns = dict(panels=panels, pi_user="pi", show_panels=shown.append)
            ok, text = closure(name, self.ns(gate(REASON), **ns))(*args)
            self.assertFalse(ok)
            self.assertIn("D-497", text)
            self.assertEqual((panels.calls, shown), ([], []))
            self.assertEqual(closure(name, self.ns(gate(""), **ns))(*args), (True, "Acknowledged."))   # control
            self.assertEqual((panels.calls, shown), ([name], ["view"]))

    def test_whether_a_lap_runs_is_not_known_in_a_replay(self) -> None:
        for demo, replay, run, wanted in ((True, None, True, False), (False, "x", True, None),
                                          (False, None, None, None), (False, None, False, False),
                                          (False, None, True, True)):
            ns = self.ns(gate(""), args=SimpleNamespace(demo=demo, replay=replay))
            ns["scan_laps"] = lambda run=run: self.debug.update(run=run)
            self.assertIs(closure("lap_running", ns)(), wanted)

    def test_stop_lap_sends_ctrl_c_when_remote(self) -> None:
        def no_gate(what):
            raise AssertionError("STOP LAP must not ask the D-497 gate (D-495)")
        session = SimpleNamespace(may_output=no_gate, is_developer=lambda: False, touch=lambda: None)
        self.ldb.returns["stop_laps"] = ([42], [])
        closure("stop_lap", self.ns(session))(None)
        self.assertEqual(self.ldb.calls, ["stop_laps"])
        self.assertIn("Ctrl-C sent to the lap (pid 42)", self.debug["lap_note"])


class OrdersTabTests(unittest.TestCase):
    def tab(self, session):
        from services.pi_services import link_monitor_gui as gui
        tab = gui.OrdersTab.__new__(gui.OrdersTab)
        self.told, self.queue = [], Recorder(place=SimpleNamespace(ok=True, needs="", message="Ordered."),
                                             requeue="Order 7 is back in the queue.")
        tab.session, tab.queue, tab.users, tab.by, tab.pi_user = session, self.queue, {}, "pi", "pi"
        tab.tell = lambda ok, text: self.told.append((ok, text))
        tab.ask = lambda *a: 1
        tab.admin = lambda: True
        tab.Gtk = SimpleNamespace(ResponseType=SimpleNamespace(CANCEL=0))
        for name in ("say", "changed", "refresh", "_reset_steps"):
            setattr(tab, name, lambda *a, **k: None)
        tab.name_entry, tab.qty_spin = Recorder(), Recorder()
        tab.places_dir, tab.places_box = None, SimpleNamespace(picked="ELEV-UNLOAD-01")
        return tab

    def test_place_refused_writes_no_order(self) -> None:
        self.tab(gate(REASON)).place("Ron", 2, False)
        self.assertEqual(self.queue.calls, [])
        self.assertIn("D-497", self.told[-1][1])

    def test_nothing_is_ordered_or_changed_under_made_up_clocks(self) -> None:
        row = SimpleNamespace(id=7, name="Ron", delivered=0, ordered=2)
        for name, args in (("place", ("Ron", 2, False)), ("cancel", (row,)), ("requeue", (row,)), ("answer", (True,)),
                           ("switch_place", ("ELEV-UNLOAD-03", True))):
            tab = self.tab(gate(""))
            tab.demo_panels, tab.prompt_order = True, 7
            getattr(tab, name)(*args)
            self.assertEqual((name, self.queue.calls, self.told), (name, [], [(False, lop.DEMO_ORDERS)]))

    def test_place_goes_to_the_picked_place_or_nowhere(self) -> None:
        tab = self.tab(gate(""))
        placed = []
        tab.queue = SimpleNamespace(place=lambda *a, **k: placed.append(k["place"]) or
                                    SimpleNamespace(ok=True, needs="", message="Ordered."))
        tab.place("Ron", 2, False)
        self.assertEqual(placed, ["ELEV-UNLOAD-01"])
        for picked in ("", "ELEV-UNLOAD-03"):                      # none chosen; switched off
            tab.places_box.picked = picked
            tab.place("Ron", 2, False)
        self.assertEqual(placed, ["ELEV-UNLOAD-01"])

    def test_switching_a_place(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp)
            switches, tag = folder / lop.SWITCHES_FILE, "ELEV-UNLOAD-03"

            def tab(session, admin=True):
                made = self.tab(session)
                made.places_dir, made.admin = folder, lambda: admin
                made.queue = SimpleNamespace(load=lambda: bo.QueueState())
                return made
            tab(gate(REASON)).switch_place(tag, True)
            self.assertIn("D-497", self.told[-1][1])
            tab(gate("", REASON)).switch_place(tag, True)          # turns remote just before the write
            self.assertIn("D-497", self.told[-1][1])
            tab(gate(""), admin=False).switch_place(tag, True)
            self.assertEqual(self.told[-1], (False, lop.ADMIN_OFF))
            self.assertFalse(switches.exists())
            tab(gate("")).switch_place(tag, True)                  # control: admin mode at the Pi
            self.assertTrue(self.told[-1][0], self.told)
            self.assertTrue(switches.exists())

    def test_cancel_beside_a_clock_looks_again_after_its_question(self) -> None:
        def state(delivered):
            order = bo.QueuedOrder(7, "Ron", 2, 1)
            order.state, order.delivered = bo.IN_PROGRESS, delivered
            return bo.QueueState(orders={7: order})
        for before, after, done in ((0, 0, True), (0, 1, False), (1, 1, False)):
            tab, states, cancelled = self.tab(gate("")), [state(before), state(after)], []
            tab.queue = SimpleNamespace(load=lambda: states.pop(0), delivery_built=False,
                                        cancel=lambda ident, by: cancelled.append(ident) or "Cancelled.")
            tab.cancel_clock(7)
            self.assertEqual((cancelled, self.told[-1][0]), ([7] if done else [], done), (before, after))
        tab = self.tab(gate(""))
        tab.queue = SimpleNamespace(load=mock.Mock(side_effect=bo.QueueError("damaged")), delivery_built=False)
        tab.cancel_clock(7)
        self.assertIn("cannot be read", self.told[-1][1])

    def test_requeue_refused_after_its_question_puts_nothing_back(self) -> None:
        session = gate("", REASON)                     # turns remote while 'Put it back?' is open
        self.tab(session).requeue(SimpleNamespace(id=7, name="Ron"))
        self.assertEqual(len(session.asked), 2)
        self.assertEqual(self.queue.calls, [])
        self.assertIn("D-497", self.told[-1][1])
        self.tab(gate("")).requeue(SimpleNamespace(id=7, name="Ron"))
        self.assertEqual(self.queue.calls, ["requeue"])            # control: a local session puts it back


class ThrottleOutputTests(unittest.TestCase):
    setUp = trs.ThrottleViewOnlyTests.setUp
    feed = tt.SessionTests.feed
    place = tt.SessionTests.place
    commands = trs.ThrottleViewOnlyTests.commands

    def test_refused_controls_send_nothing_but_the_stop_of_the_driven_loco(self) -> None:
        self.place(c6313=("west_curve", "south_main"))
        self.assertTrue(self.session.choose(tm.FULL, tt.GOOD)[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        before = len(self.commands())
        self.marker = "SSH_CONNECTION is set"
        for call in (lambda: self.session.set_speed(6313, 40, True), lambda: self.session.function(6313, 8, True),
                     lambda: self.session.turnout("T1", True), lambda: self.session.raw("<1 MAIN>", "CONFIRM")):
            self.assertFalse(call()[0])
        after = self.commands()[before:]
        self.assertIn(tm.cmd_speed(6313, 0, True), after)             # the driven loco is stopped
        self.assertEqual([c for c in after if c != tm.cmd_speed(6313, 0, True)], [])

    def test_stop_and_estop_still_send_when_remote(self) -> None:
        self.marker = "TMUX is set"
        before = len(self.commands())
        self.assertTrue(self.session.stop(6313)[0])
        self.assertGreater(len(self.commands()), before)
        before = len(self.commands())
        self.assertTrue(self.session.estop()[0])
        self.assertGreater(len(self.commands()), before)


class _Built(Exception):
    pass


class ThrottleRunWiringTests(unittest.TestCase):
    def run_throttle(self, link_pid: int, token_path):
        built = {}

        def session(*args, **kwargs):
            built.update(kwargs)
            raise _Built()
        repo = types.ModuleType("gi.repository")
        for name in ("GdkPixbuf", "GLib", "Gtk", "Pango"):
            setattr(repo, name, SimpleNamespace())
        gi = types.ModuleType("gi")
        gi.require_version = lambda *a: None
        gi.repository = repo
        args = SimpleNamespace(snapshot="x.png", layout="layout", log="log", loco=6313, data_dir="data")
        with mock.patch.dict(sys.modules, {"gi": gi, "gi.repository": repo}), \
                mock.patch.object(tg.lay, "load_layout", side_effect=tg.lay.LayoutError("no layout")), \
                mock.patch.object(tg, "LogTail", lambda path: SimpleNamespace(history=lambda: [])), \
                mock.patch.object(tg.llo, "load_roster", return_value=({}, "")), \
                mock.patch.object(tg.tm, "load_zones", return_value=({}, "")), \
                mock.patch.object(tg.at, "take_from_environment", return_value=""), \
                mock.patch.object(tg.at, "take_link_pid", return_value=link_pid), \
                mock.patch.object(tg.at, "default_path", return_value=token_path), \
                mock.patch.object(tg, "ThrottleSession", session):
            with self.assertRaises(_Built):
                tg.run(args)
        return built

    def test_run_wires_the_marker_check_and_the_own_remote_check(self) -> None:
        built = self.run_throttle(4242, None)
        self.assertIs(built["remote_check"], rs.remote_reason)
        self.assertTrue(built["view_only_check"]())                    # no private folder: view only
        self.assertIsNone(self.run_throttle(0, None)["view_only_check"])
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp)
            built = self.run_throttle(os.getpid(), folder / at.FILE_NAME)
            self.assertEqual(built["view_only_check"](), "")
            at.write_view_only(folder, os.getpid(), "TMUX is set")
            if hasattr(os, "getuid"):
                self.assertEqual(built["view_only_check"](), "TMUX is set")


class MarkerWriterTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = pathlib.Path(tmp.name)
        self.audits = []

    def link(self, folder):
        return SimpleNamespace(marker_folder=folder, marker_problem="", remote_seen="TMUX is set",
                               audit=lambda event, **kw: self.audits.append(event))

    def test_write_marker_names_this_process_and_clear_marker_removes_it(self) -> None:
        link = self.link(self.folder)
        ka.AdminSession._write_marker(link)
        self.assertEqual(link.marker_problem, "")
        self.assertTrue(at.view_only_path(self.folder).exists())
        if hasattr(os, "getuid"):
            self.assertEqual(at.view_only(self.folder, os.getpid()), "TMUX is set")
        ka.AdminSession.clear_marker(link)
        self.assertFalse(at.view_only_path(self.folder).exists())

    def test_clear_marker_keeps_another_kitt_links_marker(self) -> None:
        at.write_view_only(self.folder, os.getpid() + 1, "TMUX is set")
        ka.AdminSession.clear_marker(self.link(self.folder))
        self.assertTrue(at.view_only_path(self.folder).exists())

    def test_write_marker_that_fails_is_shown_and_audited(self) -> None:
        link = self.link(self.folder / "gone")
        ka.AdminSession._write_marker(link)
        self.assertIn("could not be written", link.marker_problem)
        self.assertEqual(self.audits, ["view_only_marker_failed"])


if __name__ == "__main__":
    unittest.main()
