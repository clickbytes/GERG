"""I-0030 (Q-0029): does the ranking of regions of a synthetic galaxy by similarity to a reference survive inclination, beam and dust?

Usage: python analysis/q0031/run.py [--write] [--draws N]
Parameters are those of analysis/q0031/manifest.json. Two choices were made when the script was written and are disclosed in I-0030:
the stellar-age feature is a positive lognormal (exp(0.4 f)) so that dimming it is meaningful, and the inclination is applied in the galaxy
plane: a circular beam on the sky is a Gaussian elongated by 1/cos i along y in the plane, and the extinction is exp(-tau/cos i). This equals
the compression of the y axis by cos i followed by a circular beam, for an observer that knows the inclination.
"""
import csv
import io
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "src"))
from gerg.window import Blur, Extinction, rank_correlation  # noqa: E402

N, PIX, BLOCK = 64, 0.5, 8
INCLINATIONS = (0, 30, 60, 77)
BEAMS = (0.0, 1.0, 3.0)
REF = (4, 6)
NL = chr(10)
FEATURES = ("gas", "metallicity", "dust", "age")


def smooth_field(rng, sigma_kpc=2.0):
    white = rng.standard_normal((N, N))
    k = np.fft.fftfreq(N, d=PIX)
    kk = k[:, None] ** 2 + k[None, :] ** 2
    f = np.fft.ifft2(np.fft.fft2(white) * np.exp(-2.0 * (math.pi * sigma_kpc) ** 2 * kk)).real
    return f / f.std()


def galaxy(draw):
    rng = np.random.default_rng(1000 + draw)
    f1, f2, f3 = (smooth_field(rng) for _ in range(3))
    c = (np.arange(N) - (N - 1) / 2.0) * PIX
    r = np.hypot(c[:, None], c[None, :])
    gas = np.exp(-r / 4.0) * np.exp(0.5 * f1)
    z = -0.06 * r + 0.2 * f2
    dust = gas * 10.0 ** z
    age = np.exp(0.4 * f3)
    return {"gas": gas, "metallicity": z, "dust": dust, "age": age}


def observe(maps, inc_deg, beam_kpc, extinction):
    cosi = math.cos(math.radians(inc_deg))
    out = dict(maps)
    if extinction:
        tau = 0.5 * maps["dust"] / np.median(maps["dust"])
        out["age"] = Extinction(tau / cosi).forward(maps["age"])
    if beam_kpc > 0.0:
        s = beam_kpc / 2.355 / PIX
        bx, by = Blur(s), Blur(s / cosi)
        norm = by.forward(bx.forward(np.ones((N, N))).T).T
        for k in out:
            out[k] = by.forward(bx.forward(out[k]).T).T / norm
    return out


def region_vectors(maps):
    cols = []
    for k in FEATURES:
        m = maps[k].reshape(N // BLOCK, BLOCK, N // BLOCK, BLOCK).mean(axis=(1, 3)).ravel()
        cols.append((m - m.mean()) / m.std())
    return np.stack(cols, axis=1)


def similarity(vec):
    ref = REF[0] * (N // BLOCK) + REF[1]
    d = np.linalg.norm(vec - vec[ref], axis=1)
    keep = np.arange(len(d)) != ref
    return -d[keep]


def run(draws):
    rows = []
    cache = [galaxy(d) for d in range(draws)]
    truth = [similarity(region_vectors(g)) for g in cache]
    for inc in INCLINATIONS:
        for beam in BEAMS:
            for ext in (False, True):
                rho = np.array([rank_correlation(truth[d], similarity(region_vectors(observe(g, inc, beam, ext)))) for d, g in enumerate(cache)])
                rows.append({"inclination_deg": inc, "beam_fwhm_kpc": beam, "extinction": ext, "draws": draws, "mean": f"{rho.mean():.4f}",
                             "p05": f"{np.percentile(rho, 5):.4f}", "p95": f"{np.percentile(rho, 95):.4f}", "share_below_0.8": f"{(rho < 0.8).mean():.3f}"})
    return rows


def breaking(rows):
    out = {}
    for beam in BEAMS:
        for ext in (False, True):
            hit = [r["inclination_deg"] for r in rows if r["beam_fwhm_kpc"] == beam and r["extinction"] == ext and float(r["mean"]) < 0.8]
            out[(beam, ext)] = min(hit) if hit else None
    return out


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv):
    draws = int(argv[argv.index("--draws") + 1]) if "--draws" in argv else 200
    rows = run(draws)
    for r in rows:
        print("inc %2d beam %.1f ext %-5s mean %s  [%s, %s]  below0.8 %s" % (r["inclination_deg"], r["beam_fwhm_kpc"], r["extinction"], r["mean"], r["p05"], r["p95"], r["share_below_0.8"]))
    print("breaking level (smallest inclination with mean below 0.8):", breaking(rows))
    if "--write" in argv:
        with open(os.path.join(ROOT, "analysis", "results", "q0031.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(csv_text(rows))


if __name__ == "__main__":
    main(sys.argv[1:])
