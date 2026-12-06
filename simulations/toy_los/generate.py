"""Generator of the toy scenes of I-0001 (Q-0002): one line of sight, eight depth cells.

Written from analysis/q0002/manifest.json by direct summation over cells, with no code shared
with src/andromeda (the observation operator and the models): the validation does not run
the solver against its own forward model (docs/VALIDATION.md, inverse crime).
"""
import json
import math
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.path.join(ROOT, "analysis", "q0002", "manifest.json")


def load_manifest(path=MANIFEST):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def channels(m):
    c = m["velocity_channels_kms"]
    return np.arange(c["min"], c["max"] + c["step"] / 2, c["step"], dtype=float)


def clean_spectra(m, scene):
    """Noise-free Halpha and Hbeta of a scene, as an array of shape (2, channels)."""
    s = m["scenes"][scene]
    v = channels(m)
    profile = np.array([math.exp(-0.5 * ((x - m["line_velocity_kms"]) / m["line_sigma_kms"]) ** 2) for x in v])
    tau_a = m["tau_halpha"]
    taus = [tau_a, tau_a * m["tau_hbeta_over_tau_halpha"]]
    ratios = [1.0, 1.0 / m["intrinsic_halpha_over_hbeta"]]
    out = np.zeros((2, len(v)))
    for line in range(2):
        amplitude = m["emissivity_true"] * ratios[line]
        # the gas lies at cell gas_cell; the screen at screen_cell dims what lies behind it (deeper)
        if s["screen"] and s["gas_cell"] > m["screen_cell"]:
            amplitude *= math.exp(-taus[line])
        out[line] = amplitude * profile
    return out


def observe(m, scene, seed):
    """Spectra with Gaussian noise, the same sigma per channel in both lines, from a seed."""
    rng = np.random.default_rng(seed)
    clean = clean_spectra(m, scene)
    return clean + rng.normal(0.0, m["noise_sigma_per_channel"], clean.shape)
