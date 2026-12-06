"""Reconstruction of I-0008 (Q-0009): the density of stars by luminosity bin at the centre of an aperture of an inclined disc.

The model of the solver: stars and dust both follow exp(-|z|/h) along the line of sight, no radial gradient, a logistic
completeness whose midpoint and width are nuisance parameters (D-0011). The observed count of a bin is rho_b * K_b(theta) with theta = (h, inclination, dust density) the
nuisance; with a log-uniform prior on rho_b the posterior of rho_b given theta is that of a Poisson rate,
p(ln rho | n, theta) proportional to exp(n ln(rho K) - rho K). The nuisance is marginalised on a grid.
"""
import math

import numpy as np


def pc_per_arcsec(distance_kpc):
    return distance_kpc * 1000.0 * math.pi / 648000.0


def kernel(h_pc, incl_deg, kappa, m50, bin_lo, distance_kpc, aperture_arcsec, width=0.3, points=4001, subbins=5):
    """K_b: expected stars in the aperture per unit density (per cubic parsec) of the bin of 1 mag starting at bin_lo[b], at the aperture centre;
    the density is taken as flat inside a bin and the bin is integrated over `subbins` parts."""
    c = math.cos(math.radians(incl_deg))
    a_pc = pc_per_arcsec(distance_kpc) * aperture_arcsec / 2.0
    area = math.pi * a_pc * a_pc
    mu = 5.0 * math.log10(distance_kpc * 1000.0) - 5.0
    tmax = 10.0 * h_pc / c
    t = np.linspace(-tmax, tmax, points)
    f = np.exp(-np.abs(t) * c / h_pc)
    a_t = kappa * np.concatenate(([0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(t))))
    lo = np.asarray(bin_lo, dtype=float)
    out = np.zeros(len(lo))
    for k in range(subbins):
        m = (lo + (k + 0.5) / subbins)[:, None] + mu + a_t[None, :]
        out += np.trapezoid(f[None, :] / (1.0 + np.exp((m - m50) / width)), t, axis=1) / subbins
    return area * out


def nuisance_grid(h_prior, incl_hat, incl_sigma, kappa_values, m50, m50_sigma, widths):
    """Points (h in pc, inclination, dust density, m50, width) and weights: normal priors on h, the inclination and m50 on five
    points each, the dust density as given (equal weights), the completeness width on the values given (equal weights)."""
    z = np.array([-1.5, -0.75, 0.0, 0.75, 1.5])
    w3 = np.exp(-0.5 * z ** 2)
    pts, w = [], []
    for zh, a in zip(z, w3):
        for zi, b in zip(z, w3):
            for k in kappa_values:
                for zm, c in zip(z, w3):
                    for wd in widths:
                        pts.append(((h_prior[0] + h_prior[1] * zh) * 1000.0, incl_hat + incl_sigma * zi, k, m50 + m50_sigma * zm, wd))
                        w.append(a * b * c)
    w = np.array(w)
    return pts, w / w.sum()


def posterior(counts, kernels, weights, log_rho_grid):
    """counts [B], kernels [T, B], weights [T]: the posterior on the grid of ln rho for each bin, [B, G], normalised."""
    n = np.asarray(counts, dtype=float)[None, :, None]
    k = np.maximum(kernels, 1e-300)[:, :, None]
    grid = np.broadcast_to(np.atleast_2d(log_rho_grid), (n.shape[1], np.atleast_2d(log_rho_grid).shape[1]))[None]
    ll = n * (np.log(k) + grid) - np.exp(grid) * k
    ll = ll + np.log(weights)[:, None, None]
    m = ll.max(axis=0)
    lp = m + np.log(np.exp(ll - m[None]).sum(axis=0))
    lp -= lp.max(axis=1, keepdims=True)
    p = np.exp(lp)
    return p / p.sum(axis=1, keepdims=True)


def summary(p, log_rho_grid, lo=0.05, hi=0.95):
    """Median, interval and the standard deviation of log10 rho, per bin."""
    cdf = np.cumsum(p, axis=1)
    g = np.broadcast_to(np.atleast_2d(log_rho_grid), p.shape) / math.log(10.0)
    q = lambda a: np.array([gb[min(np.searchsorted(c, a), len(gb) - 1)] for c, gb in zip(cdf, g)])
    mean = (p * g).sum(axis=1)
    sd = np.sqrt((p * (g - mean[:, None]) ** 2).sum(axis=1))
    return {"median": q(0.5), "lo": q(lo), "hi": q(hi), "sd": sd}
