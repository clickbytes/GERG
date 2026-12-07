"""Tests of I-0011 (Q-0012): the grid and the classification on synthetic input, and the saved table."""
import csv
import importlib.util
import json
import math
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0012_grid", os.path.join(ROOT, "analysis", "q0012", "grid.py"))
grid = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(grid)
CRIT = json.load(open(grid.MANIFEST, encoding="utf-8"))["criteria"]


class Grid(unittest.TestCase):
    def test_nine_centres_around_the_median(self):
        c = grid.grid_centres(11.2, 41.9)
        self.assertEqual(len(c), 9)
        self.assertAlmostEqual(c[4][0], 11.2, places=9)
        self.assertAlmostEqual(c[4][1], 41.9, places=9)
        self.assertAlmostEqual(c[5][0] - c[3][0], 0.16 / math.cos(math.radians(41.9)), places=3)

    def test_counts_inside_an_aperture(self):
        rng = np.random.default_rng(0)
        cols = {"ra": np.full(10, 10.0), "dec": np.zeros(10), "f475w_vega": np.array([21, 22.5, 23, 26.9, 27.0, 27.1, 30, 22.0, 24, 25.0])}
        n_all, n_sel = grid.count_in(cols, 10.0, 0.0, 81.2066)
        self.assertEqual((n_all, n_sel), (10, 6))


class Classify(unittest.TestCase):
    def test_the_three_outcomes(self):
        ok = {"15": [0.3, 0.35, 0.4, 0.45], "13": [0.3, 0.4, 0.35, 0.45]}
        self.assertEqual(grid.classify(ok, CRIT), 1)
        local = {"15": [0.3, 0.35, 0.4], "13": [0.6, 0.7, 0.65]}
        self.assertEqual(grid.classify(local, CRIT), 2)
        shifted = {"15": [0.1, 0.12, 0.11], "13": [0.12, 0.13, 0.1]}
        self.assertEqual(grid.classify(shifted, CRIT), 3)


class Saved(unittest.TestCase):
    def test_the_saved_table_has_both_bricks_and_nine_apertures_each(self):
        with open(grid.RESULT, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        for b in ("15", "13"):
            self.assertEqual(len([r for r in rows if r["brick"] == b]), 9)


if __name__ == "__main__":
    unittest.main()
