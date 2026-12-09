#!/usr/bin/env python3
"""build_pad_views.py <recipe.json> <rtdir>: the custom pads' harness views from committed inputs (session h-harness).

For every entry of the recipe (handoff/pad_views.json) it empties the entry's out folder (tracked in git) and runs
  python3 -I scripts/harness/make_pad_views.py <gds> <cell> <spice> <out> <rtdir>/<cell> <rename ...> [--exclude=<prefix> ...]
from the repository root (PDK_ROOT, PDK set; Magic). <rtdir> gets Magic's round-trip GDS and logs (not part of the
views). It prints each command; build_handoff.py --pad-views writes the same commands into PROVENANCE.json.
"""
import json, os, shutil, subprocess, sys


def command(e, rtdir):
    return (["python3", "-I", "scripts/harness/make_pad_views.py", e["gds"], e["cell"], e["spice"], e["out"],
             os.path.join(rtdir, e["cell"])] + e.get("rename", []) + [f"--exclude={x}" for x in e.get("exclude", [])])


def main():
    recipe, rtdir = sys.argv[1:3]
    top = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    if os.path.abspath(os.getcwd()) != top:
        sys.exit(f"run from the repository root {top}")
    for e in json.load(open(recipe))["pads"]:
        shutil.rmtree(e["out"], ignore_errors=True)
        cmd = command(e, rtdir)
        print("+", " ".join(cmd), flush=True)
        r = subprocess.run(cmd, text=True, capture_output=True)
        print("\n".join(l for l in (r.stdout + r.stderr).splitlines() if "boundary was redefined" not in l)[-2000:])
        if r.returncode:
            sys.exit(f"{e['cell']}: make_pad_views.py exit {r.returncode}")


if __name__ == "__main__":
    main()
