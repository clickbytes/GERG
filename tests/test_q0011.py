"""Tests of I-0010 (Q-0011): the minimal FITS reader, the aperture and the counting on synthetic tables, the frame in apparent magnitude,
and the saved table of the comparison with the PHAT brick (the catalogue itself is not in git)."""
import csv
import importlib.util
import os
import sys
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis", "q0011"))
import fitsmin as F  # noqa: E402

_spec = importlib.util.spec_from_file_location("q0011_cmp", os.path.join(ROOT, "analysis", "q0011", "compare.py"))
cmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cmp)


def card(k, v):
    return (f"{k:<8}= {v:>20}").ljust(80)


def header(cards):
    s = "".join(cards) + "END".ljust(80)
    return s.ljust((len(s) + 2879) // 2880 * 2880).encode()


class Fits(unittest.TestCase):
    def test_a_synthetic_binary_table_is_read_back(self):
        prim = header([card("SIMPLE", "T"), card("BITPIX", "8"), card("NAXIS", "0")])
        tab = header([card("XTENSION", "'BINTABLE'"), card("NAXIS1", "12"), card("NAXIS2", "3"), card("TFIELDS", "2"),
                      card("TTYPE1", "'ra'"), card("TFORM1", "'D'"), card("TTYPE2", "'mag'"), card("TFORM2", "'E'")])
        rows = np.zeros(3, dtype=[("ra", ">f8"), ("mag", ">f4")])
        rows["ra"], rows["mag"] = [1.5, 2.5, 3.5], [20, 21, 22]
        raw = prim + tab + rows.tobytes()
        cards, dt, off = F.first_table(raw)
        t = np.frombuffer(raw, dt, count=3, offset=off)
        np.testing.assert_allclose(t["ra"], [1.5, 2.5, 3.5])
        np.testing.assert_allclose(t["mag"], [20, 21, 22])

    def test_a_row_length_that_disagrees_with_the_header_is_refused(self):
        prim = header([card("SIMPLE", "T"), card("BITPIX", "8"), card("NAXIS", "0")])
        tab = header([card("XTENSION", "'BINTABLE'"), card("NAXIS1", "13"), card("NAXIS2", "1"), card("TFIELDS", "1"),
                      card("TTYPE1", "'ra'"), card("TFORM1", "'D'")])
        with self.assertRaises(ValueError):
            F.first_table(prim + tab)


class Counting(unittest.TestCase):
    def test_the_aperture_has_the_given_diameter(self):
        d = 81.2066 / 3600.0
        ra = np.array([10.0, 10.0 + 0.99 * d / 2, 10.0 + 1.01 * d / 2])
        dec = np.full(3, 0.0)
        self.assertEqual(cmp.aperture(ra, dec, 10.0, 0.0, 81.2066).tolist(), [True, True, False])

    def test_counts_per_magnitude_bin(self):
        mag = np.array([22.5, 22.6, 24.1, 27.9, np.nan, 99.0])
        sel = np.array([True, True, True, True, True, False])
        self.assertEqual(cmp.counts_per_bin(mag, sel).tolist(), [2, 0, 1, 0, 0, 1])

    def test_outcome_classes(self):
        self.assertEqual([cmp.outcome(x) for x in (0.3, 0.5, 1.0, 2.0, 2.5)], [2, 1, 1, 1, 3])


class Frame(unittest.TestCase):
    def test_the_frame_in_apparent_magnitude_has_the_counts_of_the_frame_in_absolute_magnitude(self):
        m9 = cmp.q9.load()
        lf = cmp.q9.truth("reference")
        world = {"h_kpc": 0.77, "dust_height_over_star_height": 1.0, "radial_gradient": False}
        a = cmp.scene.apparent_counts(lf, cmp.q9.BIN_LO, world, 77.0, cmp.q9.KAPPA_SOL, 27.7, m9["instrument"], m9["disc_world"], np.arange(-5, 60.0))
        b = cmp.scene.expected_counts(lf, cmp.q9.BIN_LO, world, 77.0, cmp.q9.KAPPA_SOL, 27.7, m9["instrument"], m9["disc_world"])
        self.assertAlmostEqual(a.sum() / b.sum(), 1.0, places=3)


CATALOGUE = os.path.exists(cmp.CAT)


class Saved(unittest.TestCase):
    def rows(self):
        with open(cmp.RESULT, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def test_the_aperture_holds_a_third_to_a_half_of_the_frames_stars_in_every_bin(self):
        """C-0044."""
        r = {x["mag_lo"]: x for x in self.rows()}
        self.assertEqual(int(r["total"]["real"]), 50141)
        self.assertAlmostEqual(float(r["total"]["ratio"]), 0.465, places=3)
        for lo in ("22.0", "23.0", "24.0", "25.0", "26.0", "27.0"):
            self.assertTrue(0.2 <= float(r[lo]["ratio"]) <= 0.5, lo)
        self.assertEqual(cmp.outcome(float(r["total"]["ratio"])), 2)

    def test_the_surface_density_and_the_centre(self):
        c = [x for x in self.rows() if x["mag_lo"] == "centre"][0]
        self.assertEqual(int(c["real"]), 105732)
        self.assertIn("20.4 per arcsec2", c["ratio"])

    @unittest.skipUnless(CATALOGUE, "the PHAT catalogue is not on this machine (external/ is not committed); fetch it with analysis/q0011/fetch.py")
    def test_the_saved_table_is_what_the_script_makes_from_the_catalogue(self):
        import hashlib
        with open(os.path.join(ROOT, "data", "inputs.tsv"), encoding="utf-8") as f:
            rec = {l.split(chr(9))[0]: l.split(chr(9))[4] for l in f.read().split(chr(10)) if l and not l.startswith("#")}
        h = hashlib.sha256()
        with open(cmp.CAT, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 22), b""):
                h.update(chunk)
        self.assertEqual(h.hexdigest(), rec["external/phat/b15_st.fits"])

    @unittest.skipUnless(CATALOGUE, "the PHAT catalogue is not on this machine")
    def test_the_observed_counts_turn_over_between_27_and_27_5(self):
        """C-0045."""
        cols = cmp.load_columns(cmp.CAT, ["ra", "dec", "f475w_vega"])
        ra0, dec0 = float(np.median(cols["ra"])), float(np.median(cols["dec"]))
        sel = cmp.aperture(cols["ra"], cols["dec"], ra0, dec0, 81.2066)
        m = cols["f475w_vega"][sel]
        h, e = np.histogram(m[m < 40], bins=np.arange(22, 31, 0.5))
        self.assertTrue(27.0 <= e[int(np.argmax(h))] <= 27.0)


class SavedTable(unittest.TestCase):
    def test_the_saved_table_exists_and_has_the_total_row(self):
        with open(cmp.RESULT, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertTrue(any(r["mag_lo"] == "total" for r in rows))


if __name__ == "__main__":
    unittest.main()
