"""Tests of I-0029 (Q-0030): the operators of gerg.window, the survival measure, gate G1 and the ranking (C-0075, C-0076)."""
import csv
import importlib.util
import os
import sys
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from gerg.window import (Blend, Blur, DistanceError, Extinction, LineOfSight, dot_test,  # noqa: E402
                         rank_correlation, survival_error, survival_width)

_spec = importlib.util.spec_from_file_location("q0030_run", os.path.join(ROOT, "analysis", "q0030", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
RES = os.path.join(ROOT, "analysis", "results")
MAPS = os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits")


def read(name):
    with open(os.path.join(RES, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Operators(unittest.TestCase):
    def test_each_operator_passes_the_dot_product_test(self):
        cases = [(Blur(2.0), (5, 40), (5, 40)), (Blend(0.3, 3), (4, 30), (4, 30)), (Blend(0.5, -2), (4, 30), (4, 30)),
                 (Extinction(np.linspace(0.0, 2.0, 30)), (3, 30), (3, 30)), (LineOfSight(np.linspace(1.0, 2.0, 12)), (7, 12), (7,)),
                 (DistanceError(1.1), (9,), (9,))]
        for op, xs, ys in cases:
            self.assertLess(dot_test(op, xs, ys), 1e-12, op.name)

    def test_blur_with_a_kernel_longer_than_the_signal_keeps_the_shape_and_the_dot_test(self):
        op = Blur(20.0)
        self.assertEqual(op.forward(np.ones((3, 30))).shape, (3, 30))
        self.assertLess(dot_test(op, (3, 30), (3, 30)), 1e-12)

    def test_blur_keeps_the_total_and_blend_adds_the_weight(self):
        x = np.zeros(41)
        x[20] = 1.0
        self.assertAlmostEqual(float(Blur(2.0).forward(x).sum()), 1.0, places=9)
        self.assertAlmostEqual(float(Blend(0.3, 5).forward(x).sum()), 1.3, places=12)
        self.assertEqual(int(np.argmax(Blend(1.0, 5).forward(x)[21:])) + 21 > 20, True)


class Measure(unittest.TestCase):
    def test_width_and_error_of_a_gaussian(self):
        g = np.linspace(-1.2, 1.2, 401)
        lp = -0.5 * (g / 0.1) ** 2
        self.assertAlmostEqual(float(survival_width(lp, g, 0.3)), 0.1 / 0.3, places=6)
        self.assertAlmostEqual(float(survival_error(lp, g, 0.1, 0.3)), 0.1 * np.sqrt(2.0) / 0.3, places=6)
        self.assertAlmostEqual(float(survival_error(lp, g, 0.0, 0.3)), 0.1 / 0.3, places=6)

    def test_rank_correlation(self):
        self.assertAlmostEqual(rank_correlation([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        self.assertAlmostEqual(rank_correlation([1, 2, 3], [3, 2, 1]), -1.0)
        self.assertAlmostEqual(rank_correlation([1, 1, 2], [1, 2, 3]), 3 ** 0.5 / 2, places=9)


class Saved(unittest.TestCase):
    def test_gate_g1_table_states_C_0075(self):
        rows = read("q0030.csv")
        self.assertEqual(len(rows), 45)
        self.assertLessEqual(max(float(r["max_abs_diff"]) for r in rows), R.TOLERANCE)
        self.assertAlmostEqual(max(float(r["max_abs_diff"]) for r in rows), 0.0005, places=4)

    def test_the_ranking_table_states_C_0076(self):
        med = {k: float(v) for k, v in read("q0030_ranking.csv")[-1].items() if k != "brick"}
        self.assertAlmostEqual(med["stars_base"], 0.305, places=3)
        self.assertAlmostEqual(med["stars_D1"], 0.599, places=3)
        self.assertAlmostEqual(med["velocity_base"], 0.915, places=3)
        self.assertAlmostEqual(med["velocity_D2"], 0.982, places=3)
        self.assertGreater(med["stars_D1"] - med["stars_base"], med["velocity_D2"] - med["velocity_base"])
        self.assertGreater(med["both_D1"], med["stars_base"])

    @unittest.skipUnless(os.path.exists(MAPS), "needs the LGLBS maps (data/inputs.tsv)")
    def test_the_run_regenerates_the_gate(self):
        import json
        man = json.load(open(os.path.join(ROOT, "analysis", "q0030", "manifest.json"), encoding="utf-8"))
        rows, worst, n = R.gate_g1(man, os.path.join(ROOT, "external", "lglbs"))
        self.assertEqual(n, 45)
        self.assertLessEqual(worst, R.TOLERANCE)


if __name__ == "__main__":
    unittest.main()
