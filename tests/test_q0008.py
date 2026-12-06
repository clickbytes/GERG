"""Tests of I-0004 (Q-0008): the star model against a brute-force mixture, the saved tables."""
import importlib.util
import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

import numpy as np  # noqa: E402

from andromeda.tomography import stars  # noqa: E402

_spec = importlib.util.spec_from_file_location("q0008_run", os.path.join(ROOT, "analysis", "q0008", "run.py"))
q0008 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q0008)
M = q0008.star_scenes.load_manifest()
_ROWS = []


def rows():
    if not _ROWS:
        _ROWS.extend(q0008.run(M))
    return list(_ROWS)


class StarModel(unittest.TestCase):
    def test_the_vectorised_likelihood_equals_a_loop_over_stars(self):
        rng = np.random.default_rng(5)
        colours = rng.normal(0.2, 0.2, 12)
        z = np.linspace(-1.5, 1.5, 9)
        got = stars.log_likelihood(colours, z, 0.77, 0.4, 0.11)
        for j, zj in enumerate(z):
            f = 0.5 * (1 + math.erf(zj / 0.77 / math.sqrt(2)))
            total = 0.0
            for c in colours:
                g1 = math.exp(-0.5 * ((c - 0.4) / 0.11) ** 2)
                g0 = math.exp(-0.5 * (c / 0.11) ** 2)
                total += math.log(f * g1 + (1 - f) * g0)
            self.assertAlmostEqual(float(got[j]), total, places=6)

    def test_the_generator_reddens_only_stars_behind_the_dust(self):
        rng = np.random.default_rng(6)
        col = q0008.star_scenes.draw_stars(M, 20000, 5.0, rng)  # dust far above every star: all behind
        self.assertAlmostEqual(float(col.mean()), M["reddening_shift_mag"], delta=0.01)
        col = q0008.star_scenes.draw_stars(M, 20000, -5.0, rng)  # dust far below: none behind
        self.assertAlmostEqual(float(col.mean()), 0.0, delta=0.01)

    def test_the_posterior_sums_to_one(self):
        z = np.linspace(-3, 3, 201)
        p = stars.posterior(stars.log_likelihood([0.0, 0.4, 0.4], z, 0.77, 0.4, 0.11), z, 0.77)
        self.assertAlmostEqual(float(p.sum()), 1.0, places=9)


class SavedTables(unittest.TestCase):
    def test_the_saved_table_is_what_the_script_makes(self):
        with open(q0008.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(q0008.to_csv(rows()), f.read())

    def test_which_outcome_of_the_prediction_occurred(self):
        # Recorded, not required: the first outcome occurred; part B's bound of the prediction did not (see I-0004).
        self.assertEqual(q0008.outcome(M, rows()), 1)

    def test_the_derived_table_is_what_the_script_makes(self):
        with open(q0008.DERIVED, encoding="utf-8", newline="") as f:
            self.assertEqual(q0008.to_csv(q0008.derived(M, rows())), f.read())


if __name__ == "__main__":
    unittest.main()
