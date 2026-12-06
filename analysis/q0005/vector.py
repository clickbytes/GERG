"""I-0007 (Q-0005): SOL-500 as a vector of features from Gaia DR3, and a holdout sphere.

Usage:
  python analysis/q0005/vector.py --fetch    query the TAP service, keep the rows in external/, log the queries
  python analysis/q0005/vector.py --write    compute the vector from the kept rows and write analysis/results/q0005.csv
The rows are not committed (external/ is ignored by git); data/inputs.tsv holds their checksums.
"""
import csv
import datetime
import hashlib
import io
import json
import math
import os
import sys
import urllib.parse
import urllib.request

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.path.join(ROOT, "analysis", "q0005", "manifest.json")
EXT = os.path.join(ROOT, "external")
RESULT = os.path.join(ROOT, "analysis", "results", "q0005.csv")
QUERIES = os.path.join(ROOT, "analysis", "results", "q0005_queries.csv")
INPUTS = os.path.join(ROOT, "data", "inputs.tsv")
TAP = "https://gea.esac.esa.int/tap-server/tap/async"
NL = chr(10)
COLUMNS = "source_id,l,b,parallax,pmra,pmdec,radial_velocity,phot_g_mean_mag,ag_gspphot,mh_gspphot,ra,dec"


def load():
    with open(MANIFEST, encoding="utf-8") as f:
        return json.load(f)


def adql(m, centre_xyz):
    """The text of the query for a sphere: every star with parallax over error above the cut, M_G below the cut, inside the sphere."""
    r = m["reference_sphere"]["radius_pc"]
    dc = math.sqrt(sum(c * c for c in centre_xyz))
    plx_lo = 1000.0 / (dc + r)
    plx_hi = 1000.0 / max(dc - r, 1.0)
    cx, cy, cz = centre_xyz
    d = "(1000.0/parallax)"
    x = f"({d}*COS(RADIANS(b))*COS(RADIANS(l)))"
    y = f"({d}*COS(RADIANS(b))*SIN(RADIANS(l)))"
    z = f"({d}*SIN(RADIANS(b)))"
    return (f"SELECT {COLUMNS} FROM gaiadr3.gaia_source WHERE parallax>{plx_lo:.5f} AND parallax<{plx_hi:.5f} "
            f"AND parallax_over_error>{m['cuts']['parallax_over_error_min']} "
            f"AND phot_g_mean_mag+5*LOG10(parallax)-10<{m['completeness_cut']['absolute_G_max']} "
            f"AND POWER({x}-({cx}),2)+POWER({y}-({cy}),2)+POWER({z}-({cz}),2)<{r * r:.3f}")


def spheres(m):
    return {"reference": (0.0, 0.0, 0.0), "holdout": tuple(m["holdout_sphere"]["centre_pc_galactic_xyz"])}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(q, path):
    """Asynchronous TAP job (the synchronous service stops at 50000 rows): submit, poll until COMPLETED, copy the result."""
    import re
    import time
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN", "MAXREC": "3000000", "QUERY": q}).encode()

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        resp = opener.open(urllib.request.Request(TAP, data=data), timeout=300)
        job = resp.headers.get("Location") or resp.geturl()
    except urllib.error.HTTPError as e:
        job = e.headers.get("Location")
        if not job:
            raise
    job = job.replace("http://", "https://")
    while True:
        phase = urllib.request.urlopen(job + "/phase", timeout=300).read().decode().strip()
        print("job", job.rsplit("/", 1)[-1], phase, flush=True)
        if phase == "COMPLETED":
            break
        if phase in ("ERROR", "ABORTED"):
            raise RuntimeError(urllib.request.urlopen(job, timeout=300).read().decode()[:2000])
        time.sleep(20)
    with urllib.request.urlopen(job + "/results/result", timeout=3000) as resp, open(path, "wb") as f:
        while True:
            chunk = resp.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)


def fetch(m):
    os.makedirs(EXT, exist_ok=True)
    log, inputs = [], []
    for name, c in spheres(m).items():
        q = adql(m, c)
        path = os.path.join(EXT, f"q0005_{name}.csv")
        download(q, path)
        with open(path, encoding="utf-8") as f:
            rows = sum(1 for _ in f) - 1
        today = datetime.date.today().isoformat()
        log.append({"sphere": name, "date": today, "rows": rows, "query": q})
        inputs.append(f"external/q0005_{name}.csv{chr(9)}Gaia DR3 TAP query of analysis/results/q0005_queries.csv{chr(9)}{today}{chr(9)}{os.path.getsize(path)}{chr(9)}{sha256(path)}")
        print(name, rows, "rows")
    with open(QUERIES, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["sphere", "date", "rows", "query"], lineterminator=NL)
        w.writeheader()
        w.writerows(log)
    with open(INPUTS, encoding="utf-8") as f:
        keep = [l for l in f.read().split(NL) if l and "q0005_" not in l]
    with open(INPUTS, "w", encoding="utf-8", newline="") as f:
        f.write(NL.join(keep + inputs) + NL)


def read_rows(path):
    cols = COLUMNS.split(",")
    with open(path, encoding="utf-8") as f:
        header = f.readline().strip().split(",")
        assert header == cols, header
        arr = np.genfromtxt(f, delimiter=",", dtype=float, filling_values=np.nan)
    return {c: arr[:, i] for i, c in enumerate(cols)} if arr.ndim == 2 else {c: arr[i:i + 1] for i, c in enumerate(cols)}


# ICRS to Galactic rotation (the Hipparcos definition), the rows are the Galactic axes in ICRS.
A_G = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                [+0.4941094278755837, -0.4448296299600112, +0.7469822444972189],
                [-0.8676661490190047, -0.1980763734312015, +0.4559837761750669]])
K = 4.740470446


def uvw(d):
    """Heliocentric Galactic velocities (U, V, W), km/s, from ra, dec, proper motions (mas/yr), parallax (mas) and radial velocity."""
    ra, dec = np.radians(d["ra"]), np.radians(d["dec"])
    k = K / d["parallax"]
    vr, va, vd = d["radial_velocity"], k * d["pmra"], k * d["pmdec"]
    p = np.array([-np.sin(ra), np.cos(ra), np.zeros_like(ra)])
    q = np.array([-np.cos(ra) * np.sin(dec), -np.sin(ra) * np.sin(dec), np.cos(dec)])
    r = np.array([np.cos(ra) * np.cos(dec), np.sin(ra) * np.cos(dec), np.sin(dec)])
    v = r * vr + p * va + q * vd
    return (A_G @ v)


def inside(m, d, centre):
    """Recompute membership from the rows: the sphere is a property of the stars, not only of the query text."""
    dist = 1000.0 / d["parallax"]
    l, b = np.radians(d["l"]), np.radians(d["b"])
    xyz = np.array([dist * np.cos(b) * np.cos(l), dist * np.cos(b) * np.sin(l), dist * np.sin(b)])
    c = np.array(centre)[:, None]
    return ((xyz - c) ** 2).sum(axis=0) < m["reference_sphere"]["radius_pc"] ** 2


def abs_g(d):
    return d["phot_g_mean_mag"] + 5 * np.log10(d["parallax"]) - 10


def boot(f, x, n=200, seed=0):
    rng = np.random.default_rng(seed)
    v = [f(x[rng.integers(0, len(x), len(x))]) for _ in range(n)]
    return float(np.std(v))


def features(m, d, centre):
    """The vector of one sphere: a list of (layer, feature, value, uncertainty, n, status, note)."""
    sel = inside(m, d, centre)
    d = {k: v[sel] for k, v in d.items()}
    mg = abs_g(d)
    vol = 4.0 / 3.0 * math.pi * m["reference_sphere"]["radius_pc"] ** 3
    n = len(mg)
    out = [("stars", "density M_G<8 (stars per pc3)", n / vol, math.sqrt(n) / vol, n, "measured",
            "Poisson; parallax over error above 10 removes stars: a lower limit on the density")]
    edges = np.arange(-2, 9)
    counts, _ = np.histogram(mg, edges)
    for lo, c in zip(edges[:-1], counts):
        out.append(("stars", f"luminosity function, M_G {lo} to {lo + 1} (stars per pc3)", c / vol, math.sqrt(max(c, 1)) / vol, int(c), "measured", "Poisson"))
    rv = ~np.isnan(d["radial_velocity"])
    if rv.sum() > 100:
        u = uvw({k: v[rv] for k, v in d.items()})
        for name, comp in zip(("U", "V", "W"), u):
            out.append(("kinematics", f"velocity dispersion {name} (km/s)", float(np.std(comp)), boot(np.std, comp), int(rv.sum()), "measured",
                        "stars with a Gaia radial velocity only; a bright-star subset; heliocentric, so the asymmetric drift is not removed"))
    else:
        out.append(("kinematics", "velocity dispersion", float("nan"), float("nan"), int(rv.sum()), "unknown", "too few radial velocities"))
    for name, col, layer in (("median extinction A_G (mag)", "ag_gspphot", "dust"), ("median [M/H] (dex)", "mh_gspphot", "chemistry")):
        x = d[col][~np.isnan(d[col])]
        if len(x) > 100:
            out.append((layer, name, float(np.median(x)), boot(np.median, x), int(len(x)), "inferred",
                        "GSP-Phot, model dependent; the fraction of stars with a value is " + f"{len(x) / max(n, 1):.2f}"))
        else:
            out.append((layer, name, float("nan"), float("nan"), int(len(x)), "unknown", "too few values"))
    for layer, what in (("history", "star formation history"), ("gas", "HI, H2, ionised gas, hot plasma"), ("fields", "magnetic field, UV, X-ray"), ("structure", "spatial organisation")):
        out.append((layer, what, float("nan"), float("nan"), 0, "unknown", "no data fetched or no method in this iteration"))
    return out


def table(m, data):
    rows = []
    for name, c in spheres(m).items():
        for layer, feat, v, e, n, st, note in features(m, data[name], c):
            rows.append({"sphere": name, "layer": layer, "feature": feat, "value": "" if math.isnan(v) else f"{v:.6g}",
                         "uncertainty": "" if math.isnan(e) else f"{e:.3g}", "n": n, "status": st, "note": note})
    return rows


def table_rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def to_csv(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def value(rows, sphere, feature):
    return next(float(r["value"]) for r in rows if r["sphere"] == sphere and r["feature"] == feature)


def outcome(m, rows):
    """1: layers filled as expected and the holdout inside the thresholds; 2: a layer expected filled is unknown; 3: the holdout is outside a threshold."""
    status = {}
    for r in rows:
        if r["sphere"] == "reference":
            status.setdefault(r["layer"], set()).add(r["status"])
    if any(status[layer] != {st} for layer, st in m["expected_status"].items()):
        return 2
    t = m["thresholds"]
    dens = "density M_G<8 (stars per pc3)"
    ok = t["density_ratio_holdout_over_reference"][0] <= value(rows, "holdout", dens) / value(rows, "reference", dens) <= t["density_ratio_holdout_over_reference"][1]
    for r in rows:
        if r["sphere"] == "reference" and r["feature"].startswith("luminosity function"):
            h = value(rows, "holdout", r["feature"])
            ok = ok and abs(h - float(r["value"])) / float(r["value"]) <= t["lf_max_relative_difference_per_bin"]
        if r["sphere"] == "reference" and r["feature"].startswith("velocity dispersion"):
            ratio = value(rows, "holdout", r["feature"]) / float(r["value"])
            ok = ok and t["dispersion_ratio"][0] <= ratio <= t["dispersion_ratio"][1]
    return 1 if ok else 3


def load_data(m):
    return {name: read_rows(os.path.join(EXT, f"q0005_{name}.csv")) for name in spheres(m)}


def main(argv):
    m = load()
    if "--fetch" in argv:
        fetch(m)
    if "--write" in argv:
        text = to_csv(table(m, load_data(m)))
        with open(RESULT, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print("outcome of the prediction:", outcome(m, table_rows(text)))


if __name__ == "__main__":
    main(sys.argv[1:])
