#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Row-by-row comparison of two CACE summaries of the same deck and parameter set (session l2-input-pad): counts of
pass / fail / error / skip per side, and every row whose status or printed min / typ / max differs, with the largest
relative change (numbers only; a row printed identically on both sides is not listed).

usage: compare_rows.py <A summary.md> <B summary.md> <label A> <label B> [out.md]
"""
import re
import sys


def rows(path):
    out = []
    for line in open(path):
        if line.startswith("| ") and not line.startswith("| :") and "Parameter" not in line:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 10:
                out.append(dict(name=c[0], res=c[2], minl=c[3], minv=c[4], typv=c[6], maxl=c[7], maxv=c[8],
                                st=c[9].split()[0] if c[9].split() else c[9]))
    return out


def num(s):
    m = re.match(r"^([-+0-9.eE]+)", s.replace("​", "").strip())
    try:
        return float(m.group(1)) if m else None
    except ValueError:
        return None


def counts(rs):
    c = {}
    for r in rs:
        c[r["st"]] = c.get(r["st"], 0) + 1
    return c


def main():
    pa, pb, la, lb = sys.argv[1:5]
    a, b = rows(pa), rows(pb)
    assert len(a) == len(b), (len(a), len(b))
    L = [f"Rows: {len(a)}. {la}: {counts(a)}. {lb}: {counts(b)}.", "",
         f"| # | Parameter | Result | Limits (min / max) | {la}: min / typ / max | {lb}: min / typ / max | Status {la} / {lb} | largest relative change |",
         "| ---: | --- | --- | --- | --- | --- | --- | ---: |"]
    nd = 0
    for i, (x, y) in enumerate(zip(a, b), 1):
        assert x["name"] == y["name"] and x["res"] == y["res"], (i, x["name"], y["name"])
        if (x["minv"], x["typv"], x["maxv"], x["st"]) == (y["minv"], y["typv"], y["maxv"], y["st"]):
            continue
        nd += 1
        rel = []
        for k in ("minv", "typv", "maxv"):
            p, q = num(x[k]), num(y[k])
            if p is not None and q is not None and q != 0:
                rel.append(abs(p - q) / abs(q))
        r = f"{max(rel) * 100:.1f} %" if rel else "-"
        L.append(f"| {i} | {x['name']} | {x['res']} | {x['minl']} / {x['maxl']} | {x['minv']} / {x['typv']} / {x['maxv']} | "
                 f"{y['minv']} / {y['typv']} / {y['maxv']} | {x['st']} / {y['st']} | {r} |")
    L.insert(1, f"Rows that differ (status or a printed number): {nd}.")
    txt = "\n".join(L) + "\n"
    print(txt)
    if len(sys.argv) > 5:
        open(sys.argv[5], "w").write(txt)


if __name__ == "__main__":
    main()
