"""Tests for the turnout driver abstraction in Cirkitt's wiring model (cirkitt_model.parse_turnout) and
its checks (cirkitt_turnout.py). Text only, no hardware."""

import contextlib
import io
import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_model as cm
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


if __name__ == "__main__":
    unittest.main()
