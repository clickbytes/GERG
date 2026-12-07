"""Tests of I-0018 (Q-0019): every number of docs/SUMMARY.md that rests on a claim is in that claim's record, and the summary is two pages long."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (claim, text that must be in both the summary and the claim record)
PAIRS = [
    ("C-0044", "0.465"), ("C-0046", "0.285"), ("C-0046", "0.399"), ("C-0050", "36 cells"),
    ("C-0051", "0.80 to 0.95"), ("C-0052", "0.34 to 0.82"), ("C-0052", "0.192"), ("C-0053", "0.36"), ("C-0053", "0.89"),
    ("C-0054", "0.64"), ("C-0055", "9 of 93"), ("C-0056", "0.94"), ("C-0056", "0.915"),
]


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


class Summary(unittest.TestCase):
    def test_the_numbers_are_in_the_records(self):
        s = read("docs/SUMMARY.md")
        for claim, token in PAIRS:
            rec = read(f"claims/{claim}.md")
            self.assertIn(token, s, token)
            self.assertIn(token, rec, f"{claim}: {token}")
            self.assertIn(claim, s, claim)

    def test_every_claim_cited_exists(self):
        for c in set(re.findall(r"C-\d{4}", read("docs/SUMMARY.md"))):
            self.assertTrue(os.path.exists(os.path.join(ROOT, "claims", f"{c}.md")), c)

    def test_it_is_about_two_pages(self):
        n = len(read("docs/SUMMARY.md").split())
        self.assertLess(n, 1250)
        self.assertGreater(n, 600)


if __name__ == "__main__":
    unittest.main()
