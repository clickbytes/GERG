"""Tests of I-0019 (Q-0020): the CI step that compares the synthetic tables with git is in the workflow."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Workflow(unittest.TestCase):
    def test_the_ci_regenerates_the_tables_and_fails_on_a_difference(self):
        """C-0058."""
        with open(os.path.join(ROOT, ".github", "workflows", "ci.yml"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn("python analysis/q0015/run.py --write", s)
        self.assertIn("python analysis/q0018/run.py --write", s)
        self.assertIn("git diff --exit-code -- analysis/results", s)
        self.assertLess(s.index("git diff --exit-code"), s.index("python build.py --test"))


if __name__ == "__main__":
    unittest.main()
