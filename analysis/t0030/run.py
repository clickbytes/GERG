"""T-0030: which of the two HI components near PHAT brick 14 (about -95 and -140 km/s) is the disc line? A 7 by 7 grid of aperture spectra of the LGLBS cube.

Usage: python analysis/t0030/run.py [--write] [--cube PATH]
Needs the cube (data/inputs.tsv) and analysis/results/q0024*.csv; the definitions are in analysis/t0030/manifest.json. The two velocity windows that
assign a fitted component to the component 'near -95' (-120 to -60 km/s) and 'near -140' (-180 to -120 km/s) were chosen when this script was written.
"""
import csv
import importlib.util
import io
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "src"))


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


Q27 = load("q0027_run", "analysis/q0027/run.py")
Q23, R24, R26 = Q27.Q23, Q27.R24, Q27.R26
RES = os.path.join(ROOT, "analysis", "results")
NL = chr(10)
CENTRE = (11.3615, 41.7380)
STEP, RADIUS, HALF = 60.0, 45.0, 3
WINDOWS = {"near_-95": (-120.0, -60.0), "near_-140": (-180.0, -120.0)}
TOLERANCE, MIN_USED_SHARE, MIN_PRESENT_SHARE, COHERENT_SHARE, COHERENT_STEP = 15.0, 0.8, 0.5, 0.25, 10.0


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def model_velocity(ra, dec, rings):
    x0, y0 = Q23.plane_xy(ra, dec)
    k = R24.ring_index(math.hypot(x0, y0))
    if k is None:
        return None
    r = rings[k]
    pa, inc, vv = float(r["position_angle"]), float(r["inclination"]), float(r["v_rot_km_s"])
    dxe, dye = R24.sky_offsets_kpc(x0, y0)
    return R24.V_SYS + vv * float(R24.ring_cos(dxe, dye, pa, inc)) * math.sin(math.radians(inc))


def components(s, sig):
    pa, v1 = Q27.fit(s, sig, 1)
    pb, v2 = Q27.fit(s, sig, 2)
    use_b = Q27.bic(v2, 6) < Q27.bic(v1, 3) - 10.0
    comps = Q27.unpack(pb if use_b else pa, 2 if use_b else 1)
    return [c for c in comps if c[0] >= 5.0 * sig]


def scan(cube, mom1_cards):
    sky = Q23.Sky(mom1_cards)
    with open(os.path.join(RES, "q0024_rings.csv"), encoding="utf-8") as f:
        rings = [r for r in csv.DictReader(f) if r["position_angle"] != ""]
    rows = []
    cosd = math.cos(math.radians(CENTRE[1]))
    for j in range(-HALF, HALF + 1):
        for i in range(-HALF, HALF + 1):
            ra, dec = CENTRE[0] + i * STEP / 3600.0 / cosd, CENTRE[1] + j * STEP / 3600.0
            vm = model_velocity(ra, dec, rings)
            row = {"i": i, "j": j, "ra": f"{ra:.4f}", "dec": f"{dec:.4f}", "v_model": "" if vm is None else f"{vm:.1f}", "used": vm is not None}
            for name in WINDOWS:
                row[name] = ""
            if vm is not None:
                x, y = sky.to_pixel(ra, dec)
                s = R26.aperture_spectrum(cube, float(x), float(y), RADIUS / sky.pix_arcsec)
                for amp, c, w in components(s, R26.noise(s)):
                    for name, (lo, hi) in WINDOWS.items():
                        if lo <= c < hi or (name == "near_-95" and c == hi):
                            row[name] = f"{c:.1f}"
            rows.append(row)
    return rows


def summarise(rows):
    used = [r for r in rows if r["used"]]
    index = {(r["i"], r["j"]): r for r in rows}
    out = []
    flags = {}
    for name in WINDOWS:
        present = [r for r in used if r[name] != ""]
        near = [abs(float(r[name]) - float(r["v_model"])) < TOLERANCE for r in present]
        steps = []
        for r in present:
            for di, dj in ((1, 0), (0, 1)):
                n = index.get((r["i"] + di, r["j"] + dj))
                if n is not None and n["used"] and n[name] != "":
                    steps.append(abs(float(r[name]) - float(n[name])))
        share_present = len(present) / len(used)
        share_near = sum(near) / len(near) if near else 0.0
        step = float(np.median(steps)) if steps else float("nan")
        disc = share_present >= MIN_PRESENT_SHARE and share_near >= MIN_USED_SHARE
        coherent = (not disc) and share_present >= COHERENT_SHARE and steps != [] and step < COHERENT_STEP
        flags[name] = (disc, coherent)
        mean_off = float(np.mean([float(r[name]) - float(r["v_model"]) for r in present])) if present else float("nan")
        out.append({"component": name, "used_apertures": len(used), "present": len(present), "share_present": f"{share_present:.2f}", "share_within_15_of_model": f"{share_near:.2f}",
                    "mean_offset_from_model_km_s": f"{mean_off:.1f}", "median_neighbour_step_km_s": f"{step:.1f}", "disc_line": disc, "coherent_structure": coherent})
    a, b = flags["near_-95"], flags["near_-140"]
    if a[0] and b[0]:
        outcome = 4
    elif not a[0] and not b[0]:
        outcome = 3
    else:
        other = b if a[0] else a
        outcome = 1 if other[1] else 2
    return out, outcome


def main(argv):
    path = argv[argv.index("--cube") + 1] if "--cube" in argv else R26.CUBE
    cube = np.memmap(path, dtype=">f8", mode="r", offset=R26.HEADER, shape=(R26.NCH, R26.NY, R26.NX))
    _, cards = Q23.read_image(os.path.join(ROOT, "external", "lglbs", "m31_mom1.fits"))
    rows = scan(cube, cards)
    summary, outcome = summarise(rows)
    for r in summary:
        print(r)
    print("outcome:", outcome)
    if "--write" in argv:
        with open(os.path.join(RES, "t0030.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(csv_text(rows))
        with open(os.path.join(RES, "t0030_summary.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(csv_text(summary))


if __name__ == "__main__":
    main(sys.argv[1:])
