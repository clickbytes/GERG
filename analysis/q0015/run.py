"""I-0014 (Q-0015): the map of the width of the posterior of z_g over radius and azimuth, three variants, and the negative controls.

Usage: python analysis/q0015/run.py [--write]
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
sys.path.insert(0, os.path.join(ROOT, "simulations", "depth_disc"))
import scene  # noqa: E402
from gerg.tomography import hi_depth as hd  # noqa: E402

MANIFEST = os.path.join(HERE, "manifest.json")
RESULTS = os.path.join(ROOT, "analysis", "results")
NL = chr(10)
PRIOR_SD = 0.3


def cell_xy(r, theta_deg):
    t = math.radians(theta_deg)
    return r * math.cos(t), r * math.sin(t)


def run_cell(rng, r, theta, draws, dust_offset_sd=0.0):
    x0, y0 = cell_xy(r, theta)
    cell = hd.Cell(x0, y0)
    d = [scene.draw_cell(rng, x0, y0, dust_offset_sd=dust_offset_sd) for _ in range(draws)]
    v = np.array([a["v"] for a in d])
    k = np.array([a["k"] for a in d])
    zt = np.array([a["z_g"] for a in d])
    out = {}
    for var in ("velocity", "stars", "both"):
        mean, sd, q05, q95 = hd.posterior(cell, v, k, 700, variant=var)
        out[var] = {"sd": float(np.median(sd)) / PRIOR_SD, "cov": float(np.mean((zt >= q05) & (zt <= q95))), "bias": float(np.mean(mean - zt))}
    return out


def table(man, dust_offset_sd=0.0, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for r in man["map"]["R_kpc"]:
        for th in man["map"]["theta_deg"]:
            o = run_cell(rng, r, th, man["map"]["draws_per_cell"], dust_offset_sd)
            rows.append({"R_kpc": r, "theta_deg": th, **{f"{v}_{m}": f"{o[v][m]:.3f}" for v in o for m in ("sd", "cov", "bias")}})
    return rows


def no_data_width():
    """N2: no stars, infinite velocity noise: the posterior is the prior."""
    cell = hd.Cell(*cell_xy(10.0, 45.0))
    mean, sd, q05, q95 = hd.posterior(cell, [0.0], [0], 0, sigma_v=1e9, variant="both")
    return float(sd[0]) / PRIOR_SD


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    main_rows = table(man)
    n1_rows = table(man, dust_offset_sd=0.15, seed=1)
    n2 = no_data_width()
    print(to_csv(main_rows))
    cov = {v: float(np.mean([float(r[f"{v}_cov"]) for r in main_rows])) for v in ("velocity", "stars", "both")}
    cov1 = float(np.mean([float(r["both_cov"]) for r in n1_rows]))
    print("mean coverage main", cov, "N1 both", round(cov1, 3), "N2 width", round(n2, 4))
    if "--write" in argv:
        for name, rows in (("q0015.csv", main_rows), ("q0015_n1.csv", n1_rows)):
            with open(os.path.join(RESULTS, name), "w", encoding="utf-8", newline="") as f:
                f.write(to_csv(rows))
        with open(os.path.join(RESULTS, "q0015_n2.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(f"control,width_over_prior{NL}N2_no_data,{n2:.4f}{NL}")


if __name__ == "__main__":
    main(sys.argv[1:])
