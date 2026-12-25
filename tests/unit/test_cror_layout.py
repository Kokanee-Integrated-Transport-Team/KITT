"""Tests for the CROR signal locations and routes (services/pi_services/cror_layout.py).

The 4' x 8' oval: T1 and T2 on the north straight, T3 and T4 on the south straight, each pair with a
bypass. Text only, no hardware.
"""

import pathlib
import tempfile
import tomllib
import unittest

from services.pi_services import cror_layout as cl
from services.pi_services import link_signals as ls

REPO = pathlib.Path(__file__).resolve().parents[2]
OVAL = REPO / "kitt" / "layouts" / "oval-4x8"
BLOCKS = ["west_curve", "east_curve", "north_main", "north_bypass", "south_main", "south_bypass"]
TURNOUTS = ["T1", "T2", "T3", "T4"]
S, D = cl.STRAIGHT, cl.DIVERGING


def track(connections, blocks, turnouts):
    return ls.parse_signals({"connections": connections}, blocks, turnouts)


class LayoutCase(unittest.TestCase):
    def locate(self, t, turnouts):
        """The locations of a track that must be accepted: every next signal is None or a location, and
        ``incomplete`` lists no route."""
        locs = cl.locations(t, turnouts)
        for loc in locs.values():
            for r in loc.routes:
                self.assertTrue(r.next_signal is None or r.next_signal in locs, r)
        self.assertEqual([p for p in cl.incomplete(t, turnouts) if "leads to" in p], [])
        return locs


class OvalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.locs = cl.load(OVAL, BLOCKS, TURNOUTS)

    def test_twelve_locations(self):
        self.assertEqual(sorted(self.locs), sorted(f"{t}{x}" for t in TURNOUTS for x in "FMS"))

    def test_approach_blocks(self):
        self.assertEqual(self.locs["T1F"].approach, "west_curve")
        self.assertEqual(self.locs["T1M"].approach, "north_main")
        self.assertEqual(self.locs["T1S"].approach, "north_bypass")
        self.assertEqual(self.locs["T3F"].approach, "east_curve")

    def test_facing_routes(self):
        routes = {r.turnouts: r for r in self.locs["T1F"].routes}
        self.assertEqual(set(routes), {(("T1", S),), (("T1", D),)})
        main, bypass = routes[(("T1", S),)], routes[(("T1", D),)]
        self.assertEqual((main.blocks, main.next_signal, main.speed), (("north_main",), "T2M", cl.NORMAL))
        self.assertEqual((bypass.blocks, bypass.next_signal, bypass.speed), (("north_bypass",), "T2S", cl.SLOW))

    def test_trailing_routes(self):
        (m,) = self.locs["T2M"].routes
        self.assertEqual((m.turnouts, m.blocks, m.next_signal, m.speed), ((("T2", S),), ("east_curve",), "T3F", cl.NORMAL))
        (s,) = self.locs["T2S"].routes
        self.assertEqual((s.turnouts, s.blocks, s.next_signal, s.speed), ((("T2", D),), ("east_curve",), "T3F", cl.SLOW))

    def test_clockwise_chain(self):
        mains = {t: S for t in TURNOUTS}
        self.assertEqual(cl.chain(self.locs, "T1F", mains), ["T1F", "T2M", "T3F", "T4M"])

    def test_counter_clockwise_chain(self):
        mains = {t: S for t in TURNOUTS}
        self.assertEqual(cl.chain(self.locs, "T2F", mains), ["T2F", "T1M", "T4F", "T3M"])

    def test_bypass_chain(self):
        bypass = {"T1": D, "T2": D, "T3": S, "T4": S}
        self.assertEqual(cl.chain(self.locs, "T1F", bypass), ["T1F", "T2S", "T3F", "T4M"])

    def test_every_route_has_a_next_signal(self):
        for loc in self.locs.values():
            for r in loc.routes:
                self.assertIn(r.next_signal, self.locs, r)


class ShapeTests(LayoutCase):
    def test_dead_end(self):
        t = track([["main.B", "T1.trunk"], ["siding.A", "T1.diverging"], ["spur.A", "T1.straight"]],
                  ["main", "siding", "spur"], ["T1"])
        locs = self.locate(t, ["T1"])
        for r in locs["T1F"].routes:
            self.assertIsNone(r.next_signal)
        (r,) = locs["T1M"].routes
        self.assertEqual((r.blocks, r.next_signal), (("main",), None))

    def test_crossover_has_no_signal_between(self):
        # Two tracks joined by a crossover: T5.diverging joins T6.diverging directly.
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"]]
        t = track(conn, ["w1", "e1", "w2", "e2"], ["T5", "T6"])
        locs = self.locate(t, ["T5", "T6"])
        self.assertNotIn("T5S", locs)
        self.assertNotIn("T6S", locs)
        cross = [r for r in locs["T5F"].routes if ("T5", D) in r.turnouts]
        self.assertEqual(len(cross), 1)
        self.assertEqual(cross[0].turnouts, (("T5", D), ("T6", D)))
        self.assertEqual((cross[0].blocks, cross[0].speed), (("e2",), cl.SLOW))

    def test_block_to_block_joint_continues(self):
        t = track([["a.B", "b.A"], ["b.B", "T1.trunk"], ["T1.straight", "c.A"], ["T1.diverging", "d.A"]],
                  ["a", "b", "c", "d"], ["T1"])
        (r,) = self.locate(t, ["T1"])["T1M"].routes
        self.assertEqual(r.blocks, ("b", "a"))
        self.assertIsNone(r.next_signal)

    def test_unconnected_leg_gets_no_route(self):
        t = track([["main.B", "T1.trunk"], ["spur.A", "T1.straight"]], ["main", "spur"], ["T1"])
        (r,) = self.locate(t, ["T1"])["T1F"].routes
        self.assertEqual(r.turnouts, (("T1", S),))
        self.assertTrue(r.blocks)

    def test_overlap_is_the_next_turnout(self):
        locs = cl.load(OVAL, BLOCKS, TURNOUTS)
        for loc in locs.values():
            for r in loc.routes:
                self.assertEqual(r.overlap, (r.next_signal[:-1],))

    def test_long_ladder_is_not_called_a_loop(self):
        # 20 turnouts chained through their diverging legs, each straight leg a long spur of 12 blocks.
        conn, blocks, turnouts = [], [], []
        for i in range(20):
            turnouts.append(f"T{i}")
        blocks.append("start")
        conn.append(["start.B", "T0.trunk"])
        for i in range(20):
            prev = f"T{i}.straight"
            for j in range(12):
                b = f"s{i}_{j}"
                blocks.append(b)
                conn.append([prev, f"{b}.A"])
                prev = f"{b}.B"
            if i < 19:
                link = f"l{i}"
                blocks.append(link)
                conn.append([f"T{i}.diverging", f"{link}.A"])
                conn.append([f"{link}.B", f"T{i + 1}.trunk"])
            else:
                blocks.append("end")
                conn.append([f"T{i}.diverging", "end.A"])
        locs = self.locate(track(conn, blocks, turnouts), turnouts)
        self.assertEqual(len(locs["T0F"].routes), 2)

    def test_loop_without_turnout_refused(self):
        # Two turnouts joined trunk to straight both ways: a train entering from block a would run
        # T1 -> T2 -> T1 -> ... with no block on the way.
        t = track([["a.B", "T1.diverging"], ["T1.trunk", "T2.straight"], ["T2.trunk", "T1.straight"],
                   ["T2.diverging", "b.A"]], ["a", "b"], ["T1", "T2"])
        with self.assertRaisesRegex(cl.CrorLayoutError, "meets T1 twice"):
            cl.locations(t, ["T1", "T2"])

    def test_route_to_a_signal_with_no_way_on_is_refused(self):
        # T2's trunk has nothing connected, so T2M has no route and is dropped: T1F must not name it.
        conn = [["m.B", "T1.trunk"], ["T1.straight", "b.A"], ["b.B", "T2.straight"], ["T1.diverging", "d.A"]]
        t = track(conn, ["m", "b", "d"], ["T1", "T2"])
        with self.assertRaisesRegex(cl.CrorLayoutError, "T1F: route over T1 straight leads to T2M"):
            cl.locations(t, ["T1", "T2"])
        self.assertEqual(cl.incomplete(t, ["T1", "T2"]),
                         ["T2.trunk: nothing connected", "T2.diverging: nothing connected",
                          "T2: no signal location",
                          "T1F: route over T1 straight leads to T2M, which is not a signal location"])

    def test_turnout_list_shorter_than_the_track_is_refused(self):
        with open(OVAL / "block_signals.toml", "rb") as fh:
            t = track(tomllib.load(fh)["connections"], BLOCKS, TURNOUTS)
        with self.assertRaises(cl.CrorLayoutError) as caught:
            cl.locations(t, ["T1", "T2", "T3"])
        listed = cl.incomplete(t, ["T1", "T2", "T3"])
        self.assertEqual(sorted(line.split(", which")[0] for line in listed),
                         ["T1M: route over T1 straight leads to T4F", "T1S: route over T1 diverging leads to T4F",
                          "T3F: route over T3 diverging leads to T4S", "T3F: route over T3 straight leads to T4M",
                          "T4: on the track but not in the turnouts given"])
        self.assertEqual(listed[0], "T4: on the track but not in the turnouts given")
        self.assertEqual(str(caught.exception), "incomplete track: " + "; ".join(listed))

    def test_every_turnout_left_out_is_listed_in_name_order(self):
        conn = [["a.B", "T9.trunk"], ["T9.straight", "b.A"], ["c.B", "T10.trunk"], ["T10.straight", "d.A"],
                ["e.B", "T2.trunk"], ["T2.straight", "f.A"]]
        t = track(conn, ["a", "b", "c", "d", "e", "f"], ["T2", "T9", "T10"])
        want = [f"{tn}: on the track but not in the turnouts given" for tn in ("T10", "T2", "T9")]
        self.assertEqual(cl.incomplete(t, []), want)
        with self.assertRaises(cl.CrorLayoutError) as caught:
            cl.locations(t, [])
        self.assertEqual(str(caught.exception), "incomplete track: " + "; ".join(want))

    def test_turnouts_given_as_a_string_are_refused(self):
        # "T1" in "T1T2T3T4" is true, so a string would pass every check and give no signals.
        with open(OVAL / "block_signals.toml", "rb") as fh:
            t = track(tomllib.load(fh)["connections"], BLOCKS, TURNOUTS)
        for call in (lambda: cl.locations(t, "T1T2T3T4"), lambda: cl.incomplete(t, "T1T2T3T4"),
                     lambda: cl.load(OVAL, BLOCKS, "T1T2T3T4")):
            with self.assertRaisesRegex(cl.CrorLayoutError, "not a string"):
                call()

    def test_turnout_inside_a_ladder_is_not_incomplete(self):
        # T1 joins only other turnouts, so it has no signal of its own; T0F's routes run over it.
        conn = [["m.B", "T0.trunk"], ["T0.straight", "T1.trunk"], ["T0.diverging", "a.A"],
                ["T1.straight", "T2.trunk"], ["T1.diverging", "T3.trunk"], ["T2.straight", "b.A"],
                ["T2.diverging", "c.A"], ["T3.straight", "d.A"], ["T3.diverging", "e.A"]]
        tns = ["T0", "T1", "T2", "T3"]
        t = track(conn, ["m", "a", "b", "c", "d", "e"], tns)
        self.assertNotIn("T1", {loc.turnout for loc in self.locate(t, tns).values()})
        self.assertEqual(cl.incomplete(t, tns), [])

    def test_turnouts_with_no_block_and_no_route_are_listed(self):
        # Every leg is joined, but no block meets them, so no signal ever leads over them.
        conn = [["T5.trunk", "T6.trunk"], ["T5.straight", "T6.straight"], ["T5.diverging", "T6.diverging"]]
        t = track(conn, [], ["T5", "T6"])
        self.assertEqual(cl.incomplete(t, ["T5", "T6"]), ["T5: no signal location", "T6: no signal location"])

    def test_turnout_left_out_with_no_route_to_it_is_refused(self):
        # A crossover with only T5 given: no route names a signal of T6, but T6's legs would have none.
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"]]
        t = track(conn, ["w1", "e1", "w2", "e2"], ["T5", "T6"])
        self.assertEqual(cl.incomplete(t, ["T5"]), ["T6: on the track but not in the turnouts given"])
        with self.assertRaisesRegex(cl.CrorLayoutError, "T6: on the track but not in the turnouts given"):
            cl.locations(t, ["T5"])
        self.assertEqual(cl.incomplete(t, ["T5", "T6"]), [])

    def test_missing_signal_after_two_turnouts_names_the_whole_route(self):
        # The crossover leads on to T7, whose other legs are open: both routes into T7M are refused.
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"], ["e2.B", "T7.straight"]]
        tns = ["T5", "T6", "T7"]
        t = track(conn, ["w1", "e1", "w2", "e2"], tns)
        with self.assertRaises(cl.CrorLayoutError) as caught:
            cl.locations(t, tns)
        for line in ("T5F: route over T5 diverging, T6 diverging leads to T7M, which is not a signal location",
                     "T6M: route over T6 straight leads to T7M, which is not a signal location"):
            self.assertIn(line, str(caught.exception))
            self.assertIn(line, cl.incomplete(t, tns))

    def test_load_refuses_a_route_to_a_missing_signal(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder)
            (path / "block_signals.toml").write_text(
                'connections = [["m.B", "T1.trunk"], ["T1.straight", "b.A"], ["b.B", "T2.straight"], '
                '["T1.diverging", "d.A"]]\n', encoding="utf-8")
            with self.assertRaisesRegex(cl.CrorLayoutError, "T1F.*T2M"):
                cl.load(path, ["m", "b", "d"], ["T1", "T2"])


class DistrictTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.locs = cl.load(OVAL, BLOCKS, TURNOUTS)

    def test_one_district_is_clean(self):
        self.assertEqual(cl.district_errors(self.locs, {b: "D1" for b in BLOCKS}, {t: "D1" for t in TURNOUTS}), [])

    def test_head_leading_into_another_district_is_listed(self):
        blocks = {b: "D1" for b in BLOCKS}
        blocks["east_curve"] = "D2"
        errors = cl.district_errors(self.locs, blocks, {t: "D1" for t in TURNOUTS})
        self.assertTrue(any(e.startswith("T2M: block east_curve") for e in errors), errors)
        self.assertTrue(any(e.startswith("T2S: block east_curve") for e in errors), errors)
        self.assertFalse(any(e.startswith("T1F") for e in errors), errors)

    def test_any_two_district_split_lists_signals(self):
        # D-581 (b) alone cannot be met with signals on every leg (docs/cror-signals.md 5.2).
        import itertools
        names = BLOCKS + TURNOUTS
        for bits in itertools.product("XY", repeat=len(names)):
            if len(set(bits)) < 2:
                continue
            d = dict(zip(names, bits))
            errors = cl.district_errors(self.locs, {b: d[b] for b in BLOCKS}, {t: d[t] for t in TURNOUTS})
            self.assertTrue(errors, d)

    def test_overlap_turnout_in_another_district_is_listed_once(self):
        turnouts = {t: "D1" for t in TURNOUTS}
        turnouts["T2"] = "D2"
        errors = cl.district_errors(self.locs, {b: "D1" for b in BLOCKS}, turnouts)
        self.assertIn("T1F: turnout T2 is in D2, not D1", errors)
        self.assertEqual(len(errors), len(set(errors)))

    def test_unknown_block_district_is_listed(self):
        errors = cl.district_errors(self.locs, {}, {t: "D1" for t in TURNOUTS})
        self.assertIn("T1F: block north_main is in an unknown district, not D1", errors)

    def test_unknown_district_is_listed(self):
        errors = cl.district_errors(self.locs, {}, {"T1": "D1"})
        self.assertTrue(any("not known" in e for e in errors))
        self.assertTrue(any("unknown district" in e for e in errors))


class ReviewShapeTests(LayoutCase):
    """Shapes from the review of 2026-12-23 (review/cror-263-265-review-2026-12-23.md, #265 findings)."""

    def test_mixed_route_is_slow_either_order(self):
        # T1.trunk joined to T2.trunk (back to back): T1 straight then T2 diverging, and the reverse.
        conn = [["a.B", "T1.straight"], ["b.B", "T1.diverging"], ["T1.trunk", "T2.trunk"],
                ["T2.straight", "c.A"], ["T2.diverging", "d.A"]]
        locs = self.locate(track(conn, ["a", "b", "c", "d"], ["T1", "T2"]), ["T1", "T2"])
        speeds = {r.turnouts: r.speed for r in locs["T1M"].routes}
        self.assertEqual(speeds[(("T1", S), ("T2", D))], cl.SLOW)
        self.assertEqual(speeds[(("T1", S), ("T2", S))], cl.NORMAL)
        speeds = {r.turnouts: r.speed for r in locs["T1S"].routes}
        self.assertEqual(speeds[(("T1", D), ("T2", S))], cl.SLOW)

    def test_fan_of_directly_joined_turnouts_with_long_spurs(self):
        # 25 turnouts joined diverging-to-trunk with no block between, each straight leg a 12-block spur.
        conn, blocks, turnouts = [["start.B", "Y0.trunk"]], ["start"], [f"Y{i}" for i in range(25)]
        for i in range(25):
            prev = f"Y{i}.straight"
            for j in range(12):
                b = f"s{i}_{j}"
                blocks.append(b)
                conn.append([prev, f"{b}.A"])
                prev = f"{b}.B"
            conn.append([f"Y{i}.diverging", f"Y{i + 1}.trunk"] if i < 24 else ["Y24.diverging", "end.A"])
        blocks.append("end")
        locs = self.locate(track(conn, blocks, turnouts), turnouts)
        self.assertEqual(len(locs["Y0F"].routes), 26)
        longest = max(len(r.turnouts) for r in locs["Y0F"].routes)
        self.assertEqual(longest, 25)

    def test_long_plain_track_is_not_a_loop(self):
        conn = [["main.B", "T1.trunk"], ["T1.diverging", "d.A"]]
        blocks = ["main", "d"] + [f"b{i}" for i in range(300)]
        prev = "T1.straight"
        for i in range(300):
            conn.append([prev, f"b{i}.A"])
            prev = f"b{i}.B"
        locs = self.locate(track(conn, blocks, ["T1"]), ["T1"])
        straight = [r for r in locs["T1F"].routes if r.turnouts == (("T1", S),)]
        self.assertEqual(len(straight[0].blocks), 300)

    def test_reversing_loop_refused(self):
        conn = [["main.B", "T1.trunk"], ["T1.straight", "L.A"], ["L.B", "T1.diverging"]]
        t = track(conn, ["main", "L"], ["T1"])
        for work in (cl.locations, cl.incomplete):
            with self.assertRaisesRegex(cl.CrorLayoutError, "reversing track"):
                work(t, ["T1"])

    def test_balloon_with_a_turnout_inside_refused(self):
        conn = [["main.B", "T1.trunk"], ["T1.straight", "L1.A"], ["L1.B", "T2.trunk"], ["T2.straight", "L2.A"],
                ["L2.B", "T1.diverging"], ["T2.diverging", "spur.A"]]
        t = track(conn, ["main", "L1", "L2", "spur"], ["T1", "T2"])
        self.assertTrue(cl.reversing(t))
        with self.assertRaisesRegex(cl.CrorLayoutError, "reversing track"):
            cl.locations(t, ["T1", "T2"])

    def test_reversing_part_in_a_separate_piece_of_track(self):
        # A plain piece (names sorted first) and, apart from it, a balloon: the balloon must still be found.
        conn = [["A0.B", "A9.trunk"], ["A9.straight", "A1.A"], ["A9.diverging", "A2.A"],
                ["main.B", "T1.trunk"], ["T1.straight", "L.A"], ["L.B", "T1.diverging"]]
        t = track(conn, ["A0", "A1", "A2", "main", "L"], ["A9", "T1"])
        self.assertTrue(cl.reversing(t))
        with self.assertRaises(cl.CrorLayoutError):
            cl.locations(t, ["A9", "T1"])

    def test_balloon_through_a_block_to_block_joint(self):
        # Turnout named to sort first, so the search starts at the turnout and the conflict lands on a
        # block-to-block joint of the loop.
        conn = [["main.B", "A1.trunk"], ["A1.straight", "L0.A"], ["L0.B", "L1.A"], ["L1.B", "A1.diverging"]]
        problems = cl.reversing(track(conn, ["main", "L0", "L1"], ["A1"]))
        # Some line names the L0/L1 joint; which way round depends on the search order, which this test
        # does not pin (the renaming test below covers the result).
        self.assertTrue(any("L0.B" in line and "L1.A" in line for line in problems), problems)

    def test_reversing_shapes_found_under_every_naming(self):
        # The result must not depend on where the search starts: rename every block and turnout at random
        # (seeded) and check that each reversing shape is still found and each plain shape still passes.
        import random
        shapes = {
            "balloon": (True, [["m.B", "T.trunk"], ["T.straight", "p.A"], ["p.B", "q.A"], ["q.B", "T.diverging"]],
                        ["m", "p", "q"], ["T"]),
            "balloon with a turnout inside": (
                True, [["m.B", "T.trunk"], ["T.straight", "p.A"], ["p.B", "U.trunk"], ["U.straight", "q.A"],
                       ["q.B", "T.diverging"], ["U.diverging", "r.A"]], ["m", "p", "q", "r"], ["T", "U"]),
            "wye": (True, [["W1.straight", "a.A"], ["a.B", "W2.straight"], ["W2.diverging", "b.A"],
                           ["b.B", "W3.diverging"], ["W3.straight", "c.A"], ["c.B", "W1.diverging"],
                           ["W1.trunk", "x.A"], ["W2.trunk", "y.A"], ["W3.trunk", "z.A"]],
                    ["a", "b", "c", "x", "y", "z"], ["W1", "W2", "W3"]),
            "balloon closed B to B": (True, [["m.B", "T.trunk"], ["T.straight", "p.A"], ["p.B", "q.B"],
                                              ["q.A", "T.diverging"]], ["m", "p", "q"], ["T"]),
            "balloon closed A to A": (True, [["m.B", "T.trunk"], ["T.straight", "p.B"], ["p.A", "q.A"],
                                              ["q.B", "T.diverging"]], ["m", "p", "q"], ["T"]),
            "balloon closed trunk to trunk": (
                True, [["m.B", "T.trunk"], ["T.straight", "p.A"], ["p.B", "U.straight"], ["U.trunk", "V.trunk"],
                       ["V.straight", "q.A"], ["q.B", "T.diverging"], ["U.diverging", "r.A"],
                       ["V.diverging", "s.A"]], ["m", "p", "q", "r", "s"], ["T", "U", "V"]),
            "compact wye": (True, [["W1.straight", "W2.straight"], ["W2.diverging", "W3.diverging"],
                                   ["W3.straight", "W1.diverging"], ["W1.trunk", "x.A"], ["W2.trunk", "y.A"],
                                   ["W3.trunk", "z.A"]], ["x", "y", "z"], ["W1", "W2", "W3"]),
            "oval": (False, [["w.A", "T1.trunk"], ["w.B", "T4.trunk"], ["e.A", "T2.trunk"], ["e.B", "T3.trunk"],
                             ["n.A", "T1.straight"], ["n.B", "T2.straight"], ["nb.A", "T1.diverging"],
                             ["nb.B", "T2.diverging"], ["s.A", "T4.straight"], ["s.B", "T3.straight"],
                             ["sb.A", "T4.diverging"], ["sb.B", "T3.diverging"]],
                     ["w", "e", "n", "nb", "s", "sb"], ["T1", "T2", "T3", "T4"]),
            "passing loop": (False, [["w.B", "Y.trunk"], ["Y.straight", "l.A"], ["l.B", "X.straight"],
                                     ["X.diverging", "Y.diverging"], ["X.trunk", "z.A"]], ["w", "l", "z"], ["X", "Y"]),
        }
        rng = random.Random(626)
        for name, (reverses, conn, blocks, turnouts) in shapes.items():
            owners = blocks + turnouts
            # the trunk-to-trunk balloon is caught by a narrow set of search orders, so it gets more namings
            for _ in range(400 if "trunk to trunk" in name else 40):
                new = rng.sample([f"N{i:02d}" for i in range(60)], len(owners))
                ren = dict(zip(owners, new))

                def port(text):
                    owner, side = text.split(".")
                    return f"{ren[owner]}.{side}"

                t = track([[port(a), port(b)] for a, b in conn], [ren[b] for b in blocks],
                          [ren[x] for x in turnouts])
                self.assertEqual(bool(cl.reversing(t)), reverses, (name, ren))
                if not reverses:
                    self.locate(t, [ren[x] for x in turnouts])

    def test_turnout_joined_to_itself_refused(self):
        # Two namings: the search starts at the turnout in the first ("T" sorts before "m") and at the block in
        # the second.
        for block, turnout in (("m", "T"), ("a", "t")):
            with self.subTest(block=block, turnout=turnout):
                conn = [[f"{block}.B", f"{turnout}.trunk"], [f"{turnout}.straight", f"{turnout}.diverging"]]
                t = track(conn, [block], [turnout])
                self.assertTrue(cl.reversing(t))
                with self.assertRaisesRegex(cl.CrorLayoutError, "reversing"):
                    cl.locations(t, [turnout])

    def test_wye_refused(self):
        conn = [["W1.straight", "a.A"], ["a.B", "W2.straight"], ["W2.diverging", "b.A"], ["b.B", "W3.diverging"],
                ["W3.straight", "c.A"], ["c.B", "W1.diverging"], ["W1.trunk", "main.A"], ["W2.trunk", "x.A"],
                ["W3.trunk", "tail.A"]]
        t = track(conn, ["a", "b", "c", "main", "x", "tail"], ["W1", "W2", "W3"])
        self.assertTrue(cl.reversing(t))
        with self.assertRaises(cl.CrorLayoutError):
            cl.locations(t, ["W1", "W2", "W3"])

    def test_passing_loop_is_not_reversing(self):
        # Y and X joined straight to each other on the short side: every path runs W to Z one way.
        conn = [["W.B", "Y.trunk"], ["Y.straight", "L.A"], ["L.B", "X.straight"], ["X.diverging", "Y.diverging"],
                ["X.trunk", "Z.A"]]
        t = track(conn, ["W", "L", "Z"], ["X", "Y"])
        self.assertEqual(cl.reversing(t), [])
        locs = self.locate(t, ["X", "Y"])
        self.assertIn("YF", locs)

    def test_known_shapes_are_not_reversing(self):
        with open(OVAL / "block_signals.toml", "rb") as fh:
            oval = tomllib.load(fh)["connections"]
        self.assertEqual(cl.reversing(track(oval, BLOCKS, TURNOUTS)), [])
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"]]
        self.assertEqual(cl.reversing(track(conn, ["w1", "e1", "w2", "e2"], ["T5", "T6"])), [])

    def test_overlap_follows_the_direction_of_travel(self):
        # T5 and T6 a crossover; T6's trunk joined straight to T9's trunk; T8 feeds T5's trunk through w1.
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "T9.trunk"], ["T9.straight", "e2.A"], ["T9.diverging", "e3.A"],
                ["e1.B", "T7.straight"], ["T7.trunk", "x.A"], ["T7.diverging", "y.A"],
                ["w1.A", "T8.straight"], ["T8.trunk", "z.A"], ["T8.diverging", "q.A"]]
        names = ["w1", "e1", "w2", "e2", "e3", "x", "y", "z", "q"]
        tns = ["T5", "T6", "T7", "T8", "T9"]
        locs = self.locate(track(conn, names, tns), tns)
        into_m = [r for r in locs["T7F"].routes if r.next_signal == "T5M"]
        self.assertTrue(into_m)
        for r in into_m:
            # a train past T5M leaves T5 by its trunk: T6 and T9 cannot be reached
            self.assertEqual(r.overlap, ("T5",))
        into_f = [r for r in locs["T8F"].routes if r.next_signal == "T5F"]
        self.assertTrue(into_f)
        for r in into_f:
            # past T5F the diverging leg leads through T6 and on to T9 (two joints away)
            self.assertEqual(set(r.overlap), {"T5", "T6", "T9"})

    def test_district_errors_check_later_and_overlap_turnouts(self):
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"]]
        names = ["w1", "e1", "w2", "e2"]
        locs = self.locate(track(conn, names, ["T5", "T6"]), ["T5", "T6"])
        blocks = {b: "D1" for b in names}
        errors = cl.district_errors(locs, blocks, {"T5": "D1", "T6": "D2"})
        self.assertTrue(any(e.startswith("T5F: turnout T6 is in D2") for e in errors), errors)
        errors = cl.district_errors(locs, blocks, {"T5": "D1"})
        self.assertTrue(any(e.startswith("T5F: turnout T6 is in an unknown district") for e in errors), errors)

    def test_chain_stops_at_a_trailing_turnout_set_against(self):
        locs = cl.load(OVAL, BLOCKS, TURNOUTS)
        positions = {"T1": S, "T2": D, "T3": S, "T4": S}
        self.assertEqual(cl.chain(locs, "T1F", positions), ["T1F", "T2M"])

    def test_chain_needs_every_turnout_of_a_route_set(self):
        # The crossover shape with a turnout beyond e2, so the crossover route has a next signal (T7M).
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"], ["e2.B", "T7.straight"], ["T7.trunk", "x.A"],
                ["T7.diverging", "y.A"]]
        tns = ["T5", "T6", "T7"]
        locs = self.locate(track(conn, ["w1", "e1", "w2", "e2", "x", "y"], tns), tns)
        self.assertEqual(cl.chain(locs, "T5F", {"T5": D}), ["T5F"])
        self.assertEqual(cl.chain(locs, "T5F", {"T5": D, "T6": S}), ["T5F"])
        self.assertEqual(cl.chain(locs, "T5F", {"T5": D, "T6": D}), ["T5F", "T7M"])

    def test_chain_lists_only_locations(self):
        locs = cl.load(OVAL, BLOCKS, TURNOUTS)
        mains = {t: S for t in TURNOUTS}
        self.assertEqual(cl.chain(locs, "nope", {}), [])
        without = {name: loc for name, loc in locs.items() if name != "T2M"}
        self.assertEqual(cl.chain(without, "T1F", mains), ["T1F"])
        self.assertEqual(cl.chain(locs, "T1F", mains, 2), ["T1F", "T2M"])
        self.assertEqual(cl.chain(locs, "T1F", mains, 0), [])

    def test_incomplete_turnouts_are_listed(self):
        conn = [["main.B", "T1.trunk"], ["T1.straight", "a.A"]]
        t = track(conn, ["main", "a"], ["T1", "T9"])
        problems = cl.incomplete(t, ["T1", "T9"])
        self.assertIn("T1.diverging: nothing connected", problems)
        self.assertIn("T9: no signal location", problems)
        with open(OVAL / "block_signals.toml", "rb") as fh:
            connections = tomllib.load(fh)["connections"]
        self.assertEqual(cl.incomplete(track(connections, BLOCKS, TURNOUTS), TURNOUTS), [])

    def test_location_with_no_route_is_dropped(self):
        # T2's trunk joined to T1, T1's other legs missing: T2S would have no route.
        conn = [["T1.straight", "T2.trunk"], ["T2.straight", "c.A"], ["T2.diverging", "d.A"]]
        locs = self.locate(track(conn, ["c", "d"], ["T1", "T2"]), ["T1", "T2"])
        for loc in locs.values():
            self.assertTrue(loc.routes, loc.name)


if __name__ == "__main__":
    unittest.main()
