"""The working geometry (analysis/geometry.py): the saved table is the script's output, and the two
quoted results agree with a second construction that shares no formula with the script."""

import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
import geometry as G  # noqa: E402


class Geometry(unittest.TestCase):
    def test_saved_table_is_the_scripts_output(self):
        with open(G.OUT, encoding="utf-8") as f:
            self.assertEqual(f.read(), G.table(), "analysis/results/geometry.csv is stale: run "
                             "`python analysis/geometry.py --write`")

    def test_sol500_angular_diameter(self):
        """C-0003: about 81 arcsec. Second construction: the two tangent points of the sphere as vectors."""
        d, r = G.M31_DISTANCE_LY, G.SOL_RADIUS_LY
        # A tangent line from the observer touches the sphere where the radius is perpendicular to it.
        half = math.atan2(r, math.sqrt(d * d - r * r))
        independent = 2.0 * half * 180.0 / math.pi * 3600.0
        value = G.angular_diameter_arcsec(r, d)
        self.assertAlmostEqual(value, independent, places=9)
        self.assertTrue(81.0 < value < 81.5, value)

    def test_angular_diameter_at_sourced_distances(self):
        """C-0031: 83.1 arcsec at 761 kpc, 80.6 at 785 kpc, 81.2 at 779 kpc, against the tangent construction."""
        for kpc, expect in ((761, 83.10), (785, 80.56), (779, 81.18)):
            d = kpc * 1000 * G.LY_PER_PC
            independent = 2.0 * math.atan2(G.SOL_RADIUS_LY, math.sqrt(d * d - G.SOL_RADIUS_LY ** 2)) * 180.0 / math.pi * 3600.0
            self.assertAlmostEqual(G.angular_diameter_arcsec(G.SOL_RADIUS_LY, d), independent, delta=0.001)
            self.assertAlmostEqual(independent, expect, delta=0.01)

    def test_emission_epoch_spread(self):
        """C-0004: about 127 thousand years. Second construction: rotate the two ends of the minor axis
        out of the sky plane by the inclination and take the difference of their line-of-sight coordinates."""
        radius = G.DISC_RADIUS_KPC * 1000.0 * G.LY_PER_PC
        i = math.radians(G.M31_INCLINATION_DEG)
        # Disc frame: minor axis along y. Sky frame: z along the line of sight; rotation about x by i.
        ends = [(0.0, +radius, 0.0), (0.0, -radius, 0.0)]
        z = [y * math.sin(i) + zz * math.cos(i) for (_x, y, zz) in ends]
        independent = abs(z[0] - z[1])  # light-years of path, hence years of travel
        value = G.emission_epoch_spread_yr(radius, G.M31_INCLINATION_DEG)
        self.assertAlmostEqual(value, independent, places=6)
        self.assertTrue(126_000 < value < 128_000, value)

    def test_a_face_on_disc_has_no_spread(self):
        """Negative control: at inclination 0 the minor axis lies in the sky plane."""
        self.assertEqual(G.emission_epoch_spread_yr(1000.0, 0.0), 0.0)


if __name__ == "__main__":
    unittest.main()
