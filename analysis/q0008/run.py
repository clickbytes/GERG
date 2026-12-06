"""I-0004 (Q-0008): does the extinction of resolved stars locate dust in depth where rotation cannot?

Usage: python analysis/q0008/run.py [--write]   writes analysis/results/q0008.csv
"""
import csv
import importlib.util
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "src"))

import numpy as np  # noqa: E402

from andromeda.tomography import disc, stars  # noqa: E402


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *rel.split("/")))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


star_scenes = _load("toy_stars_scenes", "simulations/toy_stars/star_scenes.py")
disc_scenes = _load("toy_disc_scenes_q0008", "simulations/toy_disc/disc_scenes.py")

RESULT = os.path.join(ROOT, "analysis", "results", "q0008.csv")
DERIVED = os.path.join(ROOT, "analysis", "results", "q0008_derived.csv")
NL = chr(10)
PARTS = ("M2", "M3", "product", "B", "shuffled", "offset", "thicker")


def run(m, inclinations=None, counts=None, trials=None):
    md = disc_scenes.load_manifest()
    v = disc_scenes.channels(md)
    prior = m["dust_height_prior_sigma_kpc"]
    pts = m["z_grid"]["points"]
    scatter = float(np.hypot(m["intrinsic_colour_scatter_mag"], m["photometric_error_mag"]))
    rows = []
    for ii, inc in enumerate(inclinations or m["inclinations_deg"]):
        for ni, n in enumerate(counts or m["stars_per_region"]):
            rng = np.random.default_rng(m["seed_base"] + 100 * ii + ni)
            acc = {k: [] for k in PARTS}
            cases = []
            for _ in range(trials or m["trials_per_condition"]):
                cloud = disc_scenes.draw_cloud(md, inc, [0, 90], rng)
                data = disc_scenes.spectrum(md, cloud["v_obs"], rng)
                v_hat, v_err = disc.line_centre(v, data, md["line_sigma_kms"], md["amplitude_true"] / md["peak_snr"])
                z_grid, kin = disc.z_posterior(cloud["x"], cloud["y"], v_hat, v_err, inc, md["rotation_speed_kms"],
                                               prior, md["cloud_random_velocity_sigma_kms"], pts,
                                               plane_prior=tuple(md["radius_kpc_range"]))
                z_true = cloud["z"]
                h_true_B = rng.normal(m["star_scale_height_kpc"], m["part_B_star_height_sigma_kpc"])
                cases.append((z_grid, kin, z_true, h_true_B,
                              star_scenes.draw_stars(m, n, z_true, rng),
                              star_scenes.draw_stars(m, n, z_true, rng, star_height=h_true_B),
                              star_scenes.draw_stars(m, n, z_true + m["control_offset_dust_from_gas_kpc"], rng),
                              star_scenes.draw_stars(m, n, z_true, rng, star_height=m["control_thicker_stars_kpc"])))
            h = m["star_scale_height_kpc"]
            shift = m["reddening_shift_mag"]
            for k, (z_grid, kin, z_true, h_true_B, col, col_B, col_off, col_thick) in enumerate(cases):
                ll = stars.log_likelihood(col, z_grid, h, shift, scatter)
                p3 = stars.posterior(ll, z_grid, prior)
                acc["M2"].append(disc.summary(z_grid, kin, prior, z_true))
                acc["M3"].append(disc.summary(z_grid, p3, prior, z_true))
                acc["product"].append(disc.summary(z_grid, stars.posterior(ll, z_grid, prior, base=kin), prior, z_true))
                llB = stars.log_likelihood_uncertain_height(col_B, z_grid, h, m["part_B_star_height_sigma_kpc"], shift, scatter,
                                                            m["part_B_grid"])
                acc["B"].append(disc.summary(z_grid, stars.posterior(llB, z_grid, prior), prior, z_true))
                other = cases[(k + 1) % len(cases)][4]
                acc["shuffled"].append(disc.summary(z_grid, stars.posterior(stars.log_likelihood(other, z_grid, h, shift, scatter), z_grid, prior), prior, z_true))
                acc["offset"].append(disc.summary(z_grid, stars.posterior(stars.log_likelihood(col_off, z_grid, h, shift, scatter), z_grid, prior), prior, z_true))
                acc["thicker"].append(disc.summary(z_grid, stars.posterior(stars.log_likelihood(col_thick, z_grid, h, shift, scatter), z_grid, prior), prior, z_true))
            for part, items in acc.items():
                rows.append({"inclination_deg": inc, "stars": n, "part": part, "n": len(items),
                             "median_ratio": round(float(np.median([r["ratio"] for r in items])), 4),
                             "coverage68": round(float(np.mean([r["in68"] for r in items])), 4),
                             "coverage90": round(float(np.mean([r["in90"] for r in items])), 4),
                             "median_kl_nats": round(float(np.median([r["kl"] for r in items])), 4)})
    return rows


def derived(m, rows):
    """Quantities of the prediction that are computed from the table: the product against the quadrature of the
    two evidences, the inflation of part B, and the floor sqrt(r_B^2 - r_M3^2) that the uncertain stellar height sets."""
    get = {(r["inclination_deg"], r["stars"], r["part"]): r for r in rows}
    out = []
    for inc in m["inclinations_deg"]:
        for n in m["stars_per_region"]:
            r2, r3 = get[(inc, n, "M2")]["median_ratio"], get[(inc, n, "M3")]["median_ratio"]
            rp, rb = get[(inc, n, "product")]["median_ratio"], get[(inc, n, "B")]["median_ratio"]
            quad = (1.0 / r2 ** 2 + 1.0 / r3 ** 2) ** -0.5
            out.append({"inclination_deg": inc, "stars": n, "product_over_quadrature": round(rp / quad, 4),
                        "B_over_M3": round(rb / r3, 4),
                        "height_uncertainty_floor": round(float(np.sqrt(max(rb ** 2 - r3 ** 2, 0.0))), 4)})
    return out


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def outcome(m, rows):
    """Which outcome of the prediction of I-0004 occurred."""
    th = m["thresholds"]
    get = {(r["inclination_deg"], r["stars"], r["part"]): r for r in rows}
    lo, hi = th["coverage90_band"]
    for inc in m["inclinations_deg"]:
        for n in m["stars_per_region"]:
            if any(not (lo <= get[(inc, n, p)]["coverage90"] <= hi) for p in ("M2", "M3", "product", "B")):
                return 2
    inc_lo, inc_hi = m["inclinations_deg"][0], m["inclinations_deg"][-1]
    if any(abs(get[(inc_lo, n, "M3")]["median_ratio"] - get[(inc_hi, n, "M3")]["median_ratio"]) >= th["inclination_independence_max_difference"]
           for n in m["stars_per_region"]):
        return 4
    for n in m["stars_per_region"]:
        band = th["ratio_bands_M3_alone"][str(n)]
        if get[(inc_hi, n, "M3")]["median_ratio"] > band[1]:
            return 3
    return 1


def main(argv):
    m = star_scenes.load_manifest()
    rows = run(m)
    text = to_csv(rows)
    print(text)
    print("outcome of the prediction:", outcome(m, rows))
    d_text = to_csv(derived(m, rows))
    print(d_text)
    if "--write" in argv:
        with open(DERIVED, "w", encoding="utf-8", newline=NL) as f:
            f.write(d_text)
        os.makedirs(os.path.dirname(RESULT), exist_ok=True)
        with open(RESULT, "w", encoding="utf-8", newline=NL) as f:
            f.write(text)


if __name__ == "__main__":
    main(sys.argv[1:])
