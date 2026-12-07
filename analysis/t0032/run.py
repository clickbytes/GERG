"""T-0032: ten most cited abstracts of each query of analysis/t0032/manifest.json, from NASA ADS.

Usage: python -X utf8 -I analysis/t0032/run.py [--write]
The token is read from ~/.ads_token and is never written.
"""
import csv
import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NL = chr(10)


def search(token, query, rows, fields):
    url = "https://api.adsabs.harvard.edu/v1/search/query?" + urllib.parse.urlencode(
        {"q": query, "fl": ",".join(fields), "rows": rows, "sort": "citation_count desc"})
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token})
    err = None
    for _ in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=150))["response"]["docs"]
        except Exception as e:
            err = e
            time.sleep(6)
    return "ERROR " + type(err).__name__


def main(argv):
    man = json.load(open(os.path.join(HERE, "manifest.json"), encoding="utf-8"))
    token = open(os.path.expanduser("~/.ads_token")).read().strip()
    rows, md = [], ["# Search (n) NASA ADS: galactic habitable zone and environment similarity (T-0032)", "",
                    "Date 2026-12-07; analysis/t0032/manifest.json; ten most cited works per query; abstracts shortened to 500 characters; classification by the agent, from abstracts only.", ""]
    for label, q in man["queries"].items():
        docs = search(token, q, man["rows_per_query"], man["fields"])
        md += ["## " + label, "", "`%s`" % q, ""]
        if isinstance(docs, str):
            md += [docs, ""]
            rows.append({"query": label, "rank": "", "bibcode": docs, "year": "", "first_author": "", "title": "", "citations": ""})
            continue
        for rank, d in enumerate(docs, 1):
            title = d.get("title", [""])[0]
            ab = (d.get("abstract") or "").replace(NL, " ")[:500]
            md.append("%d. %s %s (%s), %s [%s citations]. %s" % (rank, d.get("first_author", ""), d.get("year", ""), d.get("bibcode", ""), title, d.get("citation_count", 0), ab))
            rows.append({"query": label, "rank": rank, "bibcode": d.get("bibcode", ""), "year": d.get("year", ""),
                         "first_author": d.get("first_author", ""), "title": title, "citations": d.get("citation_count", 0)})
        md.append("")
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator=NL)
    w.writeheader()
    w.writerows(rows)
    print("queries:", len(man["queries"]), "rows:", len(rows), "errors:", sum(1 for r in rows if str(r["bibcode"]).startswith("ERROR")))
    if "--write" in argv:
        with open(os.path.join(ROOT, "sources", "searches", "2026-12-07-n-ads-habitable-zone.md"), "w", encoding="utf-8", newline="") as f:
            f.write(NL.join(md) + NL)
        with open(os.path.join(ROOT, "analysis", "results", "t0032.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(buf.getvalue())


if __name__ == "__main__":
    main(sys.argv[1:])
