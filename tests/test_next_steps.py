"""The tree of docs/NEXT-STEPS.md names only records that exist, and its author gates are marked."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIND = {"T": "tasks", "Q": "questions", "C": "claims", "D": "decisions", "I": "iterations"}


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


class Tree(unittest.TestCase):
    def test_every_record_named_in_the_tree_exists(self):
        text = read("docs/NEXT-STEPS.md")
        for rid in set(re.findall(r"\b(?:T|Q|C|D|I)-\d{4}\b", text)):
            path = os.path.join(ROOT, KIND[rid[0]], rid + ".md")
            self.assertTrue(os.path.exists(path), rid)

    def test_the_tasks_of_the_tree_have_a_status(self):
        for t in ("T-0033", "T-0034", "T-0035", "T-0036", "T-0030", "T-0001"):
            self.assertIn("status: ", read("tasks/%s.md" % t))

    def test_the_author_gates_are_marked(self):
        text = read("docs/NEXT-STEPS.md")
        self.assertIn("AUTHOR: C1", text)
        self.assertIn("AUTHOR: C2", text)


if __name__ == "__main__":
    unittest.main()
