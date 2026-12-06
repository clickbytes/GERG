"""Generator of the clouds of I-0003 (Q-0007): one compact gas cloud in a flat-rotation disc.

A cloud is placed in the galactic frame (radius, azimuth, height), carried to the sky by a rotation
matrix, and given a line-of-sight velocity from the circular motion plus a random offset. The
solver uses a closed form of the same geometry; the two share no code (docs/VALIDATION.md).
Written from analysis/q0007/manifest.json.
"""
import json
import math
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.path.join(ROOT, "analysis", "q0007", "manifest.json")


def load_manifest(path=MANIFEST):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def channels(m):
    c = m["channels_kms"]
    return np.arange(c["min"], c["max"] + c["step"] / 2, c["step"], dtype=float)


def sky_and_velocity(radius, phi, z, inclination_deg, speed):
    """Sky position (x, y) in kpc and the circular line-of-sight velocity in km/s, by rotation matrices.

    Galactic frame: x' along the major axis, y' in the plane, z along the normal. The observer lies in
    the direction o = (0, sin i, cos i) from the centre; the sky basis is e_x = (1, 0, 0) and
    e_y = (0, cos i, -sin i). Counterclockwise rotation; receding velocities are positive.
    """
    i = math.radians(inclination_deg)
    pos = np.array([radius * math.cos(phi), radius * math.sin(phi), z])
    vel = speed * np.array([-math.sin(phi), math.cos(phi), 0.0])
    o = np.array([0.0, math.sin(i), math.cos(i)])
    ex = np.array([1.0, 0.0, 0.0])
    ey = np.array([0.0, math.cos(i), -math.sin(i)])
    return float(pos @ ex), float(pos @ ey), float(-(vel @ o))


def draw_cloud(m, inclination_deg, sector, rng):
    """One cloud: radius, azimuth in the sector (any quadrant), height; returns a dict with the truth."""
    lo, hi = m["radius_kpc_range"]
    radius = rng.uniform(lo, hi)
    folded = math.radians(rng.uniform(*sector))  # angle from the major axis
    phi = [folded, math.pi - folded, math.pi + folded, -folded][rng.integers(4)]
    z = rng.normal(0.0, m["scale_height_true_kpc"])
    x, y, v = sky_and_velocity(radius, phi, z, inclination_deg, m["rotation_speed_kms"])
    eps = rng.normal(0.0, m["cloud_random_velocity_sigma_kms"])
    return {"radius": radius, "phi": phi, "z": z, "x": x, "y": y, "v_circ": v, "v_obs": v + eps}


def spectrum(m, v_centre, rng):
    v = channels(m)
    clean = m["amplitude_true"] * np.exp(-0.5 * ((v - v_centre) / m["line_sigma_kms"]) ** 2)
    return clean + rng.normal(0.0, m["amplitude_true"] / m["peak_snr"], v.shape)
