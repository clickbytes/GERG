"""I-0010 (Q-0011): the stars of one PHAT brick in an aperture of 81 arcseconds against what the frame of I-0008 predicts.

Usage: python analysis/q0011/compare.py [--write]
Needs external/phat/b15_st.fits (analysis/q0011/manifest.json names it; data/inputs.tsv has its checksum).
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
sys.path.insert(0, os.path.join(ROOT, "analysis", "q0011"))
import fitsmin as F  # noqa: E402

_spec = importlib.util.spec_from_file_location("sol_scene", os.path.join(ROOT, "simulations", "sol_at_m31", "scene.py"))
scene = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scene)
_spec9 = importlib.util.spec_from_file_location("q0009_run", os.path.join(ROOT, "analysis", "q0009", "run.py"))
q9 = importlib.util.module_from_spec(_spec9)
_spec9.loader.exec_module(q9)

CAT = os.path.join(ROOT, "external", "phat", "b15_st.fits")
RESULT = os.path.join(ROOT, "analysis", "results", "q0011.csv")
MANIFEST = os.path.join(ROOT, "analysis", "q0011", "manifest.json")
EDGES = np.arange(22.0, 29.0, 1.0)
NL = chr(10)


def load_columns(path, names, chunk_rows=500000):
    """Columns of the first table of a file, read in chunks (the file is 1.5 GB)."""
    with open(path, "rb") as f:
        head = f.read(2880 * 200)
        cards, dt, off = F.first_table(head)
        n = int(cards["NAXIS2"])
        out = {k: [] for k in names}
        f.seek(off)
        left = n
        while left > 0:
            m = min(chunk_rows, left)
            t = np.frombuffer(f.read(m * dt.itemsize), dtype=dt)
            for k in names:
                col = t[k]
                out[k].append(np.array(col == b"T", dtype=float) if col.dtype.kind == "S" else np.array(col, dtype=float))
            left -= m
    return {k: np.concatenate(v) for k, v in out.items()}


def aperture(ra, dec, ra0, dec0, diameter_arcsec):
    x = (ra - ra0) * math.cos(math.radians(dec0)) * 3600.0
    y = (dec - dec0) * 3600.0
    return np.hypot(x, y) <= diameter_arcsec / 2.0


def counts_per_bin(mag, mask):
    return np.histogram(mag[mask & np.isfinite(mag)], bins=EDGES)[0]


def frame(m):
    inst, disc = m["_instrument"], m["_disc"]
    lf = q9.truth("reference")
    world = {"h_kpc": 0.77, "dust_height_over_star_height": 1.0, "radial_gradient": False}
    return scene.apparent_counts(lf, q9.BIN_LO, world, 77.0, q9.KAPPA_SOL, 27.7, inst, disc, EDGES)


def outcome(total_ratio, holds=(0.5, 2.0)):
    return 1 if holds[0] <= total_ratio <= holds[1] else (2 if total_ratio < holds[0] else 3)


def main(argv):
    m = json.load(open(MANIFEST, encoding="utf-8"))
    m9 = q9.load()
    m["_instrument"], m["_disc"] = m9["instrument"], {**m9["disc_world"]}
    cols = load_columns(CAT, ["ra", "dec", "f475w_vega"])
    ra0, dec0 = float(np.median(cols["ra"])), float(np.median(cols["dec"]))
    sel = aperture(cols["ra"], cols["dec"], ra0, dec0, m9["instrument"]["aperture_arcsec"])
    real = counts_per_bin(cols["f475w_vega"], sel)
    pred = frame(m)
    rows = [{"mag_lo": float(EDGES[i]), "mag_hi": float(EDGES[i + 1]), "real": int(real[i]), "frame": f"{pred[i]:.0f}",
             "ratio": f"{real[i] / pred[i]:.3f}" if pred[i] > 0 else ""} for i in range(len(real))]
    keep = EDGES[1:] <= 27.7 + 1e-9
    tr = real[keep].sum() / pred[keep].sum()
    rows.append({"mag_lo": "total", "mag_hi": "22 to 27", "real": int(real[keep].sum()), "frame": f"{pred[keep].sum():.0f}", "ratio": f"{tr:.3f}"})
    area = math.pi * (m9["instrument"]["aperture_arcsec"] / 2.0) ** 2
    rows.append({"mag_lo": "centre", "mag_hi": f"{ra0:.5f} {dec0:.5f}", "real": int(sel.sum()), "frame": "", "ratio": f"surface density {sel.sum() / area:.1f} per arcsec2"})
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    print(buf.getvalue())
    print("outcome of the prediction:", outcome(tr))
    if "--write" in argv:
        with open(RESULT, "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
