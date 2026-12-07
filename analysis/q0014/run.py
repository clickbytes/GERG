"""I-0013 (Q-0014): run the f_red measurement on a brick, compare with the model, classify against the manifest.

Usage: python analysis/q0014/run.py BRICK [--write]
"""
import csv
import importlib.util
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
_spec = importlib.util.spec_from_file_location("q0014_fred", os.path.join(HERE, "fred.py"))
fred = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fred)
MANIFEST = os.path.join(HERE, "manifest.json")
RESULT = os.path.join(ROOT, "analysis", "results", "q0014.csv")
NL = chr(10)


def classify(rows, crit, eligible_min_reddening):
    el = [r for r in rows if float(r["median_reddening"]) >= eligible_min_reddening]
    if len(el) < crit["min_eligible_cells"]:
        return 3, el, {}
    f = np.array([float(r["f_red"]) for r in el])
    m = np.array([float(r["f_model"]) for r in el])
    d = f - m
    stats = {"eligible": len(el), "share_in_band": float(np.mean(np.abs(d) <= crit["per_cell_band"])), "mean_difference": float(np.mean(d)),
             "correlation": float(np.corrcoef(f, m)[0, 1]) if np.std(f) > 0 and np.std(m) > 0 else 0.0}
    ok = stats["share_in_band"] >= crit["share_in_band_min"] and abs(stats["mean_difference"]) <= crit["mean_difference_band"] and stats["correlation"] >= crit["correlation_min"]
    return (1 if ok else 2), el, stats


def main(argv):
    brick = argv[0]
    man_path = argv[argv.index("--manifest") + 1] if "--manifest" in argv else MANIFEST
    man = json.load(open(man_path, encoding="utf-8"))
    result = os.path.join(ROOT, "analysis", "results", argv[argv.index("--out") + 1]) if "--out" in argv else RESULT
    rows, ridge, s0 = fred.run(brick)
    out, el, stats = classify(rows, man["criteria"], 0.2)
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    print(buf.getvalue())
    print("ridge", ridge, "s0", s0, "cells", len(rows), "eligible", len(el), stats)
    print("outcome of the prediction:", out)
    if "--write" in argv:
        with open(result, "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
