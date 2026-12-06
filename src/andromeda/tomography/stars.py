"""Depth of a dust sheet from the colours of resolved stars (I-0004, Q-0008).

A star below the dust is reddened. For a Gaussian stellar layer of scale height h the probability that a
star lies behind a sheet at z is f(z) = Phi(z / h). Each star's colour is Gaussian with a shift of the
reddening if it is behind. The likelihood of z is the product over stars of the mixture
f N(c; shift, s) + (1 - f) N(c; 0, s), with the star's depth marginalised.
"""
import math

import numpy as np


def _phi(t):
    return np.array([0.5 * (1.0 + math.erf(x / math.sqrt(2.0))) for x in np.ravel(t)]).reshape(np.shape(t))


def log_likelihood(colours, z_grid, star_height, shift, scatter):
    """log L(z) on the grid for a set of colours."""
    f = np.clip(_phi(z_grid / star_height), 1e-300, 1.0)
    c = np.asarray(colours, dtype=float)[:, None]
    g1 = np.exp(-0.5 * ((c - shift) / scatter) ** 2)
    g0 = np.exp(-0.5 * (c / scatter) ** 2)
    return np.log(f[None, :] * g1 + (1.0 - f)[None, :] * g0 + 1e-300).sum(axis=0)


def log_likelihood_uncertain_height(colours, z_grid, star_height, height_sigma, shift, scatter, points=5):
    """The same with the stellar scale height marginalised over a Gaussian of the given width (part B)."""
    ks = np.linspace(-2, 2, points)
    terms = np.array([log_likelihood(colours, z_grid, star_height + k * height_sigma, shift, scatter) - 0.5 * k * k
                      for k in ks])
    top = terms.max(axis=0)
    return top + np.log(np.exp(terms - top).sum(axis=0))


def posterior(log_like, z_grid, prior_sigma, base=None):
    """Posterior of z on the grid: the Gaussian prior times the likelihood; with base (a posterior that
    already carries the prior) the likelihood is multiplied into it instead, to combine independent evidence."""
    if base is None:
        log_post = -0.5 * (z_grid / prior_sigma) ** 2 + log_like
    else:
        log_post = np.log(np.clip(base, 1e-300, None)) + log_like
    post = np.exp(log_post - log_post.max())
    return post / post.sum()
