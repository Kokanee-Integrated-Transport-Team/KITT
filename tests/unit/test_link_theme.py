"""Tests for KITT LINK's night mode (services/pi_services/link_theme.py): every night tone readable on the
dark background, the state colours told apart, the drawings' colours untouched, the remembered choice, and
the GUI's colours routed through the theme. No window, no device."""

import ast
import itertools
import os
import pathlib
import tempfile
import unittest
from unittest import mock

from services.pi_services import link_plan as lp
from services.pi_services import link_theme as lth

REPO = pathlib.Path(__file__).resolve().parents[2]
GUI = REPO / "services" / "pi_services" / "link_monitor_gui.py"


class NightTonesTests(unittest.TestCase):
    def tearDown(self) -> None:
        lth.set_active(lth.DAY)

    def test_every_night_tone_is_readable(self) -> None:
        for day, night in lth.night_pairs():
            for background in (lth.NIGHT_BG, lth.NIGHT_PANEL):
                self.assertGreaterEqual(lth.contrast(night, background), 4.5, (day, night, background))
        for light, dark in lth.NIGHT_BACKGROUNDS.items():
            self.assertGreaterEqual(lth.contrast(lth.NIGHT_FG, dark), 4.5, (light, dark))

    def test_kitt_link_sets_the_night_backgrounds_the_tones_are_checked_against(self) -> None:
        css = lth.night_css().decode()
        self.assertIn(f"background-color: {lth.NIGHT_BG}", css)
        self.assertIn(f"background-color: {lth.NIGHT_PANEL}", css)
        self.assertGreaterEqual(lth.contrast(lth.NIGHT_FG, "#3D4A66"), 4.5)      # a selected row

    def test_state_colours_stay_told_apart(self) -> None:
        nights = [lth.NIGHT_TONES[c] for c in lth.STATE_COLOURS]
        self.assertEqual(len(set(nights)), len(nights))
        for a, b in itertools.combinations(nights, 2):
            self.assertGreaterEqual(lth.distance(a, b), 100, (a, b))
        on, off, unknown = (lth.NIGHT_TONES[c] for c in ("#1A7F37", "#C62828", "#B45309"))  # power ON / OFF / unknown
        self.assertGreater(lth.distance(on, off), 150)
        self.assertGreater(lth.distance(off, unknown), 100)

    def test_day_is_unchanged(self) -> None:
        lth.set_active(lth.DAY)
        self.assertEqual(lth.fg("#1A7F37"), "#1A7F37")
        self.assertEqual(lth.bg("#FFF3C4"), "#FFF3C4")

    def test_night_tones_text_but_keeps_strong_backgrounds(self) -> None:
        lth.set_active(lth.NIGHT)
        self.assertEqual(lth.fg("#c62828"), "#FF6B6B")
        self.assertEqual(lth.fg("#FFFFFF", "#0B6E99"), "#FFFFFF")          # the KITT LINK badge
        self.assertEqual(lth.fg("#000000", "#FFD54F"), "#000000")          # the PAUSED chip
        self.assertEqual(lth.bg("#FFF3C4"), lth.NIGHT_BACKGROUNDS["#FFF3C4"])
        self.assertEqual(lth.fg("#0000DD", lth.NIGHT_CANVAS), lth.NIGHT_DRAWING["#0000DD"])   # a key swatch: the map's night colour

    def test_the_drawings_keep_the_agreed_day_colours(self) -> None:
        self.assertEqual((lp.TRACK_WASHED, lp.OCCUPIED_BLUE, lp.PENDING_BLUE), ("#C4C4F4", "#0000DD", "#7070EA"))


class NightDrawingTests(unittest.TestCase):
    """Option B (D-102): dark drawings too, with night track colours."""

    def tearDown(self) -> None:
        lth.set_active(lth.DAY)

    def test_every_drawing_state_is_visible_on_the_night_canvas(self) -> None:
        for day in lth.DRAWING_STATES + (lp.STOP_AMBER, lp.GAP_BLACK, lp.TRAIN_MAGENTA):
            night = lth.NIGHT_DRAWING[day]
            self.assertGreaterEqual(lth.contrast(night, lth.NIGHT_CANVAS), 3.0, (day, night))

    def test_occupied_next_and_unknown_stand_out_from_the_track(self) -> None:
        track = lth.NIGHT_DRAWING[lp.TRACK_WASHED]
        for day in (lp.OCCUPIED_BLUE, lp.PENDING_BLUE, lp.UNKNOWN_GREY, lp.PATH_GREEN):
            self.assertGreaterEqual(lth.contrast(lth.NIGHT_DRAWING[day], track), 1.5, day)

    def test_the_track_states_stay_told_apart(self) -> None:
        for a, b in itertools.combinations(lth.DRAWING_STATES, 2):
            self.assertGreaterEqual(lth.distance(lth.NIGHT_DRAWING[a], lth.NIGHT_DRAWING[b]), 100, (a, b))

    def test_occupied_becomes_light_blue(self) -> None:
        occupied = lth.NIGHT_DRAWING[lp.OCCUPIED_BLUE].lstrip("#")
        r, g, b = (int(occupied[i:i + 2], 16) for i in (0, 2, 4))
        self.assertTrue(b > r and b > g and min(r, g, b) > 0x60, occupied)

    def test_drawing_text_is_readable(self) -> None:
        for day in ("#202020", "#000000", lp.LOCO_GREY):
            self.assertGreaterEqual(lth.contrast(lth.NIGHT_DRAWING[day], lth.NIGHT_CANVAS), 4.5, day)

    def test_day_draws_the_svg_unchanged(self) -> None:
        svg = '<svg viewBox="0 0 10 10"><rect fill="#0000DD"/></svg>'
        lth.set_active(lth.DAY)
        self.assertEqual(lth.drawing(svg), svg)

    def test_night_recolours_and_adds_the_canvas(self) -> None:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect fill="#FFFFFF"/>'
               '<path stroke="#0000dd"/><text fill="black" stroke="white">A</text><path stroke="#123456"/></svg>')
        lth.set_active(lth.NIGHT)
        out = lth.drawing(svg)
        self.assertIn(f'fill="{lth.NIGHT_CANVAS}" data-kitt-night="canvas"', out)
        self.assertLess(out.index("data-kitt-night"), out.index("<path"))     # the canvas is drawn first
        self.assertIn(f'stroke="{lth.NIGHT_DRAWING["#0000DD"]}"', out)
        self.assertIn(f'fill="{lth.NIGHT_FG}"', out)
        self.assertNotIn("#0000DD", out.upper().replace(lth.NIGHT_DRAWING["#0000DD"], ""))
        self.assertIn('stroke="#123456"', out)                                   # unknown colours stay

    def test_short_hex_colours_are_mapped(self) -> None:
        self.assertEqual(lth.drawing_colour("#fff"), lth.NIGHT_CANVAS)
        self.assertEqual(lth.drawing_colour("#000"), lth.NIGHT_FG)

    def test_the_real_track_plan_goes_dark(self) -> None:
        plan = pathlib.Path(__file__).resolve().parents[2] / "kitt" / "layouts" / "oval-4x8" / "track-plan.svg"
        lth.set_active(lth.NIGHT)
        out = lth.drawing(plan.read_text(encoding="utf-8"))
        self.assertIn("data-kitt-night", out)
        for day in (lp.TRACK_WASHED, lp.OCCUPIED_BLUE, lp.PENDING_BLUE, "#FFFFFF"):
            self.assertNotIn(day, out.upper().replace(lth.NIGHT_DRAWING[day].upper(), "~"), day)


class ChoiceTests(unittest.TestCase):
    def test_resolve_and_the_desktop(self) -> None:
        self.assertEqual(lth.resolve(lth.NIGHT, False), lth.NIGHT)
        self.assertEqual(lth.resolve(lth.AUTO, True), lth.NIGHT)
        self.assertEqual(lth.resolve(lth.AUTO, False), lth.DAY)
        self.assertTrue(lth.desktop_is_dark("PiXonyx"))
        self.assertTrue(lth.desktop_is_dark("PiXtrix", color_scheme="'prefer-dark'"))
        self.assertFalse(lth.desktop_is_dark("PiXtrix"))
        self.assertEqual(lth.night_theme_name(["PiXtrix", "PiXonyx", "Adwaita-dark"], "PiXtrix"), "PiXonyx")
        self.assertEqual(lth.night_theme_name(["Adwaita-dark"], "Clearlooks"), "Adwaita-dark")
        self.assertIsNone(lth.night_theme_name([], "PiXtrix"))

    def test_the_choice_is_remembered_per_user(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": tmp}):
            self.assertEqual(lth.load_choice(), lth.DAY)                       # nothing saved
            self.assertEqual(lth.save_choice(lth.NIGHT), "")
            self.assertEqual(lth.load_choice(), lth.NIGHT)
            self.assertTrue((pathlib.Path(tmp) / "kitt-link" / "settings.json").is_file())
            (pathlib.Path(tmp) / "kitt-link" / "settings.json").write_text("not json")
            self.assertEqual(lth.load_choice(), lth.DAY)
            self.assertIn("unknown", lth.save_choice("sepia"))
        self.assertNotIn("services/data", str(lth.settings_path()))


class GuiRoutingTests(unittest.TestCase):
    def test_text_tags_and_table_colours_go_through_the_theme(self) -> None:
        tree = ast.parse(GUI.read_text())
        creators = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and n.func.attr == "create_tag"]
        self.assertEqual(len(creators), 1)                 # only inside toned_tag
        attrs = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                 and n.func.attr == "add_attribute" and any(isinstance(a, ast.Constant) and a.value == "foreground"
                                                            for a in n.args)]
        self.assertEqual(attrs, [])                        # table colours use toned_foreground

    def test_span_uses_night_tones(self) -> None:
        from services.pi_services import link_monitor_gui as gui

        try:
            lth.set_active(lth.NIGHT)
            self.assertIn(lth.NIGHT_TONES["#1A7F37"], gui._span("ON", "#1A7F37"))
        finally:
            lth.set_active(lth.DAY)
        self.assertIn("#1A7F37", gui._span("ON", "#1A7F37"))


if __name__ == "__main__":
    unittest.main()
