"""Tests of I-0025 (Q-0026): the line profiles of the LGLBS cube in the footprint cells (C-0066, C-0067)."""
import csv
import importlib.util
import json
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0026_run", os.path.join(ROOT, "analysis", "q0026", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
RES = os.path.join(ROOT, "analysis", "results")


def spectrum(peaks, sigma=0.5, seed=1):
    rng = np.random.default_rng(seed)
    s = rng.normal(0, sigma, R.NCH)
    for v, a, w in peaks:
        s = s + a * np.exp(-0.5 * ((R.VEL - v) / w) ** 2)
    return s


class Pieces(unittest.TestCase):
    def test_peak_and_noise(self):
        s = spectrum([(-95.0, 60.0, 12.0)])
        self.assertAlmostEqual(R.peak_velocity(s), -95.0, delta=3.0)
        self.assertAlmostEqual(R.noise(s), 0.5, delta=0.35)  # about 12 channels above +10 km/s

    def test_a_second_component_is_found_when_separated_and_missed_when_blended(self):
        sig = 0.5
        self.assertTrue(R.second_component(spectrum([(-95.0, 60.0, 10.0), (-2.0, 18.0, 8.0)]), sig))
        self.assertFalse(R.second_component(spectrum([(-95.0, 60.0, 10.0), (-80.0, 30.0, 10.0)]), sig))
        self.assertFalse(R.second_component(spectrum([(-95.0, 60.0, 10.0)]), sig))
        v, ratio = R.second_component_at(spectrum([(-95.0, 60.0, 10.0), (-2.0, 18.0, 8.0)]), sig)
        self.assertAlmostEqual(v, -2.0, delta=4.5)
        self.assertAlmostEqual(ratio, 0.3, delta=0.08)

    def test_the_classification_follows_the_manifest(self):
        crit = json.load(open(R.MANIFEST, encoding="utf-8"))["criteria"]
        mk = lambda g, sec, sh: {"group": g, "second": sec, "shift": sh}
        a = [mk("patch", True, 5.0)] * 5 + [mk("other", False, 5.0)] * 40
        self.assertEqual(R.classify(a, crit)[0], 1)
        b = [mk("patch", False, 5.0)] * 5 + [mk("other", False, 5.0)] * 40
        self.assertEqual(R.classify(b, crit)[0], 2)
        c = [mk("patch", True, 5.0)] * 5 + [mk("other", True, 5.0)] * 20 + [mk("other", False, 5.0)] * 20
        self.assertEqual(R.classify(c, crit)[0], 3)


class Saved(unittest.TestCase):
    def test_the_saved_tables_state_the_results(self):
        """C-0066 (the first-run table) and C-0067 (the velocities of the second components, post hoc)."""
        with open(os.path.join(RES, "q0026.csv"), encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 45)
        patch = [r for r in rows if r["group"] == "patch"]
        others = [r for r in rows if r["group"] == "other"]
        self.assertEqual((len(patch), len(others)), (5, 40))
        self.assertEqual(sum(r["second"] == "True" for r in patch), 5)
        self.assertEqual(sum(r["second"] == "True" for r in others), 13)
        self.assertAlmostEqual(float(np.median([float(r["shift"]) for r in patch])), 9.9, delta=0.2)
        self.assertAlmostEqual(float(np.median([float(r["shift"]) for r in others])), 4.9, delta=0.2)
        with open(os.path.join(RES, "q0026_components.csv"), encoding="utf-8") as f:
            comp = [r for r in csv.DictReader(f) if r["second_velocity"]]
        self.assertEqual(len(comp), 18)
        self.assertEqual(sum(r["second_velocity"] == "-2" for r in comp), 9)
        self.assertEqual(sum(r["brick"] == "14" and -150 <= float(r["second_velocity"]) <= -135 for r in comp), 9)

    @unittest.skipUnless(os.path.exists(R.CUBE), "needs the cube (data/inputs.tsv)")
    def test_the_run_regenerates_the_outcome(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            R.main([])
        self.assertIn("outcome of the prediction: 3", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
