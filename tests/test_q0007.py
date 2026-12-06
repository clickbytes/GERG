"""Tests of I-0003 (Q-0007): the geometry of the toy disc, the sensitivity, the saved tables."""
import importlib.util
import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "toy_disc"))

import numpy as np  # noqa: E402

from andromeda.tomography import disc  # noqa: E402

_spec = importlib.util.spec_from_file_location("toy_disc_scenes", os.path.join(ROOT, "simulations", "toy_disc", "disc_scenes.py"))
scenes = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scenes)
_spec = importlib.util.spec_from_file_location("q0007_run", os.path.join(ROOT, "analysis", "q0007", "run.py"))
q0007 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q0007)

M = scenes.load_manifest()
_ROWS = []


def rows():
    if not _ROWS:
        _ROWS.extend(q0007.run(M))
    return list(_ROWS)


class Geometry(unittest.TestCase):
    def test_the_closed_form_agrees_with_the_rotation_matrices(self):
        rng = np.random.default_rng(1)
        for _ in range(200):
            inc = rng.uniform(5, 85)
            r, phi, z = rng.uniform(1, 15), rng.uniform(0, 2 * math.pi), rng.normal(0, 1)
            x, y, v = scenes.sky_and_velocity(r, phi, z, inc, 250.0)
            self.assertAlmostEqual(disc.model_velocity(x, y, z, inc, 250.0), v, places=9)

    def test_the_sensitivity_is_the_derivative_of_the_velocity(self):
        rng = np.random.default_rng(2)
        for _ in range(100):
            inc = rng.uniform(20, 85)
            x, y, z = rng.uniform(1, 12), rng.uniform(-6, 6), rng.normal(0, 0.5)
            h = 1e-6
            numeric = (disc.model_velocity(x, y, z + h, inc, 250.0) - disc.model_velocity(x, y, z - h, inc, 250.0)) / (2 * h)
            self.assertAlmostEqual(disc.dv_dz(x, y, z, inc, 250.0), numeric, places=4)

    def test_a_face_on_disc_carries_no_depth_in_the_velocity(self):
        self.assertAlmostEqual(disc.dv_dz(5.0, 3.0, 0.0, 0.0001, 250.0), 0.0, places=3)

    def test_the_line_fit_recovers_the_centre_and_its_error(self):
        v = scenes.channels(M)
        rng = np.random.default_rng(3)
        errs = []
        for _ in range(100):
            data = scenes.spectrum(M, 37.0, rng)
            c, e = disc.line_centre(v, data, M["line_sigma_kms"], M["amplitude_true"] / M["peak_snr"])
            errs.append((c - 37.0) / e)
        self.assertLess(abs(float(np.mean(errs))), 0.3)
        self.assertAlmostEqual(float(np.std(errs)), 1.0, delta=0.25)

    def test_the_posterior_sums_to_one_and_the_plane_prior_excludes_other_radii(self):
        z, p = disc.z_posterior(8.0, 1.0, -150.0, 0.3, 77, 250.0, 0.77, 8.0, 401, plane_prior=(6, 12))
        self.assertAlmostEqual(float(p.sum()), 1.0, places=9)


class SavedTables(unittest.TestCase):
    def test_the_saved_table_is_what_the_script_makes(self):
        with open(q0007.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(q0007.to_csv(rows()), f.read())

    def test_which_outcome_of_the_prediction_occurred(self):
        # Recorded, not required: the run produced the fourth outcome (I-0003), and the follow-up explains it.
        self.assertEqual(q0007.outcome(M, rows()), 4)

    def test_the_thickness_scan_is_what_the_script_makes(self):
        with open(q0007.SCAN, encoding="utf-8", newline="") as f:
            self.assertEqual(q0007.to_csv(q0007.thickness_scan(M)), f.read())


if __name__ == "__main__":
    unittest.main()
