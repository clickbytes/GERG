"""Tests of I-0023 (Q-0024): a tilted-ring model of the calibration ring of M31 (C-0063, C-0064)."""
import csv
import importlib.util
import json
import math
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0024_run", os.path.join(ROOT, "analysis", "q0024", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
RES = os.path.join(ROOT, "analysis", "results")
MAPS = os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits")


def table(name):
    with open(os.path.join(RES, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Pieces(unittest.TestCase):
    def test_fit_ring_recovers_a_planted_geometry(self):
        rng = np.random.default_rng(5)
        th = rng.uniform(0, 2 * math.pi, 600)
        rad = 10.0 * rng.uniform(0.95, 1.05, 600)
        # a ring of radius ~10 kpc in the plane, seen at PA 40 and inclination 70
        pa, inc = math.radians(40.0), math.radians(70.0)
        xp, yp = rad * np.cos(th), rad * np.sin(th) * math.cos(inc)
        dx = xp * math.sin(pa) + yp * math.cos(pa)
        dy = xp * math.cos(pa) - yp * math.sin(pa)
        v = R.V_SYS + 240.0 * R.ring_cos(dx, dy, 40.0, 70.0) * math.sin(inc) + rng.normal(0, 5.0, 600)
        p, i, vv = R.fit_ring(dx, dy, v)
        self.assertAlmostEqual(p, 40.0, delta=2.0)
        self.assertAlmostEqual(i, 70.0, delta=3.0)
        self.assertAlmostEqual(vv, 240.0, delta=8.0)

    def test_the_offset_conversion_inverts_the_plane_position(self):
        ra, dec = 11.1059, 41.8603
        x0, y0 = R.Q.plane_xy(ra, dec)
        dx, dy = R.sky_offsets_kpc(x0, y0)
        self.assertAlmostEqual(float(dx), (ra - R.Q.CENTRE[0]) * math.cos(math.radians(R.Q.CENTRE[1])) * 3600.0 * R.Q.KPC_PER_ARCSEC, places=6)
        self.assertAlmostEqual(float(dy), (dec - R.Q.CENTRE[1]) * 3600.0 * R.Q.KPC_PER_ARCSEC, places=6)

    def test_classification_follows_the_manifest(self):
        crit = json.load(open(R.MANIFEST, encoding="utf-8"))["criteria"]
        mk = lambda ok: {"usable": True, "contains_stars_mean": ok}
        self.assertEqual(R.classify([mk(True)] * 30, crit, 0.7), 1)
        self.assertEqual(R.classify([mk(True)] * 30, crit, 0.9), 2)
        self.assertEqual(R.classify([mk(True)] * 25 + [mk(False)] * 5, crit, 0.7), 3)
        self.assertEqual(R.classify([mk(True)] * 5, crit, 0.7), 4)


class Saved(unittest.TestCase):
    def test_the_saved_tables_state_the_results(self):
        """C-0063 (the rings and the error) and C-0064 (the cells)."""
        rings = table("q0024_rings.csv")
        summ = {r["ring_kpc"]: r["cells"] for r in rings if r["position_angle"] == "" and r["inclination"] == ""}
        self.assertAlmostEqual(float(summ["sigma_v_tilted_km_s"]), 10.93, places=1)
        self.assertAlmostEqual(float(summ["ratio_to_13.77"]), 0.794, places=2)
        self.assertAlmostEqual(float(summ["share_consistent"]), 0.867, places=2)
        self.assertAlmostEqual(float(summ["median_width_velocity_brick15"]), 0.957, places=2)
        self.assertAlmostEqual(float(summ["median_width_velocity_brick14"]), 0.624, places=2)
        ring_rows = [r for r in rings if r["position_angle"] != ""]
        self.assertEqual(len(ring_rows), 6)
        self.assertTrue(all(76 <= float(r["inclination"]) <= 82 for r in ring_rows))
        cells = table("q0024.csv")
        bad = [r for r in cells if r["contains_stars_mean"] == "False"]
        self.assertEqual(len(cells), 45)
        self.assertEqual(len(bad), 6)
        self.assertEqual(sum(1 for r in bad if r["brick"] == "15" and r["ring"] == "10-11"), 5)

    @unittest.skipUnless(os.path.exists(MAPS), "needs external/lglbs (data/inputs.tsv)")
    def test_the_run_regenerates_the_outcome(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            R.main([])
        self.assertIn("outcome of the prediction: 3", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
