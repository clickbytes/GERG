"""Tests of T-0034 and T-0035: the public disc data are recorded with their terms, and the pilot file matches its checksum."""
import hashlib
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "external", "dsharp", "HD163296_continuum.fits")
SHA = "af494a44106ff27dcf75b1cb2c37f06858d1d94a0627338612fde9daae673fc5"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


class Discs(unittest.TestCase):
    def test_the_pilot_file_is_in_the_inputs_with_its_checksum(self):
        inputs = read("data/inputs.tsv")
        self.assertIn("external/dsharp/HD163296_continuum.fits", inputs)
        self.assertIn(SHA, inputs)

    @unittest.skipUnless(os.path.exists(FILE), "needs external/dsharp (data/inputs.tsv)")
    def test_the_pilot_file_matches_its_checksum(self):
        h = hashlib.sha256()
        with open(FILE, "rb") as f:
            for block in iter(lambda: f.read(1 << 20), b""):
                h.update(block)
        self.assertEqual(h.hexdigest(), SHA)
        self.assertEqual(os.path.getsize(FILE), 36008640)

    def test_the_terms_are_recorded_in_the_source_records(self):
        self.assertIn("states no licence", read("sources/S-0032.md"))
        self.assertIn("exoALMA I", read("sources/S-0033.md"))

    def test_the_benchmark_list_names_its_cases(self):
        text = read("tasks/T-0035.md")
        for bib in ("2014Natur.505...69K", "2023ApJ...956L..13M", "2018ApJ...853..122R"):
            self.assertIn(bib, text)


if __name__ == "__main__":
    unittest.main()
