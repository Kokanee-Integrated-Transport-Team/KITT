"""The Throttle window's raw-command list, hardened 2026-12-11 (docs/permission-modes.md, gaps 1 and 12-15).

Pins the tier of every command letter CommandStation-EX 5.6.6 (the CSB1's firmware) understands. A letter
the firmware gains, or a tier that changes, needs an edit here: anything not on the throttle's list is
blocked. Nothing here opens a device.
"""

from __future__ import annotations

import pathlib
import tempfile
import unittest

from services.pi_services import link_layout as lay
from services.pi_services import link_monitor as lm
from services.pi_services import throttle_gui as tg
from services.pi_services import throttle_modes as tm
from tests.unit.test_throttle import GOOD, OVAL, Clock, gate

A, C, B = tm.ALLOWED, tm.CONFIRM, tm.BLOCKED

# Every command letter in DCCEXParser.cpp / EXRAIL2Parser.cpp of 5.6.6, with the forms that matter.
FIRMWARE_5_6_6 = {
    "t": {"<t 6313 20 1>": A, "<t 1 6313 20 1>": A, "<t 6313>": A, "<t 6313 fast 1>": B},
    "f": {"<f 6313 128>": B},
    "a": {"<a 10 1 1>": B, "<a 41 1>": B},
    "A": {"<A 100 1>": B},
    "T": {"<T>": A, "<T 1 1>": A, "<T 1 0>": A, "<T 1 T>": A, "<T 1 C>": A, "<T 1 X>": A, "<T 1>": B,
          "<T 1 DCC 101 0>": B, "<T 1 SERVO 100 400 200 2>": B, "<T 1 VPIN 30>": B, "<T 1 101 0>": B, "<T 1 Q>": B},
    "o": {"<o 1 255 0 0>": B},
    "z": {"<z 100>": B, "<z -100>": B},
    "y": {"<y 1 2>": B},
    "Z": {"<Z>": A, "<Z 5 1>": B, "<Z 5 30 0>": B},
    "S": {"<S>": A, "<S 1 2 0>": B, "<S 1>": B},
    "w": {"<w 6313 50 20>": C, "<w 6313 1 3>": B, "<w 6313 3 20>": B, "<w 6313 8 8>": B, "<w 6313 29 6>": B,
          "<w 6313 67 30>": B, "<w 6313 x 1>": B},
    "r": {"<r 6313 1>": B},
    "b": {"<b 6313 47 1 1>": C, "<b 6313 29 0 1>": B},
    "m": {"<m 6313 255>": B, "<m 6313 0 0>": B},
    "M": {"<M 0 1 2 3>": B},
    "P": {"<P 0 1 2 3>": B},
    "W": {"<W 50 20>": C, "<W 50 20 1 2>": C, "<W 3 20>": B, "<W 6313>": B},
    "V": {"<V 1 3>": A, "<V 29 5 1>": B},
    "B": {"<B 47 1 1>": C, "<B 29 5 1>": B},
    "R": {"<R>": A, "<R 1 2 3>": B},
    "1": {"<1>": C, "<1 MAIN>": C, "<1 PROG>": C, "<1 A>": C, "<1 JOIN>": B},
    "0": {"<0>": A, "<0 MAIN>": A, "<0 PROG>": A, "<0 B>": A},
    "!": {"<!>": A, "<!P>": C, "<!Q>": A, "<!R>": B},
    "c": {"<c>": A},
    "Q": {"<Q>": A},
    "s": {"<s>": A},
    "E": {"<E>": B},
    "e": {"<e>": B},
    " ": {"< >": B},
    "C": {"<C RESET>": C, "<C PROGBOOST>": B, "<C SPEED28>": B, "<C WIFI x y>": B},
    "D": {"<D CABS>": A, "<D RESET>": B, "<D SERVO 100 200>": B, "<D ANOUT 100 200>": B, "<D HAL SHOW>": B,
          "<D TT 100 5 1>": B, "<D ACK ON>": B, "<D RAM>": B},
    "=": {"<=>": A, "<= A MAIN>": C, "<= B PROG>": C, "<= A OFF>": C, "<= A NONE>": C, "<= A DC 3>": B,
          "<= A DCX 3>": B, "<= A DC_INV 3>": B, "<= A BOOST>": B, "<= A EXT>": B, "<= A AUTO>": B, "<= A INV>": B,
          "<= A MAIN_INV>": B, "<= A MAIN_AUTO>": B},
    "#": {"<#>": A},
    "-": {"<->": B, "<- 6313>": B},
    "F": {"<F 6313 2 1>": A, "<F 6313 DCFREQ 1>": B},
    "^": {"<^ 6313 645>": B},
    "+": {"<+AT>": B},
    "J": {"<J A>": A, "<JR>": A, "<J C 100 2>": B, "<J T 1>": B},
    "I": {"<I 1 3>": B},
    "/": {"</>": A, "</ START 101>": A, "</ PAUSE>": A, "</ KILL ALL>": A, "</ KILL 3>": A,
          "</ START 6313 201>": B, "</ START>": B, "</ RESUME>": B, "</ FREE 1>": B, "</ FREEALL>": B,
          "</ RESERVE 1>": B, "</ LATCH 5>": B, "</ UNLATCH 5>": B, "</ RED 3>": B, "</ GREEN 3>": B, "</ AMBER 3>": B},
    "L": {"<L 1>": B},
    "N": {"<N 1>": B},
    "@": {"<@ 0 1 hello>": B},
}


class FirmwareTableTests(unittest.TestCase):
    def test_every_5_6_6_command_has_its_pinned_tier(self) -> None:
        for letter, cases in FIRMWARE_5_6_6.items():
            for command, tier in cases.items():
                self.assertEqual(tm.classify_raw(command)[0], tier, f"{letter!r}: {command}")

    def test_letters_not_in_the_firmware_are_blocked(self) -> None:
        known = set(FIRMWARE_5_6_6)
        for code in range(33, 127):
            letter = chr(code)
            if letter in known or letter in "<>":
                continue
            self.assertEqual(tm.classify_raw(f"<{letter}>")[0], B, letter)
            self.assertEqual(tm.classify_raw(f"<{letter} 1 2>")[0], B, letter)

    def test_cv122_is_protected(self) -> None:
        # 645's LokPilot 5 "remember current speed" (M-15, D-373): never set from the throttle (S34).
        self.assertIn(122, tm.PROTECTED_CVS)
        for command in ("<w 645 122 0>", "<w 645 122 1>", "<b 645 122 1 1>", "<W 122 0>", "<B 122 1 1>"):
            tier, why = tm.classify_raw(command)
            self.assertEqual(tier, B, command)
            self.assertIn("remember its speed", why)

    def test_speed_zero_locos_match_the_lap(self) -> None:
        from services.pi_services import supervised_lap as sl
        self.assertEqual(tm.SPEED_ZERO_LOCOS, sl.SPEED_ZERO_LOCOS)
        self.assertEqual(set(tm.SPEED_ZERO_LOCOS), {6313, 3176, 645, 688})      # M-09

    def test_speed_limits_match_the_lap_and_the_drive(self) -> None:
        # D-309: the Throttle's limits are M-01 and D-301's, the same as the lap's and the drive's tables.
        from services.pi_services import supervised_drive as sd
        from services.pi_services import supervised_lap as sl
        self.assertEqual(set(tm.SPEED_LIMITS), set(sl.LAP_ALLOWLIST))
        for cab, limit in tm.SPEED_LIMITS.items():
            lap = sl.LAP_ALLOWLIST[cab]
            self.assertEqual(limit.cap, lap.cap, cab)
            self.assertEqual(limit.reverse, lap.directions != (sl.FORWARD,), cab)
            if cab in sd.DRIVE_LIMITS:
                self.assertEqual(limit.cap, sd.DRIVE_LIMITS[cab].cap, cab)
        self.assertEqual({c: (l.cap, l.reverse) for c, l in tm.SPEED_LIMITS.items()},
                         {6313: (24, False), 645: (60, False), 3176: (24, False), 688: (24, False)})

    def test_refuse_limit(self) -> None:
        self.assertEqual(tm.refuse_limit(6313, 24, True), "")
        self.assertIn("capped at speed step 24", tm.refuse_limit(6313, 25, True))
        self.assertEqual(tm.refuse_limit(645, 60, True), "")
        self.assertIn("capped at speed step 60", tm.refuse_limit(645, 61, True))
        for cab in (6313, 645, 3176, 688):
            self.assertIn("forward only", tm.refuse_limit(cab, 1, False))
            self.assertEqual(tm.refuse_limit(cab, 0, False), "")          # a stop, either direction
        self.assertIn("no owner-approved drive limits", tm.refuse_limit(1234, 1, True))
        self.assertEqual(tm.refuse_limit(1234, 0, True), "")
        self.assertEqual([tm.speed_cap(c) for c in (6313, 645, 3176, 688, 1234)], [24, 60, 24, 24, 0])

    def test_protected_cvs(self) -> None:
        for cv in (1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19, 20, 21, 22, 23, 24, 25, 29, 65, 66, 67, 80, 94, 95):
            self.assertIn(cv, tm.PROTECTED_CVS, cv)
            self.assertEqual(tm.classify_raw(f"<w 6313 {cv} 1>")[0], B, cv)
        for cv in (9, 47, 50, 96, 112, 1024):
            self.assertEqual(tm.classify_raw(f"<w 6313 {cv} 1>")[0], C, cv)
        # CV20 extends the consist address (RCN-225): <w 6313 20 1> would put 6313 in consist 100, where it
        # ignores speed packets to 6313. CV21/22 are the consist function enables.
        for command in ("<w 6313 20 1>", "<b 6313 20 0 1>", "<W 20 1>", "<B 20 0 1>", "<w 6313 21 255>", "<W 22 1>"):
            self.assertEqual(tm.classify_raw(command)[0], B, command)

    def test_cvs_values_and_bits_out_of_range_are_blocked(self) -> None:
        # The CSB1 takes a CV above 1023 modulo 1024 (DCC.cpp cv1/cv2): 1025 is CV1, 1032 is CV8 (decoder
        # reset), 1053 is CV29. -25345 is the hash of the keyword CONSIST: <W CONSIST 3> writes CV19/20.
        for command in ("<w 6313 1025 3>", "<w 6313 1032 8>", "<b 6313 1053 5 0>", "<W -25345 3>", "<W 1025 3>",
                        "<B 1053 5 0>", "<w 6313 0 1>", "<w 6313 -3 1>", "<w 6313 50 256>", "<w 6313 50 -1>",
                        "<b 6313 50 8 1>", "<b 6313 50 1 2>", "<B 50 9 1>", "<W 50 300>", "<W 50 999 1 2>"):
            self.assertEqual(tm.classify_raw(command)[0], B, command)
            self.assertIsNone(tm.raw_cv_write(command), command)
        # The CSB1 does no cab check on a write on the main: 0 broadcasts it, -64 (and 65472, which wraps to
        # it) builds a packet another decoder reads as a write to a different CV.
        for command in ("<w -64 237 0>", "<w 65472 237 0>", "<w 0 50 5>", "<b 0 50 1 1>", "<w 10240 50 5>"):
            self.assertEqual(tm.classify_raw(command)[0], B, command)
        self.assertEqual(tm.raw_cv_cab("<w 10239 50 5>"), 10239)
        self.assertIsNone(tm.raw_cv_cab("<W 50 5>"))
        self.assertEqual(tm.raw_cv_write("<b 6313 47 1 1>"), 47)
        self.assertEqual(tm.raw_cv_write("<B 47 7 1 3 4>"), 47)
        self.assertEqual(tm.raw_cv_write("<W 50 255 1 2>"), 50)

    def test_only_plain_ascii(self) -> None:
        # Python's \d and int() accept other scripts' digits; the CSB1 does not.
        for command in ("<w 6313 \u0665\u0660 1>", "<t 6313 \u0662\u0660 1>", "<T \u0661 1>", "<s>\u00a0"):
            self.assertEqual(tm.classify_raw(command)[0], B, ascii(command))

    def test_nothing_unknown_reaches_confirm(self) -> None:
        for command in ("<X something>", "<D RESET>", "<k>", "<C BOGUS>", "</ BOGUS>"):
            self.assertEqual(tm.classify_raw(command), (B, "not on the throttle's list of commands it can check"))

    def test_refuse_start_names_the_loco_a_route_sends_out(self) -> None:
        self.assertIn("sends loco 6313 out", tm.refuse_start(5, False, 6313))
        self.assertEqual(tm.refuse_start(5, False, None), "")
        self.assertIn("sets turnouts", tm.refuse_start(1, True, None))


class RawSessionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.audit = pathlib.Path(self.tmp.name) / "audit.jsonl"
        self.clock = Clock()
        self.state = lm.MonitorState()
        self.state.layout = lay.LayoutState(lay.load_layout(OVAL).with_demo_wiring())
        zones, _ = tm.load_zones(OVAL / "automation.toml")
        self.session = tg.ThrottleSession(6313, self.state, {}, zones, gate(self.clock), self.audit, self.clock,
                                          admin_check=lambda: (True, ""))
        self.session.password_ok = True
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def sent(self):
        return [c for _, c, _ in self.session.sent]

    def test_power_stays_off_after_the_estop_until_on_is_typed(self) -> None:
        self.assertTrue(self.session.raw("<1 MAIN>", "CONFIRM")[0])        # no stop latched yet
        self.session.estop()
        ok, text = self.session.raw("<1 MAIN>", "CONFIRM")
        self.assertFalse(ok)
        self.assertIn("A stop is latched in this window (the EMERGENCY STOP was pressed)", text)
        self.assertNotIn("stays off", text)                                # AUD-B3-01: never said, never known
        self.assertFalse(self.session.raw("<1>", "CONFIRM")[0])
        self.assertFalse(self.session.clear_stop("on")[0])                 # exactly ON
        self.assertTrue(self.session.clear_stop("ON")[0])
        self.assertTrue(self.session.raw("<1 MAIN>", "CONFIRM")[0])
        self.assertFalse(self.session.clear_stop("ON")[0])                 # nothing left to clear
        actions = [line for line in self.audit.read_text().splitlines() if '"stop ' in line]
        self.assertEqual(len(actions), 2)                                  # latched, then cleared

    def test_a_raw_estop_latches_too(self) -> None:
        self.assertTrue(self.session.raw("<!>")[0])
        self.assertFalse(self.session.raw("<1 A>", "CONFIRM")[0])
        self.assertTrue(self.session.raw("<0>")[0])                        # power off still works
        self.session.clear_stop("ON")
        self.assertFalse(self.session.raw("<!P>")[0])                     # CONFIRM since 2026-12-12
        self.assertFalse(self.session.stop_latch)

    def test_estop_lock_sets_every_stored_speed_to_stop(self) -> None:
        # <! P> locks the CSB1's e-stop but keeps each loco's stored speed; <! R> would resume them. So the
        # window follows it with <!>, which sets every stored speed to stop (DCC.cpp estopAll, estopLock).
        self.assertTrue(self.session.add_loco(645)[0])
        self.session.wanted[645] = (30, True)
        ok, text = self.session.raw("<! P>", "CONFIRM")
        self.assertTrue(ok)
        self.assertEqual(self.sent()[-3:], ["<! P>", "<!>", "<0>"])
        self.assertEqual({cab: speed for cab, (speed, _) in self.session.wanted.items()}, {6313: 0, 645: 0})
        self.assertTrue(self.session.stop_latch)
        self.assertFalse(self.session.raw("<1 MAIN>", "CONFIRM")[0])
        ok, text = self.session.clear_stop("ON")
        self.assertTrue(ok)
        self.assertIn("e-stop lock", text)
        self.assertIn("<! R>", text)
        self.assertIn("Blocked", self.session.raw("<! R>", "CONFIRM")[1])
        # The lock keeps any speed asked for and resumes it on <! R>: so none is asked for while it is on.
        ok, text = self.session.set_speed(6313, 20, True)
        self.assertFalse(ok)
        self.assertIn("e-stop lock", text)
        self.assertIn("e-stop lock", self.session.raw("<t 645 30 1>")[1])
        self.assertTrue(self.session.stop(6313)[0])                       # stopping still works
        self.assertEqual(self.session.wanted[645][0], 0)

    def test_drive_limits_apply_in_every_mode(self) -> None:
        # D-309: set_speed is refused above the cap and in reverse in debug and full control (semi-auto: the two
        # test_semi_auto_* limit tests in test_throttle.py).
        for mode in (tm.DEBUG, tm.FULL):
            with self.subTest(mode):
                self.session.leave()
                self.assertTrue(self.session.choose(mode, GOOD, "CONFIRM")[0], mode)
                before = len(self.sent())
                ok, text = self.session.set_speed(6313, 25, True)
                self.assertFalse(ok)
                self.assertIn("capped at speed step 24", text)
                ok, text = self.session.set_speed(6313, 4, False)
                self.assertFalse(ok)
                self.assertIn("forward only", text)
                self.assertEqual(len(self.sent()), before)

    def test_raw_speed_keeps_the_drive_limits(self) -> None:
        # D-309: throttle debug's raw <t> and extra locos included.
        self.assertTrue(self.session.add_loco(645)[0])
        for command, why in (("<t 6313 25 1>", "capped at speed step 24"), ("<t 6313 126 1>", "capped"),
                             ("<t 6313 4 0>", "forward only"), ("<t 645 61 1>", "capped at speed step 60"),
                             ("<t 645 4 0>", "forward only"), ("<t 1 6313 25 1>", "capped")):
            with self.subTest(command):
                before = len(self.sent())
                ok, text = self.session.raw(command)
                self.assertFalse(ok)
                self.assertIn(why, text)
                self.assertEqual(len(self.sent()), before)
        self.assertTrue(self.session.add_loco(1234)[0])
        ok, text = self.session.raw("<t 1234 4 1>")
        self.assertFalse(ok)
        self.assertIn("no owner-approved drive limits", text)
        self.assertTrue(self.session.raw("<t 645 0 0>")[0])                # stopping always works

    def test_a_raw_power_off_latches_the_stop(self) -> None:
        # S34: <0> latches as EMERGENCY STOP does; the CSB1 keeps each loco's speed through it.
        for command in ("<0>", "<0 MAIN>", "<0 PROG>", "<0 A>"):
            with self.subTest(command):
                ok, _ = self.session.raw(command)
                self.assertTrue(ok)
                self.assertEqual(self.sent()[-1], command)
                self.assertIn(command, self.session.stop_latch)
                ok, text = self.session.raw("<1 MAIN>", "CONFIRM")
                self.assertFalse(ok)
                self.assertIn("A stop is latched in this window", text)
                self.assertNotIn("stays off", text)
                self.assertFalse(self.session.set_speed(6313, 20, True)[0])
                self.assertFalse(self.session.raw("<t 6313 20 1>")[0])
                self.assertTrue(self.session.raw("<t 6313 0 1>")[0])          # stopping still works
                self.assertTrue(self.session.clear_stop("ON")[0])

    def test_raw_power_on_sends_speed_zero_to_every_roster_loco_first(self) -> None:
        # M-09: speed 0 to every roster loco, then the power on; nothing resumes on its own.
        self.assertTrue(self.session.add_loco(645)[0])
        self.session.wanted[645] = (30, False)
        self.session.wanted[6313] = (20, True)
        before = len(self.sent())
        ok, text = self.session.raw("<1 MAIN>", "CONFIRM")
        self.assertTrue(ok, text)
        self.assertEqual(self.sent()[before:],
                         ["<t 6313 0 1>", "<t 3176 0 1>", "<t 645 0 0>", "<t 688 0 1>", "<1 MAIN>"])
        self.assertEqual(self.session.wanted[645], (0, False))
        self.assertEqual(self.session.wanted[6313], (0, True))

    def test_raw_power_on_stops_extra_locos_too(self) -> None:
        self.session.wanted[1234] = (0, True)
        before = len(self.sent())
        self.assertTrue(self.session.raw("<1>", "CONFIRM")[0])
        self.assertEqual(self.sent()[before:][-2:], ["<t 1234 0 1>", "<1>"])

    def test_raw_power_on_is_refused_when_speed_zero_cannot_be_recorded(self) -> None:
        self.session.audit = pathlib.Path(self.tmp.name)                 # a folder: cannot be appended to
        before = len(self.sent())
        ok, text = self.session.raw("<1 MAIN>", "CONFIRM")
        self.assertFalse(ok)
        self.assertIn("M-09", text)
        self.assertIn("audit record could not be written", text)
        self.assertEqual(len(self.sent()), before)                        # nothing sent, the power on included

    def test_a_raw_estop_cuts_power_and_holds_speed_at_zero_until_on(self) -> None:
        self.assertTrue(self.session.raw("<!>")[0])
        self.assertEqual(self.sent()[-2:], ["<!>", "<0>"])                 # as the EMERGENCY STOP button does
        for ask in (lambda: self.session.set_speed(6313, 20, True), lambda: self.session.raw("<t 6313 20 1>")):
            ok, text = ask()
            self.assertFalse(ok)
            self.assertIn("A stop is latched in this window (a raw <!> was entered)", text)
        self.assertTrue(self.session.raw("<t 6313 0 1>")[0])               # stopping still works
        self.assertTrue(self.session.clear_stop("ON")[0])
        self.assertNotIn("A stop is latched", self.session.set_speed(6313, 20, True)[1])
        self.session.estop()                                               # the button latches the same way
        self.assertIn("A stop is latched", self.session.set_speed(6313, 20, True)[1])

    def test_raw_cv_writes_on_the_main_only_for_locos_driven_here(self) -> None:
        ok, text = self.session.raw("<w 645 50 5>", "CONFIRM")
        self.assertFalse(ok)
        self.assertIn("not driven in this window", text)
        self.assertFalse(self.session.raw("<b 645 50 1 1>", "CONFIRM")[0])
        self.assertTrue(self.session.raw("<w 6313 50 5>", "CONFIRM")[0])
        self.assertTrue(self.session.add_loco(645)[0])
        self.assertTrue(self.session.raw("<w 645 50 5>", "CONFIRM")[0])
        self.assertTrue(self.session.raw("<W 50 5>", "CONFIRM")[0])        # programming track: no cab

    def test_raw_speed_and_functions_only_for_locos_driven_here(self) -> None:
        ok, text = self.session.raw("<t 645 30 1>")
        self.assertFalse(ok)
        self.assertIn("not driven in this window", text)
        self.assertFalse(self.session.raw("<F 645 2 1>")[0])
        self.assertTrue(self.session.raw("<t 645 0 1>")[0])                # stopping any loco always works
        self.assertTrue(self.session.add_loco(645)[0])
        self.assertTrue(self.session.raw("<F 645 2 1>")[0])
        self.assertNotIn("not driven", self.session.raw("<t 645 30 1>")[1])   # now block protection decides

    def test_raw_start_of_a_route_that_sends_a_loco_out_is_refused(self) -> None:
        self.session.routes = {5: False, 6: False, 7: True}
        self.session.route_locos = {5: 6313, 6: None, 7: None}
        ok, text = self.session.raw("</ START 5>")
        self.assertFalse(ok)
        self.assertIn("sends loco 6313 out", text)
        self.assertTrue(self.session.raw("</ START 6>")[0])
        self.assertIn("sets turnouts", self.session.raw("</ START 7>")[1])
        self.assertIn("Blocked", self.session.raw("</ START 6313 6>")[1])
        self.assertEqual([c for c in self.sent() if c.startswith("</")], ["</ START 6>"])

    def test_raw_start_of_an_unknown_route_is_refused(self) -> None:
        """S51 (D-249): a route whose START, CALL, FOLLOW or SENDLOCO the sketch cannot follow is refused."""
        self.session.routes = {20: False, 6: False}
        self.session.route_locos = {20: None, 6: None}
        self.session.route_unknown = {20: "START(999) names an entry that is not in the sketch"}
        ok, text = self.session.raw("</ START 20>")
        self.assertFalse(ok)
        self.assertIn("cannot be read from the flashed sketch", text)
        self.assertIn("START(999)", text)
        self.assertTrue(self.session.raw("</ START 6>")[0])
        self.assertEqual([c for c in self.sent() if c.startswith("</")], ["</ START 6>"])

    def test_the_flashed_lap_route_is_refused(self) -> None:
        self.assertFalse(self.session.raw("</ START 101>")[0])             # sets turnouts 1 and 2, sends 6313 out


# AUD-B3-01, AUD-B3-06, AUD-B3-V4: a stop result never says a loco stopped or that track power is off. This
# window does not read the CSB1's answer, so no text, latch note, list line or audit record may claim either.
CLAIMS = ("stays off", "every loco stopped", "was stopped (speed 0)", "and track power off", "power is off",
          "power off confirmed", "confirms power off",
          # N276-1: the raw <! P> path. The lock, a held loco and a stored speed are states nothing reported.
          "no loco moves", "was set to stop", "lock (<! p>) is on", "lock is on", "is still on", "every loco stops",
          "power drops", "resumes none")

# N276-2: every raw command that only stops, with the word it needs. <! P> needs CONFIRM; the rest are allowed.
RAW_STOPS = (("<!>", ""), ("<! P>", "CONFIRM"), ("<!P>", "CONFIRM"), ("<0>", ""), ("<0 PROG>", ""), ("<0 MAIN>", ""),
             ("<0 A>", ""), ("<t 6313 0 1>", ""), ("<t 6313 0 0>", ""), ("<t 6313 -1 1>", ""), ("<t 1 6313 0 1>", ""),
             ("<t  6313  0  1 >", ""), ("<t 645 0 1>", ""))


class StopTextTests(unittest.TestCase):
    """Every stop path, and every place that shows its result."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.audit = pathlib.Path(self.tmp.name) / "audit.jsonl"
        self.clock = Clock()
        self.state = lm.MonitorState()
        self.state.layout = lay.LayoutState(lay.load_layout(OVAL).with_demo_wiring())
        zones, _ = tm.load_zones(OVAL / "automation.toml")
        self.admin_on = True
        self.session = tg.ThrottleSession(6313, self.state, {}, zones, gate(self.clock), self.audit, self.clock,
                                          admin_check=lambda: (self.admin_on, "" if self.admin_on else "ended"))
        self.session.password_ok = True
        self.assertTrue(self.session.choose(tm.DEBUG, GOOD, "CONFIRM")[0])

    def feed(self, line: str) -> None:
        self.state.ingest(lm.Event(ts=self.clock.t, link="csb1", dir="rx", line=line, prog="", mono=self.clock.t))

    def armed(self) -> None:
        """As an armed build would be: DRY_RUN off for the rest of the test. Nothing is sent either way."""
        old = tg.DRY_RUN
        tg.DRY_RUN = False
        self.addCleanup(setattr, tg, "DRY_RUN", old)

    def shown(self):
        """Every text a person or a log reader can see after a stop: the latch note, the refusals, the list of
        commands and the audit file."""
        texts = [self.session._stop_state(), self.session._stop_state(capital=True), self.session._stop_refusal(),
                 self.session.clear_stop("no")[1], self.session.set_speed(6313, 20, True)[1],
                 self.session.raw("<1 MAIN>", "CONFIRM")[1]]
        texts += [what for _, _, what in self.session.sent]
        texts += self.audit.read_text(encoding="utf-8").splitlines()
        return texts

    def assert_no_claim(self, texts) -> None:
        for text in texts:
            for claim in CLAIMS:
                self.assertNotIn(claim, text.lower(), text)

    def assert_dry_run_first(self, text: str) -> None:
        self.assertTrue(text.startswith("DRY RUN, NOTHING WAS SENT"), text)
        self.assertIn(tg.HAND_CUT, text)

    def assert_not_confirmed_first(self, text: str) -> None:
        self.assertTrue(text.startswith("NOT CONFIRMED"), text)
        self.assertIn(tg.HAND_CUT, text)
        self.assertNotIn("NOTHING WAS SENT", text)

    def stops(self):
        """Each stop path with the text it returns: the button, STOP, the raw stops, the end of debug."""
        def end_debug() -> str:
            self.admin_on = False
            return self.session.check_admin(force=True)

        def extra_slider() -> str:
            self.assertTrue(self.session.add_loco(645)[0])
            return self.session.set_speed(645, 0)[1]
        stops = {"EMERGENCY STOP": lambda: self.session.estop()[1],
                 "STOP": lambda: self.session.stop(6313)[1],
                 "slider to 0": lambda: self.session.set_speed(6313, 0, True)[1],
                 "slider to 0, direction kept": lambda: self.session.set_speed(6313, 0)[1],
                 "extra loco's slider to 0": extra_slider}
        for command, confirm in RAW_STOPS:                                 # N276-2: every raw stop
            stops[f"raw {command}"] = lambda c=command, w=confirm: self.session.raw(c, w)[1]
        stops["debug ended"] = end_debug                                   # last: it leaves debug
        return stops

    def test_dry_run_stops_say_first_that_nothing_was_sent(self) -> None:
        self.assertTrue(tg.DRY_RUN)
        for name, stop in self.stops().items():
            with self.subTest(name):
                text = stop()
                self.assert_dry_run_first(text)
                self.assert_no_claim([text])
        self.assertTrue(self.session.estop()[0])                          # still always allowed
        self.assertEqual([c for _, c, _ in self.session.sent][-2:], ["<!>", "<0>"])
        for text in (self.session._stop_state(), self.session._stop_state(capital=True),
                     self.session.clear_stop("no")[1]):
            self.assert_dry_run_first(text)
        self.assertIn("DRY RUN, NOTHING WAS SENT", self.session.set_speed(6313, 20, True)[1])
        self.assert_no_claim(self.shown())

    def test_a_sent_stop_reads_not_confirmed(self) -> None:
        self.armed()
        for name, stop in self.stops().items():
            with self.subTest(name):
                text = stop()
                self.assert_not_confirmed_first(text)
                self.assert_no_claim([text])
        self.session.estop()
        self.assert_not_confirmed_first(self.session._stop_state())
        self.assert_not_confirmed_first(self.session._stop_state(capital=True))
        self.assert_no_claim(self.shown())

    def test_raw_stops_never_say_stopped_or_off(self) -> None:
        for command, confirm in (("<!>", ""), ("<! P>", "CONFIRM"), ("<0>", "")):
            with self.subTest(command):
                self.assertTrue(self.session.raw(command, confirm)[0])
                self.assertTrue(self.session.stop_power_off)              # asked for, which is all it means
                self.assert_dry_run_first(self.session._stop_state())
                self.assertIn(f"a raw {command} was entered", self.session.stop_latch)
                self.assert_no_claim(self.shown())
                self.assertTrue(self.session.clear_stop("ON")[0])

    def test_the_view_only_stop_says_nothing_was_sent(self) -> None:
        self.session.view_only_check = lambda: "SSH_CONNECTION is set"
        text = self.session.check_view_only(force=True)
        self.assert_dry_run_first(text)
        self.assertIn("VIEW ONLY", text)
        self.assert_no_claim([text])

    def test_the_stop_latched_record_claims_nothing(self) -> None:
        import json
        self.session.estop()
        records = [json.loads(line) for line in self.audit.read_text(encoding="utf-8").splitlines()]
        latched = [r for r in records if r["action"] == "stop latched"]
        self.assertEqual(len(latched), 1)
        self.assertIs(latched[0]["power_off_commanded"], True)
        self.assertIs(latched[0]["confirmed"], False)
        self.assertIs(latched[0]["dry_run"], True)
        self.assertNotIn("power_off", latched[0])

    def test_a_raw_power_off_of_one_output_is_not_all_power_off(self) -> None:
        # AUD-B3-06: <0 PROG> leaves MAIN as it was. It still latches the stop (no guard is loosened).
        for command, output in (("<0 PROG>", "PROG"), ("<0 A>", "A"), ("<0 MAIN>", "MAIN")):
            with self.subTest(command):
                self.assertTrue(self.session.raw(command)[0])
                self.assertFalse(self.session.stop_power_off)
                self.assertEqual(self.session.stop_partial, [output])
                text = self.session._stop_state()
                self.assertIn(f"power off for output {output} only", text)
                self.assertIn("may be ON", text)
                self.assertNotIn("all track power off", text)
                self.assertFalse(self.session.raw("<1 MAIN>", "CONFIRM")[0])
                self.assertFalse(self.session.set_speed(6313, 20, True)[0])
                self.assert_no_claim(self.shown())
                self.assertTrue(self.session.clear_stop("ON")[0])
                self.assertEqual(self.session.stop_partial, [])
        self.assertTrue(self.session.raw("<0 PROG>")[0])                   # then all outputs: the latch says all
        self.assertTrue(self.session.raw("<0>")[0])
        self.assertTrue(self.session.stop_power_off)
        self.assertIn("all track power off (<0>)", self.session._stop_state())
        self.assertEqual(tm.raw_power_off_output("<0>"), "")
        self.assertEqual(tm.raw_power_off_output("<0 PROG>"), "PROG")
        self.assertEqual(tm.raw_power_off_output("<1 PROG>"), "")

    def test_a_power_on_report_shows_in_the_stop_note(self) -> None:
        # AUD-B3-V4: the latch note is not the window's own belief. A <p1> seen on the tap is shown; a <p0> is
        # never shown as proof that power is off (KITT LINK's tap is not a safety device).
        self.session.estop()
        self.assertEqual(self.session.power_reported_on(), "")            # no report at all: nothing claimed
        self.feed("<p0>")
        self.assertEqual(self.session.power_reported_on(), "")
        self.assertNotIn("reported", self.session._stop_state())
        self.assert_no_claim(self.shown())
        self.feed("<p1 MAIN>")
        self.assertEqual(self.session.power_reported_on(), "ON for: MAIN")
        self.assertIn("The CSB1 last reported track power ON for: MAIN", self.session._stop_state())
        self.assertIn("The CSB1 last reported track power", self.session.set_speed(6313, 20, True)[1])
        self.feed("<p1>")
        self.assertEqual(self.session.power_reported_on(), "ON for: all outputs")
        self.feed("<p0>")
        self.assertEqual(self.session.power_reported_on(), "")
        self.assertTrue(self.session.stop_latch)                           # a report never clears the latch

    # N276-1, N276-2: the stop paths the first round left out, and the colour each result is shown in.
    def fresh(self, dry: bool) -> None:
        """A new session, in dry run or as an armed build would be."""
        self.setUp()
        if not dry:
            self.armed()

    def test_every_stop_result_is_never_green(self) -> None:
        for dry in (True, False):
            self.fresh(dry)
            for name, stop in self.stops().items():
                with self.subTest(name, dry_run=dry):
                    text = stop()
                    self.assertTrue(tg.is_stop_report(text), text)
                    self.assertEqual(tg.result_colour(True, text), tg.RED, text)
        self.assertEqual(tg.result_colour(True, "Would send <F 6313 2 1>  (6313 F2 on)"), tg.GREEN)
        self.assertEqual(tg.result_colour(False, "Would send <F 6313 2 1>  (6313 F2 on)"), tg.RED)
        self.assertEqual(tg.result_colour(False, tg.stop_report("speed 0 for 6313")), tg.RED)
        self.assertEqual(tg.result_colour(True, "Sent <s>. " + tg.stop_report("speed 0 for 6313")), tg.RED)

    def test_the_window_colours_every_result_through_result_colour(self) -> None:
        # No GTK here, so read from source: act() is the one place a result gets its colour, and every stop
        # control (the sliders, the direction buttons, raw, Hand back, Clear stop) shows its result through it.
        source = pathlib.Path(tg.__file__).read_text(encoding="utf-8")
        self.assertIn("colour = result_colour(ok, text)", source)
        self.assertIn("message.set_markup(_span(text, colour, colour != GREEN))", source)
        self.assertNotIn("GREEN if ok else RED", source)
        self.assertIn('raw_verdict.set_markup(_span(f"{tier}: {why}", verdict_colour(tier, raw.get_text())))', source)

    def test_the_tier_line_of_a_raw_stop_is_never_green(self) -> None:
        for command, _ in RAW_STOPS:
            with self.subTest(command):
                self.assertNotEqual(tg.verdict_colour(tm.classify_raw(command)[0], command), tg.GREEN)
        self.assertEqual(tg.verdict_colour(A, "<!>"), tg.DIM)
        self.assertEqual(tg.verdict_colour(A, "<t 6313 0 1>"), tg.DIM)
        self.assertEqual(tg.verdict_colour(C, "<! P>"), tg.AMBER)
        self.assertEqual(tg.verdict_colour(A, "<t 6313 20 1>"), tg.GREEN)
        self.assertEqual(tg.verdict_colour(A, "<s>"), tg.GREEN)
        self.assertEqual(tg.verdict_colour(C, "<1 MAIN>"), tg.AMBER)
        self.assertEqual(tg.verdict_colour(B, "<! R>"), tg.RED)
        self.assertEqual(tg.verdict_colour(B, "<t 6313 fast 0>"), tg.RED)

    def test_a_result_that_is_not_a_stop_keeps_its_plain_text(self) -> None:
        for dry in (True, False):
            self.fresh(dry)
            for call in (lambda: self.session.raw("<s>"), lambda: self.session.raw("<! Q>"),
                         lambda: self.session.raw("<t 6313>"), lambda: self.session.function(6313, 2, True),
                         lambda: self.session.raw("<F 6313 2 1>"), lambda: self.session.add_loco(645)):
                ok, text = call()
                self.assertTrue(ok, text)
                self.assertFalse(tg.is_stop_report(text), text)
                self.assertEqual(tg.result_colour(ok, text), tg.GREEN)
            self.assertFalse(self.session.stop_latch)

    def test_a_raw_stop_names_what_was_asked_for(self) -> None:
        for dry in (True, False):
            self.fresh(dry)
            verb = "not sent" if dry else "sent"
            echo = "Would send" if dry else "Sent"
            self.assertTrue(self.session.add_loco(645)[0])
            for command, confirm, what in (
                    ("<t 6313 0 1>", "", "speed 0 for 6313 (raw <t 6313 0 1>)"),
                    ("<t 645 -1 1>", "", "an emergency stop for 645 (raw <t 645 -1 1>)"),
                    ("<0 PROG>", "", "power off for output PROG only (raw <0 PROG>; every other output is left as "
                                     "it was and may be ON)"),
                    ("<0>", "", "all track power off (raw <0>)"),
                    ("<!>", "", "a stop for every loco (raw <!>), then all track power off (<0>)"),
                    ("<! P>", "CONFIRM", "the CSB1's e-stop lock (raw <! P>), then a stop for every loco (<!>) and "
                                         "all track power off (<0>)")):
                with self.subTest(command, dry_run=dry):
                    ok, text = self.session.raw(command, confirm)
                    self.assertTrue(ok)                                    # a stop is always accepted
                    (self.assert_dry_run_first if dry else self.assert_not_confirmed_first)(text)
                    self.assertIn(f": {what} {verb}", text)
                    self.assertIn(f"{echo} {command}  (raw (", text)       # the command echo follows the report
                    self.assert_no_claim([text])
            self.assertIn("latched in this window until you type ON", self.session.raw("<!>")[1])
            self.assertIn("latched in this window until you type ON", self.session.raw("<0 A>")[1])
            self.assertNotIn("latched", self.session.raw("<t 6313 0 1>")[1])   # a speed 0 latches nothing

    def test_a_slider_stop_says_first_that_nothing_was_sent(self) -> None:
        text = self.session.set_speed(6313, 0, True)[1]
        self.assert_dry_run_first(text)
        self.assertIn("speed 0 for 6313 not sent", text)
        self.assertIn("Would send <t 6313 0 1>", text)
        self.armed()
        text = self.session.set_speed(6313, 0, True)[1]
        self.assert_not_confirmed_first(text)
        self.assertIn("speed 0 for 6313 sent", text)
        self.assertIn("Sent <t 6313 0 1>", text)
        self.assertEqual([c for _, c, _ in self.session.sent][-2:], ["<t 6313 0 1>", "<t 6313 0 1>"])

    def test_the_estop_lock_is_never_called_on(self) -> None:
        # N276-1: after a raw <! P> and a typed ON, the clear text and the later refusals say what was asked
        # for, never that the lock is on, that no loco moves or that a stored speed was set to stop.
        for dry in (True, False):
            self.fresh(dry)
            first = self.assert_dry_run_first if dry else self.assert_not_confirmed_first
            with self.subTest(dry_run=dry):
                ok, text = self.session.raw("<! P>", "CONFIRM")
                self.assertTrue(ok)
                first(text)
                self.assertEqual([c for _, c, _ in self.session.sent][-3:], ["<! P>", "<!>", "<0>"])
                self.assert_no_claim(self.shown())
                ok, text = self.session.clear_stop("ON")
                self.assertTrue(ok)
                first(text)
                self.assertIn("Stop cleared in this window", text)
                self.assertIn("<! R>", text)
                self.assertEqual(tg.result_colour(ok, text), tg.RED)
                self.assertEqual("nothing was sent" in text.lower(), dry)
                self.assert_no_claim([text])
                for refused in (self.session.set_speed(6313, 5, True), self.session.raw("<t 6313 5 1>")):
                    self.assertFalse(refused[0])
                    self.assertIn("DRY RUN, NOTHING WAS SENT" if dry else "NOT CONFIRMED", refused[1])
                    self.assertIn(tg.HAND_CUT, refused[1])
                    self.assertIn("e-stop lock", refused[1])
                    self.assertEqual("nothing was sent" in refused[1].lower(), dry)
                    self.assert_no_claim([refused[1]])
                first(self.session._stop_refusal())
                self.assert_no_claim([what for _, _, what in self.session.sent])
                self.assert_no_claim(self.audit.read_text(encoding="utf-8").splitlines())
                self.assertEqual([c for _, c, _ in self.session.sent][-3:], ["<! P>", "<!>", "<0>"])

    def test_a_cleared_stop_without_the_lock_claims_nothing(self) -> None:
        self.session.estop()
        ok, text = self.session.clear_stop("ON")
        self.assertTrue(ok)
        self.assertIn("Stop cleared in this window", text)
        self.assertIn("sent nothing", text)
        self.assertNotIn("again", text)                    # "on again" would say power went off
        self.assertNotIn("e-stop lock", text)
        self.assertFalse(tg.is_stop_report(text))
        self.assert_no_claim([text])

    def test_leaving_debug_with_an_extra_loco_reports_its_stop_first(self) -> None:
        # Hand back, a mode change and the idle timeout send speed 0 to the extra locos: the same stop report.
        def timeout() -> str:
            self.clock.t += tm.IDLE_TIMEOUT_S[tm.DEBUG] + 1
            return self.session.tick()
        ways = {"Hand back": lambda: self.session.leave(),
                "mode change": lambda: self.session.choose(tm.FULL, GOOD)[1],
                "timed out": timeout}
        for dry in (True, False):
            for name, way in ways.items():
                with self.subTest(name, dry_run=dry):
                    self.fresh(dry)
                    self.assertTrue(self.session.add_loco(645)[0])
                    self.assertTrue(self.session.add_loco(688)[0])
                    text = way()
                    (self.assert_dry_run_first if dry else self.assert_not_confirmed_first)(text)
                    self.assertIn("speed 0 for 645, 688 " + ("not sent" if dry else "sent"), text)
                    self.assertEqual(tg.result_colour(True, text), tg.RED)
                    self.assert_no_claim([text])
                    self.assertEqual([c for _, c, _ in self.session.sent][-2:], ["<t 645 0 1>", "<t 688 0 1>"])
                    self.fresh(dry)                                        # no extra loco: no stop, no report
                    before = len(self.session.sent)
                    text = way()
                    self.assertFalse(tg.is_stop_report(text), text)
                    self.assertEqual(len(self.session.sent), before)

    def test_no_raw_command_description_states_a_stop_as_fact(self) -> None:
        # The tier text is shown beside the raw box, in the CONFIRM prompt, in the list and in the audit file.
        for cases in FIRMWARE_5_6_6.values():
            for command in cases:
                self.assert_no_claim([tm.classify_raw(command)[1]])
        self.assert_no_claim([tm.classify_raw("<C RESET>")[1], tm.classify_raw("<! P>")[1]])
        self.assertIn("<! R>", tm.classify_raw("<! P>")[1])

    def test_the_power_note_never_prints_off(self) -> None:
        # N276-3: outputs that differ are reported as "OFF, MAIN ON"; only the ON part is ever shown.
        self.session.estop()
        self.feed("<p0>")
        self.feed("<p1 MAIN>")
        self.assertEqual(self.session.power_reported_on(), "ON for: MAIN")
        text = self.session._stop_state()
        self.assertIn("The CSB1 last reported track power ON for: MAIN", text)
        self.assertNotIn("OFF", text.split("The CSB1 last reported")[1])
        self.feed("<p1 A>")
        self.assertEqual(self.session.power_reported_on(), "ON for: MAIN, A")
        self.feed("<p1>")
        self.feed("<p0 PROG>")
        self.assertEqual(self.session.power_reported_on(), "ON for: all outputs")
        self.assertNotIn("OFF", self.session._stop_state().split("The CSB1 last reported")[1])
        self.feed("<iDCC-EX V-5.6.6 / ESP32 / EXCSB1 G-x>")
        self.assertEqual(self.session.power_reported_on(), "")             # restarted: unknown, nothing shown

    def test_this_file_runs_whole_when_run_directly(self) -> None:
        # N276-4: the __main__ guard is the last thing in the file, so no test class is defined after it.
        source = pathlib.Path(__file__).read_text(encoding="utf-8")
        guard = 'if __name__ == "__main__":'
        self.assertEqual(source.count("\n" + guard), 1)
        self.assertTrue(source.rstrip().endswith(guard + "\n    unittest.main()"))


if __name__ == "__main__":
    unittest.main()
