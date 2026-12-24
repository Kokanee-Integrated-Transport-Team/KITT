"""Tests for the nets a turnout's checks look at (cirkitt_turnout.py), review round 7 of #268: R268-A1 to A7, V1 and
V2. The parts are the library's own (Mega, PCA9685, Maestro, supply), as the round 6 false OKs needed their real pin
types. Only the switching part is a test part: the library has no confirmed one (D-527). Text only, no hardware."""

import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_turnout as ct
from tests.unit import test_cirkitt_erc as te

PARTS = cm.load_parts()
PARTS["switch"] = te.part("switch", [("IN", "power_in"), ("OUT", "power_out"), ("EN", "input"), ("GND", "passive")])
PARTS["dual"] = te.part("dual", [(f"{n}{i}", t) for i in (1, 2) for n, t in
                                 (("IN", "power_in"), ("OUT", "power_out"), ("EN", "input"))])
PARTS["board"] = te.PARTS["board"]                       # another controller, with no confirmed pin list
PARTS["booster"] = te.PARTS["booster"]                   # a DCC output
PARTS["motor"] = te.part("motor", [("A", "passive"), ("B", "passive"), ("GND", "passive")])
PARTS["terminal"] = te.part("terminal", [("1", "passive"), ("2", "passive")], bridges=[("1", "2")])
PARTS["plug"] = te.part("plug", [("1", "passive"), ("2", "passive")])       # its two sides are not joined
PARTS["gnd-bus"] = te.part("gnd-bus", [("GND_1", "passive"), ("GND_2", "passive")], bridges=[("GND_1", "GND_2")])

PARTS["bar-5v"] = te.part("bar-5v", [("5V_A", "passive"), ("5V_B", "passive")], bridges=[("5V_A", "5V_B")])
PARTS["bar-neg"] = te.part("bar-neg", [("NEG1", "passive"), ("NEG2", "passive")], bridges=[("NEG1", "NEG2")])

PLACES = [{"id": i, "title": i, "part": p, "ref": r} for i, p, r in (
    ("am", "arduino-mega-2560", "U5"), ("psu", "psu-dc", "PS9"), ("pca", "adafruit-pca9685-815", "U6"),
    ("mae", "pololu-mini-maestro-12", "U7"), ("csb", "ex-csb1", "U8"), ("other", "board", "U2"),
    ("sv1", "servo-hobby", "M1"), ("sv2", "servo-hobby", "M2"), ("sw1", "switch", "Q1"), ("sw2", "switch", "Q2"),
    ("sw3", "switch", "Q3"), ("dual", "dual", "Q4"), ("ms1n", "microswitch-spdt", "S1"),
    ("ms1r", "microswitch-spdt", "S2"), ("ms2n", "microswitch-spdt", "S3"), ("ms2r", "microswitch-spdt", "S4"),
    ("ir1", "ir-foul-sensor", "IR1"), ("ire1", "ir-foul-emitter", "IR2"), ("ir2", "ir-foul-sensor", "IR3"),
    ("ire2", "ir-foul-emitter", "IR4"), ("mot", "motor", "MO1"), ("t", "terminal", "J1"), ("pg", "plug", "J2"),
    ("bus", "gnd-bus", "J3"), ("r1", "resistor", "R1"), ("d1", "diode-1n4148", "D1"), ("bst", "booster", "B1"),
    ("b5", "bar-5v", "J4"), ("bn", "bar-neg", "J5"))]

T1 = {"id": "T1", "driver_type": "servo", "driver": "am:D9", "actuator": "sv1", "power": "sv1:V+",
      "power_switched": True, "switch": "sw1", "spring": "peco_over_centre", "feedback": ["ms1n:COM", "ms1r:COM"],
      "feedback_type": "microswitch", "feedback_side": "tie_bar", "foul_sensors": ["ir1", "ire1"]}
T2 = dict(T1, id="T2", driver="am:D22", actuator="sv2", power="sv2:V+", switch="sw2",
          feedback=["ms2n:COM", "ms2r:COM"], foul_sensors=["ir2", "ire2"])

# A complete T1. The servo rail of the PCA9685 is live (its terminal block is fed) but, as drawn, no supply pin is on
# the rail's own net: the part file does not bridge the reverse-polarity MOSFET.
BASE = {"drive": ("am:D9", "sv1:SIG"), "n": ("ms1n:COM", "am:D10"), "r": ("ms1r:COM", "am:D11"),
        "n_leg": ("ms1n:NO", "am:GND2"), "r_leg": ("ms1r:NO", "am:GND3"), "in": ("psu:V_POS", "sw1:IN"),
        "out": ("sw1:OUT", "sv1:V+"), "en": ("am:D12", "sw1:EN"), "neg": ("psu:V_NEG", "am:GND1"),
        "rail": ("psu:V_POS", "pca:TB_V_POS"), "ir_vs": ("ir1:VS", "am:5V"), "ir_gnd": ("ir1:GND", "am:GND4"),
        "ir_out": ("ir1:OUT", "am:D7"), "ire_a": ("ire1:A", "am:D6"), "ire_k": ("ire1:K", "am:GND5")}
SECOND = [("am:D22", "sv2:SIG"), ("ms2n:COM", "am:D23"), ("ms2r:COM", "am:D24"), ("ms2n:NO", "am:GND2"),
          ("ms2r:NO", "am:GND2"), ("psu:V_POS", "sw2:IN"), ("sw2:OUT", "sv2:V+"), ("ir2:VS", "am:5V"),
          ("ir2:GND", "am:GND4"), ("ire2:A", "am:D26"), ("ire2:K", "am:GND5")]
T2_OWN = [("am:D27", "sw2:EN"), ("ir2:OUT", "am:D25")]
MAESTRO = dict(driver="mae:CH0_SIG", drop=("drive", "n", "r", "ir_out"),
               add=[("mae:CH0_SIG", "sv1:SIG"), ("ms1r:COM", "mae:CH2_SIG"), ("ir1:OUT", "mae:CH3_SIG"),
                    ("mae:GND", "am:GND1")])
MOTOR = dict(driver_type="stall_motor", driver=["am:D9", "am:D8"], actuator="mot", power=None, switch=None,
             drop=("drive",))
RETURNS = ("psu:V_NEG", "csb:PWR_IN_NEG", "csb:OLED_GND", "mae:VSRV_NEG", "pca:CH3_GND")
RAILS = ("pca:CH0_V", "pca:V_POS_L", "mae:CH0_VSRV", "mae:JP_VSRV", "mae:5V_OUT_2", "am:5V_2", "am:IOREF")
OTHERS = ("am:3V3", "am:VIN", "csb:PWR_IN_POS", "bst:T1", "other:VIN", "other:OUT", "sw3:OUT", "sw3:IN")


def setUpModule():
    global _PATCH
    _PATCH = mock.patch.object(ct, "SWITCH_PARTS", frozenset({"switch", "dual"}))
    _PATCH.start()


def tearDownModule():
    _PATCH.stop()


def check(name, drop=(), add=(), turnouts=None, nets=None, turnout="T1", **changes):
    """One row for T1 (or ``turnout``): BASE without ``drop``, with ``add``; ``nets`` names the wires of a pin."""
    wires = [{"id": f"W{i}", "from": a, "to": b} for i, (a, b) in
             enumerate([pair for key, pair in BASE.items() if key not in drop] + list(add))]
    for wire in wires:
        for pin, net in (nets or {}).items():
            if pin in (wire["from"], wire["to"]):
                wire["net"] = net
    raw = {k: v for k, v in dict(T1, **changes).items() if v is not None}
    data = {"schema_version": 1, "place": PLACES, "turnout": turnouts or [raw], "wires": wires}
    found = ct.check_turnouts(cm.parse_wiring(te.system(), PARTS, [("bench.toml", data)]))
    return next(r for r in found if r.check == name and r.subject.split()[1] == turnout)


class NetCase(unittest.TestCase):
    def reads(self, name, verdict, *texts, **case):
        r = check(name, **case)
        said = r.text + " " + "; ".join(r.missing)
        with self.subTest(check=name, texts=texts, **{k: str(v) for k, v in case.items()}):
            self.assertEqual(r.verdict, verdict, said)
            for text in texts:
                self.assertIn(text, said)

    @staticmethod
    def label(ref):
        place, pin = ref.split(":")
        return f"{next(p['ref'] for p in PLACES if p['id'] == place)} {pin}"


class WiringNetTests(NetCase):
    def test_good_designs_read_ok(self) -> None:
        self.reads("wiring", cc.OK, "Pull-ups")
        self.reads("wiring", cc.OK, turnouts=[T2, T1], add=SECOND + T2_OWN)
        through = dict(drop=("n", "drive"), add=[("ms1n:COM", "t:1"), ("t:2", "am:D10"), ("sv1:SIG", "am:D9")])
        self.reads("wiring", cc.OK, **through)                                       # a joined terminal is a wire
        self.reads("wiring", cc.OK, **dict(MAESTRO, add=MAESTRO["add"] + [("ms1n:COM", "mae:CH1_SIG")]))
        self.reads("wiring", cc.OK, drop=("n",), add=[("ms1n:COM", "am:ICSP_MISO")])     # the header pad of D50
        self.reads("wiring", cc.OK, driver="am:ICSP_MISO", drop=("drive",), add=[("am:ICSP_MISO", "sv1:SIG")])
        self.reads("wiring", cc.OK, nets={"ms1n:COM": "T1_POS_N", "sv1:SIG": "T1_SERVO"})
        self.reads("wiring", cc.OK, **dict(MOTOR, add=[("am:D9", "mot:A"), ("am:D8", "mot:B")]))

    def test_a1_v1_a_supply_or_return_of_any_pin_type_fails(self) -> None:
        # the common ground, the contacts' legs and the beam's ground are left out where the pin itself is a ground
        for ref in RETURNS + RAILS + OTHERS:
            drop = ("neg",) if ref in RETURNS else ()
            self.reads("wiring", cc.FAIL, "own input pin", self.label(ref), drop=drop, add=[("ms1n:COM", ref)])
            self.reads("wiring", cc.FAIL, "own input pin", self.label(ref), drop=drop, add=[(ref, "ms1r:COM")])
            self.reads("wiring", cc.FAIL, "U5 am D9 also joins", self.label(ref), drop=drop, add=[("am:D9", ref)])

    def test_v1_the_turnouts_other_order_and_the_other_turnout(self) -> None:
        for order in ([T1, T2], [T2, T1]):
            for turnout, contact in (("T1", "ms1r"), ("T2", "ms2r")):
                self.reads("wiring", cc.FAIL, "U6 CH5_V", turnouts=order, turnout=turnout,
                           add=SECOND + T2_OWN + [("pca:CH5_V", f"{contact}:COM")])

    def test_v1_through_a_terminal_or_a_part_that_is_not_followed(self) -> None:
        for ref in ("psu:V_NEG", "pca:CH0_V"):
            for end, said in (("ms1n:COM", "own input pin"), ("sv1:SIG", "also joins")):
                self.reads("wiring", cc.FAIL, said, self.label(ref), drop=("neg",), add=[(end, "t:1"), ("t:2", ref)])
                for place, pins in (("pg", "12"), ("r1", "12"), ("d1", "AK")):
                    self.reads("wiring", cc.CANNOT, "not followed", self.label(f"{place}:{pins[0]}"),
                               add=[(end, f"{place}:{pins[0]}"), (f"{place}:{pins[1]}", ref)])
        self.reads("wiring", cc.FAIL, "J3 GND_1", add=[("ms1n:COM", "bus:GND_1")])    # a terminal named as a ground
        self.reads("wiring", cc.FAIL, "J5 NEG1", add=[("ms1n:COM", "bn:NEG1")])    # T268-4: by return name
        self.reads("wiring", cc.CANNOT, "J4 5V_A", add=[("ms1n:COM", "b5:5V_A")])  # by supply name
        self.reads("wiring", cc.CANNOT, "U2 IN (input)", add=[("ms1n:COM", "other:IN")])
        self.reads("wiring", cc.FAIL, "U2 NC (no_connect)", add=[("ms1n:COM", "other:NC")])

    def test_v1_a_net_name_that_says_supply_is_not_ok(self) -> None:
        for pin in ("ms1n:COM", "sv1:SIG"):
            for net in ("5V", "+12 V", "GND", "V_NEG", "SERVO_V+", "3V3"):
                self.reads("wiring", cc.CANNOT, f"named {net}, a supply or ground name", nets={pin: net})
            self.reads("wiring", cc.CANNOT, "the same name, X", nets={pin: "X", "pca:TB_V_POS": "X"})

    def test_v1_a_supply_recorded_as_the_driver_fails(self) -> None:
        for ref in ("pca:CH0_V", "am:GND1", "am:5V_2", "psu:V_NEG"):
            self.reads("wiring", cc.FAIL, "not an output", driver=ref, drop=("drive",), add=[(ref, "sv1:SIG")])

    def test_a2_a_pin_with_another_job_cannot_read_a_contact(self) -> None:
        for pin in ("RESET", "AREF", "D0", "D1", "ICSP_RESET"):
            self.reads("wiring", cc.FAIL, "not an input pin confirmed", drop=("n",), add=[("ms1n:COM", f"am:{pin}")])
        for pin in ("SDA_L", "SCL_R", "OE_L"):
            self.reads("wiring", cc.FAIL, "S1 ms1n (microswitch-spdt) COM is on U6", driver="pca:CH0_PWM",
                       drop=("drive", "n"), add=[("pca:CH0_PWM", "sv1:SIG"), ("ms1n:COM", f"pca:{pin}")])
        for pin in ("RX", "TXIN", "RST"):
            self.reads("wiring", cc.FAIL, f"is on U7 {pin}",
                       **dict(MAESTRO, add=MAESTRO["add"] + [("ms1n:COM", f"mae:{pin}")]))
        self.reads("wiring", cc.CANNOT, "U5 D10, U5 D30", add=[("am:D10", "am:D30")])
        self.reads("wiring", cc.CANNOT, "U2 other (board) can read a contact", driver="other:OUT", drop=("drive", "n", "r", "ir_out"),
                   add=[("other:OUT", "sv1:SIG"), ("ms1n:COM", "other:IN"), ("ms1r:COM", "other:D2")])

    def test_a2_a_driver_pin_with_another_job_fails(self) -> None:
        for ref in ("pca:SDA_L", "am:D1", "mae:TX"):
            self.reads("driver", cc.FAIL, "another job", driver=ref)
        for ref in ("pca:CH15_PWM", "am:A0", "am:D53", "mae:CH11_SIG"):
            self.reads("driver", cc.OK, driver=ref)

    def test_t268_1_a_controller_with_no_confirmed_pin_list_is_cannot(self) -> None:
        said = "which pins of U8 csb (ex-csb1) can drive a turnout"
        for ref in ("csb:OLED_SDA", "csb:OLED_SCL"):                                 # its OLED's I2C pins
            self.reads("driver", cc.CANNOT, said, driver=ref)
        self.reads("driver", cc.CANNOT, "which pins of U2 other (board)", driver="other:OUT")
        self.reads("driver", cc.CANNOT, said, "is a servo part", driver="csb:OLED_SDA", driver_type="other")
        for ref in ("csb:OLED_VCC", "csb:PWR_IN_POS", "csb:OLED_GND", "other:IN"):   # wrong on its face
            self.reads("driver", cc.FAIL, "cannot drive", self.label(ref).split()[1], driver=ref)
        # a driver split over the Mega and the EX-CSB1: every row that rests on the driver pins
        mixed = dict(MOTOR, driver=["am:D9", "csb:OLED_SDA"], add=[("am:D9", "mot:A"), ("csb:OLED_SDA", "mot:B")])
        for name in ("driver", "wiring"):
            self.reads(name, cc.CANNOT, said, **mixed)
            self.reads(name, cc.OK, **dict(MOTOR, add=[("am:D9", "mot:A"), ("am:D8", "mot:B")]))
        self.reads("driver", cc.FAIL, "another job", **dict(mixed, driver=["am:D1", "csb:OLED_SDA"]))
        self.reads("wiring", cc.FAIL, "U8 csb OLED_GND is a supply", **dict(
            mixed, driver=["am:D9", "csb:OLED_GND"], add=[("am:D9", "mot:A"), ("csb:OLED_GND", "mot:B")]))

    def test_a3_every_recorded_contact_pin_and_its_other_leg(self) -> None:
        three = dict(feedback=["ms1n:NO", "ms1n:NC", "ms1r:COM"], drop=("n", "n_leg"))
        legs = [("ms1n:NO", "am:D10"), ("ms1n:COM", "am:GND2")]
        self.reads("wiring", cc.OK, **dict(three, add=legs + [("ms1n:NC", "am:D30")]))
        self.reads("wiring", cc.CANNOT, "a wire from the contact S1 ms1n (microswitch-spdt) NC",
                   **dict(three, add=legs))
        self.reads("wiring", cc.FAIL, "NO and NC on one net", **dict(three, add=legs + [("ms1n:NC", "am:D10")]))
        self.reads("wiring", cc.FAIL, "COM and NO on one net", drop=("n_leg",), add=[("ms1n:NO", "am:D10")])
        self.reads("wiring", cc.FAIL, "NO and NC on one net", add=[("ms1n:NC", "am:GND1")])    # closed either way
        self.reads("wiring", cc.CANNOT, "other leg of the contact S1", drop=("n_leg",))
        self.reads("wiring", cc.CANNOT, "NO (COM)", feedback=["ms1n:NO", "ms1r:COM"], drop=("n", "n_leg"),
                   add=[("ms1n:NO", "am:D10"), ("ms1n:NC", "am:GND2")])
        for leg in ("pg:1", "pca:CH0_V", "am:5V", "other:OUT"):
            self.reads("wiring", cc.CANNOT, "S1 NO on the controller's ground", drop=("n_leg",), add=[("ms1n:NO", leg)])
        self.reads("wiring", cc.CANNOT, "S1 NO on the controller's ground", drop=("n_leg", "neg"),
                   add=[("ms1n:NO", "psu:V_NEG")])
        self.reads("wiring", cc.CANNOT, "S1 NO on the controller's ground", drop=("ir_vs", "ir_gnd"),
                   add=[("am:5V", "am:GND1")])

    def test_a5_two_driver_pins_on_one_terminal_fail(self) -> None:
        for kind in ("stall_motor", "solenoid_pair"):
            motor = dict(MOTOR, driver_type=kind)
            self.reads("wiring", cc.FAIL, "U5 D9 and U5 D8 are on one net",
                       **dict(motor, add=[("am:D9", "mot:A"), ("am:D8", "mot:A")]))
        self.reads("wiring", cc.FAIL, "U5 D9 and U5 D8 are on one net",
                   **dict(MOTOR, add=[("am:D9", "t:1"), ("am:D8", "t:2"), ("t:1", "mot:B")]))
        one = dict(MOTOR, driver_type="other", driver="am:D9")
        self.reads("wiring", cc.CANNOT, "MO1 A, MO1 B", **dict(one, add=[("am:D9", "mot:A"), ("am:D9", "mot:B")]))
        self.reads("wiring", cc.FAIL, "not wired to the signal pin", **dict(one, add=[("am:D9", "mot:GND")]))

    def test_a7_each_net_fault_names_the_pin(self) -> None:
        # the inputs of the thirteen surviving mutants of round 6, on the driver net and the contact net
        two = dict(turnouts=[T1, T2])
        for ref, said in (("sw1:EN", "Q1 EN (T1 switch)"), ("ir1:OUT", "IR1 OUT (T1 foul sensor)"),
                          ("sv1:GND", "M1 GND (T1 actuator)"), ("am:VIN", "U5 VIN (power_in"),
                          ("am:GND1", "U5 GND1 (passive, a supply or ground)"), ("sw3:EN", "Q3 EN (input)")):
            self.reads("wiring", cc.FAIL, "U5 am D9 also joins", said, drop=("en", "ir_out"), add=[("am:D9", ref)])
        for ref, said in (("ir1:OUT", "IR1 OUT (T1 foul sensor)"), ("am:VIN", "U5 VIN (power_in"),
                          ("other:OUT", "U2 OUT (output)"), ("am:GND1", "U5 GND1 (passive, a supply or ground)")):
            self.reads("wiring", cc.FAIL, "own input pin", said, drop=("ir_out", "n_leg"), add=[("ms1n:COM", ref)])
        self.reads("wiring", cc.FAIL, "U5 D22 (T2 driver pin)", drop=("n",), add=[("ms1n:COM", "am:D22")], **two)
        self.reads("wiring", cc.FAIL, "U5 D22 (T2 driver pin)", add=[("am:D9", "am:D22")], **two)
        self.reads("wiring", cc.FAIL, "S3 COM (T2 contact)", add=[("am:D9", "ms2n:COM")], **two)


class BeamTests(NetCase):
    def test_a4_a_beam_wire_missing_is_cannot(self) -> None:
        for key, said in (("ir_out", "IR1 ir1 (ir-foul-sensor) OUT"), ("ir_vs", "(ir-foul-sensor) VS"),
                          ("ir_gnd", "(ir-foul-sensor) GND"), ("ire_a", "(ir-foul-emitter) A"),
                          ("ire_k", "(ir-foul-emitter) K")):
            self.reads("wiring", cc.CANNOT, said, drop=(key,))
        self.reads("wiring", cc.CANNOT, "foul_sensors", foul_sensors=None)
        self.reads("wiring", cc.CANNOT, "the foul beam's emitter in foul_sensors", foul_sensors=["ir1"])      # T268-5
        self.reads("wiring", cc.CANNOT, "the foul beam's receiver in foul_sensors", foul_sensors=["ire1"])
        self.reads("wiring", cc.CANNOT, "not a confirmed part", foul_sensors=["ir1", "ire1", "r1"])
        self.reads("foul sensor", cc.OK, "the wiring row's")

    def test_a4_a_held_receiver_output_fails(self) -> None:
        for ref in RETURNS + RAILS + OTHERS + ("ms1n:COM", "sw1:EN"):
            drop = ("ir_vs", "ir_gnd", "neg")
            self.reads("wiring", cc.FAIL, "the beam receiver IR1 ir1 (ir-foul-sensor) OUT must sit",
                       self.label(ref), drop=drop, add=[("ir1:OUT", ref)])
        self.reads("wiring", cc.FAIL, "OUT is joined to VS", drop=("ir_out",), add=[("ir1:OUT", "am:5V")])
        self.reads("wiring", cc.FAIL, "OUT is on U5 AREF", drop=("ir_out",), add=[("ir1:OUT", "am:AREF")])
        self.reads("wiring", cc.CANNOT, "R1 1 (passive)", add=[("ir1:OUT", "r1:1"), ("r1:2", "am:5V")])
        for turnout in ("T1", "T2"):
            self.reads("wiring", cc.FAIL, "OUT must sit", turnouts=[T1, T2], turnout=turnout,
                       add=SECOND + [("am:D27", "sw2:EN"), ("ir2:OUT", "am:D7")])

    def test_a4_a_receiver_or_emitter_with_no_supply_is_not_ok(self) -> None:
        self.reads("wiring", cc.FAIL, "two pins on one net", add=[("ire1:A", "ire1:K")])
        self.reads("wiring", cc.FAIL, "(its supply) is on a ground", drop=("ir_vs",), add=[("ir1:VS", "am:GND1")])
        self.reads("wiring", cc.FAIL, "GND is on a supply output", drop=("ir_gnd", "ir_vs"), add=[("ir1:GND", "am:5V")])
        self.reads("wiring", cc.CANNOT, "GND on the controller's ground", drop=("ir_gnd", "neg"),
                   add=[("ir1:GND", "psu:V_NEG")])
        for ref in ("sw1:OUT", "pca:CH0_V", "bst:T1"):             # off between moves; not shown to be fed; DCC
            self.reads("wiring", cc.CANNOT, "a dc supply output, not switched", drop=("ir_vs",),
                       add=[("ir1:VS", ref), ("bst:GND", "am:GND1"), ("sw1:GND", "am:GND1")])
        own = dict(drop=("ir_vs", "neg"), add=[("ir1:VS", "psu:V_POS")])
        self.reads("wiring", cc.CANNOT, "with its return on the receiver's ground", **own)
        self.reads("wiring", cc.OK, drop=("ir_vs",), add=own["add"])


class SwitchedSupplyTests(NetCase):
    def test_good_designs_read_ok(self) -> None:
        self.reads("actuator power", cc.OK, "diode or resistor")
        for turnout in ("T1", "T2"):
            self.reads("actuator power", cc.OK, turnouts=[T1, T2], turnout=turnout, add=SECOND + T2_OWN)
        self.reads("actuator power", cc.OK, drop=("out",), add=[("sw1:OUT", "t:1"), ("t:2", "sv1:V+")])
        self.reads("actuator power", cc.OK, nets={"sv1:V+": "SERVO_5V", "sw1:EN": "T1_EN"})

    def test_v2_a6_the_servo_power_net_holds_only_the_switch(self) -> None:
        for ref in RAILS + OTHERS + ("sw1:IN", "am:D13", "sv1:SIG"):
            self.reads("actuator power", cc.FAIL, "bypassing", self.label(ref), add=[("sv1:V+", ref)])
        for ref in RETURNS + ("sv1:GND",):
            self.reads("actuator power", cc.FAIL, "shorted", self.label(ref), drop=("neg",), add=[("sv1:V+", ref)])
        self.reads("actuator power", cc.FAIL, "U6 CH0_V", add=[("sv1:V+", "t:1"), ("t:2", "pca:CH0_V")])
        self.reads("actuator power", cc.CANNOT, "D1 K (passive)", add=[("sv1:V+", "d1:K"), ("d1:A", "psu:V_POS")])
        self.reads("actuator power", cc.CANNOT, "the same name, X", nets={"sv1:V+": "X", "pca:TB_V_POS": "X"})
        self.reads("actuator power", cc.FAIL, "U6 CH0_V", turnouts=[T2, T1],
                   add=SECOND + T2_OWN + [("pca:CH0_V", "sv1:V+")])

    def test_v2_a6_the_control_input_is_on_one_controller_output(self) -> None:
        for ref in RAILS + RETURNS + OTHERS + ("am:D13", "sw3:EN", "sw1:OUT", "am:D9"):
            drop = ("neg",) if ref in RETURNS else ()
            self.reads("actuator power", cc.FAIL, "control input" if ref != "sw1:OUT" else "Q1 EN", drop=drop,
                       add=[("sw1:EN", ref)])
        self.reads("actuator power", cc.CANNOT, "R1 1 (passive)", add=[("sw1:EN", "r1:1"), ("r1:2", "am:GND1")])
        self.reads("actuator power", cc.CANNOT, "named VCC", nets={"sw1:EN": "VCC"})
        self.reads("actuator power", cc.CANNOT, "U2 OUT (output) is another board", drop=("en",),
                   add=[("sw1:EN", "other:OUT")])
        self.reads("actuator power", cc.FAIL, "U5 D1 (bidirectional)", drop=("en",), add=[("sw1:EN", "am:D1")])
        self.reads("actuator power", cc.FAIL, "U5 D9 (T1 driver pin)", drop=("en", "drive"), add=[("sw1:EN", "am:D9")])
        self.reads("actuator power", cc.CANNOT, "a wire from a controller output", drop=("en",),
                   add=[("sw1:EN", "am:RESET")])
        self.reads("actuator power", cc.CANNOT, "a wire from a controller output", drop=("en",))
        csb = dict(driver="csb:OLED_SCL", drop=("en", "drive"))                                    # T268-1
        self.reads("actuator power", cc.CANNOT, "which pins of U8 csb (ex-csb1) can drive the control input", **csb,
                   add=[("csb:OLED_SCL", "sv1:SIG"), ("sw1:EN", "csb:OLED_SDA")])
        self.reads("actuator power", cc.FAIL, "U8 OLED_GND", **csb, add=[("sw1:EN", "csb:OLED_GND")])
        for turnout, other in (("T1", "Q2 EN (T2 switch)"), ("T2", "Q1 EN (T1 switch)")):       # A6a
            self.reads("actuator power", cc.FAIL, other, turnouts=[T1, T2], turnout=turnout,
                       add=SECOND + [("am:D12", "sw2:EN")])

    def test_a6_the_switch_input_and_its_channel(self) -> None:
        self.reads("actuator power", cc.CANNOT, "a wire from a dc supply output", drop=("in",),
                   add=[("bst:T1", "sw1:IN")])
        self.reads("actuator power", cc.FAIL, "its supply is shorted", add=[("sw1:IN", "psu:V_NEG")])
        self.reads("actuator power", cc.CANNOT, "one channel", switch="dual", drop=("in", "out", "en"),
                   add=[("psu:V_POS", "dual:IN2"), ("am:D12", "dual:EN2"), ("dual:OUT1", "sv1:V+")])


if __name__ == "__main__":
    unittest.main()
