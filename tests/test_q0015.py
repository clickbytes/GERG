"""Tests of I-0014 (Q-0015): the geometry, the generator against analytic limits, the solver on known input, calibration on a small set,
the negative controls and the saved tables."""
import csv
import importlib.util
import math
import os
import sys
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "depth_disc"))
import scene  # noqa: E402
from gerg.tomography import hi_depth as hd  # noqa: E402

_spec = importlib.util.spec_from_file_location("q0015_run", os.path.join(ROOT, "analysis", "q0015", "run.py"))
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)
RES = os.path.join(ROOT, "analysis", "results")


def read(name):
    with open(os.path.join(RES, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Generator(unittest.TestCase):
    def test_no_velocity_on_the_minor_axis(self):
        self.assertAlmostEqual(scene.gas_centroid_velocity(0.0, 8.0, 77.0, 0.0, 1.0), 0.0, places=6)

    def test_thin_layer_velocity_matches_the_closed_form(self):
        x0, y0, z = 8.0, 3.0, 0.2
        i = math.radians(77.0)
        r = math.hypot(x0, y0 + z * math.tan(i))
        want = scene.rotation_true(r) * x0 / r * math.sin(i)
        got = scene.gas_centroid_velocity(x0, y0, 77.0, z, 1.0, h_g=0.02, gas_scale=1e6)
        self.assertAlmostEqual(got, want, delta=1.5)

    def test_half_of_the_stars_are_behind_the_midplane_on_the_major_axis(self):
        rng = np.random.default_rng(1)
        k = scene.draw_stars(rng, 8.0, 0.0, 77.0, 0.77, 20000, 0.0)
        self.assertAlmostEqual(k / 20000, 0.5, delta=0.015)


class Solver(unittest.TestCase):
    def test_the_posterior_with_no_data_is_the_prior(self):
        cell = hd.Cell(7.0, 7.0)
        _, sd, _, _ = hd.posterior(cell, [0.0], [0], 0, sigma_v=1e9)
        self.assertAlmostEqual(sd[0] / 0.3, 1.0, delta=0.01)

    def test_stars_locate_the_truth(self):
        cell = hd.Cell(7.0, 7.0)
        k = int(round(700 * cell.p[:, 2][np.argmin(abs(hd.ZG - 0.25))]))
        mean, sd, _, _ = hd.posterior(cell, [0.0], [k], 700, variant="stars")
        self.assertAlmostEqual(mean[0], 0.25, delta=0.1)
        self.assertLess(sd[0], 0.1)

    def test_velocity_has_no_leverage_on_the_minor_axis(self):
        cell = hd.Cell(0.0, 8.0)
        _, sd, _, _ = hd.posterior(cell, [0.0], [0], 0, variant="velocity")
        self.assertAlmostEqual(sd[0] / 0.3, 1.0, delta=0.01)

    def test_calibration_on_a_small_set(self):
        rng = np.random.default_rng(11)
        out = run.run_cell(rng, 8.0, 45.0, 400)
        for v in ("velocity", "stars", "both"):
            self.assertGreater(out[v]["cov"], 0.82)
            self.assertLess(out[v]["cov"], 0.97)

    def test_decoupled_dust_breaks_the_stars_not_the_velocity(self):
        """N1 on one cell: the dust 0.15 kpc off the gas."""
        rng = np.random.default_rng(12)
        out = run.run_cell(rng, 8.0, 45.0, 400, dust_offset_sd=0.15)
        self.assertLess(out["stars"]["cov"], 0.6)
        self.assertGreater(out["velocity"]["cov"], 0.8)


class Saved(unittest.TestCase):
    def test_the_map_has_all_cells_and_calibrated_coverage(self):
        """C-0051."""
        rows = read("q0015.csv")
        self.assertEqual(len(rows), 42)
        for v in ("velocity", "stars", "both"):
            cov = [float(r[f"{v}_cov"]) for r in rows]
            self.assertGreaterEqual(min(cov), 0.80)
            self.assertLessEqual(max(cov), 0.97)
            self.assertAlmostEqual(float(np.mean(cov)), 0.9, delta=0.02)

    def test_widths_of_the_three_variants(self):
        """C-0052."""
        rows = read("q0015.csv")
        v = np.array([float(r["velocity_sd"]) for r in rows])
        s = np.array([float(r["stars_sd"]) for r in rows])
        b = np.array([float(r["both_sd"]) for r in rows])
        self.assertEqual(int((v < 0.7).sum()), 21)
        self.assertEqual(int((v < 0.5).sum()), 8)
        self.assertLessEqual(float(s.max()), 0.192)
        self.assertGreaterEqual(float(s.min()), 0.107)
        self.assertLessEqual(float((1 - b / s).max()), 0.052)
        for r in rows:
            if int(r["theta_deg"]) == 90:
                self.assertGreater(float(r["velocity_sd"]), 0.99)

    def test_negative_controls(self):
        """C-0053."""
        n1 = read("q0015_n1.csv")
        self.assertAlmostEqual(float(np.mean([float(r["both_cov"]) for r in n1])), 0.367, delta=0.01)
        self.assertGreater(float(np.mean([float(r["velocity_cov"]) for r in n1])), 0.85)
        n2 = read("q0015_n2.csv")
        self.assertAlmostEqual(float(n2[0]["width_over_prior"]), 1.0, delta=0.02)


if __name__ == "__main__":
    unittest.main()
