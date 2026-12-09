#!/usr/bin/env python3
"""make_readme_table.py <package dir>: write the provenance table of <package dir>/PROVENANCE.json into
<package dir>/README.md between the lines '<!-- PROVENANCE BEGIN -->' and '<!-- PROVENANCE END -->' (session h-harness)."""
import json
import os
import sys

d = sys.argv[1]
prov = json.load(open(os.path.join(d, "PROVENANCE.json")))
rows = ["| file here | sha256 (of the file here) | made from (repository @ commit, path) | how |", "|---|---|---|---|"]


def src(m):
    repo = (m.get("repo") or "").replace("https://github.com/", "").removesuffix(".git") or "(no git)"
    for pfx in ("http://local_proxy@127.0.0.1:", ):
        if pfx in repo:
            repo = repo.split("/git/", 1)[-1]
    c = (m.get("commit") or "")[:7]
    dirty = " **(uncommitted changes at build time)**" if m.get("uncommitted_changes") else ""
    return f"`{repo}` @ `{c}`, `{m.get('path')}`{dirty}"


for f in sorted(prov["files"]):
    e = prov["files"][f]
    mf = e["made_from"]
    if "slot_src" in mf:
        s = src(mf["slot_src"])
        if mf.get("blocks"):
            s += "; blocks " + ", ".join(f"`{b}`" for b in mf["blocks"])
    else:
        s = src(mf)
    how = e["how"]
    if e.get("view_made_by"):
        vm = e["view_made_by"]
        how += ("; view made by `" + vm["command"].split(", i.e. ")[0] + "` from " +
                " and ".join(src(vm["inputs"][k]) for k in ("gds", "spice")))
    rows.append(f"| `{f}` | `{e['sha256']}` | {s} | {how} |")
for name, b in sorted(prov["inputs"].get("block_gds", {}).items()):
    rows.append(f"| (block `{name}`, cell `{b['cell']}` at {b['at']}, role {b['role']}) | `{b['sha256']}` | {src(b)} | "
                f"instance in `slot_16` |")
p = os.path.join(d, "README.md")
s = open(p).read()
a, rest = s.split("<!-- PROVENANCE BEGIN -->", 1)
_, b = rest.split("<!-- PROVENANCE END -->", 1)
open(p, "w").write(a + "<!-- PROVENANCE BEGIN -->\n" + "\n".join(rows) + "\n<!-- PROVENANCE END -->" + b)
print("table rows", len(rows) - 2)
