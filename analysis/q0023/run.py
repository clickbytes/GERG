"""I-0022 (Q-0023): the real HI of M31 (LGLBS strict first-moment map) in the cells of PHAT bricks 15 and 14 that carry reddening.

Usage: python analysis/q0023/run.py [--write] [--maps DIR]
Needs external/lglbs/m31_{mom0,mom1,emom1}.fits (data/inputs.tsv has their checksums) and the tables of I-0013 and I-0016.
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

MANIFEST = os.path.join(HERE, "manifest.json")
RES = os.path.join(ROOT, "analysis", "results")
NL = chr(10)
CENTRE = (10.6847, 41.2687)
PA, INC, DIST = 37.7, 77.0, 776.0
KPC_PER_ARCSEC = DIST * math.pi / 648000.0
APERTURE = 15.0  # arcsec, radius of the circle of a cell
CELL = 30.0


def read_image(path):
    """A 2D float32 FITS image: the array (NAXIS2, NAXIS1) and the header cards as a dict."""
    with open(path, "rb") as f:
        cards, n = {}, 0
        while True:
            block = f.read(2880)
            n += 1
            end = False
            for i in range(0, 2880, 80):
                c = block[i:i + 80].decode("latin1")
                if c.startswith("END"):
                    end = True
                    break
                if "=" in c[:10]:
                    k, v = c.split("=", 1)
                    cards[k.strip()] = v.split("/")[0].strip().strip("'").strip()
            if end:
                break
        nx, ny = int(cards["NAXIS1"]), int(cards["NAXIS2"])
        data = np.frombuffer(f.read(nx * ny * 4), dtype=">f4").reshape(ny, nx).astype(float)
    return data, cards


class Sky:
    """Pixel position of a point on the sky for a SIN projection (the maps are SIN)."""

    def __init__(self, cards):
        self.a0, self.d0 = math.radians(float(cards["CRVAL1"])), math.radians(float(cards["CRVAL2"]))
        self.cx, self.cy = float(cards["CRPIX1"]), float(cards["CRPIX2"])
        self.dx, self.dy = math.radians(float(cards["CDELT1"])), math.radians(float(cards["CDELT2"]))
        self.pix_arcsec = abs(float(cards["CDELT2"])) * 3600.0

    def to_pixel(self, ra, dec):
        a, d = np.radians(ra), np.radians(dec)
        l = np.cos(d) * np.sin(a - self.a0)
        m = np.sin(d) * math.cos(self.d0) - np.cos(d) * math.sin(self.d0) * np.cos(a - self.a0)
        return self.cx - 1.0 + l / self.dx, self.cy - 1.0 + m / self.dy  # zero-based (x, y)


def aperture_stats(img, err, mom0, x, y, radius_pix):
    """Mean of the finite pixels of img within radius_pix of (x, y); the fraction of the circle that is finite and has mom0 > 0; the mean error."""
    ny, nx = img.shape
    x0, y0 = int(round(x)), int(round(y))
    r = int(math.ceil(radius_pix))
    if x0 - r < 0 or y0 - r < 0 or x0 + r >= nx or y0 + r >= ny:
        return None
    yy, xx = np.mgrid[y0 - r:y0 + r + 1, x0 - r:x0 + r + 1]
    inside = (xx - x) ** 2 + (yy - y) ** 2 <= radius_pix ** 2
    v = img[y0 - r:y0 + r + 1, x0 - r:x0 + r + 1]
    m0 = mom0[y0 - r:y0 + r + 1, x0 - r:x0 + r + 1]
    ok = inside & np.isfinite(v) & np.isfinite(m0) & (m0 > 0)
    cover = ok.sum() / max(inside.sum(), 1)
    if ok.sum() == 0:
        return None
    e = err[y0 - r:y0 + r + 1, x0 - r:x0 + r + 1]
    return float(v[ok].mean()), float(cover), float(np.nanmean(e[ok & np.isfinite(e)])) if np.isfinite(e[ok]).any() else float("nan")


def plane_xy(ra, dec):
    """x0 (kpc, along the major axis towards the position angle) and y0 (kpc, in the plane, towards the near side) of a sky position."""
    dxa = (ra - CENTRE[0]) * math.cos(math.radians(CENTRE[1])) * 3600.0
    dya = (dec - CENTRE[1]) * 3600.0
    pa = math.radians(PA)
    major = dxa * math.sin(pa) + dya * math.cos(pa)
    near = -(dxa * math.cos(pa) - dya * math.sin(pa))
    return major * KPC_PER_ARCSEC, near * KPC_PER_ARCSEC / math.cos(math.radians(INC))


def model_v(x0, y0):
    """The rotation model of the solver at z_g = 0, amplitude 1: the sign and the amplitude are fitted."""
    r = np.hypot(x0, y0)
    return H.rotation_model(r) * x0 / np.maximum(r, 1e-9) * math.sin(math.radians(INC))


def eligible_cells(min_reddening=0.2):
    out = []
    for name, brick in (("q0014.csv", 15), ("q0017.csv", 14)):
        with open(os.path.join(RES, name), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if float(r["median_reddening"]) >= min_reddening:
                    out.append({"brick": brick, "ra": float(r["ra"]), "dec": float(r["dec"]), "stars": int(r["stars"]), "f_red": float(r["f_red"])})
    return out


def calibration_cells(sky, mom1, emom1, mom0, ref, man):
    """Cells of 30 arcsec on a grid over the map, with a deprojected radius of 8 to 14 kpc, at least 600 arcsec from every cell of the eligible set."""
    step = CELL / sky.pix_arcsec
    ny, nx = mom1.shape
    ra_ref = np.array([c["ra"] for c in ref])
    dec_ref = np.array([c["dec"] for c in ref])
    rows = []
    for yy in np.arange(8.0, ny - 8.0, step):
        for xx in np.arange(8.0, nx - 8.0, step):
            # inverse of the SIN projection at the pixel (the maps are small, the tangent-plane inverse of SIN is exact)
            l = (xx + 1.0 - sky.cx) * sky.dx
            m = (yy + 1.0 - sky.cy) * sky.dy
            n = math.sqrt(max(1.0 - l * l - m * m, 0.0))
            dec = math.asin(n * math.sin(sky.d0) + m * math.cos(sky.d0))
            ra = sky.a0 + math.atan2(l, n * math.cos(sky.d0) - m * math.sin(sky.d0))
            ra, dec = math.degrees(ra), math.degrees(dec)
            x0, y0 = plane_xy(ra, dec)
            if not 8.0 <= math.hypot(x0, y0) <= 14.0:
                continue
            d = np.hypot((ra_ref - ra) * math.cos(math.radians(dec)), dec_ref - dec) * 3600.0
            if d.min() < man["criteria"]["calibration_distance_arcsec"]:
                continue
            s = aperture_stats(mom1, emom1, mom0, xx, yy, APERTURE / sky.pix_arcsec)
            if s is None or s[1] < 0.5:
                continue
            rows.append((x0, y0, s[0]))
    return np.array(rows)


def calibrate(rows):
    """Least squares of v = v_sys + c * model(x0, y0): the signed amplitude c, the systemic velocity and the robust residual."""
    mv = model_v(rows[:, 0], rows[:, 1])
    a = np.stack([np.ones_like(mv), mv], axis=1)
    coef, *_ = np.linalg.lstsq(a, rows[:, 2], rcond=None)
    res = rows[:, 2] - a @ coef
    return float(coef[0]), float(coef[1]), float(1.4826 * np.median(np.abs(res - np.median(res)))), int(len(rows)), float(res.std())


def classify(rows, crit):
    usable = [r for r in rows if r["usable"]]
    if len(usable) < crit["min_usable_cells"]:
        return 4, {"usable": len(usable)}
    w = np.array([r["width_velocity"] for r in usable])
    inside = np.array([r["contains_stars_mean"] for r in usable], dtype=float)
    stats = {"usable": len(usable), "share_no_leverage": float(np.mean(w >= crit["no_leverage_width"])), "share_consistent": float(inside.mean()),
             "median_width_velocity": float(np.median(w))}
    if stats["share_consistent"] < crit["consistent_min_share"]:
        return 3, stats
    return (1 if stats["share_no_leverage"] >= crit["share_no_leverage_min"] else 2), stats


def csv_text(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main(argv):
    man = json.load(open(MANIFEST, encoding="utf-8"))
    man["criteria"].setdefault("calibration_distance_arcsec", 600.0)
    maps = argv[argv.index("--maps") + 1] if "--maps" in argv else os.path.join(ROOT, "external", "lglbs")
    mom1, cards = read_image(os.path.join(maps, "m31_mom1.fits"))
    emom1, _ = read_image(os.path.join(maps, "m31_emom1.fits"))
    mom0, _ = read_image(os.path.join(maps, "m31_mom0.fits"))
    sky = Sky(cards)
    ref = eligible_cells()
    cal = calibration_cells(sky, mom1, emom1, mom0, ref, man)
    v_sys, c, sigma_v, n_cal, rms = calibrate(cal)
    sigma_v = max(sigma_v, 8.0)
    rows = []
    prior = np.log(H.prior_z(0.3))[None, :]
    for cell in ref:
        x, y = sky.to_pixel(cell["ra"], cell["dec"])
        s = aperture_stats(mom1, emom1, mom0, float(x), float(y), APERTURE / sky.pix_arcsec)
        x0, y0 = plane_xy(cell["ra"], cell["dec"])
        row = {"brick": cell["brick"], "ra": f"{cell['ra']:.4f}", "dec": f"{cell['dec']:.4f}", "x0_kpc": f"{x0:.2f}", "y0_kpc": f"{y0:.2f}", "f_red": f"{cell['f_red']:.3f}"}
        if s is None or s[1] < 0.5:
            row.update({"usable": False, "coverage": "" if s is None else f"{s[1]:.2f}", "v_obs": "", "width_velocity": "", "width_stars": "", "width_both": "", "stars_mean": "", "velocity_q05": "", "velocity_q95": "", "contains_stars_mean": ""})
            rows.append(row)
            continue
        e = 0.0 if not np.isfinite(s[2]) else s[2]
        sigma = math.hypot(sigma_v, e)
        hc = H.Cell(x0, y0, INC)
        vp = (s[0] - v_sys) / c
        lv = H.loglik_velocity(hc, vp, sigma / abs(c))
        ls = H.loglik_fred(hc, cell["f_red"], 0.06)
        mv, sv, qv5, qv95 = H.summarise(prior + lv)
        ms, ss, _, _ = H.summarise(prior + ls)
        mb, sb, _, _ = H.summarise(prior + lv + ls)
        row.update({"usable": True, "coverage": f"{s[1]:.2f}", "v_obs": f"{s[0]:.1f}", "width_velocity": float(sv[0]) / 0.3, "width_stars": float(ss[0]) / 0.3, "width_both": float(sb[0]) / 0.3,
                    "stars_mean": float(ms[0]), "velocity_q05": float(qv5[0]), "velocity_q95": float(qv95[0]), "contains_stars_mean": bool(qv5[0] <= ms[0] <= qv95[0])})
        rows.append(row)
    for r in rows:
        for k in ("width_velocity", "width_stars", "width_both", "stars_mean", "velocity_q05", "velocity_q95"):
            if isinstance(r[k], float):
                r[k] = f"{r[k]:.3f}"
    out, stats = classify([{**r, "width_velocity": float(r["width_velocity"]) if r["width_velocity"] != "" else 0.0} for r in rows], man["criteria"])
    calrows = [{"key": "v_sys_km_s", "value": f"{v_sys:.2f}"}, {"key": "signed_amplitude_c", "value": f"{c:.3f}"}, {"key": "sigma_v_robust_km_s", "value": f"{sigma_v:.2f}"},
               {"key": "residual_sd_km_s", "value": f"{rms:.2f}"}, {"key": "calibration_cells", "value": str(n_cal)}]
    print(csv_text(rows))
    print(csv_text(calrows))
    print("outcome of the prediction:", out, stats)
    if "--write" in argv:
        for name, text in (("q0023.csv", csv_text(rows)), ("q0023_calibration.csv", csv_text(calrows))):
            with open(os.path.join(RES, name), "w", encoding="utf-8", newline="") as f:
                f.write(text)


if __name__ == "__main__":
    main(sys.argv[1:])
