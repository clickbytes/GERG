"""I-0026 (Q-0027): one- or two-Gaussian decomposition of the aperture spectra of the footprint cells, and the tilted-ring posterior of I-0023 with the centre of the disc component.

Usage: python analysis/q0027/run.py [--write] [--cube PATH]
Uses analysis/q0023, q0024, q0026 as modules; needs the cube, the maps and analysis/results/q0024*.csv.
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


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


Q23 = load("q0023_run", "analysis/q0023/run.py")
R24 = load("q0024_run", "analysis/q0024/run.py")
R26 = load("q0026_run", "analysis/q0026/run.py")
FRED = load("q0014_fred", "analysis/q0014/fred.py")
MANIFEST = os.path.join(HERE, "manifest.json")
RES = os.path.join(ROOT, "analysis", "results")
NL = chr(10)
VEL = R26.VEL


def gauss(p, k):
    a, c, w = math.exp(p[3 * k]), p[3 * k + 1], 4.0 + 56.0 / (1.0 + math.exp(-p[3 * k + 2]))
    return a * np.exp(-0.5 * ((VEL - c) / w) ** 2)


def unpack(p, n):
    return [(math.exp(p[3 * k]), p[3 * k + 1], 4.0 + 56.0 / (1.0 + math.exp(-p[3 * k + 2]))) for k in range(n)]


def chi2(p, s, sig, n):
    m = sum(gauss(p, k) for k in range(n))
    return float(np.sum(((s - m) / sig) ** 2))


def start(a, c, w=15.0):
    return [math.log(max(a, 1e-3)), c, -math.log(56.0 / (w - 4.0) - 1.0)]


def fit(s, sig, n):
    s = np.where(np.isfinite(s), s, 0.0)
    k0 = int(np.argmax(s))
    peak, v0 = float(s[k0]), float(VEL[k0])
    others = [k for k in range(1, len(s) - 1) if k != k0 and s[k] > s[k - 1] and s[k] >= s[k + 1] and abs(VEL[k] - v0) >= 25.0]
    k1 = max(others, key=lambda j: s[j]) if others else int(np.argmin(np.abs(VEL + 2.0)))
    starts = [start(peak, v0)] if n == 1 else [start(peak, v0) + start(0.3 * peak, float(VEL[k1])), start(peak, v0) + start(0.3 * peak, -2.0)]
    best = None
    for x0 in starts:
        p, v = FRED.nelder_mead(lambda q: chi2(q, s, sig, n), x0, [0.5, 8.0, 0.5] * n)
        if best is None or v < best[1]:
            best = (p, v)
    return best


def bic(c2, k):
    return c2 + k * math.log(len(VEL))


def classify(rows, crit):
    usable = [r for r in rows if r["usable"]]
    share = float(np.mean([r["consistent"] for r in usable]))
    patch = [r for r in usable if r["group"] == "patch"]
    n_bad = sum(1 for r in patch if not r["consistent"])
    if share >= crit["consistent_min_share"] and n_bad <= 2:
        return 1, share, n_bad
    if share < crit["consistent_min_share"] and n_bad >= crit["patch_inconsistent_min"]:
        return 2, share, n_bad
    return 3, share, n_bad


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    path = argv[argv.index("--cube") + 1] if "--cube" in argv else R26.CUBE
    cube = np.memmap(path, dtype=">f8", mode="r", offset=R26.HEADER, shape=(R26.NCH, R26.NY, R26.NX))
    mom1, cards = Q23.read_image(os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits"))
    sky = Q23.Sky(cards)
    with open(os.path.join(RES, "q0024.csv"), encoding="utf-8") as f:
        cells = list(csv.DictReader(f))
    with open(os.path.join(RES, "q0024_rings.csv"), encoding="utf-8") as f:
        rings = [r for r in csv.DictReader(f) if r["position_angle"] != ""]
    sigma_v = 10.93
    strongest = "--rule" in argv and argv[argv.index("--rule") + 1] == "strongest"
    prior = np.log(H.prior_z(0.3))[None, :]
    rows = []
    for c in cells:
        ra, dec = float(c["ra"]), float(c["dec"])
        x, y = sky.to_pixel(ra, dec)
        s = R26.aperture_spectrum(cube, float(x), float(y), Q23.APERTURE / sky.pix_arcsec)
        sig = R26.noise(s)
        pa_, v1 = fit(s, sig, 1)
        pb_, v2 = fit(s, sig, 2)
        use_b = bic(v2, 6) < bic(v1, 3) - 10.0
        comps = unpack(pb_ if use_b else pa_, 2 if use_b else 1)
        x0f, y0f = Q23.plane_xy(ra, dec)
        k = R24.ring_index(math.hypot(x0f, y0f))
        patch = c["brick"] == "15" and c["ring"] == "10-11" and c["contains_stars_mean"] == "False"
        row = {"brick": c["brick"], "ra": c["ra"], "dec": c["dec"], "group": "patch" if patch else "other", "ring": c["ring"], "components": 2 if use_b else 1}
        if k is None:
            row.update({"usable": False})
            rows.append(row)
            continue
        r = rings[k]
        pa, inc, vv = float(r["position_angle"]), float(r["inclination"]), float(r["v_rot_km_s"])
        dxe, dye = R24.sky_offsets_kpc(x0f, y0f)
        v_model = R24.V_SYS + vv * float(R24.ring_cos(dxe, dye, pa, inc)) * math.sin(math.radians(inc))
        # the manifest rule: the component nearer to the model velocity; the post hoc rule of I-0026: the strongest component, which does not use the model
        disc = max(comps, key=lambda t: t[0]) if strongest else min(comps, key=lambda t: abs(t[1] - v_model))
        v_disc = disc[1]
        pa_r = math.radians(pa)
        major = float(dxe * math.sin(pa_r) + dye * math.cos(pa_r))
        near = float(-(dxe * math.cos(pa_r) - dye * math.sin(pa_r)))
        saved = H.rotation_model
        H.rotation_model = lambda rad, _v=vv: np.full_like(np.asarray(rad, dtype=float), _v)
        try:
            hc = H.Cell(major, near / math.cos(math.radians(inc)), inc)
        finally:
            H.rotation_model = saved
        sigma = math.hypot(sigma_v, 2.0)
        lv = H.loglik_velocity(hc, v_disc - R24.V_SYS, sigma)
        ls = H.loglik_fred(hc, float(c["f_red"]), 0.06)
        mv, sv, qv5, qv95 = H.summarise(prior + lv)
        ms, ss, _, _ = H.summarise(prior + ls)
        row.update({"usable": True, "v_disc": f"{v_disc:.1f}", "v_model": f"{v_model:.1f}", "strict_mom1": c["v_obs"], "centre_minus_mom1": f"{v_disc - float(c['v_obs']):.1f}",
                    "width_velocity": f"{float(sv[0]) / 0.3:.3f}", "width_stars": f"{float(ss[0]) / 0.3:.3f}", "stars_mean": f"{float(ms[0]):.3f}",
                    "consistent": bool(qv5[0] <= ms[0] <= qv95[0])})
        rows.append(row)
    out, share, n_bad = classify(rows, man["criteria"])
    usable = [r for r in rows if r["usable"]]
    b14 = [float(r["width_velocity"]) for r in usable if r["brick"] == "14"]
    b15 = [float(r["width_velocity"]) for r in usable if r["brick"] == "15"]
    summary = {"share_consistent": share, "patch_inconsistent": n_bad, "model_B_cells": sum(1 for r in rows if r["components"] == 2),
               "median_abs_centre_minus_mom1": float(np.median([abs(float(r["centre_minus_mom1"])) for r in usable])),
               "median_width_brick15": float(np.median(b15)), "median_width_brick14": float(np.median(b14))}
    text = csv_text(rows)
    print(text)
    print("outcome of the prediction:", out, summary)
    if "--write" in argv:
        with open(os.path.join(RES, "q0027_strongest.csv" if strongest else "q0027.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(text)


if __name__ == "__main__":
    main(sys.argv[1:])
