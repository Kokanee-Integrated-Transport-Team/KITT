"""Tests for KITT LINK's Sensors, System and Wiring tabs: link_sensors.py, link_system.py and the
GUI's markup helpers. Text only, no GTK window, no hardware."""

import copy
import pathlib
import tomllib
import unittest
import xml.etree.ElementTree as ET

from services.pi_services import link_decode as ld
from services.pi_services import link_layout as lay
from services.pi_services import link_monitor as lm
from services.pi_services import link_sensors as lsn
from services.pi_services import link_system as ls

REPO = pathlib.Path(__file__).resolve().parents[2]
OVAL = REPO / "kitt" / "layouts" / "oval-4x8"
SVG = "{http://www.w3.org/2000/svg}"


def raw_system() -> dict:
    with open(ls.DEFAULT_SYSTEM, "rb") as f:
        return tomllib.load(f)


def monitor(layout: bool = True) -> lm.MonitorState:
    state = lm.MonitorState()
    if layout:
        state.layout = lay.LayoutState(lay.load_layout(OVAL))
    return state


def feed(state: lm.MonitorState, ts: float, link: str, line: str, direction: str = "rx") -> None:
    state.ingest(lm.Event(ts=ts, link=link, dir=direction, line=line, mono=ts))


class SystemFileTests(unittest.TestCase):
    def setUp(self) -> None:
        self.system = ls.load_system()

    def test_loads_and_boxes_do_not_overlap(self) -> None:
        devices = list(self.system.devices.values())
        self.assertGreater(len(devices), 10)
        for i, a in enumerate(devices):
            for b in devices[i + 1:]:
                overlap = a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
                self.assertFalse(overlap, f"{a.id} overlaps {b.id}")

    def test_every_line_is_square_and_ends_on_its_boxes(self) -> None:
        for link in self.system.links:
            points = ls.route(self.system, link)
            for a, b in zip(points, points[1:]):
                self.assertTrue(a[0] == b[0] or a[1] == b[1], f"{link.src}->{link.dst} has a slanted segment")
            for device, point in ((self.system.devices[link.src], points[0]),
                                  (self.system.devices[link.dst], points[-1])):
                on_edge = ((point[0] in (device.x, device.x + device.w) and device.y <= point[1] <= device.y + device.h)
                           or (point[1] in (device.y, device.y + device.h) and device.x <= point[0] <= device.x + device.w))
                self.assertTrue(on_edge, f"{link.src}->{link.dst} does not end on {device.id}")

    def test_lines_do_not_cross_other_boxes(self) -> None:
        for link in self.system.links:
            points = ls.route(self.system, link)
            for device in self.system.devices.values():
                if device.id in (link.src, link.dst):
                    continue
                for (ax, ay), (bx, by) in zip(points, points[1:]):
                    lo_x, hi_x, lo_y, hi_y = min(ax, bx), max(ax, bx), min(ay, by), max(ay, by)
                    inside = lo_x < device.x + device.w and hi_x > device.x and lo_y < device.y + device.h and hi_y > device.y
                    self.assertFalse(inside, f"{link.src}->{link.dst} runs through {device.id}")

    def test_committed_drawings_are_up_to_date(self) -> None:
        self.assertEqual(ls.main(["--check"]), 0, "run python3 -m services.pi_services.link_system --write")

    def test_known_hardware_matches_the_firmware_notes(self) -> None:
        labels = {(l.src, l.dst, l.kind): l.label for l in self.system.links}
        self.assertIn("pin 24", labels[("mega", "bd20", "logic")])
        self.assertIn("pin 17", labels[("mega", "rfid", "logic")])
        self.assertIn("/dev/ttyUSB0", labels[("pi", "csb1", "logic")])
        self.assertIn("D20", labels[("mega", "pca", "logic")])          # signal drivers on the Mega's I2C, not the Pi (D-267)
        self.assertNotIn(("pi", "pca", "logic"), labels)
        signals = (OVAL / "block_signals.toml").read_text()
        self.assertIn('occupancy = { kind = "mega", name = "B1" }', signals)
        self.assertNotIn("bus = 1", signals)


class PlaceholderMarkingTests(unittest.TestCase):
    """The owner asked that placeholders are clearly marked as placeholders."""

    def setUp(self) -> None:
        self.system = ls.load_system()

    def test_every_placeholder_device_says_placeholder_and_is_dashed(self) -> None:
        for mode in ls.MODES:
            root = ET.fromstring(ls.render_svg(self.system, mode))
            for group in root.iter(f"{SVG}g"):
                ident = group.get("data-device")
                if ident is None:
                    continue
                texts = [t.text for t in group.iter(f"{SVG}text")]
                rect = group.find(f"{SVG}rect")
                if self.system.devices[ident].status == ls.PLACEHOLDER:
                    self.assertIn("PLACEHOLDER", texts, f"{mode}: {ident}")
                    self.assertIsNotNone(rect.get("stroke-dasharray"), f"{mode}: {ident}")
                else:
                    self.assertNotIn("PLACEHOLDER", texts, f"{mode}: {ident}")
                    self.assertIsNone(rect.get("stroke-dasharray"), f"{mode}: {ident}")

    def test_wiring_drawings_say_do_not_wire_and_mark_placeholder_wires(self) -> None:
        for mode in ("power", "logic"):
            svg = ls.render_svg(self.system, mode)
            self.assertIn("DRAFT WITH PLACEHOLDERS", svg)
            self.assertIn("DO NOT WIRE FROM THIS", svg)
            self.assertIn("NOT checked against the layout", svg)
            for number, src, dst, what, status, placeholder in ls.schedule_rows(self.system, mode):
                self.assertEqual(status == "PLACEHOLDER", placeholder, number)
            dashed = [p for p in ET.fromstring(svg).iter(f"{SVG}polyline") if p.get("stroke-dasharray")]
            wanted = [l for l in self.system.links if l.kind == mode and l.status == ls.PLACEHOLDER]
            self.assertEqual(len(dashed), len(wanted))

    def test_details_flag_placeholders(self) -> None:
        lines = ls.details(self.system, "estop", None)
        self.assertIn(("placeholder", "PLACEHOLDER: not known yet. Nothing here has been checked."), lines)
        lines = ls.details(self.system, "csb1", ls.Health(ls.OK, "power ON"))
        self.assertTrue(any("not checked against the layout" in text for _, text in lines))
        self.assertTrue(any(text.startswith("PLACEHOLDER power <- Emergency stop") for _, text in lines))


class SystemParseTests(unittest.TestCase):
    def test_rejects_a_link_to_an_unknown_device(self) -> None:
        data = raw_system()
        data["links"][0]["to"] = "nowhere"
        with self.assertRaises(ls.SystemError_):
            ls.parse_system(data)

    def test_rejects_unknown_status_and_live_keys(self) -> None:
        for key, value in (("status", "maybe"), ("live", "toaster")):
            data = copy.deepcopy(raw_system())
            data["devices"][0][key] = value
            with self.assertRaises(ls.SystemError_, msg=key):
                ls.parse_system(data)

    def test_a_link_output_must_be_text(self) -> None:
        # S58 round 8: a booster output link's output terminal (e.g. "OUT_1") is text; absent means "".
        data = raw_system()
        self.assertEqual(ls.parse_system(data).links[0].elec.output, "")
        data["links"][0]["output"] = "OUT_1"
        self.assertEqual(ls.parse_system(data).links[0].elec.output, "OUT_1")
        data["links"][0]["output"] = 1
        with self.assertRaises(ls.SystemError_):
            ls.parse_system(data)

    def test_dcc_source_is_true_false_or_unset(self) -> None:
        # S58 round 11: dcc_source says whether a device makes DCC track power; unset is None.
        data = raw_system()
        self.assertIsNone(ls.parse_system(data).devices[data["devices"][0]["id"]].elec.dcc_source)
        for value in (True, False):
            data["devices"][0]["dcc_source"] = value
            self.assertIs(ls.parse_system(data).devices[data["devices"][0]["id"]].elec.dcc_source, value)
        for bad in ("yes", 1):
            data["devices"][0]["dcc_source"] = bad
            with self.assertRaises(ls.SystemError_, msg=bad):
                ls.parse_system(data)

    def test_rejects_a_box_outside_the_drawing(self) -> None:
        data = raw_system()
        data["devices"][0]["x"] = data["width"]
        with self.assertRaises(ls.SystemError_):
            ls.parse_system(data)

    def test_click_finds_the_device(self) -> None:
        system = ls.load_system()
        csb1 = system.devices["csb1"]
        self.assertEqual(ls.device_at(system, csb1.x + 5, csb1.y + 5), "csb1")
        self.assertIsNone(ls.device_at(system, 5, 5))


class SensorBookTests(unittest.TestCase):
    def test_keeps_the_previous_different_value(self) -> None:
        book = lsn.SensorBook()
        book.update("rfid", "rx", "OCC B1 CLEAR", 1.0)
        book.update("rfid", "rx", "OCC B1 CLEAR", 2.0)
        book.update("rfid", "rx", "OCC B1 OCCUPIED", 3.0)
        self.assertEqual(book.reading("occ:B1").value, "OCCUPIED")
        self.assertEqual((book.previous["occ:B1"].value, book.previous["occ:B1"].ts), ("CLEAR", 2.0))
        self.assertEqual(book.heard_ts("rfid"), 3.0)

    def test_track_alert_is_a_fault_until_normal(self) -> None:
        book = lsn.SensorBook()
        book.update("csb1", "rx", "<* TRACK A ALERT FAULT *>", 1.0)
        self.assertEqual(book.faults("csb1"), ["track A FAULT"])
        self.assertEqual(book.faults("csb1", "B"), [])
        book.update("csb1", "rx", "<* TRACK A NORMAL (after 20msec/20msec) 41mA *>", 2.0)
        self.assertEqual(book.faults("csb1"), [])
        self.assertEqual(book.reading("current:A").value, "41 mA")

    def test_track_alert_ends_on_restart_or_power_change(self) -> None:
        for line in ("<iDCC-EX V-5.6.6 / MEGA / STANDARD_MOTOR_SHIELD G-devel>", "<p0>", "<p0 A>"):
            book = lsn.SensorBook()
            book.update("csb1", "rx", "<* TRACK A ALERT FAULT *>", 1.0)
            book.update("csb1", "rx", line, 2.0)
            self.assertEqual(book.faults("csb1"), [], line)
            self.assertEqual(book.previous["alert:A"].value, "FAULT", line)
        # Another track's letter, or a track name (which output is open, D-440), ends no alert on A.
        for line in ("<p1 B>", "<p1 MAIN>"):
            book = lsn.SensorBook()
            book.update("csb1", "rx", "<* TRACK A ALERT FAULT *>", 1.0)
            book.update("csb1", "rx", line, 2.0)
            self.assertEqual(book.faults("csb1"), ["track A FAULT"], line)

    def test_commands_sent_are_not_readings(self) -> None:
        book = lsn.SensorBook()
        book.update("rfid", "tx", "OCC B1 OCCUPIED", 1.0)
        self.assertIsNone(book.reading("occ:B1"))


class SensorRowTests(unittest.TestCase):
    def rows(self, state, now):
        return {row.key: row for row in lsn.sensor_rows(state, now, lm.fmt_age, ls.load_system())}

    def test_a_backward_wall_step_does_not_make_a_silent_detector_fresh(self) -> None:
        # UL6: the report's wall stamp is 26 min (1560 s) ahead of the wall clock after a step back; ages use mono.
        state = monitor()
        state.ingest(lm.Event(ts=1600.0, link="rfid", dir="rx", line="OCC B1 OCCUPIED", mono=10.0))
        row = self.rows(state, 40.0)["occ:B1"]
        self.assertEqual(row.health, lsn.STALE)
        self.assertIn("silent", row.now)
        self.assertEqual(ls.live_health(state, 40.0, lm.fmt_age)["mega"].health, ls.STALE)

    def test_a_report_with_no_monotonic_stamp_shows_its_age_as_not_known(self) -> None:
        state = monitor()
        state.ingest(lm.Event(ts=10.0, link="rfid", dir="rx", line="OCC B1 OCCUPIED"))     # no mono
        row = self.rows(state, 11.0)["occ:B1"]
        self.assertEqual(row.health, lsn.STALE)
        self.assertIn(ld.AGE_UNKNOWN, row.now)
        self.assertIn(ld.AGE_UNKNOWN, lsn.row_cells(row, 11.0, lm.fmt_age)[4])
        self.assertEqual(ld.age_text(lm.fmt_age, 11.0, None), "time not known")

    def test_b1_detector_live_then_stale(self) -> None:
        state = monitor()
        feed(state, 10.0, "rfid", "OCC B1 OCCUPIED")
        self.assertEqual(self.rows(state, 11.0)["occ:B1"].health, lsn.OK)
        stale = self.rows(state, 10.0 + lsn.STALE_S + 1)["occ:B1"]
        self.assertEqual(stale.health, lsn.STALE)
        self.assertIn("silent", stale.now)

    def test_blocks_without_detectors_and_planned_sensors_are_placeholders(self) -> None:
        rows = self.rows(monitor(), 1.0)
        self.assertEqual(rows["block:north_main"].health, lsn.PLACEHOLDER)
        for device in ("lift", "elevator", "fridge", "ir", "loadcell"):
            self.assertEqual(rows[f"device:{device}"].health, lsn.PLACEHOLDER)
            self.assertIn("PLACEHOLDER", rows[f"device:{device}"].now)

    def test_csb1_readings_are_not_shown_as_current_when_unseen(self) -> None:
        state = monitor()
        feed(state, 1.0, "csb1", "<p1>")
        row = self.rows(state, 2.0)["power"]
        self.assertEqual(row.health, lsn.STALE)          # no usbmon, no tapped program: not visible
        self.assertIn("NOT VISIBLE", row.now)
        self.assertEqual(row.last.value, "ON")

    def test_rfid_error_is_a_fault_only_while_recent(self) -> None:
        state = monitor()
        feed(state, 1.0, "rfid", "TAG 0A1B2C3D4E")
        feed(state, 2.0, "rfid", "ERR checksum")
        self.assertEqual(self.rows(state, 3.0)["rfid"].health, lsn.FAULT)
        self.assertEqual(self.rows(state, 2.0 + lsn.ERROR_SHOW_S + 1)["rfid"].health, lsn.OK)

    def test_rfid_error_after_a_tag_is_a_fault_after_a_backward_wall_step(self) -> None:
        # UL6: the error's wall stamp (400) is behind the tag's (1000), but by mono it came after.
        state = monitor()
        state.ingest(lm.Event(ts=1000.0, link="rfid", dir="rx", line="TAG 0A1B2C3D4E", mono=1.0))
        state.ingest(lm.Event(ts=400.0, link="rfid", dir="rx", line="ERR checksum", mono=2.0))
        self.assertEqual(self.rows(state, 3.0)["rfid"].health, lsn.FAULT)


class LiveHealthTests(unittest.TestCase):
    def test_devices_follow_what_was_seen(self) -> None:
        system = ls.load_system()
        state = monitor()
        feed(state, 1.0, "rfid", "OCC B1 CLEAR")
        live = ls.live_health(state, 2.0, lm.fmt_age)
        health = ls.device_health(system, live)
        self.assertEqual(health["mega"].health, ls.OK)
        self.assertEqual(health["bd20"].health, ls.OK)
        self.assertEqual(health["estop"].health, ls.PLACEHOLDER)
        self.assertEqual(health["csb1"].health, ls.STALE)      # nothing watches the CSB1 here
        self.assertEqual(health["power_leds"].health, ls.UNWATCHED)
        later = ls.device_health(system, ls.live_health(state, 60.0, lm.fmt_age))
        self.assertEqual(later["mega"].health, ls.STALE)

    def test_a_track_fault_marks_the_csb1_and_main_track(self) -> None:
        state = monitor()
        feed(state, 1.0, "csb1", "<* TRACK A ALERT FAULT *>")
        live = ls.live_health(state, 2.0, lm.fmt_age)
        self.assertEqual(live["csb1"].health, ls.FAULT)
        self.assertEqual(live["track:main"].health, ls.FAULT)

    def test_system_drawing_renders_with_live_health(self) -> None:
        system = ls.load_system()
        state = monitor()
        live = ls.live_health(state, 1.0, lm.fmt_age)
        svg = ls.render_svg(system, "system", ls.device_health(system, live), live, selected="csb1")
        ET.fromstring(svg)
        self.assertIn("VIEW ONLY", svg)


class GuiMarkupTests(unittest.TestCase):
    def test_detail_markup_escapes_text(self) -> None:
        from services.pi_services import link_monitor_gui as gui

        row = lsn.SensorRow("x", "a <b>", "where & when", lsn.OK, "<p1>",
                            lsn.Reading("<p1>", 1.0, 1.0, "<p1>"), None, ["1 < 2"])
        markup = gui.sensor_detail_markup(row, 2.0)
        self.assertIn("a &lt;b&gt;", markup)
        self.assertIn("where &amp; when", markup)
        self.assertNotIn("<p1>", markup)
        device = gui.device_detail_markup(ls.details(ls.load_system(), "mega", None))
        self.assertIn("Arduino Mega 2560", device)
        self.assertIn("pin 24 &lt;- BD20 OUT", device)


if __name__ == "__main__":
    unittest.main()
