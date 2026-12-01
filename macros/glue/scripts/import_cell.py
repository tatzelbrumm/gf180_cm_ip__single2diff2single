#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Import one cell of a harness IP repository into macros/glue/<cell>/, unchanged.

    import_cell.py <source repo checkout> <cell> [--sch-deps a,b] [--repo-url URL]

Copies, byte for byte:
  <repo>/xschem/<cell>.sch, .sym (+ --sch-deps schematics/symbols)  -> <cell>/schematic/xschem/
  <repo>/magic/<cell>.mag and every .mag it uses from the repository  -> <cell>/layout/magic/ (same relative paths)
Cells used from the PDK ($PDKPATH/libs.ref/...) are not copied; Magic reads them from the PDK.
Then converts the Magic layout to <cell>/layout/<cell>.gds with Magic (load, expand, gds write; nothing edited),
and writes <cell>/PROVENANCE.md: repository, commit, path, licence and sha256 of every copied file.
Needs the PDK environment (PDK_ROOT, PDK, PDKPATH) and a working magic.
"""
import argparse, hashlib, os, re, shutil, subprocess, sys, datetime

ap = argparse.ArgumentParser()
ap.add_argument("repo"); ap.add_argument("cell")
ap.add_argument("--sch-deps", default="", help="comma list of further schematic names to copy (sub-schematics)")
ap.add_argument("--repo-url", default=None)
ap.add_argument("--dest", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
a = ap.parse_args()

repo = os.path.abspath(a.repo); cell = a.cell
dest = os.path.abspath(os.path.join(a.dest, cell))
git = lambda *x: subprocess.run(["git", "-C", repo, *x], capture_output=True, text=True).stdout.strip()
commit = git("rev-parse", "HEAD")
url = a.repo_url or git("remote", "get-url", "origin")
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
copied = []  # (relative source path, destination path)

def copy(src_rel, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(repo, src_rel), dst)
    copied.append((src_rel, os.path.relpath(dst, dest)))

# schematics and symbols
for name in [cell] + [d for d in a.sch_deps.split(",") if d]:
    for ext in (".sch", ".sym"):
        rel = os.path.join("xschem", name + ext)
        if os.path.exists(os.path.join(repo, rel)):
            copy(rel, os.path.join(dest, "schematic", "xschem", name + ext))

# magic layout and the repository subcells it uses (recursively)
magdir = os.path.join(repo, "magic")
seen = set()
def walk(relpath):
    # relpath: path relative to magic/, without .mag
    if relpath in seen: return
    seen.add(relpath)
    src = os.path.join(magdir, relpath + ".mag")
    copy(os.path.relpath(src, repo), os.path.join(dest, "layout", "magic", relpath + ".mag"))
    here = os.path.dirname(relpath)
    lastpath = {}
    for line in open(src):
        m = re.match(r"^use\s+(\S+)\s+\S+(?:\s+(\S+))?", line)
        if not m: continue
        sub, path = m.group(1), m.group(2)
        if path is None: path = lastpath.get(sub, here)  # magic: no path = same as earlier use / same directory
        lastpath[sub] = path
        if path.startswith("$PDKPATH") or path.startswith("$PDK_ROOT") or path.startswith("/"):
            continue  # PDK cell, read from the PDK
        cand = os.path.normpath(os.path.join(here, path, sub))
        if not os.path.exists(os.path.join(magdir, cand + ".mag")):
            cand2 = os.path.normpath(os.path.join(here, sub))
            if os.path.exists(os.path.join(magdir, cand2 + ".mag")): cand = cand2
            else: sys.exit(f"cannot resolve subcell {sub} (path {path}) used in {relpath}")
        walk(cand)
walk(cell)

# convert to GDS with magic
lay = os.path.join(dest, "layout")
tcl = f"load {cell}\nselect top cell\nexpand\ngds write {lay}/{cell}.gds\nquit -noprompt\n"
rc = os.path.join(os.environ["PDKPATH"], "libs.tech", "magic", os.environ["PDK"] + ".magicrc")
os.makedirs(os.path.join(dest, "verification", "import"), exist_ok=True)
log = os.path.join(dest, "verification", "import", f"{cell}.gdswrite.log")
with open(log, "w") as f:
    subprocess.run(["magic", "-dnull", "-noconsole", "-rcfile", rc], input=tcl, text=True,
                   cwd=os.path.join(lay, "magic"), stdout=f, stderr=subprocess.STDOUT, check=True)
if not os.path.exists(os.path.join(lay, cell + ".gds")): sys.exit(f"no GDS written, see {log}")
magver = subprocess.run(["magic", "--version"], capture_output=True, text=True).stdout.strip()

licence = "Apache-2.0 (LICENSE of the source repository, copied as macros/glue/LICENSES/Apache-2.0.txt)"
with open(os.path.join(dest, "PROVENANCE.md"), "w") as f:
    f.write(f"# Provenance of `{cell}`\n\n")
    f.write(f"Taken unchanged from `{url}`, commit `{commit}`, licence {licence}.\n")
    f.write("Copyright: Open Circuit Design, LLC (R. Timothy Edwards), per the source repositories' README and documentation.\n\n")
    f.write(f"Imported {datetime.date.today().isoformat()} by `macros/glue/scripts/import_cell.py`. "
            f"`layout/{cell}.gds` was written by Magic {magver} from `layout/magic/{cell}.mag` (load, expand, gds write; "
            "PDK cells read from the installed PDK).\n\n")
    f.write("| source path | file here | sha256 |\n| --- | --- | --- |\n")
    for s, d in copied:
        f.write(f"| `{s}` | `{d}` | `{sha(os.path.join(repo, s))}` |\n")
    f.write(f"| (generated) | `layout/{cell}.gds` | `{sha(os.path.join(lay, cell + '.gds'))}` |\n")
print(f"{cell}: {len(copied)} files copied, GDS {os.path.getsize(os.path.join(lay, cell + '.gds'))} bytes")
