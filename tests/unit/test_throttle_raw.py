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
        self.assertIn("stays off", text)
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
        # D-309: set_speed is refused above the cap and in reverse, in every mode that may drive by hand (semi-auto
        # takes the same path, and refuses an unplaced loco before it).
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
                self.assertIn("stays off", text)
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
            self.assertIn("stays off", text)
        self.assertTrue(self.session.raw("<t 6313 0 1>")[0])               # stopping still works
        self.assertTrue(self.session.clear_stop("ON")[0])
        self.assertNotIn("stays off", self.session.set_speed(6313, 20, True)[1])
        self.session.estop()                                               # the button latches the same way
        self.assertIn("stays off", self.session.set_speed(6313, 20, True)[1])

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


if __name__ == "__main__":
    unittest.main()
