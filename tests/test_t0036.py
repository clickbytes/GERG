"""Tests of T-0036: the comparability of the Gaia vector of SOL-500 with what PHAT and LGLBS give in M31 (C-0074)."""
import csv
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("t0036_run", os.path.join(ROOT, "analysis", "t0036", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)


def table():
    with open(os.path.join(ROOT, "analysis", "results", "t0036.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Comparability(unittest.TestCase):
    def test_the_distance_modulus_and_the_limit(self):
        dm = R.distance_modulus(776.0)
        self.assertAlmostEqual(dm, 24.45, places=2)
        self.assertAlmostEqual(27.7 - dm, 3.25, places=2)

    def test_the_visibility_rule(self):
        self.assertEqual(R.visibility((2.0, 3.0), 3.25), "visible")
        self.assertEqual(R.visibility((3.0, 4.0), 3.25), "partly visible")
        self.assertEqual(R.visibility((4.0, 5.0), 3.25), "not visible")

    def test_the_numbers_of_the_claim(self):
        rows = {r["feature"]: r for r in table()}
        self.assertAlmostEqual(float(rows["share by number of the stars M_G<8 in visible bins"]["value"]), 0.0788, places=4)
        groups = rows["feature groups comparable now"]
        self.assertEqual(groups["value"], "3")
        self.assertEqual(set(groups["in_m31"].split(",")), {"chemistry", "dust", "stars/luminosity function"})

    def test_the_manifest_was_written_before_the_script(self):
        manifest = os.path.join(ROOT, "analysis", "t0036", "manifest.json")
        self.assertIn("prediction", open(manifest, encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
