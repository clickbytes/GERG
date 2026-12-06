"""Depth of a compact cloud in an inclined, flat-rotation disc (I-0003, Q-0007).

The geometry in closed form: for a cloud at sky position (x, y) and height z, the in-plane position
is x' = x and y' = (y + z sin i) / cos i, and the line-of-sight velocity of circular motion is
v(z) = -V sin i x' / sqrt(x'^2 + y'^2). The posterior of z combines a Gaussian prior on z with the
measured centre of the line, whose error is the fitted error plus the random velocity of clouds.
"""
import math

import numpy as np


def model_velocity(x, y, z, inclination_deg, speed):
    i = math.radians(inclination_deg)
    yp = (y + z * math.sin(i)) / math.cos(i)
    return -speed * math.sin(i) * x / np.sqrt(x * x + yp * yp)


def dv_dz(x, y, z, inclination_deg, speed):
    """Analytic sensitivity of the velocity to the height: -V sin i * d/dz [x / sqrt(x^2 + y'^2)]."""
    i = math.radians(inclination_deg)
    yp = (y + z * math.sin(i)) / math.cos(i)
    r3 = (x * x + yp * yp) ** 1.5
    return speed * math.sin(i) * x * yp * math.tan(i) / r3


def line_centre(velocities, data, sigma_line, noise_sigma, step=0.05):
    """Centre of a Gaussian line of known width and its error, by least squares on a fine grid.

    For each trial centre the amplitude is the linear least-squares value; the centre is the trial with
    the smallest residual, refined by a parabola through its neighbours. The error is the Cramer-Rao
    value sigma_noise / (A * sqrt(sum g'^2)) at the fitted amplitude A.
    """
    v = np.asarray(velocities, dtype=float)
    trial = np.arange(v.min(), v.max() + step / 2, step)
    # coarse pass on the data's own channels to keep the work small, then a fine pass near the best
    coarse = trial[:: max(1, int(round(1.0 / step)))]
    def chi(c0):
        g = np.exp(-0.5 * ((v - c0) / sigma_line) ** 2)
        a = float(g @ data) / float(g @ g)
        return float(((data - a * g) ** 2).sum()), a
    best = min(coarse, key=lambda c0: chi(c0)[0])
    fine = np.arange(best - 1.0, best + 1.0 + step / 2, step)
    scores = np.array([chi(c0)[0] for c0 in fine])
    k = int(np.argmin(scores))
    if 0 < k < len(fine) - 1:
        a0, b0, c0_ = scores[k - 1], scores[k], scores[k + 1]
        denom = a0 - 2 * b0 + c0_
        centre = float(fine[k] + (0.5 * (a0 - c0_) / denom) * step) if denom > 0 else float(fine[k])
    else:
        centre = float(fine[k])
    g = np.exp(-0.5 * ((v - centre) / sigma_line) ** 2)
    amp = float(g @ data) / float(g @ g)
    dg = g * (v - centre) / sigma_line ** 2
    error = noise_sigma / (abs(amp) * math.sqrt(float(dg @ dg)))
    return centre, float(error)


def z_posterior(x, y, v_hat, v_err, inclination_deg, speed, prior_sigma, turbulence, grid_points, grid_sigmas=4.0,
                speed_sigma=0.0, inclination_sigma=0.0, uncertainty_grid=5, plane_prior=None):
    """Posterior of the height on a grid. Returns (z, posterior) with the posterior summing to 1.

    With speed_sigma or inclination_sigma above zero the rotation speed and the inclination are
    marginalised over a grid of the given size (part B of I-0003): Gaussian weights on +-2 sigma.
    """
    z = np.linspace(-grid_sigmas * prior_sigma, grid_sigmas * prior_sigma, grid_points)
    log_prior = -0.5 * (z / prior_sigma) ** 2
    s2 = v_err ** 2 + turbulence ** 2
    if speed_sigma > 0 or inclination_sigma > 0:
        ks = np.linspace(-2, 2, uncertainty_grid)
        terms = []
        for a in ks:
            for b in ks:
                v = model_velocity(x, y, z, inclination_deg + b * inclination_sigma, speed + a * speed_sigma)
                terms.append(-0.5 * (v_hat - v) ** 2 / s2 - 0.5 * (a * a + b * b))
        terms = np.array(terms)
        top = terms.max(axis=0)
        log_like = top + np.log(np.exp(terms - top).sum(axis=0))
    else:
        log_like = -0.5 * (v_hat - model_velocity(x, y, z, inclination_deg, speed)) ** 2 / s2
    log_post = log_prior + log_like
    if plane_prior is not None:
        inc = math.radians(inclination_deg)
        r = np.sqrt(x * x + ((y + z * math.sin(inc)) / math.cos(inc)) ** 2)
        inside = (r >= plane_prior[0]) & (r <= plane_prior[1])
        log_post = np.where(inside, log_post - np.log(r), -np.inf)
    if not np.isfinite(log_post).any():
        return z, np.full_like(z, np.nan)
    post = np.exp(log_post - log_post[np.isfinite(log_post)].max())
    return z, post / post.sum()


def summary(z, post, prior_sigma, truth):
    """A NaN posterior (no height compatible with the population prior) counts as missing coverage and ratio 1.
    Width ratio (posterior sd over prior sd), the credible intervals' coverage flags and the KL from the prior."""
    if not np.isfinite(post).all():
        return {"ratio": 1.0, "in68": False, "in90": False, "kl": 0.0}
    mean = float((z * post).sum())
    sd = float(math.sqrt(((z - mean) ** 2 * post).sum()))
    prior = np.exp(-0.5 * (z / prior_sigma) ** 2)
    prior /= prior.sum()
    prior_mean = float((z * prior).sum())
    prior_sd = float(math.sqrt(((z - prior_mean) ** 2 * prior).sum()))
    cdf = np.cumsum(post)
    inside = {}
    for level in (0.68, 0.90):
        lo, hi = np.interp([(1 - level) / 2, 1 - (1 - level) / 2], cdf, z)
        inside[level] = bool(lo <= truth <= hi)
    p = np.clip(post, 1e-300, None)
    kl = float((p * np.log(p / np.clip(prior, 1e-300, None))).sum())
    return {"ratio": sd / prior_sd, "in68": inside[0.68], "in90": inside[0.90], "kl": kl}
