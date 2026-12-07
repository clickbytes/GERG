"""Generator of I-0008 (Q-0009): the disc world in which the luminosity function of the Sun's sphere is placed, and its observation.

Written from the specification in analysis/q0009/manifest.json, not from the solver in src/gerg/tomography/environment.py:
it integrates on its own grid, splits each magnitude bin into ten, uses a wider completeness curve, and can add a radial
gradient of density and a dust layer thinner than the stars (the 'mismatched' world).
"""
import math

import numpy as np

PC_PER_KPC = 1000.0


def pc_per_arcsec(distance_kpc):
    return distance_kpc * PC_PER_KPC * math.pi / 648000.0


def completeness(m, m50, width):
    return 1.0 / (1.0 + np.exp((m - m50) / width))


def expected_counts(lf, bin_lo, world, incl_deg, kappa, m50, instrument, disc, width=None):
    """Expected number of stars per bin in the aperture.

    lf: density per cubic parsec at the aperture centre, per bin of 1 mag starting at bin_lo[i] (array).
    world: dict with h_kpc, dust_height_over_star_height, radial_gradient.
    kappa: dust density in mag per parsec at the aperture centre. Returns an array like lf.
    """
    d_kpc = instrument["distance_kpc"]
    a_pc = pc_per_arcsec(d_kpc) * instrument["aperture_arcsec"] / 2.0
    area = math.pi * a_pc * a_pc
    mu = 5.0 * math.log10(d_kpc * PC_PER_KPC) - 5.0
    c, s = math.cos(math.radians(incl_deg)), math.sin(math.radians(incl_deg))
    h = world["h_kpc"] * PC_PER_KPC
    hd = h * world["dust_height_over_star_height"]
    psi = math.radians(disc["los_horizontal_angle_deg"])
    rc = disc["R_c_kpc"] * PC_PER_KPC
    rd = disc["radial_scale_length_kpc"] * PC_PER_KPC
    tmax = 12.0 * h / c
    t = np.linspace(-tmax, tmax, 16001)
    z = t * c
    x, y = rc + t * s * math.cos(psi), t * s * math.sin(psi)
    grad = np.exp(-(np.hypot(x, y) - rc) / rd) if world["radial_gradient"] else np.ones_like(t)
    dens = np.exp(-np.abs(z) / h) * grad
    dust = np.exp(-np.abs(z) / hd) * grad
    # cumulative extinction from the observer side (t grows away from the observer), trapezoid rule
    a_t = kappa * np.concatenate(([0.0], np.cumsum(0.5 * (dust[1:] + dust[:-1]) * np.diff(t))))
    out = np.zeros(len(lf))
    for i, (rho, lo) in enumerate(zip(lf, bin_lo)):
        total = 0.0
        for k in range(10):
            m = lo + (k + 0.5) / 10.0 + mu + a_t
            total += np.trapezoid(dens * completeness(m, m50, instrument["completeness_width_mag_generator"] if width is None else width), t) / 10.0
        out[i] = rho * area * total
    return out


def observe(lf, bin_lo, world, incl_deg, kappa, m50, instrument, disc, rng):
    """Poisson draw of the counts per bin."""
    return rng.poisson(expected_counts(lf, bin_lo, world, incl_deg, kappa, m50, instrument, disc))


def apparent_counts(lf, bin_lo, world, incl_deg, kappa, m50, instrument, disc, edges, width=None, complete=True):
    """Expected number of stars per bin of apparent magnitude (`edges`) in the aperture, the observed magnitude being M + mu + A(t).

    The same world as expected_counts; each M_G bin is split in ten parts. With complete=False the completeness curve is not applied.
    """
    d_kpc = instrument["distance_kpc"]
    a_pc = pc_per_arcsec(d_kpc) * instrument["aperture_arcsec"] / 2.0
    area = math.pi * a_pc * a_pc
    mu = 5.0 * math.log10(d_kpc * PC_PER_KPC) - 5.0
    c, s = math.cos(math.radians(incl_deg)), math.sin(math.radians(incl_deg))
    h = world["h_kpc"] * PC_PER_KPC
    hd = h * world["dust_height_over_star_height"]
    psi = math.radians(disc["los_horizontal_angle_deg"])
    rc = disc["R_c_kpc"] * PC_PER_KPC
    rd = disc["radial_scale_length_kpc"] * PC_PER_KPC
    tmax = 12.0 * h / c
    t = np.linspace(-tmax, tmax, 16001)
    z = t * c
    x, y = rc + t * s * math.cos(psi), t * s * math.sin(psi)
    grad = np.exp(-(np.hypot(x, y) - rc) / rd) if world["radial_gradient"] else np.ones_like(t)
    dens = np.exp(-np.abs(z) / h) * grad
    dust = np.exp(-np.abs(z) / hd) * grad
    dt = np.diff(t)
    a_t = kappa * np.concatenate(([0.0], np.cumsum(0.5 * (dust[1:] + dust[:-1]) * dt)))
    w = instrument["completeness_width_mag_generator"] if width is None else width
    wt = 0.5 * np.concatenate(([dt[0]], dt[1:] + dt[:-1], [dt[-1]]))  # quadrature weights of the line-of-sight grid
    out = np.zeros(len(edges) - 1)
    for rho, lo in zip(lf, bin_lo):
        for k in range(10):
            m = lo + (k + 0.5) / 10.0 + mu + a_t
            weight = rho * area * dens * wt / 10.0
            if complete:
                weight = weight * completeness(m, m50, w)
            out += np.histogram(m, bins=edges, weights=weight)[0]
    return out
