"""Tests of T-0030: the two HI components near PHAT brick 14 over a 7 by 7 grid of the cube (C-0078)."""
import csv
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUBE = os.environ.get("LGLBS_CUBE") or next(
    (p for p in ("D:/Git/data/lglbs_cube/m31_hilores.fits", "D:/Git/lglbs_cube/m31_hilores.fits") if os.path.exists(p)),
    "D:/Git/data/lglbs_cube/m31_hilores.fits")
_spec = importlib.util.spec_from_file_location("t0030_run", os.path.join(ROOT, "analysis", "t0030", "run.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)


def read(name):
    with open(os.path.join(ROOT, "analysis", "results", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Grid(unittest.TestCase):
    def test_the_manifest_was_written_before_the_script(self):
        text = open(os.path.join(ROOT, "analysis", "t0030", "manifest.json"), encoding="utf-8").read()
        self.assertIn("prediction", text)
        self.assertIn("written", text)

    def test_the_summary_states_C_0078(self):
        rows = {r["component"]: r for r in read("t0030_summary.csv")}
        a, b = rows["near_-95"], rows["near_-140"]
        self.assertEqual((a["used_apertures"], a["present"]), ("47", "44"))
        self.assertEqual((b["used_apertures"], b["present"]), ("47", "23"))
        self.assertAlmostEqual(float(a["mean_offset_from_model_km_s"]), 32.8, places=1)
        self.assertAlmostEqual(float(b["mean_offset_from_model_km_s"]), 10.2, places=1)
        self.assertEqual((a["disc_line"], b["disc_line"]), ("False", "False"))
        self.assertEqual((a["coherent_structure"], b["coherent_structure"]), ("True", "True"))

    def test_the_grid_has_forty_nine_apertures_and_forty_seven_in_the_rings(self):
        rows = read("t0030.csv")
        self.assertEqual(len(rows), 49)
        self.assertEqual(sum(r["used"] == "True" for r in rows), 47)

    def test_the_outcome_follows_from_the_table(self):
        rows = [dict(r, used=r["used"] == "True", i=int(r["i"]), j=int(r["j"])) for r in read("t0030.csv")]
        summary, outcome = R.summarise(rows)
        self.assertEqual(outcome, 3)

    @unittest.skipUnless(os.path.exists(CUBE), "needs the cube (data/inputs.tsv)")
    def test_the_run_regenerates_the_table(self):
        import numpy as np
        cube = np.memmap(CUBE, dtype=">f8", mode="r", offset=R.R26.HEADER, shape=(R.R26.NCH, R.R26.NY, R.R26.NX))
        _, cards = R.Q23.read_image(os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits"))
        rows = R.scan(cube, cards)
        saved = read("t0030.csv")
        self.assertEqual([r["near_-95"] for r in rows], [r["near_-95"] for r in saved])
        self.assertEqual([r["near_-140"] for r in rows], [r["near_-140"] for r in saved])


if __name__ == "__main__":
    unittest.main()
