"""Tests of T-0033: the full-text reading of Spitoni et al. 2014 is recorded (C-0073)."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


class Spitoni(unittest.TestCase):
    def test_the_full_text_reading_is_recorded(self):
        src = read("sources/S-0031.md")
        self.assertIn("reading_level: fulltext", src)
        self.assertIn("checksum: sha256:", src)
        self.assertIn("bibkey: SpitoniGHZ2014", src)
        self.assertIn("SpitoniGHZ2014", read("references.bib"))

    def test_the_claim_states_the_numbers_and_what_does_not_enter(self):
        claim = read("claims/C-0073.md")
        for word in ("16 kpc", "38 percent", "inclination, extinction, resolution or blending"):
            self.assertIn(word, claim)

    def test_the_task_is_done(self):
        self.assertIn("status: done", read("tasks/T-0033.md"))


if __name__ == "__main__":
    unittest.main()
