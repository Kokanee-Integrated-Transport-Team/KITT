"""Detector trust (main audit 2026-12-23: AUD-B4-01, AUD-C1-01, AUD-C1-02, AUD-B4-05, AUD-B4-06,
AUD-C1-V1, AUD-C1-03). A detector's CLEAR is a safe reading only when something proves the detector
can see a train. These tests go through the real paths: the occupancy engine (occupancy.update),
KITT LINK's tracker (link_occupancy.Tracker.feed) and its shared report file, and the consumers that
decide something on the result (automatic runs, the right-of-way plan, the bypass rule, the block
lights).

Unlike test_occupancy's Rig, the Rig here gives the engine NO proof unless a test hands it one, so
each test says which proof it relies on. Pure logic and a temporary folder: no window, no device."""

import inspect
import math
import pathlib
import tempfile
import unittest
from dataclasses import replace
from unittest import mock

from services.pi_services import block_lights as bl
from services.pi_services import link_layout as lay
from services.pi_services import link_monitor as lm
from services.pi_services import link_occupancy as lo
from services.pi_services import occupancy as oc
from services.pi_services import right_of_way as rw
from services.pi_services import throttle_modes as tm

BOOT = "11111111-2222-3333-4444-555555555555"   # this test run's boot id (lo.this_boot is patched to it)
_boot_patch = mock.patch.object(lo, "this_boot", lambda: BOOT)


def setUpModule() -> None:
    _boot_patch.start()


def tearDownModule() -> None:
    _boot_patch.stop()


REPO = pathlib.Path(__file__).resolve().parents[2]
OVAL = REPO / "kitt" / "layouts" / "oval-4x8"
DIAGRAM = lay.load_layout(OVAL)
TRACK = DIAGRAM.signals
BLOCKS = list(DIAGRAM.blocks)
ALL_STRAIGHT = {"T1": oc.STRAIGHT, "T2": oc.STRAIGHT, "T3": oc.STRAIGHT, "T4": oc.STRAIGHT}
ON = oc.TrackPower(oc.POWER_ON, 0.0)            # track power proven on since time 0
OFF = oc.TrackPower(oc.POWER_OFF)               # track power proven off
LIVE = {block: 0.0 for block in BLOCKS}         # every block's district proven live since time 0
WEST = "west_curve"


def config(detectors=((WEST, "csb1:101", True),), holdoff=0.0):
    """A made-up occupancy.toml: (block, sensor, commissioned) rows. ``holdoff`` 0 so a CLEAR counts at once
    unless a test is about the hold-off."""
    return oc.parse_config({"direction": {"cw_reference": "north_main.B"}, "timing": {"clear_holdoff_s": holdoff},
                            "detectors": [{"block": b, "sensor": s, "commissioned": c} for b, s, c in detectors]},
                           BLOCKS)


class Rig:
    """An engine on the oval. ``power`` and ``live`` are the proofs handed to every step: none by default."""

    def __init__(self, cfg, power=oc.TrackPower(), live=None, t: float = 1000.0) -> None:
        self.topo = oc.Topo(TRACK, cfg)
        self.state = oc.EngineState()
        self.t = t
        self.power = power
        self.live = dict(live or {})
        self.turnouts = {}
        self.trains = {}
        self.report = None

    def step(self, detectors=(), dt: float = 1.0):
        self.t += dt
        readings = tuple(oc.DetectorReading(b, occ, self.t) for b, occ in detectors)
        trains = tuple(oc.TrainIn(cab, *v) for cab, v in self.trains.items())
        self.state, self.report = oc.update(self.topo, self.state, oc.Inputs(
            readings, (), dict(self.turnouts), trains, (), self.power, dict(self.live)), self.t)
        return self.report

    def place(self, cab, block, direction=None) -> None:
        self.state, ok, text, _ = oc.place_train(self.topo, self.state, cab, block, True, "Pat Example", self.t,
                                                 direction)
        assert ok, text

    def standing(self, cab=6313, block=WEST, seconds=60):
        """A loco on ``block``, its detector reading OCCUPIED, reported at speed 0 for ``seconds``."""
        self.step([(block, True)])
        self.place(cab, block)
        self.trains[cab] = (0, True)
        for _ in range(seconds):
            self.step([(block, True)])
        return self.report


def state_of(report, block=WEST):
    return report.blocks[block].state, report.blocks[block].source


class ProofInputTests(unittest.TestCase):
    """AUD-B4-01, AUD-C1-02: track power and a district-live proof are inputs, and both default to none."""

    def test_the_defaults_prove_nothing(self) -> None:
        # The default-to-unknown lines: a caller that passes nothing gets no proof, at every layer.
        self.assertEqual(oc.TrackPower().state, oc.UNKNOWN)
        self.assertIsNone(oc.TrackPower().since)
        self.assertEqual(oc.Inputs().power, oc.TrackPower())
        self.assertEqual(dict(oc.Inputs().live), {})
        fresh = oc.EngineState()
        self.assertEqual((fresh.power, fresh.live, fresh.sighted), (oc.TrackPower(), {}, set()))
        self.assertIsNone(inspect.signature(lo.Tracker.feed).parameters["live"].default)
        self.assertEqual(oc.sight(oc.TrackPower(), {}, WEST)[0], None)

    def test_a_bare_clear_reads_unknown_and_the_same_clear_with_both_proofs_reads_clear(self) -> None:
        topo = oc.Topo(TRACK, config())
        reading = (oc.DetectorReading(WEST, False, 10.0),)
        _, bare = oc.update(topo, None, oc.Inputs(reading), 10.0)
        self.assertEqual(state_of(bare), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertIn("track power is not known to be on", bare.blocks[WEST].reason)
        self.assertIn("west_curve is UNKNOWN", oc.refuse_automatic(bare, [WEST]))
        self.assertTrue(any("No detector CLEAR is trusted in west_curve" in w for w in bare.warnings))
        _, proven = oc.update(topo, None, oc.Inputs(reading, power=ON, live=LIVE), 10.0)
        self.assertEqual(state_of(proven), (oc.CLEAR, oc.SENSOR))
        self.assertEqual(oc.refuse_automatic(proven, [WEST]), "")
        self.assertFalse(any("No detector CLEAR is trusted" in w for w in proven.warnings))

    def test_power_on_without_a_district_proof_reads_unknown(self) -> None:
        for live in ({}, {"east_curve": 0.0}, {WEST: None}, {WEST: math.nan}, {WEST: "0"}, {WEST: True}, None):
            with self.subTest(live=live):
                report = Rig(config(), ON, live).step([(WEST, False)])
                self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
                self.assertIn("nothing proves that its district is live", report.blocks[WEST].reason)
        topo = oc.Topo(TRACK, config())
        reading = (oc.DetectorReading(WEST, False, 10.0),)
        _, report = oc.update(topo, None, oc.Inputs(reading, power=ON, live="west_curve"), 10.0)   # not a mapping
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertEqual(state_of(Rig(config(), ON, {WEST: 0.0}).step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))

    def test_a_district_proof_without_power_proven_on_reads_unknown(self) -> None:
        cases = {"off": (OFF, "track power is off"),
                 "not given": (oc.TrackPower(), "track power is not known to be on"),
                 "why": (oc.TrackPower(oc.UNKNOWN, None, "track power not seen"), "(track power not seen)"),
                 "on, no since": (oc.TrackPower(oc.POWER_ON), "track power is not known to be on"),
                 "on, NaN since": (oc.TrackPower(oc.POWER_ON, math.nan), "track power is not known to be on"),
                 "on, since True": (oc.TrackPower(oc.POWER_ON, True), "track power is not known to be on"),
                 "lower case": (oc.TrackPower("on", 0.0), "track power is not known to be on"),
                 "a bool": (oc.TrackPower(True, 0.0), "track power is not known to be on"),
                 "not a TrackPower": ("ON", "track power is not known to be on")}
        for name, (power, why) in cases.items():
            with self.subTest(power=name):
                report = Rig(config(), power, LIVE).step([(WEST, False)])
                self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
                self.assertIn(why, report.blocks[WEST].reason)
                self.assertNotEqual(oc.refuse_automatic(report, [WEST]), "")

    def test_occupied_stays_occupied_and_still_halts_with_no_proof_at_all(self) -> None:
        rig = Rig(config())                                             # no power, no district proof
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.UNKNOWN, oc.UNKNOWN))
        report = rig.step([(WEST, True)])                               # a change to OCCUPIED nobody accounts for
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.SENSOR_LOGIC))
        self.assertIsNotNone(report.halt)
        self.assertIn("no train KITT tracks can be there", report.halt.reasons[0])

    def test_power_off_under_a_standing_train_never_yields_clear(self) -> None:
        # The record's scenario: 6313 stands on a commissioned detected block, the stop sequence cuts track
        # power, and the detector then reads CLEAR. On dead rails that is all a current detector can read.
        rig = Rig(config(holdoff=1.0), ON, LIVE)
        self.assertEqual(state_of(rig.standing()), (oc.OCCUPIED, oc.SENSOR_LOGIC))
        rig.power = OFF
        for _ in range(10):
            report = rig.step([(WEST, False)])
            self.assertNotEqual(report.blocks[WEST].state, oc.CLEAR)
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.LOGIC))      # the CLEAR proves nothing: logic stands
        self.assertIn("6313 may be here", report.blocks[WEST].reason)
        self.assertIn("not trusted: track power is off", report.blocks[WEST].reason)
        self.assertEqual(report.trains["6313"].span, (WEST,))            # the train keeps its place
        self.assertEqual(report.trains["6313"].block, WEST)
        self.assertIsNone(report.halt)                                  # power proven off explains the reading
        self.assertIn("west_curve is OCCUPIED", oc.refuse_automatic(report, [WEST]))
        self.assertTrue(any("track power is off" in w for w in report.warnings))
        # Power returns with the train still there: no halt, no second train, and the block is OCCUPIED again.
        rig.power = oc.TrackPower(oc.POWER_ON, rig.t)
        report = rig.step([(WEST, True)])
        self.assertIsNone(report.halt)
        self.assertEqual(list(report.trains), ["6313"])
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.SENSOR_LOGIC))

    def test_a_clear_from_before_power_was_lost_does_not_count_when_power_returns(self) -> None:
        rig = Rig(config(), ON, LIVE)
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))
        rig.power = OFF
        report = rig.step()                                             # no new report: the old CLEAR is void
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertIn("track power is off", report.blocks[WEST].reason)
        for back in (oc.TrackPower(oc.POWER_ON, rig.t + 1.0),           # power proven on again, from now
                     ON):                                               # a caller that repeats its first proof
            with self.subTest(power=back):
                rig.power = back
                report = rig.step()
                self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
                self.assertIn("it counts from its next report", report.blocks[WEST].reason)
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))      # its next report counts

    def test_a_power_proof_that_began_again_between_two_updates_voids_an_older_clear(self) -> None:
        # Power went off and on between two updates: the engine never saw "off", only a later ``since``.
        rig = Rig(config(), ON, LIVE)
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))
        rig.power = oc.TrackPower(oc.POWER_ON, rig.t + 0.5)
        report = rig.step()
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertIn("it counts from its next report", report.blocks[WEST].reason)
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))

    def test_a_district_proof_that_is_lost_voids_the_clear_until_the_next_report(self) -> None:
        rig = Rig(config(), ON, LIVE)
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))
        rig.live = {}
        self.assertEqual(state_of(rig.step()), (oc.UNKNOWN, oc.UNKNOWN))
        rig.live = dict(LIVE)
        self.assertEqual(state_of(rig.step()), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertEqual(state_of(rig.step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))

    def test_a_report_made_before_a_proof_began_does_not_count(self) -> None:
        topo = oc.Topo(TRACK, config())
        for name, power, live in (("power", oc.TrackPower(oc.POWER_ON, 50.0), {WEST: 0.0}),
                                  ("district", ON, {WEST: 50.0})):
            with self.subTest(late=name):
                early = oc.Inputs((oc.DetectorReading(WEST, False, 40.0),), power=power, live=live)
                state, report = oc.update(topo, None, early, 60.0)
                self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
                self.assertIn("it counts from its next report", report.blocks[WEST].reason)
                later = oc.Inputs((oc.DetectorReading(WEST, False, 55.0),), power=power, live=live)
                self.assertEqual(state_of(oc.update(topo, state, later, 61.0)[1]), (oc.CLEAR, oc.SENSOR))

    def test_a_clear_without_proof_does_not_end_a_span(self) -> None:
        both = ((WEST, "csb1:101", True), ("north_main", "csb1:103", True))
        spans = {}
        for name, live in (("proven", LIVE), ("north_main not proven", {WEST: 0.0})):
            rig = Rig(config(both), ON, live)
            rig.turnouts = dict(ALL_STRAIGHT)
            rig.step([(WEST, True), ("north_main", False)])
            rig.place(6313, WEST, oc.CW)
            rig.trains[6313] = (30, True, None, oc.CW)
            spans[name] = rig.step([(WEST, False)]).trains["6313"].span
        self.assertEqual(spans["proven"], ("north_main",))               # a trusted CLEAR ahead stops the span
        self.assertIn("east_curve", spans["north_main not proven"])     # an unproven one does not
        self.assertIn("north_main", spans["north_main not proven"])

    def test_acknowledging_a_halt_keeps_the_train_where_the_clear_has_no_proof(self) -> None:
        for name, power, kept in (("proven", ON, False), ("power off", OFF, True)):
            with self.subTest(power=name):
                rig = Rig(config(((WEST, "csb1:101", True), ("east_curve", "csb1:102", True))), ON, LIVE)
                rig.step([(WEST, False), ("east_curve", False)])
                self.assertIsNotNone(rig.step([("east_curve", True)]).halt)     # nobody accounts for it
                rig.step([("east_curve", False)])                              # the unidentified train moved on
                rig.power = power
                rig.step()
                rig.state, ok, _, _ = oc.acknowledge_halt(rig.topo, rig.state, True, "Pat Example", rig.t)
                self.assertTrue(ok)
                here = [tr for tr in rig.state.trains.values() if "east_curve" in tr.footprint()]
                self.assertEqual(bool(here), kept)


class StoppedTrainTests(unittest.TestCase):
    """AUD-B4-06, AUD-C1-V1: a CLEAR under a train reported stopped is a HALT, not a move."""

    def test_a_trusted_clear_under_a_stopped_train_halts_and_keeps_the_train(self) -> None:
        rig = Rig(config(holdoff=1.0), ON, LIVE)
        rig.standing()
        for _ in range(4):
            report = rig.step([(WEST, False)])
        self.assertIsNotNone(report.halt)
        self.assertEqual(report.halt.blocks, (WEST,))
        self.assertIn("west_curve's detector reads clear, but 6313 is reported stopped there",
                      report.halt.reasons[0])
        self.assertEqual(len(report.halt.reasons), 1)
        self.assertEqual(report.trains["6313"].span, (WEST,))            # not moved on
        self.assertEqual(report.trains["6313"].block, WEST)
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertIn("check it by eye", report.blocks[WEST].reason)
        for other in BLOCKS[1:]:                                        # and not spread over the other blocks
            self.assertEqual(report.blocks[other].trains, ())
        self.assertIn("HALT:", oc.refuse_automatic(report, [WEST]))
        serial = report.halt.serial
        report = rig.step([(WEST, True)])                               # the detector sees it again
        self.assertEqual(report.halt.serial, serial)                    # no second halt
        self.assertEqual(list(report.trains), ["6313"])                 # and no unidentified train

    def test_a_moving_train_still_leaves_without_a_halt(self) -> None:
        rig = Rig(config(holdoff=1.0), ON, LIVE)
        rig.step([(WEST, True)])
        rig.place(6313, WEST)
        rig.trains[6313] = (30, True)
        rig.step([(WEST, True)])
        for _ in range(3):
            report = rig.step([(WEST, False)])
        self.assertIsNone(report.halt)
        self.assertNotIn(WEST, report.trains["6313"].span)
        self.assertEqual(state_of(report), (oc.CLEAR, oc.SENSOR))

    def test_a_train_that_may_still_be_coasting_leaves_without_a_halt(self) -> None:
        for stopped_for, halts in ((5, False), (9, False), (12, True)):      # coast_s is 10 s
            with self.subTest(stopped_for=stopped_for):
                rig = Rig(config(), ON, LIVE)
                rig.step([(WEST, True)])
                rig.place(6313, WEST)
                rig.trains[6313] = (30, True)
                rig.step([(WEST, True)])
                rig.trains[6313] = (0, True)                            # reported stopped from here
                rig.step([(WEST, True)], dt=float(stopped_for))
                report = rig.step([(WEST, False)], dt=0.5)
                self.assertEqual(report.halt is not None, halts)
                self.assertEqual(WEST in report.trains["6313"].span, halts)

    def test_with_a_hold_off_the_coast_window_is_judged_when_the_detector_first_read_clear(self) -> None:
        # The CLEAR counts only after the hold-off, but the train left when the detector first read clear.
        for stopped_for, halts in ((8.5, False), (12.0, True)):              # coast_s is 10 s, the hold-off 1 s
            with self.subTest(stopped_for=stopped_for):
                rig = Rig(config(holdoff=1.0), ON, LIVE)
                rig.step([(WEST, True)])
                rig.place(6313, WEST)
                rig.trains[6313] = (30, True)
                rig.step([(WEST, True)])
                rig.trains[6313] = (0, True)
                rig.step([(WEST, True)], dt=stopped_for)
                rig.step([(WEST, False)], dt=1.0)                       # first reads clear: 9.5 s or 13 s after it ran
                self.assertIn(WEST, rig.state.pending_clear)
                report = rig.step(dt=1.5)                               # the hold-off has passed
                self.assertEqual(report.halt is not None, halts)
                self.assertEqual(WEST in report.trains["6313"].span, halts)

    def test_a_dropout_under_a_stopped_train_is_not_a_halt(self) -> None:
        rig = Rig(config(holdoff=1.0), ON, LIVE)
        rig.standing()
        rig.step([(WEST, False)], dt=0.3)
        report = rig.step([(WEST, True)], dt=0.3)                       # occupied again inside the hold-off
        self.assertIsNone(report.halt)
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.SENSOR_LOGIC))

    def test_an_unidentified_train_may_leave_without_a_halt(self) -> None:
        rig = Rig(config(), ON, LIVE)
        rig.step([(WEST, True)])                                        # first report: an unidentified train
        self.assertEqual(len(rig.report.trains), 1)
        report = rig.step([(WEST, False)], dt=60.0)                     # nobody reported it stopped
        self.assertIsNone(report.halt)
        self.assertEqual(state_of(report), (oc.CLEAR, oc.SENSOR))

    def test_a_clear_under_a_stopped_train_halts_when_power_is_not_proven_off(self) -> None:
        cases = {"no proof at all": (oc.TrackPower(), {}),
                 "power on, district not proven": (ON, {}),
                 "not commissioned": (ON, LIVE)}
        for name, (power, live) in cases.items():
            with self.subTest(case=name):
                rig = Rig(config(((WEST, "csb1:101", name != "not commissioned"),)), power, live)
                rig.standing()
                report = rig.step([(WEST, False)])
                self.assertIsNotNone(report.halt)
                self.assertIn("6313 is reported stopped there", report.halt.reasons[0])
                self.assertEqual(state_of(report), (oc.OCCUPIED, oc.LOGIC))
                self.assertEqual(report.trains["6313"].span, (WEST,))    # kept, not spread round the loop

    def test_with_power_proven_off_the_train_is_kept_and_nothing_halts(self) -> None:
        rig = Rig(config(), ON, LIVE)
        rig.standing()
        rig.power = OFF
        report = rig.step([(WEST, False)])
        self.assertIsNone(report.halt)
        self.assertEqual(report.trains["6313"].span, (WEST,))
        self.assertTrue(any("reads clear with track power off" in w and "kept there" in w for w in report.warnings))
        self.assertNotEqual(report.blocks[WEST].state, oc.CLEAR)


class MegaDetectorTests(unittest.TestCase):
    """AUD-B4-05, AUD-C1-03 (every Mega detector goes stale) and AUD-C1-01 (no Mega detector's CLEAR is
    trusted until a presence proof exists)."""

    def test_a_mega_detector_always_repeats_whatever_the_file_says(self) -> None:
        for extra in ({}, {"repeats": False}, {"repeats": True}):
            with self.subTest(row=extra):
                cfg = oc.parse_config({"direction": {"cw_reference": "north_main.B"}, "detectors": [
                    {"block": WEST, "sensor": "mega:B2", "commissioned": True, **extra}]}, BLOCKS)
                self.assertIs(cfg.detectors[WEST].repeats, True)
        self.assertIs(oc.Detector(WEST, "mega:B2").repeats, True)
        self.assertIs(replace(oc.Detector(WEST, "mega:B2"), repeats=False).repeats, True)
        self.assertIs(oc.Detector(WEST, "csb1:101").repeats, False)     # a CSB1 input reports on change only

    def test_a_mega_detector_row_without_repeats_goes_stale(self) -> None:
        # The record's probe: one report, then no line from the Mega for an hour.
        for first in (False, True):
            with self.subTest(first_reading_occupied=first):
                rig = Rig(config(((WEST, "mega:B2", True),)), ON, LIVE)
                report = rig.step([(WEST, first)])
                self.assertIn("detector mega:B2 reads", report.blocks[WEST].reason)
                report = rig.step(dt=3600.0)
                self.assertNotIn("detector mega:B2 reads", report.blocks[WEST].reason)   # not shown as a reading
                self.assertNotIn(oc.SENSOR, report.blocks[WEST].source)
                self.assertNotEqual(report.blocks[WEST].state, oc.CLEAR)
                if not first:                                            # no train is tracked there: it says why
                    self.assertIn("no reading for 3600 s (stale)", report.blocks[WEST].reason)

    def test_a_csb1_detector_that_reports_on_change_does_not_go_stale(self) -> None:
        rig = Rig(config(), ON, LIVE)
        rig.step([(WEST, False)])
        self.assertEqual(state_of(rig.step(dt=3600.0)), (oc.CLEAR, oc.SENSOR))

    def test_a_commissioned_mega_detector_is_not_trusted_to_say_clear(self) -> None:
        cfg = oc.load_config(OVAL / oc.CONFIG_FILE, BLOCKS)
        b1 = cfg.detectors[WEST]
        self.assertEqual(b1.sensor, "mega:B1")
        commissioned = replace(cfg, detectors={WEST: replace(b1, commissioned=True)})
        rig = Rig(commissioned, ON, LIVE)                                # every other proof is given
        report = rig.step([(WEST, False)])                              # S1: its first report is CLEAR
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertIn(oc.MEGA_LEAD_DOUBT, report.blocks[WEST].reason)
        self.assertIn("presence proof", report.blocks[WEST].reason)
        self.assertIn("west_curve is UNKNOWN", oc.refuse_automatic(report, [WEST]))
        self.assertTrue(any("mega:B1 in west_curve is marked commissioned, but no Mega detector's CLEAR is trusted"
                            in w for w in report.warnings))
        self.assertEqual(oc.clear_doubt(commissioned, rig.state, WEST, rig.t), oc.MEGA_LEAD_DOUBT)
        # The same row on a sensor kind whose lead is not in doubt is trusted: only the Mega rule stops it.
        csb1 = replace(cfg, detectors={WEST: replace(b1, commissioned=True, sensor="csb1:101")})
        self.assertEqual(state_of(Rig(csb1, ON, LIVE).step([(WEST, False)])), (oc.CLEAR, oc.SENSOR))

    def test_the_open_lead_scenario_never_shows_the_block_clear(self) -> None:
        # S2 of the record: B1 marked commissioned, a loco standing on the west curve, then the lead works
        # loose and the Mega prints OCC B1 CLEAR every second.
        cfg = oc.load_config(OVAL / oc.CONFIG_FILE, BLOCKS)
        rig = Rig(replace(cfg, detectors={WEST: replace(cfg.detectors[WEST], commissioned=True)}), ON, LIVE)
        rig.standing()
        for _ in range(5):
            report = rig.step([(WEST, False)])
            self.assertNotEqual(report.blocks[WEST].state, oc.CLEAR)
            self.assertNotEqual(oc.refuse_automatic(report, [WEST]), "")
        self.assertEqual(report.trains["6313"].span, (WEST,))
        self.assertIsNotNone(report.halt)                               # power is on: the reading is a contradiction
        self.assertIn("unplugged", report.halt.reasons[0])

    def test_a_commissioned_mega_detector_still_pins_a_train_and_does_not_end_a_span(self) -> None:
        cfg = oc.load_config(OVAL / oc.CONFIG_FILE, BLOCKS)
        rig = Rig(replace(cfg, detectors={WEST: replace(cfg.detectors[WEST], commissioned=True)}), ON, LIVE)
        rig.turnouts = dict(ALL_STRAIGHT)
        rig.step([(WEST, False)])
        rig.place(6313, "south_main", oc.CW)
        rig.trains[6313] = (30, True, None, oc.CW)
        report = rig.step([(WEST, True)])
        self.assertEqual(report.trains["6313"].block, WEST)              # its OCCUPIED pins the train there
        rig.step([(WEST, False)], dt=3.0)                               # it runs on: its CLEAR proves nothing
        report = rig.step([(WEST, False)], dt=2.0)                      # past the oval's 1 s hold-off
        self.assertNotIn(WEST, rig.state.pending_clear)
        self.assertIsNone(report.halt)
        self.assertIn(WEST, report.trains["6313"].span)
        self.assertNotEqual(report.blocks[WEST].state, oc.CLEAR)

    def test_the_file_may_say_commissioned_and_the_checklist_says_why_it_is_not_trusted(self) -> None:
        cfg = oc.parse_config({"direction": {"cw_reference": "north_main.B"}, "detectors": [
            {"block": WEST, "sensor": "mega:B1", "commissioned": True, "date": "2026-12-24", "notes": "on/off"}]},
            BLOCKS)
        self.assertTrue(cfg.detectors[WEST].commissioned)
        step = oc.commissioning_checklist(cfg)[0]
        self.assertEqual(step.status, oc.COMMISSIONED)
        self.assertIn(oc.MEGA_LEAD_DOUBT, step.note)
        self.assertIn("else UNKNOWN", step.expect)
        self.assertNotIn("Mega", oc.commissioning_checklist(config())[0].note)
        self.assertEqual(oc.lead_doubt("csb1:101"), "")
        self.assertEqual(oc.lead_doubt("mega:B1"), oc.MEGA_LEAD_DOUBT)
        self.assertNotEqual(oc.lead_doubt(None), "")


def line(state, link, text, mono) -> None:
    state.ingest(lm.Event(ts=mono, link=link, dir="rx", line=text, mono=mono))


def power_on(state, mono) -> None:
    """What lo.track_power needs for ON: a tapped program opens the CSB1 port, then the CSB1 reports power
    ON for every track (a bare <p1>)."""
    state.ingest(lm.Event(ts=mono, link="csb1", dir="open", line="", mono=mono))
    line(state, "csb1", "<p1>", mono)


def demo_tracker(data_dir=None):
    """KITT LINK's tracker on the oval with the demo wiring: a commissioned CSB1 detector (csb1:101 to 106)
    on every block, and the demo tag 0A1B2C3D4E for loco 6313 read in west_curve."""
    state = lm.MonitorState()
    state.layout = lay.LayoutState(lay.load_layout(OVAL).with_demo_wiring())
    found, problem = lo.Tracker.build(state.layout.diagram, OVAL, True, data_dir, {}, True, False)
    assert found is not None, problem
    return state, found


class TrackerTests(unittest.TestCase):
    """KITT LINK's side: what it proves, what it cannot, and what the consumers of its report then do."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = pathlib.Path(self.tmp.name)

    def all_clear(self, state, at=100.0) -> None:
        for n in range(101, 107):
            line(state, "csb1", f"<q {n}>", at)

    def test_kitt_link_has_no_district_proof_so_no_clear_is_trusted_and_every_consumer_holds(self) -> None:
        state, track = demo_tracker(self.dir)
        power_on(state, 99.0)                                           # track power IS proven on
        self.all_clear(state)
        report = track.feed(state, 100.5)                               # as KITT LINK calls it: no ``live``
        self.assertEqual(track.state.power.state, oc.POWER_ON)
        self.assertEqual(track.state.live, {})
        for block in BLOCKS:
            self.assertEqual(state_of(report, block), (oc.UNKNOWN, oc.UNKNOWN))
            self.assertIn("nothing proves that its district is live", report.blocks[block].reason)
        self.assertTrue(any("No detector CLEAR is trusted in" in w and "district" in w for w in report.warnings))
        # The shared report file is what the Throttle window and the block lights read.
        shared, problem = lo.read_report(self.dir, 101.0)
        self.assertEqual(problem, "")
        self.assertEqual({b: r.state for b, r in shared.blocks.items()}, {b: oc.UNKNOWN for b in BLOCKS})
        # Automatic runs: refused.
        self.assertIn("west_curve is UNKNOWN", tm.refuse_automation(shared, [WEST]))
        # The block lights: no light goes dark (dark means known clear).
        for sensor_light, logic_light in bl.lights(shared, (), BLOCKS):
            self.assertEqual((sensor_light, logic_light), (bl.UNKNOWN, bl.UNKNOWN))
        # The plan drawing's marks.
        self.assertEqual(lo.plan_marks(shared)[WEST], (oc.UNKNOWN, oc.UNKNOWN))
        # The right-of-way plan: nothing automatic may enter; by hand only with a warning.
        closed = {t: rw.STRAIGHT for t in ("T1", "T2", "T3", "T4")}
        ir = {t: True for t in closed}
        auto = rw.plan(TRACK, [rw.Train(6313, 1, "south_main", "A")], shared.signal_states(), closed, ir)
        self.assertFalse(auto.trains[6313].speed_allowed)
        hand = rw.plan(TRACK, [rw.Train(6313, 1, "south_main", "A", manual=True)], shared.signal_states(), closed, ir)
        self.assertIn("UNKNOWN", hand.trains[6313].warning)
        # The bypass rule: a yielding train stops in the siding.
        self.assertTrue(oc.siding_rule(track.config, "south_bypass", "A", WEST, shared).stop)
        # With a district proof handed in (none exists in KITT LINK), the same lines read CLEAR: the district
        # proof is what was missing, nothing else.
        state2, track2 = demo_tracker(None)
        power_on(state2, 99.0)
        self.all_clear(state2)
        proven = track2.feed(state2, 100.5, live=LIVE)
        self.assertEqual(state_of(proven), (oc.CLEAR, oc.SENSOR))
        self.assertEqual(bl.lights(proven, (), [WEST]), [(bl.OFF, bl.OFF)])
        self.assertEqual(tm.refuse_automation(proven, [WEST]), "")

    def test_with_a_district_proof_but_power_not_seen_no_clear_is_trusted(self) -> None:
        state, track = demo_tracker()
        state.ingest(lm.Event(ts=99.0, link="csb1", dir="open", line="", mono=99.0))
        self.all_clear(state)
        report = track.feed(state, 100.5, live=LIVE)
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))
        self.assertIn("track power is not known to be on (track power not seen)", report.blocks[WEST].reason)
        line(state, "csb1", "<p1>", 101.0)                              # power proven on from 101
        report = track.feed(state, 101.5, live=LIVE)
        self.assertEqual(state_of(report), (oc.UNKNOWN, oc.UNKNOWN))     # the CLEAR was reported before it
        self.assertIn("it counts from its next report", report.blocks[WEST].reason)
        line(state, "csb1", "<q 101>", 102.0)
        self.assertEqual(state_of(track.feed(state, 102.5, live=LIVE)), (oc.CLEAR, oc.SENSOR))

    def test_a_clear_and_the_power_on_in_one_feed_count_by_their_own_times(self) -> None:
        # Both arrive between two feeds. The CLEAR came first, so it was reported on rails not yet proven live.
        state, track = demo_tracker()
        state.ingest(lm.Event(ts=99.0, link="csb1", dir="open", line="", mono=99.0))
        line(state, "csb1", "<q 101>", 100.0)
        line(state, "csb1", "<p1>", 100.2)
        self.assertEqual(state_of(track.feed(state, 100.5, live=LIVE)), (oc.UNKNOWN, oc.UNKNOWN))

    def test_track_power_cut_under_a_standing_train_and_back(self) -> None:
        state, track = demo_tracker(self.dir)
        power_on(state, 99.0)
        for text in ["<Q 101>"] + [f"<q {n}>" for n in range(102, 107)]:
            line(state, "csb1", text, 100.0)
        track.feed(state, 100.2, live=LIVE)
        line(state, "rfid", "TAG 0A1B2C3D4E", 101.0)                    # 6313, in west_curve
        line(state, "csb1", "<l 6313 0 128 1>", 101.0)                  # reported at speed 0
        report = track.feed(state, 101.2, live=LIVE)
        self.assertEqual(report.trains["6313"].block, WEST)
        report = track.feed(state, 130.0, live=LIVE)                    # standing, well past coast_s
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.SENSOR_LOGIC))
        line(state, "csb1", "<p0>", 131.0)                              # the stop sequence cuts track power
        line(state, "csb1", "<q 101>", 131.1)                           # dead rails: the detector reads clear
        for now in (131.3, 133.0, 140.0):
            report = track.feed(state, now, live=LIVE)
            self.assertNotEqual(report.blocks[WEST].state, oc.CLEAR)
        self.assertEqual(track.state.power.state, oc.POWER_OFF)
        self.assertEqual(report.trains["6313"].span, (WEST,))
        self.assertIsNone(report.halt)
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.LOGIC))
        self.assertIn("west_curve is OCCUPIED", oc.refuse_automatic(report, [WEST]))
        self.assertTrue(any("track power is off" in w for w in report.warnings))
        shared, _ = lo.read_report(self.dir, 140.5)
        self.assertEqual(bl.lights(shared, (), [WEST]), [(bl.UNKNOWN, bl.ON)])   # no light goes dark
        line(state, "csb1", "<p1>", 150.0)                              # power back, the train still there
        line(state, "csb1", "<Q 101>", 150.1)
        report = track.feed(state, 150.3, live=LIVE)
        self.assertIsNone(report.halt)
        self.assertEqual(list(report.trains), ["6313"])
        self.assertEqual(state_of(report), (oc.OCCUPIED, oc.SENSOR_LOGIC))

    def test_track_power_is_on_only_when_the_csb1_proved_it(self) -> None:
        state = lm.MonitorState()
        self.assertEqual(lo.track_power(state).state, oc.UNKNOWN)
        line(state, "csb1", "<p1>", 98.0)                               # no tapped program holds the port
        self.assertEqual(lo.track_power(state).state, oc.UNKNOWN)
        power_on(state, 100.0)
        self.assertEqual(lo.track_power(state), oc.TrackPower(oc.POWER_ON, 100.0))
        line(state, "csb1", "<p1 MAIN>", 101.0)                         # a later power line moves the proof's start
        self.assertEqual(lo.track_power(state), oc.TrackPower(oc.POWER_ON, 101.0))
        line(state, "csb1", "<p0>", 102.0)
        self.assertEqual(lo.track_power(state).state, oc.POWER_OFF)
        self.assertIsNone(lo.track_power(state).since)
        line(state, "csb1", "<p1 A>", 103.0)                            # one output only: neither on nor off
        self.assertEqual(lo.track_power(state).state, oc.UNKNOWN)
        line(state, "csb1", "<p0>", 104.0)
        state.untapped["csb1"] = ["a program KITT does not tap"]        # the view is not live: OFF is not proven
        self.assertEqual(lo.track_power(state).state, oc.UNKNOWN)
        state.untapped["csb1"] = []
        line(state, "csb1", "<iDCC-EX V-5.6.6 / MEGA / EX-CSB1 G-c389fe9>", 105.0)     # a restart
        self.assertEqual(lo.track_power(state).state, oc.UNKNOWN)
        named = lm.MonitorState()
        state_open = lm.Event(ts=1.0, link="csb1", dir="open", line="", mono=1.0)
        named.ingest(state_open)
        line(named, "csb1", "<p1 MAIN>", 2.0)                           # by name only (D-440): not every track
        self.assertEqual(lo.track_power(named).state, oc.UNKNOWN)
        for broken in (None, object()):                                 # never raises: no proof
            self.assertEqual(lo.track_power(broken).state, oc.UNKNOWN)
            self.assertIn("cannot be checked", lo.track_power(broken).why)


if __name__ == "__main__":
    unittest.main()
