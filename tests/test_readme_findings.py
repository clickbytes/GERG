"""The Findings of the README are the claims named in docs/FINDINGS.txt, each with its record's title (no number is typed in the template)."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


class Findings(unittest.TestCase):
    def ids(self):
        return [x.strip() for x in read("docs/FINDINGS.txt").splitlines() if x.strip() and not x.startswith("#")]

    def test_every_listed_claim_exists_and_is_in_the_readme(self):
        readme = read("README.md")
        section = readme[readme.index("## Findings so far"):readme.index("## State")]
        for c in self.ids():
            self.assertTrue(os.path.exists(os.path.join(ROOT, "claims", c + ".md")), c)
            self.assertIn("[%s](claims/%s.md)" % (c, c), section)
        self.assertGreaterEqual(len(self.ids()), 14)

    def test_the_readme_draws_the_branches_from_the_records(self):
        readme = read("README.md")
        self.assertIn("```mermaid", readme)
        section = readme[readme.index("## The branches"):readme.index("## What the project proposes")]
        ids = [x.strip() for x in read("docs/BRANCHES.txt").splitlines() if x.strip() and not x.startswith("#")]
        self.assertEqual(len(ids), 9)
        for q in ids:
            self.assertIn("[%s](questions/%s.md)" % (q, q), section)

    def test_the_template_has_no_number_typed_in(self):
        text = read("tools/readme-template.md")
        text = re.sub(r"`[^`]*`", "", text)
        text = re.sub(r"\]\([^)]*\)", "]", text)
        text = re.sub(r"CC0( 1\.0)?|<3", "", text)  # the licence name and the heart of the licence note are not numbers from the records
        self.assertIsNone(re.search(r"\S*\d\S*", text))


if __name__ == "__main__":
    unittest.main()
