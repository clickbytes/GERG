"""I-0005 (Q-0006): the ratio of the spread of emission epochs to the characteristic time of each observable.

Usage: python analysis/q0006/ratios.py [--write]   writes analysis/results/q0006.csv
"""
import csv
import io
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFEST = os.path.join(ROOT, "analysis", "q0006", "manifest.json")
RESULT = os.path.join(ROOT, "analysis", "results", "q0006.csv")
NL = chr(10)


def load(path=MANIFEST):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def spread_years(radius_ly, inclination_deg, c=1.0):
    """Spread of emission epochs along the line of sight across a sphere or disc of this radius: 2 R sin i / c."""
    return 2.0 * radius_ly * math.sin(math.radians(inclination_deg)) / c


def bound(delta_t, tau):
    """Largest relative difference of a quantity with |d ln Q / dt| <= 1/tau between epochs delta_t apart."""
    return math.expm1(delta_t / tau)


def classify(ratio, th):
    return "negligible" if ratio < th["negligible_below"] else ("needed" if ratio > th["needed_above"] else "marginal")


def rows(m):
    out = []
    for region, spec in m["regions"].items():
        dt = spread_years(spec["radius_ly"], m["inclination_deg"], m["speed_of_light_ly_per_yr"])
        for name, tau in m["characteristic_times_yr"].items():
            ratio = dt / tau
            row = {"region": region, "spread_yr": round(dt, 1), "observable": name, "tau_yr": "%g" % tau,
                   "ratio": "%.3g" % ratio, "bound_relative_change": "%.3g" % bound(dt, tau),
                   "class": classify(ratio, m["thresholds"])}
            # a factor of 10 either way, as the prediction states
            row["class_if_tau_10x_shorter"] = classify(dt / (tau / 10.0), m["thresholds"])
            row["class_if_tau_10x_longer"] = classify(dt / (tau * 10.0), m["thresholds"])
            out.append(row)
    return out


def to_csv(r):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(r[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(r)
    return buf.getvalue()


def outcome(m, table):
    """Which outcome of the prediction of I-0005 occurred."""
    disc = [r for r in table if r["region"].startswith("M31 disc")]
    slow = [r for r in disc if any(k in r["observable"] for k in ("old stars", "dust", "HI kinematic", "molecular"))]
    if any(r["class"] != "negligible" for r in slow):
        return 2
    if all(r["class"] == "negligible" for r in disc):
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
