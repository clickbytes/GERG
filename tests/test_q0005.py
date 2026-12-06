"""Tests of I-0007 (Q-0005): the sphere, the binning and the dispersion on tables of known content; the saved vector
against the kept rows when they are present (external/ is not committed)."""
import hashlib
import importlib.util
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0005_vec", os.path.join(ROOT, "analysis", "q0005", "vector.py"))
vec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vec)
M = vec.load()


def table(n, rng, plx=8.0):
    """A tiny table of stars at the same parallax with random directions and a radial velocity each."""
    ra, dec = rng.uniform(0, 360, n), np.degrees(np.arcsin(rng.uniform(-1, 1, n)))
    l, b = rng.uniform(0, 360, n), np.degrees(np.arcsin(rng.uniform(-1, 1, n)))
    return {"source_id": np.arange(n, dtype=float), "l": l, "b": b, "parallax": np.full(n, plx), "pmra": np.zeros(n), "pmdec": np.zeros(n),
            "radial_velocity": rng.normal(0, 10, n), "phot_g_mean_mag": np.full(n, 12.0), "ag_gspphot": np.full(n, 0.1),
            "mh_gspphot": np.full(n, -0.1), "ra": ra, "dec": dec}


class Geometry(unittest.TestCase):
    def test_sphere_radius_is_500_light_years(self):
        self.assertAlmostEqual(M["reference_sphere"]["radius_pc"], 500 / 3.26156, delta=0.001)

    def test_membership_is_recomputed_from_distance(self):
        d = table(50, np.random.default_rng(1), plx=1000.0 / 100.0)
        self.assertTrue(vec.inside(M, d, (0.0, 0.0, 0.0)).all())
        d["parallax"] = np.full(50, 1000.0 / 200.0)
        self.assertFalse(vec.inside(M, d, (0.0, 0.0, 0.0)).any())

    def test_query_text_carries_the_cuts(self):
        q = vec.adql(M, (0.0, 0.0, 0.0))
        self.assertIn("parallax_over_error>10", q)
        self.assertIn("<8.0", q)


class Features(unittest.TestCase):
    def test_density_and_binning_on_a_known_table(self):
        d = table(1000, np.random.default_rng(2), plx=10.0)
        f = {x[1]: x for x in vec.features(M, d, (0.0, 0.0, 0.0))}
        vol = 4.0 / 3.0 * np.pi * M["reference_sphere"]["radius_pc"] ** 3
        self.assertAlmostEqual(f["density M_G<8 (stars per pc3)"][2], 1000 / vol, places=9)
        # G = 12 at 100 pc gives M_G = 7: every star falls in the bin 7 to 8.
        self.assertAlmostEqual(f["luminosity function, M_G 7 to 8 (stars per pc3)"][2], 1000 / vol, places=9)
        self.assertEqual(f["luminosity function, M_G 3 to 4 (stars per pc3)"][2], 0.0)

    def test_dispersion_recovers_the_input_for_isotropic_velocities(self):
        d = table(20000, np.random.default_rng(3), plx=10.0)
        f = {x[1]: x for x in vec.features(M, d, (0.0, 0.0, 0.0))}
        # radial velocities of sigma 10 km/s in random directions with no proper motion: each component sees sqrt(1/3) of it
        for c in "UVW":
            self.assertAlmostEqual(f[f"velocity dispersion {c} (km/s)"][2], 10.0 * np.sqrt(1 / 3), delta=0.4)

    def test_unknown_layers_have_no_value(self):
        d = table(300, np.random.default_rng(4), plx=10.0)
        f = {x[0]: x for x in vec.features(M, d, (0.0, 0.0, 0.0))}
        for layer in ("history", "gas", "fields", "structure"):
            self.assertEqual(f[layer][5], "unknown")
            self.assertTrue(np.isnan(f[layer][2]))

    def test_the_rotation_matrix_is_orthonormal(self):
        self.assertTrue(np.allclose(vec.A_G @ vec.A_G.T, np.eye(3), atol=1e-9))


KEPT = all(os.path.exists(os.path.join(vec.EXT, f"q0005_{n}.csv")) for n in ("reference", "holdout"))


@unittest.skipUnless(KEPT, "the Gaia rows are not on this machine (external/ is not committed); fetch them with analysis/q0005/vector.py --fetch")
class SavedVector(unittest.TestCase):
    def test_kept_rows_have_the_recorded_checksum(self):
        with open(vec.INPUTS, encoding="utf-8") as f:
            rec = {l.split(chr(9))[0]: l.split(chr(9))[4] for l in f.read().split(chr(10)) if l and not l.startswith("#")}
        for n in ("reference", "holdout"):
            self.assertEqual(vec.sha256(os.path.join(vec.EXT, f"q0005_{n}.csv")), rec[f"external/q0005_{n}.csv"])

    def test_the_saved_vector_is_what_the_script_makes(self):
        with open(vec.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(vec.to_csv(vec.table(M, vec.load_data(M))), f.read())

    def test_which_outcome_of_the_prediction_occurred(self):
        with open(vec.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(vec.outcome(M, vec.table_rows(f.read())), 1)


class SavedVectorWithoutRows(unittest.TestCase):
    def test_outcome_from_the_committed_table(self):
        with open(vec.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(vec.outcome(M, vec.table_rows(f.read())), 1)


if __name__ == "__main__":
    unittest.main()
