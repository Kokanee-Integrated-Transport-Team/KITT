"""Tests for the CROR signal locations and routes (services/pi_services/cror_layout.py).

The 4' x 8' oval: T1 and T2 on the north straight, T3 and T4 on the south straight, each pair with a
bypass. Text only, no hardware.
"""

import pathlib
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


class ShapeTests(unittest.TestCase):
    def test_dead_end(self):
        t = track([["main.B", "T1.trunk"], ["siding.A", "T1.diverging"], ["spur.A", "T1.straight"]],
                  ["main", "siding", "spur"], ["T1"])
        locs = cl.locations(t, ["T1"])
        for r in locs["T1F"].routes:
            self.assertIsNone(r.next_signal)
        (r,) = locs["T1M"].routes
        self.assertEqual((r.blocks, r.next_signal), (("main",), None))

    def test_crossover_has_no_signal_between(self):
        # Two tracks joined by a crossover: T5.diverging joins T6.diverging directly.
        conn = [["w1.B", "T5.trunk"], ["T5.straight", "e1.A"], ["T5.diverging", "T6.diverging"],
                ["w2.B", "T6.straight"], ["T6.trunk", "e2.A"]]
        t = track(conn, ["w1", "e1", "w2", "e2"], ["T5", "T6"])
        locs = cl.locations(t, ["T5", "T6"])
        self.assertNotIn("T5S", locs)
        self.assertNotIn("T6S", locs)
        cross = [r for r in locs["T5F"].routes if ("T5", D) in r.turnouts]
        self.assertEqual(len(cross), 1)
        self.assertEqual(cross[0].turnouts, (("T5", D), ("T6", D)))
        self.assertEqual((cross[0].blocks, cross[0].speed), (("e2",), cl.SLOW))

    def test_block_to_block_joint_continues(self):
        t = track([["a.B", "b.A"], ["b.B", "T1.trunk"], ["T1.straight", "c.A"], ["T1.diverging", "d.A"]],
                  ["a", "b", "c", "d"], ["T1"])
        (r,) = cl.locations(t, ["T1"])["T1M"].routes
        self.assertEqual(r.blocks, ("b", "a"))
        self.assertIsNone(r.next_signal)

    def test_unconnected_leg_gets_no_route(self):
        t = track([["main.B", "T1.trunk"], ["spur.A", "T1.straight"]], ["main", "spur"], ["T1"])
        (r,) = cl.locations(t, ["T1"])["T1F"].routes
        self.assertEqual(r.turnouts, (("T1", S),))
        self.assertTrue(r.blocks)

    def test_overlap_is_the_next_turnout(self):
        locs = cl.load(OVAL, BLOCKS, TURNOUTS)
        for loc in locs.values():
            for r in loc.routes:
                self.assertEqual(r.overlap, r.next_signal[:-1])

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
        locs = cl.locations(track(conn, blocks, turnouts), turnouts)
        self.assertEqual(len(locs["T0F"].routes), 2)

    def test_loop_without_turnout_refused(self):
        # Two turnouts joined trunk to straight both ways: a train entering from block a would run
        # T1 -> T2 -> T1 -> ... with no block on the way.
        t = track([["a.B", "T1.diverging"], ["T1.trunk", "T2.straight"], ["T2.trunk", "T1.straight"],
                   ["T2.diverging", "b.A"]], ["a", "b"], ["T1", "T2"])
        with self.assertRaises(cl.CrorLayoutError):
            cl.locations(t, ["T1", "T2"])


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

    def test_unknown_district_is_listed(self):
        errors = cl.district_errors(self.locs, {}, {"T1": "D1"})
        self.assertTrue(any("not known" in e for e in errors))
        self.assertTrue(any("unknown district" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
