"""I-0009 (Q-0010): numbers typed in claims against the saved tables. Usage: python analysis/q0010/check.py [--write]"""
import csv
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RES = os.path.join(ROOT, "analysis", "results")
NL = chr(10)


def table(name):
    with open(os.path.join(RES, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def claim(i):
    with open(os.path.join(ROOT, "claims", i + ".md"), encoding="utf-8") as f:
        return f.read()


def checks():
    v = table("q0005.csv")
    g = lambda sph, feat: float(next(r["value"] for r in v if r["sphere"] == sph and r["feature"] == feat))
    n = lambda sph, feat: int(next(r["n"] for r in v if r["sphere"] == sph and r["feature"] == feat))
    d = "density M_G<8 (stars per pc3)"
    out = []
    out.append(("C-0033", "217,965", f"{n('reference', d):,}"))
    out.append(("C-0033", "0.014443", f"{g('reference', d):.6f}"))
    out.append(("C-0033", "36.17", f"{g('reference', 'velocity dispersion U (km/s)'):.2f}"))
    out.append(("C-0033", "26.84", f"{g('reference', 'velocity dispersion V (km/s)'):.2f}"))
    out.append(("C-0033", "19.07", f"{g('reference', 'velocity dispersion W (km/s)'):.2f}"))
    out.append(("C-0033", "203,829", f"{n('reference', 'velocity dispersion U (km/s)'):,}"))
    out.append(("C-0034", "167,065", f"{n('holdout', d):,}"))
    out.append(("C-0034", "0.011070", f"{g('holdout', d):.6f}"))
    out.append(("C-0034", "0.77 of the reference", f"{g('holdout', d) / g('reference', d):.2f} of the reference"))
    out.append(("C-0034", "0.307 against 0.071", f"{g('holdout', 'median extinction A_G (mag)'):.3f} against {g('reference', 'median extinction A_G (mag)'):.3f}"))
    out.append(("C-0034", "-0.180 against -0.096", f"{g('holdout', 'median [M/H] (dex)'):.3f} against {g('reference', 'median [M/H] (dex)'):.3f}"))
    ratios = [g("holdout", r["feature"]) / g("reference", r["feature"]) for r in v if r["sphere"] == "reference" and r["feature"].startswith("luminosity")]
    out.append(("C-0034", "0.62 to 0.81", f"{min(ratios):.2f} to {max(ratios):.2f}"))
    t = table("q0009.csv")
    sel = lambda w, var, bins, i=None: [r for r in t if r["world"] == w and r["variant"] == var and int(r["bin_M_G_lo"]) in bins and (i is None or int(r["inclination_deg"]) == i)]
    b = (-2, -1, 0, 1)
    x = sel("matched", "known", b)
    out.append(("C-0037", "0.041 to 0.151", f"{min(float(r['median_sd_dex']) for r in x):.3f} to {max(float(r['median_sd_dex']) for r in x):.3f}"))
    out.append(("C-0037", "0.778 to 0.867", f"{min(float(r['coverage_90']) for r in x):.3f} to {max(float(r['coverage_90']) for r in x):.3f}"))
    x = sel("matched", "marginalised", b, 77)
    out.append(("C-0038", "0.377 to 0.586 at 77 degrees", f"{min(float(r['median_sd_dex']) for r in x):.3f} to {max(float(r['median_sd_dex']) for r in x):.3f} at 77 degrees"))
    x = sel("mismatched", "known", b)
    out.append(("C-0041", "coverage of the 90 percent interval of 0.00 to 0.36", f"coverage of the 90 percent interval of {min(float(r['coverage_90']) for r in x):.2f} to {max(float(r['coverage_90']) for r in x):.2f}"))
    for i, txt in ((30, "0.090 to 0.120 dex at 30"), (77, "0.195 to 0.360 at 77")):
        y = sel("mismatched", "known", b, i)
        lo, hi = min(float(r["median_log10_ratio"]) for r in y), max(float(r["median_log10_ratio"]) for r in y)
        out.append(("C-0041", txt, f"{lo:.3f} to {hi:.3f}" + (" dex at 30" if i == 30 else " at 77")))
    x = sel("matched", "known", (3, 4, 5, 6, 7))
    out.append(("C-0040", "0.46 to 1.50 dex with the dust density known", f"{min(float(r['median_sd_dex']) for r in x):.2f} to {max(float(r['median_sd_dex']) for r in x):.2f} dex with the dust density known"))
    return out


def rows():
    res = []
    for cid, typed, computed in checks():
        res.append({"claim": cid, "typed": typed, "computed": computed, "status": "same" if typed == computed else "DIFFERS" if typed in claim(cid) else "not in statement"})
    return res


def main(argv):
    r = rows()
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(r[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(r)
    print(buf.getvalue())
    if "--write" in argv:
        with open(os.path.join(RES, "q0010.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
