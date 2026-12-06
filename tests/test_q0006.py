"""Tests of I-0005 (Q-0006): the epoch ratios, the bound, the invariance of the image."""
import importlib.util
import math
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0006_ratios", os.path.join(ROOT, "analysis", "q0006", "ratios.py"))
ratios = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ratios)
M = ratios.load()


class Bound(unittest.TestCase):
    def test_the_bound_holds_for_random_functions(self):
        rng = np.random.default_rng(11)
        for _ in range(200):
            tau = 10 ** rng.uniform(4, 9)
            # ln Q has a derivative bounded by 1/tau: a sum of sines with amplitudes summing to the bound
            k = rng.integers(1, 5)
            w = rng.uniform(0.2, 2.0, k) / tau
            a = rng.uniform(0, 1, k)
            a = a / a.sum() / tau / w.max()  # |d/dt| = sum a_i w_i |cos| <= sum a_i w_i <= 1/tau
            t = rng.uniform(0, 3 * tau)
            dt = rng.uniform(0, 3 * tau)

            def lnq(x):
                return float((a * np.sin(w * x)).sum())
            rel = abs(math.exp(lnq(t + dt) - lnq(t)) - 1.0)
            self.assertLessEqual(rel, ratios.bound(dt, tau) + 1e-12)

    def test_the_spread_matches_the_computation_of_c0004(self):
        # C-0004: 127 119 years for 20 kpc at 77 degrees; the manifest radius is the same distance in light-years
        self.assertAlmostEqual(ratios.spread_years(20000 * 3.261563777, 77.0), 127119, delta=2)
        self.assertAlmostEqual(ratios.spread_years(500, 77.0), 974.4, delta=0.1)


class Invariance(unittest.TestCase):
    def test_the_image_is_the_same_for_every_depth(self):
        # The operator of I-0001 without a screen, applied to the same emissivity placed in different depth
        # cells: the image is identical. The proof (proofs/C-0024.md) is the evidence; this checks the code against it.
        import sys
        sys.path.insert(0, os.path.join(ROOT, "src"))
        from andromeda.observer.los import LineOfSight
        h = LineOfSight(np.arange(-60, 61, 2.0), 10.0, 8)
        rng = np.random.default_rng(12)
        e = rng.uniform(0.5, 2.0, 2)
        images = []
        for cell in range(8):
            x = np.zeros((2, 8))
            x[:, cell] = e
            images.append(h.forward(x))
        for img in images[1:]:
            self.assertTrue(np.array_equal(images[0], img))


class SavedTables(unittest.TestCase):
    def test_the_saved_table_is_what_the_script_makes(self):
        with open(ratios.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(ratios.to_csv(ratios.rows(M)), f.read())

    def test_which_outcome_of_the_prediction_occurred(self):
        self.assertEqual(ratios.outcome(M, ratios.rows(M)), 1)


if __name__ == "__main__":
    unittest.main()
