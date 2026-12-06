"""Observation operator H of one line of sight and its adjoint (I-0001, Q-0002).

State x has shape (lines, cells): the emissivity of each line in each depth cell. The data
y have shape (lines, channels). A screen at cell s dims, in line l, the gas in cells deeper
than s by exp(-tau_l); with no screen nothing is dimmed. Observer at cell 1.
"""
import numpy as np


class LineOfSight:
    def __init__(self, velocities, sigma, cells, screen_cell=None, taus=None, v0=0.0):
        self.v = np.asarray(velocities, dtype=float)
        self.profile = np.exp(-0.5 * ((self.v - v0) / sigma) ** 2)
        self.cells = int(cells)
        taus = np.zeros(2) if taus is None else np.asarray(taus, dtype=float)
        att = np.ones((len(taus), self.cells))
        if screen_cell is not None:
            att[:, screen_cell:] = np.exp(-taus)[:, None]  # cells screen_cell+1 .. cells (0-based from screen_cell)
        self.att = att

    def forward(self, x):
        """y = H x."""
        x = np.asarray(x, dtype=float)
        weight = (self.att * x).sum(axis=1)  # (lines,)
        return weight[:, None] * self.profile[None, :]

    def adjoint(self, y):
        """x = H^T y."""
        y = np.asarray(y, dtype=float)
        projection = y @ self.profile  # (lines,)
        return self.att * projection[:, None]
