"""I-0013 (Q-0014): the reddened fraction f_red of red giant stars in cells of a PHAT brick, and the geometric model it is compared with.

A cell holds red giant stars (F160W 19.5 to 21.5, both bands good stars). Their F110W-F160W colour relative to the ridge of the brick is modelled as
(1 - f) N(0, s0) + f (LogNormal(mu, sg) convolved with N(0, s0)): the unreddened stars in front of the dust and the reddened stars behind it.
Nothing here uses scipy: the minimiser is a small Nelder-Mead.

Usage: python analysis/q0014/fred.py BRICK [--write]
"""
import importlib.util
import math
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_spec = importlib.util.spec_from_file_location("q0011_cmp", os.path.join(ROOT, "analysis", "q0011", "compare.py"))
cmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cmp)

H_LO, H_HI = 19.5, 21.5
CELL_ARCSEC = 30.0
MIN_STARS = 600
M31 = {"ra": 10.6847, "dec": 41.2687, "pa": 37.7}
H_R, H_Z = 5.5, 0.77
DIST_KPC = 776.0
DELTA = np.linspace(0.005, 1.6, 240)


def load(brick):
    cols = cmp.load_columns(os.path.join(ROOT, "external", "phat", f"b{brick}_st.fits"),
                            ["ra", "dec", "f110w_vega", "f160w_vega", "f110w_gst", "f160w_gst"])
    j, h = cols["f110w_vega"], cols["f160w_vega"]
    ok = (cols["f110w_gst"] > 0) & (cols["f160w_gst"] > 0) & np.isfinite(j) & np.isfinite(h) & (h >= H_LO) & (h <= H_HI) & (j - h > 0.2) & (j - h < 3.0)
    return {"ra": cols["ra"][ok], "dec": cols["dec"][ok], "h": h[ok], "c": (j - h)[ok]}


def ridge(h, c):
    """Mode of the colour in bins of F160W, then a straight line: the unreddened red giant branch of the brick."""
    edges = np.arange(H_LO, H_HI + 0.01, 0.25)
    xs, ys = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        m = (h >= a) & (h < b) & (c > 0.6) & (c < 1.6)
        if m.sum() < 500:
            continue
        hist, e = np.histogram(c[m], bins=np.arange(0.6, 1.6, 0.02))
        xs.append((a + b) / 2)
        ys.append(e[np.argmax(hist)] + 0.01)
    k = np.polyfit(xs, ys, 1)
    return k


def nelder_mead(f, x0, step, iters=400):
    n = len(x0)
    pts = [np.array(x0, float)] + [np.array(x0, float) + step[i] * np.eye(n)[i] for i in range(n)]
    vals = [f(p) for p in pts]
    for _ in range(iters):
        o = np.argsort(vals)
        pts = [pts[i] for i in o]
        vals = [vals[i] for i in o]
        if abs(vals[-1] - vals[0]) < 1e-7:
            break
        cen = np.mean(pts[:-1], axis=0)
        xr = cen + (cen - pts[-1])
        fr = f(xr)
        if fr < vals[0]:
            xe = cen + 2 * (cen - pts[-1])
            fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = cen + 0.5 * (pts[-1] - cen)
            fc = f(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0]] + [pts[0] + 0.5 * (p - pts[0]) for p in pts[1:]]
                vals = [vals[0]] + [f(p) for p in pts[1:]]
    i = int(np.argmin(vals))
    return pts[i], vals[i]


BINS = np.arange(-0.4, 2.0, 0.025)
CEN = (BINS[:-1] + BINS[1:]) / 2


def mixture_pdf(f, mu, sg, s0):
    """Density on CEN of (1-f) N(0,s0) + f (LogNormal(mu,sg) conv N(0,s0)); mu is the log of the median reddening in colour."""
    g = np.exp(-0.5 * (CEN / s0) ** 2) / (s0 * math.sqrt(2 * math.pi))
    w = np.exp(-0.5 * ((np.log(DELTA) - mu) / sg) ** 2) / (DELTA * sg * math.sqrt(2 * math.pi))
    w = w / w.sum()
    red = np.zeros_like(CEN)
    for d, wi in zip(DELTA, w):
        red += wi * np.exp(-0.5 * ((CEN - d) / s0) ** 2) / (s0 * math.sqrt(2 * math.pi))
    return (1 - f) * g + f * red


def fit_cell(cr, s0):
    counts, _ = np.histogram(cr, bins=BINS)
    n = counts.sum()

    def nll(p):
        f = 1 / (1 + math.exp(-p[0]))
        mu, sg = p[1], 0.05 + math.exp(p[2])
        pdf = mixture_pdf(f, mu, sg, s0) * (BINS[1] - BINS[0])
        return -float(np.sum(counts * np.log(np.maximum(pdf, 1e-12))))

    best = None
    for f0 in (-1.0, 0.0, 1.0):
        for m0 in (math.log(0.15), math.log(0.4)):
            p, v = nelder_mead(nll, [f0, m0, math.log(0.4)], [0.8, 0.5, 0.5])
            if best is None or v < best[1]:
                best = (p, v)
    p, v = best
    return 1 / (1 + math.exp(-p[0])), math.exp(p[1]), 0.05 + math.exp(p[2]), int(n)


def unreddened_width(cr):
    """Robust width of the unreddened side of the colour distribution: half the interval of the 16th and 50th percentile, doubled."""
    left = cr[cr < np.median(cr)]
    return float(1.4826 * np.median(np.abs(left - np.median(left))))


def f_red_model(x_arcsec_major, y_arcsec_minor_near, h_r=H_R, h_z=H_Z, incl_deg=77.0):
    """Fraction of stars behind the midplane along the line of sight of a thick exponential disc and a thin dust midplane.
    x: sky offset from the centre along the major axis (arcsec, positive towards the position angle), y: along the minor axis towards the near side."""
    i = math.radians(incl_deg)
    kpc = DIST_KPC * math.pi / 180.0 / 3600.0
    x0 = x_arcsec_major * kpc
    y0 = y_arcsec_minor_near * kpc / math.cos(i)
    s = np.linspace(-40.0, 40.0, 160001) / 1.0
    rho = np.exp(-np.sqrt(x0 ** 2 + (y0 + s * math.sin(i)) ** 2) / h_r) * np.exp(-np.abs(s) * math.cos(i) / h_z)
    return float(rho[s < 0].sum() / rho.sum())


def sky_offsets(ra, dec):
    """Arcsec offsets from the centre of M31 along the major axis (towards PA) and along the minor axis towards the near side (PA minus 90)."""
    dx = (ra - M31["ra"]) * math.cos(math.radians(M31["dec"])) * 3600.0
    dy = (dec - M31["dec"]) * 3600.0
    pa = math.radians(M31["pa"])
    major = dx * math.sin(pa) + dy * math.cos(pa)
    near = -(dx * math.cos(pa) - dy * math.sin(pa))
    return major, near


def cells(d):
    ra0, dec0 = float(np.median(d["ra"])), float(np.median(d["dec"]))
    x = (d["ra"] - ra0) * math.cos(math.radians(dec0)) * 3600.0
    y = (d["dec"] - dec0) * 3600.0
    ix, iy = np.floor(x / CELL_ARCSEC).astype(int), np.floor(y / CELL_ARCSEC).astype(int)
    key = ix * 100000 + iy
    out = []
    for k in np.unique(key):
        m = key == k
        if m.sum() >= MIN_STARS:
            out.append((float(np.mean(d["ra"][m])), float(np.mean(d["dec"][m])), m))
    return out


def run(brick):
    d = load(brick)
    k = ridge(d["h"], d["c"])
    cr = d["c"] - np.polyval(k, d["h"])
    cl = cells(d)
    # the width of the unreddened component: from the cell with the narrowest left side
    widths = sorted(unreddened_width(cr[m]) for _, _, m in cl)
    s0 = widths[len(widths) // 10]
    rows = []
    for ra, dec, m in cl:
        f, med, sg, n = fit_cell(cr[m], s0)
        major, near = sky_offsets(ra, dec)
        rows.append({"brick": brick, "ra": f"{ra:.4f}", "dec": f"{dec:.4f}", "stars": n, "f_red": f"{f:.3f}", "median_reddening": f"{med:.3f}",
                     "sigma_ln": f"{sg:.2f}", "major_arcsec": f"{major:.0f}", "near_arcsec": f"{near:.0f}", "f_model": f"{f_red_model(major, near):.3f}"})
    return rows, k, s0


if __name__ == "__main__":
    rows, k, s0 = run(sys.argv[1])
    for r in rows:
        print(r)
    print("ridge", k, "s0", s0)
