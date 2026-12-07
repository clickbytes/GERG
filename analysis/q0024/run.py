"""I-0023 (Q-0024): a tilted-ring model of the calibration ring of C-0061, and the cells of C-0062 re-done with it.

Usage: python analysis/q0024/run.py [--write] [--maps DIR]
Uses analysis/q0023/run.py as a module; needs external/lglbs (data/inputs.tsv).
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

_spec = importlib.util.spec_from_file_location("q0023_run", os.path.join(ROOT, "analysis", "q0023", "run.py"))
Q = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(Q)
MANIFEST = os.path.join(HERE, "manifest.json")
RES = os.path.join(ROOT, "analysis", "results")
NL = chr(10)
V_SYS = -310.45  # C-0061
PA0 = math.radians(Q.PA)
RING_EDGES = [8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0]
PA_GRID = np.arange(20.0, 60.5, 1.0)
INC_GRID = np.arange(60.0, 90.5, 1.0)


def sky_offsets_kpc(x0, y0):
    """East and north offsets (kpc) of a point from its position in the plane at the fixed geometry (the inverse of Q.plane_xy)."""
    major = np.asarray(x0)
    near = np.asarray(y0) * math.cos(math.radians(Q.INC))
    return major * math.sin(PA0) - near * math.cos(PA0), major * math.cos(PA0) + near * math.sin(PA0)


def ring_cos(dx, dy, pa_deg, inc_deg):
    pa = math.radians(pa_deg)
    a = dx * math.sin(pa) + dy * math.cos(pa)
    b = -dx * math.cos(pa) + dy * math.sin(pa)
    return a / np.maximum(np.sqrt(a * a + (b / math.cos(math.radians(inc_deg))) ** 2), 1e-9)


def fit_ring(dx, dy, v):
    """The pair (position angle, inclination) with the lowest sum of squares; V by least squares for each pair."""
    y = v - V_SYS
    best = None
    for pa in PA_GRID:
        for inc in INC_GRID:
            m = ring_cos(dx, dy, pa, inc) * math.sin(math.radians(inc))
            vv = float((m * y).sum() / max((m * m).sum(), 1e-12))
            ss = float(((y - vv * m) ** 2).sum())
            if best is None or ss < best[0]:
                best = (ss, float(pa), float(inc), vv)
    return best[1], best[2], best[3]


def ring_index(r):
    for k in range(len(RING_EDGES) - 1):
        if RING_EDGES[k] <= r < RING_EDGES[k + 1]:
            return k
    return None


def classify(rows, crit, sigma_ratio):
    usable = [r for r in rows if r["usable"]]
    if len(usable) < crit["min_usable_cells"]:
        return 4
    if float(np.mean([r["contains_stars_mean"] for r in usable])) < crit["consistent_min_share"]:
        return 3
    return 1 if sigma_ratio < crit["sigma_ratio_lower"] else 2


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    man0 = json.load(open(Q.MANIFEST, encoding="utf-8"))
    man0["criteria"].setdefault("calibration_distance_arcsec", 600.0)
    maps = argv[argv.index("--maps") + 1] if "--maps" in argv else os.path.join(ROOT, "external", "lglbs")
    mom1, cards = Q.read_image(os.path.join(maps, "m31_mom1.fits"))
    emom1, _ = Q.read_image(os.path.join(maps, "m31_emom1.fits"))
    mom0, _ = Q.read_image(os.path.join(maps, "m31_mom0.fits"))
    mom2, _ = Q.read_image(os.path.join(maps, "m31_mom2.fits"))
    sky = Q.Sky(cards)
    ref = Q.eligible_cells()
    cal = Q.calibration_cells(sky, mom1, emom1, mom0, ref, man0)
    dx, dy = sky_offsets_kpc(cal[:, 0], cal[:, 1])
    rr = np.hypot(cal[:, 0], cal[:, 1])
    kk = np.array([-1 if ring_index(r) is None else ring_index(r) for r in rr])
    rings, resid = [], np.full(len(cal), np.nan)
    for k in range(len(RING_EDGES) - 1):
        m = kk == k
        pa, inc, vv = fit_ring(dx[m], dy[m], cal[m, 2])
        resid[m] = cal[m, 2] - V_SYS - vv * ring_cos(dx[m], dy[m], pa, inc) * math.sin(math.radians(inc))
        rings.append({"ring_kpc": f"{RING_EDGES[k]:.0f}-{RING_EDGES[k + 1]:.0f}", "cells": int(m.sum()), "position_angle": f"{pa:.0f}", "inclination": f"{inc:.0f}", "v_rot_km_s": f"{vv:.1f}",
                      "residual_sd": f"{np.nanstd(resid[m]):.2f}"})
    ok = np.isfinite(resid)
    sigma_v = max(float(1.4826 * np.median(np.abs(resid[ok] - np.median(resid[ok])))), 8.0)
    ratio = sigma_v / 13.77
    prior = np.log(H.prior_z(0.3))[None, :]
    rows, foot_res, mom2_foot = [], [], []
    for cell in ref:
        x, y = sky.to_pixel(cell["ra"], cell["dec"])
        s = Q.aperture_stats(mom1, emom1, mom0, float(x), float(y), Q.APERTURE / sky.pix_arcsec)
        x0f, y0f = Q.plane_xy(cell["ra"], cell["dec"])
        k = ring_index(math.hypot(x0f, y0f))
        row = {"brick": cell["brick"], "ra": f"{cell['ra']:.4f}", "dec": f"{cell['dec']:.4f}", "f_red": f"{cell['f_red']:.3f}"}
        if s is None or s[1] < 0.5 or k is None:
            row.update({"usable": False, "ring": "", "v_obs": "", "width_velocity": "", "width_stars": "", "width_both": "", "stars_mean": "", "contains_stars_mean": ""})
            rows.append(row)
            continue
        r = rings[k]
        pa, inc, vv = float(r["position_angle"]), float(r["inclination"]), float(r["v_rot_km_s"])
        dxe, dye = sky_offsets_kpc(x0f, y0f)
        pa_r = math.radians(pa)
        major = float(dxe * math.sin(pa_r) + dye * math.cos(pa_r))
        near = float(-(dxe * math.cos(pa_r) - dye * math.sin(pa_r)))
        x0, y0 = major, near / math.cos(math.radians(inc))
        foot_res.append(s[0] - V_SYS - vv * float(ring_cos(dxe, dye, pa, inc)) * math.sin(math.radians(inc)))
        px, py = sky.to_pixel(cell["ra"], cell["dec"])
        s2 = Q.aperture_stats(mom2, emom1, mom0, float(px), float(py), Q.APERTURE / sky.pix_arcsec)
        mom2_foot.append(s2[0] if s2 else float("nan"))
        e = 0.0 if not np.isfinite(s[2]) else s[2]
        sigma = math.hypot(sigma_v, e)
        saved = H.rotation_model
        H.rotation_model = lambda rad, _v=vv: np.full_like(np.asarray(rad, dtype=float), _v)
        try:
            hc = H.Cell(x0, y0, inc)
        finally:
            H.rotation_model = saved
        lv = H.loglik_velocity(hc, s[0] - V_SYS, sigma)
        ls = H.loglik_fred(hc, cell["f_red"], 0.06)
        mv, sv, qv5, qv95 = H.summarise(prior + lv)
        ms, ss, _, _ = H.summarise(prior + ls)
        mb, sb, _, _ = H.summarise(prior + lv + ls)
        row.update({"usable": True, "ring": r["ring_kpc"], "v_obs": f"{s[0]:.1f}", "width_velocity": f"{float(sv[0]) / 0.3:.3f}", "width_stars": f"{float(ss[0]) / 0.3:.3f}",
                    "width_both": f"{float(sb[0]) / 0.3:.3f}", "stars_mean": f"{float(ms[0]):.3f}", "contains_stars_mean": bool(qv5[0] <= ms[0] <= qv95[0])})
        rows.append(row)
    out = classify(rows, man["criteria"], ratio)
    mom2_cal = float(np.nanmedian([Q.aperture_stats(mom2, emom1, mom0, *[float(c) for c in sky.to_pixel(
        Q.CENTRE[0] + float(dx[i]) / (Q.KPC_PER_ARCSEC * 3600.0 * math.cos(math.radians(Q.CENTRE[1]))), Q.CENTRE[1] + float(dy[i]) / (Q.KPC_PER_ARCSEC * 3600.0))],
        Q.APERTURE / sky.pix_arcsec)[0] if True else float("nan") for i in range(0, len(cal), 20)]))
    summary = [{"key": "sigma_v_tilted_km_s", "value": f"{sigma_v:.2f}"}, {"key": "ratio_to_13.77", "value": f"{ratio:.3f}"},
               {"key": "footprint_residual_median_abs_km_s", "value": f"{float(np.median(np.abs(foot_res))):.2f}"},
               {"key": "footprint_residual_sd_km_s", "value": f"{float(np.std(foot_res)):.2f}"},
               {"key": "mom2_median_footprint_km_s", "value": f"{float(np.nanmedian(mom2_foot)):.2f}"},
               {"key": "mom2_median_calibration_sample_km_s", "value": f"{mom2_cal:.2f}"}]
    for b in (15, 14):
        w = [float(r["width_velocity"]) for r in rows if r["usable"] and r["brick"] == b]
        summary.append({"key": f"median_width_velocity_brick{b}", "value": f"{float(np.median(w)):.3f}" if w else ""})
    summary.append({"key": "share_consistent", "value": f"{float(np.mean([r['contains_stars_mean'] for r in rows if r['usable']])):.3f}"})
    print(csv_text(rings))
    print(csv_text(summary))
    print("outcome of the prediction:", out)
    if "--write" in argv:
        for name, rr_ in (("q0024.csv", rows), ("q0024_rings.csv", rings + [{"ring_kpc": s_["key"], "cells": s_["value"], "position_angle": "", "inclination": "", "v_rot_km_s": "", "residual_sd": ""} for s_ in summary])):
            with open(os.path.join(RES, name), "w", encoding="utf-8", newline="") as f:
                f.write(csv_text(rr_))


if __name__ == "__main__":
    main(sys.argv[1:])
