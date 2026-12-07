"""Tests of I-0030 (Q-0029): branch A on a synthetic galaxy (C-0077)."""
import csv
import importlib.util
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0031_run", os.path.join(ROOT, "analysis", "q0031", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)


def table():
    with open(os.path.join(ROOT, "analysis", "results", "q0031.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cell(inc, beam, ext):
    for r in table():
        if int(r["inclination_deg"]) == inc and float(r["beam_fwhm_kpc"]) == beam and r["extinction"] == str(ext):
            return float(r["mean"])
    raise KeyError((inc, beam, ext))


class Observer(unittest.TestCase):
    def test_an_undistorted_observation_gives_the_truth(self):
        g = R.galaxy(0)
        t = R.similarity(R.region_vectors(g))
        self.assertEqual(len(t), 63)
        o = R.similarity(R.region_vectors(R.observe(g, 77, 0.0, False)))
        self.assertTrue(np.allclose(t, o))

    def test_the_beam_keeps_the_mean_of_a_constant_map(self):
        flat = {k: np.ones((R.N, R.N)) * 3.0 for k in R.FEATURES}
        out = R.observe(flat, 77, 3.0, False)
        self.assertTrue(np.allclose(out["gas"], 3.0))

    def test_extinction_dims_and_grows_with_inclination(self):
        g = R.galaxy(1)
        a = R.observe(g, 0, 0.0, True)["age"]
        b = R.observe(g, 77, 0.0, True)["age"]
        self.assertTrue(np.all(a < g["age"]) and np.all(b < a))


class Sweep(unittest.TestCase):
    def test_the_table_has_the_whole_sweep(self):
        self.assertEqual(len(table()), 24)
        self.assertTrue(all(int(r["draws"]) == 200 for r in table()))

    def test_the_numbers_of_C_0077(self):
        self.assertAlmostEqual(cell(0, 0.0, False), 1.0, places=3)
        self.assertAlmostEqual(cell(77, 0.0, False), 1.0, places=3)
        self.assertAlmostEqual(cell(77, 3.0, False), 0.638, places=3)
        self.assertAlmostEqual(cell(60, 3.0, False), 0.916, places=3)
        self.assertAlmostEqual(cell(0, 0.0, True), 0.725, places=3)
        self.assertAlmostEqual(cell(77, 0.0, True), 0.676, places=3)
        self.assertAlmostEqual(cell(77, 3.0, True), 0.526, places=3)

    def test_the_breaking_levels(self):
        b = R.breaking(table() and [{"inclination_deg": int(r["inclination_deg"]), "beam_fwhm_kpc": float(r["beam_fwhm_kpc"]), "extinction": r["extinction"] == "True", "mean": r["mean"]} for r in table()])
        self.assertEqual(b[(3.0, False)], 77)
        self.assertIsNone(b[(1.0, False)])
        self.assertEqual(b[(0.0, True)], 0)

    def test_the_run_is_reproduced_for_a_few_draws(self):
        rows = R.run(3)
        self.assertEqual(len(rows), 24)
        self.assertAlmostEqual(float(rows[0]["mean"]), 1.0, places=3)


if __name__ == "__main__":
    unittest.main()
