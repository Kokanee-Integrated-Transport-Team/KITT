"""Checks for the 4' x 8' oval plan in kitt/layouts/oval-4x8. Text and TOML only; no hardware."""

import pathlib
import re
import unittest
import xml.dom.minidom

from services.pi_services import dispatch_map as dm

REPO = pathlib.Path(__file__).resolve().parents[2]
LAYOUT = REPO / "kitt" / "layouts" / "oval-4x8"
SKETCH = LAYOUT / "myAutomation.ino"
MAP = LAYOUT / "map.toml"

BLOCKS = {
    "BLOCK_WEST_CURVE": 1, "BLOCK_EAST_CURVE": 2,
    "BLOCK_NORTH_MAIN": 3, "BLOCK_NORTH_BYPASS": 4,
    "BLOCK_SOUTH_MAIN": 5, "BLOCK_SOUTH_BYPASS": 6,
}


def code_lines():
    return [line.split("//", 1)[0] for line in SKETCH.read_text().splitlines()]


class OvalLayoutTests(unittest.TestCase):
    def test_map_validates_against_the_candidate_sketch(self) -> None:
        manifest = dm.load_sketch_manifest(SKETCH)
        dmap = dm.load_map(MAP, manifest)
        self.assertEqual({b.ex_id for b in dmap.blocks.values()}, set(BLOCKS.values()))
        self.assertEqual(dmap.targets, {})
        self.assertEqual(dmap.site.live_signoff, "")
        self.assertTrue(all(b.occupancy_sensor is None for b in dmap.blocks.values()))

    def test_six_blocks(self) -> None:
        manifest = dm.load_sketch_manifest(SKETCH)
        blocks = {k: v for k, v in manifest.aliases.items() if k.startswith("BLOCK_")}
        self.assertEqual(blocks, BLOCKS)

    def test_each_route_sets_both_turnouts_of_one_straight_the_same_way(self) -> None:
        text = "\n".join(code_lines())
        routes = dict(re.findall(r'ROUTE\((\d+), "[^"]*"\)(.*?)DONE', text, re.S))
        expected = {
            "11": ("CLOSE", {"T_NORTH_WEST", "T_NORTH_EAST"}),
            "12": ("THROW", {"T_NORTH_WEST", "T_NORTH_EAST"}),
            "13": ("CLOSE", {"T_SOUTH_WEST", "T_SOUTH_EAST"}),
            "14": ("THROW", {"T_SOUTH_WEST", "T_SOUTH_EAST"}),
        }
        self.assertEqual(set(routes), set(expected))
        for route_id, (verb, turnouts) in expected.items():
            steps = re.findall(r"\b([A-Z]+)\((\w+)\)", routes[route_id])
            self.assertEqual({v for v, _ in steps}, {verb}, route_id)
            self.assertEqual({t for _, t in steps}, turnouts, route_id)

    def test_candidate_sketch_moves_nothing(self) -> None:
        # An allow-list (review/layouts-exrail.md finding 25): the code may use only these words. Anything else
        # (a real TURNOUT, SERVO, SET, RESET, ACTIVATE, XFWD, JOIN, AUTOSTART, a loco or power command) fails,
        # so making a turnout real needs this test changed in its own reviewed PR (README.md "Turnouts").
        allowed = {"ALIAS", "VIRTUAL_TURNOUT", "ROUTE", "CLOSE", "THROW", "DONE"}
        text = "\n".join(code_lines())
        words = set(re.findall(r"\b[A-Z][A-Z0-9_]*\b", re.sub(r'"[^"]*"', '""', text)))
        names = {m for m in re.findall(r"ALIAS\(\s*([A-Z][A-Z0-9_]*)\s*,", text)}
        self.assertEqual(words - allowed - names, set())
        self.assertEqual(len(re.findall(r"\bVIRTUAL_TURNOUT\(", text)), 4)
        self.assertTrue(names <= {f"T_{side}" for side in ("NORTH_WEST", "NORTH_EAST", "SOUTH_EAST", "SOUTH_WEST")}
                        | set(BLOCKS), names)

    def test_allow_list_refuses_commands_the_old_deny_list_missed(self) -> None:
        allowed = {"ALIAS", "VIRTUAL_TURNOUT", "ROUTE", "CLOSE", "THROW", "DONE"}
        for line in ("SET(30)", "RESET(30)", "SERVO(101, 400, Slow)", "ACTIVATE(100, 0)", "XFWD(5, 20)", "JOIN",
                     "TURNOUT(1, 100, 0)", "AUTOSTART"):
            words = set(re.findall(r"\b[A-Z][A-Z0-9_]*\b", line))
            with self.subTest(line=line):
                self.assertTrue(words - allowed, line)

    def test_turnout_steps_name_the_gates(self) -> None:
        # review/layouts-exrail.md finding 7 (audit F123): the steps for making the turnouts real name every gate.
        readme = (LAYOUT / "README.md").read_text(encoding="utf-8")
        section = readme[readme.index("The turnouts are `VIRTUAL_TURNOUT` placeholders"):readme.index("## Insulated gaps")]
        for needle in ("IR foul check", "Unknown counts as fouled", "D-249", "lined", "D-204", "point",
                       "D-330", "Q-033", "D-329", "D-323", "T3", "T4", "D-215"):
            with self.subTest(needle=needle):
                self.assertIn(needle, section)
        self.assertNotIn("once the turnout hardware is chosen", section)
        header = SKETCH.read_text(encoding="utf-8").split("// ---- Blocks", 1)[0]
        for needle in ("IR foul check", "D-249", "D-204", "D-330", "D-323"):
            with self.subTest(sketch=needle):
                self.assertIn(needle, header)

    def test_track_plan_is_valid_svg(self) -> None:
        doc = xml.dom.minidom.parse(str(LAYOUT / "track-plan.svg"))
        self.assertEqual(doc.documentElement.tagName, "svg")


if __name__ == "__main__":
    unittest.main()
