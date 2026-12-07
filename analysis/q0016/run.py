"""I-0015 (Q-0016): the leverage of the velocity at each of the 23 PHAT bricks.

Usage: python analysis/q0016/run.py [--write]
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
sys.path.insert(0, os.path.join(ROOT, "analysis", "q0011"))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "depth_disc"))
import bricks as B  # noqa: E402


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


fred = load("q0014_fred", os.path.join(ROOT, "analysis", "q0014", "fred.py"))
q15 = load("q0015_run", os.path.join(ROOT, "analysis", "q0015", "run.py"))
MANIFEST = os.path.join(HERE, "manifest.json")
RESULT = os.path.join(ROOT, "analysis", "results", "q0016.csv")
NL = chr(10)
KPC_PER_ARCSEC = 776.0 * math.pi / 648000.0


def plane_cell(ra, dec):
    """Plane-crossing coordinates (x0, y0) in kpc of the line of sight through a sky position, and the radius and azimuth."""
    major, near = fred.sky_offsets(ra, dec)
    x0 = major * KPC_PER_ARCSEC
    y0 = near * KPC_PER_ARCSEC / math.cos(math.radians(77.0))
    return x0, y0, math.hypot(x0, y0), math.degrees(math.atan2(y0, abs(x0)))


def classify(rows, crit):
    low = [r for r in rows if float(r["velocity_width"]) < crit["leverage_below"]]
    k13_15 = [float(r["velocity_width"]) for r in rows if r["brick"] in ("13", "15")]
    if any(w < crit["leverage_below"] for w in k13_15):
        return 2, len(low)
    lo, hi = crit["n_bricks_low"]
    if lo <= len(low) <= hi and all(w >= crit["bricks_13_15_min_width"] for w in k13_15):
        return 1, len(low)
    return 3, len(low)


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    rows = []
    rng = np.random.default_rng(0)
    for b in B.PIDS:
        try:
            n, ra, dec, dt = B.centre(b)
        except Exception as e:
            print(b, "failed", repr(e)[:120])
            continue
        x0, y0, r, th = plane_cell(ra, dec)
        out = {"velocity": {"sd": float("nan")}, "stars": {"sd": float("nan")}, "both": {"sd": float("nan")}}
        if abs(x0) > 0.05:
            theta = math.degrees(math.atan2(y0, abs(x0)))
            cell = q15.hd.Cell(abs(x0), y0)
            d = [q15.scene.draw_cell(rng, abs(x0), y0) for _ in range(300)]
            v = np.array([a["v"] for a in d])
            k = np.array([a["k"] for a in d])
            for var in out:
                mean, sd, q05, q95 = q15.hd.posterior(cell, v, k, 700, variant=var)
                out[var] = {"sd": float(np.median(sd)) / 0.3}
        rows.append({"brick": b, "ra": f"{ra:.4f}", "dec": f"{dec:.4f}", "x0_kpc": f"{x0:.2f}", "y0_kpc": f"{y0:.2f}", "R_kpc": f"{r:.2f}", "azimuth_deg": f"{th:.1f}",
                     "velocity_width": f"{out['velocity']['sd']:.3f}", "stars_width": f"{out['stars']['sd']:.3f}", "both_width": f"{out['both']['sd']:.3f}"})
        print(rows[-1], flush=True)
    outcome, n_low = classify(rows, man["criteria"])
    print("bricks below 0.7:", n_low, "of", len(rows), "outcome of the prediction:", outcome)
    if "--write" in argv:
        buf = io.StringIO(newline="")
        w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
        w.writeheader()
        w.writerows(rows)
        with open(RESULT, "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
