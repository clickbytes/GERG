"""Named linear distortions of an observation, each with a forward form and its adjoint, and the dot-product test of docs/NATIVE.md section 4.

All are linear in the state, so that the same test checks each: |<Hx, y> - <x, H^T y>| over the norms stays at rounding level.
"""
import numpy as np


class Operator:
    name = "operator"

    def forward(self, x):
        raise NotImplementedError

    def adjoint(self, y):
        raise NotImplementedError


class Blur(Operator):
    """Smoothing along the last axis by a Gaussian of sigma_pix pixels (a beam or a line-spread function). The kernel is symmetric and the
    edges are zero padded, so the operator is its own adjoint."""
    name = "blur"

    def __init__(self, sigma_pix):
        half = max(1, int(np.ceil(4.0 * sigma_pix)))
        k = np.exp(-0.5 * (np.arange(-half, half + 1) / sigma_pix) ** 2)
        self.kernel = k / k.sum()

    def _row(self, v):
        """Zero padded convolution cropped to the length of v, also when the kernel is longer than v."""
        full = np.convolve(v, self.kernel, mode="full")
        start = (len(self.kernel) - 1) // 2
        return full[start:start + len(v)]

    def forward(self, x):
        return np.apply_along_axis(self._row, -1, np.asarray(x, dtype=float))

    adjoint = forward


class Blend(Operator):
    """A second component added to the first with a weight and a shift of channels along the last axis (the blending of two HI lines)."""
    name = "blend"

    def __init__(self, weight, shift):
        self.weight, self.shift = float(weight), int(shift)

    def _move(self, x, s):
        out = np.zeros_like(x)
        if s > 0:
            out[..., s:] = x[..., :-s]
        elif s < 0:
            out[..., :s] = x[..., -s:]
        else:
            out[...] = x
        return out

    def forward(self, x):
        x = np.asarray(x, dtype=float)
        return x + self.weight * self._move(x, self.shift)

    def adjoint(self, y):
        y = np.asarray(y, dtype=float)
        return y + self.weight * self._move(y, -self.shift)


class Extinction(Operator):
    """Dimming of the flux of each element by exp(-tau): a diagonal operator, its own adjoint."""
    name = "extinction"

    def __init__(self, tau):
        self.factor = np.exp(-np.asarray(tau, dtype=float))

    def forward(self, x):
        return self.factor * np.asarray(x, dtype=float)

    adjoint = forward


class LineOfSight(Operator):
    """The integral along the last axis (depth) with weights: the projection of a cube onto the sky. The adjoint spreads a sky value over the depth."""
    name = "line_of_sight"

    def __init__(self, weights):
        self.weights = np.asarray(weights, dtype=float)

    def forward(self, x):
        return np.asarray(x, dtype=float) @ self.weights

    def adjoint(self, y):
        return np.asarray(y, dtype=float)[..., None] * self.weights


class DistanceError(Operator):
    """The flux scales with the square of the assumed over the true distance: a scalar, its own adjoint."""
    name = "distance_error"

    def __init__(self, assumed_over_true):
        self.factor = float(assumed_over_true) ** 2

    def forward(self, x):
        return self.factor * np.asarray(x, dtype=float)

    adjoint = forward


def dot_test(op, x_shape, y_shape, trials=20, seed=0):
    """The largest relative defect |<Hx, y> - <x, H^T y>| / (|Hx| |y|) over random pairs."""
    rng = np.random.default_rng(seed)
    worst = 0.0
    for _ in range(trials):
        x = rng.standard_normal(x_shape)
        y = rng.standard_normal(y_shape)
        hx = op.forward(x)
        lhs = float(np.sum(hx * y))
        rhs = float(np.sum(x * op.adjoint(y)))
        worst = max(worst, abs(lhs - rhs) / (np.linalg.norm(hx) * np.linalg.norm(y) + 1e-300))
    return worst
