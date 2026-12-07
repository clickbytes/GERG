"""T-0036: which features of the Gaia vector of SOL-500 can also be measured in a region of M31 (PHAT, LGLBS).

Usage: python analysis/t0036/run.py [--write]
Reads analysis/results/q0005.csv (the sphere 'reference') and analysis/t0036/manifest.json; nothing is fetched.
"""
import csv
import io
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NL = chr(10)


def distance_modulus(kpc):
    return 5.0 * math.log10(kpc * 1000.0) - 5.0


def bin_edges(feature):
    """The M_G edges of a luminosity-function row such as 'luminosity function, M_G -2 to -1 (stars per pc3)'."""
    m = re.search(r"M_G (-?\d+) to (-?\d+)", feature)
    return (float(m.group(1)), float(m.group(2))) if m else None


def visibility(edges, limit_abs):
    lo, hi = edges
    if hi <= limit_abs:
        return "visible"
    if lo < limit_abs:
        return "partly visible"
    return "not visible"


def classify(row, man, limit_abs):
    layer, feature = row["layer"], row["feature"]
    rules = man["rules"]
    if layer == "stars" and feature.startswith("luminosity function"):
        return visibility(bin_edges(feature), limit_abs), rules["stars/luminosity function"]
    if layer == "stars":
        return "replaced", rules["stars/density"]
    key = {"kinematics": "kinematics", "dust": "dust", "chemistry": "chemistry", "history": "history", "gas": "gas",
           "fields": "fields", "structure": "structure"}[layer]
    verdict = {"kinematics": "not comparable", "dust": "partly comparable", "chemistry": "comparable", "history": "sun side unknown",
               "gas": "sun side unknown", "fields": "unknown", "structure": "unknown"}[key]
    return verdict, rules[key]


def main(argv):
    man = json.load(open(os.path.join(HERE, "manifest.json"), encoding="utf-8"))
    dm = distance_modulus(man["m31"]["distance_kpc"])
    limit_abs = man["m31"]["limit_mag_F475W"] - dm
    with open(os.path.join(ROOT, "analysis", "results", "q0005.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["sphere"] == "reference"]
    out, total, seen = [], None, 0.0
    for r in rows:
        verdict, why = classify(r, man, limit_abs)
        out.append({"layer": r["layer"], "feature": r["feature"], "value": r["value"], "uncertainty": r["uncertainty"], "status": r["status"],
                    "in_m31": verdict, "rule": why})
        if r["layer"] == "stars" and not r["feature"].startswith("luminosity function"):
            total = float(r["value"])
        if r["layer"] == "stars" and r["feature"].startswith("luminosity function") and verdict == "visible":
            seen += float(r["value"])
    share = seen / total
    groups = sorted({o["layer"] + ("/luminosity function" if o["feature"].startswith("luminosity function") else "") for o in out if o["in_m31"] in ("visible", "partly visible", "comparable", "partly comparable")})
    out.append({"layer": "summary", "feature": "distance modulus, limit M_F475W", "value": "%.2f, %.2f" % (dm, limit_abs), "uncertainty": "", "status": "derived", "in_m31": "", "rule": ""})
    out.append({"layer": "summary", "feature": "share by number of the stars M_G<8 in visible bins", "value": "%.4f" % share, "uncertainty": "", "status": "derived", "in_m31": "", "rule": "extinction of M31 ignored: an upper bound"})
    out.append({"layer": "summary", "feature": "feature groups comparable now", "value": str(len(groups)), "uncertainty": "", "status": "derived", "in_m31": ",".join(groups), "rule": ""})
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(out[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(out)
    print(buf.getvalue())
    if "--write" in argv:
        with open(os.path.join(ROOT, "analysis", "results", "t0036.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
