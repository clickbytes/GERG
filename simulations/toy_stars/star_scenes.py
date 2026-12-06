"""Generator of the stars of I-0004 (Q-0008): resolved stars along a line of sight through a dust sheet.

Stars are drawn with Gaussian heights; a star below the height of the dust lies behind it and its colour
is shifted by the reddening. Written from analysis/q0008/manifest.json; it shares no code with the solver.
"""
import json
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.path.join(ROOT, "analysis", "q0008", "manifest.json")


def load_manifest(path=MANIFEST):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def draw_stars(m, n, dust_height, rng, star_height=None, shift=None):
    """Colours of n stars seen through a dust sheet at dust_height (positive toward the observer)."""
    h = m["star_scale_height_kpc"] if star_height is None else star_height
    z = rng.normal(0.0, h, n)
    behind = z < dust_height
    shift = m["reddening_shift_mag"] if shift is None else shift
    scatter = np.hypot(m["intrinsic_colour_scatter_mag"], m["photometric_error_mag"])
    return shift * behind + rng.normal(0.0, scatter, n)
