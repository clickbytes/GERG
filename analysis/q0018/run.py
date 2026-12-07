"""I-0017 (Q-0018): the velocity leverage with a rotation amplitude fitted from the ring and coherent non-circular motions.

Usage: python analysis/q0018/run.py [--write]
"""
import csv
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "depth_disc"))
import ring  # noqa: E402
from gerg.tomography import hi_depth as hd  # noqa: E402

MANIFEST = os.path.join(HERE, "manifest.json")
RESULTS = os.path.join(ROOT, "analysis", "results")
NL = chr(10)


def run_condition(man, condition, seed):
    rng = np.random.default_rng(seed)
    thetas = man["map"]["theta_deg"]
    draws = man["map"]["draws_per_cell"]
    rows = []
    for radius in man["map"]["R_kpc"]:
        rings = [ring.draw_ring(rng, radius, thetas, condition) for _ in range(draws)]
        v = np.array([[r["cells"][c]["v"] for r in rings] for c in range(len(thetas))])
        k = np.array([[r["cells"][c]["k"] for r in rings] for c in range(len(thetas))])
        zt = np.array([[r["cells"][c]["z_g"] for r in rings] for c in range(len(thetas))])
        res = {var: hd.ring_posterior(radius, thetas, v, k, 700, variant=var) for var in ("velocity", "stars", "both")}
        for c, th in enumerate(thetas):
            row = {"R_kpc": radius, "theta_deg": th}
            for var in res:
                mean, sd, q05, q95 = res[var][c]
                row[f"{var}_sd"] = f"{float(np.median(sd)) / 0.3:.3f}"
                row[f"{var}_cov"] = f"{float(np.mean((zt[c] >= q05) & (zt[c] <= q95))):.3f}"
                row[f"{var}_bias"] = f"{float(np.mean(mean - zt[c])):.3f}"
            rows.append(row)
    return rows


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def summary(rows, base):
    out = {}
    for var in ("velocity", "stars", "both"):
        out[f"{var}_mean_cov"] = float(np.mean([float(r[f"{var}_cov"]) for r in rows]))
    lev = [i for i, b in enumerate(base) if float(b["velocity_sd"]) < 0.7]
    ratio = [float(rows[i]["velocity_sd"]) / float(base[i]["velocity_sd"]) for i in lev]
    out["velocity_width_ratio_in_leverage_cells"] = float(np.median(ratio))
    out["velocity_width_ratio_max"] = float(np.max(ratio))
    out["n_leverage_cells"] = len(lev)
    return out


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    base = list(csv.DictReader(open(os.path.join(RESULTS, "q0015.csv"), encoding="utf-8")))
    a = run_condition(man, "A", 0)
    b = run_condition(man, "B", 1)
    sa, sb = summary(a, base), summary(b, base)
    print("A", sa)
    print("B", sb)
    if "--write" in argv:
        for name, rows in (("q0018_a.csv", a), ("q0018_b.csv", b)):
            with open(os.path.join(RESULTS, name), "w", encoding="utf-8", newline="") as f:
                f.write(to_csv(rows))


if __name__ == "__main__":
    main(sys.argv[1:])
