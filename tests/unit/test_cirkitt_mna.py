"""Tests for cirKITT's circuit solver (cirkitt_mna.py) against results worked out by hand.
Text only, no hardware."""

import math
import time
import unittest

from services.pi_services import cirkitt_mna as m
from services.pi_services import cirkitt_wire as cw


class DcTests(unittest.TestCase):
    def test_divider(self) -> None:
        c = m.Circuit()
        c.vsource("V1", "a", "0", 12.0)
        c.resistor("R1", "a", "b", 1000)
        c.resistor("R2", "b", "gnd", 2000)
        s = c.dc()
        self.assertAlmostEqual(s.v("b"), 8.0, places=6)
        self.assertAlmostEqual(s.delivered("V1"), 0.004, places=9)
        self.assertAlmostEqual(s.currents["R1"], 0.004, places=9)
        self.assertEqual(s.v("0"), 0.0)

    def test_current_source(self) -> None:
        c = m.Circuit()
        c.isource("I1", "0", "a", 0.002)            # 2 mA out of the source into a
        c.resistor("R1", "a", "0", 1000)
        self.assertAlmostEqual(c.dc().v("a"), 2.0, places=6)

    def test_wire_drop_matches_the_wire_checks(self) -> None:
        """5 A through 1 m of 22 AWG each way: the solver and cirkitt_wire agree on the drop."""
        r = cw.ohm_per_m(22) * 1.0
        c = m.Circuit()
        c.vsource("V1", "s", "0", 15.0)
        c.resistor("out", "s", "t", r)
        c.resistor("load", "t", "u", (15.0 - 5 * 2 * r) / 5)
        c.resistor("back", "u", "0", r)
        s = c.dc()
        self.assertAlmostEqual(s.currents["load"], 5.0, places=6)
        self.assertAlmostEqual(s.v("s") - s.v("t"), 5 * r, places=6)

    def test_led_on_a_mega_pin(self) -> None:
        """5 V, 220 ohm, a red LED rated 2.0 V at 20 mA: 13-15 mA, as the load check says."""
        c = m.Circuit()
        c.vsource("pin", "p", "0", 5.0)
        c.resistor("R", "p", "a", 220)
        c.led("D", "a", "0", vf=2.0, if_a=0.020)
        s = c.dc()
        self.assertTrue(0.013 < s.currents["D"] < 0.0145, s.currents["D"])
        self.assertAlmostEqual(s.currents["D"], s.currents["R"], places=6)
        self.assertTrue(1.9 < s.v("a") < 2.0)

    def test_diode_blocks_backwards(self) -> None:
        c = m.Circuit()
        c.vsource("V1", "a", "0", -5.0)
        c.resistor("R", "a", "b", 1000)
        c.diode("D", "b", "0")
        self.assertLess(abs(c.dc().currents["D"]), 1e-9)

    def test_switch(self) -> None:
        for closed, volts in ((True, 0.0), (False, 5.0)):
            c = m.Circuit()
            c.vsource("V1", "a", "0", 5.0)
            c.resistor("R", "a", "b", 1000)
            c.switch("S", "b", "0", closed)
            self.assertAlmostEqual(c.dc().v("b"), volts, places=2)

    def test_floating_and_refused(self) -> None:
        c = m.Circuit()
        c.vsource("V1", "a", "0", 5.0)
        c.resistor("R1", "a", "b", 100)
        c.resistor("R2", "c", "d", 100)                # not connected to anything: 0 V, no failure
        self.assertEqual(c.dc().v("c"), 0.0)
        c = m.Circuit()
        c.vsource("V1", "a", "0", 5.0)
        c.vsource("V2", "a", "0", 6.0)
        with self.assertRaises(m.SolverError):
            c.dc()
        c = m.Circuit()
        c.resistor("R1", "a", "0", 1)
        with self.assertRaises(m.SolverError):
            c.resistor("R1", "b", "0", 1)
        with self.assertRaises(m.SolverError):
            c.resistor("R2", "a", "a", 1)
        with self.assertRaises(m.SolverError):
            c.resistor("R3", "a", "0", 0)

    def test_inductor_is_a_short_at_dc(self) -> None:
        c = m.Circuit()
        c.vsource("V1", "a", "0", 12.0)
        c.resistor("R", "a", "b", 10)
        c.inductor("L", "b", "0", 0.01)
        self.assertAlmostEqual(c.dc().currents["L"], 1.2, places=6)


class TransientTests(unittest.TestCase):
    def test_rc_charge(self) -> None:
        for method in ("trap", "be"):
            c = m.Circuit()
            c.vsource("V1", "a", "0", 5.0)
            c.resistor("R", "a", "b", 1000)
            c.capacitor("C", "b", "0", 1e-6)
            tr = c.transient(1e-3, 1e-6, method=method, start="zero", probes=["b"])
            self.assertAlmostEqual(tr.voltages["b"][-1], 5 * (1 - math.exp(-1)), delta=0.01, msg=method)

    def test_rl_rise(self) -> None:
        c = m.Circuit()
        c.vsource("V1", "a", "0", 12.0)
        c.resistor("R", "a", "b", 10)
        c.inductor("L", "b", "0", 0.01)
        tr = c.transient(1e-3, 1e-6, start="zero", probes=["L"])
        self.assertAlmostEqual(tr.currents["L"][-1], 1.2 * (1 - math.exp(-1)), delta=0.002)

    def test_capacitor_starts_from_v0(self) -> None:
        c = m.Circuit()
        c.resistor("R", "b", "0", 1000)
        c.capacitor("C", "b", "0", 1e-6, v0=5.0)
        tr = c.transient(1e-3, 1e-6, start="zero", probes=["b"])
        self.assertAlmostEqual(tr.voltages["b"][-1], 5 * math.exp(-1), delta=0.01)

    def test_square_wave_and_switch_timing(self) -> None:
        """A +/-15 V source switching every 58 us (a DCC '1' half-bit) into a load."""
        c = m.Circuit()
        c.vsource("V", "a", "0", lambda t: 15.0 if (t // 58e-6) % 2 == 0 else -15.0)
        c.resistor("R", "a", "0", 100)
        tr = c.transient(232e-6, 1e-6, probes=["a"])
        self.assertEqual(tr.voltages["a"][10], 15.0)
        self.assertEqual(tr.voltages["a"][70], -15.0)
        self.assertEqual(len(tr.t), 233)

    def test_led_in_transient(self) -> None:
        c = m.Circuit()
        c.vsource("pin", "p", "0", lambda t: 5.0 if t > 50e-6 else 0.0)
        c.resistor("R", "p", "a", 470)
        c.led("D", "a", "0", vf=2.0, if_a=0.020)
        tr = c.transient(100e-6, 1e-6, probes=["D"])
        self.assertLess(abs(tr.currents["D"][10]), 1e-6)
        self.assertTrue(0.005 < tr.currents["D"][-1] < 0.0068)

    def test_speed_of_a_100_node_ladder(self) -> None:
        c = m.Circuit()
        c.vsource("V", "n0", "0", lambda t: 15.0 if (t // 58e-6) % 2 == 0 else -15.0)
        for i in range(100):
            c.resistor(f"R{i}", f"n{i}", f"n{i + 1}", 0.01)
            c.capacitor(f"C{i}", f"n{i + 1}", "0", 1e-9)
        c.resistor("RL", "n100", "0", 10)
        start = time.perf_counter()
        tr = c.transient(200e-6, 2e-6, probes=["n100"])
        self.assertLess(time.perf_counter() - start, 10.0)      # ~0.2 s on the Pi 5; generous for CI
        self.assertEqual(len(tr.voltages["n100"]), 101)

    def test_bad_arguments(self) -> None:
        c = m.Circuit()
        c.resistor("R", "a", "0", 1)
        with self.assertRaises(m.SolverError):
            c.transient(1e-3, 0)
        with self.assertRaises(m.SolverError):
            c.transient(1e-3, 1e-6, method="euler")

    def test_bad_start_raises_value_error(self) -> None:
        c = m.Circuit()
        c.resistor("R", "a", "0", 1)
        for start in ("rest", "DC", "", None):
            with self.assertRaises(ValueError, msg=repr(start)):
                c.transient(1e-3, 1e-6, start=start)

    def test_every_start_keeps_t0(self) -> None:
        for start in ("dc", "zero"):
            for method in ("trap", "be"):
                c = m.Circuit()
                c.vsource("V1", "a", "0", 5.0)
                c.resistor("R", "a", "b", 1000)
                c.capacitor("C", "b", "0", 1e-6, v0=2.0)
                c.inductor("L", "b", "0", 1.0, i0=1e-3)
                tr = c.transient(10e-6, 1e-6, method=method, start=start)
                msg = f"{start} {method}"
                self.assertEqual(len(tr.t), 11, msg)
                self.assertEqual(tr.t[0], 0.0, msg)
                self.assertAlmostEqual(tr.voltages["a"][0], 5.0, places=9, msg=msg)
                if start == "zero":
                    self.assertAlmostEqual(tr.voltages["b"][0], 2.0, delta=1e-4, msg=msg)
                    self.assertAlmostEqual(tr.currents["L"][0], 1e-3, delta=1e-6, msg=msg)

    def test_zero_start_capacitor_between_two_nodes(self) -> None:
        """Review probe: 5 V, 1 Mohm, a series 1 F capacitor, 1 Mohm to ground, dt 1 us."""
        for method in ("trap", "be"):
            c = m.Circuit()
            c.vsource("V1", "a", "0", 5.0)
            c.resistor("R1", "a", "b", 1e6)
            c.capacitor("C", "b", "c", 1.0)
            c.resistor("R2", "c", "0", 1e6)
            tr = c.transient(10e-6, 1e-6, method=method, start="zero")
            self.assertEqual(tr.t[0], 0.0, method)
            self.assertAlmostEqual(tr.voltages["a"][0], 5.0, places=9, msg=method)
            self.assertAlmostEqual(tr.voltages["b"][0], 2.5, delta=1e-5, msg=method)  # GMIN on 1 Mohm
            self.assertAlmostEqual(tr.voltages["c"][0], 2.5, delta=1e-5, msg=method)  # GMIN on 1 Mohm
            self.assertAlmostEqual(tr.currents["C"][0], 2.5e-6, delta=1e-11, msg=method)
            self.assertAlmostEqual(tr.voltages["b"][-1] - tr.voltages["c"][-1], 0.0, delta=1e-9, msg=method)

    def test_zero_start_parallel_capacitors_across_a_source(self) -> None:
        c = m.Circuit()
        c.vsource("V1", "a", "0", 5.0)
        c.capacitor("C1", "a", "0", 1e-6)
        c.capacitor("C2", "a", "0", 1e-6)
        c.resistor("R", "a", "0", 100)
        tr = c.transient(10e-6, 1e-6, start="zero")
        self.assertAlmostEqual(tr.voltages["a"][0], 5.0, places=9)

    def test_zero_start_capacitive_divider_shares_charge(self) -> None:
        """5 V, 1 uF, a node, 1 nF to ground: the node starts at 5 x 1000 / 1001 V."""
        for method in ("trap", "be"):
            c = m.Circuit()
            c.vsource("V1", "a", "0", 5.0)
            c.capacitor("C1", "a", "b", 1e-6)
            c.capacitor("C2", "b", "0", 1e-9)
            tr = c.transient(10e-6, 1e-6, method=method, start="zero")
            self.assertAlmostEqual(tr.voltages["b"][0], 5.0 * 1000 / 1001, delta=1e-6, msg=method)

    def test_zero_start_parallel_capacitors_share_charge(self) -> None:
        """1 uF at 5 V beside 1 nF at 0 V: the node starts at 5 x 1000 / 1001 V."""
        c = m.Circuit()
        c.capacitor("C1", "a", "0", 1e-6, v0=5.0)
        c.capacitor("C2", "a", "0", 1e-9, v0=0.0)
        c.resistor("R", "a", "0", 1e6)
        tr = c.transient(10e-6, 1e-6, start="zero")
        self.assertAlmostEqual(tr.voltages["a"][0], 5.0 * 1000 / 1001, delta=1e-5)

    def test_zero_start_series_inductors_divide(self) -> None:
        """5 V, 10 mH, a node, 1 mH, 100 ohm, i0 = 0: the node starts at 5 / 11 V."""
        for method in ("trap", "be"):
            c = m.Circuit()
            c.vsource("V1", "a", "0", 5.0)
            c.inductor("L1", "a", "b", 10e-3)
            c.inductor("L2", "b", "c", 1e-3)
            c.resistor("R", "c", "0", 100)
            tr = c.transient(10e-6, 1e-6, method=method, start="zero")
            self.assertAlmostEqual(tr.voltages["b"][0], 5.0 / 11, delta=1e-6, msg=method)
            self.assertAlmostEqual(tr.voltages["c"][0], 0.0, delta=1e-6, msg=method)
            self.assertAlmostEqual(tr.currents["L1"][0], 0.0, delta=1e-9, msg=method)

    def test_zero_start_large_inductors_divide(self) -> None:
        """12 V, 100 ohm, 0.5 H, a node, 0.5 H at dt 1 us and 0.1 us: the node starts at 6 V."""
        for dt in (1e-6, 1e-7):
            c = m.Circuit()
            c.vsource("V1", "a", "0", 12.0)
            c.resistor("R", "a", "b", 100)
            c.inductor("L1", "b", "c", 0.5)
            c.inductor("L2", "c", "0", 0.5)
            tr = c.transient(10 * dt, dt, start="zero")
            self.assertAlmostEqual(tr.voltages["b"][0], 12.0, delta=1e-6, msg=dt)
            self.assertAlmostEqual(tr.voltages["c"][0], 6.0, delta=1e-4, msg=dt)   # scaled GMIN: 1.5e-6 V at 1 us

    def test_dc_start_large_capacitor_on_high_impedance(self) -> None:
        """Review round 5, R1: 1 uA into n2, open switch n2 to ground, 10 F (and 1 kF) from n2 to n3,
        1 Gohm n3 to n0, 1 kohm n0 to ground. n2 sits at 1e-6 / (1e-9 + 1e-12) = 999.000999 V, and
        every step solves (no SolverError from the pivot test)."""
        for cap in (10.0, 1e3):
            for method in ("trap", "be"):
                c = m.Circuit()
                c.resistor("R1", "n3", "n0", 1e9)
                c.resistor("R2", "0", "n0", 1e3)
                c.capacitor("C", "n2", "n3", cap)
                c.isource("I", "0", "n2", 1e-6)
                c.switch("S", "n2", "0", False)
                tr = c.transient(2e-6, 1e-6, method=method, start="dc")
                msg = f"{cap} {method}"
                self.assertAlmostEqual(tr.voltages["n2"][0], 999.000999, delta=1e-5, msg=msg)
                if cap == 10.0 and method == "trap":     # the reviewed case; the others solve, with the
                    self.assertAlmostEqual(tr.voltages["n2"][-1], 999.000999, delta=1e-3, msg=msg)
                    # roundoff of a 1e7 S or larger companion beside 1e-9 S in the steps (as at f101291)

    def test_zero_start_floating_sections_sit_at_zero_common_mode(self) -> None:
        """Review round 5, R2: a floating 9 V battery alone, with 1 kohm across it, and a floating
        closed switch, each beside a grounded circuit, start at +/-4.5 V (or 0 V) and stay there."""
        cases = {
            "alone": lambda c: None,
            "1k": lambda c: c.resistor("Rf", "p", "q", 1e3),
        }
        for label, extra in cases.items():
            c = m.Circuit()
            c.vsource("V", "a", "0", 5.0)
            c.resistor("R", "a", "0", 1e3)
            c.vsource("B", "p", "q", 9.0)
            extra(c)
            tr = c.transient(10e-6, 1e-6, start="zero")
            for i in (0, 1, -1):
                self.assertAlmostEqual(tr.voltages["p"][i], 4.5, delta=1e-6, msg=f"{label} {i}")
                self.assertAlmostEqual(tr.voltages["q"][i], -4.5, delta=1e-6, msg=f"{label} {i}")
            if label == "1k":
                self.assertAlmostEqual(tr.currents["Rf"][0], 9e-3, delta=1e-9)
        c = m.Circuit()
        c.vsource("V", "a", "0", 5.0)
        c.resistor("R", "a", "0", 1e3)
        c.switch("S", "p", "q", True)
        tr = c.transient(10e-6, 1e-6, start="zero")
        for i in (0, 1, -1):
            self.assertAlmostEqual(tr.voltages["p"][i], 0.0, delta=1e-9, msg=f"switch {i}")
            self.assertAlmostEqual(tr.voltages["q"][i], 0.0, delta=1e-9, msg=f"switch {i}")

    def test_zero_start_floating_sections_with_inductors(self) -> None:
        """Review round 6, S1: floating sections with inductors, beside a grounded circuit, keep their
        0 V common mode at t = 0 (GMIN is scaled only on inductor-only nodes)."""
        def grounded(c: m.Circuit) -> None:
            c.vsource("V", "a", "0", 5.0)
            c.resistor("R", "a", "0", 1e3)
        # A floating 9 V battery with 1 mH across it: +/-4.5 V.
        c = m.Circuit()
        grounded(c)
        c.vsource("B", "p", "q", 9.0)
        c.inductor("L", "p", "q", 1e-3)
        tr = c.transient(10e-6, 1e-6, start="zero")
        self.assertAlmostEqual(tr.voltages["p"][0], 4.5, delta=1e-6)
        self.assertAlmostEqual(tr.voltages["q"][0], -4.5, delta=1e-6)
        # A floating 1 H and 10 ohm loop with i0 = 0.1 A: p - q = -1 V, so -0.5 V and +0.5 V.
        c = m.Circuit()
        grounded(c)
        c.inductor("L", "p", "q", 1.0, i0=0.1)
        c.resistor("Rl", "p", "q", 10)
        tr = c.transient(10e-6, 1e-6, start="zero")
        self.assertAlmostEqual(tr.voltages["p"][0], -0.5, delta=1e-6)
        self.assertAlmostEqual(tr.voltages["q"][0], 0.5, delta=1e-6)
        self.assertAlmostEqual(tr.currents["L"][0], 0.1, delta=1e-9)
        # A floating 9 V battery, 100 ohm and 1 mH in series: no current at t = 0, so p = m and the
        # common mode p + m + q = 0 gives 3 V and -6 V.
        c = m.Circuit()
        grounded(c)
        c.vsource("B", "p", "q", 9.0)
        c.resistor("Rs", "p", "m", 100)
        c.inductor("L", "m", "q", 1e-3)
        tr = c.transient(10e-6, 1e-6, start="zero")
        self.assertAlmostEqual(tr.voltages["p"][0], 3.0, delta=1e-5)   # v(eps): 2.7e-6 V
        self.assertAlmostEqual(tr.voltages["m"][0], 3.0, delta=1e-5)   # v(eps): 2.7e-6 V
        self.assertAlmostEqual(tr.voltages["q"][0], -6.0, delta=1e-5)   # v(eps): 2.7e-6 V

    def test_zero_start_trap_first_step(self) -> None:
        """RC from rest with trap: v(dt) and v(RC) follow 5 (1 - exp(-t / RC))."""
        c = m.Circuit()
        c.vsource("V1", "a", "0", 5.0)
        c.resistor("R", "a", "b", 1000)
        c.capacitor("C", "b", "0", 1e-6)
        tr = c.transient(1e-3, 1e-6, method="trap", start="zero", probes=["b"])
        self.assertAlmostEqual(tr.voltages["b"][1], 5 * (1 - math.exp(-1e-3)), delta=5e-6)
        self.assertAlmostEqual(tr.voltages["b"][-1], 5 * (1 - math.exp(-1)), delta=1e-3)


class LuTests(unittest.TestCase):
    def test_lu_with_pivoting(self) -> None:
        A = [[0.0, 2.0, 1.0], [1.0, 1.0, 0.0], [2.0, 0.0, 3.0]]
        x = m.lu_solve(m.lu_factor(A), [5.0, 3.0, 8.0])
        for row, b in zip(A, [5.0, 3.0, 8.0]):
            self.assertAlmostEqual(sum(a * v for a, v in zip(row, x)), b, places=9)
        with self.assertRaises(ZeroDivisionError):
            m.lu_factor([[1.0, 2.0], [2.0, 4.0]])


if __name__ == "__main__":
    unittest.main()
