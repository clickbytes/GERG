"""How much of a truth survives an observation: widths and errors of a posterior on a grid, and the rank correlation of similarities.

The posterior is given as a log density on a grid of values of the quantity (the vertical offset z_g in kpc in the M31 depth work). The
computation does not use gerg.tomography.hi_depth.summarise, so that it can be checked against it.
"""
import numpy as np


def _normalise(logpost):
    lp = np.asarray(logpost, dtype=float)
    lp = lp - lp.max(axis=-1, keepdims=True)
    p = np.exp(lp)
    return p / p.sum(axis=-1, keepdims=True)


def posterior_moments(logpost, grid):
    p = _normalise(logpost)
    mean = p @ grid
    var = p @ (grid ** 2) - mean ** 2
    return mean, np.sqrt(np.maximum(var, 0.0))


def survival_width(logpost, grid, prior_sd):
    """Posterior sd over prior sd: 1 is nothing learned, 0 a point."""
    return posterior_moments(logpost, grid)[1] / prior_sd


def survival_error(logpost, grid, truth, prior_sd):
    """The root of sd squared plus bias squared over the prior sd: the width when the posterior is unbiased, larger when it is off the truth."""
    mean, sd = posterior_moments(logpost, grid)
    return np.sqrt(sd ** 2 + (mean - truth) ** 2) / prior_sd


def _ranks(a):
    """Ranks from 1, with the average rank for ties."""
    a = np.asarray(a, dtype=float)
    order = np.argsort(a, kind="mergesort")
    ranks = np.empty(len(a))
    sorted_a = a[order]
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and sorted_a[j + 1] == sorted_a[i]:
            j += 1
        ranks[order[i:j + 1]] = 0.5 * (i + j) + 1.0
        i = j + 1
    return ranks


def rank_correlation(a, b):
    """Spearman: the correlation of the ranks of two lists, for example of the true and the recovered similarity of regions."""
    ra, rb = _ranks(a), _ranks(b)
    ra, rb = ra - ra.mean(), rb - rb.mean()
    denom = np.sqrt((ra ** 2).sum() * (rb ** 2).sum())
    return float((ra * rb).sum() / denom) if denom > 0 else float("nan")
