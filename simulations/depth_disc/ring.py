"""Whole-ring generator of I-0017 (Q-0018): the cells of one radius share one rotation amplitude; the non-circular motion is independent (A) or coherent (B)."""
import math

import numpy as np

import scene

NC_RMS = 8.0


def draw_ring(rng, radius, thetas_deg, condition, n_stars=700, incl_deg=77.0, amp_sd=0.03):
    amp = rng.normal(1.0, amp_sd)
    phase = rng.uniform(0, 2 * math.pi)
    cells = []
    for th in thetas_deg:
        t = math.radians(th)
        x0, y0 = radius * math.cos(t), radius * math.sin(t)
        z_g = rng.normal(0, 0.3)
        while abs(z_g) > 1.2:
            z_g = rng.normal(0, 0.3)
        h_z = max(0.2, rng.normal(0.77, 0.077))
        if condition == "A":
            nc = rng.normal(0, NC_RMS)
        else:
            nc = NC_RMS * math.sqrt(2.0) * math.cos(2.0 * t + phase)
        v = scene.gas_centroid_velocity(x0, y0, incl_deg, z_g, amp) + nc + rng.normal(0, 1.0)
        k = scene.draw_stars(rng, x0, y0, incl_deg, h_z, n_stars, z_g)
        cells.append({"z_g": z_g, "v": v, "k": k})
    return {"amp": amp, "cells": cells}
