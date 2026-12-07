"""The Findings table of the README (tools/readme-template.md) quotes numbers; each must be in the record it cites."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [("C-0051", "0.80 to 0.95"), ("C-0052", "0.192"), ("C-0052", "0.34 to 0.82"), ("C-0053", "0.36"), ("C-0053", "0.89"), ("C-0050", "36 cells"),
         ("C-0054", "0.639"), ("C-0061", "13.77"), ("C-0062", "0.887"), ("C-0062", "0.770"), ("C-0063", "10.93"), ("C-0064", "6 of the 45"),
         ("C-0067", "-2 km/s"), ("C-0069", "0 of 9"), ("C-0065", "25"), ("C-0058", "byte for byte")]


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


class Findings(unittest.TestCase):
    def test_the_cited_numbers_are_in_the_records(self):
        for claim, token in PAIRS:
            self.assertIn(token, read(f"claims/{claim}.md"), f"{claim}: {token}")

    def test_the_readme_has_the_table_and_every_cited_claim_exists(self):
        readme = read("README.md")
        self.assertIn("## Findings so far", readme)
        section = readme[readme.index("## Findings so far"):readme.index("## State")]
        for c in set(re.findall(r"C-\d{4}", section)):
            self.assertTrue(os.path.exists(os.path.join(ROOT, "claims", f"{c}.md")), c)
        self.assertGreaterEqual(len(set(re.findall(r"C-\d{4}", section))), 14)


if __name__ == "__main__":
    unittest.main()
