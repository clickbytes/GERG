"""Models for the depth of gas along one line of sight (I-0001, Q-0002).

M0 reads moments of the spectrum and has no depth. M2-toy and M3-toy give a posterior over the
depth cell, marginalised over a log-uniform emissivity, with a uniform prior over cells.
"""
import numpy as np

from andromeda.observer.los import LineOfSight


def moments(velocities, spectrum):
    """M0: the first moment and the width of a line; nothing about depth."""
    w = np.clip(spectrum, 0, None)
    total = w.sum()
    mean = (w * velocities).sum() / total
    return float(mean), float(np.sqrt((w * (velocities - mean) ** 2).sum() / total))


def log_depth_posterior(data, op, lines, ratios, sigma, log10_range, points):
    """Posterior over the depth cells, given the spectra of the chosen lines.

    data: (2, channels); op: the LineOfSight that the model believes in (with or without its screen);
    lines: indices of the lines used; ratios: intrinsic amplitude of each line relative to Halpha.
    Vectorised: for cell k and emissivity e the model is H x with x one cell lit, which is
    e * ratio_l * att[l, k] * profile (tests/test_q0002.py compares it with op.forward).
    """
    grid = np.logspace(log10_range[0], log10_range[1], points)  # uniform in log10(emissivity)
    log_like = np.zeros((op.cells, points))
    for line in lines:
        d = data[line]
        # amplitude (cells, points); the sum over channels of (d - a p)^2 expands in three sums
        amp = op.att[line][:, None] * (grid * ratios[line])[None, :]
        pp = float(op.profile @ op.profile)
        dp = float(d @ op.profile)
        dd = float(d @ d)
        log_like += -0.5 * (dd - 2 * amp * dp + amp ** 2 * pp) / sigma ** 2
    # uniform prior in log emissivity: the mean over the grid, in log space so that nothing underflows
    top = log_like.max(axis=1, keepdims=True)
    log_marginal = (top[:, 0] + np.log(np.exp(log_like - top).sum(axis=1))) - np.log(points)
    return log_marginal - _logsumexp(log_marginal)


def _logsumexp(a):
    a = np.asarray(a, dtype=float)
    top = a.max()
    return float(top + np.log(np.exp(a - top).sum()))


def depth_posterior(*args, **kwargs):
    """The posterior itself; underflows far in the tails, which log_depth_posterior does not."""
    return np.exp(log_depth_posterior(*args, **kwargs))


def log10_bayes_factor(log_post, front, back):
    """log10 of the posterior odds of the cells in front against those behind, over the prior odds (uniform)."""
    lf = _logsumexp(log_post[list(front)])
    lb = _logsumexp(log_post[list(back)])
    return float((lf - lb - np.log(len(front) / len(back))) / np.log(10.0))


def kl(post, prior):
    p = np.clip(post, 1e-300, None)
    return float((p * np.log(p / prior)).sum())
