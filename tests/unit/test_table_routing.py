"""Test table wiring routes (services/pi_services/table_routing.py): checks and drawing on inline data. No hardware."""

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from services.pi_services import cirkitt_checks as cc
from services.pi_services import table_routing as tr

HEAD = """
schema_version = 1
[rules]
keep_apart_in = 3.0
cross_tolerance_deg = 10.0
service_loop_in = 4.0
dcc_trip_a = 5.0
[[groups]]
id = "dcc"
title = "DCC"
draw = "#C0392B"
net = "dcc"
[[groups]]
id = "logic"
title = "Logic"
draw = "#1F5FBF"
net = "logic"
volts = 5.0
"""


def run(ident, group, path, awg=16, extra=""):
    return f"""
[[runs]]
id = "{ident}"
group = "{group}"
title = "{ident}"
path = {path}
awg = {awg}
conductors = ["a", "b"]
colour = "red/black"
status = "placeholder"
{extra}
"""


def load_text(text):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "r.toml"
        f.write_text(text)
        return tr.load(f)


class GeometryTests(unittest.TestCase):
    def test_unknown_stage_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "r.toml"
            f.write_text(HEAD)
            with self.assertRaises(tr.RoutingError):
                tr.load(f, stage="later")

    def test_svg_says_it_is_a_proposal(self):
        box = "[enclosure]\nx_in = 2.0\ny_in = 2.0\nw_in = 8.0\nh_in = 6.0\nstatus = \"placeholder\"\n"
        r = load_text(HEAD + box + run("D", "dcc", "[[0, 5], [20, 5]]") + run("L", "logic", "[[10, 0], [10, 10]]", 22))
        svg = tr.render_svg(r)
        ET.fromstring(svg)
        self.assertIn("DO NOT WIRE FROM THIS", svg)
        self.assertIn("NOT MEASURED", svg)

    def test_branch_length_adds_the_parent_share_and_both_loops(self):
        r = load_text(HEAD + run("A", "logic", "[[0, 0], [10, 0]]", 22)
                      + run("B", "logic", "[[4, 0], [4, 6]]", 22, 'continues = "A"'))
        self.assertAlmostEqual(tr.run_length_in(r, r.run("B")), 4 + 6 + 8)
        self.assertAlmostEqual(tr.run_length_in(r, r.run("A")), 10 + 8)

    def test_right_angle_crossing_is_ok(self):
        r = load_text(HEAD + run("D", "dcc", "[[0, 5], [20, 5]]") + run("L", "logic", "[[10, 0], [10, 10]]", 22))
        self.assertEqual(tr.worst(tr.check_separation(r)), cc.OK)

    def test_slanted_crossing_warns(self):
        r = load_text(HEAD + run("D", "dcc", "[[0, 5], [20, 5]]") + run("L", "logic", "[[0, 0], [20, 10]]", 22))
        self.assertEqual([c.check for c in tr.check_separation(r)], ["crossing"])

    def test_parallel_too_close_warns(self):
        r = load_text(HEAD + run("D", "dcc", "[[0, 5], [20, 5]]") + run("L", "logic", "[[0, 7], [20, 7]]", 22))
        checks = tr.check_separation(r)
        self.assertEqual([c.check for c in checks], ["separation"])
        self.assertIn("2.0 in apart", checks[0].text)

    def test_low_voltage_group_is_picked_by_its_net(self):
        lv = """
[[groups]]
id = "lv"
title = "Logic, other id"
draw = "#1F5FBF"
net = "logic"
volts = 5.0
"""
        r = load_text(HEAD + lv + run("D", "dcc", "[[0, 5], [20, 5]]") + run("L", "lv", "[[0, 7], [20, 7]]", 22))
        self.assertEqual([c.check for c in tr.check_separation(r)], ["separation"])

    def test_nothing_to_compare_is_not_ok(self):
        r = load_text(HEAD + run("D", "dcc", "[[0, 5], [20, 5]]"))
        self.assertEqual(tr.worst(tr.check_separation(r)), tr.INFO)


class BundleTests(unittest.TestCase):
    SPINE = """
[[runs]]
id = "SP"
group = "logic"
title = "spine"
path = [[0, 0], [40, 0]]
status = "placeholder"
"""

    def test_cables_tied_along_a_spine_derate_together(self):
        r = load_text(HEAD + self.SPINE
                      + run("A", "logic", "[[10, 0], [10, 9]]", 22, 'continues = "SP"\ncarrying = 2')
                      + run("B", "logic", "[[30, 0], [30, 9]]", 22, 'continues = "SP"\ncarrying = 2'))
        self.assertEqual(tr.shared_bundle(r, r.run("A")), 4)
        (c,) = tr.check_run(r, r.run("A"))
        self.assertIn("4 running together", c.text)
        (spine,) = tr.check_run(r, r.run("SP"))
        self.assertEqual(spine.verdict, tr.INFO)

    def test_a_cable_continued_is_not_counted_twice(self):
        r = load_text(HEAD + run("N", "dcc", "[[0, 0], [10, 0]]", 16)
                      + run("E", "dcc", "[[10, 0], [20, 0]]", 16, 'continues = "N"'))
        self.assertEqual(tr.shared_bundle(r, r.run("E")), 2)


class CheckTests(unittest.TestCase):
    def test_long_thin_dcc_run_fails_at_trip_current(self):
        r = load_text(HEAD + run("D", "dcc", "[[0, 0], [400, 0]]", 24))
        verdicts = {c.check: c.verdict for c in tr.check_run(r, r.run("D"))}
        self.assertEqual(verdicts["drop at trip current"], cc.FAIL)

    def test_dcc_run_with_a_current_is_still_checked_at_the_trip(self):
        # S58: a recorded running current does not replace the trip check on track power.
        r = load_text(HEAD + run("D", "dcc", "[[0, 0], [40, 0]]", 24, "current_a = 0.5"))
        verdicts = {c.check: c.verdict for c in tr.check_run(r, r.run("D"))}
        self.assertEqual(verdicts["gauge at trip current"], cc.FAIL)
        self.assertEqual(verdicts["gauge vs current"], cc.OK)

    def test_a_circuits_own_pair_is_not_derated(self):
        # Review R5: a lone DCC pair is rated as one circuit; derating starts when other conductors join it.
        r = load_text(HEAD + run("D", "dcc", "[[0, 0], [40, 0]]", 22, "current_a = 0.5"))
        self.assertEqual(tr.shared_bundle(r, r.run("D")), 2)
        verdicts = {c.check: c for c in tr.check_run(r, r.run("D"))}
        self.assertEqual(verdicts["gauge at trip current"].verdict, cc.OK)   # 5 A on 22 AWG: 5.0 A confined
        self.assertIn("5.00 A confined", verdicts["gauge at trip current"].text)

    def test_a_lone_multi_conductor_run_is_derated(self):
        # Round 3, S1: a run's own conductors count; a lone 4-conductor 22 AWG run at 5 A is derated (83%).
        r = load_text(HEAD + run("D", "dcc", "[[0, 0], [40, 0]]", 22, "carrying = 4"))
        (c,) = [c for c in tr.check_run(r, r.run("D")) if c.check == "gauge at trip current"]
        self.assertEqual(c.verdict, cc.WARN)                                   # 4.15 A confined < 5 A
        self.assertIn("derated for 4 wires run together", c.text)
        r = load_text(HEAD + run("P", "dcc", "[[0, 0], [40, 0]]", 14, "carrying = 6" + chr(10) + "current_a = 13.0"))
        (g,) = [c for c in tr.check_run(r, r.run("P")) if c.check == "gauge vs current"]
        self.assertEqual(g.verdict, cc.WARN)                                   # NEC: 15 A x 80% = 12 A < 13 A
        self.assertIn("derated to 80% for 6 wires run together (NEC)", g.text)

    def test_trip_above_the_nec_ceiling_fails(self):
        # Round 5, T1 per routing run: 18 AWG at the HEAD's 5 A is fine; at an 8 A trip it is above 7 A.
        r = load_text(HEAD.replace("dcc_trip_a = 5.0", "dcc_trip_a = 8.0") + run("D", "dcc", "[[0, 0], [40, 0]]", 18))
        (c,) = [c for c in tr.check_run(r, r.run("D")) if c.check == "gauge at trip current"]
        self.assertEqual(c.verdict, cc.FAIL)
        self.assertIn("240.4(D)", c.text)

    def test_unknown_current_is_never_guessed(self):
        r = load_text(HEAD + run("L", "logic", "[[0, 0], [40, 0]]", 22))
        (c,) = tr.check_run(r, r.run("L"))
        self.assertEqual(c.verdict, cc.CANNOT)
        self.assertIn("can take up to", c.text)

    def test_known_logic_current_is_checked(self):
        r = load_text(HEAD + run("L", "logic", "[[0, 0], [40, 0]]", 22, "current_a = 0.1"))
        verdicts = {c.check: c.verdict for c in tr.check_run(r, r.run("L"))}
        self.assertEqual(verdicts, {"gauge vs current": cc.OK, "voltage drop": cc.OK})

    def test_bad_data_is_refused(self):
        with self.assertRaises(tr.RoutingError):
            load_text(HEAD + run("L", "nope", "[[0, 0], [1, 0]]"))
        with self.assertRaises(tr.RoutingError):
            load_text(HEAD + run("L", "logic", "[[0, 0], [1, 0]]", 22, 'continues = "X"'))
        with self.assertRaises(tr.RoutingError):
            load_text(HEAD + run("L", "logic", "[[0, 0], [1, 0]]", 22).replace("placeholder", "maybe"))


class SettingsTests(unittest.TestCase):
    """S61 review F1, F2: the routing report names its thresholds and flags an out-of-range one."""

    def test_report_names_the_settings(self):
        routing = load_text(HEAD + run("d1", "dcc", "[[0, 0], [10, 0]]"))
        self.assertIn("Thresholds: the default settings", tr.render_text(routing))
        with cc.settings_in_use({"dcc_drop_warn_v": 0.2}, "s.toml"):
            text = tr.render_text(routing)
        self.assertIn("Thresholds: settings from s.toml, changed: dcc_drop_warn_v = 0.2", text)
        self.assertIn("setting out of range", text)

    def test_main_with_a_good_settings_file(self):
        # S61 review round 2, N-B and N-E: the report and the --write SVG name the thresholds and flag.
        import contextlib, io
        with tempfile.TemporaryDirectory() as d:
            good = Path(d) / "s.toml"
            good.write_text("[settings]\ndcc_drop_warn_v = 0.2\n")
            routing = Path(d) / "r.toml"
            box = "[enclosure]\nx_in = 2.0\ny_in = 2.0\nw_in = 8.0\nh_in = 6.0\nstatus = \"placeholder\"\n"
            routing.write_text(HEAD + box + run("d1", "dcc", "[[0, 0], [10, 0]]"))
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertIn(tr.main(["--file", str(routing), "--settings", str(good), "--write"]), (0, 1))
            svgs = [p.read_text() for p in Path(d).glob("*.svg")]
        self.assertIn("Thresholds: settings from s.toml, changed: dcc_drop_warn_v = 0.2", out.getvalue())
        self.assertIn("setting out of range", out.getvalue())
        self.assertNotIn(str(good), out.getvalue())
        self.assertTrue(svgs)
        for svg in svgs:
            # S61 review round 3, R3-2: one line per threshold and per flag, no absolute local path.
            self.assertNotIn(str(Path(d)), svg)
            self.assertNotIn(Path(d).as_posix(), svg)
            spans = [e for e in ET.fromstring(svg).iter("{http://www.w3.org/2000/svg}tspan")]
            texts = [e.text for e in spans]
            self.assertIn("Thresholds: settings from s.toml, changed:", texts)
            self.assertIn("    dcc_drop_warn_v = 0.2 (default 0.5)", texts)
            flags = [e for e in spans if e.text.startswith("WARN, setting out of range: dcc_drop_warn_v = 0.2")]
            self.assertEqual(len(flags), 1)
            self.assertEqual(flags[0].get("fill"), tr.WARN_COLOUR)
            self.assertTrue(all(len(t) <= 180 for t in texts))
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)

    def test_header_lines_grow_the_drawing(self):
        # F2, F6: one line per header entry, the body moved down by 14 px per line, wrapped lines.
        routing = load_text(HEAD + "[enclosure]\nx_in = 2.0\ny_in = 2.0\nw_in = 8.0\nh_in = 6.0\n"
                            + run("d1", "dcc", "[[0, 0], [10, 0]]"))
        def height(svg):
            return int(ET.fromstring(svg).get("height"))
        plain = tr.render_svg(routing)
        self.assertIn('translate(0,14)', plain)
        with cc.settings_in_use({"dcc_drop_warn_v": 0.2}, "s.toml"):
            lines = tr._threshold_lines()
            svg = tr.render_svg(routing)
        self.assertEqual([c for _, c in lines], ["#555", "#555", tr.WARN_COLOUR])
        self.assertIn(f'translate(0,{14 * len(lines)})', svg)
        self.assertEqual(height(svg) - height(plain), 14 * (len(lines) - 1))
        self.assertTrue(all(len(text) <= 140 + len("WARN, setting out of range: ") for text, _ in lines))
        self.assertIn('xml:space="preserve"', svg)

    def test_a_long_flag_wraps_onto_an_indented_line(self):
        # R5-1: a WARN over 140 characters is split at 140, the second line indented four spaces.
        source = "hardware/wiring/cirkitt-settings-for-the-test-table-layout-study-2026.toml"
        with cc.settings_in_use({"dcc_drop_warn_v": 0.2}, source):
            flag = cc.settings_results()[0].text
            lines = tr._threshold_lines()
        self.assertGreater(len(flag), 140)
        warn = [text for text, colour in lines if colour == tr.WARN_COLOUR]
        self.assertEqual(len(warn), 2)
        self.assertTrue(warn[0].startswith("WARN, setting out of range: "))
        self.assertTrue(warn[1].startswith("    ") and not warn[1].startswith("     "))
        self.assertLessEqual(len(warn[0]) - len("WARN, setting out of range: "), 140)

    def test_bad_settings_file_exits_2(self):
        import contextlib, io
        with tempfile.TemporaryDirectory() as d:
            bad = Path(d) / "s.toml"
            bad.write_text("[settings]\nshort_margin = 0.5\n")
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(tr.main(["--file", str(Path(d) / "r.toml"), "--settings", str(bad)]), 2)
        self.assertIn("short_margin", err.getvalue())
        self.assertEqual(cc.active_settings(), cc.DEFAULTS)


class MainsGroupTests(unittest.TestCase):
    """D-612 F7: group nets are validated, and a group above 30 V is mains whatever its net."""

    def test_an_unknown_group_net_is_refused(self) -> None:
        with self.assertRaises(tr.RoutingError):
            load_text(HEAD + '[[groups]]\nid = "m"\ntitle = "M"\ndraw = "#000000"\nnet = "AC"\n')

    def test_a_group_above_30_v_is_not_checked(self) -> None:
        text = (HEAD + '[[groups]]\nid = "hv"\ntitle = "HV"\ndraw = "#000000"\nnet = "lvdc"\nvolts = 120.0\n'
                + run("H", "hv", "[[0, 0], [10, 0]]"))
        r = load_text(text)
        self.assertEqual([c.verdict for c in tr.check_run(r, r.run("H"))], [cc.SKIP])

    def overloaded(self, net, volts):
        text = (HEAD + f'[[groups]]\nid = "hv"\ntitle = "HV"\ndraw = "#000000"\nnet = "{net}"\nvolts = {volts}\n'
                + run("H", "hv", "[[0, 0], [100, 0]]", awg=26, extra="current_a = 20.0"))
        r = load_text(text)
        return [(c.check, c.verdict) for c in tr.check_run(r, r.run("H"))]

    def test_b6_an_overloaded_run_above_30_v_keeps_its_fail_rows(self) -> None:
        # #261 R261-B6: before, one NOT CHECKED row and the two FAIL rows were lost.
        fails = [("gauge vs current", cc.FAIL), ("voltage drop", cc.FAIL)]
        self.assertEqual(self.overloaded("lvdc", 24.0), fails)
        for net in ("lvdc", "dc", "logic"):
            self.assertEqual(self.overloaded(net, 48.0), fails + [("electrical", cc.SKIP)], net)
        self.assertEqual(self.overloaded("dcc", 48.0), [("drop at trip current", cc.FAIL), ("gauge at trip current", cc.FAIL),
                                                        ("gauge vs current", cc.FAIL), ("electrical", cc.SKIP)])
        self.assertEqual(self.overloaded("ac", 120.0), [("electrical", cc.SKIP)])

    def test_b6_a_sound_run_above_30_v_never_reads_ok(self) -> None:
        for net in ("lvdc", "bus"):
            text = (HEAD + f'[[groups]]\nid = "hv"\ntitle = "HV"\ndraw = "#000000"\nnet = "{net}"\nvolts = 48.0\n'
                    + run("H", "hv", "[[0, 0], [10, 0]]", awg=14, extra="current_a = 0.1"))
            r = load_text(text)
            self.assertEqual([c.verdict for c in tr.check_run(r, r.run("H"))], [cc.SKIP], net)


if __name__ == "__main__":
    unittest.main()
