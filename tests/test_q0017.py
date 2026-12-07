"""Tests of I-0016 (Q-0017): the saved table of brick 14 and the model values."""
import csv
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Saved(unittest.TestCase):
    def rows(self):
        with open(os.path.join(ROOT, "analysis", "results", "q0017.csv"), encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def test_brick_14_has_fewer_than_ten_eligible_cells(self):
        """C-0055."""
        r = self.rows()
        self.assertEqual(len(r), 93)
        el = [x for x in r if float(x["median_reddening"]) >= 0.2]
        self.assertEqual(len(el), 9)
        self.assertAlmostEqual(float(np.mean([float(x["f_red"]) - float(x["f_model"]) for x in el])), 0.014, delta=0.005)

    def test_the_model_sits_below_one_half_in_every_cell(self):
        r = self.rows()
        m = [float(x["f_model"]) for x in r]
        self.assertLess(max(m), 0.45)
        self.assertGreater(min(m), 0.3)


if __name__ == "__main__":
    unittest.main()
