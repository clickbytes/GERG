"""I-0011 (Q-0012): a pre-registered grid of apertures in two PHAT bricks against the frame of I-0008.

Usage: python analysis/q0012/grid.py [--write]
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
_spec = importlib.util.spec_from_file_location("q0011_cmp", os.path.join(ROOT, "analysis", "q0011", "compare.py"))
cmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cmp)
MANIFEST = os.path.join(ROOT, "analysis", "q0012", "manifest.json")
RESULT = os.path.join(ROOT, "analysis", "results", "q0012.csv")
NL = chr(10)
MIN_STARS = 3000


def grid_centres(ra0, dec0):
    """Nine centres: the median position plus -0.08, 0, 0.08 degrees in RA (divided by cos Dec) and -0.04, 0, 0.04 in Dec."""
    out = []
    for dd in (-0.04, 0.0, 0.04):
        for dr in (-0.08, 0.0, 0.08):
            out.append((ra0 + dr / math.cos(math.radians(dec0 + dd)), dec0 + dd))
    return out


def count_in(cols, ra, dec, diameter):
    mask = cmp.aperture(cols["ra"], cols["dec"], ra, dec, diameter)
    m = cols["f475w_vega"]
    return int(mask.sum()), int((mask & (m > 22) & (m <= 27)).sum())


def classify(rows, crit):
    """rows: per brick lists of ratios. Returns outcome 1, 2 or 3."""
    med = {b: float(np.median(r)) for b, r in rows.items()}
    share = {b: float(np.mean([(crit["per_aperture_ratio_band"][0] <= x <= crit["per_aperture_ratio_band"][1]) for x in r])) for b, r in rows.items()}
    ratio_of_medians = max(med.values()) / min(med.values())
    if ratio_of_medians > crit["brick_median_ratio_of_ratios_max"]:
        return 2
    lo, hi = crit["median_ratio_band"]
    if all(lo <= v <= hi for v in med.values()) and all(s >= crit["share_inside_band_min"] for s in share.values()):
        return 1
    return 3


def main(argv):
    m = json.load(open(MANIFEST, encoding="utf-8"))
    m9 = cmp.q9.load()
    mm = {"_instrument": m9["instrument"], "_disc": {**m9["disc_world"]}}
    pred = cmp.frame(mm)
    pred_total = pred[cmp.EDGES[1:] <= 27.0 + 1e-9].sum()
    rows, per = [], {}
    for brick in ("15", "13"):
        path = os.path.join(ROOT, "external", "phat", f"b{brick}_st.fits")
        cols = cmp.load_columns(path, ["ra", "dec", "f475w_vega"])
        ra0, dec0 = float(np.median(cols["ra"])), float(np.median(cols["dec"]))
        per[brick] = []
        for k, (ra, dec) in enumerate(grid_centres(ra0, dec0)):
            n_all, n_sel = count_in(cols, ra, dec, m["apertures"]["diameter_arcsec"])
            kept = n_all >= MIN_STARS
            ratio = n_sel / pred_total
            if kept:
                per[brick].append(ratio)
            rows.append({"brick": brick, "aperture": k, "ra": f"{ra:.4f}", "dec": f"{dec:.4f}", "stars": n_all, "stars_22_27": n_sel,
                         "frame": f"{pred_total:.0f}", "ratio": f"{ratio:.3f}", "kept": kept})
    out = classify(per, m["criteria"])
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    print(buf.getvalue())
    print({b: (round(float(np.median(r)), 3), len(r)) for b, r in per.items()})
    print("outcome of the prediction:", out)
    if "--write" in argv:
        with open(RESULT, "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
