"""I-0001 (Q-0002): can PPV separate scenes that differ only in depth? Writes analysis/results/q0002.csv.

Usage: python analysis/q0002/run.py [--write]
The run is deterministic: seeds 0..199 from the manifest. Which outcome of the prediction occurred is
printed and derived from the thresholds of the manifest, never chosen after the fact.
"""
import csv
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "toy_los"))

import numpy as np  # noqa: E402

import scenes as generate  # noqa: E402
from andromeda.observer.los import LineOfSight  # noqa: E402
from andromeda.tomography import depth  # noqa: E402

RESULT = os.path.join(ROOT, "analysis", "results", "q0002.csv")
SCAN = os.path.join(ROOT, "analysis", "results", "q0002_scan.csv")
MODELS = ["M0", "M2-Halpha", "M3-Halpha", "M3-ratio"]


def operators(m, taus):
    v = generate.channels(m)
    plain = LineOfSight(v, m["line_sigma_kms"], m["depth_cells"])
    screened = LineOfSight(v, m["line_sigma_kms"], m["depth_cells"], m["screen_cell"], taus)
    return plain, screened


def sets(m, scene):
    n = m["depth_cells"]
    if m["scenes"][scene]["screen"]:
        return list(range(0, m["screen_cell"] - 1)), list(range(m["screen_cell"], n))
    half = n // 2
    return list(range(0, half)), list(range(half, n))


def run(m, scenes=None, seeds=None):
    taus = [m["tau_halpha"], m["tau_halpha"] * m["tau_hbeta_over_tau_halpha"]]
    sigma = m["noise_sigma_per_channel"]
    plain, screened = operators(m, taus)
    ratios = [1.0, 1.0 / m["intrinsic_halpha_over_hbeta"]]
    rng_lo, rng_hi = m["emissivity_prior_log10_range"]
    pts = m["emissivity_grid_points"]
    prior = np.full(m["depth_cells"], 1.0 / m["depth_cells"])
    seeds = seeds if seeds is not None else range(m["seeds"]["first"], m["seeds"]["last"] + 1)
    rows = []
    for scene in scenes or m["scenes"]:
        front, back = sets(m, scene)
        bf = {k: [] for k in MODELS[1:]}
        kls = {k: [] for k in MODELS[1:]}
        for seed in seeds:
            data = generate.observe(m, scene, seed)
            data = data if sigma == m["noise_sigma_per_channel"] else \
                generate.clean_spectra(m, scene) + np.random.default_rng(seed).normal(0, sigma, data.shape)
            # M3 is given the dust of the scene it looks at (none in A and B); M2 never models dust.
            known = screened if m["scenes"][scene]["screen"] else plain
            for name, op, lines in (("M2-Halpha", plain, (0,)), ("M3-Halpha", known, (0,)),
                                    ("M3-ratio", known, (0, 1))):
                logpost = depth.log_depth_posterior(data, op, lines, ratios, sigma, (rng_lo, rng_hi), pts)
                bf[name].append(depth.log10_bayes_factor(logpost, front, back))
                kls[name].append(depth.kl(np.exp(logpost), prior))
        truth_front = m["scenes"][scene]["gas_cell"] - 1 in front
        for name in MODELS[1:]:
            lb = np.array(bf[name])  # log10 Bayes factor, front against behind
            toward = lb if truth_front else -lb
            rows.append({"scene": scene, "model": name, "n": len(lb),
                         "median_log10_bf_toward_truth": round(float(np.median(toward)), 4),
                         "min_log10_bf_toward_truth": round(float(toward.min()), 4),
                         "max_abs_log10_bf": round(float(np.abs(lb).max()), 4),
                         "max_kl_nats": float("%.6g" % max(kls[name])),
                         "fraction_bf_toward_truth_above_100": round(float((toward > 2).mean()), 4),
                         "fraction_bf_in_1_3_band": round(float((np.abs(lb) < np.log10(3)).mean()), 4)})
    return rows


def outcome(m, rows):
    """Which outcome of the prediction of I-0001 occurred, from the rows and the thresholds."""
    th = m["thresholds"]
    get = {(r["scene"], r["model"]): r for r in rows}
    hi = th["bayes_factor_A_vs_B_band"][1]
    ab_ok = all(get[(s, k)]["max_kl_nats"] < th["kl_posterior_prior_nats_max"] and
                get[(s, k)]["max_abs_log10_bf"] <= np.log10(hi) for s in ("A", "B") for k in MODELS[1:])
    if not ab_ok:
        return 2
    hal = [get[(s, "M3-Halpha")]["fraction_bf_in_1_3_band"] for s in ("C-front", "C-back")]
    rat = [get[(s, "M3-ratio")]["fraction_bf_toward_truth_above_100"] for s in ("C-front", "C-back")]
    plain = [get[(s, "M2-Halpha")]["fraction_bf_in_1_3_band"] for s in ("C-front", "C-back")]
    if min(hal + plain) < th["halpha_only_fraction_in_band_min"]:
        return 4
    if min(rat) < th["ratio_fraction_min"]:
        return 3
    return 1


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def scan(m):
    """Outcome 3 of the prediction: the boundary in optical depth and signal to noise (manifest: scan_if_outcome_3)."""
    sc = m["scan_if_outcome_3"]
    rows = []
    for tau in sc["tau_halpha"]:
        for snr in sc["peak_snr"]:
            mm = dict(m, tau_halpha=tau, noise_sigma_per_channel=1.0 / snr)
            got = {(r["scene"], r["model"]): r for r in run(mm, scenes=("C-front", "C-back"))}
            row = {"tau_halpha": tau, "peak_snr": snr}
            for scene in ("C-front", "C-back"):
                r = got[(scene, "M3-ratio")]
                row[scene + "_frac_bf_above_100"] = r["fraction_bf_toward_truth_above_100"]
                row[scene + "_median_log10_bf"] = r["median_log10_bf_toward_truth"]
            rows.append(row)
    return rows


def main(argv):
    m = generate.load_manifest()
    rows = run(m)
    text = to_csv(rows)
    print(text)
    result = outcome(m, rows)
    print("outcome of the prediction:", result)
    scan_text = to_csv(scan(m)) if result == 3 else ""
    if scan_text:
        print(scan_text)
    if "--write" in argv:
        os.makedirs(os.path.dirname(RESULT), exist_ok=True)
        with open(RESULT, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        if scan_text:
            with open(SCAN, "w", encoding="utf-8", newline="\n") as f:
                f.write(scan_text)


if __name__ == "__main__":
    main(sys.argv[1:])
