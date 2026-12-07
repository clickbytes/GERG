"""Tests of I-0013 (Q-0014): the geometric model, the mixture on synthetic cells with known f_red, the classification, the saved table."""
import csv
import importlib.util
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "analysis", "q0014", name.split("_")[-1] + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


fred = load("q0014_fred")
run = load("q0014_run")


class Model(unittest.TestCase):
    def test_half_on_the_major_axis(self):
        for x in (0.0, 1500.0, 2500.0, -2500.0):
            self.assertAlmostEqual(fred.f_red_model(x, 0.0), 0.5, places=3)

    def test_near_side_above_far_side_and_symmetric(self):
        for x in (0.0, 2500.0):
            near, far = fred.f_red_model(x, 700.0), fred.f_red_model(x, -700.0)
            self.assertGreater(near, 0.5)
            self.assertAlmostEqual(near + far, 1.0, places=3)

    def test_the_published_range(self):
        """C-0049: f_red runs from 0.2 to 0.8; the model does at 1 kpc from the major axis."""
        self.assertAlmostEqual(fred.f_red_model(0.0, 1000.0), 0.785, delta=0.02)
        self.assertAlmostEqual(fred.f_red_model(0.0, -1000.0), 0.215, delta=0.02)

    def test_a_thin_disc_gives_half_everywhere(self):
        self.assertAlmostEqual(fred.f_red_model(0.0, 1000.0, h_z=0.01), 0.5, delta=0.05)


class Mixture(unittest.TestCase):
    def test_recovers_the_reddened_fraction(self):
        rng = np.random.default_rng(3)
        for ftrue in (0.2, 0.5, 0.8):
            n = 1500
            red = rng.random(n) < ftrue
            d = np.exp(rng.normal(np.log(0.4), 0.4, n))
            c = rng.normal(0, 0.04, n) + np.where(red, d, 0)
            self.assertAlmostEqual(fred.fit_cell(c, 0.04)[0], ftrue, delta=0.06)

    def test_nelder_mead_finds_a_minimum(self):
        p, v = fred.nelder_mead(lambda x: (x[0] - 1) ** 2 + (x[1] + 2) ** 2, [0.0, 0.0], [1.0, 1.0])
        self.assertAlmostEqual(p[0], 1.0, places=2)
        self.assertAlmostEqual(p[1], -2.0, places=2)


def rows(f, m, red, n):
    return [{"f_red": str(a), "f_model": str(b), "median_reddening": str(red)} for a, b in zip(f[:n], m[:n])]


class Classify(unittest.TestCase):
    crit = {"min_eligible_cells": 10, "per_cell_band": 0.15, "share_in_band_min": 0.7, "mean_difference_band": 0.1, "correlation_min": 0.3}

    def test_the_three_outcomes(self):
        m = np.linspace(0.3, 0.7, 20)
        self.assertEqual(run.classify(rows(m + 0.02, m, 0.3, 20), self.crit, 0.2)[0], 1)
        self.assertEqual(run.classify(rows(m - 0.25, m, 0.3, 20), self.crit, 0.2)[0], 2)
        self.assertEqual(run.classify(rows(m, m, 0.1, 20), self.crit, 0.2)[0], 3)


class Saved(unittest.TestCase):
    def test_the_saved_table_has_cells_of_brick_15(self):
        with open(run.RESULT, encoding="utf-8", newline="") as f:
            r = list(csv.DictReader(f))
        self.assertTrue(len(r) > 10)
        self.assertTrue(all(x["brick"] == "15" for x in r))


if __name__ == "__main__":
    unittest.main()
