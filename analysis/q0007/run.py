"""I-0003 (Q-0007): how far rotation and thickness narrow the depth of a cloud in an inclined disc.

Usage: python analysis/q0007/run.py [--write]   writes analysis/results/q0007.csv
"""
import csv
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "simulations", "toy_disc"))

import numpy as np  # noqa: E402

import disc_scenes as scenes  # noqa: E402
from andromeda.tomography import disc  # noqa: E402

RESULT = os.path.join(ROOT, "analysis", "results", "q0007.csv")
SCAN = os.path.join(ROOT, "analysis", "results", "q0007_thickness.csv")
NL = chr(10)


def run(m, inclinations=None, sectors=None, n=None):
    """Rows per inclination, sector and part. Parts: A (plane prior, D-0008), Aflat (no plane prior, as the first run),
    wrong (a wrong prior of the scale height), B (uncertain rotation speed and inclination), shuffled (sky y exchanged
    between clouds, the extra negative control). The sector 'all' draws azimuths over the whole circle with 1000 clouds."""
    rows = []
    v = scenes.channels(m)
    pts = m["z_grid"]["points"]
    prior = m["scale_height_prior_kpc"]
    turb = m["cloud_random_velocity_sigma_kms"]
    plane = tuple(m["radius_kpc_range"])
    b = m["part_B_uncertainty"]
    sectors = sectors or m["azimuth_sectors_deg_from_major_axis"] + [[0, 90]]
    for ii, inc in enumerate(inclinations or m["inclinations_deg"]):
        for si, sector in enumerate(sectors):
            is_all = sector == [0, 90]
            n_here = n or (m["after_first_run"]["calibration_sample"]["clouds_per_inclination"] if is_all else m["clouds_per_condition"])
            rng = np.random.default_rng(m["seed_base"] + 100 * ii + si)
            clouds, fits = [], []
            for _ in range(n_here):
                c = scenes.draw_cloud(m, inc, sector, rng)
                data = scenes.spectrum(m, c["v_obs"], rng)
                clouds.append(c)
                fits.append(disc.line_centre(v, data, m["line_sigma_kms"], m["amplitude_true"] / m["peak_snr"]))
            acc = {k: [] for k in ("A", "Aflat", "wrong", "B", "shuffled")}
            ys = [c["y"] for c in clouds]
            perm = np.random.default_rng(m["seed_base"] + 100 * ii + si + 50).permutation(len(clouds))
            for k, c in enumerate(clouds):
                v_hat, v_err = fits[k]
                sp = m["rotation_speed_kms"]
                z, p = disc.z_posterior(c["x"], c["y"], v_hat, v_err, inc, sp, prior, turb, pts, plane_prior=plane)
                acc["A"].append(disc.summary(z, p, prior, c["z"]))
                z, p = disc.z_posterior(c["x"], c["y"], v_hat, v_err, inc, sp, prior, turb, pts)
                acc["Aflat"].append(disc.summary(z, p, prior, c["z"]))
                z, p = disc.z_posterior(c["x"], c["y"], v_hat, v_err, inc, sp, m["scale_height_wrong_prior_kpc"], turb, pts, plane_prior=plane)
                acc["wrong"].append(disc.summary(z, p, m["scale_height_wrong_prior_kpc"], c["z"]))
                z, p = disc.z_posterior(c["x"], c["y"], v_hat, v_err, inc, sp, prior, turb, pts, speed_sigma=b["rotation_speed_sigma_kms"],
                                        inclination_sigma=b["inclination_sigma_deg"], uncertainty_grid=b["grid"], plane_prior=plane)
                acc["B"].append(disc.summary(z, p, prior, c["z"]))
                z, p = disc.z_posterior(c["x"], ys[perm[k]], v_hat, v_err, inc, sp, prior, turb, pts, plane_prior=plane)
                acc["shuffled"].append(disc.summary(z, p, prior, c["z"]))
            for part, items in acc.items():
                rows.append({"inclination_deg": inc, "sector_deg": "all" if is_all else "%d-%d" % tuple(sector), "part": part,
                             "n": len(items),
                             "median_ratio": round(float(np.median([r["ratio"] for r in items])), 4),
                             "coverage68": round(float(np.mean([r["in68"] for r in items])), 4),
                             "coverage90": round(float(np.mean([r["in90"] for r in items])), 4),
                             "median_kl_nats": round(float(np.median([r["kl"] for r in items])), 4),
                             "fraction_identifiable": round(float(np.mean([r["kl"] > m["thresholds"]["identifiable_kl_min_nats"] for r in items])), 4)})
    return rows


def thickness_scan(m):
    """Follow-up after outcome 4: the width ratio at i = 77 degrees against the scale height (true = prior)."""
    rows = []
    for h in (0.1, 0.3, 0.77):
        mm = dict(m, scale_height_true_kpc=h, scale_height_prior_kpc=h)
        for r in run(mm, inclinations=[77], sectors=[[0, 10], [30, 60], [80, 90]], n=200):
            if r["part"] == "A":
                rows.append({"scale_height_kpc": h, "sector_deg": r["sector_deg"], "median_ratio": r["median_ratio"],
                             "coverage90": r["coverage90"]})
    return rows


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def outcome(m, rows):
    """Which outcome of the prediction of I-0003 occurred, with the calibration criterion of D-0008 (sector 'all')."""
    th = m["thresholds"]
    get = {(r["inclination_deg"], r["sector_deg"], r["part"]): r for r in rows}
    lo, hi = th["coverage90_band"]
    if any(not (lo <= get[(inc, "all", part)]["coverage90"] <= hi) for inc in m["inclinations_deg"] for part in ("A", "B")):
        return 2
    if get[(77, "30-60", "A")]["median_ratio"] >= th["ratio_informative_max"]:
        return 3
    leaks = [get[(77, "0-10", "A")]["median_ratio"], get[(77, "80-90", "A")]["median_ratio"]] +             [get[(10, "%d-%d" % tuple(s), "A")]["median_ratio"] for s in m["azimuth_sectors_deg_from_major_axis"]]
    if min(leaks) < th["ratio_uninformative_min"]:
        return 4
    return 1


def main(argv):
    m = scenes.load_manifest()
    rows = run(m)
    text = to_csv(rows)
    print(text)
    print("outcome of the prediction:", outcome(m, rows))
    scan_text = to_csv(thickness_scan(m)) if outcome(m, rows) == 4 else ""
    if scan_text:
        print(scan_text)
    if "--write" in argv:
        os.makedirs(os.path.dirname(RESULT), exist_ok=True)
        with open(RESULT, "w", encoding="utf-8", newline=NL) as f:
            f.write(text)
        if scan_text:
            with open(SCAN, "w", encoding="utf-8", newline=NL) as f:
                f.write(scan_text)


if __name__ == "__main__":
    main(sys.argv[1:])
