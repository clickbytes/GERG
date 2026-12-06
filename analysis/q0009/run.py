"""I-0008 (Q-0009): what the reconstruction recovers of the luminosity function of SOL-500 placed in an inclined disc at M31.

Usage: python analysis/q0009/run.py [--write] [--holdout]
--write    writes analysis/results/q0009.csv (the reference sphere)
--holdout  the second sphere, once, after the reference was written: analysis/results/q0009_holdout.csv
"""
import csv
import importlib.util
import io
import json
import math
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "src"))
from andromeda.tomography import environment as E  # noqa: E402

_spec = importlib.util.spec_from_file_location("sol_scene", os.path.join(ROOT, "simulations", "sol_at_m31", "scene.py"))
scene = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scene)

MANIFEST = os.path.join(ROOT, "analysis", "q0009", "manifest.json")
VECTOR = os.path.join(ROOT, "analysis", "results", "q0005.csv")
NL = chr(10)
BIN_LO = np.arange(-2, 8)
KAPPA_SOL = 0.0712 / (0.794 * 153.3)  # mag per parsec: the median A_G of the sphere over the median distance of a uniform sphere
X = np.linspace(-3.0 * math.log(10), 3.0 * math.log(10), 401)  # ln(rho / truth), six decades


def load():
    with open(MANIFEST, encoding="utf-8") as f:
        return json.load(f)


def truth(sphere):
    with open(VECTOR, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["sphere"] == sphere and r["feature"].startswith("luminosity function")]
    assert len(rows) == 10
    return np.array([float(r["value"]) for r in rows])


def solver_kernels(m, incl, m50, variant, kappa_world):
    """Kernels and weights of the nuisance grid for one cell and one variant (D-0011: the midpoint and the width of the completeness are nuisance)."""
    kap = [kappa_world * KAPPA_SOL] if variant == "known" else list(KAPPA_SOL * np.logspace(-1, 1, 7))
    sp = m["solver_priors"]
    pts, w = E.nuisance_grid(sp["h_kpc"]["normal"], incl, sp["inclination_sigma_deg"], kap, m50, sp["m50_sigma_mag"], sp["completeness_widths"])
    inst = m["instrument"]
    ks = np.array([E.kernel(h, i, k, m5, BIN_LO, inst["distance_kpc"], inst["aperture_arcsec"], wd) for h, i, k, m5, wd in pts])
    return ks, w


def run(m, lf, seed_offset=0):
    sc = m["scenarios"]
    rng = np.random.default_rng(sc["seed"] + seed_offset)
    disc = {**m["disc_world"], "R_c_kpc": m["disc_world"]["R_c_kpc"], "radial_scale_length_kpc": m["disc_world"]["radial_scale_length_kpc"],
            "los_horizontal_angle_deg": m["disc_world"]["los_horizontal_angle_deg"]}
    grid = np.log(lf)[:, None] + X[None, :]
    recs = []
    for wname, world in sc["worlds"].items():
        for incl in sc["inclination_deg"]:
            for kr in sc["kappa_ratio"]:
                for m50 in sc["m50"]:
                    kern = {v: solver_kernels(m, incl, m50, v, kr) for v in ("known", "marginalised")}
                    sp = m["solver_priors"]
                    for rep in range(sc["realisations_per_cell"]):
                        # the nuisance of the world is drawn from the solver's own priors (D-0011), except where the world is mismatched
                        w = dict(world)
                        if wname == "matched":
                            w["h_kpc"] = max(0.4, rng.normal(sp["h_kpc"]["normal"][0], sp["h_kpc"]["normal"][1]))
                        incl_w = incl + rng.normal(0.0, sp["inclination_sigma_deg"])
                        m50_w = m50 + rng.normal(0.0, sp["m50_sigma_mag"])
                        width_w = float(rng.choice(sp["completeness_widths"]))
                        counts = rng.poisson(scene.expected_counts(lf, BIN_LO, w, incl_w, kr * KAPPA_SOL, m50_w, m["instrument"], disc, width_w))
                        for v, (ks, w) in kern.items():
                            s = E.summary(E.posterior(counts, ks, w, grid), grid)
                            t = np.log10(lf)
                            for b in range(10):
                                recs.append((wname, incl, v, int(BIN_LO[b]), s["median"][b] - t[b], s["lo"][b] <= t[b] <= s["hi"][b], s["sd"][b]))
    return recs


def aggregate(recs):
    out = {}
    for w, i, v, b, d, cov, sd in recs:
        out.setdefault((w, i, v, b), []).append((d, cov, sd))
    rows = []
    for (w, i, v, b), x in sorted(out.items()):
        d = np.array([e[0] for e in x]); cov = np.array([e[1] for e in x]); sd = np.array([e[2] for e in x])
        rows.append({"world": w, "inclination_deg": i, "variant": v, "bin_M_G_lo": b, "n": len(x), "median_log10_ratio": f"{np.median(d):.3f}",
                     "coverage_90": f"{cov.mean():.3f}", "median_sd_dex": f"{np.median(sd):.3f}"})
    return rows


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def classify(m, rows):
    """A class for each (world, inclination, variant, bin) from the rule of the manifest."""
    r = m["rule"]
    out = {}
    for x in rows:
        ident = float(x["median_sd_dex"]) <= 0.3
        cal = 0.80 <= float(x["coverage_90"]) <= 0.98
        bias = abs(float(x["median_log10_ratio"])) > 0.1
        out[(x["world"], int(x["inclination_deg"]), x["variant"], int(x["bin_M_G_lo"]))] = ("not identifiable" if not ident else ("biased" if bias else ("calibrated" if cal else "miscalibrated")), ident, cal, bias)
    return out


def outcome(m, rows):
    c = classify(m, rows)
    bright, faint = m["rule"]["bins_bright"], m["rule"]["bins_faint"]
    incl = m["scenarios"]["inclination_deg"]
    s1 = all(c[("matched", i, v, b)][1] and c[("matched", i, v, b)][2] for i in incl for v in ("known", "marginalised") for b in bright)
    s2 = all(not c[("matched", i, "marginalised", b)][1] for i in incl for b in faint)
    s3 = any(c[("mismatched", 77, "marginalised", b)][3] and c[("mismatched", 77, "marginalised", b)][1] for b in bright) and \
        not any(c[("mismatched", 30, "marginalised", b)][3] for b in bright)
    if not s1:
        return 2
    return 1 if (s2 and s3) else 3


def main(argv):
    m = load()
    sphere = "holdout" if "--holdout" in argv else "reference"
    rows = aggregate(run(m, truth(sphere)))
    text = to_csv(rows)
    if "--write" in argv or "--holdout" in argv:
        path = os.path.join(ROOT, "analysis", "results", "q0009_holdout.csv" if sphere == "holdout" else "q0009.csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    print(text)
    print("outcome of the prediction:", outcome(m, rows))


if __name__ == "__main__":
    main(sys.argv[1:])
