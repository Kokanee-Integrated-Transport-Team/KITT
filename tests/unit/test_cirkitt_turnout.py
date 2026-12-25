"""Tests for the turnout driver abstraction in cirKITT's wiring model (cirkitt_model.parse_turnout) and
its checks (cirkitt_turnout.py). Text only, no hardware."""

import contextlib
import datetime
import io
import itertools
import pathlib
import re
import shutil
import tempfile
import tomllib
import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_toml as ctoml
from services.pi_services import cirkitt_turnout as ct
from tests.unit import test_cirkitt_erc as te

REAL_PARTS = cm.load_parts()
PARTS = dict(te.PARTS)
PARTS.update({k: REAL_PARTS[k] for k in ("servo-hobby", "ir-foul-sensor", "ir-foul-emitter", "microswitch-spdt")})
PARTS["board"] = te.part("board", [(p.name, p.type) for p in te.PARTS["board"].pins]
                         + [("D3", "output"), ("D4", "bidirectional"), ("D5", "bidirectional")])
PARTS["arduino-mega-2560"] = REAL_PARTS["arduino-mega-2560"]
PARTS["switch"] = te.part("switch", [("IN", "power_in"), ("OUT", "power_out"), ("EN", "input")])

PLACES = [
    {"id": "mega", "part": "board", "ref": "U1"},
    {"id": "psu", "part": "psu", "ref": "PS1"},
    {"id": "sv1", "title": "T1 servo", "part": "servo-hobby", "ref": "M1"},
    {"id": "sw1", "title": "T1 servo supply switch", "part": "switch", "ref": "Q1"},
    {"id": "ms1n", "title": "T1 normal contact", "part": "microswitch-spdt", "ref": "S1"},
    {"id": "ms1r", "title": "T1 reverse contact", "part": "microswitch-spdt", "ref": "S2"},
    {"id": "ir1", "title": "T1 foul sensor", "part": "ir-foul-sensor", "ref": "IR1"},
    {"id": "ire1", "title": "T1 foul emitter", "part": "ir-foul-emitter", "ref": "IR2"},
    {"id": "sv2", "title": "T2 servo", "part": "servo-hobby", "ref": "M2"},
    {"id": "ms2n", "title": "T2 normal contact", "part": "microswitch-spdt", "ref": "S3"},
    {"id": "ms2r", "title": "T2 reverse contact", "part": "microswitch-spdt", "ref": "S4"},
    {"id": "sw2", "title": "T2 servo supply switch", "part": "switch", "ref": "Q2"},
    {"id": "ir2", "title": "T2 foul sensor", "part": "ir-foul-sensor", "ref": "IR3"},
    {"id": "ire2", "title": "T2 foul emitter", "part": "ir-foul-emitter", "ref": "IR4"},
]

WIRES = [{"id": "W1", "from": "mega:OUT", "to": "sv1:SIG"}, {"id": "W2", "from": "psu:V_POS", "to": "sw1:IN"},
         {"id": "W3", "from": "sw1:OUT", "to": "sv1:V+"}, {"id": "W4", "from": "ms1n:COM", "to": "mega:IN"},
         {"id": "W5", "from": "ms1r:COM", "to": "mega:D2"}, {"id": "W6", "from": "mega:D3", "to": "sw1:EN"},
         {"id": "G1", "from": "ms1n:NO", "to": "mega:GND"}, {"id": "G2", "from": "ms1r:NO", "to": "mega:GND"},
         {"id": "G3", "from": "psu:V_NEG", "to": "mega:GND"}, {"id": "I1", "from": "ir1:VS", "to": "psu:V_POS"},
         {"id": "I2", "from": "ir1:GND", "to": "mega:GND"}, {"id": "I3", "from": "ir1:OUT", "to": "mega:D4"},
         {"id": "I4", "from": "ire1:A", "to": "mega:D5"}, {"id": "I5", "from": "ire1:K", "to": "mega:GND"}]
_SWITCH_PATCH = None
_READ_PATCH = None
_DRIVE_PATCH = None


def setUpModule():
    # The test part "switch" stands for a confirmed switching part; the library has none yet (D-527).
    # The test part "board" stands for a controller whose input and output pins are confirmed.
    global _SWITCH_PATCH, _READ_PATCH, _DRIVE_PATCH
    _SWITCH_PATCH = mock.patch.object(ct, "SWITCH_PARTS", frozenset({"switch"}))
    _SWITCH_PATCH.start()
    _READ_PATCH = mock.patch.object(ct, "READ_PINS", dict(ct.READ_PINS, board=frozenset({"IN", "D2", "D4"})))
    _READ_PATCH.start()
    _DRIVE_PATCH = mock.patch.object(ct, "DRIVE_PINS", dict(
        ct.DRIVE_PINS, board=frozenset({"OUT", "D2", "D3", "D4", "D5"})))
    _DRIVE_PATCH.start()


def tearDownModule():
    _SWITCH_PATCH.stop()
    _READ_PATCH.stop()
    _DRIVE_PATCH.stop()

GOOD = {"id": "T1", "title": "East crossover", "driver_type": "servo", "driver": "mega:OUT", "actuator": "sv1",
        "power": "sv1:V+", "power_switched": True, "switch": "sw1", "spring": "peco_over_centre",
        "feedback": ["ms1n:COM", "ms1r:COM"], "feedback_type": "microswitch", "feedback_side": "tie_bar",
        "foul_sensors": ["ir1", "ire1"]}


def wiring(wires=None, **changes):
    raw = dict(GOOD)
    for key, value in changes.items():
        if value is None:
            raw.pop(key, None)
        else:
            raw[key] = value
    data = {"schema_version": 1, "place": PLACES, "turnout": [raw], "wires": WIRES if wires is None else wires}
    return cm.parse_wiring(te.system(), PARTS, [("bench.toml", data)])


def rows(**changes):
    return {r.check: r for r in ct.check_turnouts(wiring(**changes))}


T2 = dict(GOOD, id="T2", driver="mega:D2", actuator="sv2", power="sv2:V+", switch="sw2",
          feedback=["ms2n:COM", "ms2r:COM"], foul_sensors=["ir2", "ire2"])


def pair(t1, t2, wires=()):
    data = {"schema_version": 1, "place": PLACES, "turnout": [t1, t2], "wires": list(wires)}
    w = cm.parse_wiring(te.system(), PARTS, [("bench.toml", data)])
    return ct.check_turnouts(w)


class ModelTests(unittest.TestCase):
    def test_a_turnout_is_read(self) -> None:
        (t,) = wiring().turnouts
        self.assertEqual(t.driver_type, "servo")
        self.assertEqual(t.driver, (("mega", "OUT"),))
        self.assertEqual(t.power, ("sv1", "V+"))
        self.assertTrue(t.power_switched)
        self.assertEqual(t.feedback, (("ms1n", "COM"), ("ms1r", "COM")))
        self.assertEqual(t.foul_sensors, ("ir1", "ire1"))
        self.assertEqual(t.source, "bench.toml")
        self.assertEqual(t.status, "placeholder")

    def test_only_id_is_required(self) -> None:
        data = {"schema_version": 1, "place": PLACES, "turnout": [{"id": "T9"}]}
        (t,) = cm.parse_wiring(te.system(), PARTS, [("b.toml", data)]).turnouts
        self.assertEqual((t.title, t.driver_type, t.driver, t.power_switched), ("T9", None, (), None))

    def test_no_turnouts_is_empty(self) -> None:
        data = {"schema_version": 1, "place": PLACES}
        self.assertEqual(cm.parse_wiring(te.system(), PARTS, [("b.toml", data)]).turnouts, ())

    def test_bad_turnouts_are_refused(self) -> None:
        for change in ({"driver_type": "magic"}, {"driver": "nowhere:OUT"}, {"driver": "mega:NOPE"},
                       {"actuator": "ghost"}, {"power": "sv1"}, {"power_switched": "yes"}, {"switch": "ghost"},
                       {"spring": "rubber"}, {"feedback": ["ms1n:XX"]}, {"feedback_type": "optical"},
                       {"feedback_side": "under"}, {"foul_sensors": ["ghost"]}, {"status": "maybe"},
                       {"driver": 5}, {"blokcs": ["B5"]}, {"servo": "sv1"}):
            with self.subTest(change=change), self.assertRaises(cm.ModelError):
                wiring(**change)

    def test_a_turnout_listed_twice_is_refused(self) -> None:
        data = {"schema_version": 1, "place": PLACES, "turnout": [{"id": "T1"}, {"id": "T1"}]}
        with self.assertRaises(cm.ModelError):
            cm.parse_wiring(te.system(), PARTS, [("b.toml", data)])

    def test_the_real_wiring_still_loads(self) -> None:
        self.assertIsInstance(cm.load_wiring().turnouts, tuple)

    def test_new_parts_mark_every_rating_unverified(self) -> None:
        for ident in ("servo-hobby", "ir-foul-sensor", "ir-foul-emitter", "microswitch-spdt"):
            part = REAL_PARTS[ident]
            with self.subTest(part=ident):
                self.assertTrue(any("UNVERIFIED" in n for n in part.notes))
                for pin in part.pins:
                    self.assertEqual((pin.i_max_a, pin.v_min, pin.v_max), (None, None, None))


class CheckTests(unittest.TestCase):
    def test_a_complete_servo_turnout_reads_ok(self) -> None:
        found = rows()
        self.assertEqual(list(found), ["driver", "point feedback", "actuator power", "foul sensor", "wiring",
                                       "double use", "power-up", "frog relay"])
        self.assertTrue(all(r.verdict == cc.OK for c, r in found.items() if c not in ("power-up", "frog relay")),
                        found)
        self.assertEqual(found["power-up"].verdict, cc.SKIP)
        self.assertIn("D-204", found["power-up"].text)
        self.assertIn("D-527", found["actuator power"].text)

    def test_every_row_has_a_known_verdict(self) -> None:
        for r in ct.check_turnouts(wiring(driver=None, feedback=None, power=None, foul_sensors=None)):
            self.assertIn(r.verdict, cc.VERDICTS)
            if r.verdict == cc.CANNOT:
                self.assertTrue(r.missing, r)

    # driver
    def test_driver_missing_is_cannot(self) -> None:
        r = rows(driver=None, driver_type=None)["driver"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertEqual(len(r.missing), 2)

    def test_driver_pin_count(self) -> None:
        self.assertEqual(rows(driver=["mega:OUT", "mega:D2"])["driver"].verdict, cc.FAIL)
        self.assertEqual(rows(driver_type="stall_motor")["driver"].verdict, cc.FAIL)
        self.assertEqual(rows(driver_type="solenoid_pair", driver=["mega:OUT", "mega:D2"], actuator=None, power=None)["driver"].verdict, cc.OK)

    def test_driver_pin_that_cannot_drive_fails(self) -> None:
        for pin in ("mega:IN", "mega:VIN", "mega:NC"):
            with self.subTest(pin=pin):
                self.assertEqual(rows(driver=pin)["driver"].verdict, cc.FAIL)

    def test_passive_driver_pin_warns(self) -> None:
        self.assertEqual(rows(driver="mega:GND")["driver"].verdict, cc.WARN)

    def test_other_type_is_allowed(self) -> None:
        r = rows(driver_type="other", driver=["mega:OUT", "mega:D2"], actuator=None, power=None)["driver"]
        self.assertEqual(r.verdict, cc.OK)
        self.assertIn("only its pins", r.text)

    # point feedback
    def test_feedback_missing_is_cannot(self) -> None:
        r = rows(feedback=None, feedback_type=None, feedback_side=None)["point feedback"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertEqual(len(r.missing), 3)

    def test_reeds_fail(self) -> None:
        self.assertEqual(rows(feedback_type="reed")["point feedback"].verdict, cc.FAIL)

    def test_wrong_side_fails(self) -> None:
        self.assertEqual(rows(feedback_side="other")["point feedback"].verdict, cc.FAIL)

    def test_one_contact_fails(self) -> None:
        r = rows(feedback="ms1n:COM")["point feedback"]
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("D-001", r.text)

    def test_one_spdt_no_and_nc_fails(self) -> None:
        r = rows(feedback=["ms1n:NO", "ms1n:NC"])["point feedback"]
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("one switch", r.text)

    def test_the_same_contact_twice_fails(self) -> None:
        r = rows(feedback=["ms1n:COM", "ms1n:COM"])["point feedback"]
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("twice", r.text)

    def test_two_distinct_switches_pass(self) -> None:
        self.assertEqual(rows(feedback=["ms1n:NO", "ms1r:NO"])["point feedback"].verdict, cc.OK)
        self.assertEqual(rows(feedback=["ms1n:COM", "ms1r:NC", "ms1r:NO"])["point feedback"].verdict, cc.OK)

    # actuator power
    def test_servo_always_on_fails(self) -> None:
        self.assertEqual(rows(power_switched=False)["actuator power"].verdict, cc.FAIL)

    def test_servo_without_spring_fails(self) -> None:
        self.assertEqual(rows(spring="none")["actuator power"].verdict, cc.FAIL)

    def test_servo_switched_without_switch_is_cannot(self) -> None:
        r = rows(switch=None)["actuator power"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertTrue(any("switch" in m for m in r.missing))

    def test_servo_power_unknown_is_cannot(self) -> None:
        r = rows(power=None, power_switched=None, spring=None)["actuator power"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertEqual(len(r.missing), 3)

    def test_power_needs_a_driver_type(self) -> None:
        self.assertEqual(rows(driver_type=None, actuator=None)["actuator power"].verdict, cc.CANNOT)
        # a servo part as the actuator applies the servo rules even with no driver_type (S2)
        self.assertEqual(rows(driver_type=None)["actuator power"].verdict, cc.OK)

    def test_other_types_are_not_checked_but_said(self) -> None:
        motor = {"driver_type": "stall_motor", "driver": ["mega:OUT", "mega:D2"], "actuator": "psu",
                 "power": "psu:V_POS"}
        self.assertEqual(rows(**motor)["actuator power"].verdict, cc.FAIL)   # V_POS is power_out
        self.assertEqual(rows(**dict(motor, actuator=None, power=None))["actuator power"].verdict, cc.CANNOT)

    # foul sensor
    def test_no_foul_sensor_is_cannot(self) -> None:
        r = rows(foul_sensors=None)["foul sensor"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertIn("D-001", r.text)

    # round 2 (Ron XXI): S1 to S5
    def test_s1_power_probes_are_not_ok(self) -> None:
        for change, verdict in (({"switch": "sv1"}, cc.FAIL), ({"switch": "ir1"}, cc.FAIL),
                                ({"switch": "mega"}, cc.FAIL), ({"power": "mega:OUT"}, cc.FAIL),
                                ({"power": "ms1n:COM"}, cc.FAIL), ({"actuator": "ir1", "power": "ir1:VS"}, cc.CANNOT),
                                ({"actuator": None}, cc.CANNOT), ({"power": "sv1:GND"}, cc.FAIL),
                                ({"power": "sv1:SIG"}, cc.FAIL)):
            with self.subTest(change=change):
                # without ir1's supply wire, which would decide the ir1 case on its own
                found = rows(wires=[x for x in WIRES if x["id"] != "I1"], **change)
                self.assertEqual(found["actuator power"].verdict, verdict)

    def test_s2_other_type_on_a_servo_part_keeps_d579(self) -> None:
        found = rows(driver_type="other", power_switched=False)
        self.assertEqual(found["actuator power"].verdict, cc.FAIL)
        self.assertEqual(found["driver"].verdict, cc.WARN)
        self.assertIn("servo part", found["driver"].text)

    def test_s3_foul_sensor_must_be_a_confirmed_beam_part(self) -> None:
        for sensors in (["psu"], ["sv1"], ["ir1"], ["ire1"], ["ir1", "psu"]):
            with self.subTest(sensors=sensors):
                self.assertEqual(rows(foul_sensors=sensors)["foul sensor"].verdict, cc.CANNOT)

    def test_s3_feedback_must_be_on_contact_parts(self) -> None:
        # B1r: a place that is not a confirmed contact part is not a switch.
        for pins in (["mega:OUT", "ms1r:COM"], ["sv1:V+", "ms1r:COM"], ["mega:OUT", "sv1:V+"],
                     ["sv1:V+", "ir1:OUT"]):
            with self.subTest(pins=pins):
                self.assertEqual(rows(feedback=pins)["point feedback"].verdict, cc.FAIL)
        # two confirmed switches and one extra place that is not confirmed: not OK
        r = rows(feedback=["ms1n:COM", "ms1r:COM", "mega:OUT"])["point feedback"]
        self.assertEqual(r.verdict, cc.CANNOT)

    def test_s4_double_use_fails(self) -> None:
        self.assertEqual(rows(driver_type="stall_motor", driver=["mega:OUT", "mega:OUT"])["driver"].verdict, cc.FAIL)
        self.assertEqual(rows(driver_type="stall_motor", driver=["mega:OUT", "mega:OUT"])["double use"].verdict,
                         cc.FAIL)
        twin = dict(GOOD, id="T2")
        data = {"schema_version": 1, "place": PLACES, "turnout": [dict(GOOD), twin]}
        w = cm.parse_wiring(te.system(), PARTS, [("bench.toml", data)])
        double = [r for r in ct.check_turnouts(w) if r.check == "double use"]
        self.assertEqual([r.verdict for r in double], [cc.FAIL, cc.FAIL])
        self.assertIn("pin mega:OUT", double[0].text)
        own = dict(GOOD, id="T2", driver="mega:D2", actuator="sv2", power="sv2:V+", switch="psu",
                   feedback=["ms2n:COM", "ms2r:COM"], foul_sensors=["ir1", "ire1"])
        data = {"schema_version": 1, "place": PLACES, "turnout": [dict(GOOD), own]}
        w = cm.parse_wiring(te.system(), PARTS, [("bench.toml", data)])
        double = {r.subject: r for r in ct.check_turnouts(w) if r.check == "double use"}
        self.assertTrue(all(r.verdict == cc.FAIL for r in double.values()))   # the foul beam is shared
        self.assertTrue(all("place ir1" in r.text for r in double.values()))

    def test_t1_a_contact_twice_with_a_second_switch_fails(self) -> None:
        r = rows(feedback=["ms1n:COM", "ms1n:COM", "ms1r:COM"])["point feedback"]
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("twice", r.text)

    def test_r1_placeholder_is_marked(self) -> None:
        self.assertTrue(all("[placeholder]" in r.subject for r in rows().values()))
        self.assertFalse(any("[placeholder]" in r.subject for r in rows(status="known").values()))

    def test_r2_one_place_in_two_roles_fails(self) -> None:
        r = rows(driver="ms1n:NO", driver_type="other", feedback=["ms1n:COM", "ms1r:COM"])["double use"]
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("two roles", r.text)
        self.assertEqual(rows(foul_sensors=["ir1", "ir1", "ire1"])["double use"].verdict, cc.FAIL)

    def test_r3_frog_relay_is_not_checked_and_says_so(self) -> None:
        r = rows()["frog relay"]
        self.assertEqual(r.verdict, cc.SKIP)
        self.assertIn("D-328", r.text)

    # round 4 (Ron XXI): T2-new, S6-new, V-wiring
    def test_mut01_power_on_another_servo_fails(self) -> None:
        self.assertEqual(rows(actuator="sv2", power="sv1:V+")["actuator power"].verdict, cc.FAIL)

    def test_mut11_an_extra_unconfirmed_foul_place_is_cannot(self) -> None:
        self.assertEqual(rows(foul_sensors=["ir1", "ire1", "psu"])["foul sensor"].verdict, cc.CANNOT)

    def test_mut17_19_20_sole_shared_item_fails_double_use(self) -> None:
        for name, t1, t2 in (("contacts", dict(GOOD, feedback=["ms1n:NO", "ms1r:NO"]),
                              dict(T2, feedback=["ms1n:NC", "ms1r:NC"])),
                             ("actuator", dict(GOOD), dict(T2, actuator="sv1", power="sv1:V+")),
                             ("switch", dict(GOOD), dict(T2, switch="sw1"))):
            with self.subTest(shared=name):
                double = [r.verdict for r in pair(t1, t2) if r.check == "double use"]
                self.assertEqual(double, [cc.FAIL, cc.FAIL])
        self.assertEqual([r.verdict for r in pair(dict(GOOD), T2) if r.check == "double use"], [cc.OK, cc.OK])

    def test_s6_switch_must_be_a_confirmed_switching_part(self) -> None:
        self.assertEqual(rows(switch="psu")["actuator power"].verdict, cc.FAIL)   # sv1:V+ is wired to sw1, not psu
        r = rows(switch="psu", wires=[])["actuator power"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertTrue(any("switching part" in m for m in r.missing))
        with mock.patch.object(ct, "SWITCH_PARTS", frozenset()):
            self.assertEqual(rows()["actuator power"].verdict, cc.CANNOT)    # the library has none yet

    def test_s6_switch_wiring(self) -> None:
        self.assertEqual(rows(wires=[])["actuator power"].verdict, cc.CANNOT)          # a switch with no wires
        direct = [w for w in WIRES if w["id"] not in ("W2", "W3")] + [{"id": "W9", "from": "psu:V_POS", "to": "sv1:V+"}]
        self.assertEqual(rows(wires=direct)["actuator power"].verdict, cc.FAIL)        # supply not through the switch
        no_supply = [w for w in WIRES if w["id"] != "W2"]
        self.assertEqual(rows(wires=no_supply)["actuator power"].verdict, cc.CANNOT)   # switch fed by nothing

    def test_switch_checks_each_decide_alone(self) -> None:
        # each probe is caught by one switch check only (Ron's mutants 04 to 07 and 26)
        self.assertEqual(rows(actuator="sw1", power="sw1:IN", switch="sw1")["actuator power"].verdict, cc.FAIL)
        loop = [{"id": "W9", "from": "sw1:OUT", "to": "sw1:IN"}]     # only the switch-is-actuator check decides
        self.assertEqual(rows(actuator="sw1", power="sw1:IN", switch="sw1", wires=loop)["actuator power"].verdict,
                         cc.FAIL)
        self.assertEqual(rows(switch="mega", wires=[])["actuator power"].verdict, cc.FAIL)
        self.assertEqual(rows(switch="ir1", wires=[])["actuator power"].verdict, cc.FAIL)
        fed = [{"id": "W2", "from": "psu:V_POS", "to": "sw1:IN"}, {"id": "W8", "from": "sw1:OUT", "to": "sw2:IN"}]
        self.assertEqual(rows(actuator="sw2", power="sw2:IN", wires=fed)["actuator power"].verdict, cc.CANNOT)

    def test_s6_no_driver_is_not_ok(self) -> None:
        r = rows(driver=None)["actuator power"]
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertTrue(any("driver" in m for m in r.missing))

    def test_wiring_good_missing_and_wrong(self) -> None:
        self.assertEqual(rows()["wiring"].verdict, cc.OK)
        self.assertEqual(rows(wires=[])["wiring"].verdict, cc.CANNOT)
        to_psu = [w for w in WIRES if w["id"] != "W4"] + [{"id": "W9", "from": "ms1n:COM", "to": "psu:V_NEG"}]
        self.assertEqual(rows(wires=to_psu)["wiring"].verdict, cc.FAIL)
        to_power = [w for w in WIRES if w["id"] != "W1"] + [{"id": "W9", "from": "mega:OUT", "to": "sv2:V+"}]
        self.assertEqual(rows(wires=to_power)["wiring"].verdict, cc.FAIL)

    def test_wiring_crossed_drivers_fail(self) -> None:
        wires = [{"id": "W1", "from": "mega:OUT", "to": "sv2:SIG"}, {"id": "W2", "from": "mega:D2", "to": "sv1:SIG"},
                 {"id": "W4", "from": "ms1n:COM", "to": "mega:IN"}, {"id": "W5", "from": "ms1r:COM", "to": "mega:IN"},
                 {"id": "W6", "from": "ms2n:COM", "to": "mega:IN"}, {"id": "W7", "from": "ms2r:COM", "to": "mega:IN"}]
        found = [r for r in pair(dict(GOOD), T2, wires) if r.check == "wiring"]
        self.assertEqual([r.verdict for r in found], [cc.FAIL, cc.FAIL])
        self.assertIn("not wired to the signal pin of the actuator", found[0].text)

    # round 5 (Ron XXI): V-wiring-r, S6-r, R2b
    def test_mut39_driver_only_on_the_servo_power_pin_fails(self) -> None:
        wires = [w for w in WIRES if w["id"] != "W1"] + [{"id": "W9", "from": "mega:OUT", "to": "sv1:V+"}]
        self.assertEqual(rows(wires=wires)["wiring"].verdict, cc.FAIL)

    def test_mut40_driver_unwired_is_cannot(self) -> None:
        self.assertEqual(rows(wires=[w for w in WIRES if w["id"] != "W1"])["wiring"].verdict, cc.CANNOT)

    def test_mut42_one_contact_unwired_is_cannot(self) -> None:
        self.assertEqual(rows(wires=[w for w in WIRES if w["id"] != "W5"])["wiring"].verdict, cc.CANNOT)

    def test_driver_net_joining_another_servo_or_a_supply_fails(self) -> None:
        for extra in ({"id": "W9", "from": "mega:OUT", "to": "sv2:SIG"}, {"id": "W9", "from": "mega:OUT", "to": "psu:V_POS"}):
            with self.subTest(extra=extra):
                self.assertEqual(rows(wires=WIRES + [extra])["wiring"].verdict, cc.FAIL)

    def test_contact_on_a_controller_pin_that_is_not_an_input_fails(self) -> None:
        wires = [w for w in WIRES if w["id"] != "W4"] + [{"id": "W9", "from": "ms1n:COM", "to": "mega:VIN"}]
        r = rows(wires=wires)["wiring"]
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("input pin", r.text)

    def test_s6r_switch_pins(self) -> None:
        bypass = WIRES + [{"id": "W9", "from": "psu:V_POS", "to": "sv1:V+"}]
        self.assertEqual(rows(wires=bypass)["actuator power"].verdict, cc.FAIL)
        reversed_ = [w for w in WIRES if w["id"] not in ("W2", "W3")] + [
            {"id": "W8", "from": "psu:V_POS", "to": "sw1:OUT"}, {"id": "W9", "from": "sw1:IN", "to": "sv1:V+"}]
        self.assertEqual(rows(wires=reversed_)["actuator power"].verdict, cc.FAIL)
        enable_fed = [w for w in WIRES if w["id"] != "W2"] + [{"id": "W8", "from": "psu:V_POS", "to": "sw1:EN"}]
        self.assertEqual(rows(wires=enable_fed)["actuator power"].verdict, cc.FAIL)    # control input tied on

    def test_r2b_driver_on_another_turnouts_contact_fails_both(self) -> None:
        found = [r.verdict for r in pair(dict(GOOD, driver="ms2n:NO", driver_type="other"), T2) if r.check == "double use"]
        self.assertEqual(found, [cc.FAIL, cc.FAIL])

    def test_s5_power_up_is_not_checked_and_says_so(self) -> None:
        r = rows()["power-up"]
        self.assertEqual(r.verdict, cc.SKIP)
        self.assertIn("nothing moves at power-up", r.text)

    def test_main_prints_advice_only(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(ct.main(), 0)
        self.assertIn("nothing is sent to hardware", out.getvalue())


# Two turnouts and two blocks: the south straight taken alone, so that a test's own records decide its rows.
# The oval's real map (four turnouts, six blocks) is used in ShortRoundFourTests.
SOUTH = {"T3": frozenset({"B5", "B6"}), "T4": frozenset({"B5", "B6"})}


def oval(shorts=(), t3=None, t4=None, turnouts=True, no_shorts=(), today=None):
    """The south straight taken alone: T3 and T4 join B5 (main) and B6 (bypass), with M-15's shorts."""
    data = {"schema_version": 1, "place": PLACES}
    if turnouts:
        data["turnout"] = [dict({"id": "T3", "blocks": ["B5", "B6"]}, **(t3 or {})),
                           dict({"id": "T4", "blocks": ["B5", "B6"]}, **(t4 or {}))]
    if shorts:
        data["short"] = list(shorts)
    if no_shorts:
        data["no_short"] = list(no_shorts)
    with mock.patch.object(cm, "OVAL_BLOCKS", SOUTH):
        w = cm.parse_wiring(te.system(), PARTS, [("oval.toml", data)], today)
        return w, [f for f in ce.run_erc(w) if f.rule == ce.SHORT_RULE]


M15_B5 = {"blocks": ["B5"], "turnouts": {"T3": "closed", "T4": "closed"}, "source": "M-15"}
M15_B6 = {"blocks": ["B6"], "turnouts": {"T3": "thrown", "T4": "thrown"}, "source": "M-15"}
MIXED = [{"turnouts": {"T3": "closed", "T4": "thrown"}, "source": "test 1"},
         {"turnouts": {"T3": "thrown", "T4": "closed"}, "source": "test 2"}]
# the blocks a fixed M-15 short does not list, tested at the same positions (R269-A2)
OTHER_BLOCKS = [{"turnouts": {"T3": "closed", "T4": "closed"}, "source": "test 5", "blocks": ["B6"]},
                {"turnouts": {"T3": "thrown", "T4": "thrown"}, "source": "test 6", "blocks": ["B5"]}]
ALL_FOUR = MIXED + [{"turnouts": {"T3": "closed", "T4": "closed"}, "source": "test 3"},
                    {"turnouts": {"T3": "thrown", "T4": "thrown"}, "source": "test 4"}]
FIX = "frogs isolated and closure rails bonded, D-567 JQ-7, test record X"
DONE = {"fixed": FIX, "retested": "2026-12-20"}      # a past date on any clock these tests run on


def by(findings):
    return {f.subject.replace(" [placeholder]", ""): f.level for f in findings}


class TurnoutShortRuleTests(unittest.TestCase):
    """The ERC rule for the B5/B6 short with T3/T4 (backlog item 9, M-15, D-323)."""

    def test_m15_shorts_read_error(self) -> None:
        w, found = oval([M15_B5, M15_B6])
        errors = [f for f in found if f.level == ce.ERROR and not f.subject.startswith("turnouts")]
        self.assertEqual(len(errors), 2)
        self.assertEqual(w.shorts[0].turnouts, (("T3", "closed"), ("T4", "closed")))
        self.assertIn("B5 shorts with T3 closed, T4 closed (M-15)", errors[0].text)
        self.assertIn("D-323", errors[0].text)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.ERROR)       # unfixed shorts on the group

    def test_both_fixed_and_mixed_tested_reads_ok(self) -> None:
        _, found = oval([dict(M15_B5, **DONE), dict(M15_B6, **DONE)], no_shorts=MIXED + OTHER_BLOCKS)
        self.assertEqual(set(by(found).values()), {ce.OK})
        self.assertIn("supervised_drive.py keeps its own D-323 guard", found[0].text)

    def test_b1_one_fixed_short_does_not_hide_the_other(self) -> None:
        _, found = oval([dict(M15_B5, **DONE)])
        self.assertEqual(by(found)["M-15 B6"], ce.CANNOT)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)
        self.assertFalse(any(f.level == ce.OK for f in found if f.subject.startswith("turnout")))

    def test_vn1_tests_alone_cannot_clear_m15(self) -> None:
        _, found = oval(no_shorts=ALL_FOUR)
        self.assertEqual(by(found)["M-15 B5"], ce.CANNOT)
        self.assertEqual(by(found)["M-15 B6"], ce.CANNOT)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.OK)

    def test_s1_a_missing_t3_or_t4_is_reported(self) -> None:
        data = {"schema_version": 1, "place": PLACES, "turnout": [{"id": "X1", "blocks": ["Y1", "Y2"]}],
                "no_short": [{"turnouts": {"X1": "closed"}, "source": "a"}, {"turnouts": {"X1": "thrown"}, "source": "b"}]}
        w = cm.parse_wiring(te.system(), PARTS, [("oval.toml", data)])
        found = by(f for f in ce.run_erc(w) if f.rule == ce.SHORT_RULE)
        self.assertEqual((found["M-15 B5"], found["M-15 B6"], found["turnouts X1"]), (ce.CANNOT, ce.CANNOT, ce.OK))

    def test_untested_turnouts_are_cannot(self) -> None:
        _, found = oval()
        self.assertEqual(sorted(by(found).values()), [ce.CANNOT] * 3)
        self.assertIn("T3 closed, T4 thrown", next(f for f in found if f.subject.startswith("turnouts T3, T4")).text)

    def test_turnout_without_blocks_is_cannot(self) -> None:
        _, found = oval(t3={"blocks": []})
        self.assertEqual(by(found)["turnout T3"], ce.CANNOT)

    def test_no_turnouts_recorded_is_cannot(self) -> None:
        _, found = oval(turnouts=False)
        self.assertEqual(by(found), {"M-15 B5": ce.CANNOT, "M-15 B6": ce.CANNOT})
        self.assertIn("M-15", found[0].text)

    def test_s2_blank_text_is_not_a_fact(self) -> None:
        _, found = oval([dict(M15_B5, fixed="   ")])
        self.assertEqual(by(found)["B5 with T3 closed, T4 closed"], ce.ERROR)
        for bad in (dict(M15_B5, source="  "), dict(M15_B5, blocks=[""]), dict(M15_B5, blocks=[" "])):
            with self.subTest(bad=bad), self.assertRaises(cm.ModelError):
                oval([bad])
        with self.assertRaises(cm.ModelError):
            oval(t3={"blocks": [" "]})
        with self.assertRaises(cm.ModelError):
            oval(no_shorts=[{"turnouts": {"T3": "closed"}, "source": " "}])

    def test_m1_short_blocks_must_be_its_turnouts_blocks(self) -> None:
        with self.assertRaises(cm.ModelError):
            oval([dict(M15_B5, blocks=["B99"])])

    def test_bad_shorts_are_refused(self) -> None:
        for bad in ({"turnouts": {"T3": "closed"}, "source": "M-15"},
                    {"blocks": ["B5"], "turnouts": {"T9": "closed"}, "source": "M-15"},
                    {"blocks": ["B5"], "turnouts": {"T3": "half"}, "source": "M-15"},
                    {"blocks": ["B5"], "turnouts": {}, "source": "M-15"},
                    {"blocks": ["B5"], "turnouts": {"T3": "closed"}}):
            with self.subTest(bad=bad), self.assertRaises(cm.ModelError):
                oval([bad])

    def test_short_tested_is_no_longer_a_turnout_key(self) -> None:
        with self.assertRaises(cm.ModelError):
            oval(t3={"short_tested": "tested"})

    # round 2 (Ron XXI)
    def two(self, records, blocks=(["Y1", "Y2"], ["Y1", "Y2"]), **extra):
        data = {"schema_version": 1, "place": PLACES,
                "turnout": [{"id": "X1", "blocks": blocks[0]}, {"id": "X2", "blocks": blocks[1]}], **extra}
        if records:
            data["no_short"] = records
        w = cm.parse_wiring(te.system(), PARTS, [("b.toml", data)])
        return by(f for f in ce.run_erc(w) if f.rule == ce.SHORT_RULE and not f.subject.startswith("M-15"))

    def test_b_subset_one_turnout_records_do_not_cover_a_pair(self) -> None:
        found = self.two([{"turnouts": {"X1": "closed"}, "source": "a"}, {"turnouts": {"X1": "thrown"}, "source": "b"}])
        self.assertEqual(found, {"turnouts X1, X2": ce.CANNOT})
        both = [{"turnouts": {"X1": a, "X2": b}, "source": "t"}
                for a in ("closed", "thrown") for b in ("closed", "thrown")]
        self.assertEqual(self.two(both), {"turnouts X1, X2": ce.OK})

    def test_b_subset_a_fixed_one_turnout_short_does_not_cover_a_pair(self) -> None:
        short = dict(M15_B6, turnouts={"T3": "thrown"}, **DONE)
        _, found = oval([dict(M15_B5, **DONE), dict(M15_B6, **DONE), short], no_shorts=MIXED + OTHER_BLOCKS)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.OK)       # every pair has a record naming both
        _, found = oval([short], no_shorts=MIXED[:1])
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)

    def test_u_group_is_not_ok_while_a_short_is_unfixed(self) -> None:
        _, found = oval([M15_B5, M15_B6], no_shorts=MIXED)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.ERROR)
        _, found = oval([dict(M15_B5, **DONE), M15_B6], no_shorts=MIXED)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.ERROR)

    def test_placeholder_is_marked_in_short_rows(self) -> None:
        _, found = oval([dict(M15_B5, **DONE), dict(M15_B6, **DONE)], no_shorts=MIXED)
        self.assertTrue(all("[placeholder]" in f.subject for f in found))
        known = {"status": "known"}
        _, found = oval([dict(M15_B5, **DONE, **known), dict(M15_B6, **DONE, **known)], t3=known, t4=known,
                        no_shorts=[dict(r, **known) for r in MIXED])
        self.assertFalse(any("[placeholder]" in f.subject for f in found))

    def test_contradicting_records_are_a_finding(self) -> None:
        clash = {"turnouts": {"T3": "closed", "T4": "closed"}, "source": "bench"}
        _, found = oval([dict(M15_B5, **DONE), dict(M15_B6, **DONE)], no_shorts=MIXED + [clash])
        self.assertEqual(by(found)["records for T3 closed, T4 closed"], ce.CANNOT)

    def test_g_blocks_turnouts_named_together_are_one_group(self) -> None:
        single = [{"turnouts": {t: p}, "source": "x"} for t in ("T3", "T4") for p in ("closed", "thrown")]
        _, found = oval([dict(M15_B5, **DONE), dict(M15_B6, **DONE)], t3={"blocks": ["B5"]},
                        t4={"blocks": ["B6"]}, no_shorts=single)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)

    def test_m1r_m15_match_needs_the_block(self) -> None:
        swapped = [dict(M15_B5, blocks=["B6"]), dict(M15_B6, blocks=["B5"])]
        _, found = oval(swapped)
        self.assertEqual((by(found)["M-15 B5"], by(found)["M-15 B6"]), (ce.CANNOT, ce.CANNOT))

    def test_t_maxgroup_is_cannot(self) -> None:
        data = {"schema_version": 1, "place": PLACES, "turnout": [{"id": f"T{i}", "blocks": ["B5"]} for i in range(5, 10)]}
        w = cm.parse_wiring(te.system(), PARTS, [("b.toml", data)])
        found = [f for f in ce.run_erc(w) if f.rule == ce.SHORT_RULE and f.subject.startswith("turnouts")]
        self.assertEqual([f.level for f in found], [ce.CANNOT])
        self.assertIn("more than", found[0].text)

    def test_an_unfixed_short_is_an_erc_error(self) -> None:
        w, _ = oval([M15_B5])
        self.assertTrue(any(f.level == ce.ERROR for f in ce.run_erc(w)))
# round 6 (Ron XXII): NEW-1 to NEW-6, V-1, V-2 and the surviving mutants 39, a08, a09, b07, b09, b10, b12
EXTRA = [{"id": "mega2", "title": "second board", "part": "board", "ref": "U2"}, {"id": "mo", "title": "T2 motor", "part": "chain", "ref": "MO1"},
         {"id": "am", "title": "real Mega", "part": "arduino-mega-2560", "ref": "U5"}]
_WIRE_IDS = iter(range(100, 10000))


def w(*pairs):
    return [{"id": f"W{next(_WIRE_IDS)}", "from": a, "to": b} for a, b in pairs]


def run(turnouts, wires):
    data = {"schema_version": 1, "place": PLACES + EXTRA, "turnout": list(turnouts), "wires": list(wires)}
    return ct.check_turnouts(cm.parse_wiring(te.system(), PARTS, [("bench.toml", data)]))


def row(results, check, turnout="T1"):
    return next(r for r in results if r.check == check and r.subject.split()[1] == turnout)


def without(wires, *ids):
    return [x for x in wires if x["id"] not in ids]


AM = dict(GOOD, driver="am:D9")
AM_WIRES = w(("am:D9", "sv1:SIG"), ("psu:V_POS", "sw1:IN"), ("sw1:OUT", "sv1:V+"), ("am:D12", "sw1:EN"),
             ("ms1n:NO", "am:GND1"), ("ms1r:NO", "am:GND1"), ("ir1:VS", "am:5V"), ("ir1:GND", "am:GND2"),
             ("ir1:OUT", "am:D7"), ("ire1:A", "am:D6"), ("ire1:K", "am:GND3"))
AM_N, AM_R = w(("ms1n:COM", "am:D10"), ("ms1r:COM", "am:D11"))


class RoundSixTests(unittest.TestCase):
    def test_new1_real_mega_each_contact_on_its_own_pin(self) -> None:
        self.assertEqual(row(run([AM], AM_WIRES + [AM_N, AM_R]), "wiring").verdict, cc.OK)
        for name, wires in (("N2 contact on the servo pin", AM_WIRES + [AM_R] + w(("ms1n:COM", "am:D9"))),
                            ("N3 both contacts on one pin", AM_WIRES + [AM_N] + w(("ms1r:COM", "am:D10"))),
                            ("N5 contact net on the 5V supply", AM_WIRES + [AM_N, AM_R] + w(("am:5V", "ms1n:COM")))):
            with self.subTest(name):
                r = row(run([AM], wires), "wiring")
                self.assertEqual(r.verdict, cc.FAIL)
                self.assertIn("own input pin", r.text)

    def test_new2_driver_net_flags_other_outputs_and_supplies(self) -> None:
        for name, wires in (("N24 the Mega's own 5V", AM_WIRES + [AM_N, AM_R] + w(("am:5V", "sv1:SIG"))),
                            ("N9 an unrecorded output", AM_WIRES + [AM_N, AM_R] + w(("am:D13", "sv1:SIG")))):
            with self.subTest(name):
                self.assertEqual(row(run([AM], wires), "wiring").verdict, cc.FAIL)
        for name, extra in (("N8 another board's output", ("mega2:OUT", "sv1:SIG")),
                            ("V-2 another switch's output", ("sw2:OUT", "sv1:SIG"))):
            with self.subTest(name):
                r = row(run([GOOD], WIRES + w(extra)), "wiring")
                self.assertEqual(r.verdict, cc.FAIL)
                self.assertIn("also joins", r.text)

    def test_mut_b07_b09_another_turnouts_motor_on_the_driver_net(self) -> None:
        t2 = {"id": "T2", "driver_type": "other", "driver": "mega2:OUT", "actuator": "mo"}
        r = row(run([GOOD, t2], WIRES + w(("mo:A", "sv1:SIG"))), "wiring")
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("MO1 A", r.text)

    def test_mut39_decided_by_the_signal_pin_check_alone(self) -> None:
        for name, wires in (("V+ with no switch output", without(WIRES, "W1", "W3") + w(("mega:OUT", "sv1:V+"))),
                            ("GND", without(WIRES, "W1") + w(("mega:OUT", "sv1:GND")))):
            with self.subTest(name):
                r = row(run([GOOD], wires), "wiring")
                self.assertEqual(r.verdict, cc.FAIL)
                self.assertIn("not wired to the signal pin", r.text)

    def test_mut_b10_b12_contact_on_another_board_or_a_passive_pin(self) -> None:
        for name, pin in (("b10 another board's input", "mega2:IN"), ("b12 a passive ground pin", "mega:GND")):
            with self.subTest(name):
                r = row(run([GOOD], without(WIRES, "W4", "G1") + w(("ms1n:COM", pin))), "wiring")
                self.assertEqual(r.verdict, cc.FAIL)
                self.assertIn("input pin", r.text)

    def test_mut_a08_a09_switch_fed_by_itself_or_a_passive_pin(self) -> None:
        # an IN looped to OUT is a path round the switch (R268-V2), so a08 FAILs since round 7
        for name, extra, verdict in (("a08 IN looped to OUT", ("sw1:OUT", "sw1:IN"), cc.FAIL),
                                     ("a09 fed from V_NEG", ("psu:V_NEG", "sw1:IN"), cc.CANNOT)):
            with self.subTest(name):
                r = row(run([GOOD], without(WIRES, "W2") + w(extra)), "actuator power")
                self.assertEqual(r.verdict, verdict)

    def test_new5_v2_bypass_by_another_switch_names_it(self) -> None:
        t2_wires = w(("psu:V_POS", "sw2:IN"), ("sw2:OUT", "sv2:V+"), ("sw1:OUT", "sv2:V+"))
        found = run([GOOD, T2], WIRES + t2_wires)
        r1, r2 = row(found, "actuator power"), row(found, "actuator power", "T2")
        self.assertEqual((r1.verdict, r2.verdict), (cc.FAIL, cc.FAIL))
        self.assertIn("Q2 OUT", r1.text)
        self.assertIn("Q1 OUT", r2.text)

    def test_v1_switch_output_on_a_second_servo_or_fed_by_a_switch(self) -> None:
        r = row(run([GOOD], WIRES + w(("sw1:OUT", "sv2:V+"))), "actuator power")
        self.assertEqual(r.verdict, cc.FAIL)
        self.assertIn("also feeds", r.text)
        r = row(run([GOOD], without(WIRES, "W2") + w(("sw2:OUT", "sw1:IN"))), "actuator power")
        self.assertEqual(r.verdict, cc.CANNOT)
        self.assertTrue(any("another switch" in m for m in r.missing), r.missing)

    def test_new4_switch_control_input(self) -> None:
        good = row(run([GOOD], WIRES), "actuator power")
        self.assertEqual(good.verdict, cc.OK)
        self.assertIn("diode or resistor", good.text)
        self.assertEqual(row(run([GOOD], without(WIRES, "W6")), "actuator power").verdict, cc.CANNOT)
        for name, extra in (("E1 tied to the supply", ("psu:V_POS", "sw1:EN")),
                            ("tied to its own IN", ("sw1:IN", "sw1:EN"))):
            with self.subTest(name):
                r = row(run([GOOD], WIRES + w(extra)), "actuator power")
                self.assertEqual(r.verdict, cc.FAIL)
                self.assertIn("control input", r.text)



# review round 3 of #269 (Ron XXII): NB-noshort-blocks, T-m15-noshort, T-placeholder, V-T-unfixed-subset, MINORs
def layout(turnouts, shorts=(), no_shorts=()):
    data = {"schema_version": 1, "place": PLACES, "turnout": list(turnouts)}
    if shorts:
        data["short"] = list(shorts)
    if no_shorts:
        data["no_short"] = list(no_shorts)
    w = cm.parse_wiring(te.system(), PARTS, [("layout.toml", data)])
    return [f for f in ce.run_erc(w) if f.rule == ce.SHORT_RULE]


KNOWN = {"status": "known"}
PAIR = [{"id": "X1", "blocks": ["Y1", "Y2"], "status": "known"}, {"id": "X2", "blocks": ["Y1", "Y2"], "status": "known"}]


def pair_tests(blocks):
    return [{"turnouts": {"X1": a, "X2": b}, "source": "bench", "status": "known", "blocks": list(blocks)}
            for a, b in itertools.product(cm.TURNOUT_POSITIONS, repeat=2)]


class ShortRoundThreeTests(unittest.TestCase):
    def test_nb_noshort_blocks_covers_only_the_blocks_it_names(self) -> None:
        _, found = oval(no_shorts=[dict(r, blocks=["B5"]) for r in ALL_FOUR])                     # N8
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)
        group = [f for f in found if f.subject.startswith("turnouts")][0]
        self.assertIn("lists every block", group.text)
        self.assertEqual(by(layout(PAIR, no_shorts=pair_tests(["Y1"])))["turnouts X1, X2"], ce.CANNOT)   # N8b, J6
        self.assertEqual(by(layout(PAIR, no_shorts=pair_tests(["Y1", "Y2"])))["turnouts X1, X2"], ce.OK)
        fixed = [dict(M15_B5, **DONE, **KNOWN), dict(M15_B6, **DONE, **KNOWN)]
        limited = [dict(r, **KNOWN) for r in OTHER_BLOCKS + [dict(r, blocks=["B5"]) for r in MIXED]]            # J4
        _, found = oval(fixed, t3=KNOWN, t4=KNOWN, no_shorts=limited)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)
        _, found = oval(fixed, t3=KNOWN, t4=KNOWN, no_shorts=[dict(r, **KNOWN) for r in MIXED + OTHER_BLOCKS])
        self.assertEqual(set(by(found).values()), {ce.OK})

    def test_t_m15_noshort_a_bench_test_does_not_match_m15(self) -> None:
        tests = MIXED + [dict(M15_B5, source="bench B5"), dict(M15_B6, source="bench B6")]
        _, found = oval(no_shorts=tests)
        self.assertEqual((by(found)["M-15 B5"], by(found)["M-15 B6"]), (ce.CANNOT, ce.CANNOT))

    def test_t_placeholder_each_branch_marks_the_rows(self) -> None:
        fixed = [dict(M15_B5, **DONE, **KNOWN), dict(M15_B6, **DONE, **KNOWN)]
        known_tests = [dict(r, **KNOWN) for r in MIXED]
        _, found = oval(fixed, no_shorts=known_tests)                     # c07 and P6: turnouts placeholder only
        self.assertTrue(all(f.subject.endswith("[placeholder]") for f in found), found)
        _, found = oval(fixed, t3=KNOWN, t4=KNOWN, no_shorts=known_tests[:1] + MIXED[1:])    # c08: one record
        group = [f for f in found if f.subject.startswith("turnouts")][0]
        self.assertEqual(group.subject, "turnouts T3, T4 [placeholder]")
        _, found = oval(fixed, t3=KNOWN, t4=KNOWN, no_shorts=known_tests)
        self.assertFalse(any("[placeholder]" in f.subject for f in found), found)
        clash = known_tests + [{"turnouts": {"T3": "closed", "T4": "closed"}, "source": "retest"}]
        _, found = oval(fixed, t3=KNOWN, t4=KNOWN, no_shorts=clash)
        self.assertIn("records for T3 closed, T4 closed [placeholder]", [f.subject for f in found])
        self.assertEqual(by(found)["records for T3 closed, T4 closed"], ce.CANNOT)
        with self.assertRaises(cm.ModelError):                            # c30
            oval(no_shorts=[dict(MIXED[0], status="maybe")])

    def test_v_t_unfixed_subset_short_on_part_of_a_group_is_error(self) -> None:
        one = {"blocks": ["B5"], "turnouts": {"T3": "closed"}, "source": "bench"}
        _, found = oval([dict(M15_B5, **DONE), dict(M15_B6, **DONE), one], no_shorts=MIXED)    # U5
        self.assertEqual(by(found)["turnouts T3, T4"], ce.ERROR)

    def test_g_blockless_and_unfixed_blockless(self) -> None:
        turnouts = [{"id": "X1", "blocks": ["Y1", "Y2"]}, {"id": "X8"}]
        singles = [{"turnouts": {"X1": "closed"}, "source": "a"}, {"turnouts": {"X1": "thrown"}, "source": "b"}]
        found = by(layout(turnouts, no_shorts=singles + [{"turnouts": {"X1": "closed", "X8": "closed"}, "source": "c"}]))
        self.assertEqual(found["turnouts X1, X8"], ce.CANNOT)                                  # G-blockless N2
        self.assertNotIn("turnouts X1", found)
        short = {"blocks": ["Y1"], "turnouts": {"X1": "closed", "X8": "thrown"}, "source": "d"}
        found = by(layout(turnouts, shorts=[short], no_shorts=singles))                        # c20
        self.assertEqual(found["turnouts X1, X8"], ce.ERROR)
        self.assertEqual(found["turnout X8"], ce.CANNOT)

    def test_misc_survivors(self) -> None:
        found = layout([{"id": "T8"}])                                                        # mutant 11
        self.assertIn("turnout T8 [placeholder]", [f.subject for f in found])
        for bad in ({"no_short": dict(MIXED[0], **DONE)}, {"short": dict(M15_B5, fxed=FIX)}):   # 32, 33
            with self.subTest(bad=bad), self.assertRaises(cm.ModelError):
                if "no_short" in bad:
                    oval(no_shorts=[bad["no_short"]])
                else:
                    oval([bad["short"]])
        four = [{"id": f"X{i}", "blocks": ["Y1", "Y2"]} for i in (1, 2, 5, 6)]                     # mutant 24: exactly 4
        tests = [{"turnouts": dict(zip(["X1", "X2", "X5", "X6"], combo)), "source": "bench"}
                 for combo in itertools.product(cm.TURNOUT_POSITIONS, repeat=4)]
        self.assertEqual(by(layout(four, no_shorts=tests))["turnouts X1, X2, X5, X6"], ce.OK)
        fixed = [dict(M15_B5, **DONE), dict(M15_B6, **DONE)]                             # D323-text
        group = [f for f in oval(fixed, no_shorts=MIXED + OTHER_BLOCKS)[1] if f.subject.startswith("turnouts")][0]
        self.assertIn("D-323 guard", group.text)

# review round 4 of #269 (Ron XXIII): R269-A1 to A9
README_BLOCKS = {t: sorted(blocks) for t, blocks in cm.OVAL_BLOCKS.items()}
FIXED = [dict(M15_B5, **DONE, **KNOWN), dict(M15_B6, **DONE, **KNOWN)]
TESTED = [dict(r, **KNOWN) for r in MIXED + OTHER_BLOCKS]


def spots(*idents, **changes):
    """A [[no_short]] on every combination of these turnouts' positions."""
    return [dict({"turnouts": dict(zip(idents, combo)), "source": "bench", "status": "known"}, **changes)
            for combo in itertools.product(cm.TURNOUT_POSITIONS, repeat=len(idents))]


def turnouts(**blocks):
    return [{"id": t, "blocks": b, "status": "known"} for t, b in blocks.items()]


def text_of(found, subject):
    return next(f.text for f in found if f.subject == subject)


class ShortRoundFourTests(unittest.TestCase):
    def test_a1_a_group_with_a_turnout_of_unknown_blocks_is_not_ok(self) -> None:
        _, found = oval(FIXED, t3=KNOWN, t4=dict(KNOWN, blocks=[]), no_shorts=TESTED)                    # H1
        self.assertEqual((by(found)["turnouts T3, T4"], by(found)["turnout T4"]), (ce.CANNOT, ce.CANNOT))
        self.assertIn("The blocks of T4 are not fully recorded", text_of(found, "turnouts T3, T4"))
        full = turnouts(X1=["Y1", "Y2"], X2=["Y1", "Y2"], X3=["Y1", "Y2"])
        self.assertEqual(by(layout(full, no_shorts=spots("X1", "X2", "X3")))["turnouts X1, X2, X3"], ce.OK)
        for i in range(3):                                                                            # H2, H3
            some = [dict(t, blocks=[]) if n == i else t for n, t in enumerate(full)]
            for order in (some, some[::-1]):
                for records in (spots("X1", "X2", "X3"), spots("X1", "X2", "X3", blocks=["Y1", "Y2"])):
                    with self.subTest(blockless=f"X{i + 1}", records=records[0]):
                        found = layout(order, no_shorts=records)
                        self.assertEqual(by(found)["turnouts X1, X2, X3"], ce.CANNOT)
                        self.assertIn(f"The blocks of X{i + 1} are", text_of(found, "turnouts X1, X2, X3"))

    def test_a2_a_fixed_short_covers_only_the_blocks_it_lists(self) -> None:
        _, found = oval(FIXED, t3=KNOWN, t4=KNOWN, no_shorts=TESTED[:2])                                 # N9
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)
        text = text_of(found, "turnouts T3, T4")
        self.assertIn("T3 closed, T4 closed (only B5 fixed)", text)
        self.assertIn("T3 thrown, T4 thrown (only B6 fixed)", text)
        self.assertNotIn("T3 closed, T4 thrown", text)
        on_b5 = [dict(r, blocks=["B5"], **DONE) for r in spots("T3", "T4")]                           # H19
        _, found = oval(on_b5 + FIXED[1:], t3=KNOWN, t4=KNOWN)
        self.assertEqual(by(found)["turnouts T3, T4"], ce.CANNOT)
        both = [dict(r, blocks=["B6", "B5"], **DONE) for r in spots("T3", "T4")]
        _, found = oval(both, t3=KNOWN, t4=KNOWN)
        self.assertEqual(set(by(found).values()), {ce.OK})

    def test_a2_the_other_blocks_are_tested_with_a_no_short(self) -> None:
        for shorts, tests in ((FIXED, TESTED), (FIXED[::-1], TESTED[::-1])):                             # H20
            _, found = oval(shorts, t3=KNOWN, t4=KNOWN, no_shorts=tests)
            self.assertEqual(set(by(found).values()), {ce.OK}, found)
        _, found = oval(FIXED, t3=KNOWN, t4=KNOWN, no_shorts=TESTED + [dict(OTHER_BLOCKS[0], blocks=["B5", "B6"])])
        self.assertEqual(by(found)["records for T3 closed, T4 closed"], ce.CANNOT)       # both record B5: a clash
        pair = turnouts(X1=["Y1", "Y2"], X2=["Y2", "Y3"])
        spot = {"turnouts": {"X1": "closed", "X2": "closed"}, "source": "bench"}
        short = dict(spot, blocks=["Y1"], **DONE)
        rest = spots("X1", "X2")[1:]
        for blocks, level in (([["Y2"]], ce.CANNOT), ([["Y3"]], ce.CANNOT), ([["Y3", "Y2"]], ce.OK),
                              ([["Y2"], ["Y3"]], ce.CANNOT)):      # one test must list all the rest (NB-noshort-blocks)
            with self.subTest(blocks=blocks):
                found = by(layout(pair, shorts=[short], no_shorts=rest + [dict(spot, blocks=b) for b in blocks]))
                self.assertEqual(found["turnouts X1, X2"], level)

    def test_a3_the_map_matches_the_layout_readme(self) -> None:
        text = (cm.ls.REPO / "kitt" / "layouts" / "oval-4x8" / "README.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (B\d) \| `BLOCK_\w+` \| \d \| (.*) \|$", text, re.M)
        self.assertEqual(len(rows), 6)
        self.assertEqual({t: {b for b, track in rows if t in track} for t in cm.OVAL_BLOCKS}, cm.OVAL_BLOCKS)

    def test_a3_the_real_oval_needs_all_four_turnouts_and_all_their_blocks(self) -> None:
        tests = spots("T1", "T2", "T3", "T4")
        found = layout(turnouts(**README_BLOCKS), FIXED, tests)
        self.assertEqual(set(by(found).values()), {ce.OK}, found)
        found = by(layout(turnouts(**README_BLOCKS), FIXED, TESTED))                                     # X6
        self.assertEqual(found["turnouts T1, T2, T3, T4"], ce.CANNOT)
        for ident, blocks in README_BLOCKS.items():
            for block in blocks:
                some = dict(README_BLOCKS, **{ident: [b for b in blocks if b != block]})
                with self.subTest(ident=ident, block=block):
                    found = layout(turnouts(**some), FIXED, tests)
                    self.assertEqual(by(found)[f"turnout {ident}"], ce.CANNOT)
                    self.assertIn(f"leaves out {block}", text_of(found, f"turnout {ident}"))
                    self.assertEqual(by(found)["turnouts T1, T2, T3, T4"], ce.CANNOT)

    def test_a3_an_oval_turnout_that_is_not_recorded_is_named(self) -> None:
        for names in (("T3", "T4"), ("T1", "T3", "T4"), ("T2", "T3", "T4")):
            with self.subTest(names=names):
                found = layout(turnouts(**{t: README_BLOCKS[t] for t in names}), FIXED, spots(*names))
                row = "turnouts " + ", ".join(names)
                self.assertEqual(by(found)[row], ce.CANNOT)
                absent = ", ".join(t for t in README_BLOCKS if t not in names)
                self.assertIn(f"also puts {absent} on these blocks", text_of(found, row))
        found = layout(turnouts(X1=["B3", "Y1"]), no_shorts=spots("X1"))
        self.assertIn("also puts T1, T2 on these blocks", text_of(found, "turnouts X1"))

    def test_a3_one_block_only_is_not_a_turnouts_blocks(self) -> None:
        for blocks in (["Y1"], ["Y1", "Y1"]):
            found = layout(turnouts(X1=blocks), no_shorts=spots("X1"))
            self.assertEqual(by(found)["turnouts X1"], ce.CANNOT)
            self.assertIn("names one block only", text_of(found, "turnout X1"))
        found = layout(turnouts(T1=["B3"], T2=["B3"], T3=["B2", "B5", "B6"], T4=["B1", "B5", "B6"]), FIXED,    # X2
                       TESTED + spots("T1", "T2", blocks=["B3"]))
        self.assertEqual((by(found)["turnout T1"], by(found)["turnout T2"]), (ce.CANNOT, ce.CANNOT))
        self.assertNotIn(ce.OK, [f.level for f in found if f.subject.startswith("turnout")])

    def test_a4_text_that_says_not_fixed_is_refused(self) -> None:
        for text in ("no", "No.", "not fixed yet", "Not yet", "none", "false", "TBD", "todo", "to do", "to be fixed",
                     "pending", "unknown", "n/a", "N/A", "(no)", "-", "?", "0", "unfixed", "planned for January",
                     "will isolate the frogs", "isn\u2019t fixed", "hasn't been fixed", "frogs ordered, not fixed yet",
                     "frogs isolated, to be tested", "half-fixed", "open", "gaps cut, bonding pending"):
            for dated in (text, text + " 2027-01-05", "2027-01-05 " + text):         # a date does not excuse the words
                with self.subTest(text=dated):
                    with self.assertRaisesRegex(cm.ModelError, "does not name a fix"):
                        oval([dict(M15_B5, fixed=dated, retested="2026-12-20")])
                    self.assertEqual(by(oval([dict(M15_B5, fixed=dated)])[1])["B5 with T3 closed, T4 closed"], ce.ERROR)
        for text in (FIX, "Gaps cut at both frogs 2027-01-05, does not short any more, record 12",
                     "notched the closure rail, bench record 3", "tomorrow's gap kit fitted, record 9"):
            with self.subTest(text=text):
                self.assertEqual(by(oval([dict(M15_B5, fixed=text, retested="2026-12-20")])[1])["B5 with T3 closed, T4 closed"], ce.OK)

    def test_w269_1_a_short_is_fixed_only_with_a_retest_date(self) -> None:
        b5, group, today = "B5 with T3 closed, T4 closed", "turnouts T3, T4", datetime.date(2027, 1, 10)
        marked, rest, tests = b5 + " [placeholder]", [dict(M15_B6, **DONE)], MIXED + OTHER_BLOCKS
        _, found = oval([dict(M15_B5, fixed=FIX, retested="2027-01-05")] + rest, no_shorts=tests, today=today)
        self.assertEqual((by(found)[b5], by(found)[group]), (ce.OK, ce.OK))
        self.assertIn("retested 2027-01-05", text_of(found, marked))
        # what was done, honestly written, and no retest: the file loads and the short stays an ERROR
        for text in (FIX, "gaps cut, retest to do", "gaps cut 2027-01-05, not retested", "yes",
                     "still shorts 2027-01-05", "gaps cut and retested 2027-01-05"):
            for extra in ({}, {"retested": ""}, {"retested": "  "}):
                with self.subTest(text=text, extra=extra):
                    _, found = oval([dict(M15_B5, fixed=text, **extra)] + rest, no_shorts=tests, today=today)
                    self.assertEqual((by(found)[b5], by(found)[group]), (ce.ERROR, ce.ERROR))
                    self.assertIn("no retested date", text_of(found, marked))
        _, found = oval([dict(M15_B5, retested="2027-01-05")] + rest, no_shorts=tests, today=today)
        self.assertEqual((by(found)[b5], by(found)[group]), (ce.ERROR, ce.ERROR))
        self.assertIn("no fixed text", text_of(found, marked))

    def test_w269_2_a_retest_date_is_one_real_past_date(self) -> None:
        today = datetime.date(2027, 1, 10)
        for text in ("2027-01-10", " 2027-01-09 ", "2024-02-29"):
            with self.subTest(text=text):
                w, _ = oval([dict(M15_B5, fixed=FIX, retested=text)], today=today)
                self.assertEqual((w.shorts[0].is_fixed, w.shorts[0].retested), (True, text.strip()))
        for text in ("2027-01-11", "2028-01-01", "9999-12-31"):
            with self.subTest(text=text), self.assertRaisesRegex(cm.ModelError, "retested .* is in the future"):
                oval([dict(M15_B5, fixed=FIX, retested=text)], today=today)
        for text in ("yes", "no", "TBD", "2027-13-45", "2025-02-29", "0000-01-01", "2027-1-5", "05/01/2027", "20270105",
                     "2027-W01-2", "2027-01-05T14:30Z", "2027-01-05 bench", "2027-01-05 2027-01-06", "12027-01-05"):
            with self.subTest(text=text), self.assertRaisesRegex(cm.ModelError, "must be one real date"):
                oval([dict(M15_B5, fixed=FIX, retested=text)], today=today)
        for value in (True, 20270105, ["2027-01-05"], datetime.date(2027, 1, 5)):     # a date without quotes too
            with self.subTest(value=value), self.assertRaisesRegex(cm.ModelError, "retested"):
                oval([dict(M15_B5, fixed=FIX, retested=value)], today=today)
        with self.assertRaisesRegex(cm.ModelError, "unknown key.*retested"):
            oval(no_shorts=[dict(MIXED[0], retested="2027-01-05")], today=today)

    def test_w269_today_is_the_utc_date_when_not_given(self) -> None:
        now = datetime.datetime.now(datetime.timezone.utc).date()
        oval([dict(M15_B5, fixed=FIX, retested=now.isoformat())])
        with self.assertRaisesRegex(cm.ModelError, "in the future"):
            oval([dict(M15_B5, fixed=FIX, retested=(now + datetime.timedelta(days=2)).isoformat())])

    def test_w269_the_editors_writer_keeps_a_short_record(self) -> None:
        data = {"schema_version": 1, "turnout": [{"id": "T3", "blocks": ["B2", "B5", "B6"]},
                                                 {"id": "T4", "blocks": ["B1", "B5", "B6"]}],
                "short": [dict(M15_B5, **DONE), dict(M15_B6, fixed="gaps cut, retest to do")], "no_short": MIXED}
        self.assertEqual(tomllib.loads(ctoml.dumps(data)), data)

    def test_v269_2_what_the_oval_needs_to_read_ok(self) -> None:
        # docs/cirkitt-designer.md 4.6: four turnouts, the two fixed M-15 shorts, 16 tests that name all four
        four = turnouts(T1=["B1", "B3", "B4"], T2=["B2", "B3", "B4"], T3=["B2", "B5", "B6"], T4=["B1", "B5", "B6"])
        shorts = [M15_B5, M15_B6]
        fixed = [dict(s, **DONE) for s in shorts]
        tests = spots("T1", "T2", "T3", "T4")
        self.assertEqual(by(layout(four, fixed, tests)),
                         {"B5 with T3 closed, T4 closed": ce.OK, "B6 with T3 thrown, T4 thrown": ce.OK,
                          "turnouts T1, T2, T3, T4": ce.OK})
        group = "turnouts T1, T2, T3, T4"
        for i in range(16):
            self.assertEqual(by(layout(four, fixed, tests[:i] + tests[i + 1:]))[group], ce.CANNOT, tests[i])
        self.assertEqual(by(layout(four, fixed[:1] + shorts[1:], tests))[group], ce.ERROR)
        # a fixed short on T3 and T4 alone covers nothing here, so a test may not leave its block out
        less = [dict(r, blocks=["B1", "B2", "B3", "B4", "B6"]) if r["turnouts"]["T3"] == r["turnouts"]["T4"] == "closed"
                else r for r in tests]
        self.assertEqual(by(layout(four, fixed, less))[group], ce.CANNOT)

    def test_v269_4_a_fixed_short_on_part_of_a_group_covers_nothing(self) -> None:
        both = turnouts(X1=["Y1", "Y2"], X2=["Y1", "Y2"])
        short = {"blocks": ["Y1", "Y2"], "turnouts": {"X1": "closed"}, "source": "s", "status": "known", **DONE}
        tests = [r for r in spots("X1", "X2") if r["turnouts"]["X1"] == "thrown"]
        found = layout(both, [short], tests)
        self.assertEqual(by(found)["turnouts X1, X2"], ce.CANNOT)
        self.assertIn("X1 closed, X2 closed; X1 closed, X2 thrown", text_of(found, "turnouts X1, X2"))

    def test_a4_a_no_short_whose_source_says_untested_is_refused(self) -> None:
        for text in ("none", "no", "TBD", "not tested", "to be tested", "untested", "pending", "unknown", "-", "n/a"):
            with self.subTest(text=text), self.assertRaisesRegex(cm.ModelError, "does not name a test"):
                oval(no_shorts=[dict(MIXED[0], source=text)])
        for text in ("no short found, meter record 4", "not shorted, bench 3", "open circuit, record 5",
                     "none found, record 6"):
            with self.subTest(text=text):
                self.assertEqual(oval(no_shorts=[dict(MIXED[0], source=text)])[0].no_shorts[0].source, text)
        oval([dict(M15_B5, source="unknown")])          # a short whose source is not known is still recorded

    def test_a5_the_blocks_needed_are_those_of_every_turnout_in_the_group(self) -> None:
        for wide in ("X1", "X2"):                                                                       # X1
            blocks = {"X1": ["Y1", "Y2"], "X2": ["Y1", "Y2"], wide: ["Y1", "Y2", "Y3"]}
            with self.subTest(wide=wide):
                found = layout(turnouts(**blocks), no_shorts=spots("X1", "X2", blocks=["Y1", "Y2"]))
                self.assertEqual(by(found), {"M-15 B5": ce.CANNOT, "M-15 B6": ce.CANNOT, "turnouts X1, X2": ce.CANNOT})
                found = layout(turnouts(**blocks), no_shorts=spots("X1", "X2", blocks=["Y1", "Y2", "Y3"]))
                self.assertEqual(by(found)["turnouts X1, X2"], ce.OK)

    def test_a6_a_record_that_names_only_a_blockless_turnout_joins_the_turnouts_on_its_block(self) -> None:
        both = turnouts(X1=["Y1", "Y2"], X8=[])
        short = {"blocks": ["Y1"], "turnouts": {"X8": "closed"}, "source": "bench"}
        for order in (both, both[::-1]):
            found = by(layout(order, [short], spots("X1")))                                              # H4
            self.assertEqual(found["turnouts X1, X8"], ce.ERROR)
            self.assertNotIn("turnouts X1", found)
            found = by(layout(order, [dict(short, **DONE)], spots("X1")))
            self.assertEqual(found["turnouts X1, X8"], ce.CANNOT)
            found = by(layout(order, no_shorts=spots("X1") + [short]))
            self.assertEqual(found["turnouts X1, X8"], ce.CANNOT)

    def test_a7_two_spellings_of_one_block_are_refused(self) -> None:
        for bad in (turnouts(X1=["Y1", "Y2"], X2=["y1", "Y3"]), turnouts(X1=["Y1", "Y2"], X2=["Y 1", "Y3"]),
                    turnouts(X1=["b1", "Y2"])):                                                          # H7b
            with self.subTest(bad=bad), self.assertRaisesRegex(cm.ModelError, "only by case or spaces"):
                layout(bad)
        with self.assertRaisesRegex(cm.ModelError, "only by case or spaces"):
            layout(turnouts(X1=["Y1", "Y2"], X8=[]),
                   [{"blocks": ["y1"], "turnouts": {"X8": "closed"}, "source": "bench"}])

    def test_a8_an_unknown_table_is_refused_and_not_dropped(self) -> None:
        for name in ("shorts", "Short", "no_shorts", "turnouts", "wire", "places"):                      # J1
            data = {"schema_version": 1, "place": PLACES, name: [dict(M15_B5)]}
            with self.subTest(name=name), self.assertRaisesRegex(cm.ModelError, rf"unknown table.* {name};"):
                cm.parse_wiring(te.system(), PARTS, [("layout.toml", data)])

    def test_a8_a_short_written_in_the_system_file_is_refused(self) -> None:
        real = cm.ls.DEFAULT_SYSTEM
        with tempfile.TemporaryDirectory() as folder:
            copy = pathlib.Path(folder) / real.name
            for name in cm.included_files(real):
                shutil.copy(name, folder)
            text = real.read_text(encoding="utf-8")
            copy.write_text(text, encoding="utf-8")
            self.assertEqual(cm.load_wiring(copy).shorts, ())
            copy.write_text(text + '\n[[short]]\nblocks = ["B5"]\nsource = "M-15"\n', encoding="utf-8")
            with self.assertRaisesRegex(cm.ModelError, "unknown table.* short;"):
                cm.load_wiring(copy)

    def test_a9_each_placeholder_mark_decides_alone(self) -> None:
        short = "B5 with T3 closed, T4 closed"
        clash = "records for T3 closed, T4 closed"
        retest = dict(OTHER_BLOCKS[0], blocks=["B5"], **KNOWN)
        for name, shorts, t3, subject in (
                ("X3 the short's own status", [dict(FIXED[0], status="placeholder"), FIXED[1]], KNOWN, short),
                ("X4 the short's status on the clash row", [dict(FIXED[0], status="placeholder"), FIXED[1]], KNOWN,
                 clash),
                ("X5 a turnout's status on the clash row", FIXED, {}, clash)):
            with self.subTest(name):
                _, found = oval(shorts, t3=t3, t4=KNOWN, no_shorts=TESTED + [retest])
                self.assertIn(subject + " [placeholder]", [f.subject for f in found])
        _, found = oval(FIXED, t3=KNOWN, t4=KNOWN, no_shorts=TESTED + [retest])
        self.assertIn(clash, [f.subject for f in found])


if __name__ == "__main__":
    unittest.main()
