"""Tests for the full layout view (link_planned.py) and for the guard that keeps a layout marked planned away
from everything that acts on a layout. Text only: no GUI toolkit, no hardware."""

import contextlib
import io
import pathlib
import shutil
import tempfile
import types
import unittest
import unittest.mock as mock
import xml.etree.ElementTree as ET

from services.pi_services import cror_layout as cl
from services.pi_services import dispatch_map as dm
from services.pi_services import dispatcher as dp
from services.pi_services import lap_scheduler as ls
from services.pi_services import link_layout as lay
from services.pi_services import link_monitor as lm
from services.pi_services import link_monitor_gui as lg
from services.pi_services import link_occupancy as lo
from services.pi_services import link_plan as lp
from services.pi_services import link_planned as lpd
from services.pi_services import occupancy as oc
from services.pi_services import prog_reader as pr
from services.pi_services import right_of_way as rw
from services.pi_services import supervised_drive as sd
from services.pi_services import throttle_gui as tg
from services.pi_services import throttle_modes as tm

REPO = pathlib.Path(__file__).resolve().parents[2]
OVAL = REPO / "kitt" / "layouts" / "oval-4x8"
FULL = lpd.FULL_LAYOUT
FILES = ("map.toml", "diagram.toml", "track-plan.svg")


class FullLayoutFileTests(unittest.TestCase):
    def setUp(self) -> None:
        self.layout = lpd.load_planned()

    def test_counts_per_phase(self) -> None:
        self.assertEqual([self.layout.count(p) for p in lpd.PHASES], [(5, 6), (10, 12), (16, 16)])
        self.assertEqual(set(self.layout.places), {"A", "B", "C", "D"})
        self.assertEqual(set(self.layout.trains), {"BEER-01", "BEER-02", "FREIGHT-01", "PASS-01"})

    def test_every_block_is_planned_and_none_is_free(self) -> None:
        for name in self.layout.blocks:
            self.assertEqual(self.layout.block_state(name), "planned, not built")
        self.assertNotIn(lpd.PLANNED, lay.STATE_STYLE)
        with self.assertRaises(KeyError):
            self.layout.block_state("west_curve")

    def test_the_files_hold_no_invented_numbers(self) -> None:
        for name in ("map.toml", "diagram.toml"):
            rows = [r.split("#")[0] for r in (FULL / name).read_text(encoding="utf-8").splitlines()]
            for word in ("ex_id", "occupancy_sensor", "vpin", "csb1_port", "tags", "rfid", "id ="):
                self.assertFalse([r for r in rows if r.strip().startswith(word)], f"{name}: {word}")
        self.assertEqual(sorted(p.name for p in FULL.iterdir()), ["README.md", "diagram.toml", "map.toml", "track-plan.svg"])

    def test_drawing_names_only_the_neutral_places(self) -> None:
        words = {(el.text or "").strip() for el in ET.fromstring(self.layout.svg).iter(f"{{{lpd.SVG_NS}}}text")}
        self.assertLessEqual({"WELLNESS", "LOUNGE", "KITCHEN", "OFFICES, PHASE 3", "ARRIVAL", "FORT LANGLEY"}, words)
        capitals = {w for w in words if w.isupper() and len(w) > 4}
        self.assertEqual(capitals, {"WELLNESS", "LOUNGE", "KITCHEN", "OFFICES, PHASE 3", "ARRIVAL", "FORT LANGLEY", "PHASE 1", "PHASE 2",
                                    "PLANNED, NOT BUILT"})

    def test_text_drawing_fits_a_terminal(self) -> None:
        self.assertLessEqual(max(len(r) for r in self.layout.art), 76)
        self.assertIn("PLANNED, NOT BUILT", self.layout.art[0])


class DrawingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.layout = lpd.load_planned()

    def test_phases_differ_without_colour(self) -> None:
        root = ET.fromstring(lpd.styled_svg(self.layout))
        groups = {g.get("data-phase"): g for g in root.iter() if g.get("data-phase")}
        self.assertEqual(set(groups), {"1", "2", "3"})
        self.assertIsNone(groups["1"].get("stroke-dasharray"))
        self.assertIsNotNone(groups["3"].get("stroke-dasharray"))
        self.assertTrue([el for el in root.iter() if el.get("data-centre") == "2"])      # Phase 2: a double line
        text = " ".join(el.text or "" for el in root.iter())
        for phase in lpd.PHASES:
            self.assertIn(f"Phase {phase}", text)

    def test_no_state_colour_of_the_oval_is_used(self) -> None:
        svg = lpd.styled_svg(self.layout).upper()
        for colour in (lp.OCCUPIED_BLUE, lp.TRACK_WASHED, lp.PENDING_BLUE, lp.PATH_GREEN, lp.STOP_AMBER):
            self.assertNotIn(colour.upper(), svg)

    def test_trains_only_in_demo_and_each_marked(self) -> None:
        live = lpd.styled_svg(self.layout)
        self.assertNotIn("DEMO", live)
        for train in self.layout.trains:
            self.assertNotIn(train, live)
            self.assertNotIn(train, "\n".join(lpd.text_lines(self.layout)))
        root = ET.fromstring(lpd.styled_svg(self.layout, demo=True))
        shown = {el.get("data-demo-train"): el.text for el in root.iter() if el.get("data-demo-train")}
        self.assertEqual(shown, {t: f"DEMO {t}" for t in self.layout.trains})
        self.assertTrue(lpd.text_lines(self.layout, demo=True)[-1].startswith("DEMO, not real"))

    def test_every_turnout_has_track_of_the_phase_that_lays_it(self) -> None:
        root = ET.fromstring(self.layout.svg)
        track = {int(g.get("data-phase")): " ".join(p.get("d") for p in g) for g in root.iter() if g.get("data-phase")}
        for el in (el for el in root.iter() if el.get("data-turnout")):
            name = el.get("data-turnout")
            self.assertIn(f"{el.get('cx')} {el.get('cy')} ", track[self.layout.turnouts[name]] + " ", name)

    def test_key_names_every_block(self) -> None:
        text = "\n".join(line for line, _, _ in lpd.key_lines(self.layout))
        for name in self.layout.blocks:
            self.assertIn(f"\n{name}: ", text)


class LoaderTests(unittest.TestCase):
    def edited(self, name: str, old: str, new: str):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)
        for file in FILES:
            shutil.copy(FULL / file, folder / file)
        text = (folder / name).read_text(encoding="utf-8")
        self.assertIn(old, text)
        (folder / name).write_text(text.replace(old, new, 1), encoding="utf-8")
        return folder

    def test_only_a_folder_marked_planned_is_shown(self) -> None:
        with self.assertRaises(lpd.PlannedError):
            lpd.load_planned(OVAL)
        for name in ("map.toml", "diagram.toml"):
            for new in ("", "planned = false", 'planned = "yes"'):
                with self.assertRaisesRegex(lpd.PlannedError, "planned = true"):
                    lpd.load_planned(self.edited(name, "\nplanned = true", "\n" + new))

    def test_an_id_or_a_detector_is_refused(self) -> None:
        for extra in ("ex_id = 1", "occupancy_sensor = 101"):
            with self.assertRaisesRegex(lpd.PlannedError, "takes exactly"):
                lpd.load_planned(self.edited("map.toml", "[blocks.WW]\n", f"[blocks.WW]\n{extra}\n"))
        with self.assertRaisesRegex(lpd.PlannedError, "takes exactly"):
            lpd.load_planned(self.edited("diagram.toml", "[turnouts.FW]\n", "[turnouts.FW]\nid = 1\n"))

    def test_a_drawing_that_does_not_match_is_refused(self) -> None:
        for old, new in (('data-block="WQ" ', ""), ('data-label="N1"', 'data-label="N9"'), ('data-turnout="P1"', ""),
                         ('data-place="D"', ""), ('data-phase="3"', 'data-phase="2"'), ("PLANNED, NOT BUILT", "FULL LAYOUT")):
            with self.assertRaises(lpd.PlannedError):
                lpd.load_planned(self.edited("track-plan.svg", old, new))
        with self.assertRaisesRegex(lpd.PlannedError, "ARRS"):
            lpd.load_planned(self.edited("diagram.toml", " ARRS ", "      "))

    # Drawings that name everything right but cannot be styled.
    UNSTYLED = (('data-key-phase="3"', 'data-key-phase="4"'), ('data-key-phase="3"', 'data-key-phase=""'),
                ('data-key-phase="3"', 'data-key-phase="x"'), ('data-train-anchor="WT" cx="671"', 'data-train-anchor="WT"'),
                ('data-train-anchor="WT" cx="671"', 'data-train-anchor="WT" cx="left"'),
                ('data-train-anchor="WT" cx="671"', 'data-train-anchor="WT" cx="nan"'),
                ('data-train-anchor="N1" cx="438" cy="232"', 'data-train-anchor="N1" cx="438"'))

    def test_a_drawing_that_cannot_be_styled_is_refused_when_it_is_read(self) -> None:
        for old, new in self.UNSTYLED:
            with self.assertRaisesRegex(lpd.PlannedError, "cannot be styled", msg=new):
                lpd.load_planned(self.edited("track-plan.svg", old, new))

    def test_a_bad_drawing_leaves_the_oval_on_screen(self) -> None:
        """The planned drawing is read at every start, so a fault in it must not stop KITT LINK."""
        load = lpd.load_planned
        for old, new in self.UNSTYLED:
            folder = self.edited("track-plan.svg", old, new)
            args = lm.build_parser().parse_args(["--no-log", "--demo"])
            with mock.patch.object(lm.lpd, "load_planned", lambda: load(folder)):
                state, source, _log, _ports = lm.prepare(args)
            source.close()
            self.assertIsNone(state.full)
            self.assertIn("cannot be styled", state.full_error)
            self.assertIsNotNone(state.layout)
            self.assertEqual(state.layout_error, "")


class GuardTests(unittest.TestCase):
    """No program that acts on a layout, or says what is on it, accepts one marked planned."""

    def setUp(self) -> None:
        self.layout = lpd.load_planned()

    def oval_marked_planned(self, name: str) -> pathlib.Path:
        """A complete, real layout folder with only the flag added to one file: that alone must be enough."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name) / "oval"
        shutil.copytree(OVAL, folder)
        path = folder / name
        path.write_text(path.read_text(encoding="utf-8").replace("schema_version = 1", "schema_version = 1\nplanned = true", 1),
                        encoding="utf-8")
        return folder

    def folders(self):
        return (FULL, self.oval_marked_planned("map.toml"), self.oval_marked_planned("diagram.toml"))

    def test_dispatch_map(self) -> None:
        for folder in self.folders():
            with self.assertRaisesRegex(dm.PlannedLayoutError, "planned, not built"):
                dm.load_map(folder / "map.toml")
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(dm.main(["--map", str(folder / "map.toml")]), 2)
            self.assertIn("planned, not built", err.getvalue())

    def test_only_false_means_built(self) -> None:
        dm.refuse_planned({"planned": False}, "x")
        dm.refuse_planned({}, "x")
        for value in (True, 1, 0, "", "false", "no", []):
            with self.assertRaises(dm.PlannedLayoutError, msg=repr(value)):
                dm.refuse_planned({"planned": value}, "x")

    def test_a_map_that_cannot_be_read_is_not_taken_as_built(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dm.refuse_planned_folder(tmp, "x")                    # no map.toml: nothing is marked
            for name in ("map.toml", "diagram.toml"):
                path = pathlib.Path(tmp) / name
                path.write_text("planned = tr", encoding="utf-8")
                with self.assertRaises(dm.MapError):
                    dm.refuse_planned_folder(tmp, "x")
                path.unlink()

    def test_dispatcher(self) -> None:
        with self.assertRaises(dm.PlannedLayoutError):
            dp.Dispatcher(self.layout, dp.DryRunTransport())
        for folder in self.folders():
            for live in (False, True):
                with self.assertRaises(dm.PlannedLayoutError):
                    ls.build_dispatcher(folder / "map.toml", live=live)

    def test_supervised_lap_and_drive(self) -> None:
        """Both take the port and the block list from the dispatch map, before anything is opened."""
        for folder in self.folders():
            with self.assertRaises(dm.PlannedLayoutError):
                sd._site(types.SimpleNamespace(map=folder / "map.toml", port="none", baud=115200))
        self.assertTrue(ls.sl.FULL_LAYOUT_REFUSED)                # the lap's --layout full stays refused (D-316)

    def test_track_diagram(self) -> None:
        for folder in self.folders():
            with self.assertRaisesRegex(lay.LayoutError, "planned, not built"):
                lay.load_layout(folder)
        with self.assertRaisesRegex(lay.LayoutError, "planned, not built"):
            lay.LayoutState(self.layout)
        with self.assertRaisesRegex(lay.LayoutError, "planned, not built"):
            lay.parse_diagram({"schema_version": 1, "planned": True}, dm.load_map(OVAL / "map.toml"))

    def test_throttle(self) -> None:
        for folder in self.folders():
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(tg.main(["--loco", "6313", "--layout", str(folder)]), 2)
            self.assertIn("planned, not built", err.getvalue())
            zones, problem = tm.load_zones(folder / "automation.toml")
            self.assertEqual(zones, {})
            self.assertIn("planned, not built", problem)

    def test_right_of_way(self) -> None:
        for act in (lambda: rw.Topology(self.layout), lambda: rw.plan(self.layout, [], {}, {}),
                    lambda: rw.simulate(self.layout, [], {}, {})):
            with self.assertRaises(dm.PlannedLayoutError):
                act()

    def test_occupancy(self) -> None:
        for folder in self.folders():
            with self.assertRaisesRegex(oc.OccupancyConfigError, "planned, not built"):
                oc.load_config(folder / "occupancy.toml")
            tracker, why = lo.Tracker.build(self.layout, folder, False, None)
            self.assertIsNone(tracker)
            self.assertIn("planned, not built", why)
        with self.assertRaises(dm.PlannedLayoutError):
            oc.Topo(self.layout, oc.load_config(OVAL / "occupancy.toml"))

    def test_signals_and_prog_reader(self) -> None:
        for folder in self.folders():
            with self.assertRaisesRegex(cl.CrorLayoutError, "planned, not built"):
                cl.load(folder, [], [])
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(pr.main(["--once", "--layout", str(folder)]), 2)
            self.assertIn("planned, not built", err.getvalue())

    def test_the_oval_still_loads_everywhere(self) -> None:
        self.assertEqual(lay.DEFAULT_LAYOUT, OVAL)
        diagram = lay.load_layout()
        rw.Topology(diagram.signals)
        self.assertTrue(oc.load_config(OVAL / "occupancy.toml").detectors)
        self.assertEqual(tm.load_zones(OVAL / "automation.toml")[1], "")


class MonitorTests(unittest.TestCase):
    def prepared(self, *argv: str):
        args = lm.build_parser().parse_args(["--no-log", "--demo", *argv])
        state, source, _log, _ports = lm.prepare(args)
        self.addCleanup(source.close)
        return state

    def test_the_oval_is_the_default(self) -> None:
        self.assertEqual(lpd.VIEWS[0], lpd.VIEW_OVAL)
        self.assertEqual(lm.build_parser().parse_args([]).layout_view, lpd.VIEW_OVAL)
        self.assertFalse(self.prepared().full_view)

    def test_the_full_view_changes_nothing_but_the_drawing(self) -> None:
        state = self.prepared("--layout-view", "full")
        self.assertTrue(state.full_view)
        self.assertEqual(set(state.layout.diagram.blocks), set(lay.load_layout().blocks))
        before = lpd.styled_svg(state.full, True)
        for i, line in enumerate(("<Q 101>", "<q 101>", "<H 1 1>", "<iDCC-EX V-5.6.6 / X>")):
            state.ingest(lm.Event(ts=float(i), link="csb1", dir="rx", line=line, prog="test", mono=float(i)))
        self.assertEqual(lpd.styled_svg(state.full, True), before)
        self.assertEqual({state.full.block_state(b) for b in state.full.blocks}, {lpd.PLANNED})

    def test_layout_option_cannot_make_the_planned_folder_the_layout(self) -> None:
        state = self.prepared("--layout", str(FULL))
        self.assertIsNone(state.layout)
        self.assertIn("planned, not built", state.layout_error)

    def test_no_layout_says_why_the_full_layout_is_not_shown(self) -> None:
        for argv in (["--no-layout", "--layout-view", "full"], ["--no-layout", "--layout-view", "full", "--compact"]):
            state, out = self.prepared(*argv), io.StringIO()
            self.assertIsNone(state.full)
            lm.PlainRenderer(out, compact="--compact" in argv).start(state)
            self.assertIn("full layout not shown: the track diagram is off (--no-layout)", out.getvalue())
        out = io.StringIO()
        lm.PlainRenderer(out).start(self.prepared("--no-layout"))
        self.assertNotIn("full layout", out.getvalue())

    def test_window_titles(self) -> None:
        state, oval = self.prepared(), lpd.VIEW_LABELS[lpd.VIEW_OVAL]
        self.assertEqual(lg.layout_title(state, lpd.VIEW_FULL, oval)[0], "PLANNED, NOT BUILT")
        self.assertEqual(lg.layout_title(state, lpd.VIEW_OVAL, oval)[:2],
                         ("candidate plan, not the flashed sketch",
                          "4' x 8' oval · candidate plan, not the flashed sketch · DEMO wiring"))
        self.assertIn("4' x 8' oval", lg.layout_title(state, lpd.VIEW_OVAL, "Layout read")[0])
        key = lg.full_key_markup(state)
        self.assertIn("planned, not built", key)
        self.assertNotIn("free", key)

    def test_plain_window(self) -> None:
        for argv, wanted in (([], None), (["--layout-view", "full"], "ARRS"), (["--layout-view", "full", "--compact"], "16 blocks")):
            out = io.StringIO()
            state = self.prepared(*argv)
            lm.PlainRenderer(out, compact="--compact" in argv).start(state)
            if wanted is None:
                self.assertNotIn(lpd.HEADING, out.getvalue())
            else:
                self.assertIn(wanted, out.getvalue())
                self.assertIn(lpd.HEADING, out.getvalue())


if __name__ == "__main__":
    unittest.main()
