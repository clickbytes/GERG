"""I-0006 (Q-0004): which candidate regions of M31 can be compared with SOL-R, from the layers that cover them.

Usage: python analysis/q0004/coverage.py [--write]   writes analysis/results/q0004.csv
A literature-level audit (coarse footprints); the rule is in analysis/q0004/manifest.json.
"""
import csv
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.path.join(ROOT, "analysis", "q0004", "manifest.json")
RESULT = os.path.join(ROOT, "analysis", "results", "q0004.csv")
NL = chr(10)


def load(path=MANIFEST):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def covers(layer, side, r_range):
    """'yes', 'no' or 'unknown' for a layer over a region-side: the side and the radius range."""
    if layer["side"] not in ("both", side):
        return "no" if layer["side"] != "unknown" else "unknown"
    if r_range is None:
        return "unknown"
    if layer["r_max_kpc"] is None:
        return "unknown" if layer["kind"] == "stars" else "yes"
    return "yes" if r_range[1] <= layer["r_max_kpc"] else ("partial" if r_range[0] < layer["r_max_kpc"] else "no")


def elements_across(m, layer):
    return None if layer["resolution_arcsec"] is None else m["sol_region_diameter_arcsec"] / layer["resolution_arcsec"]


def classify(m, region, side):
    spec = m["regions"][region]
    r = spec["r_kpc"]
    stars = [covers(l, side, r) for l in m["layers"].values() if l["kind"] == "stars"]
    if "yes" in stars:
        star_state = "yes"
    elif "unknown" in stars:
        star_state = "unknown"
    elif "partial" in stars:
        star_state = "partial"
    else:
        star_state = "no"
    confirmed = 0
    for l in m["layers"].values():
        if l["kind"] in ("gas", "dust", "uv") and l["status"] == "confirmed":
            e = elements_across(m, l)
            if covers(l, side, r) == "yes" and e is not None and e >= m["min_elements_across"]:
                confirmed += 1
    enough = confirmed >= m["min_confirmed_gas_dust_uv_layers"]
    if star_state == "unknown" or r is None:
        verdict = "unknown"
    elif star_state in ("no", "partial"):
        verdict = "not covered" if star_state == "no" else "partial"
    elif not enough:
        verdict = "not comparable"
    else:
        verdict = "comparable with a caveat" if "crowded" in spec.get("note", "") else "comparable"
    return {"region": region, "side": side, "stellar_layer": star_state, "confirmed_gas_dust_uv_layers": confirmed,
            "verdict": verdict}


def rows(m):
    return [classify(m, region, side) for region, spec in m["regions"].items() for side in spec["sides"]]


def to_csv(r):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(r[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(r)
    return buf.getvalue()


def outcome(m, table):
    get = {(r["region"], r["side"]): r["verdict"] for r in table}
    if any(get[(k, s)] not in ("comparable",) for k in ("ring 5 kpc", "between rings", "ring 10 kpc") for s in ("NE", "SW")):
        return 2
    if get[("ring 15 kpc", "SW")] == "comparable":
        return 3
    return 1


def main(argv):
    m = load()
    table = rows(m)
    text = to_csv(table)
    print(text)
    print("outcome of the prediction:", outcome(m, table))
    if "--write" in argv:
        os.makedirs(os.path.dirname(RESULT), exist_ok=True)
        with open(RESULT, "w", encoding="utf-8", newline=NL) as f:
            f.write(text)


if __name__ == "__main__":
    main(sys.argv[1:])
