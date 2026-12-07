"""Tests of T-0032: the habitable-zone search is recorded and the claim C-0072 names what it found."""
import csv
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class HabitableZone(unittest.TestCase):
    def test_the_habitable_zone_of_M31_is_in_the_search(self):
        with open(os.path.join(ROOT, "analysis", "results", "t0032.csv"), encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 60)
        self.assertTrue(any(r["bibcode"] == "2014MNRAS.440.2588S" for r in rows))
        self.assertFalse([r for r in rows if str(r["bibcode"]).startswith("ERROR")])

    def test_no_token_is_written(self):
        text = open(os.path.join(ROOT, "sources", "searches", "2026-12-07-n-ads-habitable-zone.md"), encoding="utf-8").read()
        self.assertNotIn("Bearer", text)

    def test_the_claim_names_the_work(self):
        text = open(os.path.join(ROOT, "claims", "C-0072.md"), encoding="utf-8").read()
        self.assertIn("2014MNRAS.440.2588S", text)
        self.assertIn("partly covered", text)


if __name__ == "__main__":
    unittest.main()
