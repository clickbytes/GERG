"""Brick centres of PHAT from a few rows of each star catalogue read by range requests, and the deprojected radius of each."""
import math
import sys
import urllib.request

import numpy as np

sys.path.insert(0, __file__.rsplit("analysis", 1)[0] + "analysis/q0011")
import fitsmin as F  # noqa: E402

BASE = "https://archive.stsci.edu/hlsps/phat/v2/hlsp_phat_hst_wfc3-uvis-acs-wfc-wfc3-ir_{pid}-m31-b{b}_f275w-f336w-f475w-f814w-f110w-f160w_v2_st.fits"
PIDS = {"01": 12058, "02": 12073, "03": 12109, "04": 12107, "05": 12074, "06": 12105, "07": 12113, "08": 12075, "09": 12057, "10": 12111, "11": 12115, "12": 12071, "13": 12114, "14": 12072, "15": 12056, "16": 12106, "17": 12059, "18": 12108, "19": 12110, "20": 12112, "21": 12055, "22": 12076, "23": 12070}
RA0, DEC0, PA, INC, D_KPC = 10.6847, 41.2688, 38.0, 77.0, 779.0


def get(url, a, b):
    req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
    return urllib.request.urlopen(req, timeout=120).read()


def deproject(ra, dec):
    """Galactocentric radius in kpc of a point of the disc (inclination INC, position angle PA of the major axis)."""
    x = (ra - RA0) * math.cos(math.radians(DEC0)) * 3600.0  # arcsec east
    y = (dec - DEC0) * 3600.0  # arcsec north
    pa = math.radians(PA)
    major = x * math.sin(pa) + y * math.cos(pa)
    minor = x * math.cos(pa) - y * math.sin(pa)
    r = math.hypot(major, minor / math.cos(math.radians(INC)))
    return r * D_KPC * 1000.0 * math.pi / 648000.0 / 1000.0


def centre(b, samples=6, rows_each=4000):
    url = BASE.format(pid=PIDS[b], b=b)
    head = get(url, 0, 2880 * 120 - 1)
    cards, dt, off = F.first_table(head)
    n = int(cards["NAXIS2"])
    ra, dec = [], []
    for k in range(samples):
        i0 = int((n - rows_each) * (k + 0.5) / samples)
        raw = get(url, off + i0 * dt.itemsize, off + (i0 + rows_each) * dt.itemsize - 1)
        t = np.frombuffer(raw, dtype=dt)
        ra.append(t["ra"]); dec.append(t["dec"])
    ra, dec = np.concatenate(ra), np.concatenate(dec)
    return n, float(np.median(ra)), float(np.median(dec)), dt


if __name__ == "__main__":
    for b in PIDS:
        try:
            n, ra, dec, dt = centre(b)
            print(b, n, round(ra, 4), round(dec, 4), round(deproject(ra, dec), 2), flush=True)
        except Exception as e:
            print(b, "failed", repr(e)[:150], flush=True)
