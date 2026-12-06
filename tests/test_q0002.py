"""Tests of I-0001 (Q-0002): the operator and its adjoint, the negative control, the saved tables."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for sub in ("src", os.path.join("simulations", "toy_los"), os.path.join("analysis", "q0002")):
    sys.path.insert(0, os.path.join(ROOT, sub))

import numpy as np  # noqa: E402

import importlib.util  # noqa: E402

import scenes as generate  # noqa: E402
from andromeda.observer.los import LineOfSight  # noqa: E402
from andromeda.tomography import depth  # noqa: E402

_spec = importlib.util.spec_from_file_location("q0002_run", os.path.join(ROOT, "analysis", "q0002", "run.py"))
q0002 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q0002)

M = generate.load_manifest()


def op(screen=True):
    v = generate.channels(M)
    taus = [M["tau_halpha"], M["tau_halpha"] * M["tau_hbeta_over_tau_halpha"]]
    return LineOfSight(v, M["line_sigma_kms"], M["depth_cells"], M["screen_cell"] if screen else None, taus)


class Operator(unittest.TestCase):
    def test_the_adjoint_passes_the_dot_product_test(self):
        t = M["thresholds"]
        rng = np.random.default_rng(t["adjoint_seed"])
        for screen in (False, True):
            h = op(screen)
            for _ in range(t["adjoint_pairs"]):
                x = rng.normal(size=(2, M["depth_cells"]))
                y = rng.normal(size=(2, len(h.v)))
                a, b = float((h.forward(x) * y).sum()), float((x * h.adjoint(y)).sum())
                self.assertLess(abs(a - b), t["adjoint_relative_tolerance"] * max(abs(a), abs(b), 1e-300))

    def test_the_vectorised_fit_agrees_with_the_operator(self):
        h = op(True)
        data = generate.observe(M, "C-back", 3)
        ratios = [1.0, 1.0 / M["intrinsic_halpha_over_hbeta"]]
        lo, hi = M["emissivity_prior_log10_range"]
        points = 7
        got = depth.log_depth_posterior(data, h, (0, 1), ratios, M["noise_sigma_per_channel"], (lo, hi), points)
        grid = np.logspace(lo, hi, points)
        ll = np.zeros((M["depth_cells"], points))
        for k in range(M["depth_cells"]):
            for j, e in enumerate(grid):
                x = np.zeros((2, M["depth_cells"]))
                x[:, k] = [e * r for r in ratios]
                ll[k, j] = -0.5 * ((data - h.forward(x)) ** 2).sum() / M["noise_sigma_per_channel"] ** 2
        marg = np.log(np.exp(ll - ll.max()).mean(axis=1)) + ll.max()
        want = marg - np.log(np.exp(marg).sum())
        self.assertTrue(np.allclose(got, want, atol=1e-9))

    def test_the_generator_shares_no_code_with_the_solver(self):
        with open(os.path.join(ROOT, "simulations", "toy_los", "scenes.py"), encoding="utf-8") as f:
            text = f.read()
        self.assertNotIn("import andromeda", text)
        self.assertNotIn("from andromeda", text)


class NegativeControl(unittest.TestCase):
    def test_exchanging_the_gas_between_cells_without_dust_changes_no_posterior(self):
        ratios = [1.0, 1.0 / M["intrinsic_halpha_over_hbeta"]]
        lo, hi = M["emissivity_prior_log10_range"]
        h = op(False)
        for seed in range(5):
            a = depth.log_depth_posterior(generate.observe(M, "A", seed), h, (0, 1), ratios, 0.05, (lo, hi), 100)
            b = depth.log_depth_posterior(generate.observe(M, "B", seed), h, (0, 1), ratios, 0.05, (lo, hi), 100)
            self.assertLess(float(np.abs(np.exp(a) - np.exp(b)).max()), M["thresholds"]["negative_control_posterior_change_max"])


class SavedTables(unittest.TestCase):
    def test_the_saved_table_is_what_the_script_makes(self):
        rows = q0002.run(M)
        with open(q0002.RESULT, encoding="utf-8", newline="") as f:
            self.assertEqual(q0002.to_csv(rows), f.read())

    def test_which_outcome_of_the_prediction_occurred(self):
        # Recorded, not required: the prediction named four outcomes; the run produced the third (I-0001).
        self.assertEqual(q0002.outcome(M, q0002.run(M)), 3)

    def test_the_scan_is_what_the_script_makes(self):
        with open(q0002.SCAN, encoding="utf-8", newline="") as f:
            self.assertEqual(q0002.to_csv(q0002.scan(M)), f.read())


if __name__ == "__main__":
    unittest.main()
