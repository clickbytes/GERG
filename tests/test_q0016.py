"""Tests of I-0015 (Q-0016): the cell coordinates on known points, the classification, the saved table."""
import csv
import importlib.util
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis", "q0011"))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "depth_disc"))
_spec = importlib.util.spec_from_file_location("q0016_run", os.path.join(ROOT, "analysis", "q0016", "run.py"))
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)
CRIT = json.load(open(run.MANIFEST, encoding="utf-8"))["criteria"]


class Cells(unittest.TestCase):
    def test_the_centre_is_the_origin(self):
        x0, y0, r, th = run.plane_cell(10.6847, 41.2687)
        self.assertAlmostEqual(r, 0.0, places=2)

    def test_a_point_on_the_major_axis_has_no_minor_offset(self):
        import math
        pa = math.radians(37.7)
        d = 0.5
        ra = 10.6847 + d * math.sin(pa) / math.cos(math.radians(41.2687))
        dec = 41.2687 + d * math.cos(pa)
        x0, y0, r, th = run.plane_cell(ra, dec)
        self.assertAlmostEqual(y0, 0.0, delta=0.02)
        self.assertAlmostEqual(abs(x0), 0.5 * 3600 * run.KPC_PER_ARCSEC, delta=0.05)


class Classify(unittest.TestCase):
    def rows(self, widths):
        return [{"brick": f"{i + 1:02d}", "velocity_width": str(w)} for i, w in enumerate(widths)]

    def test_outcomes(self):
        ok = [0.6] * 6 + [0.95] * 17
        ok[12], ok[14] = 0.9, 0.85
        self.assertEqual(run.classify(self.rows(ok), CRIT)[0], 1)
        bad = list(ok)
        bad[12] = 0.6
        self.assertEqual(run.classify(self.rows(bad), CRIT)[0], 2)
        few = [0.95] * 23
        self.assertEqual(run.classify(self.rows(few), CRIT)[0], 3)


class Saved(unittest.TestCase):
    def test_the_leverage_table(self):
        """C-0054."""
        with open(run.RESULT, encoding="utf-8", newline="") as f:
            rows = {r["brick"]: r for r in csv.DictReader(f)}
        self.assertEqual(len(rows), 23)
        w = {b: float(r["velocity_width"]) for b, r in rows.items()}
        self.assertEqual(sorted(b for b, x in w.items() if x < 0.7), ["03", "05", "10", "12", "14", "16"])
        self.assertGreaterEqual(w["13"], 0.89)
        self.assertGreaterEqual(w["15"], 0.8)
        self.assertGreaterEqual(min(w.values()), 0.63)
        self.assertLessEqual(max(float(r["stars_width"]) for r in rows.values()), 0.19)


if __name__ == "__main__":
    unittest.main()
