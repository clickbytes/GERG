"""Tests of I-0006 (Q-0004): the coverage rule and the saved table."""
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0004_cov", os.path.join(ROOT, "analysis", "q0004", "coverage.py"))
cov = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cov)
M = cov.load()


class Rule(unittest.TestCase):
    def test_elements_across_the_sol_region(self):
        self.assertAlmostEqual(cov.elements_across(M, M["layers"]["HI_WSRT"]), 81.2066 / 30, places=6)
        self.assertLess(cov.elements_across(M, M["layers"]["HI_DRAO"]), M["min_elements_across"])

    def test_a_stellar_layer_with_an_unknown_extent_gives_unknown(self):
        m = {**M, "layers": {**M["layers"], "stars_PHAT": {**M["layers"]["stars_PHAT"], "r_max_kpc": None}}}
        self.assertEqual(cov.classify(m, "ring 10 kpc", "NE")["verdict"], "unknown")

    def test_one_confirmed_layer_is_not_enough(self):
        m = {**M, "min_confirmed_gas_dust_uv_layers": 3}
        self.assertEqual(cov.classify(m, "ring 10 kpc", "SW")["verdict"], "not comparable")


class SavedTable(unittest.TestCase):
    def test_the_saved_table_is_what_the_script_makes(self):
        with open(cov.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(cov.to_csv(cov.rows(M)), f.read())

    def test_which_outcome_of_the_prediction_occurred(self):
        self.assertEqual(cov.outcome(M, cov.rows(M)), 1)


if __name__ == "__main__":
    unittest.main()
