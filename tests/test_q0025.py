"""Tests of I-0024 (Q-0025): the ADS search file holds the counts the claim states and no token (C-0065)."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "sources", "searches", "2026-12-07-k-ads-citations.md")


class Search(unittest.TestCase):
    def test_the_counts_are_in_the_file_and_the_claim(self):
        s = open(FILE, encoding="utf-8").read()
        claim = open(os.path.join(ROOT, "claims", "C-0065.md"), encoding="utf-8").read()
        for token in ("25 papers", "44 papers", "20 papers"):
            self.assertIn(token, s)
        for token in ("25", "44", "20"):
            self.assertIn(token, claim)

    def test_no_token_is_stored(self):
        for folder in ("sources", "claims", "iterations", "journal", "analysis", "tests"):
            for dirpath, _, files in os.walk(os.path.join(ROOT, folder)):
                for f in files:
                    if f.endswith((".md", ".py", ".json", ".csv")):
                        text = open(os.path.join(dirpath, f), encoding="utf-8", errors="replace").read()
                        self.assertIsNone(re.search(r"(?i)authorization:\s*bearer\s+[A-Za-z0-9]{30,}", text), f)
                        self.assertIsNone(re.search(r"(?i)(ads|api)[_ ]?(token|key)\W{1,4}[A-Za-z0-9]{30,}", text), f)


if __name__ == "__main__":
    unittest.main()
