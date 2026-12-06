"""Tests of I-0008 (Q-0009): the kernel against analytic cases, the generator against the solver, a recovery, the negative controls,
the determinism of the run and the outcome of the saved table. The full table takes minutes (`python analysis/q0009/run.py --write`)
and is not regenerated here."""
import copy
import csv
import importlib.util
import math
import os
import sys
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from andromeda.tomography import environment as E  # noqa: E402

_spec = importlib.util.spec_from_file_location("q0009_run", os.path.join(ROOT, "analysis", "q0009", "run.py"))
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)
M = run.load()
INST = M["instrument"]
LO = np.arange(-2, 8)
LF = run.truth("reference")
DISC = {"R_c_kpc": 10.0, "radial_scale_length_kpc": 5.5, "los_horizontal_angle_deg": 45}
MATCHED = {"h_kpc": 0.77, "dust_height_over_star_height": 1.0, "radial_gradient": False}


class Kernel(unittest.TestCase):
    def test_face_on_without_dust_and_with_full_completeness_is_area_times_two_scale_heights(self):
        k = E.kernel(770.0, 0.0, 0.0, 99.0, LO, INST["distance_kpc"], INST["aperture_arcsec"], 0.3)
        area = math.pi * (E.pc_per_arcsec(INST["distance_kpc"]) * INST["aperture_arcsec"] / 2.0) ** 2
        np.testing.assert_allclose(k, area * 2 * 770.0, rtol=2e-3)

    def test_stars_far_below_the_limit_are_not_counted(self):
        k = E.kernel(770.0, 30.0, 0.0, 10.0, LO, INST["distance_kpc"], INST["aperture_arcsec"], 0.3)
        self.assertLess(k.max(), 1e-6)

    def test_dust_removes_stars_and_inclination_lengthens_the_path(self):
        a = E.kernel(770.0, 30.0, 0.0, 27.7, LO, INST["distance_kpc"], INST["aperture_arcsec"])
        b = E.kernel(770.0, 30.0, 6e-4, 27.7, LO, INST["distance_kpc"], INST["aperture_arcsec"])
        self.assertTrue((b <= a + 1e-9).all() and b[-1] < a[-1])
        c = E.kernel(770.0, 60.0, 0.0, 99.0, LO, INST["distance_kpc"], INST["aperture_arcsec"])
        d = E.kernel(770.0, 30.0, 0.0, 99.0, LO, INST["distance_kpc"], INST["aperture_arcsec"])
        self.assertAlmostEqual(c[0] / d[0], math.cos(math.radians(30)) / math.cos(math.radians(60)), places=2)


class GeneratorAgainstSolver(unittest.TestCase):
    def test_two_independent_integrals_agree_on_the_same_world(self):
        scene = run.scene
        kap = 1.0 * run.KAPPA_SOL
        g = scene.expected_counts(LF, LO, MATCHED, 30.0, kap, 27.7, INST, DISC, width=0.4)
        s = LF * E.kernel(770.0, 30.0, kap, 27.7, LO, INST["distance_kpc"], INST["aperture_arcsec"], 0.4, subbins=10)
        np.testing.assert_allclose(g[:4], s[:4], rtol=0.01)


class Recovery(unittest.TestCase):
    def test_known_dust_and_known_nuisance_recover_a_bright_bin(self):
        kap = run.KAPPA_SOL
        expect = run.scene.expected_counts(LF, LO, MATCHED, 30.0, kap, 27.7, INST, DISC, width=0.4)
        ks = np.array([E.kernel(770.0, 30.0, kap, 27.7, LO, INST["distance_kpc"], INST["aperture_arcsec"], 0.4)])
        grid = np.log(LF)[:, None] + run.X[None, :]
        s = E.summary(E.posterior(np.round(expect), ks, np.array([1.0]), grid), grid)
        t = np.log10(LF)
        self.assertLess(abs(s["median"][0] - t[0]), 0.03)
        step = 6.0 / 400  # the grid step in dex: the interval is read on a grid
        self.assertTrue((s["lo"][:3] - step <= t[:3]).all() and (t[:3] <= s["hi"][:3] + step).all())

    def test_zero_counts_in_a_world_without_stars_are_not_reported_as_a_value(self):
        """Negative control of the manifest: with no stars, a bin may be narrow only at the floor of the prior (an upper limit
        far below the template), never at a value above it."""
        for variant in ("known", "marginalised"):
            ks, w = run.solver_kernels(M, 60, 27.7, variant, 1.0)
            grid = np.log(LF)[:, None] + run.X[None, :]
            s = E.summary(E.posterior(np.zeros(10), ks, w, grid), grid)
            narrow = s["sd"] <= 0.3
            floor = np.log10(LF) - 3.0
            self.assertTrue((s["median"][narrow] <= floor[narrow] + 0.5).all(), (variant, s["median"] - np.log10(LF), s["sd"]))


class Run(unittest.TestCase):
    def test_a_reduced_run_is_deterministic(self):
        m = copy.deepcopy(M)
        m["scenarios"].update({"inclination_deg": [30], "kappa_ratio": [1.0], "m50": [27.7], "realisations_per_cell": 2})
        # a coarse nuisance grid is not an option of the solver; the reduced run keeps the real one and is only two realisations per cell
        a = run.aggregate(run.run(m, LF))
        b = run.aggregate(run.run(m, LF))
        self.assertEqual(run.to_csv(a), run.to_csv(b))


class Holdout(unittest.TestCase):
    def test_the_holdout_repeats_the_pattern(self):
        """C-0042."""
        with open(os.path.join(ROOT, "analysis", "results", "q0009_holdout.csv"), encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        g = lambda w, v, bins, i=None: [r for r in rows if r["world"] == w and r["variant"] == v and int(r["bin_M_G_lo"]) in bins and (i is None or int(r["inclination_deg"]) == i)]
        self.assertTrue(all(0.04 <= float(r["median_sd_dex"]) <= 0.15 and 0.80 <= float(r["coverage_90"]) <= 0.90 for r in g("matched", "known", (-2, -1, 0, 1))))
        self.assertTrue(all(float(r["median_sd_dex"]) > 0.3 for r in g("matched", "marginalised", tuple(range(-2, 8)), 77)))
        self.assertTrue(all(float(r["median_sd_dex"]) > 0.3 for r in g("matched", "known", (3, 4, 5, 6, 7))))
        self.assertTrue(all(float(r["median_log10_ratio"]) >= 0.09 for r in g("mismatched", "known", (-2, -1, 0, 1))))
        self.assertEqual(run.outcome(M, rows), 2)


class SavedTable(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "analysis", "results", "q0009.csv"), encoding="utf-8", newline="") as f:
            self.rows = list(csv.DictReader(f))

    def test_a_table_of_every_cell_exists(self):
        self.assertEqual(len(self.rows), 2 * 3 * 2 * 10)

    def test_marginalising_the_dust_never_makes_a_bright_bin_narrower(self):
        """Negative control of the manifest."""
        sd = {(r["world"], r["inclination_deg"], r["variant"], r["bin_M_G_lo"]): float(r["median_sd_dex"]) for r in self.rows}
        for (w, i, v, b), x in sd.items():
            if v == "known" and int(b) in (-2, -1, 0, 1):
                self.assertLessEqual(x, sd[(w, i, "marginalised", b)] + 1e-9)

    def test_which_outcome_of_the_prediction_occurred(self):
        self.assertEqual(run.outcome(M, self.rows), 2)

    def cells(self, world, variant, bins, incl=None, rows=None):
        return [r for r in (rows or self.rows) if r["world"] == world and r["variant"] == variant and int(r["bin_M_G_lo"]) in bins
                and (incl is None or int(r["inclination_deg"]) == incl)]

    def test_with_the_dust_known_the_bright_bins_are_sharp_and_a_little_overconfident(self):
        """C-0037."""
        x = self.cells("matched", "known", (-2, -1, 0, 1))
        self.assertTrue(all(0.04 <= float(r["median_sd_dex"]) <= 0.16 for r in x))
        self.assertTrue(all(0.77 <= float(r["coverage_90"]) <= 0.88 for r in x))
        self.assertTrue(all(abs(float(r["median_log10_ratio"])) <= 0.02 for r in x))

    def test_with_the_dust_unknown_the_bright_bins_widen_and_none_is_identifiable_at_77_degrees(self):
        """C-0038."""
        x77 = self.cells("matched", "marginalised", tuple(range(-2, 8)), 77)
        self.assertTrue(all(float(r["median_sd_dex"]) > 0.3 for r in x77))
        x30 = {int(r["bin_M_G_lo"]): float(r["median_sd_dex"]) for r in self.cells("matched", "marginalised", (-2, -1, 0, 1), 30)}
        self.assertTrue(x30[-2] < 0.3 and x30[-1] < 0.3 and x30[0] < 0.3 and x30[1] > 0.3)

    def test_the_faint_bins_are_not_identifiable_with_the_dust_known_or_not(self):
        """C-0040."""
        for v in ("known", "marginalised"):
            for r in self.cells("matched", v, (3, 4, 5, 6, 7)):
                self.assertGreater(float(r["median_sd_dex"]), 0.3)

    def test_a_scale_height_and_a_dust_layer_the_solver_does_not_assume_bias_the_bright_bins(self):
        """C-0041."""
        x = self.cells("mismatched", "known", (-2, -1, 0, 1))
        self.assertTrue(all(float(r["median_log10_ratio"]) >= 0.09 for r in x))
        self.assertTrue(all(float(r["coverage_90"]) <= 0.36 for r in x))
        b30 = max(float(r["median_log10_ratio"]) for r in self.cells("mismatched", "known", (-2, -1, 0, 1), 30))
        b77 = max(float(r["median_log10_ratio"]) for r in self.cells("mismatched", "known", (-2, -1, 0, 1), 77))
        self.assertGreater(b77, b30)

    def test_the_first_run_was_sharp_and_wrong_on_the_bins_near_the_completeness_limit(self):
        """C-0039."""
        with open(os.path.join(ROOT, "analysis", "results", "q0009_first_run.csv"), encoding="utf-8", newline="") as f:
            first = list(csv.DictReader(f))
        for r in self.cells("matched", "known", (2, 3, 4), 30, rows=first):
            self.assertLess(float(r["median_sd_dex"]), 0.03)
            self.assertGreater(float(r["median_log10_ratio"]), 0.2)
            self.assertLess(float(r["coverage_90"]), 0.4)

    def test_the_first_and_second_runs_are_kept(self):
        for n in ("q0009_first_run.csv", "q0009_second_run.csv"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, "analysis", "results", n)))


if __name__ == "__main__":
    unittest.main()
