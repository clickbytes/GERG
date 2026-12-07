"""Tests of I-0027 (Q-0028): the five abstracts are recorded and the claim names them (C-0070)."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIBCODES = ["2025ApJ...982...33L", "2026ApJ..1004...17L", "2025ApJ...978..144Y", "2026ApJ..1000...50R", "2023AAS...24126908Y"]


class Abstracts(unittest.TestCase):
    def test_the_five_abstracts_are_recorded(self):
        search = open(os.path.join(ROOT, "sources", "searches", "2026-12-07-l-ads-abstracts.md"), encoding="utf-8").read()
        claim = open(os.path.join(ROOT, "claims", "C-0070.md"), encoding="utf-8").read()
        for b in BIBCODES:
            self.assertIn(b, search, b)
            self.assertIn(b, claim, b)


if __name__ == "__main__":
    unittest.main()
