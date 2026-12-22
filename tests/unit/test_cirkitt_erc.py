"""Tests for Cirkitt Designer's wiring level: the parts library, the wiring files
(cirkitt_model.py) and the electrical rules check (cirkitt_erc.py). Text only, no hardware."""

import contextlib
import io
import pathlib
import tempfile
import unittest

from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls


def part(ident, pins, bridges=()):
    return cm.parse_part({"id": ident, "title": ident, "bridges": [list(b) for b in bridges],
                          "pins": [{"name": n, "type": t} for n, t in pins]}, ident)


PARTS = {p.id: p for p in (
    part("psu", [("V_POS", "power_out"), ("V_NEG", "passive")]),
    part("board", [("VIN", "power_in"), ("GND", "passive"), ("D2", "bidirectional"), ("IN", "input"),
                   ("OUT", "output"), ("NC", "no_connect")]),
    part("detector", [("GND", "passive"), ("LOGIC", "open_collector"), ("SENSE_IN", "passive"),
                      ("SENSE_OUT", "passive")], bridges=[("SENSE_IN", "SENSE_OUT")]),
    part("rail", [("RAIL", "passive")]),
    part("resistor", [("1", "passive"), ("2", "passive")]),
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


class ErcTests(unittest.TestCase):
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

    def test_resistor_to_a_supply_is_a_pull_up(self) -> None:
        findings = self.pull_up(ce.run_erc(wiring([("W1", "det:LOGIC", "mega:D2", {"net": "OCC"}),
                                                   ("W2", "r1:1", "mega:D2", {"net": "OCC"}),
                                                   ("W3", "r1:2", "psu:V_POS", {"net": "12V"})])))
        self.assertEqual([f.level for f in findings], [ce.OK])
        self.assertIn("pulled up by R1 Pull-up 1", findings[0].text)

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
                            ("RTC_BAT", "passive"), ("UART_TX", "output")],
         bridges=[("GND", "GND_H6"), ("GND", "FAN_GND")]),
    part("raspberry-pi-4", [("GPIO2", "bidirectional"), ("USB_1", "passive")]),
    part("raspberry-pi-psu-27w", [("V_OUT", "power_out"), ("GND", "passive")]),
    part("raspberry-pi-cooler", [("FAN_5V", "power_in"), ("FAN_GND", "passive")]),
    part("raspberry-pi-nvme-base", [("PCIE_5V", "power_in")]),
    part("raspberry-pi-rtc-battery", [("BAT_POS", "passive")]),
    part("mega-like", [("5V", "power_out"), ("GND1", "passive"), ("D2", "bidirectional"), ("USB", "passive")]),
    part("csb1-like", [("TRACK_A_1", "output"), ("TRACK_A_2", "output"), ("USB", "passive")]),
)}


class PiHeaderTests(unittest.TestCase):
    """S60, D-267: nothing is wired to the Raspberry Pi's header pins. USB-A only to USB pins of other parts;
    USB-C power only from a Pi supply; FAN, J20 and RTC_BAT only to their own accessory parts."""

    def d267(self, wires):
        parts = dict(PARTS, **PI_PARTS)
        places = [{"id": "pi", "part": "raspberry-pi-5", "ref": "U1"}, {"id": "pi4", "part": "raspberry-pi-4", "ref": "U2"},
                  {"id": "supply", "part": "raspberry-pi-psu-27w", "ref": "PS1"},
                  {"id": "cooler", "part": "raspberry-pi-cooler", "ref": "M1"},
                  {"id": "nvme", "part": "raspberry-pi-nvme-base", "ref": "U3"},
                  {"id": "bat", "part": "raspberry-pi-rtc-battery", "ref": "BT1"},
                  {"id": "mega", "part": "mega-like", "ref": "U4"}, {"id": "csb1", "part": "csb1-like", "ref": "U5"},
                  {"id": "psu", "part": "psu", "ref": "PS2"}]
        places = [dict(p, title=p["id"]) for p in places]      # "pi" is not a device in system(): it needs a title
        data = {"schema_version": 1, "place": places,
                "wires": [{"id": f"W{i:03}", "from": a, "to": b} for i, (a, b) in enumerate(wires, 1)]}
        return [f for f in ce.run_erc(cm.parse_wiring(system(), parts, [("bench.toml", data)])) if f.rule == "D-267"]

    def assertError(self, wires, *names):
        found = self.d267(wires)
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
        for ident in ("raspberry-pi-psu-27w", "raspberry-pi-cooler", "raspberry-pi-fan", "raspberry-pi-nvme-base",
                      "raspberry-pi-rtc-battery"):
            self.assertFalse(ce.is_pi_part(ident), ident)
        self.assertError([("pi4:GPIO2", "mega:D2")], "pi4")
        self.assertFalse(self.d267([("pi4:USB_1", "mega:USB")]))

    def test_the_connector_table_matches_the_part_file(self) -> None:
        # D-527: the pins in PI_CONNECTORS are the part file's USB_A, USB_C, FAN and J20 connectors, and RTC_BAT.
        import tomllib
        data = tomllib.loads((cm.PARTS_DIR / "raspberry-pi-5.toml").read_text(encoding="utf-8"))
        conns = {c["id"]: tuple(c["pins"]) for c in data["connectors"]}
        for conn in ("USB_A", "USB_C", "FAN", "J20"):
            self.assertEqual(conns[conn], ce.PI_CONNECTORS[conn][0], conn)
        self.assertIn("RTC_BAT", conns["OTHER"])
        self.assertEqual(set(conns["USB_A"] + conns["USB_C"]), set(ce.PI_USB_PINS))

    def test_same_wording_as_the_inventory_rule(self) -> None:
        from services.pi_services import kitt_inventory as ki
        self.assertEqual(ce.PI_HEADER_RULE, ki.PI_HEADER_RULE)


class RealFileTests(unittest.TestCase):
    def test_test_track_wiring(self) -> None:
        w = cm.load_wiring()
        self.assertIn("test-track.toml", w.files)
        findings = ce.run_erc(w)
        self.assertFalse([f for f in findings if f.level == ce.ERROR], findings)
        self.assertTrue(all(wire.status == ls.PLACEHOLDER for wire in w.wires))
        # No Mega pins yet: its pin map is being changed elsewhere.
        self.assertNotIn("mega", w.places)

    def test_command_line(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            status = ce.main(["--nets"])
        self.assertIn("TRACK_A_2", out.getvalue())
        # 1 exactly when an ERROR is listed (the inventory cross-checks run on the real files too).
        self.assertEqual(status, 1 if "== ERROR" in out.getvalue() else 0)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(ce.main(["--system", "/nonexistent/kitt.toml"]), 2)


if __name__ == "__main__":
    unittest.main()
