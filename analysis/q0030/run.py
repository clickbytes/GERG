"""I-0029 (Q-0030): gate G1 (the survival measure of gerg.window reproduces the widths of analysis/results/q0023.csv) and the ranking of two distortions.

Usage: python analysis/q0030/run.py [--write] [--maps DIR]
Gate G1 needs the LGLBS maps (external/lglbs, data/inputs.tsv); the ranking needs only the saved table.
"""
import csv
import importlib.util
import io
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "src"))
from gerg.tomography import hi_depth as H  # noqa: E402
from gerg.window import survival_error, survival_width  # noqa: E402

# Parameters stated in the text of analysis/q0030/manifest.json (not as keys, which would edit the frozen file). SIGMA_V is not in the manifest: it is the
# robust scatter of C-0061, a choice made when the script was written and disclosed in I-0029.
TOLERANCE = 0.0015
D1_KPC = 0.15
D2_WEIGHT = 0.30
D2_OFFSET_KMS = 45.0
SIGMA_V = 13.77
NL = chr(10)
RES = os.path.join(ROOT, "analysis", "results")


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def saved_cells():
    with open(os.path.join(RES, "q0023.csv"), encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["usable"] == "True"]


def gate_g1(man, maps):
    """Recompute the posteriors of the 45 cells as q0023 does and take the three widths with the new measure."""
    Q = load("q0023_run", "analysis/q0023/run.py")
    mom1, cards = Q.read_image(os.path.join(maps, "m31_mom1.fits"))
    emom1, _ = Q.read_image(os.path.join(maps, "m31_emom1.fits"))
    mom0, _ = Q.read_image(os.path.join(maps, "m31_mom0.fits"))
    sky = Q.Sky(cards)
    ref = Q.eligible_cells()
    q23 = json.load(open(os.path.join(ROOT, "analysis", "q0023", "manifest.json"), encoding="utf-8"))
    q23["criteria"].setdefault("calibration_distance_arcsec", 600.0)
    cal = Q.calibration_cells(sky, mom1, emom1, mom0, ref, q23)
    v_sys, c, sigma_v, _, _ = Q.calibrate(cal)
    sigma_v = max(sigma_v, 8.0)
    prior = np.log(H.prior_z(0.3))[None, :]
    saved = saved_cells()
    rows, k = [], 0
    for cell in ref:
        x, y = sky.to_pixel(cell["ra"], cell["dec"])
        s = Q.aperture_stats(mom1, emom1, mom0, float(x), float(y), Q.APERTURE / sky.pix_arcsec)
        if s is None or s[1] < 0.5:
            continue
        x0, y0 = Q.plane_xy(cell["ra"], cell["dec"])
        e = 0.0 if not np.isfinite(s[2]) else s[2]
        hc = H.Cell(x0, y0, Q.INC)
        lv = H.loglik_velocity(hc, (s[0] - v_sys) / c, math.hypot(sigma_v, e) / abs(c))
        ls = H.loglik_fred(hc, cell["f_red"], 0.06)
        new = [float(survival_width(prior + l, H.ZG, 0.3)[0]) for l in (lv, ls, lv + ls)]
        old = [float(saved[k][n]) for n in ("width_velocity", "width_stars", "width_both")]
        rows.append({"cell": k, "brick": saved[k]["brick"], "velocity_new": f"{new[0]:.4f}", "velocity_saved": f"{old[0]:.3f}", "stars_new": f"{new[1]:.4f}", "stars_saved": f"{old[1]:.3f}",
                     "both_new": f"{new[2]:.4f}", "both_saved": f"{old[2]:.3f}", "max_abs_diff": f"{max(abs(a - b) for a, b in zip(new, old)):.4f}"})
        k += 1
    worst = max(float(r["max_abs_diff"]) for r in rows)
    return rows, worst, len(rows)


def ranking(man):
    """Noise-free observations at the truth z_g = 0 for the real cells; D1 the dust displaced from the gas, D2 a blended second HI component."""
    d1, shift_kms, sigma = D1_KPC, D2_WEIGHT * D2_OFFSET_KMS, SIGMA_V
    prior = np.log(H.prior_z(0.3))[None, :]
    i0 = int(np.argmin(np.abs(H.ZG - 0.0)))
    i1 = int(np.argmin(np.abs(H.ZG - d1)))
    rows = []
    for r in saved_cells():
        hc = H.Cell(float(r["x0_kpc"]), float(r["y0_kpc"]), 77.0)
        f0, f1 = hc.p[i0, 2], hc.p[i1, 2]
        v0 = hc.vm[i0, 2]
        ls0, ls1 = H.loglik_fred(hc, f0, 0.06), H.loglik_fred(hc, f1, 0.06)
        lv0, lv2 = H.loglik_velocity(hc, v0, sigma), H.loglik_velocity(hc, v0 - shift_kms, sigma)
        se = lambda l: float(survival_error(prior + l, H.ZG, 0.0, 0.3)[0])
        rows.append({"brick": r["brick"], "stars_base": se(ls0), "stars_D1": se(ls1), "velocity_base": se(lv0), "velocity_D2": se(lv2),
                     "both_base": se(ls0 + lv0), "both_D1": se(ls1 + lv0), "both_D2": se(ls0 + lv2), "both_D1_D2": se(ls1 + lv2)})
    keys = [k for k in rows[0] if k != "brick"]
    med = {k: float(np.median([r[k] for r in rows])) for k in keys}
    return rows, med


def main(argv):
    man = json.load(open(os.path.join(HERE, "manifest.json"), encoding="utf-8"))
    maps = argv[argv.index("--maps") + 1] if "--maps" in argv else os.path.join(ROOT, "external", "lglbs")
    out = {}
    if os.path.exists(os.path.join(maps, "m31_mom1.fits")):
        g1, worst, n = gate_g1(man, maps)
        out["g1"] = (g1, worst, n)
        print("G1: cells", n, "largest absolute difference", "%.4f" % worst, "holds" if worst <= TOLERANCE else "fails")
    else:
        print("G1 not run: the maps are not at", maps)
    rows, med = ranking(man)
    print("ranking, medians of the survival error:")
    for k, v in med.items():
        print("  %-14s %.3f" % (k, v))
    if "--write" in argv:
        if "g1" in out:
            with open(os.path.join(RES, "q0030.csv"), "w", encoding="utf-8", newline="") as f:
                f.write(csv_text(out["g1"][0]))
        with open(os.path.join(RES, "q0030_ranking.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(csv_text([{"brick": r["brick"], **{k: f"{v:.4f}" for k, v in r.items() if k != "brick"}} for r in rows] + [{"brick": "median", **{k: f"{v:.4f}" for k, v in med.items()}}]))


if __name__ == "__main__":
    main(sys.argv[1:])
