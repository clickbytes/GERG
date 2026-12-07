"""Tests of I-0026 (Q-0027): the decomposition of the aperture spectra of the footprint cells (C-0068, C-0069)."""
import csv
import importlib.util
import json
import math
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0027_run", os.path.join(ROOT, "analysis", "q0027", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
RES = os.path.join(ROOT, "analysis", "results")


def planted(peaks, sigma=0.4, seed=2):
    rng = np.random.default_rng(seed)
    s = rng.normal(0, sigma, R.VEL.size)
    for a, c, w in peaks:
        s = s + a * np.exp(-0.5 * ((R.VEL - c) / w) ** 2)
    return s


class Pieces(unittest.TestCase):
    def test_one_gaussian_is_recovered(self):
        s = planted([(50.0, -95.0, 14.0)])
        p, c2 = R.fit(s, 0.4, 1)
        a, c, w = R.unpack(p, 1)[0]
        self.assertAlmostEqual(c, -95.0, delta=1.5)
        self.assertAlmostEqual(w, 14.0, delta=2.0)
        self.assertAlmostEqual(a, 50.0, delta=3.0)

    def test_two_gaussians_are_recovered_and_chosen_by_the_bic(self):
        s = planted([(50.0, -95.0, 12.0), (20.0, -140.0, 10.0)])
        pa, v1 = R.fit(s, 0.4, 1)
        pb, v2 = R.fit(s, 0.4, 2)
        self.assertLess(R.bic(v2, 6), R.bic(v1, 3) - 10.0)
        centres = sorted(c for _, c, _ in R.unpack(pb, 2))
        self.assertAlmostEqual(centres[0], -140.0, delta=3.0)
        self.assertAlmostEqual(centres[1], -95.0, delta=3.0)

    def test_the_classification_follows_the_manifest(self):
        crit = json.load(open(R.MANIFEST, encoding="utf-8"))["criteria"]
        mk = lambda g, ok: {"usable": True, "group": g, "consistent": ok}
        self.assertEqual(R.classify([mk("patch", True)] * 5 + [mk("other", True)] * 40, crit)[0], 1)
        self.assertEqual(R.classify([mk("patch", False)] * 5 + [mk("other", False)] * 40, crit)[0], 2)
        self.assertEqual(R.classify([mk("patch", True)] * 5 + [mk("other", False)] * 40, crit)[0], 3)


class Saved(unittest.TestCase):
    def read(self, name):
        with open(os.path.join(RES, name), encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def test_the_manifest_rule_table_states_C_0068(self):
        rows = self.read("q0027.csv")
        self.assertEqual(len(rows), 45)
        self.assertEqual(sum(r["components"] == "2" for r in rows), 45)
        self.assertEqual(sum(r["consistent"] == "True" for r in rows), 43)
        patch = [r for r in rows if r["group"] == "patch"]
        self.assertEqual(sum(r["consistent"] == "True" for r in patch), 3)
        b14 = [r for r in rows if r["brick"] == "14"]
        self.assertTrue(all(r["consistent"] == "True" for r in b14))
        self.assertAlmostEqual(float(np.median([float(r["width_velocity"]) for r in b14])), 0.657, delta=0.002)

    def test_the_strongest_component_rule_states_C_0069(self):
        rows = self.read("q0027_strongest.csv")
        self.assertEqual(sum(r["consistent"] == "True" for r in rows), 34)
        b14 = [r for r in rows if r["brick"] == "14"]
        self.assertEqual(sum(r["consistent"] == "True" for r in b14), 0)
        self.assertAlmostEqual(float(np.median([abs(float(r["v_disc"]) - float(r["v_model"])) for r in b14])), 42.0, delta=1.0)

    @unittest.skipUnless(os.path.exists(R.R26.CUBE), "needs the cube (data/inputs.tsv)")
    def test_the_run_regenerates_the_outcome(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            R.main([])
        self.assertIn("outcome of the prediction: 1", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
