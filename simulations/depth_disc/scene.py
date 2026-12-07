"""Generator of I-0014 (Q-0015): one line of sight through an inclined disc, with a gas layer displaced by z_g from the stellar midplane.

It integrates numerically along the line of sight, uses a rotation curve of another shape than the solver (tanh), a gas layer of finite thickness
and a random non-circular velocity: it does not share code with src/gerg/tomography/hi_depth.py.
Coordinates: the line of sight crosses the plane at (x0, y0), y0 positive towards the near side; s > 0 towards the observer, z = s cos i, y' = y0 + s sin i.
"""
import math

import numpy as np

S = np.linspace(-15.0, 15.0, 6001)
V0 = 250.0


def rotation_true(r):
    return V0 * np.tanh(r / 2.0)


def los_geometry(x0, y0, incl_deg):
    i = math.radians(incl_deg)
    z = S * math.cos(i)
    yp = y0 + S * math.sin(i)
    r = np.hypot(x0, yp)
    return z, r, i


def gas_centroid_velocity(x0, y0, incl_deg, z_g, amp, h_g=0.1, gas_scale=8.0):
    z, r, i = los_geometry(x0, y0, incl_deg)
    w = np.exp(-np.abs(z - z_g) / h_g) * np.exp(-r / gas_scale)
    v = amp * rotation_true(r) * (x0 / np.maximum(r, 1e-9)) * math.sin(i)
    return float(np.sum(w * v) / np.sum(w))


def draw_stars(rng, x0, y0, incl_deg, h_z, n, z_dust, star_scale=5.5):
    """Number of stars (of n drawn along the line of sight) that lie behind a dust screen at height z_dust."""
    z, r, i = los_geometry(x0, y0, incl_deg)
    rho = np.exp(-np.abs(z) / h_z) * np.exp(-r / star_scale)
    cdf = np.cumsum(rho)
    cdf = cdf / cdf[-1]
    idx = np.searchsorted(cdf, rng.random(n))
    s_star = S[np.minimum(idx, len(S) - 1)]
    return int(np.sum(s_star * math.cos(i) < z_dust))


def draw_cell(rng, x0, y0, incl_deg=77.0, n_stars=700, sigma_nc=8.0, sigma_chan=1.0, dust_offset_sd=0.0, prior=None):
    p = {"z_g_sd": 0.3, "h_z": 0.77, "h_z_sd": 0.077, "amp_sd": 0.03, "z_max": 1.2}
    if prior:
        p.update(prior)
    z_g = rng.normal(0, p["z_g_sd"])
    while abs(z_g) > p["z_max"]:
        z_g = rng.normal(0, p["z_g_sd"])
    h_z = max(0.2, rng.normal(p["h_z"], p["h_z_sd"]))
    amp = rng.normal(1.0, p["amp_sd"])
    v = gas_centroid_velocity(x0, y0, incl_deg, z_g, amp) + rng.normal(0, sigma_nc) + rng.normal(0, sigma_chan)
    z_dust = z_g + (rng.normal(0, dust_offset_sd) if dust_offset_sd > 0 else 0.0)
    k = draw_stars(rng, x0, y0, incl_deg, h_z, n_stars, z_dust)
    return {"z_g": z_g, "h_z": h_z, "amp": amp, "v": v, "k": k, "n": n_stars}
