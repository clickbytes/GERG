"""Tests of I-0022 (Q-0023): the real HI of M31 in the cells of PHAT bricks 14 and 15 (C-0061 and C-0062)."""
import csv
import importlib.util
import json
import math
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0023_run", os.path.join(ROOT, "analysis", "q0023", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
RES = os.path.join(ROOT, "analysis", "results")
MAPS = os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits")


def table(name):
    with open(os.path.join(RES, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Pieces(unittest.TestCase):
    def test_aperture_mean_and_coverage(self):
        img = np.full((40, 40), np.nan)
        img[10:30, 10:30] = 5.0
        err = np.ones_like(img)
        m0 = np.ones_like(img)
        v, cover, e = R.aperture_stats(img, err, m0, 20.0, 20.0, 4.0)
        self.assertAlmostEqual(v, 5.0)
        self.assertAlmostEqual(cover, 1.0)
        v, cover, _ = R.aperture_stats(img, err, m0, 10.0, 20.0, 4.0)
        self.assertLess(cover, 0.7)

    def test_calibration_recovers_a_planted_sign_and_amplitude(self):
        rng = np.random.default_rng(3)
        x0 = rng.uniform(-12, 12, 4000)
        y0 = rng.uniform(-12, 12, 4000)
        v = -300.0 - 0.9 * R.model_v(x0, y0) + rng.normal(0, 10.0, 4000)
        vs, c, sig, n, _ = R.calibrate(np.stack([x0, y0, v], axis=1))
        self.assertAlmostEqual(vs, -300.0, delta=1.5)
        self.assertAlmostEqual(c, -0.9, delta=0.02)
        self.assertAlmostEqual(sig, 10.0, delta=1.0)

    def test_the_sky_projection_round_trips_the_reference_point(self):
        cards = {"CRVAL1": "10.6", "CRVAL2": "41.2", "CRPIX1": "100.0", "CRPIX2": "200.0", "CDELT1": "-0.001", "CDELT2": "0.001"}
        sky = R.Sky(cards)
        x, y = sky.to_pixel(10.6, 41.2)
        self.assertAlmostEqual(float(x), 99.0)
        self.assertAlmostEqual(float(y), 199.0)

    def test_classification_follows_the_manifest(self):
        man = json.load(open(os.path.join(ROOT, "analysis", "q0023", "manifest.json"), encoding="utf-8"))
        crit = man["criteria"]
        mk = lambda w, ok: {"usable": True, "width_velocity": w, "contains_stars_mean": ok}
        self.assertEqual(R.classify([mk(0.95, True)] * 30, crit)[0], 1)
        self.assertEqual(R.classify([mk(0.8, True)] * 30, crit)[0], 2)
        self.assertEqual(R.classify([mk(0.95, False)] * 30, crit)[0], 3)
        self.assertEqual(R.classify([mk(0.95, True)] * 5, crit)[0], 4)

    def test_the_loglik_of_f_red_peaks_where_the_model_equals_the_measurement(self):
        from gerg.tomography import hi_depth as H
        cell = H.Cell(9.0, 6.7, 77.0)
        p0 = float(cell.p[200, 2])
        ll = H.loglik_fred(cell, p0, 0.06)[0]
        self.assertLess(abs(H.ZG[int(np.argmax(ll))]), 0.02)


class Saved(unittest.TestCase):
    def test_the_saved_tables_state_the_results(self):
        """C-0061: calibration; C-0062: the cells."""
        cal = {r["key"]: float(r["value"]) for r in table("q0023_calibration.csv")}
        self.assertAlmostEqual(cal["v_sys_km_s"], -310.45, places=1)
        self.assertAlmostEqual(cal["signed_amplitude_c"], 0.963, places=3)
        self.assertAlmostEqual(cal["sigma_v_robust_km_s"], 13.77, places=1)
        self.assertEqual(int(cal["calibration_cells"]), 5359)
        rows = table("q0023.csv")
        self.assertEqual(len(rows), 45)
        self.assertTrue(all(r["usable"] == "True" for r in rows))
        w15 = [float(r["width_velocity"]) for r in rows if r["brick"] == "15"]
        w14 = [float(r["width_velocity"]) for r in rows if r["brick"] == "14"]
        self.assertAlmostEqual(float(np.median(w15)), 0.887, delta=0.002)
        self.assertAlmostEqual(float(np.median(w14)), 0.770, delta=0.002)
        self.assertTrue(all(r["contains_stars_mean"] == "True" for r in rows))
        out, stats = R.classify([{**r, "usable": True, "width_velocity": float(r["width_velocity"]), "contains_stars_mean": r["contains_stars_mean"] == "True"} for r in rows],
                                {**json.load(open(os.path.join(ROOT, "analysis", "q0023", "manifest.json"), encoding="utf-8"))["criteria"]})
        self.assertEqual(out, 2)

    @unittest.skipUnless(os.path.exists(MAPS), "needs external/lglbs (data/inputs.tsv)")
    def test_the_run_regenerates_the_tables(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            R.main([])
        self.assertIn("outcome of the prediction: 2", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
