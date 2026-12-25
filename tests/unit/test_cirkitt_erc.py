"""Tests for cirKITT Designer's wiring level: the parts library, the wiring files
(cirkitt_model.py) and the electrical rules check (cirkitt_erc.py). Text only, no hardware."""

import contextlib
import io
import pathlib
import tempfile
import unittest
from unittest import mock

from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls


def part(ident, pins, bridges=(), drives=()):
    return cm.parse_part({"id": ident, "title": ident, "bridges": [list(b) for b in bridges],
                          "pins": [{"name": n, "type": t} for n, t in pins], "drives": [dict(d) for d in drives]}, ident)


PARTS = {p.id: p for p in (
    part("psu", [("V_POS", "power_out"), ("V_NEG", "passive")]),
    part("board", [("VIN", "power_in"), ("GND", "passive"), ("D2", "bidirectional"), ("IN", "input"),
                   ("OUT", "output"), ("NC", "no_connect")]),
    part("detector", [("GND", "passive"), ("LOGIC", "open_collector"), ("SENSE_IN", "passive"),
                      ("SENSE_OUT", "passive")], bridges=[("SENSE_IN", "SENSE_OUT")]),
    part("chain", [("A", "passive"), ("B", "passive"), ("C", "passive"), ("D", "passive")],
         bridges=[("A", "B"), ("B", "C"), ("C", "D")]),
    part("rail", [("RAIL", "passive")]),
    part("resistor", [("1", "passive"), ("2", "passive")]),
    part("reg", [("VIN", "power_in"), ("5V", "power_out"), ("GND", "passive")],
         drives=[{"plus": "5V", "minus": "GND", "kind": "dc", "volts": 5.0}]),
    part("booster", [("T1", "power_out"), ("T2", "power_out"), ("GND", "passive")],
         drives=[{"plus": "T1", "minus": "T2", "kind": "dcc"}]),
)}


def system() -> ls.System:
    def dev(ident, y, kind="controller"):
        return {"id": ident, "title": ident.upper(), "kind": kind, "status": "known", "x": 20, "y": y}
    return ls.parse_system({
        "schema_version": 1, "title": "t", "width": 400, "height": 600,
        "devices": [dev("psu", 60, "power"), dev("mega", 140), dev("det", 220, "sensor"), dev("track", 300, "track")],
        "links": [{"from": "psu", "to": "mega", "kind": "power", "name": "12 V", "label": "12 V", "status": "known"},
                  {"from": "track", "to": "det", "kind": "power", "name": "feed", "label": "feed", "status": "known"},
                  {"from": "mega", "to": "det", "kind": "logic", "name": "in", "label": "in", "status": "known"}],
    })


def wiring(wires, places=None):
    places = places if places is not None else [
        {"id": "psu", "part": "psu", "ref": "PS1"},
        {"id": "mega", "part": "board", "ref": "U1"},
        {"id": "det", "part": "detector", "ref": "U2"},
        {"id": "track", "part": "rail", "ref": "TR1"},
        {"id": "blk", "title": "Block rail", "part": "rail", "ref": "TR2"},
        {"id": "r1", "title": "Pull-up", "part": "resistor", "ref": "R1"},
    ]
    data = {"schema_version": 1, "place": places,
            "wires": [dict(zip(("id", "from", "to"), w[:3]), **(w[3] if len(w) > 3 else {})) for w in wires]}
    return cm.parse_wiring(system(), PARTS, [("bench.toml", data)])


def levels(findings, rule):
    return [f.level for f in findings if f.rule == rule]


class PartsLibraryTests(unittest.TestCase):
    def test_every_part_loads(self) -> None:
        parts = cm.load_parts()
        for ident in ("ex-csb1", "nce-bd20", "arduino-mega-2560", "grove-rfid-125khz", "raspberry-pi-5",
                      "track-section", "rail-section", "resistor", "led", "psu-dc"):
            self.assertIn(ident, parts)
        mega = parts["arduino-mega-2560"]
        self.assertEqual(sum(1 for p in mega.pins if p.name.startswith("D")), 54)
        self.assertEqual(mega.pin("D24").i_max_a, 0.020)
        self.assertEqual(parts["nce-bd20"].pin("LOGIC").type, "open_collector")
        self.assertEqual(parts["nce-bd20"].bridges, (("SENSE_IN", "SENSE_OUT"),))

    def test_bad_parts_are_refused(self) -> None:
        for bad in ({"pins": []}, {"pins": [{"name": "A", "type": "wobbly"}]},
                    {"pins": [{"name": "A", "type": "input"}, {"name": "A", "type": "input"}]},
                    {"pins": [{"name": "A", "type": "input"}], "bridges": [["A", "B"]]}):
            with self.assertRaises(cm.ModelError, msg=str(bad)):
                cm.parse_part({"id": "x", "title": "x", **bad}, "x")

    def test_wrong_shapes_are_model_errors(self) -> None:
        """A malformed file is a ModelError (shown as such), never an AttributeError (review of PR 66)."""
        with self.assertRaises(cm.ModelError):
            cm.parse_part({"id": "x", "title": "x", "pins": ["GND"]}, "x")
        with self.assertRaises(cm.ModelError):
            cm.parse_part({"id": "x", "title": "x", "pins": {"name": "A", "type": "input"}}, "x")
        with self.assertRaises(cm.ModelError):
            cm.parse_part({"id": "x", "title": "x", "pins": [{"name": "A", "type": "input"}], "bridges": "A"}, "x")
        for data in ({"schema_version": 1, "wires": {"id": "W1"}}, {"schema_version": 1, "place": ["csb1"]},
                     {"schema_version": 1, "wires": [{"id": "W1", "from": "a:b", "to": "c:d"}, "W2"]}):
            with self.assertRaises(cm.ModelError, msg=str(data)):
                cm.parse_wiring(system(), PARTS, [("bad.toml", data)])

    def test_part_id_must_match_its_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pathlib.Path(tmp, "good.toml").write_text('id = "other"\ntitle = "t"\n[[pins]]\nname = "A"\ntype = "input"\n')
            with self.assertRaises(cm.ModelError):
                cm.load_parts(pathlib.Path(tmp))


class WiringFileTests(unittest.TestCase):
    def test_bad_wiring_is_refused(self) -> None:
        cases = (
            ([("W1", "mega:VIN", "nowhere:X")], None),
            ([("W1", "mega:VIN", "psu:NOPE")], None),
            ([("W1", "mega-VIN", "psu:V_POS")], None),
            ([("W1", "mega:VIN", "psu:V_POS"), ("W1", "mega:GND", "psu:V_NEG")], None),
            ([("W1", "mega:VIN", "psu:V_POS", {"awg": 23})], None),
            ([("W1", "mega:VIN", "psu:V_POS", {"link": "psu -> track"})], None),
            ([("W1", "mega:VIN", "psu:V_POS", {"status": "maybe"})], None),
            ([], [{"id": "a", "part": "psu", "ref": "X1", "title": "A"}, {"id": "b", "part": "psu", "ref": "X1", "title": "B"}]),
            ([], [{"id": "a", "part": "nothing", "ref": "X1", "title": "A"}]),
            ([], [{"id": "a", "part": "psu", "ref": "X1"}]),          # not a system device, so it needs a title
            ([], [{"id": "mega", "part": "board", "ref": "U1", "pullups": ["D99"]}]),
            ([], [{"id": "mega", "part": "board", "ref": "U1", "status": "verified"}]),   # stage is the inventory's
        )
        for wires, places in cases:
            with self.assertRaises(cm.ModelError, msg=str((wires, places))):
                wiring(wires, places)

    def test_system_devices_take_their_title_and_status(self) -> None:
        w = wiring([])
        self.assertEqual(w.places["mega"].title, "MEGA")
        self.assertTrue(w.places["mega"].system)
        self.assertFalse(w.places["blk"].system)
        self.assertEqual(w.places["blk"].status, ls.PLACEHOLDER)

    def test_nets_follow_wires_and_bridges(self) -> None:
        w = wiring([("W1", "track:RAIL", "det:SENSE_IN", {"net": "DCC"}),
                    ("W2", "det:SENSE_OUT", "blk:RAIL", {"net": "DCC"}),
                    ("W3", "psu:V_POS", "mega:VIN")])
        nets = {n.name: n for n in w.nets()}
        self.assertEqual(set(nets["DCC"].pins), {("track", "RAIL"), ("det", "SENSE_IN"), ("det", "SENSE_OUT"),
                                                  ("blk", "RAIL")})
        self.assertEqual(nets["DCC"].wires, ("W1", "W2"))
        self.assertIn("N?mega:VIN", nets)

    def test_chained_bridges_make_one_net(self) -> None:
        places = [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "mega", "part": "board", "ref": "U1"},
                  {"id": "gnd", "title": "Ground bus", "part": "chain", "ref": "U3"}]
        w = wiring([("W1", "psu:V_NEG", "gnd:A", {"net": "GND"}), ("W2", "gnd:D", "mega:GND", {"net": "GND"})],
                   places)
        nets = {n.name: n for n in w.nets()}
        self.assertEqual(set(nets), {"GND"})
        self.assertEqual(set(nets["GND"].pins), {("psu", "V_NEG"), ("gnd", "A"), ("gnd", "B"), ("gnd", "C"),
                                                  ("gnd", "D"), ("mega", "GND")})
        self.assertEqual(nets["GND"].wires, ("W1", "W2"))


class ErcTests(unittest.TestCase):
    def test_a_link_through_chained_bridges_is_joined(self) -> None:
        places = [{"id": "track", "part": "rail", "ref": "TR1"}, {"id": "det", "part": "detector", "ref": "U2"},
                  {"id": "hub", "title": "Hub", "part": "chain", "ref": "U3"}]
        findings = ce.run_erc(wiring([("W1", "track:RAIL", "hub:A", {"link": "track -> det"}),
                                      ("W2", "hub:D", "det:SENSE_IN", {"link": "track -> det"})], places))
        self.assertNotIn(ce.ERROR, levels(findings, "link detail"))
        self.assertEqual(levels(findings, "link detail")[0], ce.OK)

    def test_a_clean_bench(self) -> None:
        w = wiring([("W1", "psu:V_POS", "mega:VIN", {"net": "12V", "link": "psu -> mega"}),
                    ("W2", "psu:V_NEG", "mega:GND", {"net": "GND", "link": "psu -> mega"}),
                    ("W3", "det:LOGIC", "mega:D2", {"net": "OCC"}),
                    ("W4", "det:GND", "mega:GND", {"net": "GND"})],
                   places=[{"id": "psu", "part": "psu", "ref": "PS1"},
                           {"id": "mega", "part": "board", "ref": "U1", "pullups": ["D2"]},
                           {"id": "det", "part": "detector", "ref": "U2"}])
        findings = ce.run_erc(w)
        self.assertFalse([f for f in findings if f.level in (ce.ERROR, ce.WARN)], findings)
        self.assertEqual(levels(findings, "pull-up"), [ce.OK])
        self.assertEqual(levels(findings, "link detail"), [ce.OK, ce.INFO])

    def test_open_collector_without_pull_up(self) -> None:
        findings = ce.run_erc(wiring([("W1", "det:LOGIC", "mega:D2", {"net": "OCC"})]))
        self.assertEqual(levels(findings, "pull-up"), [ce.WARN])

    def pull_up(self, findings):
        return [f for f in findings if f.rule == "pull-up"]

    def test_resistor_with_a_free_end_is_no_pull_up(self) -> None:
        findings = self.pull_up(ce.run_erc(wiring([("W1", "det:LOGIC", "mega:D2", {"net": "OCC"}),
                                                   ("W2", "r1:1", "mega:D2", {"net": "OCC"})])))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("no pull-up", findings[0].text)
        self.assertIn("R1 Pull-up 1 has a free end", findings[0].text)

    PULL_PLACES = [{"id": "psu", "part": "psu", "ref": "PS1"},
                   {"id": "mega", "part": "board", "ref": "U1"},
                   {"id": "det", "part": "detector", "ref": "U2"},
                   {"id": "reg", "title": "5 V regulator", "part": "reg", "ref": "U3"},
                   {"id": "boost", "title": "Booster", "part": "booster", "ref": "U4"},
                   {"id": "r1", "title": "Pull-up", "part": "resistor", "ref": "R1"}]
    OC = [("W1", "det:LOGIC", "mega:D2", {"net": "OCC"}), ("W2", "r1:1", "mega:D2", {"net": "OCC"})]
    REG_POWER = [("W4", "psu:V_POS", "reg:VIN", {"net": "12V"}), ("W5", "psu:V_NEG", "reg:GND", {"net": "GND"})]
    DET_GROUND = [("W6", "det:GND", "reg:GND", {"net": "GND"})]

    def test_resistor_to_a_5v_supply_is_a_pull_up(self) -> None:
        wires = self.OC + [("W3", "r1:2", "reg:5V", {"net": "5V"})] + self.REG_POWER + self.DET_GROUND
        findings = self.pull_up(ce.run_erc(wiring(wires, self.PULL_PLACES)))
        self.assertEqual([f.level for f in findings], [ce.OK])
        self.assertIn("pulled up by R1 Pull-up 1", findings[0].text)

    def test_resistor_to_a_dcc_output_is_no_pull_up(self) -> None:
        wires = self.OC + [("W3", "r1:2", "boost:T1", {"net": "TRACK"}), ("W6", "det:GND", "boost:GND")]
        findings = self.pull_up(ce.run_erc(wiring(wires, self.PULL_PLACES)))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("U4 Booster T1, which is a dcc output, not a dc supply", findings[0].text)

    def test_resistor_to_an_unpowered_supply_is_no_pull_up(self) -> None:
        wires = self.OC + [("W3", "r1:2", "reg:5V", {"net": "5V"})] + self.DET_GROUND
        findings = self.pull_up(ce.run_erc(wiring(wires, self.PULL_PLACES)))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("U3 5 V regulator 5V, which is on a part that nothing powers", findings[0].text)

    def test_resistor_to_a_supply_with_no_shared_ground_is_no_pull_up(self) -> None:
        wires = self.OC + [("W3", "r1:2", "reg:5V", {"net": "5V"})] + self.REG_POWER
        findings = self.pull_up(ce.run_erc(wiring(wires, self.PULL_PLACES)))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("shares no ground with U2", findings[0].text)
        findings = self.pull_up(ce.run_erc(wiring(self.OC + [("W3", "r1:2", "psu:V_POS", {"net": "12V"})],
                                                  self.PULL_PLACES)))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("PS1", findings[0].text)
        self.assertIn("shares no ground with U2", findings[0].text)

    def test_series_resistor_and_both_ends_are_not_pull_downs(self) -> None:
        findings = self.pull_up(ce.run_erc(wiring(self.OC + [("W3", "r1:2", "mega:IN", {"net": "X"})])))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("which no supply drives, so it is not a pull-up", findings[0].text)
        self.assertNotIn("pull-down", findings[0].text)
        findings = self.pull_up(ce.run_erc(wiring(self.OC + [("W3", "r1:2", "mega:D2", {"net": "OCC"})])))
        self.assertIn("has both ends on this net", findings[0].text)
        self.assertNotIn("free end", findings[0].text)

    def test_resistor_to_ground_is_a_pull_down(self) -> None:
        findings = self.pull_up(ce.run_erc(wiring([("W1", "det:LOGIC", "mega:D2", {"net": "OCC"}),
                                                   ("W2", "r1:1", "mega:D2", {"net": "OCC"}),
                                                   ("W3", "r1:2", "mega:GND", {"net": "GND"})])))
        self.assertEqual([f.level for f in findings], [ce.WARN])
        self.assertIn("no pull-up", findings[0].text)
        self.assertIn("R1 Pull-up 1 is a pull-down: its other end is on GND", findings[0].text)

    def test_input_pullup_counts(self) -> None:
        places = [{"id": "mega", "part": "board", "ref": "U1", "pullups": ["D2"]},
                  {"id": "det", "part": "detector", "ref": "U2"}]
        findings = self.pull_up(ce.run_erc(wiring([("W1", "det:LOGIC", "mega:D2", {"net": "OCC"})], places)))
        self.assertEqual([f.level for f in findings], [ce.OK])
        self.assertIn("D2", findings[0].text.split("pulled up by")[1])

    def test_fights_and_floating(self) -> None:
        findings = ce.run_erc(wiring([("W1", "psu:V_POS", "mega:OUT", {"net": "X"})]))
        self.assertEqual(levels(findings, "two outputs"), [ce.ERROR])
        findings = ce.run_erc(wiring([("W1", "mega:IN", "track:RAIL")]))
        self.assertEqual(levels(findings, "floating input"), [ce.WARN])
        findings = ce.run_erc(wiring([("W1", "mega:VIN", "track:RAIL")]))
        self.assertEqual(levels(findings, "no supply"), [ce.WARN])
        findings = ce.run_erc(wiring([("W1", "mega:NC", "track:RAIL")]))
        self.assertEqual(levels(findings, "no-connect"), [ce.ERROR])
        findings = ce.run_erc(wiring([("W1", "mega:GND", "mega:GND")]))
        self.assertEqual(levels(findings, "wire"), [ce.ERROR])

    def test_two_supplies_on_one_net(self) -> None:
        places = [{"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "mega", "part": "psu", "ref": "PS2"}]
        findings = ce.run_erc(wiring([("W1", "psu:V_POS", "mega:V_POS")], places))
        self.assertEqual(levels(findings, "two supplies"), [ce.ERROR])

    def test_one_net_one_name(self) -> None:
        findings = ce.run_erc(wiring([("W1", "track:RAIL", "det:SENSE_IN", {"net": "A"}),
                                      ("W2", "det:SENSE_OUT", "blk:RAIL", {"net": "B"})]))
        self.assertEqual(levels(findings, "net name"), [ce.ERROR])

    def test_wires_must_join_the_link_they_detail(self) -> None:
        findings = ce.run_erc(wiring([("W1", "track:RAIL", "blk:RAIL", {"link": "track -> det"})]))
        self.assertIn(ce.ERROR, levels(findings, "link detail"))
        findings = ce.run_erc(wiring([("W1", "track:RAIL", "det:SENSE_IN", {"link": "track -> det"})]))
        self.assertEqual(levels(findings, "link detail")[0], ce.OK)


PI_PARTS = {p.id: p for p in (
    part("raspberry-pi-5", [("GPIO2", "bidirectional"), ("USB_1", "passive"), ("USB_2", "passive"),
                            ("PWR_IN", "power_in"), ("GND", "passive"), ("GND_H6", "passive"),
                            ("FAN_5V", "power_out"), ("FAN_GND", "passive"), ("PCIE_5V_1", "power_out"),
                            ("RTC_BAT", "passive"), ("UART_TX", "output"), ("FAN_TACH", "input"),
                            ("PCIE_GND_3", "passive"), ("FAN_PWM", "output"), ("PCIE_5V_2", "power_out"),
                            ("PCIE_RX_P", "passive"), ("PCIE_RX_N", "passive"), ("PCIE_PWR_EN", "output")],
         bridges=[("GND", "GND_H6"), ("GND", "FAN_GND"), ("PCIE_5V_1", "PCIE_5V_2")]),
    part("raspberry-pi-4", [("GPIO2", "bidirectional"), ("USB_1", "passive")]),
    part("raspberry-pi-psu-27w", [("V_OUT", "power_out"), ("GND", "passive")],
         drives=[{"plus": "V_OUT", "minus": "GND", "volts": 5.1}]),
    part("multi-supply", [("V5", "power_out"), ("V12", "power_out"), ("GND", "passive"), ("AC_L", "passive")],
         drives=[{"plus": "V5", "minus": "GND", "volts": 5.0}, {"plus": "V12", "minus": "GND", "volts": 12.0}]),
    part("raspberry-pi-cooler", [("FAN_5V", "power_in"), ("FAN_GND", "passive"), ("FAN_PWM", "input"),
                                 ("FAN_TACH", "open_collector")]),
    part("raspberry-pi-nvme-base", [("PCIE_5V", "power_in"), ("PCIE_GND", "passive"), ("PCIE_RX_P", "passive"),
                                    ("PCIE_RX_N", "passive"), ("PCIE_PWR_EN", "input"), ("PCIE_5V_1", "power_in"),
                                    ("PCIE_5V_2", "power_in"), ("G2", "passive"), ("G3", "passive"), ("M2_GND", "passive")],
         bridges=[("PCIE_5V_1", "PCIE_5V_2"), ("PCIE_GND", "G2"), ("G2", "G3"), ("G3", "M2_GND")]),
    part("dual-rail", [("V5", "power_out"), ("COM", "passive"), ("VNEG", "power_out")],
         drives=[{"plus": "V5", "minus": "COM", "volts": 5.0}, {"plus": "COM", "minus": "VNEG", "volts": 5.0}]),
    part("charger", [("USB", "passive"), ("GND", "passive")], drives=[{"plus": "USB", "minus": "GND", "volts": 5.0}]),
    part("charger-po", [("USB", "power_out")]),
    part("hub-like", [("USB_UP", "passive"), ("USB_DS_1", "passive")]),
    part("buck-usb", [("USB_VBUS", "power_out")]),
    part("rpi-cm5", [("GPIO2", "bidirectional")]),
    part("rpi-pico", [("GP0", "bidirectional")]),
    part("raspberry-pi-rtc-battery", [("BAT_POS", "passive"), ("BAT_NEG", "passive")]),
    part("mega-like", [("5V", "power_out"), ("GND1", "passive"), ("D2", "bidirectional"), ("USB", "passive")]),
    part("csb1-like", [("TRACK_A_1", "output"), ("TRACK_A_2", "output"), ("USB", "passive")]),
)}


class PullUpFeedTests(unittest.TestCase):
    """C45 review round 3: grounds by pins and bridges, the feed chain, logic-rail inputs, USB feed."""

    PLACES = [{"id": "mega", "part": "arduino-mega-2560", "ref": "U1", "title": "Mega"},
              {"id": "bd", "part": "nce-bd20", "ref": "U7", "title": "BD20"},
              {"id": "pi", "part": "raspberry-pi-5", "ref": "U2", "title": "Pi"},
              {"id": "hub", "part": "usb-hub-genesys-0610", "ref": "U5", "title": "Hub"},
              {"id": "csb1", "part": "ex-csb1", "ref": "U3", "title": "CSB1"},
              {"id": "mae", "part": "pololu-mini-maestro-12", "ref": "U4", "title": "Maestro"},
              {"id": "psu", "part": "psu-dc", "ref": "PS1", "title": "PSU"},
              {"id": "psu2", "part": "psu-dc", "ref": "PS2", "title": "PSU2"},
              {"id": "r9", "part": "resistor", "ref": "R9", "title": "Pull-up"},
              {"id": "pisu", "part": "raspberry-pi-psu-27w", "ref": "PS9", "title": "Pi supply"}]
    OC = [{"id": "W1", "from": "bd:LOGIC", "to": "mega:D2", "net": "OCC"},
          {"id": "W2", "from": "r9:1", "to": "mega:D2", "net": "OCC"}]

    def pull_up(self, wires):
        real = cm.load_wiring()
        data = {"schema_version": 1, "place": self.PLACES,
                "wires": [dict(w, id=w.get("id") or f"X{i}") for i, w in enumerate(self.OC + wires)]}
        # A Pi supply fixture (no part file exists yet): one dc 5 V port, PWR_IN from its plus, GND from its minus.
        pisu = part("raspberry-pi-psu-27w", [("V5", "power_out"), ("GND", "passive")],
                    drives=[{"plus": "V5", "minus": "GND", "kind": "dc", "volts": 5.1}])
        parts = dict(cm.load_parts(), **{pisu.id: pisu})
        w = cm.parse_wiring(real.system, parts, [("probe.toml", data)])
        found = [f for f in ce.run_erc(w) if f.rule == "pull-up"]
        self.assertEqual(len(found), 1, found)
        return found[0]

    @staticmethod
    def wire(a, b, net=None):
        return {"id": "", "from": a, "to": b, **({"net": net} if net else {})}

    def test_two_nets_named_gnd_are_not_one_ground(self) -> None:
        f = self.pull_up([self.wire("r9:2", "psu:V_POS", "12V"), self.wire("bd:GND", "mae:GND", "GND"),
                          self.wire("psu:V_NEG", "csb1:PWR_IN_NEG", "GND")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("shares no ground with U7 BD20 LOGIC", f.text)

    def test_ground_through_a_chain_of_bridges(self) -> None:
        f = self.pull_up([self.wire("r9:2", "psu:V_POS"), self.wire("bd:GND", "mega:GND1"),
                          self.wire("psu:V_NEG", "mega:GND5")])
        self.assertEqual(f.level, ce.OK, f.text)

    def test_feed_chain_reaches_no_source(self) -> None:
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("mae:VIN", "mega:5V"),
                          self.wire("bd:GND", "mae:GND"), self.wire("mae:GND_PAD", "mega:GND1")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("U4 Maestro 5V_OUT, which is on a part that nothing powers", f.text)
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("mega:5V_2", "mega:VIN"),
                          self.wire("bd:GND", "mega:GND1")])
        self.assertIn("U1 Mega 5V, which is on a part that nothing powers", f.text)
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("mae:VIN", "csb1:TRACK_A_1"),
                          self.wire("bd:GND", "mae:GND"), self.wire("psu:V_POS", "csb1:PWR_IN_POS"),
                          self.wire("psu:V_NEG", "csb1:PWR_IN_NEG")])
        self.assertIn("which is on a part that nothing powers", f.text)

    def test_feed_chain_to_a_source(self) -> None:
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("mae:VIN", "mega:5V"),
                          self.wire("psu:V_POS", "mega:VIN"), self.wire("psu:V_NEG", "mega:GND2"),
                          self.wire("bd:GND", "mae:GND"), self.wire("mae:GND_PAD", "mega:GND1")])
        self.assertEqual(f.level, ce.OK, f.text)

    def test_only_the_logic_input_feeds_the_maestro(self) -> None:
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("psu:V_POS", "mae:VSRV_POS"),
                          self.wire("psu:V_NEG", "mae:GND"), self.wire("bd:GND", "mae:GND_PAD")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("nothing powers", f.text)
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("psu:V_POS", "mae:VIN"),
                          self.wire("psu:V_NEG", "mae:GND"), self.wire("bd:GND", "mae:GND_PAD")])
        self.assertEqual(f.level, ce.OK, f.text)

    PI_POWER = [{"id": "", "from": "pisu:V5", "to": "pi:PWR_IN"}, {"id": "", "from": "pisu:GND", "to": "pi:GND"}]

    def test_mega_on_pi_usb_is_powered(self) -> None:
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("mega:USB", "pi:USB_1"),
                          self.wire("bd:GND", "mega:GND1")] + self.PI_POWER)
        self.assertEqual(f.level, ce.OK, f.text)
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("mega:USB", "hub:USB_DS_2"),
                          self.wire("hub:USB_UP", "pi:USB_2"), self.wire("bd:GND", "mega:GND1")] + self.PI_POWER)
        self.assertEqual(f.level, ce.OK, f.text)

    def test_mega_on_usb_of_an_unpowered_pi(self) -> None:
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("mega:USB", "pi:USB_1"),
                          self.wire("bd:GND", "mega:GND1")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("U1 Mega 5V, which is on a part that nothing powers", f.text)

    def test_a_feed_needs_a_shared_return(self) -> None:
        # H1: the supply's minus goes nowhere.
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("psu:V_POS", "mae:VIN"),
                          self.wire("bd:GND", "mae:GND")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("nothing powers", f.text)
        # H11: the Maestro's ground goes only to the BD20, not back to the Mega that feeds it.
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("mae:VIN", "mega:5V"),
                          self.wire("mega:USB", "pi:USB_1"), self.wire("bd:GND", "mae:GND")] + self.PI_POWER)
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("nothing powers", f.text)
        # H19: the same with the Maestro's ground on the Mega's.
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("mae:VIN", "mega:5V"),
                          self.wire("mega:USB", "pi:USB_1"), self.wire("mae:GND", "mega:GND2"),
                          self.wire("bd:GND", "mega:GND1")] + self.PI_POWER)
        self.assertEqual(f.level, ce.OK, f.text)
        # A: the Mega on VIN from a supply whose minus is on the Mega's ground.
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("bd:GND", "mega:GND1"),
                          self.wire("psu:V_POS", "mega:VIN"), self.wire("psu:V_NEG", "mega:GND2")])
        self.assertEqual(f.level, ce.OK, f.text)
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("mega:USB", "hub:USB_DS_2"),
                          self.wire("bd:GND", "mega:GND1")])
        self.assertIn("nothing powers", f.text)

    def test_a_rail_shorted_to_its_return_is_no_pull_up(self) -> None:
        # S1: the Mega's VIN shorted to its own ground feeds nothing.
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("bd:GND", "mega:GND1"),
                          self.wire("psu:V_POS", "mega:VIN"), self.wire("psu:V_NEG", "mega:GND2"),
                          self.wire("mega:VIN", "mega:GND3")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("nothing powers", f.text)
        # S2: the supply's plus also on the BD20 ground, where its minus is.
        f = self.pull_up([self.wire("r9:2", "psu:V_POS"), self.wire("psu:V_NEG", "bd:GND"),
                          self.wire("psu:V_POS", "bd:GND")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("PS1 PSU V_POS, which is shorted to its own return", f.text)
        # S4: the Maestro's VIN on a Mega 5V that is tied to the Mega's ground.
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("mae:VIN", "mega:5V"),
                          self.wire("mae:GND", "mega:GND2"), self.wire("bd:GND", "mae:GND"),
                          self.wire("psu:V_POS", "mega:VIN"), self.wire("psu:V_NEG", "mega:GND3"),
                          self.wire("mega:5V", "mega:GND4")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("U4 Maestro 5V_OUT, which is on a part that nothing powers", f.text)
        # Q12: the Maestro's 5V_OUT on its own VSRV_NEG.
        f = self.pull_up([self.wire("r9:2", "mae:5V_OUT"), self.wire("psu:V_POS", "mae:VIN"),
                          self.wire("psu:V_NEG", "mae:GND"), self.wire("bd:GND", "mae:GND"),
                          self.wire("mae:5V_OUT", "mae:VSRV_NEG")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("U4 Maestro 5V_OUT, which is shorted to its own return", f.text)
        # S5: the Mega's 5V tied to the BD20's ground.
        f = self.pull_up([self.wire("r9:2", "mega:5V"), self.wire("bd:GND", "mega:GND1"),
                          self.wire("psu:V_POS", "mega:VIN"), self.wire("psu:V_NEG", "mega:GND2"),
                          self.wire("mega:5V", "bd:GND")])
        self.assertEqual(f.level, ce.WARN)
        self.assertIn("shorted", f.text)

    def test_part_file_that_does_not_say_which_input_feeds(self) -> None:
        dual = part("dual", [("VA", "power_in"), ("VB", "power_in"), ("5V", "power_out"), ("GND", "passive")])
        parts = dict(PARTS, dual=dual)
        data = {"schema_version": 1,
                "place": [{"id": "mega", "part": "board", "ref": "U1"}, {"id": "det", "part": "detector", "ref": "U2"},
                          {"id": "psu", "part": "psu", "ref": "PS1"}, {"id": "d", "title": "Dual", "part": "dual", "ref": "U9"},
                          {"id": "r1", "title": "Pull-up", "part": "resistor", "ref": "R1"}],
                "wires": [{"id": "W1", "from": "det:LOGIC", "to": "mega:D2"}, {"id": "W2", "from": "r1:1", "to": "mega:D2"},
                          {"id": "W3", "from": "r1:2", "to": "d:5V"}, {"id": "W4", "from": "psu:V_POS", "to": "d:VA"},
                          {"id": "W5", "from": "d:GND", "to": "det:GND"}]}
        w = cm.parse_wiring(system(), parts, [("t.toml", data)])
        found = [f for f in ce.run_erc(w) if f.rule == "pull-up"]
        self.assertEqual([f.level for f in found], [ce.WARN])
        self.assertIn("does not say which of VA, VB feeds it", found[0].text)


class PiHeaderTests(unittest.TestCase):
    """S60, D-267: nothing is wired to the Raspberry Pi's header pins. USB-A only to USB pins of other parts;
    USB-C power only from a Pi supply; FAN, J20 and RTC_BAT only to their own accessory parts."""

    def d267(self, wires, extra=()):
        return [f for f in ce.run_erc(self.wiring_of(wires, extra)) if f.rule == "D-267"]

    def wiring_of(self, wires, extra=()):
        parts = dict(PARTS, **PI_PARTS, **getattr(self, "more_parts", {}))
        places = [{"id": "pi", "part": "raspberry-pi-5", "ref": "U1"}, {"id": "pi4", "part": "raspberry-pi-4", "ref": "U2"},
                  {"id": "supply", "part": "raspberry-pi-psu-27w", "ref": "PS1"},
                  {"id": "cooler", "part": "raspberry-pi-cooler", "ref": "M1"},
                  {"id": "nvme", "part": "raspberry-pi-nvme-base", "ref": "U3"},
                  {"id": "bat", "part": "raspberry-pi-rtc-battery", "ref": "BT1"},
                  {"id": "mega", "part": "mega-like", "ref": "U4"}, {"id": "csb1", "part": "csb1-like", "ref": "U5"},
                  {"id": "psu", "part": "psu", "ref": "PS2"}, {"id": "multi", "part": "multi-supply", "ref": "PS3"},
                  {"id": "hub", "part": "hub-like", "ref": "U6"}, {"id": "buck", "part": "buck-usb", "ref": "U7"},
                  {"id": "supply2", "part": "raspberry-pi-psu-27w", "ref": "PS4"},
                  {"id": "charger", "part": "charger", "ref": "PS5"}, {"id": "charger2", "part": "charger-po", "ref": "PS6"}]
        places = [dict(p, title=p["id"]) for p in places + list(extra)]      # "pi" is not a device in system(): it needs a title
        data = {"schema_version": 1, "place": places,
                "wires": [{"id": f"W{i:03}", "from": a, "to": b} for i, (a, b) in enumerate(wires, 1)]}
        return cm.parse_wiring(system(), parts, [("bench.toml", data)])

    def assertError(self, wires, *names, extra=()):
        found = self.d267(wires, extra)
        self.assertTrue(found, wires)
        self.assertTrue(all(f.level == ce.ERROR for f in found))
        for name in names:
            self.assertTrue(any(name in f.text for f in found), (name, found))
        self.assertIn(ce.PI_HEADER_RULE, found[0].text)
        self.assertIn(ce.PI_RULE_DETAIL, found[0].text)

    def test_a_header_or_debug_uart_pin_is_an_error(self) -> None:
        for pin in ("GPIO2", "GND_H6", "UART_TX"):
            self.assertError([(f"pi:{pin}", "psu:V_POS")])
            self.assertEqual(self.d267([(f"pi:{pin}", "psu:V_POS")])[0].subject, "W001")

    def test_mega_ground_or_5v_into_the_pi_power_input_is_an_error(self) -> None:
        self.assertError([("mega:GND1", "pi:GND")], "mega")
        self.assertError([("mega:5V", "pi:PWR_IN")], "mega")
        self.assertError([("mega:D2", "pi:PWR_IN")], "mega")

    def test_csb1_track_output_into_the_pi_is_an_error(self) -> None:
        self.assertError([("csb1:TRACK_A_1", "pi:PWR_IN"), ("csb1:TRACK_A_2", "pi:GND")], "csb1")

    def test_a_pi_supply_is_allowed_and_nothing_else_on_its_net(self) -> None:
        self.assertFalse(self.d267([("supply:V_OUT", "pi:PWR_IN"), ("supply:GND", "pi:GND")]))
        # The Mega joined to the supply's ground is on the Pi's ground net: refused, naming the Mega.
        self.assertError([("supply:GND", "pi:GND"), ("supply:GND", "mega:GND1")], "mega")
        # A generic supply is not a Pi supply.
        self.assertError([("psu:V_POS", "pi:PWR_IN")], "psu")

    def test_fan_pins_only_to_a_cooler(self) -> None:
        self.assertFalse(self.d267([("cooler:FAN_5V", "pi:FAN_5V"), ("cooler:FAN_GND", "pi:FAN_GND")]))
        self.assertFalse(self.d267([("cooler:FAN_GND", "pi:FAN_GND"), ("supply:GND", "pi:GND")]))
        self.assertError([("mega:D2", "pi:FAN_5V")], "mega")
        self.assertError([("cooler:FAN_5V", "pi:GND")], "cooler")
        self.assertError([("supply:V_OUT", "pi:FAN_5V")], "supply")

    def test_pcie_pins_only_to_an_nvme_base(self) -> None:
        self.assertFalse(self.d267([("nvme:PCIE_5V", "pi:PCIE_5V_1")]))
        self.assertError([("mega:5V", "pi:PCIE_5V_1")], "mega")

    def test_rtc_battery_pin_only_to_an_rtc_battery(self) -> None:
        self.assertFalse(self.d267([("bat:BAT_POS", "pi:RTC_BAT")]))
        self.assertError([("psu:V_POS", "pi:RTC_BAT")], "psu")

    def test_usb_only_to_a_usb_pin_of_another_part(self) -> None:
        self.assertFalse(self.d267([("pi:USB_1", "mega:USB"), ("pi:USB_2", "csb1:USB")]))
        self.assertError([("pi:USB_1", "mega:D2")], "mega")
        self.assertError([("pi:USB_1", "pi:USB_2")])
        self.assertError([("pi:USB_1", "pi4:USB_1")], "pi4")

    def test_a_second_pi_model_is_a_pi_and_an_accessory_is_not(self) -> None:
        self.assertTrue(ce.is_pi_part("raspberry-pi-4"))
        for ident in ("raspberry-pi-psu-27w", "raspberry-pi-cooler", "raspberry-pi-nvme-base",
                      "raspberry-pi-rtc-battery", "rpi-cm5", "raspberry-pico", "raspberry-pi-fanless-case"):
            self.assertFalse(ce.is_pi_part(ident), ident)
        self.assertError([("pi4:GPIO2", "mega:D2")], "pi4")
        self.assertFalse(self.d267([("pi4:USB_1", "mega:USB")]))

    def test_the_connector_table_matches_the_part_file(self) -> None:
        # D-527: the pins in PI_CONNECTORS are the part file's USB_A, USB_C, FAN and J20 connectors, and RTC_BAT.
        import tomllib
        data = tomllib.loads((cm.PARTS_DIR / "raspberry-pi-5.toml").read_text(encoding="utf-8"))
        conns = {c["id"]: tuple(c["pins"]) for c in data["connectors"]}
        for conn in ("USB_A", "USB_C", "FAN", "J20"):
            self.assertEqual(conns[conn], ce.PI_CONNECTORS[conn], conn)
        self.assertIn("RTC_BAT", conns["OTHER"])
        self.assertEqual(set(conns["USB_A"] + conns["USB_C"]), set(ce.PI_USB_PINS))

    def test_power_pins_match_the_supply_port_pin_by_pin(self) -> None:
        # Round 2, P1: PWR_IN only from the plus pin of a dc drives port of about 5 V, GND only from its minus.
        self.assertError([("supply:GND", "pi:PWR_IN"), ("supply:V_OUT", "pi:GND")], "supply")
        self.assertError([("multi:V12", "pi:PWR_IN")], "multi")
        self.assertError([("multi:AC_L", "pi:PWR_IN")], "multi")
        self.assertError([("cooler:FAN_5V", "pi:FAN_GND"), ("cooler:FAN_GND", "pi:FAN_5V")], "cooler")
        self.assertError([("nvme:PCIE_5V", "pi:PCIE_GND_3")], "nvme")
        self.assertFalse(self.d267([("nvme:PCIE_GND", "pi:PCIE_GND_3")]))

    def test_a_correct_wire_does_not_clear_a_cross_connector_net(self) -> None:
        # Round 2, P2: a non-ground net touching two Pi connectors is ERROR, whatever else is right on it.
        wires = [("cooler:FAN_TACH", "pi:FAN_TACH"), ("supply:V_OUT", "cooler:FAN_TACH")]
        self.assertError(wires, "supply")
        self.assertError(wires + [("supply:V_OUT", "pi:PWR_IN")], "supply")
        self.assertError([("pi:PWR_IN", "pi:GND")])

    def test_unknown_lookalike_ids_are_an_error_and_picos_are_not(self) -> None:
        # Round 2, P3 (D-001): exact ids; a part that looks like a Pi but is in no table is a D-267 ERROR.
        found = self.d267([("cm5:GPIO2", "mega:D2")], [{"id": "cm5", "part": "rpi-cm5", "ref": "U8"}])
        self.assertEqual([(f.level, f.subject) for f in found], [(ce.ERROR, "cm5")])
        self.assertIn("add it to the right table", found[0].text)
        for ident in ("raspberry-pico", "rpi-pico", "raspberry-pi-pico-w", "rp2040-zero", "rpi-cm5"):
            self.assertEqual(ce.is_pi_lookalike(ident), ident == "rpi-cm5", ident)

    def test_a_second_violation_on_a_held_net_is_listed(self) -> None:
        # Round 2, P4: the net is checked even when a direct end is already bad.
        ends = lambda wires: ce.pi_header_ends(self.wiring_of(wires))
        one = ends([("mega:5V", "pi:PWR_IN")])
        two = ends([("mega:5V", "pi:PWR_IN"), ("csb1:TRACK_A_1", "mega:5V")])
        self.assertTrue(set(one) < set(two))
        self.assertTrue(any(other == ("csb1", "TRACK_A_1") for _, _, other in two))

    def test_usb_host_to_host_and_power_pins_are_refused(self) -> None:
        # Round 2, P5: a Pi USB-A port joins only a device port; hub downstream ports and VBUS pins are refused.
        self.assertFalse(self.d267([("pi:USB_1", "hub:USB_UP")]))
        self.assertError([("pi:USB_1", "hub:USB_DS_1")], "hub")
        self.assertError([("pi:USB_1", "hub:USB_UP"), ("hub:USB_DS_1", "pi:USB_2")], "hub")
        self.assertError([("pi:USB_1", "buck:USB_VBUS")], "buck")
        self.assertError([("pi:USB_1", "csb1:USB"), ("pi:USB_2", "mega:USB"), ("csb1:USB", "mega:USB")])

    def test_accessory_side_jumpers_are_refused(self) -> None:
        # Round 3, Z1: the accessory wired correctly, plus a jumper on the accessory side: two Pi conductors on one net.
        good = [("cooler:FAN_5V", "pi:FAN_5V"), ("cooler:FAN_PWM", "pi:FAN_PWM"), ("cooler:FAN_TACH", "pi:FAN_TACH"),
                ("nvme:PCIE_5V", "pi:PCIE_5V_1"), ("nvme:PCIE_RX_P", "pi:PCIE_RX_P"), ("nvme:PCIE_RX_N", "pi:PCIE_RX_N"),
                ("nvme:PCIE_PWR_EN", "pi:PCIE_PWR_EN")]
        self.assertFalse(self.d267(good))
        for jumper in (("cooler:FAN_5V", "cooler:FAN_TACH"), ("nvme:PCIE_5V", "nvme:PCIE_RX_P"),
                       ("cooler:FAN_PWM", "cooler:FAN_TACH"), ("nvme:PCIE_RX_P", "nvme:PCIE_RX_N"),
                       ("cooler:FAN_5V", "cooler:FAN_PWM"), ("nvme:PCIE_5V", "nvme:PCIE_PWR_EN")):
            self.assertError(good + [jumper])

    def test_bridged_pi_pins_are_one_conductor(self) -> None:
        # Round 3, Z1: an NVMe base with pins named like the Pi's stays allowed on both bridged 5 V pins.
        self.assertFalse(self.d267([("nvme:PCIE_5V_1", "pi:PCIE_5V_1"), ("nvme:PCIE_5V_2", "pi:PCIE_5V_2")]))

    def test_power_and_ground_from_one_supply_port(self) -> None:
        # Round 3, M1: PWR_IN and GND from the same part and the same drives port; one supply on PWR_IN.
        self.assertError([("supply:V_OUT", "pi:PWR_IN"), ("supply2:GND", "pi:GND")], "supply2")
        self.assertError([("supply:V_OUT", "pi:PWR_IN"), ("supply2:V_OUT", "pi:PWR_IN"), ("supply:GND", "pi:GND")])

    def test_lookalike_pattern_is_wide_and_leaves_pico_boards_out(self) -> None:
        # Round 3, M2.
        for ident in ("raspberry-pi5", "raspberrypi-4b", "compute-module-5", "raspberry-pi-ups-pico"):
            self.assertTrue(ce.is_pi_lookalike(ident), ident)
        for ident in ("raspberry-pico", "rpi-pico", "raspberry-pi-pico-w", "raspberrypi-pico2", "rp2040-zero"):
            self.assertFalse(ce.is_pi_lookalike(ident), ident)

    def test_a_supply_pin_on_usb_is_refused(self) -> None:
        # Round 3, M3: a power_out or drives-plus USB pin back-feeding a Pi USB-A port.
        self.assertError([("pi:USB_1", "charger:USB")], "charger")
        self.assertError([("pi:USB_1", "charger2:USB")], "charger2")

    def test_supply_minus_only_on_the_pi_ground(self) -> None:
        # Round 4, M1b: a supply's plus on PWR_IN needs its minus on the Pi's GND net and nowhere else.
        self.assertError([("supply:V_OUT", "pi:PWR_IN"), ("supply:GND", "csb1:TRACK_A_2"), ("pi:USB_1", "csb1:USB")],
                         "supply")
        self.assertError([("supply:V_OUT", "pi:PWR_IN"), ("supply:GND", "mega:5V")], "supply")
        self.assertError([("supply:GND", "pi:GND"), ("supply:V_OUT", "mega:5V")], "supply")
        self.assertFalse(self.d267([("supply:V_OUT", "pi:PWR_IN")]))        # minus unwired: harmless

    def test_a_pin_behind_a_bridge_chain_is_on_the_net(self) -> None:
        # Round 4, Z2: the full bridge closure, whatever build_nets does.
        self.assertFalse(self.d267([("nvme:PCIE_GND", "pi:PCIE_GND_3")]))
        self.assertError([("nvme:PCIE_GND", "pi:PCIE_GND_3"), ("nvme:M2_GND", "mega:5V")], "mega")

    def test_a_crossed_wire_on_one_conductor_is_allowed(self) -> None:
        # Round 4, minor: the per-wire check uses the union of the conductor's pins.
        self.assertFalse(self.d267([("nvme:PCIE_5V_2", "pi:PCIE_5V_1")]))

    def test_lookalike_ids_are_matched_in_any_case_and_with_underscores(self) -> None:
        for ident in ("Raspberry_Pi_5", "RPi-5", "raspi-5", "pi-5", "cm5", "rpi5"):
            self.assertTrue(ce.is_pi_lookalike(ident), ident)
        for ident in ("Raspberry_Pico", "RPi-Pico", "rp2040-zero"):
            self.assertFalse(ce.is_pi_lookalike(ident), ident)

    def round5(self, extra_parts, supplies=(), accessories=None):
        """Synthetic Pi supply and accessory parts for round 5, listed in the tables for this test only."""
        self.more_parts = {q.id: q for q in extra_parts}
        self.addCleanup(lambda: setattr(self, "more_parts", {}))
        for patcher in (mock.patch.object(ce, "PI_SUPPLY_IDS", ce.PI_SUPPLY_IDS | frozenset(supplies)),
                        mock.patch.dict(ce.PI_ACCESSORY_PINS, accessories or {})):
            patcher.start()
            self.addCleanup(patcher.stop)

    def place(self, *places):
        return [{"id": ident, "part": part_id, "ref": f"X{i}"} for i, (ident, part_id) in enumerate(places, 1)]

    def test_a_real_shaped_usb_c_supply_is_allowed(self) -> None:
        # Round 5, F1/F2: bridged VBUS pins and four bridged GND pins compare by conductor, not pin name.
        self.round5([part("psu-usbc", [("VBUS_A", "power_out"), ("VBUS_B", "power_out"), ("GND1", "passive"),
                                       ("GND2", "passive"), ("GND3", "passive"), ("GND4", "passive"), ("CC", "passive")],
                          bridges=[("VBUS_A", "VBUS_B"), ("GND1", "GND2"), ("GND2", "GND3"), ("GND3", "GND4")],
                          drives=[{"plus": "VBUS_A", "minus": "GND1", "volts": 5.1}])], supplies=["psu-usbc"])
        uc = self.place(("uc", "psu-usbc"))
        self.assertFalse(self.d267([("uc:VBUS_B", "pi:PWR_IN")], uc))
        full = [("uc:VBUS_B", "pi:PWR_IN"), ("uc:GND3", "pi:GND"), ("cooler:FAN_5V", "pi:FAN_5V"),
                ("cooler:FAN_GND", "pi:FAN_GND"), ("nvme:PCIE_5V", "pi:PCIE_5V_1"), ("bat:BAT_POS", "pi:RTC_BAT"),
                ("pi:USB_1", "csb1:USB")]
        self.assertFalse(self.d267(full, uc))
        self.assertError([("uc:VBUS_B", "pi:PWR_IN"), ("uc:GND4", "csb1:TRACK_A_2"), ("pi:USB_1", "csb1:USB")], "uc", extra=uc)

    def test_internal_sources_inside_listed_parts_count(self) -> None:
        # Round 5, T1: a source pin bridged inside a listed cooler, RTC battery or supply is checked.
        cooler = {pin: frozenset({pin}) for pin in ce.PI_CONNECTORS["FAN"]}
        self.round5([part("cooler-12", [("FAN_5V", "power_in"), ("FAN_GND", "passive"), ("V12", "power_out")],
                          bridges=[("FAN_5V", "V12")]),
                     part("cooler-9", [("FAN_5V", "power_in"), ("FAN_GND", "passive"), ("V9", "passive"), ("N9", "passive")],
                          bridges=[("FAN_GND", "V9")], drives=[{"plus": "V9", "minus": "N9", "volts": 9.0}]),
                     part("rtc-9v", [("BAT_POS", "passive"), ("BAT_NEG", "passive"), ("V9", "power_out")],
                          bridges=[("BAT_POS", "V9")], drives=[{"plus": "BAT_POS", "minus": "BAT_NEG", "volts": 3.0}]),
                     part("rtc-cell", [("BAT_POS", "passive"), ("BAT_NEG", "passive")],
                          drives=[{"plus": "BAT_POS", "minus": "BAT_NEG", "volts": 3.0}]),
                     part("psu-12", [("V_OUT", "power_out"), ("GND", "passive"), ("V12", "passive"), ("G12", "passive")],
                          bridges=[("V_OUT", "V12")], drives=[{"plus": "V_OUT", "minus": "GND", "volts": 5.1},
                                                              {"plus": "V12", "minus": "G12", "volts": 12.0}])],
                    supplies=["psu-12"],
                    accessories={"cooler-12": cooler, "cooler-9": cooler, "rtc-9v": {"RTC_BAT": frozenset({"BAT_POS"})},
                                 "rtc-cell": {"RTC_BAT": frozenset({"BAT_POS"})}})
        places = self.place(("c12", "cooler-12"), ("c9", "cooler-9"), ("r9", "rtc-9v"), ("rc", "rtc-cell"), ("p12", "psu-12"))
        self.assertTrue(self.d267([("c12:FAN_5V", "pi:FAN_5V")], places))
        self.assertTrue(self.d267([("c9:FAN_GND", "pi:FAN_GND"), ("c9:N9", "mega:5V")], places))
        self.assertTrue(self.d267([("r9:BAT_POS", "pi:RTC_BAT")], places))
        self.assertFalse(self.d267([("rc:BAT_POS", "pi:RTC_BAT")], places))
        self.assertTrue(self.d267([("p12:V_OUT", "pi:PWR_IN"), ("p12:GND", "pi:GND"), ("p12:G12", "mega:5V")], places))

    def test_every_port_of_a_supply_on_the_pi_is_checked(self) -> None:
        # Round 5, V2: the minus of every port whose plus is on PWR_IN; V1: a split rail's COM on the Pi GND.
        self.round5([part("psu-two", [("V_OUT", "power_out"), ("GND", "passive"), ("G2", "passive")],
                          drives=[{"plus": "V_OUT", "minus": "GND", "volts": 5.1}, {"plus": "V_OUT", "minus": "G2", "volts": 9.0}]),
                     part("psu-split", [("V5", "power_out"), ("COM", "passive"), ("VNEG", "passive")],
                          drives=[{"plus": "V5", "minus": "COM", "volts": 5.0}, {"plus": "COM", "minus": "VNEG", "volts": 5.0}])],
                    supplies=["psu-two", "psu-split"])
        two, split = self.place(("two", "psu-two")), self.place(("split", "psu-split"))
        self.assertError([("two:V_OUT", "pi:PWR_IN"), ("two:GND", "pi:GND"), ("two:G2", "mega:5V")], "two", extra=two)
        self.assertError([("split:V5", "pi:PWR_IN"), ("split:COM", "pi:GND"), ("split:VNEG", "mega:5V")], "split", extra=split)
        self.assertFalse(self.d267([("split:V5", "pi:PWR_IN"), ("split:COM", "pi:GND")], split))

    def test_one_port_pairs_pwr_in_and_gnd(self) -> None:
        # Round 6, R1: PWR_IN and GND from the plus and minus of one 5 V port, by conductor.
        self.round5([part("psu-dual", [("V5A", "power_out"), ("GNDA", "passive"), ("V5B", "power_out"), ("GNDB", "passive")],
                          drives=[{"plus": "V5A", "minus": "GNDA", "volts": 5.1}, {"plus": "V5B", "minus": "GNDB", "volts": 5.1}]),
                     part("psu-pm", [("VP", "power_out"), ("COM", "passive"), ("VN", "power_out")],
                          drives=[{"plus": "VP", "minus": "COM", "volts": 5.0}, {"plus": "COM", "minus": "VN", "volts": 5.0}]),
                     part("psu-stack", [("V10", "power_out"), ("MID", "passive"), ("GNDA", "passive")],
                          drives=[{"plus": "V10", "minus": "MID", "volts": 5.0}, {"plus": "MID", "minus": "GNDA", "volts": 5.0}])],
                    supplies=["psu-dual", "psu-pm", "psu-stack"])
        places = self.place(("dual", "psu-dual"), ("pm", "psu-pm"), ("stack", "psu-stack"))
        self.assertError([("dual:V5A", "pi:PWR_IN"), ("dual:GNDB", "pi:GND")], "dual", extra=places)
        self.assertError([("pm:VP", "pi:PWR_IN"), ("pm:VN", "pi:GND")], "pm", extra=places)
        self.assertError([("stack:V10", "pi:PWR_IN"), ("stack:GNDA", "pi:GND")], "stack", extra=places)
        self.assertFalse([f for f in self.d267([("dual:V5A", "pi:PWR_IN"), ("dual:GNDA", "pi:GND")], places)])

    def test_every_wired_supply_conductor_is_on_the_pi_ground(self) -> None:
        # Round 7: with a supply's plus on PWR_IN, every other wired conductor of it is the minus of a 5 V port
        # whose plus is on PWR_IN, on the Pi's GND net. Ron XVII's cases G1, G2, G4, G5, H1, H2 and H3b.
        cell = lambda plus, minus: {"plus": plus, "minus": minus, "volts": 5.0}
        self.round5([part("psu-pm", [("VP", "power_out"), ("COM", "passive"), ("VN", "power_out")],
                          drives=[cell("VP", "COM"), cell("COM", "VN")]),
                     part("psu-stack", [("V10", "power_out"), ("MID", "passive"), ("GNDA", "passive")],
                          drives=[cell("V10", "MID"), cell("MID", "GNDA")]),
                     part("psu-bstack", [("V5A", "power_out"), ("GNDA", "passive"), ("V5B", "power_out"), ("GNDB", "passive")],
                          bridges=[("GNDA", "V5B")], drives=[cell("V5A", "GNDA"), cell("V5B", "GNDB")]),
                     part("psu-x125", [("V5", "power_out"), ("G5", "passive"), ("V12", "power_out"), ("G12", "passive")],
                          bridges=[("G5", "V12")], drives=[cell("V5", "G5"), {"plus": "V12", "minus": "G12", "volts": 12.0}]),
                     part("psu-tri", [(n, "passive") for n in ("A", "AN", "B", "BN", "C", "CN")],
                          bridges=[("AN", "B"), ("BN", "C")], drives=[cell("A", "AN"), cell("B", "BN"), cell("C", "CN")])],
                    supplies=["psu-pm", "psu-stack", "psu-bstack", "psu-x125", "psu-tri"])
        places = self.place(("pm", "psu-pm"), ("stack", "psu-stack"), ("bstack", "psu-bstack"), ("x125", "psu-x125"),
                            ("tri", "psu-tri"))
        cases = {
            "G1": [("stack:V10", "pi:PWR_IN"), ("stack:GNDA", "mega:GND1"), ("pi:USB_1", "mega:USB")],
            "G2": [("pm:VP", "pi:PWR_IN"), ("pm:VN", "mega:GND1")],
            "G4": [("bstack:V5A", "pi:PWR_IN"), ("bstack:GNDB", "mega:GND1")],
            "G5": [("stack:V10", "pi:PWR_IN"), ("stack:GNDA", "csb1:TRACK_A_2")],
            "H1": [("x125:V5", "pi:PWR_IN"), ("x125:G12", "mega:GND1")],
            "H2": [("stack:V10", "pi:PWR_IN"), ("stack:GNDA", "hub:USB_UP"), ("mega:USB", "hub:USB_DS_1")],
            "H3b": [("tri:A", "pi:PWR_IN"), ("tri:AN", "pi:GND"), ("tri:CN", "mega:GND1")],
            # Round 8: a supply on the Pi ground alone is checked the same way.
            "J1": [("tri:AN", "pi:GND"), ("tri:CN", "mega:GND1"), ("pi:USB_1", "mega:USB")],
            "J1b": [("tri:AN", "pi:GND"), ("tri:CN", "csb1:TRACK_A_2"), ("pi:USB_1", "csb1:USB")],
            "J1c": [("cooler:FAN_GND", "pi:FAN_GND"), ("tri:AN", "cooler:FAN_GND"), ("tri:CN", "mega:GND1")],
            "J5": [("tri:BN", "pi:GND"), ("tri:A", "mega:GND1")],
            "J7": [("bstack:GNDB", "pi:GND"), ("bstack:V5A", "mega:GND1")],
            "J7b": [("bstack:GNDB", "pi:GND"), ("bstack:V5A", "mega:5V")],
            "J8": [("pm:VN", "pi:GND"), ("pm:VP", "mega:GND1")],
            "J8h": [("pm:VN", "pi:GND"), ("pm:VP", "mega:GND1"), ("pi:USB_1", "hub:USB_UP"), ("mega:USB", "hub:USB_DS_1")],
        }
        for name, wires in cases.items():
            with self.subTest(name):
                self.assertError(wires, extra=places)
        self.assertFalse(self.d267([("tri:A", "pi:PWR_IN"), ("tri:AN", "pi:GND")], places))
        self.assertFalse(self.d267([("tri:AN", "pi:GND")], places))         # a minus alone, its plus unwired
        self.assertFalse(self.d267([("bstack:V5A", "pi:PWR_IN"), ("bstack:GNDA", "pi:GND")], places))

    def test_an_rtc_battery_minus_wired_anywhere_is_refused(self) -> None:
        # Round 6, R2: BAT_POS on RTC_BAT; BAT_NEG on the Mega's 5 V or the track output is refused.
        self.assertFalse(self.d267([("bat:BAT_POS", "pi:RTC_BAT")]))
        self.assertError([("bat:BAT_POS", "pi:RTC_BAT"), ("bat:BAT_NEG", "mega:5V")], "bat")
        self.assertError([("bat:BAT_POS", "pi:RTC_BAT"), ("bat:BAT_NEG", "csb1:TRACK_A_2")], "bat")

    def test_bridged_vbus_pins_side_by_side_are_one_supply(self) -> None:
        # Round 6, optional: four bridged VBUS pins on PWR_IN are one conductor, one finding at most.
        self.round5([part("psu-vbus4", [("VB1", "power_out"), ("VB2", "passive"), ("VB3", "passive"), ("VB4", "passive"),
                                        ("GND", "passive")], bridges=[("VB1", "VB2"), ("VB2", "VB3"), ("VB3", "VB4")],
                          drives=[{"plus": "VB1", "minus": "GND", "volts": 5.1}])], supplies=["psu-vbus4"])
        places = self.place(("v4", "psu-vbus4"))
        self.assertFalse(self.d267([(f"v4:VB{i}", "pi:PWR_IN") for i in range(1, 5)] + [("v4:GND", "pi:GND")], places))

    def test_two_violations_never_share_a_key(self) -> None:
        # Round 5, editor masking: each violation has its own key, so the editor sees a second one.
        ends = ce.pi_header_ends(self.wiring_of([("supply:V_OUT", "pi:PWR_IN"), ("supply:GND", "csb1:TRACK_A_2"),
                                                 ("mega:5V", "pi:FAN_5V")]))
        self.assertEqual(len(ends), len(set(ends)))
        self.assertTrue(any(other == ("supply", "GND") for _, _, other in ends))
        self.assertTrue(any(other == ("mega", "5V") for _, _, other in ends))

    def test_same_wording_as_the_inventory_rule(self) -> None:
        from services.pi_services import kitt_inventory as ki
        self.assertEqual(ce.PI_HEADER_RULE, ki.PI_HEADER_RULE)


class PiUsbGroundTests(unittest.TestCase):
    """D-267: a device on a Pi USB port shares the Pi's ground through the cable unless an isolator is between.
    Real part files (Pi 5, Mega, CSB1, hub, DC supply); the isolator and the tri-cell supply are synthetic."""

    def d267(self, wires, isolated=False):
        parts = dict(cm.load_parts())
        parts["adafruit-usb-isolator-2107"] = part("adafruit-usb-isolator-2107", [("USB_UP", "passive"), ("USB_DS", "passive")])
        parts["tri"] = part("tri", [(n, "passive") for n in ("A", "AN", "B", "BN", "C", "CN")],
                            bridges=[("AN", "B"), ("BN", "C")],
                            drives=[{"plus": p, "minus": m, "volts": 5.0} for p, m in (("A", "AN"), ("B", "BN"), ("C", "CN"))])
        parts["raspberry-pi-psu-27w"] = part("raspberry-pi-psu-27w", [("V_OUT", "power_out"), ("GND", "passive")],
                                             drives=[{"plus": "V_OUT", "minus": "GND", "volts": 5.1}])
        parts["charger"] = part("charger", [("USB", "power_out"), ("GND", "passive")])
        parts["charger-b"] = part("charger-b", [("USB", "passive"), ("VOUT", "power_out"), ("GND", "passive")],
                                  bridges=[("USB", "VOUT")])
        parts["dual"] = part("dual", [("V5A", "power_out"), ("GNDA", "passive"), ("V5B", "power_out"), ("GNDB", "passive")],
                             drives=[{"plus": "V5A", "minus": "GNDA", "volts": 5.1}, {"plus": "V5B", "minus": "GNDB", "volts": 5.1}])
        names = {"chgb": "charger-b", "dual": "dual", "chg": "charger", "sup": "raspberry-pi-psu-27w", "pi": "raspberry-pi-5", "m": "arduino-mega-2560", "c": "ex-csb1", "hub": "usb-hub-genesys-0610",
                 "dc": "psu-dc", "tri": "tri", "iso1": "adafruit-usb-isolator-2107", "iso2": "adafruit-usb-isolator-2107"}
        places = [{"id": ident, "part": part_id, "ref": f"U{i}", "title": ident} for i, (ident, part_id) in enumerate(names.items(), 1)]
        if isolated:
            wires = [w for w in wires if w not in (("pi:USB_3", "m:USB"), ("pi:USB_1", "c:USB"))]
            wires += [("pi:USB_3", "iso1:USB_UP"), ("iso1:USB_DS", "m:USB"), ("pi:USB_1", "iso2:USB_UP"), ("iso2:USB_DS", "c:USB")]
        data = {"schema_version": 1, "place": places,
                "wires": [{"id": f"W{i:03}", "from": a, "to": b} for i, (a, b) in enumerate(wires, 1)]}
        return [f for f in ce.run_erc(cm.parse_wiring(system(), parts, [("bench.toml", data)])) if f.rule == "D-267"]

    MU, CU = [("pi:USB_3", "m:USB")], [("pi:USB_1", "c:USB")]
    CASES = {
        "X1": [("dc:V_POS", "m:GND1"), ("dc:V_NEG", "c:PWR_IN_NEG")] + MU + CU,
        "X1h": [("dc:V_POS", "m:GND1"), ("dc:V_NEG", "c:PWR_IN_NEG"), ("pi:USB_2", "hub:USB_UP"), ("hub:USB_DS_1", "m:USB")] + CU,
        "X2": [("sup:V_OUT", "m:GND1"), ("sup:GND", "c:PWR_IN_NEG")] + MU + CU,
        "X4": [("tri:AN", "m:GND1"), ("tri:CN", "c:PWR_IN_NEG")] + MU + CU,
        "X5": [("dc:V_POS", "c:PWR_IN_POS"), ("dc:V_NEG", "c:PWR_IN_NEG"), ("c:TRACK_A_2", "m:GND1")] + MU + CU,
    }

    def test_a_short_through_the_usb_grounds_is_an_error(self) -> None:
        for name, wires in self.CASES.items():
            with self.subTest(name):
                found = self.d267(wires)
                self.assertTrue(found and all(f.level == ce.ERROR for f in found), found)
                self.assertTrue(any("USB cable" in f.text for f in found), found)

    def test_an_isolator_separates_the_grounds(self) -> None:
        for name in ("X1", "X4", "X5"):
            with self.subTest(name):
                self.assertFalse(self.d267(self.CASES[name], isolated=True))

    def test_a_supply_powering_a_usb_device_is_allowed(self) -> None:
        self.assertFalse(self.d267([("dc:V_POS", "m:VIN"), ("dc:V_NEG", "m:GND1")] + self.MU))
        self.assertFalse(self.d267([("dc:V_POS", "c:PWR_IN_POS"), ("dc:V_NEG", "c:PWR_IN_NEG")] + self.CU))

    def test_a_power_source_on_a_hub_port_is_an_error(self) -> None:
        # A charger on a hub's downstream port, the hub on a Pi port, can back-feed 5 V into the Pi.
        hub = [("pi:USB_2", "hub:USB_UP")]
        found = self.d267(hub + [("chg:USB", "hub:USB_DS_2")])
        self.assertTrue(found and all(f.level == ce.ERROR for f in found), found)
        self.assertFalse(self.d267(hub + [("m:USB", "hub:USB_DS_2")]))

    def test_any_power_source_on_a_usb_net_of_the_path_is_an_error(self) -> None:
        # #251 review, U1: every USB net the path visits, by conductor (Ron XVII's B1, B2, B4, B6, B9).
        hub, hubm = [("pi:USB_2", "hub:USB_UP")], [("pi:USB_2", "hub:USB_UP"), ("hub:USB_DS_1", "m:USB")]
        cases = {"B1": hub + [("sup:V_OUT", "hub:USB_DS_2")], "B2": hub + [("dc:V_POS", "hub:USB_DS_2")],
                 "B4": hub + [("chgb:USB", "hub:USB_DS_2")], "B6": hubm + [("dc:V_POS", "m:USB")],
                 "B9": hub + [("m:5V", "hub:USB_DS_2")]}
        for name, wires in cases.items():
            with self.subTest(name):
                found = self.d267(wires)
                self.assertTrue(found and all(f.level == ce.ERROR for f in found), found)
                self.assertTrue(any("USB_2" in f.text and "back-feed" in f.text for f in found), found)

    def test_two_conductors_count_only_when_the_ports_join_them(self) -> None:
        # #251 review, U2: Ron XVII's R1 (ruled 0 in #243) and A2 read 0; X4 (stacked cells) stays ERROR.
        with mock.patch.object(ce, "PI_SUPPLY_IDS", ce.PI_SUPPLY_IDS | {"dual"}):
            self.assertFalse(self.d267([("dual:V5A", "pi:PWR_IN"), ("dual:GNDA", "pi:GND"), ("dual:GNDB", "pi:GND")]))
        self.assertFalse(self.d267([("dual:V5A", "m:VIN"), ("dual:GNDA", "m:GND1"), ("dual:V5B", "c:PWR_IN_POS"),
                                    ("dual:GNDB", "c:PWR_IN_NEG")] + self.MU + self.CU))
        self.assertTrue(self.d267(self.CASES["X4"]))

    def test_usb_findings_have_their_own_key(self) -> None:
        # #251 review, U3: a #243 supply finding with no USB wired is not reworded as a USB ground finding.
        with mock.patch.object(ce, "PI_SUPPLY_IDS", ce.PI_SUPPLY_IDS | {"dual"}):
            found = self.d267([("dual:V5A", "pi:PWR_IN"), ("dual:GNDB", "pi:GND")])
        self.assertTrue(found)
        self.assertFalse([f for f in found if "USB cable" in f.text])

    def test_usb_ground_findings_only_for_tied_places(self) -> None:
        # #251 review round 2: N1, no USB wired, no USB finding; M1, the port comes from the tied hit.
        usb = lambda found: [f for f in found if "USB cable" in f.text]
        n1 = self.d267([("dc:V_POS", "pi:GND"), ("dc:V_NEG", "pi:GND_H6")])
        self.assertTrue(n1)
        self.assertFalse(usb(n1))
        m1 = usb(self.d267([("dc:V_POS", "pi:GND"), ("dc:V_NEG", "c:OLED_GND"), ("pi:USB_3", "m:USB"), ("pi:USB_1", "c:USB")]))
        self.assertEqual(len(m1), 1, m1)
        self.assertIn("pi:USB_1", m1[0].text)

    def test_one_back_feed_finding_per_conductor(self) -> None:
        found = [f for f in self.d267([("pi:USB_2", "hub:USB_UP"), ("m:5V", "hub:USB_DS_2")]) if "back-feed" in f.text]
        self.assertEqual(len(found), 1, found)

    def test_the_usb_path_stops_at_an_isolator_and_passes_a_hub(self) -> None:
        w = cm.parse_wiring(system(), dict(cm.load_parts(), **{
            "adafruit-usb-isolator-2107": part("adafruit-usb-isolator-2107", [("USB_UP", "passive"), ("USB_DS", "passive")])}),
            [("bench.toml", {"schema_version": 1, "place": [
                {"id": "pi", "part": "raspberry-pi-5", "ref": "U1", "title": "pi"},
                {"id": "hub", "part": "usb-hub-genesys-0610", "ref": "U2", "title": "hub"},
                {"id": "m", "part": "arduino-mega-2560", "ref": "U3", "title": "m"},
                {"id": "iso", "part": "adafruit-usb-isolator-2107", "ref": "U4", "title": "iso"},
                {"id": "c", "part": "ex-csb1", "ref": "U5", "title": "c"}],
                "wires": [{"id": "W1", "from": "pi:USB_1", "to": "hub:USB_UP"}, {"id": "W2", "from": "hub:USB_DS_1", "to": "m:USB"},
                          {"id": "W3", "from": "pi:USB_2", "to": "iso:USB_UP"}, {"id": "W4", "from": "iso:USB_DS", "to": "c:USB"}]})])
        self.assertEqual(sorted(ce.usb_tied_places(w, "pi")), ["hub", "m"])


class RealFileTests(unittest.TestCase):
    def test_test_track_wiring(self) -> None:
        w = cm.load_wiring()
        self.assertIn("test-track.toml", w.files)
        findings = ce.run_erc(w)
        self.assertFalse([f for f in findings if f.level == ce.ERROR], findings)
        self.assertTrue(all(wire.status in (ls.PLACEHOLDER, cm.PLANNED) for wire in w.wires))     # none is known
        # The Mega is placed, with the BD20 and track-power lamp wires (salvaged from PRs 96 and 98).
        self.assertIn("mega", w.places)
        self.assertEqual(w.places["mega"].pullups, ("D24",))

    def test_salvaged_wires_are_there(self) -> None:
        # PR 96's BD20 wires and PR 98's track-power lamp, salvaged in PR 260.
        w = cm.load_wiring()
        ends = {(x.a[0] + ":" + x.a[1], x.b[0] + ":" + x.b[1]) for x in w.wires}
        self.assertIn(("bd20:LOGIC", "mega:D24"), ends)
        self.assertIn(("bd20:GND", "mega:GND1"), ends)
        for pin, colour in (("D33", "green"), ("D32", "red"), ("D31", "yellow")):
            self.assertIn(("mega:" + pin, f"lamp_r_{colour}:1"), ends)
            self.assertIn((f"lamp_r_{colour}:2", f"lamp_led_{colour}:A"), ends)
            self.assertEqual(w.places[f"lamp_r_{colour}"].ohms, 220.0)

    def test_left_out_items_stay_out(self) -> None:
        # Left out of PR 260 by later decisions: the Grove reader (D-341), the temperature bar on Mega
        # pins (D-429), the planned Mega supply's place (Q-132), and any wire to the Mega's D17 or D2 to D11.
        w = cm.load_wiring()
        self.assertFalse({"rfid", "psu_mega"} & set(w.places))
        self.assertFalse([p for p in w.places if p.startswith("bar_")])
        self.assertFalse([p for p in w.places.values() if p.part == "grove-rfid-125khz"])
        banned = {"D17"} | {f"D{n}" for n in range(2, 12)}
        pins = {r[1] for x in w.wires for r in (x.a, x.b) if r[0] == "mega"}
        self.assertFalse(pins & banned, pins)
        self.assertNotIn("D17", w.places["mega"].pullups)

    def test_command_line(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            status = ce.main(["--nets"])
        self.assertIn("TRACK_A_2", out.getvalue())
        # 1 exactly when an ERROR is listed (the inventory cross-checks run on the real files too).
        self.assertEqual(status, 1 if "== ERROR" in out.getvalue() else 0)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(ce.main(["--system", "/nonexistent/kitt.toml"]), 2)


class VoltageDomainTests(unittest.TestCase):
    """D-612 N6 (SAFETY): a conductor joining two voltage domains is an ERROR naming both; an input pin whose
    part file does not say what it takes reads CANNOT CHECK, never a silent pass."""

    PARTS = dict(PARTS, psu=part("psu", [("V_POS", "power_out"), ("V_NEG", "passive")],
                                 drives=[{"plus": "V_POS", "minus": "V_NEG", "kind": "dc"}]),   # at its supply_v
                 rated=cm.parse_part({"id": "rated", "title": "rated", "pins": [
        {"name": "VIN", "type": "power_in", "v_max": 12.0}, {"name": "GND", "type": "passive"}]}, "rated"))

    def findings(self, wires, data=None):
        from tests.unit import test_cirkitt_checks as load_bench
        system = ls.parse_system(data if data is not None else load_bench.bench())   # mains -> 12 V psu -> ...
        places = [{"id": "mains", "part": "rail", "ref": "X1"}, {"id": "psu", "part": "psu", "ref": "PS1"},
                  {"id": "csb1", "part": "booster", "ref": "U1"}, {"id": "mega", "part": "rated", "ref": "U2"},
                  {"id": "bare", "title": "Bare board", "part": "board", "ref": "U3"},
                  {"id": "reg", "title": "Regulator", "part": "reg", "ref": "U4"}]
        data = {"schema_version": 1, "place": places,
                "wires": [dict(zip(("id", "from", "to"), w[:3]), **(w[3] if len(w) > 3 else {})) for w in wires]}
        found = ce.check_domains(cm.parse_wiring(system, self.PARTS, [("bench.toml", data)]))
        return [(f.level, f.text) for f in found]

    def test_mains_on_a_low_voltage_input_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "mega:VIN")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("mains", text)
        self.assertIn("rated up to 12 V", text)

    def test_two_dc_supplies_of_different_voltages_are_an_error(self) -> None:
        (level, text), = self.findings([("W1", "psu:V_POS", "reg:5V")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("12 V DC", text)
        self.assertIn("5 V DC", text)

    def test_dcc_joined_to_dc_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "csb1:T1", "psu:V_POS")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("DCC", text)
        self.assertIn("12 V DC", text)

    def test_a_low_voltage_wire_tagged_mains_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "psu:V_POS", "mega:VIN", {"link": "mains -> psu"})])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("mains", text)
        self.assertIn("12 V DC", text)

    def test_a_pin_the_part_file_does_not_rate_cannot_be_checked(self) -> None:
        (level, text), = self.findings([("W1", "psu:V_POS", "bare:VIN")])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("does not say what voltage pin VIN takes", text)

    def test_a_rated_input_on_its_own_voltage_passes(self) -> None:
        self.assertEqual([lv for lv, _t in self.findings([("W1", "psu:V_POS", "mega:VIN")])], [ce.OK])
        (level, text), = self.findings([("W1", "reg:5V", "mega:VIN")])
        self.assertEqual(level, ce.OK)

    def test_the_rule_is_part_of_run_erc(self) -> None:
        from tests.unit import test_cirkitt_checks as load_bench
        w = cm.parse_wiring(ls.parse_system(load_bench.bench()), self.PARTS, [("bench.toml", {
            "schema_version": 1, "place": [{"id": "mains", "part": "rail", "ref": "X1"},
                                           {"id": "mega", "part": "rated", "ref": "U2"}],
            "wires": [{"id": "W1", "from": "mains:RAIL", "to": "mega:VIN"}]})])
        self.assertIn(ce.ERROR, levels(ce.run_erc(w), ce.DOMAIN_RULE))


class MainsEveryPinTests(unittest.TestCase):
    """#261 review M1, M4, M5."""

    PARTS = dict(VoltageDomainTests.PARTS,
                 rated=cm.parse_part({"id": "rated", "title": "rated", "pins": [
                     {"name": "VIN", "type": "power_in", "v_max": 12.0}, {"name": "GND", "type": "passive"},
                     {"name": "OUT", "type": "output"}]}, "rated"),
                 loadrail=cm.parse_part({"id": "loadrail", "title": "loadrail", "pins": [
                     {"name": "R1", "type": "passive"}, {"name": "R2", "type": "passive"}],
                     "loads": [{"plus": "R1", "minus": "R2", "kind": "dcc"}]}, "loadrail"))

    def findings(self, wires, data=None):
        from tests.unit import test_cirkitt_checks as load_bench
        system = ls.parse_system(data if data is not None else load_bench.bench())
        places = [{"id": "mains", "part": "rail", "ref": "X1"}, {"id": "csb1", "part": "booster", "ref": "U1"},
                  {"id": "mega", "part": "rated", "ref": "U2"}, {"id": "bare", "title": "Bare", "part": "board", "ref": "U3"},
                  {"id": "r1", "title": "Resistor", "part": "resistor", "ref": "R1"},
                  {"id": "det", "title": "Detector", "part": "detector", "ref": "U5"},
                  {"id": "lr", "title": "Rail", "part": "loadrail", "ref": "TR1"}]
        data = {"schema_version": 1, "place": places,
                "wires": [dict(zip(("id", "from", "to"), w[:3]), **(w[3] if len(w) > 3 else {})) for w in wires]}
        return [(f.level, f.text) for f in ce.check_domains(cm.parse_wiring(system, self.PARTS, [("bench.toml", data)]))]

    def test_m1_mains_on_a_return_pin_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "mega:GND")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("rated up to 12 V", text)

    def test_m1_mains_on_an_output_pin_is_an_error(self) -> None:
        (level, _text), = self.findings([("W1", "mains:RAIL", "mega:OUT")])
        self.assertEqual(level, ce.ERROR)

    def test_m1_mains_on_a_low_voltage_rail_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "lr:R1")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("low-voltage load", text)

    def test_m1_mains_on_an_unrated_terminal_cannot_be_checked(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "r1:1")])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("does not say", text)

    def test_m4_a_dc_link_with_no_voltage_cannot_be_checked(self) -> None:
        from tests.unit import test_cirkitt_checks as load_bench
        data = load_bench.bench()
        del data["devices"][1]["supply_v"]                       # psu: no supply_v
        data["links"] = data["links"][1:]                        # and not on mains
        (level, text), = self.findings([("W1", "r1:1", "bare:VIN", {"link": "psu -> csb1"})], data)
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("needs its voltage", text)

    def test_m5_dcc_is_checked_against_every_pin_it_reaches(self) -> None:
        (level, text), = self.findings([("W1", "csb1:T1", "r1:1")])
        self.assertEqual(level, ce.CANNOT)                       # a passive terminal with no rating
        self.assertIn("pin 1", text)
        self.assertEqual([lv for lv, _t in self.findings([("W1", "csb1:T1", "det:SENSE_IN")])], [ce.CANNOT, ce.CANNOT])   # R6-N1: an unrated sense loop is judged


class Round3Tests(unittest.TestCase):
    """#261 round 3 (Ron XXI): F1, F2, F3, F4, F6, F7, V-N1."""

    def pp(ident, pins, **extra):
        return cm.parse_part({"id": ident, "title": ident, "pins": [dict(name=n, type=t, **({"v_max": v} if v else {}))
                                                                     for n, t, v in pins], **extra}, ident)
    PARTS = dict(MainsEveryPinTests.PARTS,
                 psuac=pp("psuac", [("AC_L", "power_in", 264.0), ("V_POS", "power_out", None), ("V_NEG", "passive", None)],
                          drives=[{"plus": "V_POS", "minus": "V_NEG", "kind": "dc", "volts": 12.0}]),
                 relay=pp("relay", [("COIL", "power_in", 5.0), ("COM", "passive", 250.0), ("NO", "passive", 250.0)]),
                 boost18=pp("boost18", [("T1", "power_out", None), ("T2", "power_out", None)],
                            drives=[{"plus": "T1", "minus": "T2", "kind": "dcc", "volts": 18.0}]),
                 dcload=pp("dcload", [("PIN", "power_in", 25.0), ("NEG", "passive", None)],
                           loads=[{"plus": "PIN", "minus": "NEG"}]),
                 trackrail=pp("trackrail", [("R1", "passive", None), ("R2", "passive", None)],
                              loads=[{"plus": "R1", "minus": "R2"}]))
    del pp

    def bench(self, extra_devices=(), extra_links=()):
        from tests.unit import test_cirkitt_checks as load_bench
        data = load_bench.bench()
        data["devices"] += [load_bench.device(i, k, 540 + 80 * n) for n, (i, k) in enumerate(extra_devices)]
        data["links"] += [load_bench.link(*l[:2], **(l[2] if len(l) > 2 else {})) for l in extra_links]
        return data

    def findings(self, wires, data=None, places=()):
        system = ls.parse_system(data if data is not None else self.bench())
        base = [{"id": "mains", "part": "rail", "ref": "X1"}, {"id": "psu", "part": "psu", "ref": "PS1"},
                {"id": "mega", "part": "rated", "ref": "U2"}, {"id": "csb1", "part": "booster", "ref": "U1"}]
        doc = {"schema_version": 1, "place": base + list(places),
               "wires": [dict(zip(("id", "from", "to"), w[:3]), **(w[3] if len(w) > 3 else {})) for w in wires]}
        return [(f.level, f.text) for f in ce.check_domains(cm.parse_wiring(system, self.PARTS, [("bench.toml", doc)]))]

    def test_f1_mains_on_a_psu_minus_pin_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "psu:V_NEG")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("low-voltage source", text)

    def test_f2_mains_on_a_mains_rated_ac_input_is_not_an_error(self) -> None:
        (level, _text), = self.findings([("W1", "mains:RAIL", "p2:AC_L")], places=[{"id": "p2", "title": "PSU2", "part": "psuac", "ref": "PS2"}])
        self.assertEqual(level, ce.CANNOT)

    def test_f3_a_relay_coil_is_not_on_mains(self) -> None:
        data = self.bench([("relay", "controller")], [("mains", "relay"), ("relay", "lamp"), ("mega", "relay", {"kind": "logic"})])
        relay = [{"id": "relay", "part": "relay", "ref": "K1"}]
        levels_ = [lv for lv, _t in self.findings([("W1", "mega:OUT", "relay:COIL"), ("W2", "mains:RAIL", "relay:COM")],
                                                  data, relay)]
        self.assertNotIn(ce.ERROR, levels_)
        system = ls.parse_system(data)
        self.assertEqual(ce.cc.mains_reason(system, next(l for l in system.links if l.src == "mega" and l.dst == "relay")), "")
        (level, _t), = self.findings([("W1", "mains:RAIL", "relay:COIL")], data, relay)         # mains onto the coil
        self.assertEqual(level, ce.ERROR)

    def test_f4_a_pin_of_an_unsure_device_has_a_domain(self) -> None:
        data = self.bench([("strip", "power")], [("mains", "strip", {"net": "ac"}), ("strip", "lamp", {"net": "dc"})])
        (level, text), = self.findings([("W1", "strip:RAIL", "mega:VIN")], data, [{"id": "strip", "part": "rail", "ref": "X2"}])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("downstream of mains", text)

    def test_vn1_f7_dcc_onto_a_dc_loads_input_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "b2:T1", "dl:PIN")], places=[{"id": "b2", "title": "Booster2", "part": "boost18", "ref": "U8"},
                                                                          {"id": "dl", "title": "DC load", "part": "dcload", "ref": "U9"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("DC input", text)

    def test_f6_dcc_onto_a_track_rail_passes(self) -> None:
        found = self.findings([("W1", "csb1:T1", "track:R1")], places=[{"id": "track", "part": "trackrail", "ref": "TR1"}])
        self.assertEqual([lv for lv, _t in found], [ce.OK])


def _pp(ident, pins, **extra):
    return cm.parse_part({"id": ident, "title": ident, "pins": [dict(name=n, type=t, **({"v_max": v} if v else {}))
                                                                 for n, t, v in pins], **extra}, ident)


class Round4Tests(unittest.TestCase):
    """#261 round 4 (Ron XXI): R3-N1, R3-N2, R3-N4, V3-N1, and the round 3 mutant survivors."""

    PARTS = dict(Round3Tests.PARTS,
                 coilonly=_pp("coilonly", [("COIL", "power_in", 5.0), ("COM", "passive", None)]),
                 p132=_pp("p132", [("PIN", "power_in", ce.MAINS_RATED_V), ("NEG", "passive", None)]),
                 p131=_pp("p131", [("PIN", "power_in", ce.MAINS_RATED_V - 0.1), ("NEG", "passive", None)]),
                 p35=_pp("p35", [("PIN", "power_in", 35.0), ("NEG", "passive", None)]),
                 dctrack=_pp("dctrack", [("R1", "passive", None), ("R2", "passive", None)],
                             loads=[{"plus": "R1", "minus": "R2", "kind": "dc"}]))
    bench = Round3Tests.bench
    findings = Round3Tests.findings

    def unrated_psu(self):
        data = self.bench()
        del data["devices"][1]["supply_v"]               # psu: supply_a only, fed from mains: the doubt starts there
        data["links"].append({"from": "psu", "to": "mega", "kind": "power", "name": "p", "label": "p",
                              "status": "known", "net": "dc"})              # the Mega behind it (R4-N3)
        return data

    def test_r3n1_mains_onto_a_device_behind_an_unrated_supply_is_still_an_error(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "mega:VIN")], self.unrated_psu())
        self.assertEqual(level, ce.ERROR)
        self.assertIn("rated up to 12 V", text)

    def test_r3n2_the_unknown_row_names_the_supply_to_fix(self) -> None:
        (level, text), = self.findings([("W1", "psu:V_POS", "mega:VIN")], self.unrated_psu())
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("PSU: its output voltage (supply_v)", text)
        self.assertNotIn("volts on the link", text)

    def test_v3n1_mains_onto_an_unrated_pin_of_a_mixed_mains_side_part_is_not_ok(self) -> None:
        data = self.bench([("relay", "controller")], [("mains", "relay"), ("relay", "lamp")])
        found = self.findings([("W1", "mains:RAIL", "relay:COIL")], data, [{"id": "relay", "part": "coilonly", "ref": "K1"}])
        self.assertTrue(found)
        self.assertNotIn(ce.OK, [lv for lv, _t in found])

    def test_r3n4_mains_rated_means_132_v(self) -> None:
        for part, want in (("p132", ce.CANNOT), ("p131", ce.ERROR), ("p35", ce.ERROR)):
            (level, text), = self.findings([("W1", "mains:RAIL", "x:PIN")], places=[{"id": "x", "title": "X", "part": part, "ref": "U9"}])
            self.assertEqual(level, want, part)
            if part == "p132":
                self.assertIn(f"rated {ce.MAINS_RATED_V:g} V in part file p132; whether it takes mains is not checked here", text)   # S6

    def test_mains_pins_split(self) -> None:
        self.assertEqual(ce.mains_pins(_pp("a", [("COIL", "power_in", 5.0), ("COM", "passive", ce.MAINS_RATED_V)])), ["COM"])
        self.assertEqual(ce.mains_pins(_pp("b", [("L", "passive", 250.0), ("N", "passive", None)])), ["L", "N"])

    def test_an_unstated_loads_kind_off_a_track_is_dc(self) -> None:
        (level, text), = self.findings([("W1", "csb1:T1", "lamp:R1")], places=[{"id": "lamp", "part": "trackrail", "ref": "L1"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("kind not stated: taken as DC", text)

    def test_a_stated_loads_kind_is_used_even_on_a_track(self) -> None:
        self.assertTrue(self.PARTS["dctrack"].loads[0].kind_stated)
        self.assertFalse(self.PARTS["trackrail"].loads[0].kind_stated)
        (level, text), = self.findings([("W1", "csb1:T1", "track:R1")], places=[{"id": "track", "part": "dctrack", "ref": "TR1"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("is a DC input (part file dctrack, [[loads]])", text)

    def test_a_logic_link_tagged_dc_into_a_mains_device_is_mains(self) -> None:
        data = self.bench([("relay", "controller")], [("mains", "relay"), ("mega", "relay", {"kind": "logic", "net": "dc"})])
        system = ls.parse_system(data)
        link = next(l for l in system.links if l.src == "mega" and l.dst == "relay")
        self.assertNotEqual(ce.cc.mains_reason(system, link), "")


class Round5Tests(unittest.TestCase):
    """#261 round 5 (Ron XXI): R4-N1, V3-N1, V3-N2, VR4-N1, R3-N5, and the round 4 mutant survivors."""

    PARTS = dict(Round4Tests.PARTS,
                 strip125=_pp("strip125", [("L", "passive", ce.MAINS_RATED_V), ("N", "passive", ce.MAINS_RATED_V)]),   # rated for mains (D-658)
                 relay125=_pp("relay125", [("COIL", "power_in", 5.0), ("COM", "passive", ce.MAINS_RATED_V)]),
                 coilload=_pp("coilload", [("C1", "power_in", None), ("C2", "passive", None), ("COM", "passive", 250.0)],
                              loads=[{"plus": "C1", "minus": "C2"}]),
                 rail15=_pp("rail15", [("RAIL", "passive", 15.0)]),
                 p50=_pp("p50", [("A", "passive", None), ("B", "power_in", 50.0)]))
    bench = Round3Tests.bench
    findings = Round3Tests.findings
    unrated_psu = Round4Tests.unrated_psu

    def on_mains(self, ident, kind="power"):
        return self.bench([(ident, kind)], [("mains", ident, {"net": "ac"}), (ident, "lamp", {"net": "ac"})])

    def test_r4n1_a_strip_rated_125_v_still_takes_mains(self) -> None:
        strip = [{"id": "strip", "part": "strip125", "ref": "X2"}]
        found = self.findings([("W1", "strip:L", "mega:VIN")], self.on_mains("strip"), strip)
        self.assertIn(ce.ERROR, [lv for lv, _t in found])
        self.assertNotIn(ce.ERROR, [lv for lv, _t in self.findings([("W1", "mains:RAIL", "strip:L")], self.on_mains("strip"), strip)])

    def test_r4n1_a_relay_rated_125_v_has_mains_on_its_contacts_only(self) -> None:
        relay, data = [{"id": "relay", "part": "relay125", "ref": "K1"}], self.on_mains("relay", "controller")
        found = self.findings([("W1", "relay:COM", "mega:VIN")], data, relay)
        self.assertIn(ce.ERROR, [lv for lv, _t in found])
        self.assertNotIn(ce.ERROR, [lv for lv, _t in self.findings([("W1", "mega:OUT", "relay:COIL")], data, relay)])

    def test_v3n1_a_coil_in_loads_is_off_mains_with_no_pin_rated_low(self) -> None:
        relay, data = [{"id": "relay", "part": "coilload", "ref": "K1"}], self.on_mains("relay", "controller")
        (level, _t), = self.findings([("W1", "mains:RAIL", "relay:C1")], data, relay)
        self.assertEqual(level, ce.ERROR)
        self.assertNotIn(ce.ERROR, [lv for lv, _t in self.findings([("W1", "mega:OUT", "relay:C1")], data, relay)])

    def test_v3n2_an_unrated_root_supply_onto_dcc_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "psu:V_POS", "csb1:T1")], self.unrated_psu())
        self.assertEqual(level, ce.ERROR)
        self.assertIn("DCC", text)

    def test_vr4n1_an_unrated_device_further_down_is_cannot(self) -> None:
        (level, text), = self.findings([("W1", "lamp:1", "r1:1")], self._down(),
                                       [{"id": "lamp", "part": "resistor", "ref": "L1"},
                                        {"id": "r1", "title": "R", "part": "resistor", "ref": "R1"}])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("PSU: its output voltage", text)

    def _down(self):
        data = self.unrated_psu()
        data["links"].append({"from": "psu", "to": "lamp", "kind": "power", "name": "q", "label": "q",
                              "status": "known", "net": "dc"})
        return data

    def test_n4_a_rated_device_further_down_gets_no_unknown_domain(self) -> None:
        self.assertEqual(self.findings([("W1", "mega:OUT", "r1:1")], self.unrated_psu(),
                                       [{"id": "r1", "title": "R", "part": "resistor", "ref": "R1"}]), [])

    def test_n1_an_error_is_not_joined_by_the_unknown_row(self) -> None:
        (level, _t), = self.findings([("W1", "mains:RAIL", "psu:V_NEG")], self.unrated_psu())
        self.assertEqual(level, ce.ERROR)

    def test_n8_a_root_fed_by_an_ac_logic_link(self) -> None:
        data = self.unrated_psu()
        data["links"][0].update(kind="logic")                                   # mains -> psu: kind logic, net ac
        (level, _t), = self.findings([("W1", "psu:V_NEG", "r1:1")], data, [{"id": "r1", "title": "R", "part": "resistor", "ref": "R1"}])
        self.assertEqual(level, ce.CANNOT)

    def test_n9_r3n5_the_dcc_link_volts_count_beside_the_booster(self) -> None:
        data = self.bench()
        data["links"][2]["volts"] = 18.0                                        # csb1 -> track, net dcc
        (level, text), = self.findings([("W1", "csb1:T1", "r15:RAIL", {"link": "csb1 -> track"})], data,
                                       [{"id": "r15", "title": "Rail", "part": "rail15", "ref": "TR5"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("rated up to 15 V", text)

    def test_n13_a_part_rated_50_v_is_low_voltage(self) -> None:
        (level, _t), = self.findings([("W1", "mains:RAIL", "x:A")], places=[{"id": "x", "title": "X", "part": "p50", "ref": "U9"}])
        self.assertEqual(level, ce.ERROR)

    def test_n16_one_fact_per_doubtful_supply(self) -> None:
        level, text = self._one_psu_resistor()
        self.assertEqual(level, ce.CANNOT)
        self.assertEqual(text.count("its output voltage"), 1)

    def _one_psu_resistor(self):
        system = ls.parse_system(self.unrated_psu())
        doc = {"schema_version": 1, "place": [{"id": "psu", "part": "resistor", "ref": "PS1"}],
               "wires": [{"id": "W1", "from": "psu:1", "to": "psu:2"}]}
        found = ce.check_domains(cm.parse_wiring(system, self.PARTS, [("bench.toml", doc)]))
        (f,) = found
        return f.level, f.text


if __name__ == "__main__":
    unittest.main()


class Round6Tests(unittest.TestCase):
    """#261 round 6 (Ron XXII): R5-N1 to R5-N5, VR5-N1, V-V5-N1. Ratings are read from ce.MAINS_RATED_V (D-658)."""

    R = ce.MAINS_RATED_V
    PARTS = dict(Round5Tests.PARTS,
                 relayLow=_pp("relayLow", [("COIL", "power_in", 5.0), ("COM", "passive", 30.0)]),
                 relayG=_pp("relayG", [("IN", "input", None), ("GND", "passive", None), ("COM", "passive", R)]),
                 relayDrv=_pp("relayDrv", [("COM", "passive", R), ("V5", "power_out", None), ("G", "passive", None)],
                              drives=[{"plus": "V5", "minus": "G", "kind": "dc", "volts": 5.0}]),
                 relayLC=_pp("relayLC", [("COM", "passive", 250.0), ("NO", "passive", 250.0)],
                             loads=[{"plus": "COM", "minus": "NO"}]),
                 stripIO=_pp("stripIO", [("L_IN", "input", None), ("L_OUT", "output", None)]),
                 drvx=_pp("drvx", [("X", "passive", None), ("V", "power_out", None), ("G", "passive", None)],
                          drives=[{"plus": "V", "minus": "G", "kind": "dc", "volts": 5.0}]),
                 rail15b=_pp("rail15b", [("RAIL", "passive", 15.0)]),
                 one=_pp("one", [("P", "passive", None)]),
                 trackIn=_pp("trackIn", [("R1", "power_in", None), ("R2", "passive", None)],
                             loads=[{"plus": "R1", "minus": "R2"}]))
    bench = Round3Tests.bench
    findings = Round3Tests.findings
    on_mains = Round5Tests.on_mains

    def relay(self, part, wires):
        return self.findings(wires, self.on_mains("relay", "controller"), [{"id": "relay", "part": part, "ref": "K1"}])

    def test_r5n1_a_30_v_contact_on_mains_is_an_error(self) -> None:
        # R5-N1 and R9: 30 V is MAINS_MIN_V: the pin stays on mains, and it is rated below the mains line.
        (level, text), = self.relay("relayLow", [("W1", "mains:RAIL", "relay:COM")])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("is on mains (from", text)
        self.assertIn(f"{ce.MAINS_RATED_V:g} V a pin on mains needs", text)

    def test_r5n1_a_contact_at_the_mains_line_is_judged_not_skipped(self) -> None:
        (level, text), = self.relay("relay125", [("W1", "mains:RAIL", "relay:COM")])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn(f"rated {ce.MAINS_RATED_V:g} V", text)

    def test_r5n2_an_unmarked_pin_of_a_mixed_part_is_unknown_not_mains(self) -> None:
        (level, text), = self.relay("relayG", [("W1", "mains:RAIL", "relay:GND")])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("whether pin GND is on mains", text)
        self.assertNotIn(ce.ERROR, [lv for lv, _t in self.relay("relayG", [("W1", "mega:GND", "relay:GND")])])

    def test_r5_logic_pins_are_off_mains(self) -> None:
        # R5, R6, R7: input and output pins are marked low voltage.
        (level, _t), = self.relay("relayG", [("W1", "mains:RAIL", "relay:IN")])
        self.assertEqual(level, ce.ERROR)
        strip = [{"id": "strip", "part": "stripIO", "ref": "X2"}]
        for pin in ("L_IN", "L_OUT"):
            found = self.findings([("W1", "mains:RAIL", f"strip:{pin}")], self.on_mains("strip"), strip)
            self.assertIn(ce.ERROR, [lv for lv, _t in found], pin)

    def test_r3_r4_a_dc_output_and_its_minus_are_off_mains(self) -> None:
        for pin in ("V5", "G"):
            found = self.relay("relayDrv", [("W1", "mains:RAIL", f"relay:{pin}")])
            self.assertIn(ce.ERROR, [lv for lv, _t in found], pin)

    def test_r5n3_a_mains_rating_beats_a_loads_mark(self) -> None:
        found = self.relay("relayLC", [("W1", "relay:NO", "mega:VIN")])
        self.assertIn(ce.ERROR, [lv for lv, _t in found])
        self.assertIn(ce.WARN, [lv for lv, _t in found])                   # the part-file conflict

    def test_r20_a_drives_mark_makes_an_unrated_pin_low(self) -> None:
        (level, text), = self.findings([("W1", "mains:RAIL", "x:X")], places=[{"id": "x", "title": "X", "part": "drvx", "ref": "U9"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("pin X has no rating of its own", text)

    def test_r5n4_the_highest_dcc_volts_in_either_order(self) -> None:
        for first, second in ((14.0, 18.0), (18.0, 14.0)):
            data = self.bench()
            data["links"][2]["volts"] = first                                # csb1 -> track
            data["links"].append({"from": "csb1", "to": "lamp", "kind": "power", "name": "d", "label": "d",
                                  "status": "known", "net": "dcc", "volts": second})
            found = self.findings([("W1", "r15:RAIL", "x:P", {"link": "csb1 -> track"}),
                                   ("W2", "x:P", "y:P", {"link": "csb1 -> lamp"})], data,
                                  [{"id": "r15", "title": "Rail", "part": "rail15b", "ref": "TR5"},
                                   {"id": "x", "title": "X", "part": "one", "ref": "J1"},
                                   {"id": "y", "title": "Y", "part": "one", "ref": "J2"}])
            self.assertIn(ce.ERROR, [lv for lv, _t in found], (first, second))

    def test_vv5n1_a_dc_minus_on_track_power_is_an_error(self) -> None:
        (level, text), = self.findings([("W1", "csb1:T1", "x:G")], places=[{"id": "x", "title": "X", "part": "drvx", "ref": "U9"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("A DC supply joined to track power", text)

    def test_vr5n1_a_mains_rated_strip_further_down_an_unsure_chain_is_unknown(self) -> None:
        data = self.bench([("stripx", "power"), ("strip2", "power")],
                          [("mains", "stripx", {"net": "ac"}), ("stripx", "strip2", {"net": "dc"})])
        found = self.findings([("W1", "strip2:L", "mega:VIN")], data, [{"id": "strip2", "part": "strip125", "ref": "X3"}])
        self.assertTrue(found)
        self.assertNotIn(ce.OK, [lv for lv, _t in found])

    def test_s5_n14_texts(self) -> None:
        (level, text), = self.findings([("W1", "csb1:T1", "x:P")], places=[{"id": "x", "title": "X", "part": "one", "ref": "J1"}])
        self.assertTrue(text.endswith("(v_max on the pin)."), text)                       # N14: a one-pin part
        (level, text), = self.findings([("W1", "psu:V_POS", "track:R1")], self.bench(),
                                       [{"id": "track", "part": "trackIn", "ref": "TR1"}])
        self.assertEqual(level, ce.ERROR)
        self.assertIn("kind not stated: taken as DCC on a track", text)                  # S5

    def test_n18_a_link_unknown_names_the_supply(self) -> None:
        data = self.bench([("strip", "power")], [("mains", "strip", {"net": "ac"}), ("strip", "lamp", {"net": "dc"})])
        (level, text), = self.findings([("W1", "x:P", "y:P", {"link": "strip -> lamp"})], data,
                                       [{"id": "x", "title": "X", "part": "one", "ref": "J1"},
                                        {"id": "y", "title": "Y", "part": "one", "ref": "J2"}])
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("STRIP: its output voltage", text)


_REAL = {k: v for k, v in cm.load_parts().items()
         if k in ("adafruit-pca9685-815", "pololu-mini-maestro-12", "arduino-mega-2560")}


class Round7Tests(unittest.TestCase):
    """#261 round 7 (Ron XXII review at 2eb0cb9): R6-N1 to R6-N3, R6-N6 and the open choice. Figures are literal."""

    PARTS = {**Round6Tests.PARTS, **_REAL,
             "c1249": _pp("c1249", [("COIL", "power_in", 5.0), ("COM", "passive", 124.9)]),
             "c1250": _pp("c1250", [("COIL", "power_in", 5.0), ("COM", "passive", 125.0)]),
             "ssr32": _pp("ssr32", [("CTRL_POS", "power_in", 32.0), ("CTRL_NEG", "passive", 32.0),
                                    ("L1", "passive", 250.0), ("T1", "passive", 250.0)],
                          loads=[{"plus": "CTRL_POS", "minus": "CTRL_NEG"}]),
             "strip0": _pp("strip0", [("L_IN", "passive", None), ("L_OUT", "passive", None)]),
             "rec": _pp("rec", [("L", "passive", 250.0), ("N", "passive", 250.0), ("PE", "passive", None)])}
    bench = Round3Tests.bench
    findings = Round3Tests.findings
    on_mains = Round5Tests.on_mains
    relay = Round6Tests.relay
    ONE = [{"id": "x", "title": "X", "part": "one", "ref": "J1"}]

    def dcc(self, part, pin):
        data = self.bench()
        data["links"][2]["volts"] = 18.0                                        # csb1 -> track, net dcc
        return [lv for lv, _t in self.findings([("W1", "csb1:T1", f"u:{pin}", {"link": "csb1 -> track"})], data,
                                               [{"id": "u", "title": "U", "part": part, "ref": "U9"}])]

    def test_r6n1_dcc_on_a_rated_bridged_pin_is_an_error(self) -> None:
        for part, pin in (("adafruit-pca9685-815", "SDA_L"), ("adafruit-pca9685-815", "VCC_L"),
                          ("pololu-mini-maestro-12", "VIN")):
            found = self.dcc(part, pin)
            self.assertIn(ce.ERROR, found, (part, pin))
            self.assertNotIn(ce.OK, found, (part, pin))

    def test_r6n1_dcc_on_an_unrated_bridged_pin_is_not_ok(self) -> None:
        for part, pin in (("pololu-mini-maestro-12", "GND"), ("arduino-mega-2560", "GND1")):
            found = self.dcc(part, pin)
            self.assertTrue(found, (part, pin))
            self.assertLessEqual(set(found), {ce.ERROR, ce.CANNOT}, (part, pin))

    def test_r6n2_a_32_v_ssr_control_input_is_low_voltage(self) -> None:
        found = [lv for lv, _t in self.relay("ssr32", [("W1", "mega:OUT", "relay:CTRL_POS")])]
        self.assertNotIn(ce.ERROR, found)
        self.assertNotIn(ce.WARN, found)
        self.assertIn(ce.ERROR, [lv for lv, _t in self.relay("ssr32", [("W1", "mains:RAIL", "relay:CTRL_POS")])])

    def test_r6n3_the_mains_line_is_125_v(self) -> None:
        self.assertEqual(ce.MAINS_RATED_V, 125.0)                              # D-658
        (level, _t), = self.relay("c1249", [("W1", "mains:RAIL", "relay:COM")])
        self.assertEqual(level, ce.ERROR)
        (level, _t), = self.relay("c1250", [("W1", "mains:RAIL", "relay:COM")])
        self.assertEqual(level, ce.CANNOT)

    def test_r6n3_m22_an_unknown_pin_of_a_mains_side_part_onto_a_low_pin_is_cannot(self) -> None:
        (level, text), = self.findings([("W1", "relay:GND", "x:P")], self.on_mains("relay", "controller"),
                                       [{"id": "relay", "part": "relayG", "ref": "K1"}] + self.ONE)
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("whether pin GND is on mains", text)

    def test_r6n3_m23_the_real_mega_further_down_gets_no_unknown_rows(self) -> None:
        parts = dict(self.PARTS, rated=self.PARTS["arduino-mega-2560"])
        with mock.patch.object(Round7Tests, "PARTS", parts):
            found = self.findings([("W1", "mega:GND1", "x:P")], Round4Tests.unrated_psu(self), self.ONE)
        self.assertFalse([t for lv, t in found if lv in (ce.ERROR, ce.CANNOT)], found)

    def test_open_choice_an_unrated_strip_fed_from_mains_is_cannot_once(self) -> None:
        strip = [{"id": "strip", "part": "strip0", "ref": "X2"}]
        found = self.findings([("W1", "mains:RAIL", "strip:L_IN"), ("W2", "strip:L_OUT", "x:P")],
                              self.on_mains("strip"), strip + self.ONE)
        asks = [t for lv, t in found if lv == ce.CANNOT and "does not rate pins L_IN, L_OUT for mains" in t]
        self.assertEqual(len(asks), 1, found)
        self.assertNotIn(ce.OK, [lv for lv, _t in found])

    def test_open_choice_the_source_stays_quiet(self) -> None:
        (level, _t), = self.relay("c1250", [("W1", "mains:RAIL", "relay:COM")])
        self.assertEqual(level, ce.CANNOT)                                    # the relay's row; none for the outlet

    def test_r6n6_an_unrated_pe_on_a_rated_receptacle_is_cannot(self) -> None:
        rec = [{"id": "rec", "part": "rec", "ref": "J2"}]
        (level, text), = self.findings([("W1", "mains:RAIL", "rec:PE")], self.on_mains("rec"), rec)
        self.assertEqual(level, ce.CANNOT)
        self.assertIn("does not rate pins PE for mains", text)


_R8 = {k: v for k, v in cm.load_parts().items() if k in ("nce-bd20", "track-section", "rail-section", "ex-csb1", "led",
                                                         "optocoupler-6n137", "optocoupler-h11l1")}


class Round8Tests(unittest.TestCase):
    """#261 round 8 (Ron XXIII review at 8d45c58): R261-A1 to A5, B1 to B5, B7 to B10, V1. ``mega`` is the real Mega.
    A case is asserted on the voltage-domain rows of the full run_erc, and on their text."""

    PARTS = {**Round7Tests.PARTS, **_R8, "rated": _REAL["arduino-mega-2560"],
             "rel120": _pp("rel120", [("COIL", "power_in", 5.0), ("COM", "passive", 120.0), ("NO", "passive", 120.0)],
                           loads=[{"plus": "NO", "minus": "COM"}]),
             "rel125": _pp("rel125", [("COIL", "power_in", 5.0), ("COM", "passive", 125.0), ("NO", "passive", 125.0)],
                           loads=[{"plus": "NO", "minus": "COM"}]),
             "ssr120o": _pp("ssr120o", [("IN_P", "power_in", 32.0), ("IN_N", "passive", 32.0), ("L1", "passive", 120.0),
                                        ("T1", "output", 120.0)], loads=[{"plus": "IN_P", "minus": "IN_N"}]),
             "bi120": _pp("bi120", [("L", "bidirectional", 120.0), ("N", "input", 30.0)]),
             "lamp120": _pp("lamp120", [("L", "power_in", 120.0), ("N", "passive", 120.0)], loads=[{"plus": "L", "minus": "N"}]),
             "lamp250": _pp("lamp250", [("L", "passive", 250.0), ("N", "passive", 250.0)]),
             "inverter": _pp("inverter", [("DC_POS", "power_in", 15.0), ("DC_NEG", "passive", None), ("AC_L", "passive", 250.0),
                                          ("AC_N", "passive", 250.0)]),
             "usbstrip": _pp("usbstrip", [("L_IN", "passive", 250.0), ("L_OUT", "passive", 250.0), ("USB5", "power_out", None),
                                          ("USBG", "passive", None)], drives=[{"plus": "USB5", "minus": "USBG"}]),
             "stripusb": _pp("stripusb", [("L_IN", "passive", None), ("L_OUT", "passive", None), ("USB5", "power_out", None),
                                          ("USBG", "passive", None)], drives=[{"plus": "USB5", "minus": "USBG", "volts": 5.0}]),
             "rail15l": _pp("rail15l", [("R1", "passive", 15.0), ("R2", "passive", 15.0)], loads=[{"plus": "R1", "minus": "R2"}]),
             "dec15v": _pp("dec15v", [("R1", "passive", None), ("R2", "passive", None)],
                           loads=[{"plus": "R1", "minus": "R2", "kind": "dcc", "volts": 15.0}]),
             "load12v5": _pp("load12v5", [("P", "power_in", 5.0), ("N", "passive", None)],
                             loads=[{"plus": "P", "minus": "N", "volts": 12.0}]),
             "pas5": _pp("pas5", [("P", "passive", 5.0), ("OC", "open_collector", 5.0), ("OUT", "output", 5.0)]),
             "fuse": _pp("fuse", [("A", "passive", 250.0), ("B", "passive", 250.0)]),
             "term": _pp("term", [("A", "passive", None), ("B", "passive", None)], bridges=[["A", "B"]]),
             "psuU": _pp("psuU", [("AC_L", "power_in", None), ("AC_N", "passive", None), ("V_POS", "power_out", None),
                                  ("V_NEG", "passive", None)], drives=[{"plus": "V_POS", "minus": "V_NEG"}],
                         loads=[{"plus": "AC_L", "minus": "AC_N"}]),
             "relay250": _pp("relay250", [("COIL", "power_in", 5.0), ("COM", "passive", 250.0), ("NO", "passive", 250.0)]),
             "v5rated": _pp("v5rated", [("COM", "passive", 250.0), ("V5", "power_out", 125.0), ("G", "passive", None)],
                            drives=[{"plus": "V5", "minus": "G", "volts": 5.0}])}
    bench = Round3Tests.bench
    on_mains = Round5Tests.on_mains
    ONE = Round7Tests.ONE

    def rows(self, wires, data=None, places=(), full=False):
        system = ls.parse_system(data if data is not None else self.bench())
        base = [{"id": "mains", "part": "rail", "ref": "X1"}, {"id": "psu", "part": "psu", "ref": "PS1"},
                {"id": "mega", "part": "rated", "ref": "U2"}, {"id": "csb1", "part": "ex-csb1", "ref": "U1"},
                {"id": "track", "part": "track-section", "ref": "TR1"}]
        own = {p["id"] for p in places}
        doc = {"schema_version": 1, "place": [p for p in base if p["id"] not in own] + list(places),
               "wires": [dict({"id": f"W{n}", "from": w[0], "to": w[1]}, **(w[2] if len(w) > 2 else {})) for n, w in enumerate(wires)]}
        wiring = cm.parse_wiring(system, self.PARTS, [("bench.toml", doc)])
        return [(f.level, f.text) for f in ce.run_erc(wiring) if f.rule == ce.DOMAIN_RULE]

    def check(self, level, text, wires, data=None, places=(), msg=None):
        """At least one row of ``level`` holding ``text``, and no OK row."""
        found = self.rows(wires, data, places)
        self.assertTrue([t for lv, t in found if lv == level and text in t], (msg, wires, found))
        self.assertNotIn(ce.OK, [lv for lv, _t in found], (msg, wires))

    def clean(self, wires, data=None, places=()):
        """Only the OK row: the wiring is right and the part files say so."""
        self.assertEqual([lv for lv, _t in self.rows(wires, data, places)], [ce.OK], wires)

    @staticmethod
    def place(ident, part, ref="U9"):
        return [{"id": ident, "title": ident, "part": part, "ref": ref}]

    def dcc(self, volts=18.0, link=2):
        data = self.bench()
        if volts:
            data["links"][link]["volts"] = volts                                # csb1 -> track
        return data
    DCC = {"link": "csb1 -> track"}

    # A1, B1: a marked pin rated 30 to 124.9 V on a mains-side part
    def test_a1_b1_a_marked_contact_rated_below_the_mains_line_is_cannot(self) -> None:
        for part, pin in (("rel120", "NO"), ("rel120", "COM"), ("ssr120o", "T1"), ("bi120", "L"), ("bi120", "N"),
                          ("lamp120", "L"), ("lamp120", "N")):
            for target in ("mega:D2", "mega:VIN", "mega:GND1", "csb1:PWR_IN_POS"):
                self.check(ce.CANNOT, f"whether pin {pin}, rated", [(f"relay:{pin}", target)], self.on_mains("relay", "controller"),
                           self.place("relay", part))
            found = self.rows([(f"relay:{pin}", "psu:V_POS")], self.on_mains("relay", "controller"), self.place("relay", part))
            self.assertLessEqual({lv for lv, _t in found}, {ce.CANNOT, ce.ERROR}, (part, pin))
            self.assertTrue(found, (part, pin))
            self.check(ce.ERROR, "below the 125 V a pin on mains needs", [("mains:RAIL", f"relay:{pin}")],
                       self.on_mains("relay", "controller"), self.place("relay", part))

    def test_a1_the_same_contact_further_down_an_unsure_chain_is_cannot(self) -> None:
        data = self.bench([("ups", "power"), ("k2", "controller")], [("mains", "ups", {"net": "ac"}), ("ups", "k2", {"net": "dc"})])
        self.check(ce.CANNOT, "UPS: its output voltage", [("k2:NO", "mega:D2")], data, self.place("k2", "rel120"))

    def test_a1_correct_ssr_control_wiring_is_no_error(self) -> None:
        found = self.rows([("mega:D2", "relay:IN_P"), ("mega:GND1", "relay:IN_N")], self.on_mains("relay", "controller"),
                          self.place("relay", "ssr120o"))
        self.assertEqual({lv for lv, _t in found}, {ce.CANNOT})

    # A2: the BD20's sense hole
    def test_a2_the_real_bd20_loop_is_quiet_and_other_unrated_pins_are_not(self) -> None:
        loop = [("csb1:TRACK_A_1", "det:SENSE_IN", self.DCC), ("det:SENSE_OUT", "track:RAIL_1", self.DCC)]
        self.clean(loop, self.dcc(), self.place("det", "nce-bd20"))
        self.check(ce.CANNOT, "pin GND1 takes", loop + [("track:RAIL_1", "mega:GND1")], self.dcc(), self.place("det", "nce-bd20"))
        self.check(ce.CANNOT, "pin SENSE_IN takes", [("psu:V_POS", "det:SENSE_IN")], None, self.place("det", "nce-bd20"))
        with self.assertRaises(cm.ModelError):
            _pp("x", [("A", "passive", None)], track_through=["B"])

    # A3: a mixed part with unrated mains pins behind an unsure supply
    def test_a3_an_unrated_strip_with_a_usb_port_further_down_is_cannot(self) -> None:
        data = self.bench([("stripx", "power"), ("strip2", "power")],
                          [("mains", "stripx", {"net": "ac"}), ("stripx", "strip2", {"net": "dc"})])
        for pin in ("L_IN", "L_OUT"):
            for target in ("mega:D2", "mega:GND1", "mega:VIN"):
                self.check(ce.CANNOT, "STRIPX: its output voltage", [(f"strip2:{pin}", target)], data, self.place("strip2", "stripusb"))
            self.check(ce.CANNOT, f"pin {pin} takes", [(f"strip2:{pin}", "psu:V_POS")], data, self.place("strip2", "stripusb"))
        for pin in ("GND1", "IOREF", "USB"):
            self.assertEqual(self.rows([(f"strip2:{pin}", "x:P")], data, self.place("strip2", "rated") + self.ONE), [], pin)

    # A4: the mutants that survived round 7
    def test_a4_p1_w1_a_marked_contact_rated_exactly_125_v_stays_on_mains(self) -> None:
        data, relay = self.on_mains("relay", "controller"), self.place("relay", "rel125")
        self.check(ce.ERROR, "to mains", [("relay:NO", "psu:V_POS")], data, relay)
        self.check(ce.WARN, "pin NO is rated 125 V but marked low voltage", [("relay:NO", "psu:V_POS")], data, relay)

    def test_a4_f5_f6_two_unrated_strips_of_one_part_file_are_both_asked(self) -> None:
        data = self.bench([("s1", "power"), ("s2", "power")], [("mains", "s1", {"net": "ac"}), ("s1", "s2", {"net": "ac"})])
        found = self.rows([("s1:L_OUT", "s2:L_IN")], data, self.place("s1", "strip0", "X2") + self.place("s2", "strip0", "X3"))
        asked = [t.split()[1] for lv, t in found if lv == ce.CANNOT and "does not rate pins L_IN, L_OUT" in t]
        self.assertEqual(sorted(asked), ["s1", "s2"], found)

    def test_a4_m17_mains_onto_the_minus_of_a_loads_port_is_an_error(self) -> None:
        self.check(ce.ERROR, "marks pin C2 as low voltage", [("mains:RAIL", "relay:C2")], self.on_mains("relay", "controller"),
                   self.place("relay", "coilload"))

    def test_a4_m31_mains_onto_an_unmarked_pin_of_a_mains_rated_part_is_cannot(self) -> None:
        self.check(ce.CANNOT, "has a mains-rated side but does not say whether pin PE", [("mains:RAIL", "x:PE")], None,
                   self.place("x", "rec"))

    def test_a4_r23_a_drive_pin_rated_for_mains_brings_no_dc_domain(self) -> None:
        found = self.rows([("relay:V5", "mains:RAIL")], self.on_mains("relay", "controller"), self.place("relay", "v5rated"))
        self.assertFalse([t for lv, t in found if lv == ce.ERROR], found)          # 5 V DC beside mains would clash
        self.assertIn(ce.WARN, [lv for lv, _t in found])

    # A5, B10: which unrated part is the source
    def test_a5_b10_a_marked_strip_is_asked_whatever_feeds_it(self) -> None:
        for devices, links in (([("strip", "power")], []),
                               ([("ups", "power"), ("strip", "power")], [("mains", "ups", {"net": "ac"}), ("ups", "strip", {"net": "dc"}),
                                                                      ("strip", "lamp", {"net": "ac"})])):
            data = self.bench(devices, links)
            next(d for d in data["devices"] if d["id"] == "strip")["mains"] = True
            self.check(ce.CANNOT, "does not rate pins L_IN, L_OUT for mains", [("mains:RAIL", "strip:L_IN")], data,
                       self.place("strip", "strip0"))

    def test_b2_an_unrated_dc_fed_relay_is_asked_for_its_mains_rating(self) -> None:
        data = self.bench([("relay", "controller")], [("psu", "relay", {"net": "dc"}), ("relay", "lamp", {"net": "ac"})])
        self.check(ce.CANNOT, "does not rate pins L_IN, L_OUT for mains", [("mains:RAIL", "relay:L_IN")], data,
                   self.place("relay", "strip0"))

    # B2: an outlet, inverter or relay that something feeds
    def test_b2_a_feed_into_the_outlet_does_not_hide_mains(self) -> None:
        for devices, links in (([("panel", "power")], [("panel", "mains")]), ([("panel", "power")], [("panel", "mains", {"net": "dc"})]),
                               ([], [("psu", "mains", {"net": "ac"})]),
                               ([("strip", "power")], [("mains", "strip", {"net": "ac"}), ("strip", "mains", {"net": "ac"})])):
            self.check(ce.ERROR, "U2 MEGA D2 on mains", [("mains:RAIL", "mega:D2")], self.bench(devices, links), msg=links)

    def test_b2_an_inverter_and_a_dc_fed_relay_are_on_mains(self) -> None:
        for ident, part, pin, plus in (("inv", "inverter", "AC_L", "DC_POS"), ("relay", "relay250", "NO", None)):
            data = self.bench([(ident, "power"), ("fan", "output")], [("psu", ident, {"net": "dc"}), (ident, "fan", {"net": "ac"})])
            places = self.place(ident, part, "K1") + self.place("fan", "lamp250", "L1")
            self.check(ce.ERROR, "U2 MEGA D2 on mains", [(f"{ident}:{pin}", "mega:D2")], data, places)
            self.check(ce.ERROR, "U2 MEGA D2 on mains", [("fan:L", "mega:D2")], data, places)
            if plus:                                       # its correct 12 V feed, tagged with its link, is no fault
                self.clean([("psu:V_POS", f"{ident}:{plus}", {"link": f"psu -> {ident}"})], data, places)

    def test_b2_a_strip_with_a_usb_supply_keeps_its_outlets_on_mains(self) -> None:
        data = self.bench([("strip", "power"), ("fan", "output"), ("mega2", "controller")],
                          [("mains", "strip", {"net": "ac"}), ("strip", "fan", {"net": "ac"}), ("strip", "mega2", {"net": "dc"})])
        next(d for d in data["devices"] if d["id"] == "strip")["supply_v"] = 5.0
        places = self.place("strip", "usbstrip", "X2") + self.place("fan", "lamp250", "L1") + self.place("mega2", "rated", "U3")
        self.check(ce.ERROR, "U2 MEGA D2 on mains", [("strip:L_OUT", "mega:D2")], data, places)
        self.check(ce.ERROR, "U2 MEGA D2 on mains", [("fan:L", "mega:D2")], data, places)
        self.clean([("strip:USB5", "mega2:VIN", {"link": "strip -> mega2"})], data, places)

    # B3: a rated DCC load
    def test_b3_track_volts_above_a_loads_rating_are_an_error(self) -> None:
        for part, ident in (("rail15l", "track"), ("dec15v", "dec")):
            for pin in ("R1", "R2"):
                place = self.place(ident, part)
                wire = [("csb1:TRACK_A_1", f"{ident}:{pin}", self.DCC)]
                self.check(ce.ERROR, f"{pin} is rated up to 15 V", wire, self.dcc(18.0), place)
                self.check(ce.CANNOT, "needs the track voltage", wire, self.dcc(None), place)
                self.clean(wire, self.dcc(15.0), place)

    # B4: DC onto track rails
    def test_b4_dc_onto_a_dcc_load_or_rail_is_never_ok(self) -> None:
        for pin in ("RAIL_1", "RAIL_2"):                                        # the real part, both rails
            self.check(ce.ERROR, f"{pin} is a DCC input (part file track-section", [("psu:V_POS", f"track:{pin}")])
            self.check(ce.ERROR, f"{pin} is a DCC input", [("x:P", f"track:{pin}", {"link": "psu -> csb1"})], None, self.ONE)
        self.check(ce.ERROR, "R1 is a DCC input", [("psu:V_POS", "dec:R1")], None, self.place("dec", "dec15v"))
        self.check(ce.CANNOT, "pin RAIL takes", [("psu:V_POS", "x:RAIL")], None, self.place("x", "rail-section"))
        self.clean([("csb1:TRACK_A_1", "track:RAIL_1", self.DCC), ("csb1:TRACK_A_2", "track:RAIL_2", self.DCC)], self.dcc())

    # B5: a rated pin of any type on DC
    def test_b5_dc_above_a_rated_output_or_passive_pin_is_an_error(self) -> None:
        data = self.bench([("p24", "power")])
        data["devices"][-1]["supply_v"] = 24.0
        p24 = [{"id": "p24", "part": "psu", "ref": "PS2"}]
        for part, pin, volts in (("nce-bd20", "LOGIC", 12), ("optocoupler-6n137", "VO", 7), ("optocoupler-h11l1", "VO", 16),
                                 ("pas5", "P", 5), ("pas5", "OC", 5), ("pas5", "OUT", 5)):
            self.check(ce.ERROR, f"{pin} is rated up to {volts} V", [("p24:V_POS", f"x:{pin}")], data, p24 + self.place("x", part))
        self.check(ce.ERROR, "P is rated up to 5 V", [("psu:V_POS", "x:P")], None, self.place("x", "load12v5"))
        self.clean([("psu:V_POS", "x:LOGIC")], None, self.place("x", "nce-bd20"))
        self.check(ce.CANNOT, "arduino-mega-2560 does not say what voltage pin 5V takes", [("psu:V_POS", "mega:IOREF")])   # one rail
        self.check(ce.CANNOT, "pin RELAY takes", [("psu:V_POS", "x:RELAY")], None, self.place("x", "nce-bd20"))
        # A rated pin on the net answers for its own conductor only, not for another pin wired to the same net.
        self.check(ce.CANNOT, "pin 5V takes", [("psu:V_POS", "mega:VIN"), ("psu:V_POS", "mega:IOREF")])

    # B7: shorts and reversed polarity
    def test_b7_a_plus_on_a_return_is_an_error(self) -> None:
        self.check(ce.ERROR, "a shorted supply", [("psu:V_POS", "psu:V_NEG")])
        self.check(ce.ERROR, "a shorted supply", [("psu:V_POS", "t:A"), ("t:B", "psu:V_NEG")], None, self.place("t", "term"))
        self.check(ce.ERROR, "GND1 is a ground or return pin", [("psu:V_POS", "mega:GND1")])
        self.check(ce.ERROR, "PWR_IN_NEG is a ground or return pin", [("psu:V_POS", "csb1:PWR_IN_NEG"), ("psu:V_NEG", "csb1:PWR_IN_POS")])
        self.clean([("psu:V_POS", "csb1:PWR_IN_POS", {"link": "psu -> csb1"}), ("psu:V_NEG", "csb1:PWR_IN_NEG", {"link": "psu -> csb1"}),
                    ("psu:V_NEG", "mega:GND1")])

    def test_b7_supplies_in_series_and_an_undrawn_supply_are_cannot(self) -> None:
        data = self.bench([("q", "power")])
        data["devices"][-1]["supply_v"] = 12.0
        self.check(ce.CANNOT, "two supplies in series", [("psu:V_POS", "q:V_NEG")], data, self.place("q", "psu"))
        places = self.place("t", "term", "J1") + self.place("u", "term", "J2")
        middle = [("t:B", "u:A", {"link": "psu -> csb1"}), ("u:B", "csb1:PWR_IN_NEG", {"link": "psu -> csb1"})]
        self.check(ce.CANNOT, "cannot tell whether that wire is the link's plus or its return", middle, None, places)
        self.clean([("psu:V_NEG", "t:A", {"link": "psu -> csb1"})] + middle, None, places)

    # B8: through a part that no bridge closes
    def test_b8_a_domain_is_followed_through_a_fuse(self) -> None:
        fuse = self.place("f", "fuse", "F1")
        for a, b in (("A", "B"), ("B", "A")):
            self.check(ce.CANNOT, "behind it: U2 MEGA D2 is rated up to 5.5 V",
                       [("csb1:TRACK_A_1", f"f:{a}", self.DCC), (f"f:{b}", "mega:D2")], self.dcc(), fuse)
            self.check(ce.CANNOT, "behind it: U2 MEGA D2 is rated up to 5.5 V", [("psu:V_POS", f"f:{a}"), (f"f:{b}", "mega:D2")], None, fuse)
            self.clean([("psu:V_POS", f"f:{a}"), (f"f:{b}", "csb1:PWR_IN_POS")], None, fuse)
        self.check(ce.CANNOT, "pin 5V takes", [("psu:V_POS", "f:A"), ("f:B", "mega:5V")], None, fuse)
        self.check(ce.CANNOT, "is on 5 V DC", [("psu:V_POS", "f:A"), ("f:B", "r:5V")], None, fuse + self.place("r", "reg"))
        self.check(ce.CANNOT, "D2 is rated up to 5.5 V", [("psu:V_POS", "f:A"), ("f:B", "g:A"), ("g:B", "mega:D2")], None,
                   fuse + self.place("g", "fuse", "F2"))
        self.check(ce.CANNOT, "D2 is rated up to 5.5 V", [("psu:V_POS", "k:COM"), ("k:NO", "mega:D2")], None, self.place("k", "relay250"))

    def test_b8_a_resistor_and_led_to_ground_is_right_and_a_fuse_to_ground_is_not(self) -> None:
        led = self.place("r", "resistor", "R1") + self.place("l", "led", "D1")
        self.clean([("psu:V_POS", "r:1"), ("r:2", "l:A"), ("l:K", "psu:V_NEG")], None, led)
        self.clean([("psu:V_POS", "l:A"), ("l:K", "r:1"), ("r:2", "psu:V_NEG")], None, led)
        self.check(ce.CANNOT, "no resistor in the path", [("psu:V_POS", "f:A"), ("f:B", "mega:GND1")], None, self.place("f", "fuse"))

    # B9: several links between the same two devices
    def test_b9_the_order_of_two_links_does_not_matter(self) -> None:
        logic, dc24, dc5, ac = {"kind": "logic"}, {"net": "dc", "volts": 24.0}, {"net": "dc", "volts": 5.0}, {"net": "ac"}
        for links, level, text in (((logic, dc24), ce.ERROR, "D2 is rated up to 5.5 V"), ((logic, ac), ce.ERROR, "D2 on mains"),
                                   ((dc5, dc24), ce.CANNOT, "which of the 2 power links x -> f")):
            for pair in (links, links[::-1]):
                data = self.bench([("x", "controller"), ("f", "controller")], [("x", "f", o) for o in pair])
                self.check(level, text, [("j:P", "mega:D2", {"link": "x -> f"})], data, self.place("j", "one"), pair)

    # V1: a PSU's own mains input, the outlet's wire not drawn
    def test_v1_a_psu_mains_input_is_on_mains_with_no_outlet_wire(self) -> None:
        psu = [{"id": "psu", "part": "psuac", "ref": "PS1"}]
        right = ("psu:V_POS", "csb1:PWR_IN_POS", {"link": "psu -> csb1"})
        for target in ("mega:D2", "mega:VIN", "mega:GND1"):
            self.check(ce.ERROR, "the mains input of a low-voltage supply", [("psu:AC_L", target), right], None, psu)
        self.clean([right, ("psu:V_NEG", "csb1:PWR_IN_NEG")], None, psu)
        for pin in ("AC_L", "AC_N"):                                            # unrated, and in a [[loads]] port
            self.check(ce.CANNOT, f"whether pin {pin} is the supply's mains input", [(f"psu:{pin}", "mega:D2"), right], None,
                       [{"id": "psu", "part": "psuU", "ref": "PS1"}])

    def test_v1_behind_an_unsure_ups_or_with_no_feed_it_is_cannot(self) -> None:
        psu = [{"id": "psu", "part": "psuac", "ref": "PS1"}]
        data = self.bench([("ups", "power")], [("ups", "psu", {"net": "dc"})])
        data["links"][0]["to"] = "ups"                                          # mains -> ups -> psu
        for bench in (data, dict(self.bench(), links=self.bench()["links"][1:])):
            self.check(ce.CANNOT, "what feeds PSU", [("psu:AC_L", "mega:D2")], bench, psu)


class Round9Tests(unittest.TestCase):
    """#261 round 9 (Ron XXIII review at 64fb238): N261-1 (a wire on a link behind a dc-fed relay), N261-3 (a pin of
    a mains-side part marked low voltage with no rating) and the N261-2 mutants on the round 8 lines."""

    PARTS = {**Round8Tests.PARTS,
             "lampL": _pp("lampL", [("L", "passive", None), ("N", "passive", None)], loads=[{"plus": "L", "minus": "N"}]),
             "stripO": _pp("stripO", [("L_IN", "passive", None), ("L_OUT", "output", None)]),
             "ssrU": _pp("ssrU", [("IN_P", "power_in", None), ("IN_N", "passive", None), ("L1", "passive", 250.0),
                                  ("T1", "passive", 250.0)], loads=[{"plus": "IN_P", "minus": "IN_N"}]),
             "ssr5": _pp("ssr5", [("IN_P", "power_in", 5.0), ("IN_N", "passive", 5.0), ("L1", "passive", 250.0),
                                  ("T1", "passive", 250.0)], loads=[{"plus": "IN_P", "minus": "IN_N"}]),
             "typed": _pp("typed", [("I", "input", None), ("B", "bidirectional", None), ("OC", "open_collector", None),
                                    ("T", "tri_state", None), ("L1", "passive", 250.0)]),
             "psu120": _pp("psu120", [("AC_L", "power_in", 120.0), ("AC_N", "passive", 30.0), ("V_POS", "power_out", None),
                                      ("V_NEG", "passive", None)], drives=[{"plus": "V_POS", "minus": "V_NEG"}]),
             "dec1520": _pp("dec1520", [("R1", "passive", 15.0), ("R2", "passive", 15.0)],
                            loads=[{"plus": "R1", "minus": "R2", "kind": "dcc", "volts": 20.0}]),
             "dec2015": _pp("dec2015", [("R1", "passive", 20.0), ("R2", "passive", 20.0)],
                            loads=[{"plus": "R1", "minus": "R2", "kind": "dcc", "volts": 15.0}])}
    bench = Round3Tests.bench
    on_mains = Round5Tests.on_mains
    rows, check, clean, dcc, DCC = Round8Tests.rows, Round8Tests.check, Round8Tests.clean, Round8Tests.dcc, Round8Tests.DCC
    place = staticmethod(Round8Tests.place)

    # N261-1: the relay's output link, mis-tagged dc, into a device marked mains = true
    def test_n1_a_wire_on_a_dc_tagged_link_into_a_mains_marked_load_is_on_mains(self) -> None:
        data = self.bench([("relay", "output"), ("load", "output")], [("psu", "relay", {"net": "dc"}), ("relay", "load", {"net": "dc"})])
        next(d for d in data["devices"] if d["id"] == "load")["mains"] = True
        places = self.place("relay", "relay250", "K1") + self.place("t1", "term", "J1")
        self.check(ce.CANNOT, "relay NO on mains (from wire W0 on link relay -> load (on the mains side, at LOAD))",
                   [("relay:NO", "t1:A", {"link": "relay -> load"})], data, places)
        self.check(ce.ERROR, "U2 MEGA D2 on mains (from wire W0 on link relay -> load",
                   [("relay:NO", "mega:D2", {"link": "relay -> load"})], data, places)
        # The coil side, straight from the 12 V supply, is still checked as 12 V DC (too high for the 5 V coil here).
        self.check(ce.ERROR, "COIL is rated up to 5 V", [("psu:V_POS", "relay:COIL", {"link": "psu -> relay"})], data, places)
        # psu -> stop -> inv: a wire on the link that enters the inverter never reads OK; the same wire on a link
        # straight from the supply is right (test_b2_an_inverter_and_a_dc_fed_relay_are_on_mains). Round 10 (ruling
        # 3): it reads CANNOT CHECK, the voltage cannot be told, not mains (Round10Tests has the edges).
        data = self.bench([("stop", "power"), ("inv", "power"), ("fan", "output")],
                          [("psu", "stop", {"net": "dc"}), ("stop", "inv", {"net": "dc"}), ("inv", "fan", {"net": "ac"})])
        found = self.rows([("psu:V_POS", "inv:DC_POS", {"link": "stop -> inv"})], data, self.place("inv", "inverter", "K1"))
        self.assertTrue([t for _lv, t in found if "what STOP passes on" in t], found)
        self.assertEqual({lv for lv, _t in found}, {ce.CANNOT})

    # N261-3: a low-voltage mark with no rating does not settle a pin of a mains-side part
    def test_n3_an_unrated_marked_pin_of_a_mains_side_part_never_reads_ok(self) -> None:
        for part, pin in (("lampL", "L"), ("lampL", "N"), ("stripO", "L_OUT"), ("ssrU", "IN_P"), ("ssrU", "IN_N"),
                          ("typed", "I"), ("typed", "B"), ("typed", "OC"), ("typed", "T")):
            for target in ("mega:D2", "mega:GND1", "csb1:PWR_IN_POS"):
                self.check(ce.CANNOT, f"whether pin {pin}, marked low voltage (", [(f"k:{pin}", target)],
                           self.on_mains("k", "controller"), self.place("k", part), msg=(part, pin))
            found = self.rows([(f"k:{pin}", "psu:V_POS")], self.on_mains("k", "controller"), self.place("k", part))
            self.assertTrue(found, (part, pin))
            self.assertLessEqual({lv for lv, _t in found}, {ce.CANNOT, ce.ERROR}, (part, pin))
            self.check(ce.ERROR, f"marks pin {pin} as low voltage", [("mains:RAIL", f"k:{pin}")],     # V-V5-N2: as before
                       self.on_mains("k", "controller"), self.place("k", part))

    def test_n3_a_rating_below_30_v_or_a_drives_port_settles_the_pin(self) -> None:
        on = self.on_mains("k", "controller")
        self.assertEqual(self.rows([("mega:D2", "k:IN_P"), ("mega:GND1", "k:IN_N")], on, self.place("k", "ssr5")), [])
        for part, pins in (("ssr5", ("IN_P", "IN_N")), ("usbstrip", ("USB5", "USBG")), ("stripusb", ("USB5", "USBG"))):
            sides = ce.pin_sides(ls.parse_system(on), "k", self.PARTS[part], ({"k"}, set()))
            self.assertFalse(set(pins) & set(sides), (part, sides))
        sides = ce.pin_sides(ls.parse_system(on), "k", self.PARTS["ssrU"], ({"k"}, set()))
        self.assertEqual({p: s[0] for p, s in sides.items()}, {"IN_P": "unknown", "IN_N": "unknown", "L1": "mains", "T1": "mains"})

    # N261-2: mutants V1d, B3a, TT and USB
    def test_n2_v1d_a_psu_pin_rated_between_30_v_and_the_mains_line_is_cannot(self) -> None:
        psu = [{"id": "psu", "part": "psu120", "ref": "PS1"}]
        for pin, volts in (("AC_L", 120), ("AC_N", 30)):
            self.check(ce.CANNOT, f"whether pin {pin}, rated {volts} V, is the supply's mains input or low voltage",
                       [(f"psu:{pin}", "mega:D2")], None, psu)

    def test_n2_b3a_the_lowest_of_a_pins_dcc_limits_counts(self) -> None:
        for part in ("dec1520", "dec2015"):                                    # v_max and the port's volts disagree
            wire = [("csb1:TRACK_A_1", "dec:R1", self.DCC)]
            self.check(ce.ERROR, "R1 is rated up to 15 V", wire, self.dcc(18.0), self.place("dec", part))
            self.check(ce.CANNOT, "rated up to 15 V: needs the track voltage", wire, self.dcc(None), self.place("dec", part))
            self.clean(wire, self.dcc(15.0), self.place("dec", part))

    def test_n2_tt_only_the_named_pins_of_a_track_through_part_are_quiet_on_dcc(self) -> None:
        det = self.place("det", "nce-bd20")
        self.check(ce.CANNOT, "part file nce-bd20 does not say what voltage pin GND takes",
                   [("csb1:TRACK_A_1", "det:GND", self.DCC)], self.dcc(), det)
        self.check(ce.CANNOT, "part file nce-bd20 does not say what voltage pin RELAY takes",
                   [("csb1:TRACK_A_1", "det:RELAY", self.DCC)], self.dcc(), det)

    def test_n2_usb_a_usb_pin_takes_5_v_and_no_more(self) -> None:
        self.check(ce.CANNOT, "does not say what voltage pin USB takes", [("psu:V_POS", "mega:USB")])           # 12 V
        five = self.bench()
        five["devices"][1]["supply_v"] = 5.0
        self.assertNotIn(ce.CANNOT, [lv for lv, _t in self.rows([("psu:V_POS", "mega:USB")], five)])


class Round10Tests(unittest.TestCase):
    """#261 round 10 (Ron XXIII final review at 1ad687c). Z261-2: a wire on a power link into a device in doubt.
    Ruling 3: a wire on the link from a fuse or an e-stop into a mains-side device. Z261-3, Z261-4: the nine
    surviving mutants. Z261-5: the unrated input of a supply that nothing feeds."""

    D = [{"plus": "V_POS", "minus": "V_NEG"}]
    PARTS = {**Round9Tests.PARTS,
             "relay12": _pp("relay12", [("A1", "power_in", 12.0), ("A2", "passive", 12.0), ("COM", "passive", 250.0),
                                        ("NO", "passive", 250.0)], loads=[{"plus": "A1", "minus": "A2", "volts": 12.0}]),
             "estop": _pp("estop", [("A", "passive", None), ("B", "passive", None)]),
             "allpass": _pp("allpass", [("A1", "passive", None), ("A2", "passive", None), ("COM", "passive", 250.0),
                                        ("NO", "passive", 250.0)]),
             "dcout": _pp("dcout", [("OUT", "power_out", None), ("GND", "passive", None), ("VCC", "power_in", 12.0)]),
             "psurated": _pp("psurated", [("AC_L", "power_in", 264.0), ("V_POS", "power_out", 12.0), ("V_NEG", "passive", 12.0)], drives=D),
             "usbmix": _pp("usbmix", [("L_IN", "passive", 250.0), ("L_OUT", "output", None), ("SW", "passive", None),
                                      ("U5", "power_out", None), ("UG", "passive", None)],
                           drives=[{"plus": "U5", "minus": "UG", "kind": "dc", "volts": 5.0}], loads=[{"plus": "SW", "minus": "UG"}]),
             "psuearth": _pp("psuearth", [("AC_L", "power_in", 264.0), ("GND", "passive", 264.0), ("VOUT", "power_out", None)]),
             "psu125": _pp("psu125", [("AC_L", "power_in", 125.0), ("V_POS", "power_out", None), ("V_NEG", "passive", None)], drives=D),
             "psu1249": _pp("psu1249", [("AC_L", "power_in", 124.9), ("V_POS", "power_out", None), ("V_NEG", "passive", None)], drives=D),
             "psuU0": _pp("psuU0", [("AC_L", "power_in", None), ("AC_N", "passive", None), ("V_POS", "power_out", None),
                                    ("V_NEG", "passive", None)], drives=D),
             "iso5": _pp("iso5", [("VIN", "power_in", 48.0), ("VIN_NEG", "passive", None), ("OUT_POS", "power_out", None),
                                  ("OUT_NEG", "passive", None)], drives=[{"plus": "OUT_POS", "minus": "OUT_NEG", "volts": 5.0}]),
             "reg5": _pp("reg5", [("VIN", "power_in", 15.0), ("5V", "power_out", None), ("GND", "passive", None)],
                         drives=[{"plus": "5V", "minus": "GND", "volts": 5.0}]),
             "bipolar": _pp("bipolar", [("P15", "power_out", None), ("COMM", "passive", None), ("N15", "passive", None)],
                            drives=[{"plus": "P15", "minus": "COMM", "volts": 15.0}, {"plus": "COMM", "minus": "N15", "volts": 15.0}])}
    rows, check, clean = Round8Tests.rows, Round8Tests.check, Round8Tests.clean
    place = staticmethod(Round8Tests.place)
    DC = {"net": "dc"}

    def bench(self, devices=(), links=(), **change):
        from tests.unit import test_cirkitt_checks as load_bench
        data = load_bench.bench()
        data["devices"] += [load_bench.device(d[0], d[1], 540 + 80 * n, **(d[2] if len(d) > 2 else {})) for n, d in enumerate(devices)]
        data["links"] += [load_bench.link(*l[:2], **(l[2] if len(l) > 2 else {})) for l in links]
        for ident, facts in change.items():
            next(d for d in data["devices"] if d["id"] == ident).update(facts)
        return data

    def fused(self, *more_links, fuse=None, fuse_kind="power", **change):
        """psu -> fuse -> rly, and an ac link out of the relay module (so it is on the mains side)."""
        return self.bench([("fuse", fuse_kind, fuse or {}), ("rly", "controller"), ("fan", "output")],
                          [("psu", "fuse", self.DC), ("fuse", "rly", self.DC), ("rly", "fan", {"net": "ac"})] + list(more_links), **change)

    COIL = [("psu:V_POS", "fuse:A", {"link": "psu -> fuse"}), ("fuse:B", "rly:A1", {"link": "fuse -> rly"}),
            ("rly:A2", "psu:V_NEG", {"link": "fuse -> rly"})]

    # Z261-2
    def test_z2_a_wire_on_a_power_link_into_a_device_in_doubt_is_cannot_check(self) -> None:
        places = self.place("rly", "relay12", "K1") + self.place("j", "term", "J1")
        wires = [("rly:NO", "j:A", {"link": "rly -> ld"}), ("j:B", "mega:VIN")]
        for strip in ({}, {"supply_a": 5.0}):
            data = self.bench([("strip", "power", strip), ("rly", "output"), ("ld", "output")],
                              [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "rly", self.DC), ("rly", "ld", self.DC)])
            self.check(ce.CANNOT, "the voltage on it cannot be told: needs STRIP: its output voltage (supply_v)", wires, data, places)
        # The link straight from the 12 V supply into the device in doubt is the exemption: judged as 12 V DC.
        data = self.bench([("strip", "power"), ("ld", "output")],
                          [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "ld", self.DC)])
        self.check(ce.ERROR, "D2 is rated up to 5.5 V (part file arduino-mega-2560) on 12 V DC", [("j:A", "mega:D2", {"link": "psu -> ld"})],
                   data, self.place("j", "term", "J1"))
        self.clean([("j:A", "mega:VIN", {"link": "psu -> ld"})], data, self.place("j", "term", "J1"))
        # A link held in doubt because of the device it enters still states its DC: 12 V on a 5.5 V pin stays an
        # ERROR (it is one whether the far end is 12 V or mains), and the doubt is named when no ERROR is.
        data = self.bench([("strip", "power"), ("rly", "output"), ("ld", "output")],
                          [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "rly", self.DC), ("rly", "ld", self.DC)])
        self.check(ce.ERROR, "D2 is rated up to 5.5 V (part file arduino-mega-2560) on 12 V DC (from wire W0 on link rly -> ld)",
                   [("j:A", "mega:D2", {"link": "rly -> ld"})], data, self.place("j", "term", "J1"))
        self.assertEqual([lv for lv, _t in self.rows([("j:A", "mega:D2", {"link": "rly -> ld"})], data, self.place("j", "term", "J1"))],
                         [ce.ERROR])                                                       # the ERROR stands alone
        # A link OUT of the device in doubt states nothing that can be judged (its tags are what is in doubt): the
        # same wire on strip -> ld, tagged dc with 12 V on it, reads the doubt and no ERROR, as before round 10.
        data["links"][5]["volts"] = 12.0
        self.assertEqual((data["links"][5]["from"], data["links"][5]["to"]), ("strip", "ld"))
        found = self.rows([("j:A", "mega:D2", {"link": "strip -> ld"})], data, self.place("j", "term", "J1"))
        self.assertEqual([lv for lv, _t in found], [ce.CANNOT], found)
        self.assertIn("downstream of mains with no recorded voltage: needs STRIP: its output voltage (supply_v)", found[0][1])
        found = self.rows([("j:A", "w:OUT", {"link": "rly -> ld"})], data, self.place("j", "term", "J1") + self.place("w", "dcout", "W"))
        self.assertEqual([lv for lv, _t in found], [ce.CANNOT, ce.CANNOT], found)                # the unrated pin's own row, and the doubt
        self.assertIn("W w OUT on 12 V DC (from wire W0 on link rly -> ld): part file dcout does not say", found[0][1])
        self.assertIn("the voltage on it cannot be told: needs STRIP: its output voltage (supply_v)", found[1][1])

    def test_s2_a_link_in_doubt_never_hides_what_the_pairs_other_links_state(self) -> None:
        term = self.place("j", "term", "J1")
        # Ruling 3's fuse link and a second link of the pair stated at 120 V: mains, as the wire checks read it.
        data = self.fused(("fuse", "rly", {"net": "dc", "volts": 120.0}))
        places = self.place("fuse", "fuse", "F1") + self.place("rly", "relay12", "K1")
        # Z261-2: ld is in doubt; the straight dc link from the 12 V supply is judged, whatever a second link lacks.
        strip = [("strip", "power"), ("ld", "output")]
        doubt = [("mains", "strip", {"net": "ac"}), ("strip", "ld", self.DC), ("psu", "ld", self.DC)]
        pair = self.bench(strip, doubt + [("psu", "ld", {})])
        for order in (1, -1):                                                              # in either file order
            for d in (data, pair):
                d["links"] = d["links"][::order]
            for pin in ("D2", "VIN"):
                self.check(ce.ERROR, f"U2 MEGA {pin} on mains (from wire W0 on link fuse -> rly (", [("fuse:B", f"mega:{pin}", {"link": "fuse -> rly"})],
                           data, places)
            self.check(ce.ERROR, "D2 is rated up to 5.5 V (part file arduino-mega-2560) on 12 V DC (from wire W0 on link psu -> ld)",
                       [("j:A", "mega:D2", {"link": "psu -> ld"})], pair, term)
            found = self.rows([("j:A", "mega:VIN", {"link": "psu -> ld"})], pair, term)    # takes 12 V: the doubt is left
            self.assertEqual([lv for lv, _t in found], [ce.CANNOT], found)
            self.assertIn("needs STRIP: its output voltage (supply_v)", found[0][1])
        # Two different voltages beside the doubt: which one the wire has is not known, so neither makes an ERROR.
        both = self.bench(strip, doubt + [("psu", "ld", {"net": "dc", "volts": 5.0}), ("psu", "ld", {})])
        found = self.rows([("j:A", "mega:D2", {"link": "psu -> ld"})], both, term)
        self.assertEqual([lv for lv, _t in found], [ce.CANNOT], found)
        self.assertIn("which of the 2 power links psu -> ld it details", found[0][1])
        self.assertIn("STRIP: its output voltage (supply_v)", found[0][1])

    # Ruling 3
    def test_r3_a_correctly_wired_fuse_before_a_relay_module_is_cannot_check_not_error(self) -> None:
        for fuse_part in ("fuse", "estop"):
            for data in (self.fused(), self.bench([("fuse", "power"), ("rly", "controller")],
                                                  [("psu", "fuse", self.DC), ("fuse", "rly", self.DC)], rly={"mains": True})):
                found = self.rows(self.COIL, data, self.place("fuse", fuse_part, "F1") + self.place("rly", "relay12", "K1"))
                self.assertEqual({lv for lv, _t in found}, {ce.CANNOT}, (fuse_part, found))
                self.assertTrue(all("what FUSE passes on (FUSE records no voltage of its own): draw this feed as a dc link straight "
                                    "from its supply (PSU)" in t for _lv, t in found), found)
        # The fuse in the system file only (the wire drawn from the supply), and an e-stop before an inverter.
        self.check(ce.CANNOT, "what FUSE passes on", [("psu:V_POS", "rly:A1", {"link": "fuse -> rly"})], self.fused(),
                   self.place("rly", "relay12", "K1"))
        data = self.bench([("stop", "power"), ("inv", "power"), ("fan", "output")],
                          [("psu", "stop", self.DC), ("stop", "inv", self.DC), ("inv", "fan", {"net": "ac"})])
        found = self.rows([("psu:V_POS", "stop:A", {"link": "psu -> stop"}), ("stop:B", "inv:DC_POS", {"link": "stop -> inv"})], data,
                          self.place("stop", "estop", "S1") + self.place("inv", "inverter", "K1"))
        self.assertEqual({lv for lv, _t in found}, {ce.CANNOT}, found)
        # The same wires with the link drawn straight from the supply are right: the way to clear the row.
        data = self.bench([("rly", "controller"), ("fan", "output")], [("psu", "rly", self.DC), ("rly", "fan", {"net": "ac"})])
        self.clean([("psu:V_POS", "rly:A1", {"link": "psu -> rly"}), ("rly:A2", "psu:V_NEG", {"link": "psu -> rly"})], data,
                   self.place("rly", "relay12", "K1"))

    def test_r3_wiring_that_the_files_show_on_mains_stays_an_error(self) -> None:
        places = self.place("fuse", "fuse", "F1") + self.place("rly", "relay12", "K1")
        on_mains = "K1 rly A1 on mains (from "          # by the link, or by the fuse's own pins when it is mains-side
        # The outlet, a strip in doubt or a 48 V supply also feeds the fuse; the fuse is marked; an ac link leaves it.
        for data in (self.fused(("mains", "fuse", {"net": "ac"})), self.fused(("mains", "fuse", {})),
                     self.fused(("mega", "fuse", {"kind": "logic", "net": "ac"})), self.fused(("fuse", "fan", {"net": "ac"})),
                     self.fused(fuse={"mains": True}), self.fused(psu={"mains": True}), self.fused(psu={"supply_v": 48.0})):
            self.check(ce.ERROR, on_mains, self.COIL, data, places)
        # The link's own tags, and what the files say of the device between: its draw, a control link, its kind.
        for tags in ({}, {"net": "dcc"}, {"net": "dc", "kind": "logic"}, {"net": "dc", "volts": 120.0}):
            data = self.fused()
            link = data["links"][5]                                             # fuse -> rly
            self.assertEqual((link["from"], link["to"], link.pop("net")), ("fuse", "rly", "dc"))
            link.update(tags)
            self.check(ce.ERROR, "A1 on mains (from wire W1 on link fuse -> rly (", self.COIL, data, places, tags)
        for data in (self.fused(fuse={"draw_a": 0.1}), self.fused(("mega", "fuse", {"kind": "logic"})), self.fused(fuse={"supply_a": 2.0}),
                     self.fused(fuse_kind="controller"), self.fused(fuse_kind="output")):
            self.check(ce.ERROR, on_mains, self.COIL, data, places)
        # A contact on mains: the link's wire reaches the relay's NO, or the outlet, and a Mega pin.
        # The net joins the mains pin to the 12 V that the link states: an ERROR whatever the link reads.
        self.check(ce.ERROR, "joins mains (from K1 rly NO, a mains-side device) to 12 V DC (from wire W0 on link fuse -> rly)",
                   [("fuse:B", "rly:NO", {"link": "fuse -> rly"}), ("rly:NO", "mega:D2")], self.fused(), places)
        self.check(ce.ERROR, "joins mains (from X1 MAINS RAIL, a mains-side device) to 12 V DC (from wire W0 on link fuse -> rly)",
                   [("fuse:B", "mains:RAIL", {"link": "fuse -> rly"}), ("mains:RAIL", "mega:D2")], self.fused(), places)
        # What the link states is still judged (as 12 V DC from the supply behind the fuse): a 5.5 V pin on its wire
        # is an ERROR, as it was when the link was called mains, and a 5 V coil too.
        self.check(ce.ERROR, "U2 MEGA D2 is rated up to 5.5 V (part file arduino-mega-2560) on 12 V DC (from wire W0 on link fuse -> rly)",
                   [("fuse:B", "mega:D2", {"link": "fuse -> rly"})], self.fused(), places)
        self.check(ce.ERROR, "COIL is rated up to 5 V (part file relay250) on 12 V DC (from wire W0 on link fuse -> rly)",
                   [("fuse:B", "rly:COIL", {"link": "fuse -> rly"})], self.fused(), self.place("fuse", "fuse", "F1") + self.place("rly", "relay250", "K1"))

    def test_r3_a_part_that_is_more_than_a_way_through_keeps_the_link_on_mains(self) -> None:
        # A device of kind power with no draw recorded, between the 12 V supply and a load marked mains = true: by
        # the system file it may be a fuse. Placed as a relay or an inverter part, it is not one.
        data = self.bench([("k", "power"), ("ld", "output", {"mains": True})], [("psu", "k", self.DC), ("k", "ld", self.DC)])
        term = self.place("j", "term", "J1")
        for part, pin in (("relay12", "NO"), ("relay250", "NO"), ("inverter", "AC_L")):
            found = self.rows([(f"k:{pin}", "j:A", {"link": "k -> ld"}), ("j:B", "mega:A0")], data, self.place("k", part, "K1") + term)
            self.assertTrue([t for lv, t in found if lv == ce.ERROR and "U2 MEGA A0 on mains (from wire W0 on link k -> ld (on the mains "
                             f"side, at LD: part file {part} does not show that K only passes its supply on))" in t], (part, found))
        # The same behind a real fuse: psu -> k (a relay part) -> fuse -> rly.
        data = self.bench([("k", "power"), ("fuse", "power"), ("rly", "controller"), ("fan", "output")],
                          [("psu", "k", self.DC), ("k", "fuse", self.DC), ("fuse", "rly", self.DC), ("rly", "fan", {"net": "ac"})])
        self.check(ce.ERROR, "A1 on mains (from wire W0 on link fuse -> rly (on the mains side, at RLY: part file relay250 does not show that K",
                   [("fuse:B", "rly:A1", {"link": "fuse -> rly"})], data,
                   self.place("k", "relay250", "K2") + self.place("fuse", "fuse", "F1") + self.place("rly", "relay12", "K1"))
        # Limit, stated in the README: placed as a part with passive pins only, or not placed, nothing tells it from
        # a fuse. It reads CANNOT CHECK, never OK.
        data = self.bench([("k", "power"), ("ld", "output", {"mains": True})], [("psu", "k", self.DC), ("k", "ld", self.DC)])
        for places in (self.place("k", "allpass", "K1") + term, term):
            wires = [("k:NO" if len(places) > 1 else "psu:V_NEG", "j:A", {"link": "k -> ld"}), ("j:B", "mega:GND1")]
            self.check(ce.CANNOT, "what K passes on", wires, data, places)

    # Z261-3: the six surviving mutants that moved a verdict to OK or to no row
    def test_z3_n3_class_an_unrated_marked_pin_beside_a_drives_port_is_in_doubt(self) -> None:
        data = self.bench([("k", "output", {"mains": True})])
        for pin, mark in (("L_OUT", "a logic pin (output)"), ("SW", "its low-voltage load SW/UG ([[loads]])")):
            self.check(ce.CANNOT, f"whether pin {pin}, marked low voltage ({mark}) and not rated", [(f"k:{pin}", "mega:D2")],
                       data, self.place("k", "usbmix"))
        self.assertEqual(self.rows([("k:U5", "mega:D2")], data, self.place("k", "usbmix")), [(ce.OK, one_domain_ok(1))])   # its 5 V port

    def test_z3_out_link_a_wire_of_a_link_on_another_parts_unrated_output_is_cannot(self) -> None:
        self.check(ce.CANNOT, "W w OUT on 12 V DC (from wire W0 on link psu -> csb1): part file dcout does not say what voltage pin OUT takes",
                   [("j:A", "w:OUT", {"link": "psu -> csb1"})], None, self.place("j", "term", "J1") + self.place("w", "dcout", "W"))

    def test_z3_rated_plus_a_supply_above_its_own_outputs_rating_is_an_error(self) -> None:
        data = self.bench([("d", "power", {"supply_v": 24.0})])
        self.check(ce.ERROR, "d V_POS is rated up to 12 V (part file psurated) on 24 V DC", [("d:V_POS", "j:A")], data,
                   self.place("d", "psurated", "D") + self.place("j", "term", "J1"))
        data = self.bench([("d", "power", {"supply_v": 12.0})])
        self.assertNotIn(ce.ERROR, [lv for lv, _t in self.rows([("d:V_POS", "j:A")], data,
                                                              self.place("d", "psurated", "D") + self.place("j", "term", "J1"))])

    def test_z3_out_rated_a_rated_ground_pin_of_a_supply_with_no_drives_port_is_its_mains_input(self) -> None:
        self.check(ce.ERROR, "U2 MEGA D2 on mains (from PS1 psu GND, the mains input of a low-voltage supply)", [("psu:GND", "mega:D2")],
                   None, self.place("psu", "psuearth", "PS1"))

    # Z261-4: the three that softened an ERROR to CANNOT CHECK
    def test_z4_line_edge_a_supply_input_rated_exactly_125_v_is_its_mains_input(self) -> None:
        self.assertEqual(ce.MAINS_RATED_V, 125.0)
        self.check(ce.ERROR, "U2 MEGA D2 on mains (from PS1 psu AC_L, the mains input of a low-voltage supply)", [("psu:AC_L", "mega:D2")],
                   None, self.place("psu", "psu125", "PS1"))
        self.check(ce.CANNOT, "whether pin AC_L, rated 124.9 V, is the supply's mains input or low voltage", [("psu:AC_L", "mega:D2")],
                   None, self.place("psu", "psu1249", "PS1"))

    def test_z4_board_a_supplys_plus_on_a_regulators_ground_is_an_error(self) -> None:
        data = self.bench([("d1", "power", {"supply_v": 12.0}), ("r", "controller")])
        self.check(ce.ERROR, "r GND is a ground or return pin (part file reg5) on 5 V DC (from D1 d1 OUT_POS)", [("d1:OUT_POS", "r:GND")],
                   data, self.place("d1", "iso5", "D1") + self.place("r", "reg5", "R"))

    def test_z4_ref_any_one_plus_that_is_no_minus_keeps_the_return_an_error(self) -> None:
        data = self.bench([("b", "power", {"supply_v": 15.0}), ("c", "power", {"supply_v": 15.0})])
        self.check(ce.ERROR, "r GND is a ground or return pin (part file reg5) on 15 V DC", [("b:COMM", "c:V_POS"), ("c:V_POS", "r:GND")],
                   data, self.place("b", "bipolar", "B") + self.place("c", "psu", "C") + self.place("r", "reg5", "R"))

    # Z261-5
    def test_z5_the_unrated_input_of_a_supply_that_nothing_feeds_is_cannot_check(self) -> None:
        unfed = self.bench()
        unfed["links"] = [l for l in unfed["links"] if (l["from"], l["to"]) != ("mains", "psu")]
        for data in (unfed, self.bench()):
            self.check(ce.CANNOT, "part file psuU0: whether pin AC_L is the supply's mains input or low voltage (v_max on the pin)",
                       [("psu:AC_L", "mega:D2")], data, self.place("psu", "psuU0", "PS1"))
        self.clean([("psu:V_POS", "mega:VIN")], unfed, self.place("psu", "psuU0", "PS1"))                 # its output: settled

    def test_the_d267_rows_stay_first_and_the_domain_rows_follow_them(self) -> None:
        pi = [ce.Finding(ce.ERROR, "D-267", "W1", "a"), ce.Finding(ce.ERROR, "D-267", "W2", "b")]
        domain = [ce.Finding(ce.CANNOT, ce.DOMAIN_RULE, "net", "c")]
        w = wiring([])
        with mock.patch.object(ce, "check_domains", return_value=domain):
            with mock.patch.object(ce, "check_pi_header", return_value=pi):
                found = ce.run_erc(w)
                self.assertEqual(found[:3], pi + domain)
                rest = ce.check_nets(w) + ce.check_links(w)                    # main puts its own rules before these
                self.assertEqual(found[len(found) - len(rest):], rest)
                self.assertFalse([f for f in found[3:] if f.rule in ("D-267", ce.DOMAIN_RULE)])
            self.assertEqual(ce.run_erc(w)[0], domain[0])                       # no D-267 row: the domain rows lead


def one_domain_ok(nets: int) -> str:
    return f"{nets} nets with a voltage domain: one domain each, and every input on them takes it."
