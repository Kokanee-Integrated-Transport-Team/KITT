"""Tests for cirKITT Designer's drawing (cirkitt_scene.py) and the tab's non-GTK parts
(cirkitt_gui.py: the PNG render, fitting, the Simulate list). No window, no hardware."""

import importlib.util
import pathlib
import sys
import unittest
from unittest import mock

from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_gui as cgui
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_scene as cs
from services.pi_services import link_system as ls
from tests.unit import test_cirkitt_erc as bench


class SceneTests(unittest.TestCase):
    def setUp(self) -> None:
        self.wiring = bench.wiring([("W1", "track:RAIL", "det:SENSE_IN", {"net": "DCC", "colour": "red/black", "awg": 14}),
                                    ("W2", "det:SENSE_OUT", "blk:RAIL", {"net": "DCC"}),
                                    ("W3", "det:LOGIC", "mega:D2", {"status": "known"})])
        self.scene = cs.build_scene(self.wiring)

    def test_parts_stand_in_columns_along_the_wires(self) -> None:
        track, det, blk = (self.scene.boxes[p] for p in ("track", "det", "blk"))
        self.assertGreater(det.x, track.x + track.w)
        self.assertGreater(blk.x, det.x + det.w)
        self.assertEqual(set(det.pins), {"SENSE_IN", "SENSE_OUT", "LOGIC"})
        self.assertTrue(det.pins["SENSE_IN"].left)
        self.assertFalse(det.pins["SENSE_OUT"].left)

    def test_a_box_says_how_sure_it_is(self) -> None:
        blk = self.scene.boxes["blk"]
        self.assertEqual(blk.mark, "PLACEHOLDER")
        self.assertTrue(blk.placeholder)          # a wiring-only item is a placeholder until marked known

    def test_wires_start_and_end_on_their_pins(self) -> None:
        trace = next(t for t in self.scene.traces if t.wire == "W1")
        self.assertEqual(trace.points[0], self.scene.boxes["track"].pins["RAIL"].at)
        self.assertEqual(trace.points[-1], self.scene.boxes["det"].pins["SENSE_IN"].at)
        self.assertEqual(trace.rgb, cs.COLOURS["red"])
        self.assertAlmostEqual(trace.width, cs.wire_width(14))
        self.assertTrue(trace.dashed)                                  # a placeholder wire
        self.assertFalse(next(t for t in self.scene.traces if t.wire == "W3").dashed)
        self.assertIn("14 AWG", trace.label)

    def test_colours_and_widths(self) -> None:
        self.assertEqual(cs.wire_rgb(""), cs.UNKNOWN_RGB)
        self.assertEqual(cs.wire_rgb("Yellow, black"), cs.COLOURS["yellow"])
        self.assertEqual(cs.wire_rgb("teal"), cs.UNKNOWN_RGB)
        self.assertLess(cs.wire_width(30), cs.wire_width(12))

    def test_hits(self) -> None:
        box = self.scene.boxes["det"]
        self.assertEqual(cs.hit(self.scene, (box.x + box.w / 2, box.y + 5)), ("place", "det"))
        trace = next(t for t in self.scene.traces if t.wire == "W2")
        a, b = trace.points[0], trace.points[1]
        self.assertEqual(cs.hit(self.scene, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2)), ("wire", "W2"))
        self.assertIsNone(cs.hit(self.scene, (self.scene.left - 50, self.scene.top - 50)))

    def test_details_and_schedule(self) -> None:
        text = "\n".join(cs.place_details(self.wiring, "det"))
        self.assertIn("U2  DET", text)
        self.assertIn("W1: SENSE_IN -> TR1 RAIL (DCC)", text)
        text = "\n".join(cs.wire_details(self.wiring, "W1"))
        self.assertIn("Colour: red/black", text)
        self.assertIn("Gauge: 14 AWG (2.1 mm\u00b2)", text)
        self.assertIn("Length: not recorded", text)
        rows = cs.schedule_rows(self.wiring)
        self.assertEqual(rows[0][0], "W1")
        self.assertEqual(rows[1][4:7], ("?", "?", "?"))

    def test_the_real_test_track_lays_out(self) -> None:
        wiring = cm.load_wiring()
        scene = cs.build_scene(wiring)
        self.assertEqual([t.wire for t in scene.traces], [w.id for w in wiring.wires])
        self.assertEqual(cs.overlaps(scene), [])           # no box, no label, no wire behind a box

    def test_the_real_drawing_fills_its_space(self) -> None:
        # The Design panel's drawing space in a 1600 x 900 window. It used a third of the width before.
        scene = cs.build_scene(cm.load_wiring(), {p: "confirmed" for p in cm.load_wiring().places})
        scale, _offset = cgui.fit_view(scene, 1288, 308)
        self.assertGreaterEqual(scene.width * scale, 0.85 * 1288)
        self.assertGreaterEqual(scene.height * scale, 0.75 * 308)
        self.assertEqual(cs.overlaps(scene), [])

    def test_texts_fit_their_boxes(self) -> None:
        for box in cs.build_scene(cm.load_wiring()).boxes.values():
            self.assertEqual(" ".join(box.title_lines).split(), f"{box.ref} {box.title}".split())
            for line in box.title_lines:
                self.assertLessEqual(cs.text_width(line, cs.TITLE_PX, True), box.w - 12, box.place)
            self.assertLessEqual(cs.text_width(box.part_text, cs.TEXT_PX), box.w - 6, box.place)

    def test_nothing_overlaps_in_any_wiring(self) -> None:
        import random
        pins = [f"{p.id}:{pin.name}" for p in self.wiring.places.values() for pin in self.wiring.part_of(p.id).pins]
        for seed in range(300):
            pick = random.Random(seed)
            wires = [(f"W{i}", *pick.sample(pins, 2), {"net": pick.choice(["DCC", "12V", "A_LONG_NET_NAME"])})
                     for i in range(pick.randint(0, 12))]
            scene = cs.build_scene(bench.wiring(wires))
            self.assertEqual(cs.overlaps(scene), [], (seed, wires))
            for trace, wire in zip(scene.traces, wires):              # each wire ends on its own pins
                for point, end in ((trace.points[0], wire[1]), (trace.points[-1], wire[2])):
                    place, pin = end.split(":")
                    box = scene.boxes[place]
                    self.assertIn(point, [m.at for m in box.marks() if m.name == pin], (seed, trace.wire))

    def test_overlaps_are_found(self) -> None:
        self.scene.boxes["blk"].x = self.scene.boxes["det"].x
        self.scene.boxes["blk"].y = self.scene.boxes["det"].y
        self.assertTrue(any("box det" in o and "box blk" in o for o in cs.overlaps(self.scene)))


class TabPartsTests(unittest.TestCase):
    def test_text_sits_on_whole_pixel_rows(self) -> None:
        """Between two rows cairo cuts the top of small letters off. A stand-in for pycairo: no pycairo needed."""
        cairo = mock.MagicMock()
        cr = cairo.Context.return_value
        cr.text_extents.return_value.x_advance = 20.0
        cr.user_to_device.side_effect = lambda x, y: (x * 0.937 + 3.3, y * 0.937 + 7.7)
        cr.device_to_user.side_effect = lambda x, y: ((x - 3.3) / 0.937, (y - 7.7) / 0.937)
        with mock.patch.dict(sys.modules, {"cairo": cairo}):
            cgui.render_png(cs.build_scene(cm.load_wiring()), 800, 500, 0.937, (3.3, 7.7))
        calls = cr.method_calls
        rows = [before.args[1] * 0.937 + 7.7 for before, call in zip(calls, calls[1:]) if call[0] == "show_text"]
        self.assertGreater(len(rows), 50)
        for row in rows:
            self.assertAlmostEqual(row, round(row), places=6)

    @unittest.skipUnless(importlib.util.find_spec("cairo"), "pycairo (python3-cairo) is not installed")
    def test_render_is_a_png(self) -> None:
        wiring = cm.load_wiring()
        scene = cs.build_scene(wiring)
        scale, offset = cgui.fit_view(scene, 800, 500)
        data = cgui.render_png(scene, 800, 500, scale, offset, ("wire", "W003"))
        self.assertTrue(data.startswith(b"\x89PNG"))
        self.assertTrue(cgui.render_png(None, 200, 100, 1.0, (0, 0), error="cannot read").startswith(b"\x89PNG"))

    def test_fit_keeps_the_whole_drawing_in_view(self) -> None:
        scene = cs.build_scene(cm.load_wiring())
        scale, (ox, oy) = cgui.fit_view(scene, 1000, 600)
        self.assertGreaterEqual(scene.left * scale + ox, -0.01)
        self.assertLessEqual((scene.left + scene.width) * scale + ox, 1000.01)
        self.assertGreaterEqual(scene.top * scale + oy, -0.01)
        self.assertLessEqual((scene.top + scene.height) * scale + oy, 600.01)

    def test_simulate_list_is_worst_first(self) -> None:
        rows = cgui.simulate_rows(ls.load_system(), cm.load_wiring())
        order = [cgui.VERDICT_ORDER[r[0]] for r in rows]
        self.assertEqual(order, sorted(order))
        verdicts = {r[0] for r in rows}
        self.assertIn(cc.OK, verdicts)
        self.assertIn(ce.INFO, verdicts)
        self.assertTrue(any("Needs:" in r[3] for r in rows if r[0] == cc.CANNOT))
        self.assertEqual(cgui.simulate_rows(None, None), [])

    def test_simulate_list_with_an_unreadable_inventory(self) -> None:
        rows = cgui.simulate_rows(ls.load_system(), cm.load_wiring(), None,
                                  inventory_error="bad TOML at line 3")
        cannot = [r for r in rows if r[2] == "inventory"]
        self.assertEqual(len(cannot), 1)
        self.assertEqual(cannot[0][0], ce.CANNOT)
        self.assertIn("bad TOML at line 3", cannot[0][3])
        self.assertIn("commissioned", cannot[0][3])

    def test_simulate_list_with_bad_settings_and_an_unreadable_inventory(self) -> None:
        rows = cgui.simulate_rows(ls.load_system(), cm.load_wiring(), None, {}, "the defaults", "s.toml: bad",
                                  inventory_error="bad TOML at line 3")
        self.assertEqual(rows[0][:3], (ce.ERROR, "cirKITT settings", "settings file"))
        self.assertEqual([r[2] for r in rows if r[2] == "threshold checks"], ["threshold checks"])
        inventory = [r for r in rows if r[2] == "inventory"]
        self.assertEqual(len(inventory), 1)
        self.assertEqual(inventory[0][0], ce.CANNOT)

    def test_model_on_the_real_files_shows_csb1_retired(self) -> None:
        model = cgui.Model(ls.DEFAULT_SYSTEM)
        box = model.scene.boxes["csb1"]
        self.assertEqual(box.stage, "retired")
        self.assertTrue(box.badge.startswith("RETIRED"))

    def test_a_badge_too_wide_for_its_box_shows_retired_alone(self) -> None:
        word = "RETIRED: burn damage in the 120 V fault (D-206)"
        measure = lambda t: len(t) * 4.9 + 8          # about 9 px bold: 47 characters is about 230 px
        self.assertEqual(cgui.fit_badge(word, 190 - 18, measure), "RETIRED")
        self.assertEqual(cgui.fit_badge(word, 400, measure), word)
        self.assertEqual(cgui.fit_badge("PROTOTYPE", 60, measure), "PROTOTYPE")
        self.assertLessEqual(measure(cgui.fit_badge(word, 190 - 18, measure)), 190 - 18)

    def test_model_reports_a_bad_file(self) -> None:
        model = cgui.Model(ls.REPO / "no-such-file.toml")
        self.assertIsNone(model.scene)
        self.assertIn("cannot read", model.error)


class BuildExportTests(unittest.TestCase):
    def test_no_build_export_from_an_unreviewed_draft(self) -> None:
        model = cgui.Model(ls.DEFAULT_SYSTEM)
        self.assertEqual(cgui.build_export_allowed(model), (True, ""))
        model.editing = True
        allowed, why = cgui.build_export_allowed(model)
        self.assertFalse(allowed)
        self.assertIn("UNREVIEWED DRAFT", why)
        model.editing, model.wiring = False, None
        self.assertFalse(cgui.build_export_allowed(model)[0])


class NoPycairoTests(unittest.TestCase):
    def test_drawing_unavailable_says_why(self) -> None:
        from unittest import mock
        with mock.patch("importlib.util.find_spec", return_value=None):
            self.assertIn("python3-cairo", cgui.drawing_unavailable())
        if importlib.util.find_spec("cairo") is not None:
            self.assertEqual(cgui.drawing_unavailable(), "")


class SettingsInSimulateTests(unittest.TestCase):
    """S61 review F1: Simulate uses the given settings, flags them once, and names a refused file."""

    def test_simulate_uses_the_settings(self):
        from services.pi_services import cirkitt_checks as cc
        from services.pi_services import cirkitt_gui as gui
        from services.pi_services import cirkitt_model as model
        from services.pi_services import link_system as links
        rows = gui.simulate_rows(links.load_system(), model.load_wiring(), settings={"psu_warn_share": 0.4},
                                 settings_source="s.toml")
        flags = [r for r in rows if r[2] == "setting out of range"]
        self.assertEqual(len(flags), 1)
        self.assertIn("set in s.toml", flags[0][3])
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def model_with(self, text):
        """A GUI Model of the repository files, with ``text`` as its settings file."""
        import tempfile
        from unittest import mock
        from services.pi_services import cirkitt_checks as cc
        from services.pi_services import cirkitt_gui as gui
        from services.pi_services import link_system as links
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = pathlib.Path(folder.name) / "cirkitt-settings.toml"
        path.write_text(text, encoding="utf-8")
        with mock.patch.object(cc, "SETTINGS_FILE", path):
            return gui.Model(links.DEFAULT_SYSTEM), path

    def test_model_applies_a_good_settings_file(self):
        # S61 review round 2, N-B: the GUI grades on the file's thresholds and shows them.
        from services.pi_services import cirkitt_checks as cc
        from services.pi_services import cirkitt_gui as gui
        from services.pi_services import cirkitt_wirechecks as wc
        model, path = self.model_with("[settings]\npsu_warn_share = 0.4\nwire_heat_warn_share = 0.5\n")
        self.assertEqual((model.settings_error, model.settings_source), ("", path.name))
        self.assertEqual(model.settings["wire_heat_warn_share"], 0.5)
        self.assertTrue(model.wire_flags)
        self.assertEqual(model.wire_flags, wc.worst_by_wire(wc.run(model.wiring, model.settings)))
        self.assertIn(f"Thresholds: settings from {path.name}, changed: psu_warn_share = 0.4", model.thresholds())
        rows = gui.simulate_rows(model.system, model.wiring, model.inventory, model.settings,
                                 model.settings_source, model.settings_error)
        self.assertEqual(len([r for r in rows if r[2] == "setting out of range"]), 1)
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_model_refuses_threshold_verdicts_on_a_bad_settings_file(self):
        # S61 review round 2, N-A: an in-range FAIL tightened alone is refused by the ordering check.
        from services.pi_services import cirkitt_checks as cc
        from services.pi_services import cirkitt_erc as ce
        from services.pi_services import cirkitt_gui as gui
        model, _ = self.model_with("[settings]\nwire_heat_fail_share = 0.8\n")
        self.assertIn("set wire_heat_warn_share as well", model.settings_error)
        self.assertEqual(model.wire_flags, {})                                   # no colour, no halo
        self.assertIsNotNone(model.scene)                                        # the drawing is still shown
        self.assertTrue(model.thresholds().startswith("Settings file not used: "))
        self.assertTrue(model.thresholds().endswith("No threshold verdicts until it is fixed or removed."))
        rows = gui.simulate_rows(model.system, model.wiring, model.inventory, model.settings,
                                 model.settings_source, model.settings_error)
        self.assertEqual(rows[0][:3], (ce.ERROR, "cirKITT settings", "settings file"))
        graded = [r for r in rows if r[1] != "cirKITT settings" and r[0] in (cc.OK, cc.WARN, cc.FAIL)
                  and r[2] in ("wire current", "wire voltage drop", "supply load", "voltage drop")]
        self.assertEqual(graded, [])
        self.assertEqual([r[0] for r in rows if r[2] == "threshold checks"], [cc.CANNOT])
        with_erc = gui.simulate_rows(None, model.wiring, settings_error="x")
        self.assertEqual(len(with_erc), 2 + len(ce.run_erc(model.wiring)))

    def fixture(self):
        """W1 psu -> csb1 with every fact: 18 AWG, 0.3 m, 6 A (OK on the defaults)."""
        from tests.unit import test_cirkitt_wirechecks as twc
        return twc.wiring(("W1", "psu:V_POS", "csb1:IN_POS",
                           {"awg": 18, "length_m": 0.3, "current_a": 6.0, "link": "psu -> csb1"}))

    def test_good_file_changes_real_verdicts(self):
        # S61 review round 3, R3-1 (a): the file's wire_heat_warn_share turns an OK into a WARN.
        from services.pi_services import cirkitt_checks as cc
        from services.pi_services import cirkitt_gui as gui
        from services.pi_services import cirkitt_wirechecks as wc
        w = self.fixture()
        self.assertEqual(wc.worst_by_wire(wc.run(w)), {"W1": cc.OK})
        model, _ = self.model_with("[settings]\nwire_heat_warn_share = 0.5\n")
        model.wiring = w
        self.assertEqual(model.flags(), {"W1": cc.WARN})
        rows = gui.simulate_rows(None, w, None, model.settings, model.settings_source, model.settings_error)
        self.assertEqual([r[0] for r in rows if r[1].startswith("W1 ") and r[2] == "wire current"], [cc.WARN])
        default_rows = gui.simulate_rows(None, w)
        self.assertEqual([r[0] for r in default_rows if r[1].startswith("W1 ") and r[2] == "wire current"], [cc.OK])

    def test_bad_file_rows_are_exact(self):
        # S61 review round 3, R3-1 (b): the bench grades OK, WARN and FAIL on the defaults; none of it shows.
        from services.pi_services import cirkitt_checks as cc
        from services.pi_services import cirkitt_erc as ce
        from services.pi_services import cirkitt_gui as gui
        from services.pi_services import cirkitt_inventory as cinv
        from services.pi_services import link_system as links
        from tests.unit import test_cirkitt_checks as tcc
        system, w = links.parse_system(tcc.bench()), self.fixture()
        graded = {r.verdict for r in cc.run_checks(system).results}
        self.assertTrue({cc.OK, cc.WARN, cc.FAIL} <= graded)
        rows = gui.simulate_rows(system, w, None, {}, "the defaults", "s.toml: bad")
        rest = [(cc.CANNOT, "cirKITT settings", "threshold checks",
                 "Not run: the settings file was not used. Fix it or remove it.")]
        rest += [(f.level, f.subject, f.rule, f.text) for f in ce.run_erc(w)]
        rest += [(f.level, f.subject, f.rule, f.text) for f in cinv.run(w, None)]
        self.assertEqual(rows, [(ce.ERROR, "cirKITT settings", "settings file", "s.toml: bad")]
                         + sorted(rest, key=lambda row: gui.VERDICT_ORDER.get(row[0], 99)))

    def test_status_line_names_a_refused_file(self):
        # S61 review round 3, R3-1 (c) and R3-4: with and without a wiring error, the file named in the repo.
        from services.pi_services import cirkitt_gui as gui
        model, path = self.model_with("[settings]\nwire_heat_fail_share = 0.8\n")
        self.assertTrue(model.settings_error.startswith(path.name + ": "))
        self.assertNotIn(str(path.parent), model.settings_error)
        self.assertTrue(gui.status_markup(model).startswith(
            '<span foreground="#C62828" weight="bold">Settings file not used: '))      # red, on its own
        self.assertNotIn("Cannot read the wiring", gui.status_markup(model))
        model.error = "a broken file"
        self.assertIn("Cannot read the wiring", gui.status_markup(model))
        self.assertIn('<span foreground="#C62828" weight="bold">Settings file not used: ',
                      gui.status_markup(model))                                  # NF3: red there too
        good, _ = self.model_with("[settings]\n")
        self.assertIn("Thresholds: the default settings", gui.status_markup(good))
        self.assertNotIn("Settings file not used", gui.status_markup(good))

    def test_any_fault_in_the_settings_file_is_refused(self):
        # S61 review round 3, V3-1: an exception other than SettingsError cannot stop KITT LINK.
        from unittest import mock
        from services.pi_services import cirkitt_checks as cc
        with mock.patch.object(cc, "settings_for_run", side_effect=ValueError("boom")):
            model, _ = self.model_with("[settings]\n")
        self.assertEqual(model.settings_error, "cirkitt-settings.toml: ValueError: boom")     # NF3: the path
        self.assertEqual(model.wire_flags, {})

    def test_inventory_rows_stay_with_a_bad_file(self):
        # F5: the inventory cross-checks are not threshold checks; they stay with a bad file.
        from services.pi_services import cirkitt_gui as gui
        from services.pi_services import cirkitt_inventory as cinv
        model, _ = self.model_with("[settings]\nwire_heat_fail_share = 0.8\n")
        self.assertTrue(model.settings_error)                                     # R5-3: refused
        inventory = [(f.level, f.subject, f.rule, f.text) for f in cinv.run(model.wiring, model.inventory)]
        self.assertTrue(inventory)
        rows = gui.simulate_rows(model.system, model.wiring, model.inventory, model.settings,
                                 model.settings_source, model.settings_error)
        for row in inventory:
            self.assertIn(row, rows)

    def test_model_survives_a_deeply_nested_settings_file(self):
        # S61 review round 2, N-C: RecursionError becomes a refused settings file.
        model, _ = self.model_with("[settings]\nx = " + "[" * 5000 + "]" * 5000 + "\n")
        self.assertTrue(model.settings_error)
        self.assertEqual(model.wire_flags, {})


if __name__ == "__main__":
    unittest.main()
