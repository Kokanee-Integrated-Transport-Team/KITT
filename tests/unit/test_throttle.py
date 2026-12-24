"""Tests for the KITT throttle (dry run): its rules (throttle_modes.py), the password gate
(throttle_auth.py, with a fake check: no real password is ever used here) and the session behind
the window (throttle_gui.ThrottleSession). No window, no device."""

import ast
import json
import os
import pathlib
import tempfile
import unittest
from unittest import mock
from types import SimpleNamespace

from services.pi_services import beer_orders as bo
from services.pi_services import link_layout as lay
from services.pi_services import link_locos as llo
from services.pi_services import link_monitor as lm
from services.pi_services import link_occupancy as lo
from services.pi_services import occupancy as oc
from services.pi_services import throttle_auth as ta
from services.pi_services import throttle_gui as tg
from services.pi_services import throttle_modes as tm

REPO = pathlib.Path(__file__).resolve().parents[2]
PI = REPO / "services" / "pi_services"
OVAL = REPO / "kitt" / "layouts" / "oval-4x8"
GOOD = "right-password"
IR_FITTED = {t: True for t in ("T1", "T2", "T3", "T4")}   # every IR foul sensor confirms clear


# D-309 keeps every loco forward only above speed 0. These tests check what the Throttle does on a reverse (the
# block behind, semi-auto's reported direction), kept for when reverse is approved: they widen 6313 here only.
REVERSE_FOR_TEST = mock.patch.dict(tm.SPEED_LIMITS, {6313: tm.SpeedLimit(24, True, "test only")})

class Clock:
    def __init__(self, t: float = 1000.0) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t


def gate(clock=None) -> ta.Gate:
    return ta.Gate(check=lambda user, pw: pw == GOOD, clock=clock or Clock(), user="tester")


class ModeTests(unittest.TestCase):
    def test_a_loco_on_an_automated_route_gets_semi_auto_and_debug(self) -> None:
        options = {o.mode: o for o in tm.mode_options(on_automation=True)}
        self.assertTrue(options[tm.SEMI].available)
        self.assertFalse(options[tm.SEMI].password)
        self.assertFalse(options[tm.FULL].available)
        self.assertFalse(options[tm.DEBUG].available)                   # not from KITT LINK in admin mode
        debug = {o.mode: o for o in tm.mode_options(on_automation=True, admin=True)}[tm.DEBUG]
        self.assertTrue(debug.available and debug.confirm and not debug.password)

    def test_a_free_loco_gets_every_mode_semi_auto_without_password(self) -> None:
        options = {o.mode: o for o in tm.mode_options(on_automation=False)}
        self.assertTrue(options[tm.SEMI].available)                    # free running: speed only
        self.assertFalse(options[tm.SEMI].password)
        self.assertIn("keeps its direction", options[tm.SEMI].reason)
        self.assertTrue(options[tm.FULL].available and options[tm.FULL].password)
        self.assertTrue(options[tm.SEMI].available and not tm.mode_options(False, password_works=False)[0].password)

    def test_no_password_check_means_no_full_control(self) -> None:
        options = {o.mode: o for o in tm.mode_options(on_automation=False, password_works=False)}
        self.assertFalse(options[tm.FULL].available or options[tm.DEBUG].available)
        options = {o.mode: o for o in tm.mode_options(False, password_works=False, admin=True)}
        self.assertFalse(options[tm.FULL].available)
        self.assertTrue(options[tm.DEBUG].available)                   # admin mode covers it: no password

    def test_throttle_debug_only_from_admin_mode(self) -> None:
        """Owner, 2026-12-11: one admin login in KITT LINK (typed sudo until 2026-12-12) covers throttle debug; then only CONFIRM."""
        for on_automation in (False, True):
            debug = {o.mode: o for o in tm.mode_options(on_automation)}[tm.DEBUG]
            self.assertFalse(debug.available)
            self.assertFalse(debug.password)
            self.assertEqual(debug.reason, "Throttle debug opens only from KITT LINK in admin mode.")
            debug = {o.mode: o for o in tm.mode_options(on_automation, admin=False,
                                                         admin_reason="admin mode has timed out")}[tm.DEBUG]
            self.assertFalse(debug.available)
            self.assertIn("timed out", debug.reason)
            debug = {o.mode: o for o in tm.mode_options(on_automation, admin=True)}[tm.DEBUG]
            self.assertTrue(debug.available and debug.confirm and not debug.password)
        full = {o.mode: o for o in tm.mode_options(False, admin=True)}[tm.FULL]
        self.assertTrue(full.password)                                 # full control keeps the Pi password

    def test_semi_auto_speed_only_in_a_free_zone(self) -> None:
        self.assertTrue(tm.abilities(tm.SEMI, tm.FREE).speed)
        locked = tm.abilities(tm.SEMI, tm.LOCKED)
        self.assertFalse(locked.speed)
        self.assertIn("route sets the speed", locked.speed_note)
        self.assertFalse(tm.abilities(tm.SEMI, None).speed)          # location unknown: locked
        self.assertFalse(tm.abilities(tm.SEMI, tm.FREE).direction)
        self.assertTrue(tm.abilities(tm.SEMI, tm.FREE).functions)     # sound
        self.assertFalse(tm.abilities(None).functions)

    def test_only_debug_drives_several_and_sends_raw(self) -> None:
        for mode in (tm.SEMI, tm.FULL):
            self.assertFalse(tm.abilities(mode, tm.FREE).several_locos or tm.abilities(mode, tm.FREE).raw)
        self.assertTrue(tm.abilities(tm.DEBUG).several_locos and tm.abilities(tm.DEBUG).raw)

    def test_block_protection_in_every_mode_and_right_of_way_switch_only_in_debug(self) -> None:
        for mode in (tm.SEMI, tm.FULL, tm.DEBUG, None):
            self.assertTrue(tm.abilities(mode, tm.FREE).block_protection, mode)
            self.assertEqual(tm.abilities(mode, tm.FREE).row_switch, mode == tm.DEBUG, mode)
        moving = tm.Driven(645, 30, "west_curve", "north_main", False)
        self.assertIn("not known to be clear", tm.refuse_speed(tm.DEBUG, moving))      # debug too (2026-12-10)
        self.assertIn("not known", tm.refuse_speed(tm.DEBUG, tm.Driven(645, 30, None, None, None)))
        self.assertEqual(tm.refuse_speed(tm.DEBUG, tm.Driven(645, 30, "west_curve", "north_main", True)), "")
        self.assertEqual(tm.refuse_speed(tm.DEBUG, tm.Driven(645, 0, None, None, None)), "")    # stopping: always

    def test_unknown_occupancy_by_hand_with_a_warning_never_automatic(self) -> None:
        """Owner, 2026-12-11: UNKNOWN may be entered by hand (every throttle mode) with a warning."""
        unknown = tm.Driven(645, 30, "west_curve", "north_main", None, True)
        for mode in tm.MODES:
            self.assertEqual(tm.refuse_speed(mode, unknown), "", mode)
        self.assertIn("not known to be clear", tm.refuse_speed(tm.FULL, unknown, automatic=True))
        self.assertIn("not known to be clear", tm.refuse_speed(None, unknown))           # no mode: no driving
        self.assertIn("UNKNOWN", tm.unknown_ahead(unknown))
        self.assertIn("UNKNOWN", tm.warnings([unknown])[0])
        occupied = tm.Driven(645, 30, "west_curve", "north_main", False)
        self.assertEqual(tm.unknown_ahead(occupied), "")
        for mode in tm.MODES:
            self.assertTrue(tm.refuse_speed(mode, occupied), mode)                         # never: known occupied

    def test_a_halt_refuses_every_speed_unless_throttle_debug_overrides_it(self) -> None:
        clear = tm.Driven(645, 30, "west_curve", "north_main", True)
        halt = "HALT: east_curve reports a train, and no train KITT tracks can be there."
        for mode in tm.MODES:
            self.assertEqual(tm.refuse_speed(mode, clear, halt=halt), halt, mode)
        self.assertEqual(tm.refuse_speed(tm.DEBUG, clear, halt=halt, override=True), "")
        self.assertEqual(tm.refuse_speed(tm.FULL, clear, halt=halt, override=True), halt)     # debug only
        self.assertEqual(tm.refuse_speed(tm.DEBUG, clear, automatic=True, halt=halt, override=True), halt)
        self.assertEqual(tm.refuse_speed(tm.FULL, tm.Driven(645, 0, "west_curve", "north_main", True), halt=halt), "")
        occupied = tm.Driven(645, 30, "west_curve", "north_main", False)
        self.assertTrue(tm.refuse_speed(tm.DEBUG, occupied, halt=halt, override=True))        # block protection stays

    def test_automation_needs_every_block_known_clear(self) -> None:
        blocks = {"west_curve": oc.BlockReport("west_curve", oc.CLEAR, oc.SENSOR, ""),
                  "north_main": oc.BlockReport("north_main", oc.UNKNOWN, oc.UNKNOWN, "")}
        report = oc.Report(blocks, {}, (), None, 0.0)
        self.assertEqual(tm.refuse_automation(report, ["west_curve"]), "")
        self.assertIn("north_main is UNKNOWN", tm.refuse_automation(report, ["west_curve", "north_main"]))
        self.assertIn("east_curve is UNKNOWN", tm.refuse_automation(report, ["east_curve"]))   # not reported
        self.assertTrue(tm.refuse_automation(None, ["west_curve"]))
        halted = oc.Report(blocks, {}, (), oc.Halt(1, ("a test reason",), ("west_curve",), 0.0), 0.0)
        self.assertIn("HALT", tm.refuse_automation(halted, ["west_curve"]))

    def test_every_turnout_throw_needs_its_ir_sensor_clear(self) -> None:
        free = {"west_curve": "free"}
        for mode in (tm.FULL, tm.DEBUG):
            for interlock in (True, False):
                self.assertIn("IR foul sensor", tm.refuse_turnout(mode, interlock, "west_curve", free))
                self.assertIn("fouled", tm.refuse_turnout(mode, interlock, "west_curve", free, False, "T1"))
                self.assertEqual(tm.refuse_turnout(mode, interlock, "west_curve", free, True, "T1"), "")
        self.assertIn("T1's IR foul sensor", tm.refuse_turnout(tm.DEBUG, False, None, {}, None, "T1"))

    def test_raw_command_parsers(self) -> None:
        self.assertEqual(tm.raw_speed("<t 645 30 1>"), (645, 30, True))
        self.assertEqual(tm.raw_speed("<t 1 645 0 0>"), (645, 0, False))
        self.assertIsNone(tm.raw_speed("<s>"))
        self.assertEqual(tm.raw_turnout("<T 2 1>"), (2, True))
        self.assertIsNone(tm.raw_turnout("<T 5 DCC 100 0>"))
        self.assertEqual(tm.raw_speed("<t  6313   50 1 >"), (6313, 50, True))
        self.assertEqual(tm.raw_speed("<t6313 50 1>"), (6313, 50, True))
        self.assertEqual(tm.raw_turnout("<T 1 T>"), (1, True))
        self.assertEqual(tm.raw_turnout("<T  1 C >"), (1, False))
        self.assertEqual(tm.raw_turnout("<T 1 X>"), (1, None))
        self.assertEqual(tm.raw_start("</ START 1>"), 1)
        self.assertEqual(tm.raw_start("</START 6313 101>"), 101)
        self.assertEqual(tm.canonical_raw("<  t  6313 50   1 >"), "<t 6313 50 1>")

    def test_zones_file(self) -> None:
        zones, problem = tm.load_zones(OVAL / "automation.toml")
        self.assertEqual(problem, "")
        self.assertEqual(tm.zone_at(zones[101], "north_main"), tm.FREE)
        self.assertEqual(tm.zone_at(zones[101], "delivery_spur"), tm.LOCKED)   # not listed: locked
        self.assertIsNone(tm.zone_at(zones[101], None))
        self.assertEqual(tm.zone_at(None, "delivery_spur", free_running=True), tm.FREE)   # no route: free
        self.assertIsNone(tm.zone_at(None, None, free_running=True))
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "automation.toml"
            bad.write_text('[[routes]]\nname = "x"\nroute = 1\n[[routes.zones]]\nblocks = ["a"]\nspeed = "fast"\n')
            self.assertIn("speed must be", tm.load_zones(bad)[1])


class RawTierTests(unittest.TestCase):
    def test_the_agreed_tiers(self) -> None:
        cases = {
            "<t 6313 20 1>": tm.ALLOWED, "<F 6313 2 1>": tm.ALLOWED, "<!>": tm.ALLOWED, "<T 1 1>": tm.ALLOWED,
            "</ START 101>": tm.ALLOWED, "<0>": tm.ALLOWED, "<s>": tm.ALLOWED, "<R>": tm.ALLOWED,
            # hardened 2026-12-11 (docs/permission-modes.md): power on needs CONFIRM; the CONFIRM tier is a list
            "<1 MAIN>": tm.CONFIRM, "<w 6313 50 20>": tm.CONFIRM, "<W 50 20>": tm.CONFIRM, "<C RESET>": tm.CONFIRM,
            "<= B MAIN>": tm.CONFIRM,
            "<w 6313 3 20>": tm.BLOCKED, "<W 3 20>": tm.BLOCKED, "<D RESET>": tm.BLOCKED, "<1 JOIN>": tm.BLOCKED,
            "<T 5 DCC 100 0>": tm.BLOCKED, "<X something>": tm.BLOCKED,
            # can move points or let EX-RAIL move them with no IR foul check, or cannot be checked
            "<Z 5 1>": tm.BLOCKED, "<a 10 1 1>": tm.BLOCKED, "</ RESUME>": tm.BLOCKED, "</ FREE 3>": tm.BLOCKED,
            "</ START>": tm.BLOCKED, "<t 6313 fast 1>": tm.BLOCKED, "<T 1 Q>": tm.BLOCKED,
            # DCC-EX splits on any run of spaces: these are ordinary (checked) commands
            "<t  6313 50 1>": tm.ALLOWED, "<t 6313 50 1 >": tm.ALLOWED, "<T 1 T>": tm.ALLOWED, "<T 1 C>": tm.ALLOWED,
            "<e>": tm.BLOCKED, "<E>": tm.BLOCKED, "<= A DC 1234>": tm.BLOCKED, "<= B DCX 5>": tm.BLOCKED,
            "<+AT>": tm.BLOCKED, "hello": tm.BLOCKED, "<s>\n<e>": tm.BLOCKED,
        }
        for command, tier in cases.items():
            self.assertEqual(tm.classify_raw(command)[0], tier, command)


class GateTests(unittest.TestCase):
    def test_locks_after_three_wrong_then_unlocks_later(self) -> None:
        clock = Clock()
        g = gate(clock)
        for _ in range(ta.MAX_FAILURES):
            self.assertFalse(g.try_password("wrong")[0])
        ok, text = g.try_password(GOOD)
        self.assertFalse(ok)
        self.assertIn("Locked", text)
        clock.t += ta.LOCKOUT_S + 1
        self.assertTrue(g.try_password(GOOD)[0])

    def test_pam_service_is_the_login_one(self) -> None:
        self.assertEqual(ta.SERVICE, "login")


class OnDelivery:
    """A beer queue whose assigned beer trains are ``trains`` (beer_orders.BeerQueue.assigned_trains)."""

    def __init__(self, trains) -> None:
        self.trains = frozenset(trains)

    def assigned_trains(self):
        return self.trains

    def order_for_train(self, train):
        return None


class SessionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.audit = pathlib.Path(self.tmp.name) / "audit.jsonl"
        self.clock = Clock()
        self.state = lm.MonitorState()
        self.state.layout = lay.LayoutState(lay.load_layout(OVAL).with_demo_wiring())
        for line in ["<H 1 0>", "<H 2 0>", "<H 3 0>", "<H 4 0>"] + [f"<q {100 + n}>" for n in range(1, 7)]:
            self.state.layout.update("csb1", "rx", line, 1.0)
        zones, _ = tm.load_zones(OVAL / "automation.toml")
        self.admin_on = True             # what KITT LINK's admin proof says (a fake: no token file here)
        self.session = tg.ThrottleSession(6313, self.state, {}, zones, gate(self.clock), self.audit, self.clock,
                                          admin_check=lambda: (self.admin_on, "" if self.admin_on else
                                                               "admin mode is not on in KITT LINK"))
        self.session.password_ok = True

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def feed(self, line, direction="rx", prog=""):
        self.state.ingest(lm.Event(ts=self.clock.t, link="csb1", dir=direction, line=line, prog=prog,
                                   mono=self.clock.t))

    def test_controls_are_locked_until_a_mode(self) -> None:
        self.assertFalse(self.session.set_speed(6313, 10, True)[0])
        self.assertFalse(self.session.function(6313, 2, True)[0])
        self.assertTrue(self.session.stop(6313)[0])            # stopping is always allowed
        self.assertTrue(self.session.estop()[0])               # and the e-stop
        self.assertEqual([c for _, c, _ in self.session.sent][-2:], ["<!>", "<0>"])

    def test_full_control_needs_the_password_and_keeps_block_protection(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.assertFalse(self.session.choose(tm.FULL, "wrong")[0])
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        ok, text = self.session.set_speed(6313, 20, True)       # location unknown: refused
        self.assertFalse(ok)
        self.assertIn("location is not known", text)
        self.feed("<l 6313 0 128 0>")
        self.state.layout.update("csb1", "rx", "<Q 101>", self.clock.t)     # west curve: 6313 there (assumed)
        seen = self.session.state.locos.locos[6313]
        seen.block, seen.previous_block = "west_curve", "south_main"     # came round from the south
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertEqual(self.session.sent[-1][1], "<t 6313 20 1>")

    def test_semi_auto_on_the_lap_without_password_speed_only_where_free(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("</ START 101>", "tx", "lap_scheduler")
        self.assertFalse(self.session.choose(tm.FULL, GOOD)[0])          # on an automated route
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        self.assertFalse(self.session.set_speed(6313, 20, True)[0])      # location unknown: locked
        self.feed("<l 6313 0 151 0>")
        self.state.layout.update("csb1", "rx", "<Q 103>", self.clock.t)  # north main occupied
        seen = self.session.state.locos.locos[6313]
        seen.block, seen.previous_block = "north_main", "west_curve"
        self.assertEqual(self.session.zone(6313), tm.FREE)
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertFalse(self.session.set_speed(6313, 20, False)[0])     # no direction in semi-auto
        self.assertTrue(self.session.function(6313, 8, True)[0])         # sound
        self.assertFalse(self.session.turnout("T1", True)[0])

    def place(self, **where) -> None:
        """Put locos on blocks for the session (as RFID tags would): cab=(block, came from)."""
        places = {int(cab[1:]): llo.Location(block, "test", came) for cab, (block, came) in where.items()}
        self.session.location = lambda cab: places.get(cab, llo.Location(None, "unknown"))

    def test_debug_needs_confirm_drives_several_and_keeps_block_protection(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.assertFalse(self.session.choose(tm.DEBUG, GOOD)[0])         # no CONFIRM
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(645)[0])
        ok, text = self.session.set_speed(645, 30, True)                 # location unknown: refused, even in debug
        self.assertFalse(ok)
        self.assertIn("location is not known", text)
        self.assertFalse(self.session.raw("<t 645 30 1>")[0])           # nor by a raw command
        self.place(c645=("west_curve", "south_main"))
        self.assertTrue(self.session.set_speed(645, 30, True)[0])        # north main ahead is clear
        self.state.layout.update("csb1", "rx", "<Q 103>", self.clock.t)  # north main occupied
        self.session.stop(645)
        ok, text = self.session.set_speed(645, 30, True)
        self.assertFalse(ok)                                             # never into an occupied block
        self.assertIn("north_main", text)
        self.assertTrue(self.session.raw("<t 645 0 1>")[0])              # stopping is always allowed
        self.assertFalse(self.session.raw("<e>")[0])
        self.assertFalse(self.session.raw("<C RESET>")[0])
        self.assertTrue(self.session.raw("<C RESET>", "CONFIRM")[0])
        self.assertTrue(self.session.raw("<s>")[0])

    def test_debug_raw_turnout_needs_the_ir_sensor(self) -> None:
        self.session.choose(tm.DEBUG, GOOD, "CONFIRM")
        ok, text = self.session.raw("<T 2 1>")
        self.assertFalse(ok)
        self.assertIn("IR foul sensor", text)
        self.session.ir_clear["T2"] = True
        self.assertTrue(self.session.raw("<T 2 1>")[0])
        self.assertFalse(self.session.turnout("T1", True)[0])           # debug skips the interlock, not the IR check
        self.assertTrue(self.session.turnout("T2", False)[0])

    @REVERSE_FOR_TEST
    def test_semi_auto_for_a_free_running_loco(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 0 0>")                                       # reported, reverse, stopped
        self.assertTrue(self.session.choose(tm.SEMI)[0])                  # no automation, no password
        self.assertFalse(self.session.wanted[6313][1])                    # keeps its own direction
        self.assertFalse(self.session.set_speed(6313, 20, False)[0])      # location unknown: locked
        self.place(c6313=("west_curve", "north_main"))                    # heading south, round to the south main
        self.assertEqual(self.session.zone(6313), tm.FREE)
        self.assertTrue(self.session.set_speed(6313, 20, False)[0])
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("direction", text)
        self.assertTrue(self.session.function(6313, 2, True)[0])          # horn
        self.assertFalse(self.session.turnout("T4", True)[0])             # KITT keeps the turnouts
        self.assertFalse(self.session.set_row_rules(False)[0])            # only in debug

    def test_yielding_right_of_way_locks_the_speed(self) -> None:
        self.session.roster = {6313: SimpleNamespace(name="", tag="", train_type="freight"),
                               688: SimpleNamespace(name="", tag="", train_type="beer")}
        self.session.beer_queue = OnDelivery({688})                       # 688 is on a delivery
        self.feed("<l 6313 0 128 0>")
        self.feed("<l 688 0 160 0>")                                      # 688 is running
        self.place(c6313=("west_curve", "south_main"), c688=("east_curve", "south_main"))   # head-on, north
        self.session.ir_clear = {t: True for t in ("T1", "T2", "T3", "T4")}
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        banner = self.session.yielding(6313)
        self.assertEqual(banner, "YIELDING RIGHT OF WAY to 688 (PRECIOUS CARGO): control returns when it has passed")
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("YIELDING RIGHT OF WAY to 688 (PRECIOUS CARGO)", text)
        self.assertTrue(self.session.stop(6313)[0])                       # stop still works
        self.assertIn("6313 yields right of way to 688", self.session.warnings())
        self.assertEqual(self.session.yielding(688), "")
        # debug may switch the rules off; block protection stays
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        self.assertTrue(self.session.set_row_rules(False)[0])
        self.assertEqual(self.session.yielding(6313), "")
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.session.leave()
        self.assertTrue(self.session.row_rules_on)                        # back on when debug ends

    def test_no_ir_reading_refuses_travel_through_a_set_turnout(self) -> None:
        """S29: T1 is assumed straight (no throw needed), but with no IR foul reading it counts as fouled."""
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))                    # heading north, through T1
        for mode in (tm.FULL, tm.DEBUG):
            self.session.leave()
            self.assertTrue(self.session.choose(mode, GOOD, "CONFIRM")[0], mode)
            ok, text = self.session.set_speed(6313, 20, True)
            self.assertFalse(ok, mode)
            self.assertIn("the route passes T1", text)
            self.assertIn("IR foul sensor", text)
        self.session.ir_clear = dict(IR_FITTED)
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])

    def test_rules_off_in_debug_still_refuses_a_turnout_with_no_ir_reading(self) -> None:
        """Round 7 fit point 1: with the right-of-way rules off in debug, set_speed and a raw <t> through T1
        are still refused while T1's IR foul sensor does not confirm it clear. Only the rules switch off."""
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))                    # heading north, through T1
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        ok, text = self.session.set_row_rules(False)
        self.assertTrue(ok, text)
        self.assertIn("IR foul sensor", text)
        before = len(self.session.sent)
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("the route passes T1", text)
        self.assertIn("IR foul sensor", text)
        ok, text = self.session.raw("<t 6313 24 1>")
        self.assertFalse(ok)
        self.assertIn("the route passes T1", text)
        self.assertEqual(len(self.session.sent), before)
        self.session.ir_clear = dict(IR_FITTED)                           # IR reads clear: allowed
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertTrue(self.session.raw("<t 6313 24 1>")[0])

    @REVERSE_FOR_TEST
    def test_reversing_checks_the_block_behind_in_every_mode(self) -> None:
        """Owner, 2026-12-10: never into an occupied block, debug included; reversing is no way round it."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")                                     # reported forward, stopped
        self.place(c6313=("north_main", "west_curve"))                    # heading east, west curve behind
        self.state.layout.update("csb1", "rx", "<Q 101>", self.clock.t)   # west curve occupied
        for mode in (tm.DEBUG, tm.FULL):
            self.session.leave()
            self.assertTrue(self.session.choose(mode, GOOD, "CONFIRM")[0], mode)
            self.session.stop(6313)
            self.assertTrue(self.session.set_speed(6313, 20, True)[0], mode)       # east curve ahead is clear
            ok, text = self.session.set_speed(6313, 20, False)                     # same speed, reversed
            self.assertFalse(ok, mode)
            self.assertIn("west_curve", text)
            self.assertEqual(self.session.wanted[6313], (20, True))
            self.session.stop(6313)
            self.assertFalse(self.session.set_speed(6313, 20, False)[0], mode)    # from a stand, reversed
            self.assertTrue(self.session.set_speed(6313, 10, True)[0], mode)
        self.session.leave()
        self.session.choose(tm.DEBUG, GOOD, "CONFIRM")
        for command in ("<t 6313 24 0>", "<t  6313 24 0>", "<t 6313 24 0 >", "<t 1 6313 24 0>"):
            ok, text = self.session.raw(command, "CONFIRM")
            self.assertFalse(ok, command)
            self.assertIn("west_curve", text)
        self.assertTrue(self.session.raw("<t  6313 24 1 >")[0])
        self.assertEqual(self.session.sent[-1][1], "<t 6313 24 1>")       # sent as it was checked

    def test_unknown_decoder_direction_needs_both_ends_clear(self) -> None:
        self.session.choose(tm.FULL, GOOD)
        self.place(c6313=("north_main", "west_curve"))                    # no direction reported
        self.state.layout.update("csb1", "rx", "<Q 101>", self.clock.t)
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("west_curve", text)

    def test_debug_raw_cannot_move_points_without_the_ir_check(self) -> None:
        self.session.choose(tm.DEBUG, GOOD, "CONFIRM")
        for command in ("</ START 1>", "</ START 101>", "</ START 6313 101>", "</ START 999>"):
            ok, text = self.session.raw(command, "CONFIRM")
            self.assertFalse(ok, command)
        self.assertIn("sets turnouts", self.session.raw("</ START 1>")[1])
        self.assertIn("not in the flashed sketch", self.session.raw("</ START 999>")[1])
        for command in ("<T 1 T>", "<T 1 C>", "<T  2 1>", "<T 2 X>"):
            ok, text = self.session.raw(command, "CONFIRM")
            self.assertFalse(ok, command)
            self.assertIn("IR foul sensor", text)
        for command in ("<a 10 1 1>", "<Z 5 1>", "</ RESUME>"):
            self.assertIn("Blocked", self.session.raw(command, "CONFIRM")[1], command)
        self.assertFalse([c for _, c, _ in self.session.sent if c.startswith(("</", "<T", "<a", "<Z"))])

    def test_no_overtaking_is_enforced_for_a_driven_loco(self) -> None:
        self.state.layout.update("csb1", "rx", "<H 1 1>", self.clock.t)   # T1 thrown: west curve -> north bypass
        self.feed("<l 6313 0 128 0>")
        self.feed("<l 645 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("north_main", "west_curve"))
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        ok, text = self.session.set_speed(6313, 20, True)                 # the bypass is clear, but 645 is ahead
        self.assertFalse(ok)
        self.assertIn("no overtaking", text)
        self.assertFalse([c for _, c, _ in self.session.sent if c.startswith("<t 6313 20")])

    def test_a_stopped_higher_priority_loco_does_not_make_others_yield(self) -> None:
        self.session.roster = {6313: SimpleNamespace(name="", tag="", train_type="freight"),
                               688: SimpleNamespace(name="", tag="", train_type="beer")}
        self.feed("<l 6313 0 128 0>")
        self.feed("<l 688 0 128 0>")                                      # 688 reported, stopped
        self.place(c6313=("west_curve", "south_main"), c688=("east_curve", "south_main"))
        self.session.ir_clear = {t: True for t in ("T1", "T2", "T3", "T4")}
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        self.assertEqual(self.session.yielding(6313), "")
        self.assertTrue(self.session.set_speed(6313, 20)[0])              # into the north main

    def test_a_yielding_loco_may_go_into_its_bypass_and_no_further(self) -> None:
        self.session.roster = {6313: SimpleNamespace(name="", tag="", train_type="freight"),
                               688: SimpleNamespace(name="", tag="", train_type="beer")}
        self.session.beer_queue = OnDelivery({688})                       # 688 is on a delivery
        self.feed("<l 6313 0 128 0>")
        self.feed("<l 688 0 160 0>")
        self.place(c6313=("west_curve", "south_main"), c688=("east_curve", "south_main"))
        self.session.ir_clear = {t: True for t in ("T1", "T2", "T3", "T4")}
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        ok, text = self.session.set_speed(6313, 20)                       # T1 is not set for the bypass yet
        self.assertFalse(ok)
        self.assertIn("YIELDING RIGHT OF WAY to 688 (PRECIOUS CARGO)", text)
        self.assertIn("T1 diverging", text)
        self.state.layout.update("csb1", "rx", "<H 1 1>", self.clock.t)   # T1 now set for the bypass
        self.assertTrue(self.session.yielding(6313))                     # the banner stays
        self.assertTrue(self.session.set_speed(6313, 20)[0])              # but it may go into the bypass
        self.assertTrue(self.session.set_speed(6313, 10)[0])              # and slowing down is never refused
        # In the bypass, facing 688 on the main: they are passing, so the yield is over.
        self.place(c6313=("north_bypass", "west_curve"), c688=("north_main", "east_curve"))
        self.assertEqual(self.session.yielding(6313), "")

    def test_semi_auto_keeps_the_cap(self) -> None:
        # D-309, every mode: semi-auto takes the loco's reported direction in its own branch; no widening here.
        self.session.ir_clear = dict(IR_FITTED)
        self.feed("<l 6313 0 128 0>")                                     # reported: forward, stopped
        self.place(c6313=("west_curve", "south_main"))
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        before = len(self.session.sent)
        ok, text = self.session.set_speed(6313, 25)
        self.assertFalse(ok)
        self.assertIn("capped at speed step 24", text)
        self.assertEqual(len(self.session.sent), before)

    def test_semi_auto_refuses_a_loco_reporting_reverse(self) -> None:
        # D-309: a loco set to reverse is not run in semi-auto either (forward only, M-01, D-301); no widening here.
        self.session.ir_clear = dict(IR_FITTED)
        self.feed("<l 6313 0 0 0>")                                       # reported: reverse, stopped
        self.place(c6313=("west_curve", "north_main"))
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        before = len(self.session.sent)
        ok, text = self.session.set_speed(6313, 4)
        self.assertFalse(ok)
        self.assertIn("forward only", text)
        self.assertEqual(len(self.session.sent), before)

    @REVERSE_FOR_TEST
    def test_semi_auto_keeps_the_reported_direction(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.place(c6313=("west_curve", "north_main"))
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        ok, text = self.session.set_speed(6313, 20)                       # no direction reported yet
        self.assertFalse(ok)
        self.assertIn("which way", text)
        self.assertEqual(self.session.sent, [])
        self.feed("<l 6313 0 0 0>")                                       # reported: reverse
        ok, text = self.session.set_speed(6313, 20)
        self.assertTrue(ok, text)
        self.assertEqual(self.session.sent[-1][1], "<t 6313 20 0>")
        self.assertFalse(self.session.set_speed(6313, 20, True)[0])       # no direction change in semi-auto

    def test_interlock_off_asks_for_the_password_again(self) -> None:
        self.session.choose(tm.FULL, GOOD)
        self.assertFalse(self.session.set_interlock(False, "")[0])
        self.assertTrue(self.session.interlock_on)
        self.assertTrue(self.session.set_interlock(False, GOOD)[0])
        self.assertFalse(self.session.interlock_on)

    def test_turnout_interlock_refuses_under_an_occupied_block(self) -> None:
        self.session.choose(tm.FULL, GOOD)
        self.state.layout.update("csb1", "rx", "<Q 101>", self.clock.t)  # west curve (T1, T4) occupied
        ok, text = self.session.turnout("T2", True)                      # no IR sensor fitted: fouled
        self.assertFalse(ok)
        self.assertIn("IR foul sensor", text)
        self.session.ir_clear = {"T1": True, "T2": True}
        ok, text = self.session.turnout("T1", True)
        self.assertFalse(ok)
        self.assertIn("interlock", text)
        self.assertTrue(self.session.turnout("T2", True)[0])             # east curve is free, T2 confirmed clear
        self.session.ir_clear["T2"] = False
        self.assertIn("fouled", self.session.turnout("T2", False)[1])

    def test_idle_timeouts(self) -> None:
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])           # full control unlocked here
        self.session.choose(tm.DEBUG, "", "CONFIRM")
        self.clock.t += tm.IDLE_TIMEOUT_S[tm.DEBUG] + 1
        self.assertIn("timed out", self.session.tick())
        self.assertEqual(self.session.mode, tm.FULL)
        self.clock.t += tm.IDLE_TIMEOUT_S[tm.FULL] + 1
        self.session.tick()
        self.assertIsNone(self.session.mode)

    def test_debug_never_falls_back_to_full_control_without_the_password_here(self) -> None:
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])  # admin mode only: no password
        self.clock.t += tm.IDLE_TIMEOUT_S[tm.DEBUG] + 1
        note = self.session.tick()
        self.assertIn("timed out", note)
        self.assertIsNone(self.session.mode)
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.admin_on = False                                             # the admin pressed Leave
        self.clock.t += tg.at.CHECK_S
        note = self.session.tick()
        self.assertIn("Full control needs the Pi login password", note)
        self.assertIsNone(self.session.mode)
        self.assertFalse(self.session.set_speed(6313, 10)[0])            # the controls are locked
        # Full control unlocked, then handed back: the unlock does not carry over to a later debug session.
        self.admin_on = True
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.session.leave()
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.admin_on = False
        self.clock.t += tg.at.CHECK_S
        self.session.tick()
        self.assertIsNone(self.session.mode)

    def test_by_hand_into_an_unknown_block_with_a_warning(self) -> None:
        """Today's test track: only the west curve has a detector, so the blocks ahead are UNKNOWN."""
        state = lm.MonitorState()
        state.layout = lay.LayoutState(lay.load_layout(OVAL))
        for line in ["<H 1 0>", "<H 2 0>", "<H 3 0>", "<H 4 0>"]:
            state.layout.update("csb1", "rx", line, 1.0)
        session = tg.ThrottleSession(6313, state, {}, {}, gate(self.clock), None, self.clock,
                                     admin_check=lambda: (True, ""))
        session.password_ok = True
        session.ir_clear = dict(IR_FITTED)                          # IR foul sensors fitted, reading clear (S29)
        session.location = lambda cab: llo.Location("west_curve", "test", "south_main") if cab == 6313 \
            else llo.Location(None, "unknown")
        state.ingest(lm.Event(ts=self.clock.t, link="csb1", dir="rx", line="<l 6313 0 128 0>",
                              mono=self.clock.t))
        for mode in (tm.FULL, tm.DEBUG):
            session.leave()
            self.assertTrue(session.choose(mode, GOOD, "CONFIRM")[0], mode)
            session.stop(6313)
            ok, text = session.set_speed(6313, 20, True)
            self.assertTrue(ok, text)
            self.assertIn("UNKNOWN", text)
            self.assertIn("north_main", text)
            self.assertTrue(any("UNKNOWN" in w for w in session.warnings()), mode)

    def test_a_detection_no_train_accounts_for_halts_until_overridden_in_debug(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))                    # heading north
        self.state.layout.update("csb1", "rx", "<Q 102>", self.clock.t)   # east curve: nobody there
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertIn("HALT", self.session.halt())
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("HALT", text)
        self.assertIn("<!>", text)
        self.assertFalse(self.session.override_halt("CONFIRM")[0])        # not outside throttle debug
        self.assertTrue(self.session.stop(6313)[0])                       # stopping always works
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        self.assertTrue(self.session.set_row_rules(False)[0])
        self.assertIn("HALT", self.session.set_speed(6313, 20, True)[1])  # rules off does not skip a halt
        self.assertIn("HALT", self.session.raw("<t 6313 20 1>")[1])
        self.assertFalse(self.session.override_halt("")[0])               # CONFIRM needed
        ok, text = self.session.override_halt("CONFIRM")
        self.assertTrue(ok, text)
        self.assertIn("east_curve", text)
        self.assertIn("Overridden", self.session.halt())                  # still shown: KITT stays halted
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        self.session.leave()
        self.assertEqual(self.session.halt_override, ())                  # the override ends with debug
        self.assertNotIn("Overridden", self.session.halt())
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(any(r["action"] == "halt override" and r["blocks"] == ["east_curve"] for r in records))

    def test_a_lost_train_rules_off_debug_goes_only_with_a_warning_that_is_audited(self) -> None:
        """D-308: 645 is reported but KITT cannot place it. Rules off in throttle debug, by hand: 6313 may go
        on, with a warning naming 645, audited. Full control and debug with the rules on keep out."""
        self.session.ir_clear = dict(IR_FITTED)
        self.feed("<l 645 0 128 0>")                                      # 645 reported, location not known
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))                    # heading north
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("keeping clear of 645", text)
        self.session.leave()
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        self.assertIn("keeping clear of 645", self.session.set_speed(6313, 20, True)[1])   # rules on
        self.assertTrue(self.session.set_row_rules(False)[0])
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        shown = [w for w in self.session.warnings() if w.startswith("6313 into ")]
        self.assertTrue(shown and "KITT does not know where 645 is" in shown[0], self.session.warnings())
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        warned = [r for r in records if r["action"] == "lost train warning"]
        self.assertEqual(len(warned), 1, records)
        self.assertEqual(warned[0]["cab"], 6313)
        self.assertIn("645", warned[0]["warning"])

    def lost_645_with_688_and_6313_into_north_main(self) -> None:
        """645 reported but not placed; debug, rules off; 688 (freight) at east_curve and 6313 (passenger) at
        west_curve, both heading into north_main, which the lost 645 may be in or next to."""
        self.session.ir_clear = dict(IR_FITTED)
        self.session.roster = {688: SimpleNamespace(name="", tag="", train_type="freight"),
                               6313: SimpleNamespace(name="", tag="", train_type="passenger")}
        for line in ("<l 645 0 128 0>", "<l 688 0 128 0>", "<l 6313 0 128 0>"):
            self.feed(line)
        self.place(c6313=("west_curve", "south_main"), c688=("east_curve", "south_main"))
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(688)[0])
        self.assertTrue(self.session.set_row_rules(False)[0])

    def test_a_lost_train_warning_whatever_the_plans_action(self) -> None:
        """Round 7 finding 1 (#182): the plan holds 6313 for another reason (688 goes into north_main first),
        but the rules are off: 6313 still gets the D-308 warning naming 645 and its audit record."""
        self.lost_645_with_688_and_6313_into_north_main()
        ok, text = self.session.set_speed(688, 20, True)
        self.assertTrue(ok, text)
        self.assertIn("KITT does not know where 645 is", text)
        plan = self.session.row_plan((6313, 20, True))
        self.assertEqual(plan.get(6313).action, tg.rw.HOLD)
        self.assertIn("688 goes into north_main first", plan.get(6313).reason)
        self.assertIn("north_main", plan.lost_near)
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        self.assertIn("KITT does not know where 645 is", text)
        self.assertIn("watch for 645", text)
        shown = [w for w in self.session.warnings() if w.startswith("6313 into north_main: ")]
        self.assertTrue(shown, self.session.warnings())
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        warned = {r["cab"]: r for r in records if r["action"] == "lost train warning"}
        self.assertEqual(set(warned), {688, 6313})
        self.assertEqual(warned[6313]["block"], "north_main")
        self.assertIn("645", warned[6313]["warning"])

    def test_a_lost_train_warning_that_cannot_be_audited_is_refused(self) -> None:
        """Round 7 fit point 8: no audit record for the D-308 warning, no speed."""
        self.lost_645_with_688_and_6313_into_north_main()
        self.session.audit = pathlib.Path(self.tmp.name)                  # a folder: no record can be appended
        before = len(self.session.sent)
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("audit record could not be written", text)
        ok, text = self.session.raw("<t 6313 20 1>")
        self.assertFalse(ok)
        self.assertIn("audit record could not be written", text)
        self.assertEqual(len(self.session.sent), before)
        self.assertEqual(self.session.wanted[6313][0], 0)

    def test_a_lost_train_does_not_lift_the_ir_check(self) -> None:
        """Fit point 1 kept: near a lost train, rules off, T1 with no IR reading is still refused."""
        self.lost_645_with_688_and_6313_into_north_main()
        self.session.ir_clear = {}
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("the route passes T1", text)
        self.assertFalse(self.session.raw("<t 6313 20 1>")[0])

    # -- the occupancy engine's report (shared by KITT LINK) ---------------------------------

    def occ_report(self, states=None, halt=None) -> oc.Report:
        states = states or {}
        blocks = {b: oc.BlockReport(b, states.get(b, oc.CLEAR), oc.SENSOR, "test")
                  for b in self.state.layout.diagram.blocks}
        return oc.Report(blocks, {}, (), halt, self.clock.t)

    def test_throttle_debug_releases_a_beer_train_from_its_order_after_the_warning_and_confirm(self) -> None:
        from services.pi_services import beer_orders as bo
        from services.pi_services import kitt_users as ku

        data = pathlib.Path(self.tmp.name) / "data"
        seed = pathlib.Path(self.tmp.name) / "staff.json"
        seed.write_text(json.dumps({"staff": ["Pat Example"]}))
        users = ku.Users(data, seed_file=seed)
        queue = bo.BeerQueue(data)
        placed = queue.place(users, "Pat Example", 3, "test")
        self.assertTrue(placed.ok, placed.message)
        queue.step()                                                       # 6313 takes the order
        self.session.beer_queue = queue
        self.assertEqual(self.session.beer_order(force=True).id, placed.order_id)
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertFalse(self.session.release_from_order("CONFIRM")[0])     # throttle debug only
        self.session.leave()
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        ok, text = self.session.release_from_order("")
        self.assertFalse(ok)
        self.assertEqual(text, bo.RELEASE_WARNING)                          # the warning first
        self.assertEqual(queue.load().orders[placed.order_id].train, 6313)
        ok, text = self.session.release_from_order("CONFIRM")
        self.assertTrue(ok, text)
        order = queue.load().orders[placed.order_id]
        self.assertEqual((order.state, order.train), (bo.RELEASED, None))
        self.assertIsNone(self.session.beer_order(force=True))
        self.assertFalse(self.session.release_from_order("CONFIRM")[0])     # nothing left to release
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(any(r["action"] == "release from order" and r["order"] == placed.order_id for r in records))
        self.admin_on = False                                              # admin mode ended in KITT LINK
        self.assertFalse(self.session.release_from_order("CONFIRM")[0])
        self.assertNotEqual(self.session.mode, tm.DEBUG)

    def test_a_damaged_queue_file_never_stops_the_right_of_way_plan(self) -> None:
        # Beer priority reads the queue on every plan (each tick): no damaged file may raise out of it.
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        self.session.roster = {6313: SimpleNamespace(name="", tag="", train_type="beer")}
        order = {"id": 1, "name": "Pat Example", "ordered": 1, "seq": 1, "state": "in progress"}
        damaged = {
            "a list as the train": {"orders": {"1": dict(order, train=[6313])}},
            "a string as seq": {"orders": {"1": dict(order, train=6313, seq="1")}},
            "nested too deeply": None,
        }
        for what, data in damaged.items():
            with self.subTest(what):
                folder = pathlib.Path(self.tmp.name) / what.replace(" ", "_")
                folder.mkdir()
                text = "[" * 100000 + "]" * 100000 if data is None else json.dumps(data)
                (folder / bo.QUEUE_FILE).write_text(text)
                self.session.beer_queue = bo.BeerQueue(folder)
                self.assertEqual(self.session.priority(6313), 2)          # freight: it yields
                self.assertIsNotNone(self.session.row_plan())             # the plan still comes back

    def test_a_damaged_beer_queue_never_breaks_the_throttle(self) -> None:
        class Broken:
            def order_for_train(self, train):
                raise ValueError("damaged queue file")

        self.session.beer_queue = Broken()
        self.assertIsNone(self.session.beer_order(force=True))

    def test_the_occupancy_engine_holds_the_one_halt_latch(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))                    # heading north
        self.state.layout.update("csb1", "rx", "<Q 102>", self.clock.t)   # the plan alone would halt on this
        self.session.set_occupancy(self.occ_report())                     # the engine accounts for it: no halt
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertEqual(self.session.halt(), "")
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        first = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                        self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=first))
        self.assertIn("HALT", self.session.halt())
        ok, text = self.session.set_speed(6313, 24, True)
        self.assertFalse(ok)
        self.assertIn("<!>", text)
        self.assertTrue(self.session.stop(6313)[0])                       # stopping always works
        self.assertFalse(self.session.override_halt("CONFIRM")[0])        # not outside throttle debug
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        self.assertIn("HALT", self.session.raw("<t 6313 20 1>")[1])
        self.assertFalse(self.session.override_halt("confirm please")[0])
        ok, text = self.session.override_halt("CONFIRM")
        self.assertTrue(ok, text)
        self.assertTrue(self.session.halt().endswith(tg.HALT_OVERRIDDEN))
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        second = oc.Halt(2, first.reasons + ("south_main reports a train",), ("east_curve", "south_main"), first.since)
        self.session.set_occupancy(self.occ_report(halt=second))           # a new reason: halted again
        self.assertIsNone(self.session.occ_override)
        self.assertIn("HALT", self.session.set_speed(6313, 24, True)[1])
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(any(r["action"] == "halt override" and r.get("serial") == 1 for r in records))

    def test_a_halt_stops_a_running_loco_and_latches_the_stop(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))                    # heading north
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertEqual(self.session.tick(), "")                         # standing: nothing to stop
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertEqual(self.session.tick(), "")                         # running, nothing halted
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        before = len(self.session.sent)
        note = self.session.tick()
        self.assertIn("HALT", note)
        self.assertIn("6313", note)
        self.assertEqual([c for _, c, _ in self.session.sent[before:]], ["<!>"])   # track power stays on
        self.assertEqual(self.session.wanted[6313], (0, True))
        self.assertIn("HALT", self.session.stop_latch)
        self.assertEqual(self.session.tick(), "")                         # latched: not sent again
        self.assertEqual(len(self.session.sent), before + 1)
        # AUD-B3-01: dry run, so the note says first that nothing was sent and to cut track power by hand. It
        # never says a loco stopped or that track power is off: this stop asks for <!> only.
        self.assertTrue(note.startswith("DRY RUN, NOTHING WAS SENT"), note)
        self.assertIn(tg.HAND_CUT, note)
        self.assertIn("does not turn track power off", note)
        self.assertNotIn("Every loco stopped", note)
        self.assertNotIn("stopped", self.session.sent[-1][2])            # the list and the audit name the command
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("NOTHING WAS SENT: a stop for every loco (<!>)", text)
        self.assertIn("does not turn track power off", text)
        self.assertNotIn("every loco stopped", text)
        self.assertNotIn("stays off", text)
        self.assertIn("does not turn track power off", self.session.clear_stop("no")[1])
        self.assertIn("A stop is latched in this window (HALT", self.session._stop_state())
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        latched = [r for r in records if r["action"] == "stop latched"]
        self.assertEqual(len(latched), 1)
        self.assertIn("HALT", latched[0]["why"])
        self.assertIs(latched[0]["power_off_commanded"], False)
        self.assertIs(latched[0]["confirmed"], False)                     # nothing here reads the CSB1's answer
        self.assertIs(latched[0]["dry_run"], True)
        self.assertNotIn("power_off", latched[0])                         # no field that reads as "power is off"
        self.session.estop()                                              # the e-stop then asks for power off too
        text = self.session.set_speed(6313, 20, True)[1]
        self.assertIn("NOTHING WAS SENT: all track power off (<0>) not sent", text)
        self.assertNotIn("stays off", text)
        self.assertTrue(self.session.clear_stop("ON")[0])
        self.assertFalse(self.session.stop_power_off)

    def test_a_loco_running_only_by_its_report_is_stopped_before_an_occupied_block_ahead(self) -> None:
        """Wanted speed 0 here, but the loco reports it is moving: the block checked is the one ahead in the
        direction it reports, in either decoder direction (6313 at west_curve heading north)."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.place(c6313=("west_curve", "south_main"))
        for report in ("<l 6313 0 21 0>", "<l 6313 0 149 0>"):          # decoder reverse, then forward, step 20
            with self.subTest(report):
                self.session.stop_latch, self.session.stop_power_off = "", False
                self.session.wanted.clear()
                self.feed(report)
                self.session.set_occupancy(self.occ_report())
                self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
                self.assertEqual(self.session.wanted.get(6313, (0, True))[0], 0)
                self.assertEqual(self.session.tick(), "")
                self.session.set_occupancy(self.occ_report({"north_main": oc.OCCUPIED}))
                before = len(self.session.sent)
                note = self.session.tick()
                self.assertIn("north_main", note)
                self.assertEqual([c for _, c, _ in self.session.sent[before:]], ["<!>"])
                self.assertTrue(self.session.stop_latch)
                self.session.leave()

    def test_a_loco_running_by_report_with_its_heading_unknown_checks_both_ends(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 149 0>")
        self.place(c6313=("west_curve", None))                           # which way it is heading: not known
        self.session.set_occupancy(self.occ_report({"south_main": oc.OCCUPIED}))
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertIn("south_main", self.session.tick())
        self.assertEqual(self.session.sent[-1][1], "<!>")

    def test_an_extra_loco_running_into_an_occupied_block_is_stopped(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.feed("<l 645 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("east_curve", "north_main"))   # 645 heads south
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(645)[0])
        self.assertTrue(self.session.set_speed(645, 20, True)[0])
        self.assertEqual(self.session.tick(), "")
        self.session.set_occupancy(self.occ_report({"south_main": oc.OCCUPIED}))
        note = self.session.tick()
        self.assertIn("ahead of 645 (south_main)", note)
        self.assertEqual(self.session.sent[-1][1], "<!>")
        self.assertEqual(self.session.wanted[645][0], 0)
        self.assertTrue(self.session.stop_latch)

    def test_a_halt_overridden_in_debug_does_not_stop_the_locos_driven_here(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.override_halt("CONFIRM")[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertEqual(self.session.tick(), "")
        self.assertEqual(self.session.stop_latch, "")
        second = oc.Halt(2, halt.reasons + ("south_main reports a train",), ("east_curve", "south_main"), halt.since)
        self.session.set_occupancy(self.occ_report(halt=second))          # a new reason: the override ends
        self.assertIn("HALT", self.session.tick())
        self.assertEqual(self.session.sent[-1][1], "<!>")

    def test_an_occupied_block_ahead_of_a_running_loco_stops_it(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("east_curve", "north_main"))
        for source in ("own reading", "engine"):
            with self.subTest(source):
                self.state.layout.update("csb1", "rx", "<q 103>", self.clock.t)
                self.session.set_occupancy(self.occ_report())
                self.session.stop_latch = ""
                self.session.leave()
                self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
                self.assertTrue(self.session.add_loco(645)[0])
                self.assertTrue(self.session.set_speed(6313, 20, True)[0])
                self.assertEqual(self.session.tick(), "")
                if source == "engine":
                    self.session.set_occupancy(self.occ_report({"north_main": oc.OCCUPIED}))
                else:
                    self.state.layout.update("csb1", "rx", "<Q 103>", self.clock.t)
                note = self.session.tick()
                self.assertIn("north_main", note)
                self.assertEqual(self.session.sent[-1][1], "<!>")
                self.assertTrue(self.session.stop_latch)
                self.assertEqual(self.session.wanted[6313][0], 0)
                self.session.leave()

    def test_a_raw_stop_is_recorded_so_a_lower_speed_is_checked(self) -> None:
        """Finding 10: 6313 at 20, raw <t 6313 0 1>, HALT latched: step 10 is refused, not sent unchecked."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertTrue(self.session.raw("<t 6313 0 1>")[0])
        self.assertEqual(self.session.wanted[6313], (0, True))
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        before = len(self.session.sent)
        ok, text = self.session.set_speed(6313, 10, True)
        self.assertFalse(ok)
        self.assertIn("HALT", text)
        self.assertEqual(len(self.session.sent), before)

    def test_an_accepted_raw_speed_is_what_was_last_sent(self) -> None:
        """Finding 29: the plan, the warnings and the slider see the raw speed."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.raw("<t 6313 24 1>")[0])
        self.assertEqual(self.session.wanted[6313], (24, True))
        self.assertEqual(self.session.driven(6313).speed, 24)
        self.assertFalse(self.session.raw("<t 645 30 1>")[0])             # refused: nothing recorded
        self.assertNotIn(645, self.session.wanted)
        self.assertTrue(self.session.raw("<t 645 0 0>")[0])               # stopping any loco always works
        self.assertEqual(self.session.wanted[645], (0, False))

    def test_after_hand_back_the_speed_is_unknown_and_checked_in_full(self) -> None:
        """Automation may drive the loco after Hand back: a lower speed than the last one sent here is
        checked, as a start would be."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertTrue(self.session.set_speed(6313, 10, True)[0])        # checked (it reports step 0), and clear
        self.session.leave()
        self.assertIn(6313, self.session.speed_unknown)
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        ok, text = self.session.set_speed(6313, 5, True)
        self.assertFalse(ok)
        self.assertIn("HALT", text)
        self.assertTrue(self.session.stop(6313)[0])                       # a stop sent: known again
        self.assertNotIn(6313, self.session.speed_unknown)
        self.assertFalse(self.session.set_speed(6313, 5, True)[0])        # from 0: still a start, refused

    def test_after_the_timeout_to_no_mode_the_speed_is_unknown_and_checked_in_full(self) -> None:
        """Debug times out to no mode (full control not unlocked here): as after Hand back, automation may
        drive the loco, so a lower speed than the last one sent here is checked."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 148 0>")                                     # reports step 19, forward
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertFalse(self.session.full_unlocked)
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.clock.t += tm.IDLE_TIMEOUT_S[tm.DEBUG] + 1
        self.assertIn("timed out", self.session.tick())
        self.assertIsNone(self.session.mode)
        self.assertIn(6313, self.session.speed_unknown)
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        ok, text = self.session.set_speed(6313, 5, True)
        self.assertFalse(ok)
        self.assertIn("HALT", text)

    def test_a_loco_reported_stopped_is_not_restarted_unchecked(self) -> None:
        """Wanted 20 here, but the loco reports step 0 (stopped by something outside this window): a lower
        speed is checked in full, so a lost location or a HALT refuses it."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 148 0>")                                     # reports step 19, forward
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.assertTrue(self.session.set_speed(6313, 10, True)[0])        # it reports 19: known, slowing down
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.feed("<l 6313 0 128 0>")                                     # now it reports step 0
        with self.subTest("location lost"):
            self.place()
            ok, text = self.session.set_speed(6313, 10, True)
            self.assertFalse(ok)
            self.assertIn("location is not known", text)
        with self.subTest("HALT"):
            self.place(c6313=("west_curve", "south_main"))
            halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",),
                           ("east_curve",), self.clock.t)
            self.session.set_occupancy(self.occ_report(halt=halt))
            before = len(self.session.sent)
            ok, text = self.session.set_speed(6313, 10, True)
            self.assertFalse(ok)
            self.assertIn("HALT", text)
            self.assertEqual(len(self.session.sent), before)
        with self.subTest("reported at that speed: slowing down is not refused"):
            self.feed("<l 6313 0 148 0>")
            self.assertTrue(self.session.set_speed(6313, 10, True)[0])

    def test_known_occupied_from_the_engine_is_refused_even_in_debug_unknown_is_allowed(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report({"north_main": oc.OCCUPIED}))   # a train's span, say
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("north_main", text)
        self.session.set_occupancy(self.occ_report({"north_main": oc.UNKNOWN}))
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        self.assertIn("UNKNOWN", text)
        self.assertTrue(any("Occupancy unknown in 1 block" in w for w in self.session.warnings()))

    def test_this_windows_own_occupied_reading_is_refused_when_the_engine_says_unknown(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        self.state.layout.update("csb1", "rx", "<Q 103>", self.clock.t)    # north_main: its detector reads occupied
        stale = lo.blind(self.occ_report(), "KITT LINK's occupancy report is 30 s old")
        missing = oc.Report({b: r for b, r in self.occ_report().blocks.items() if b != "north_main"}, {}, (), None,
                            self.clock.t)
        for mode, password in ((tm.FULL, GOOD), (tm.DEBUG, "")):
            self.assertTrue(self.session.choose(mode, password, "CONFIRM")[0], mode)
            for report in (stale, missing):
                self.session.set_occupancy(report)
                ok, text = self.session.set_speed(6313, 20, True)
                self.assertFalse(ok, (mode, text))
                self.assertIn("north_main", text)
                plan = self.session.row_plan((6313, 20, True))
                self.assertNotEqual(plan.trains[6313].next_block if plan.trains[6313].speed_allowed else None,
                                    "north_main")
        self.state.layout.update("csb1", "rx", "<q 103>", self.clock.t)    # it reads clear: UNKNOWN by hand is allowed
        self.session.set_occupancy(stale)
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertTrue(ok, text)
        self.assertIn("UNKNOWN", text)

    def test_a_halt_override_does_not_come_back_with_a_new_debug_session(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.override_halt("CONFIRM")[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.admin_on = False                                              # admin mode ends: debug drops
        self.clock.t += tg.at.CHECK_S
        self.assertIn("Throttle debug ended", self.session.tick())
        self.assertIsNone(self.session.occ_override)
        self.admin_on = True                                               # back in admin mode, debug again
        self.clock.t += tg.at.CHECK_S
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertFalse(self.session.halt().endswith(tg.HALT_OVERRIDDEN))
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("HALT", text)                                        # needs its own CONFIRM again

    def test_no_report_is_said_and_the_plan_check_stands_in(self) -> None:
        self.session.set_occupancy(None, "KITT LINK has not written an occupancy report (is it running?)")
        self.assertTrue(any(w.startswith("Occupancy: KITT LINK") for w in self.session.warnings()))

    def test_a_meet_keeps_its_yielder_when_the_types_change(self) -> None:
        self.session.roster = {6313: SimpleNamespace(name="", tag="", train_type="freight"),
                               688: SimpleNamespace(name="", tag="", train_type="beer")}
        self.session.beer_queue = OnDelivery({688})                       # 688 is on a delivery
        self.feed("<l 6313 0 128 0>")
        self.feed("<l 688 0 160 0>")
        self.place(c6313=("west_curve", "south_main"), c688=("east_curve", "south_main"))
        self.session.ir_clear = {t: True for t in ("T1", "T2", "T3", "T4")}
        self.assertTrue(self.session.choose(tm.SEMI)[0])
        self.assertIn("to 688", self.session.yielding(6313))
        self.assertTrue(self.session.meets)
        self.session.roster = {6313: SimpleNamespace(name="", tag="", train_type="beer"),     # an admin swaps
                               688: SimpleNamespace(name="", tag="", train_type="freight")}
        self.assertIn("to 688", self.session.yielding(6313))              # kept until both are clear
        self.assertEqual(self.session.yielding(688), "")

    def test_debug_needs_admin_mode_and_no_password(self) -> None:
        self.admin_on = False
        self.clock.t += 10                                                # past the cached look
        ok, text = self.session.choose(tm.DEBUG, GOOD, "CONFIRM")
        self.assertFalse(ok)
        self.assertIn(tm.NOT_FROM_ADMIN, text)
        self.admin_on = True
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])  # no password: admin mode covers it
        self.assertEqual(self.session.mode, tm.DEBUG)

    def test_standalone_window_greys_debug(self) -> None:
        session = tg.ThrottleSession(6313, self.state, {}, {}, gate(self.clock), None, self.clock)
        debug = {o.mode: o for o in session.options()}[tm.DEBUG]
        self.assertFalse(debug.available)
        self.assertEqual(debug.reason, "Throttle debug opens only from KITT LINK in admin mode.")
        self.assertFalse(session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])

    def test_debug_drops_to_full_control_when_admin_mode_ends(self) -> None:
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("east_curve", "north_main"))
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])           # the Pi login password, in this window
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(645)[0])
        self.session.wanted[6313] = (20, True)
        self.session.wanted[645] = (10, False)
        self.admin_on = False                                             # admin mode ended in KITT LINK
        self.clock.t += 0.5
        self.assertEqual(self.session.tick(), "")                         # not looked again yet (every 2 s)
        self.clock.t += tg.at.CHECK_S
        note = self.session.tick()
        self.assertIn("Throttle debug ended", note)
        self.assertIn("back to full control", note)
        self.assertEqual(self.session.mode, tm.FULL)
        self.assertEqual(self.session.extra, [])
        self.assertTrue(self.session.row_rules_on and self.session.interlock_on)
        self.assertEqual(self.session.wanted[6313][0], 0)
        self.assertEqual(self.session.wanted[645][0], 0)
        sent = [c for _, c, _ in self.session.sent]
        self.assertIn("<t 6313 0 1>", sent)                               # speed 0, would-be commands
        self.assertIn("<t 645 0 0>", sent)
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(any(r["action"] == "debug ended" for r in records))
        self.assertFalse(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])  # greyed until admin mode is back

    def test_every_way_out_of_debug_stops_the_extra_locos(self) -> None:
        """Hand back, the idle timeout and choosing another mode send speed 0 to each extra loco, as
        the end of admin mode does (docs/throttle-design.md: leaving debug stops it)."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("east_curve", "north_main"))
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])           # semi-auto and full control open later
        ways = {
            "hand back": lambda: self.session.leave(),
            "timeout": lambda: (setattr(self.clock, "t", self.clock.t + tm.IDLE_TIMEOUT_S[tm.DEBUG] + 1),
                                self.session.tick()),
            "full control": lambda: self.session.choose(tm.FULL, GOOD),
            "semi-auto": lambda: self.session.choose(tm.SEMI),
            # semi-auto locked full control again: debug now times out to no mode (the other branch of tick)
            "timeout to no mode": lambda: (setattr(self.clock, "t", self.clock.t + tm.IDLE_TIMEOUT_S[tm.DEBUG] + 1),
                                           self.session.tick()),
            "window closed": lambda: self.session.close(),
        }
        for what, way in ways.items():
            with self.subTest(what):
                if what == "timeout to no mode":
                    self.assertFalse(self.session.full_unlocked)
                self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
                self.assertTrue(self.session.add_loco(645)[0])
                self.assertTrue(self.session.set_speed(645, 20, True)[0])
                self.assertEqual(self.session.wanted[645], (20, True))
                before = len(self.session.sent)
                way()
                self.assertNotEqual(self.session.mode, tm.DEBUG)
                self.assertEqual(self.session.extra, [])
                self.assertEqual(self.session.wanted[645], (0, True))
                self.assertIn("<t 645 0 1>", [c for _, c, _ in self.session.sent[before:]])
                if what != "window closed":          # closing stops the main loco too (see the test below)
                    self.assertNotIn("<t 6313 0 1>", [c for _, c, _ in self.session.sent[before:]])
                if what == "timeout to no mode":
                    self.assertIsNone(self.session.mode)

    def test_closing_the_window_in_debug_stops_every_loco_driven_here(self) -> None:
        """Closing the window, or SIGTERM, SIGHUP or SIGINT, in debug: speed 0 to the main loco and each
        extra loco, and the audit record (finish() calls session.close())."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("east_curve", "north_main"))
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(645)[0])
        self.assertTrue(self.session.set_speed(645, 20, True)[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        before = len(self.session.sent)
        note = self.session.close("SIGTERM received")
        self.assertIn("Throttle debug ended: SIGTERM received", note)
        sent = [c for _, c, _ in self.session.sent[before:]]
        self.assertIn("<t 645 0 1>", sent)
        self.assertIn("<t 6313 0 1>", sent)
        self.assertEqual(self.session.wanted[645], (0, True))
        self.assertEqual(self.session.wanted[6313], (0, True))
        self.assertNotEqual(self.session.mode, tm.DEBUG)
        self.assertEqual(self.session.extra, [])
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(any(r["action"] == "debug ended" and r["reason"] == "SIGTERM received" for r in records))
        self.assertEqual(self.session.close(), "")                   # not in debug: nothing to stop

    def test_debug_only_actions_check_admin_mode_at_once(self) -> None:
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.admin_on = False                                             # no time passes: still re-checked
        ok, text = self.session.raw("<s>")
        self.assertFalse(ok)
        self.assertIn("Throttle debug ended", text)
        self.assertNotEqual(self.session.mode, tm.DEBUG)

    def test_a_debug_turnout_throw_checks_admin_mode_at_once(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.admin_on = False                                             # no time passes: still re-checked
        ok, text = self.session.turnout("T2", False)
        self.assertFalse(ok)
        self.assertIn("Throttle debug ended", text)
        self.assertNotEqual(self.session.mode, tm.DEBUG)
        self.assertFalse([c for _, c, _ in self.session.sent if c.startswith("<T")])   # no throw was sent

    def test_a_debug_turnout_throw_with_admin_on_still_needs_the_ir_check(self) -> None:
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        ok, text = self.session.turnout("T2", True)                       # admin on, but no IR sensor reading
        self.assertFalse(ok)
        self.assertIn("IR foul sensor", text)
        self.assertEqual(self.session.mode, tm.DEBUG)

    def test_on_an_automated_route_debug_ends_with_no_mode(self) -> None:
        self.session.automation = lambda cab: llo.Automation("lap", 1, 0.0, 1e12) if cab == 6313 else None
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.admin_on = False
        self.clock.t += tg.at.CHECK_S
        self.assertIn("no mode", self.session.tick())
        self.assertIsNone(self.session.mode)

    def test_a_broken_admin_check_closes_debug(self) -> None:
        def broken():
            raise RuntimeError("boom")

        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.session.admin_check = broken
        self.clock.t += tg.at.CHECK_S
        self.assertIn("admin check failed", self.session.tick())
        self.assertNotEqual(self.session.mode, tm.DEBUG)

    def test_no_debug_action_without_an_audit_record(self) -> None:
        """A failed audit write refuses the debug action and says why; a stop or speed 0 still goes out."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"), c645=("east_curve", "north_main"))
        broken = pathlib.Path(self.tmp.name)                              # a folder: no record can be appended
        self.session.audit = broken
        ok, text = self.session.choose(tm.DEBUG, "", "CONFIRM")
        self.assertFalse(ok)
        self.assertIn("audit record could not be written", text)
        self.assertNotEqual(self.session.mode, tm.DEBUG)
        self.session.audit = self.audit
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.session.audit = broken
        before = len(self.session.sent)
        for what, action in {
            "raw CONFIRM": lambda: self.session.raw("<C RESET>", "CONFIRM"),
            "raw allowed": lambda: self.session.raw("<s>"),
            "speed up": lambda: self.session.set_speed(6313, 24, True),
            "function": lambda: self.session.function(6313, 2, True),
            "add loco": lambda: self.session.add_loco(645),
            "rules off": lambda: self.session.set_row_rules(False),
        }.items():
            with self.subTest(what):
                ok, text = action()
                self.assertFalse(ok, text)
                self.assertIn("audit record could not be written", text)
        self.assertEqual(len(self.session.sent), before)                  # nothing went out
        self.assertEqual(self.session.wanted[6313], (20, True))
        self.assertEqual(self.session.extra, [])
        self.assertTrue(self.session.row_rules_on)
        self.assertNotIn((6313, 2), self.session.functions)
        ok, text = self.session.set_speed(6313, 10, True)                 # a lower speed is not a stop
        self.assertFalse(ok)
        self.assertIn("press STOP", text)
        ok, text = self.session.stop(6313)                                # a stop goes out, with a warning
        self.assertTrue(ok, text)
        self.assertIn("Warning", text)
        self.assertTrue(self.session.raw("<t 6313 0 1>")[0])
        self.assertTrue(self.session.estop()[0])
        self.assertEqual([c for _, c, _ in self.session.sent[before:]],
                         ["<t 6313 0 1>", "<t 6313 0 1>", "<!>", "<0>"])
        self.assertFalse(self.session.clear_stop("ON")[0])                # the stop stays latched in debug
        self.assertTrue(self.session.stop_latch)

    def test_slowing_down_without_an_audit_record_is_refused_and_stop_still_goes_out(self) -> None:
        """Fit point 6: on a failed audit in debug only a stop goes out. Slowing a loco known to be running
        (it reports the speed) to a lower non-zero speed is refused, and the refusal offers STOP."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 148 0>")                                     # reports step 19, forward
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.assertTrue(self.session.set_speed(6313, 20, True)[0])
        self.session.audit = pathlib.Path(self.tmp.name)                  # a folder: no record can be appended
        before = len(self.session.sent)
        ok, text = self.session.set_speed(6313, 10, True)
        self.assertFalse(ok)
        self.assertIn("audit record could not be written", text)
        self.assertIn("press STOP (speed 0)", text)
        self.assertEqual(self.session.wanted[6313], (20, True))
        self.assertEqual(len(self.session.sent), before)
        ok, text = self.session.stop(6313)
        self.assertTrue(ok, text)
        self.assertIn("Warning", text)
        self.assertEqual([c for _, c, _ in self.session.sent[before:]], ["<t 6313 0 1>"])
        self.assertEqual(self.session.wanted[6313], (0, True))

    def test_a_refused_send_leaves_wanted_and_speed_unknown_unchanged(self) -> None:
        """Fit point 3: set_speed and raw() record a speed only once _send has sent it. With the audit broken
        in debug, a refused speed leaves wanted and speed_unknown as they were, so a later lower speed is
        still checked in full."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 148 0>")                                     # reports step 19, forward
        self.place(c6313=("west_curve", "south_main"))
        self.session.set_occupancy(self.occ_report())
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])
        self.session.leave()                                              # handed back: speed unknown
        self.assertIn(6313, self.session.speed_unknown)
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.session.audit = pathlib.Path(self.tmp.name)
        before = dict(self.session.wanted)
        for what, action in {
            "raw": lambda: self.session.raw("<t 6313 24 1>"),
            "set_speed": lambda: self.session.set_speed(6313, 24, True),
        }.items():
            with self.subTest(what):
                ok, text = action()
                self.assertFalse(ok, text)
                self.assertIn("audit record could not be written", text)
                self.assertEqual(self.session.wanted, before)
                self.assertIn(6313, self.session.speed_unknown)
        self.session.audit = self.audit                                   # the audit works again
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        ok, text = self.session.set_speed(6313, 10, True)                 # checked in full: the HALT refuses it
        self.assertFalse(ok)
        self.assertIn("HALT", text)

    def test_more_debug_actions_without_an_audit_record(self) -> None:
        """Round 7 finding 3 (#185): release from an order, the plan-halt override (no occupancy report),
        raw <1 MAIN> refused for the audit alone, raw <! P> and <0 MAIN> going out with a warning."""
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        from services.pi_services import beer_orders as bo
        from services.pi_services import kitt_users as ku

        broken = pathlib.Path(self.tmp.name)
        with self.subTest("release from order"):
            data = pathlib.Path(self.tmp.name) / "data"
            seed = pathlib.Path(self.tmp.name) / "staff.json"
            seed.write_text(json.dumps({"staff": ["Pat Example"]}))
            users = ku.Users(data, seed_file=seed)
            queue = bo.BeerQueue(data)
            placed = queue.place(users, "Pat Example", 3, "test")
            self.assertTrue(placed.ok, placed.message)
            queue.step()                                                   # 6313 takes the order
            self.session.beer_queue = queue
            self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
            self.session.audit = broken
            ok, text = self.session.release_from_order("CONFIRM")
            self.assertFalse(ok)
            self.assertIn("audit record could not be written", text)
            order = queue.load().orders[placed.order_id]
            self.assertEqual(order.train, 6313)                            # the queue is unchanged
            self.assertNotEqual(order.state, bo.RELEASED)
            self.session.audit = self.audit
            self.session.beer_queue = None
            self.session.leave()
        with self.subTest("halt override, no occupancy report"):
            self.feed("<l 6313 0 128 0>")
            self.place(c6313=("west_curve", "south_main"))
            self.state.layout.update("csb1", "rx", "<Q 102>", self.clock.t)   # east curve: nobody there
            self.assertIsNone(self.session.occupancy)
            self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
            self.session.audit = broken
            ok, text = self.session.override_halt("CONFIRM")
            self.assertFalse(ok)
            self.assertIn("audit record could not be written", text)
            self.assertEqual(self.session.halt_override, ())
            self.session.audit = self.audit
            self.state.layout.update("csb1", "rx", "<q 102>", self.clock.t)
        with self.subTest("raw power on refused for the audit alone"):
            self.assertEqual(self.session.stop_latch, "")
            self.session.audit = broken
            before = len(self.session.sent)
            ok, text = self.session.raw("<1 MAIN>", "CONFIRM")
            self.assertFalse(ok)
            self.assertIn("audit record could not be written", text)
            self.assertEqual(len(self.session.sent), before)
        with self.subTest("raw stops go out with a warning"):
            before = len(self.session.sent)
            for command in ("<0 MAIN>", "<! P>"):
                ok, text = self.session.raw(command, "CONFIRM")              # <! P> needs CONFIRM
                self.assertTrue(ok, text)
                self.assertIn("Warning", text)
            self.assertEqual([c for _, c, _ in self.session.sent[before:]], ["<0 MAIN>", "<! P>", "<!>", "<0>"])
            self.session.audit = self.audit

    def test_a_halt_override_needs_its_audit_record(self) -> None:
        self.session.ir_clear = dict(IR_FITTED)                     # IR foul sensors fitted, reading clear (S29)
        self.feed("<l 6313 0 128 0>")
        self.place(c6313=("west_curve", "south_main"))
        halt = oc.Halt(1, ("east_curve reports a train, and no train KITT tracks can be there",), ("east_curve",),
                       self.clock.t)
        self.session.set_occupancy(self.occ_report(halt=halt))
        self.assertTrue(self.session.choose(tm.DEBUG, "", "CONFIRM")[0])
        self.session.audit = pathlib.Path(self.tmp.name)
        ok, text = self.session.override_halt("CONFIRM")
        self.assertFalse(ok)
        self.assertIn("audit record could not be written", text)
        self.assertIsNone(self.session.occ_override)

    def test_audit_never_holds_the_password(self) -> None:
        self.session.choose(tm.FULL, "wrong")
        self.session.choose(tm.FULL, GOOD)
        self.session.stop(6313)
        text = self.audit.read_text()
        self.assertNotIn(GOOD, text)
        self.assertNotIn("wrong", text)
        records = [json.loads(l) for l in text.splitlines()]
        self.assertTrue(all(r["dry_run"] for r in records))
        self.assertIn("would send", [r["action"] for r in records])


class LogTailTests(unittest.TestCase):
    def test_follows_new_lines_and_a_rotation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "link_monitor.jsonl"
            line = lambda text: json.dumps({"ts": 1.0, "link": "csb1", "dir": "rx", "line": text}) + "\n"
            path.write_text(line("<p0>"))
            tail = tg.LogTail(path)
            self.assertEqual([e.line for e in tail.history()], ["<p0>"])
            with open(path, "a") as f:
                f.write(line("<p1>") + '{"ts": 2, "link": "csb1", "dir": "rx", "li')
            self.assertEqual([e.line for e in tail.drain()], ["<p1>"])
            with open(path, "a") as f:
                f.write('ne": "<p0 MAIN>"}\n')
            self.assertEqual([e.line for e in tail.drain()], ["<p0 MAIN>"])
            path.rename(path.with_name("old"))
            path.write_text(line("<iDCC-EX V-5.6.6>"))
            self.assertEqual([e.line for e in tail.drain()], ["<iDCC-EX V-5.6.6>"])
            tail.close()

    def test_a_rotation_loses_no_line_written_to_the_old_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "link_monitor.jsonl"
            line = lambda text: json.dumps({"ts": 1.0, "link": "csb1", "dir": "rx", "line": text}) + "\n"
            path.write_text(line("<p1 MAIN>"))
            tail = tg.LogTail(path)
            tail.history()
            with open(path, "a") as f:
                f.write(line("<p0 MAIN>"))                   # written after the last drain, then the file rotates
            old = pathlib.Path(tmp) / "old"
            os.replace(path, old)
            path.write_text(line("<iDCC-EX V-5.6.6>"))
            self.assertEqual([e.line for e in tail.drain()], ["<p0 MAIN>", "<iDCC-EX V-5.6.6>"])
            self.assertEqual(tail.drain(), [])
            tail.close()

    def test_history_goes_on_from_where_it_stopped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "link_monitor.jsonl"
            line = lambda text: json.dumps({"ts": 1.0, "link": "csb1", "dir": "rx", "line": text}) + "\n"
            path.write_text(line("<a>") + line("<b>") + line("<c>") + '{"ts": 2, "link": "csb1", "dir": "rx", "li')
            tail = tg.LogTail(path)
            events = tail.history(limit=2)
            self.assertEqual([e.line for e in events], ["<b>", "<c>"])      # only the last two
            self.assertTrue(all(e.history for e in events))
            with open(path, "a") as f:
                f.write('ne": "<d>"}\n' + line("<e>"))
            self.assertEqual([e.line for e in tail.drain()], ["<d>", "<e>"])   # the half line is finished, none lost
            tail.close()

    def test_a_missing_file_is_empty_and_picked_up_when_it_appears(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "link_monitor.jsonl"
            tail = tg.LogTail(path)
            self.assertEqual(tail.history(), [])
            self.assertEqual(tail.drain(), [])
            path.write_text(json.dumps({"ts": 1.0, "link": "csb1", "dir": "rx", "line": "<p1>"}) + "\n")
            self.assertEqual([e.line for e in tail.drain()], ["<p1>"])
            tail.close()


class ReloadRosterTests(unittest.TestCase):
    def test_an_unreadable_roster_keeps_the_one_in_use(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "roster.toml"
            overrides = pathlib.Path(tmp) / "roster_overrides.json"
            path.write_text('[[locos]]\nid = 6313\nname = "A"\ntype = "beer"\n')
            roster, _ = tg.llo.load_roster(path, overrides)
            now = [100.0]
            session = tg.ThrottleSession(6313, lm.MonitorState(), roster, {}, ta.Gate(check=lambda u, p: False),
                                         None, lambda: now[0])
            self.assertFalse(session.reload_roster(path, overrides))               # first look: nothing new
            now[0] += 5.0
            path.write_text("[[locos]\nthis is not toml")
            self.assertFalse(session.reload_roster(path, overrides))               # damaged: the old roster stays
            self.assertIn(6313, session.roster)
            now[0] += 5.0
            path.write_text('[[locos]]\nid = 6313\nname = "B"\ntype = "beer"\n')
            self.assertTrue(session.reload_roster(path, overrides))
            self.assertEqual(session.roster[6313].name, "B")


class DryRunSafetyTests(unittest.TestCase):
    """This version must not be able to send: no serial imports, no transport, no device opened."""

    def test_throttle_code_has_no_way_to_send(self) -> None:
        self.assertTrue(tg.DRY_RUN)
        for name in ("throttle_gui.py", "throttle_modes.py", "throttle_auth.py", "right_of_way.py"):
            tree = ast.parse((PI / name).read_text())
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    modules = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
                    for module in modules:
                        self.assertNotIn("serial", module, name)
                        self.assertNotIn("dispatcher", module, name)
                if isinstance(node, (ast.Name, ast.Attribute)):
                    ident = node.id if isinstance(node, ast.Name) else node.attr
                    self.assertNotIn(ident, ("SerialTransport", "send_command", "_write_all"), name)
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    self.assertFalse(node.value.startswith("/dev/tty"), name)


class AutomationWindowMonotonicTests(unittest.TestCase):
    """Audit S5: the Throttle judges a running EX-RAIL lap on the monotonic clock, so a forward wall step
    during the lap does not offer full control early, and a backward step does not hold it back longer."""

    WALL0 = 1_766_275_200.0      # 2025-12-21 00:00 UTC

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.mono, self.wall = Clock(1000.0), Clock(self.WALL0)
        self.state = lm.MonitorState()
        self.state.layout = lay.LayoutState(lay.load_layout(OVAL).with_demo_wiring())
        zones, _ = tm.load_zones(OVAL / "automation.toml")
        self.session = tg.ThrottleSession(6313, self.state, {}, zones, gate(self.mono),
                                          pathlib.Path(self.tmp.name) / "audit.jsonl", self.mono, wall=self.wall)
        self.session.password_ok = True
        self.state.ingest(lm.Event(ts=self.wall.t, link="csb1", dir="tx", line="</ START 101>",
                                   prog="lap_scheduler", mono=self.mono.t))
        self.until = self.state.locos.locos[6313].automation.until

    def full(self) -> tm.ModeOption:
        return {o.mode: o for o in self.session.options()}[tm.FULL]

    def test_a_forward_wall_step_during_a_lap_still_refuses_full_control(self) -> None:
        self.wall.t += 10 * 60                                   # NTP: the wall clock steps 10 min forward
        self.mono.t += 5
        self.assertIsNotNone(self.session.automation(6313))
        self.assertFalse(self.full().available)
        self.assertFalse(self.session.choose(tm.FULL, GOOD)[0])

    def test_a_backward_wall_step_does_not_extend_the_lap_window(self) -> None:
        self.wall.t -= 10 * 60
        self.mono.t = self.until + 1
        self.assertIsNone(self.session.automation(6313))
        self.assertTrue(self.full().available)

    def test_the_lap_window_ends_on_time_on_the_monotonic_clock(self) -> None:
        self.mono.t = self.until
        self.assertFalse(self.full().available)
        self.mono.t = self.until + 0.001
        self.assertTrue(self.full().available)

    def test_the_session_reads_loco_activity_on_the_monotonic_clock(self) -> None:
        self.wall.t += 10 * llo.ACTIVE_S                         # the wall clock alone moves far ahead
        self.assertEqual([s.cab for s in self.state.locos.active(self.session.clock())], [6313])
        self.assertIsNotNone(self.session.automation(6313))


class TwoClockTests(unittest.TestCase):
    """Audit S4: the idle timeout runs on the monotonic clock; a wall clock step neither extends nor ends full
    control, and the audit stamps stay wall time."""

    WALL0 = 1_766_275_200.0      # 2025-12-21 00:00 UTC

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.audit = pathlib.Path(self.tmp.name) / "audit.jsonl"
        self.mono, self.wall = Clock(1000.0), Clock(self.WALL0)
        state = lm.MonitorState()
        state.layout = lay.LayoutState(lay.load_layout(OVAL).with_demo_wiring())
        zones, _ = tm.load_zones(OVAL / "automation.toml")
        self.session = tg.ThrottleSession(6313, state, {}, zones, gate(self.mono), self.audit, self.mono,
                                          wall=self.wall)
        self.session.password_ok = True
        self.assertTrue(self.session.choose(tm.FULL, GOOD)[0])

    def test_a_backward_wall_step_does_not_extend_full_control(self) -> None:
        self.wall.t -= 10 * 60                                   # the wall clock steps back 10 min
        self.mono.t += tm.IDLE_TIMEOUT_S[tm.FULL] + 1
        self.assertIn("timed out", self.session.tick())
        self.assertIsNone(self.session.mode)

    def test_a_forward_wall_step_does_not_end_full_control_early(self) -> None:
        self.wall.t += 3600                                      # NTP sync after boot: an hour forward
        self.mono.t += 60
        self.assertEqual(self.session.tick(), "")
        self.assertEqual(self.session.mode, tm.FULL)

    def test_the_idle_timeout_ends_on_time_on_the_monotonic_clock(self) -> None:
        self.mono.t += tm.IDLE_TIMEOUT_S[tm.FULL] - 1
        self.assertEqual(self.session.tick(), "")
        self.assertEqual(self.session.mode, tm.FULL)
        self.mono.t += 1
        self.assertIn("timed out", self.session.tick())
        self.assertIsNone(self.session.mode)

    def test_audit_stamps_and_the_sent_list_stay_wall_time(self) -> None:
        self.wall.t += 125.0
        self.mono.t += 7.0
        self.assertTrue(self.session.set_speed(6313, 0)[0])
        self.assertEqual(self.session.sent[-1][0], self.wall.t)
        records = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertTrue(records)
        stamp = tg.dt.datetime.fromtimestamp(self.wall.t).isoformat(timespec="seconds")
        self.assertEqual(records[-1]["ts"], stamp)

    def test_default_clocks(self) -> None:
        s = tg.ThrottleSession(6313, lm.MonitorState(), {}, {}, gate(), None)
        self.assertIs(s.clock, tg.time.monotonic)
        self.assertIs(s.wall, tg.time.time)


if __name__ == "__main__":
    unittest.main()
