"""I-0025 (Q-0026): the aperture-mean line profiles of the LGLBS cube of M31 in the 45 footprint cells; the patch of brick 15 at 10 to 11 kpc against the others.

Usage: python analysis/q0026/run.py [--write] [--cube PATH]
Needs the cube (data/inputs.tsv; $LGLBS_CUBE, else D:/Git/data/lglbs_cube/m31_hilores.fits) and analysis/results/q0024.csv.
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
_spec = importlib.util.spec_from_file_location("q0023_run", os.path.join(ROOT, "analysis", "q0023", "run.py"))
Q = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(Q)
MANIFEST = os.path.join(HERE, "manifest.json")
RES = os.path.join(ROOT, "analysis", "results")
NL = chr(10)
CUBE = os.environ.get("LGLBS_CUBE") or next(
    (p for p in ("D:/Git/data/lglbs_cube/m31_hilores.fits", "D:/Git/lglbs_cube/m31_hilores.fits") if os.path.exists(p)),
    "D:/Git/data/lglbs_cube/m31_hilores.fits")
NCH, NY, NX = 170, 3640, 3129
V0, DV = 55.25270711222, -4.123801797053
VEL = V0 + DV * np.arange(NCH)
HEADER = 2 * 2880


def noise(s):
    q = s[VEL > 10.0]
    q = q[np.isfinite(q)]
    return float(1.4826 * np.median(np.abs(q - np.median(q))))


def peak_velocity(s):
    k = int(np.nanargmax(s))
    if 0 < k < len(s) - 1:
        a, b, c = s[k - 1], s[k], s[k + 1]
        den = a - 2 * b + c
        if den < 0:
            return float(VEL[k] + DV * 0.5 * (a - c) / den)
    return float(VEL[k])


def cube_mom1(s, sig):
    m = s > 3 * sig
    return float((s[m] * VEL[m]).sum() / s[m].sum()) if m.any() else float("nan")


def width(s, sig):
    m = s > 3 * sig
    if not m.any():
        return float("nan")
    mu = (s[m] * VEL[m]).sum() / s[m].sum()
    return float(math.sqrt((s[m] * (VEL[m] - mu) ** 2).sum() / s[m].sum()))


def second_component(s, sig):
    """True if a local maximum at least 25 km/s from the peak is at least max(5 sigma, 0.25 of the peak) with a minimum between below 0.8 of the lower maximum."""
    k0 = int(np.nanargmax(s))
    best = None
    for k in range(1, len(s) - 1):
        if k == k0 or not (s[k] > s[k - 1] and s[k] >= s[k + 1]):
            continue
        if abs(VEL[k] - VEL[k0]) < 25.0 or s[k] < max(5 * sig, 0.25 * s[k0]):
            continue
        lo, hi = sorted((k, k0))
        if s[lo:hi + 1].min() < 0.8 * min(s[k], s[k0]):
            if best is None or s[k] > s[best]:
                best = k
    return best is not None


def aperture_spectrum(cube, x, y, radius_pix):
    x0, y0 = int(round(x)), int(round(y))
    r = int(math.ceil(radius_pix))
    yy, xx = np.mgrid[y0 - r:y0 + r + 1, x0 - r:x0 + r + 1]
    inside = (xx - x) ** 2 + (yy - y) ** 2 <= radius_pix ** 2
    win = np.array(cube[:, y0 - r:y0 + r + 1, x0 - r:x0 + r + 1], dtype=float)
    win[:, ~inside] = np.nan
    with np.errstate(all="ignore"):
        return np.nanmean(win.reshape(NCH, -1), axis=1)


def second_component_at(s, sig):
    """The velocity and the height relative to the peak of the strongest second component by the definition above, or None (post hoc, I-0025)."""
    k0 = int(np.nanargmax(s))
    best = None
    for k in range(1, len(s) - 1):
        if k == k0 or not (s[k] > s[k - 1] and s[k] >= s[k + 1]):
            continue
        if abs(VEL[k] - VEL[k0]) < 25.0 or s[k] < max(5 * sig, 0.25 * s[k0]):
            continue
        lo, hi = sorted((k, k0))
        if s[lo:hi + 1].min() < 0.8 * min(s[k], s[k0]) and (best is None or s[k] > s[best]):
            best = k
    return None if best is None else (float(VEL[best]), float(s[best] / s[k0]))


def classify(rows, crit):
    patch = [r for r in rows if r["group"] == "patch"]
    others = [r for r in rows if r["group"] == "other"]
    sp = float(np.mean([r["second"] for r in patch])) if patch else 0.0
    so = float(np.mean([r["second"] for r in others])) if others else 0.0
    mp = float(np.median([r["shift"] for r in patch]))
    mo = float(np.median([r["shift"] for r in others]))
    n_patch = sum(1 for r in patch if r["second"])
    stats = {"patch_cells": len(patch), "patch_two_component": n_patch, "others_two_component_share": so, "patch_share": sp, "median_shift_patch": mp, "median_shift_others": mo}
    if n_patch >= crit["patch_min_two_component_cells"] and so <= crit["others_max_two_component_share"]:
        return 1, stats
    if abs(sp - so) <= crit["share_difference_equal"] and mp <= crit["shift_ratio_equal"] * max(mo, 1e-9):
        return 2, stats
    return 3, stats


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    path = argv[argv.index("--cube") + 1] if "--cube" in argv else CUBE
    cube = np.memmap(path, dtype=">f8", mode="r", offset=HEADER, shape=(NCH, NY, NX))
    mom1, cards = Q.read_image(os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits"))
    sky = Q.Sky(cards)
    with open(os.path.join(RES, "q0024.csv"), encoding="utf-8") as f:
        cells = list(csv.DictReader(f))
    rows, comp = [], []
    for c in cells:
        x, y = sky.to_pixel(float(c["ra"]), float(c["dec"]))
        s = aperture_spectrum(cube, float(x), float(y), Q.APERTURE / sky.pix_arcsec)
        sig = noise(s)
        pk, m1 = peak_velocity(s), cube_mom1(s, sig)
        sc = second_component_at(s, sig)
        comp.append({"brick": c["brick"], "ring": c["ring"], "ra": c["ra"], "dec": c["dec"], "peak_velocity": f"{pk:.0f}", "second_velocity": "" if sc is None else f"{sc[0]:.0f}",
                     "second_over_peak": "" if sc is None else f"{sc[1]:.2f}"})
        patch = c["brick"] == "15" and c["ring"] == "10-11" and c["contains_stars_mean"] == "False"
        rows.append({"brick": c["brick"], "ra": c["ra"], "dec": c["dec"], "group": "patch" if patch else "other", "noise_K": f"{sig:.4f}", "peak_K": f"{float(np.nanmax(s)):.3f}",
                     "peak_velocity": f"{pk:.1f}", "cube_mom1": f"{m1:.1f}", "shift": abs(pk - m1), "width": f"{width(s, sig):.1f}", "second": bool(second_component(s, sig))})
    out, stats = classify(rows, man["criteria"])
    for r in rows:
        r["shift"] = f"{r['shift']:.1f}"
    text = csv_text(rows)
    print(text)
    print("outcome of the prediction:", out, stats)
    if "--write" in argv:
        with open(os.path.join(RES, "q0026.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(text)
        with open(os.path.join(RES, "q0026_components.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(csv_text(comp))


if __name__ == "__main__":
    main(sys.argv[1:])
