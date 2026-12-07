"""Tests of I-0028 (Q-0029): the two passes of the literature landscape are recorded (C-0071)."""
import csv
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rows(name):
    with open(os.path.join(ROOT, "analysis", "results", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Landscape(unittest.TestCase):
    def test_the_two_passes_are_recorded(self):
        m1 = json.load(open(os.path.join(ROOT, "analysis", "q0028", "manifest.json"), encoding="utf-8"))
        m2 = json.load(open(os.path.join(ROOT, "analysis", "q0028", "manifest2.json"), encoding="utf-8"))
        self.assertEqual(sum(len(v) for v in m1["queries"].values()), 14)
        self.assertEqual(sum(len(v) for v in m2["queries"].values()), 13)
        self.assertEqual(len(rows("q0028.csv")), 39)
        self.assertEqual(len(rows("q0028-2.csv")), 115)
        self.assertFalse([r for r in rows("q0028.csv") + rows("q0028-2.csv") if str(r["bibcode"]).startswith("ERROR")])

    def test_the_search_files_hold_no_token(self):
        for n in ("2026-12-07-m-ads-landscape.md", "2026-12-07-m-ads-landscape-2.md"):
            text = open(os.path.join(ROOT, "sources", "searches", n), encoding="utf-8").read()
            self.assertNotIn("Bearer", text)

    def test_the_claim_names_the_branches(self):
        text = open(os.path.join(ROOT, "claims", "C-0071.md"), encoding="utf-8").read()
        for w in ("cosmic shear", "Earth as an exoplanet", "None found", "SYMBA"):
            self.assertIn(w, text)


if __name__ == "__main__":
    unittest.main()
