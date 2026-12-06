#!/usr/bin/env python3
"""Working geometry of M31 and of the SOL-R template: the numbers the design documents quote.

Standard library only. Every input is the working assumption of C-0002 (distance, inclination)
or a parameter of the design (template radius, disc radius, cell side). None is measured here.

    python analysis/geometry.py            print the table
    python analysis/geometry.py --write    write analysis/results/geometry.csv

The test tests/test_geometry.py regenerates the table and compares it with the saved file,
and checks the two quoted results by a second, independent construction.
"""

import csv
import io
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "results", "geometry.csv")

# Unit definitions (IAU 2012 / 2015): exact or defined values, not measurements.
LY_PER_PC = 3.261563777          # light-years per parsec, from 1 au = 149 597 870 700 m and the Julian year
ARCSEC_PER_RAD = 180.0 * 3600.0 / math.pi

# Working assumptions (C-0002), from the founding conversation; to be sourced by T-0005.
M31_DISTANCE_LY = 2.54e6
M31_INCLINATION_DEG = 77.0

# Design parameters (docs/SOL-R.md, docs/MODELS.md), not properties of M31.
SOL_RADIUS_LY = 500.0
DISC_RADIUS_KPC = 20.0
CELL_SIDE_LY = 1000.0


def angular_diameter_arcsec(radius_ly, distance_ly):
    """Full angle subtended by a sphere of radius_ly at distance_ly (centre), exact for a sphere."""
    return 2.0 * math.asin(radius_ly / distance_ly) * ARCSEC_PER_RAD


def emission_epoch_spread_yr(disc_radius_ly, inclination_deg):
    """Difference in light-travel time between the near and far ends of the minor axis of a thin disc.

    The minor axis tilted by the inclination i has a line-of-sight extent of 2 R sin(i); in years
    that is the same number as the extent in light-years. Valid while R << distance.
    """
    return 2.0 * disc_radius_ly * math.sin(math.radians(inclination_deg))


def rows():
    disc_radius_ly = DISC_RADIUS_KPC * 1000.0 * LY_PER_PC
    return [
        ("sol_radius_pc", SOL_RADIUS_LY / LY_PER_PC, "pc", "SOL-500 radius 500 ly in parsecs"),
        ("sol_volume_ly3", 4.0 / 3.0 * math.pi * SOL_RADIUS_LY ** 3, "ly^3", "volume of the SOL-500 sphere"),
        ("sol_angular_diameter_arcsec", angular_diameter_arcsec(SOL_RADIUS_LY, M31_DISTANCE_LY), "arcsec",
         "SOL-500 diameter seen at the working M31 distance, before deprojection (C-0003)"),
        ("emission_epoch_spread_yr", emission_epoch_spread_yr(disc_radius_ly, M31_INCLINATION_DEG), "yr",
         "near minus far end of the minor axis of a 20 kpc disc at 77 degrees (C-0004)"),
        ("sol_light_crossing_yr", 2.0 * SOL_RADIUS_LY, "yr", "largest light-path difference inside SOL-500"),
        ("disc_cells", math.pi * disc_radius_ly ** 2 / CELL_SIDE_LY ** 2, "cells",
         "square cells of side 1000 ly covering a face-on disc of radius 20 kpc"),
    ]


def table():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["quantity", "value", "unit", "what"])
    for name, value, unit, what in rows():
        w.writerow([name, "%.6g" % value, unit, what])
    return buf.getvalue()


def main(argv):
    text = table()
    if "--write" in argv:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("wrote %s" % os.path.relpath(OUT, ROOT))
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
