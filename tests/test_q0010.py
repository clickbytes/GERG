"""Tests of I-0009 (Q-0010): the numbers typed in the claims are the numbers of the tables."""
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("q0010_check", os.path.join(ROOT, "analysis", "q0010", "check.py"))
chk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chk)


class Check(unittest.TestCase):
    def test_every_typed_number_is_the_computed_one(self):
        bad = [r for r in chk.rows() if r["status"] != "same"]
        self.assertEqual(bad, [])

    def test_the_saved_table_is_what_the_script_makes(self):
        import csv
        import io
        with open(os.path.join(chk.RES, "q0010.csv"), encoding="utf-8", newline="") as f:
            saved = f.read()
        buf = io.StringIO(newline="")
        w = csv.DictWriter(buf, fieldnames=["claim", "typed", "computed", "status"], lineterminator=chr(10))
        w.writeheader()
        w.writerows(chk.rows())
        self.assertEqual(buf.getvalue(), saved)


if __name__ == "__main__":
    unittest.main()
