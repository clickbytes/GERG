"""Tests of I-0017 (Q-0018): the ring generator and the ring solver on known input, and the saved tables."""
import csv
import os
import sys
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "depth_disc"))
import ring  # noqa: E402
from gerg.tomography import hi_depth as hd  # noqa: E402

RES = os.path.join(ROOT, "analysis", "results")


def read(name):
    with open(os.path.join(RES, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Ring(unittest.TestCase):
    TH = [0, 15, 30, 45, 60, 75, 90]

    def test_the_coherent_pattern_has_the_same_rms_as_the_independent_one(self):
        rng = np.random.default_rng(0)
        a, b = [], []
        for _ in range(4000):
            for cond, store in (("A", a), ("B", b)):
                r = ring.draw_ring(rng, 8.0, [45], cond)
                store.append(r["cells"][0]["v"] - 0.0)
        # the velocity includes the rotation; compare the spreads of the difference between conditions only through the pattern
        self.assertAlmostEqual(np.std(a), np.std(b), delta=0.15 * np.std(a))

    def test_the_stars_posterior_does_not_depend_on_the_ring(self):
        rng = np.random.default_rng(1)
        rings = [ring.draw_ring(rng, 8.0, self.TH, "A") for _ in range(40)]
        v = np.array([[r["cells"][c]["v"] for r in rings] for c in range(7)])
        k = np.array([[r["cells"][c]["k"] for r in rings] for c in range(7)])
        got = hd.ring_posterior(8.0, self.TH, v, k, 700, variant="stars")
        cell = hd.Cell(8.0 * np.cos(np.radians(45)), 8.0 * np.sin(np.radians(45)))
        want = hd.posterior(cell, v[3], k[3], 700, variant="stars")
        np.testing.assert_allclose(got[3][1], want[1])

    def test_no_data_returns_the_prior_in_every_cell(self):
        v = np.zeros((7, 1))
        k = np.zeros((7, 1), dtype=int)
        out = hd.ring_posterior(8.0, self.TH, v, k, 0, sigma_v=1e9, variant="both")
        for mean, sd, q05, q95 in out:
            self.assertAlmostEqual(sd[0] / 0.3, 1.0, delta=0.02)


class Saved(unittest.TestCase):
    def test_conditions_a_and_b(self):
        """C-0056."""
        a, b = read("q0018_a.csv"), read("q0018_b.csv")
        self.assertEqual((len(a), len(b)), (42, 42))
        base = read("q0015.csv")
        for rows in (a, b):
            for v in ("velocity", "stars", "both"):
                cov = [float(r[f"{v}_cov"]) for r in rows]
                self.assertGreaterEqual(min(cov), 0.82)
                self.assertLessEqual(max(cov), 0.97)
        ma = np.mean([float(r["velocity_cov"]) for r in a])
        mb = np.mean([float(r["velocity_cov"]) for r in b])
        self.assertAlmostEqual(ma, 0.897, delta=0.005)
        self.assertAlmostEqual(mb, 0.915, delta=0.005)
        lev = [i for i, r in enumerate(base) if float(r["velocity_sd"]) < 0.7]
        ratio = [float(a[i]["velocity_sd"]) / float(base[i]["velocity_sd"]) for i in lev]
        self.assertLess(max(ratio), 1.05)
        self.assertAlmostEqual(float(np.median(ratio)), 0.94, delta=0.01)


if __name__ == "__main__":
    unittest.main()
