"""Solver of I-0014 (Q-0015): the posterior of the vertical offset z_g of the gas layer from the stellar midplane, in a cell of an inclined disc,
from the velocity centroid of the HI, from the number of reddened stars, or from both.

The model is analytic: a thin gas layer at z_g, rotation V(R) = 250 (1 - exp(-R/1.5)) times an uncertain amplitude, a thin dust screen at z_g,
an exponential stellar layer of uncertain thickness. It shares no code with simulations/depth_disc/scene.py.
"""
import math

import numpy as np

ZG = np.linspace(-1.2, 1.2, 401)
GH_X = np.array([-2.0201828704560856, -0.9585724646138185, 0.0, 0.9585724646138185, 2.0201828704560856])
GH_W = np.array([0.01995324205904591, 0.3936193231522412, 0.9453087204829419, 0.3936193231522412, 0.01995324205904591])
GH_W = GH_W / GH_W.sum()
SG = np.linspace(-15.0, 15.0, 3001)


def rotation_model(r):
    return 250.0 * (1.0 - np.exp(-r / 1.5))


def velocity_model(x0, y0, incl_deg, amp):
    i = math.radians(incl_deg)
    r = np.hypot(x0, y0 + ZG * math.tan(i))
    return amp * rotation_model(r) * x0 / np.maximum(r, 1e-9) * math.sin(i)


def fraction_behind(x0, y0, incl_deg, h_z, star_scale=5.5):
    """Model fraction of stars behind a thin dust screen at height ZG, for a stellar layer of thickness h_z: an array over ZG."""
    i = math.radians(incl_deg)
    z = SG * math.cos(i)
    r = np.hypot(x0, y0 + SG * math.sin(i))
    rho = np.exp(-np.abs(z) / h_z) * np.exp(-r / star_scale)
    cdf = np.concatenate([[0.0], np.cumsum(0.5 * (rho[1:] + rho[:-1]))])
    cdf = cdf / cdf[-1]
    return np.interp(ZG / math.cos(i), SG, cdf)


class Cell:
    """Everything that depends on the position only, computed once."""

    def __init__(self, x0, y0, incl_deg=77.0, h_z=0.77, h_z_sd=0.077, amp_sd=0.03):
        self.x0, self.y0, self.incl = x0, y0, incl_deg
        self.hz_pts = h_z + h_z_sd * GH_X * math.sqrt(2.0)
        self.amp_pts = 1.0 + amp_sd * GH_X * math.sqrt(2.0)
        self.vm = np.stack([velocity_model(x0, y0, incl_deg, a) for a in self.amp_pts], axis=1)
        self.p = np.stack([np.clip(fraction_behind(x0, y0, incl_deg, h), 1e-9, 1 - 1e-9) for h in self.hz_pts], axis=1)


def prior_z(z_g_sd=0.3):
    p = np.exp(-0.5 * (ZG / z_g_sd) ** 2)
    return p / p.sum()


def loglik_velocity(cell, v_obs, sigma):
    """Array (draws, ZG): log of the likelihood marginalised over the amplitude."""
    v_obs = np.atleast_1d(v_obs)
    ll = -0.5 * ((v_obs[:, None, None] - cell.vm[None]) / sigma) ** 2
    m = ll.max(axis=2, keepdims=True)
    return np.log((np.exp(ll - m) * GH_W[None, None, :]).sum(axis=2)) + m[:, :, 0]


def loglik_stars(cell, k, n):
    k = np.atleast_1d(k)
    ll = k[:, None, None] * np.log(cell.p)[None] + (n - k)[:, None, None] * np.log(1 - cell.p)[None]
    m = ll.max(axis=2, keepdims=True)
    return np.log((np.exp(ll - m) * GH_W[None, None, :]).sum(axis=2)) + m[:, :, 0]


def summarise(logpost):
    """Posterior mean, sd and the 5 and 95 percent quantiles over ZG, for each row of an array of log posteriors."""
    lp = logpost - logpost.max(axis=1, keepdims=True)
    p = np.exp(lp)
    p = p / p.sum(axis=1, keepdims=True)
    mean = p @ ZG
    sd = np.sqrt(np.maximum(p @ ZG ** 2 - mean ** 2, 0.0))
    cdf = np.cumsum(p, axis=1)
    q05 = ZG[np.argmax(cdf >= 0.05, axis=1)]
    q95 = ZG[np.argmax(cdf >= 0.95, axis=1)]
    return mean, sd, q05, q95


def posterior(cell, v_obs, k, n, sigma_v=math.hypot(8.0, 1.0), variant="both", z_g_sd=0.3):
    lp = np.log(prior_z(z_g_sd))[None, :]
    d = len(np.atleast_1d(v_obs))
    lp = np.repeat(lp, d, axis=0)
    if variant in ("velocity", "both"):
        lp = lp + loglik_velocity(cell, v_obs, sigma_v)
    if variant in ("stars", "both"):
        lp = lp + loglik_stars(cell, k, n)
    return summarise(lp)
