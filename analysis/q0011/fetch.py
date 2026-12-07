"""Fetch a large file by parallel range requests (a single stream from the archive runs at about 50 kB/s).

Usage: python analysis/q0011/fetch.py URL OUT [workers]   writes OUT, then OUT.sha256
"""
import hashlib
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

CHUNK = 8 * 1024 * 1024


def size_of(url):
    req = urllib.request.Request(url, method="HEAD")
    return int(urllib.request.urlopen(req, timeout=60).headers["Content-Length"])


def get(url, a, b, tries=6):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"})
            data = urllib.request.urlopen(req, timeout=120).read()
            if len(data) == b - a + 1:
                return data
        except Exception:
            pass
    raise RuntimeError(f"range {a}-{b} failed")


def main(url, out, workers=16):
    n = size_of(url)
    mode = "r+b" if os.path.exists(out) else "w+b"
    with open(out, mode) as f:
        f.truncate(n)
        done = set()
        marker = out + ".parts"
        if os.path.exists(marker):
            done = {int(x) for x in open(marker).read().split()}
        starts = [s for s in range(0, n, CHUNK) if s not in done]

        def work(s):
            data = get(url, s, min(s + CHUNK, n) - 1)
            return s, data

        with ThreadPoolExecutor(workers) as ex, open(marker, "a") as mk:
            for k, (s, data) in enumerate(ex.map(work, starts)):
                f.seek(s)
                f.write(data)
                mk.write(f"{s}\n")
                mk.flush()
                if k % 10 == 0:
                    print(f"{(len(done) + k + 1) * CHUNK / n:.1%}", flush=True)
    h = hashlib.sha256()
    with open(out, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    open(out + ".sha256", "w").write(h.hexdigest() + "\n")
    os.remove(out + ".parts")
    print("done", n, h.hexdigest())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 16)
