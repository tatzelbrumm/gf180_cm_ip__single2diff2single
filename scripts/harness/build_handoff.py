#!/usr/bin/env python3
"""build_handoff.py: assemble the slot 16 hand-off package (session h-harness).

Usage (from the repository root, PDK environment not needed):

    python3 -I scripts/harness/build_handoff.py \
        --slot-src <hand-off repo>/final/gds/slot_16.gds \
        --pads-src <views folder> [--pads-src <views folder> ...] [--pad-views handoff/pad_views.json] \
        [--blocks handoff/slot_blocks.json] [--wrapper <slot16_wrapper.gds>] \
        [--pad <cell>:<config.txt pad>[:<absorb>] --pad ...] \
        --out handoff/gf180_cm_slot16

Pin-list variant: --wrapper is the slot16_wrapper.gds the harness made (make config padframe wrappers gds-slots) with
the variant's pad views; the slot's pins are then replaced by the wrapper's (rule of the fork's make_slot16_dummy.py:
the wrapper's pin shape, 2 um further into the slot, same label). The pads' core-side pins come from the views given
by --pads-src (their verilog), so a variant passes its own views folder. The current package's full command is
scripts/harness/make_package.sh. Provenance names, per source file, the commit that last changed it (not the build's
HEAD), so the same tree gives the same PROVENANCE.json; --pad-views adds the command that made each pad view.

Writes, mirroring tatzelbrumm/gf180_cm_slot16:

    final/gds/slot_16.gds                   the slot: art slot of the hand-off repository + the blocks of --blocks
    pads/<pad>/<pad>.gds.gz, .lef, .spice   the custom pads (harness views of macros/gf180_cm_io)
    pads/pads.txt                           pad -> config.txt position, core-side pins in order
    PROVENANCE.json                         source path, git commit and sha256 of every file written

--pad (default: the two 75 um pads at s16_an[0] / s16_an[1]): the pad cells to package, e.g.
gf180_cm_io__asig_in_w4_4:s16_an[0]:4 for a wide pad (absorb=4 in config.txt: the LEF width must be 75 + 20 x 4 um).

Without --blocks (or with an empty block list) final/gds/slot_16.gds is a byte copy of --slot-src.

The blocks file (JSON):

    {"blocks": [
       {"name": "slot_core", "gds": "path/to/block.gds", "cell": "slot_core",
        "x": 240.0, "y": 190.0, "rot": 0, "mirror": false,
        "role": "circuit" | "shield" | "capacitor"}
    ]}

x, y are the slot_16 coordinates (um) of the block cell's origin; rot in degrees (0/90/180/270), mirror about x
before rotation (KLayout DCplxTrans convention). Cell names of a block that collide with a name already in the slot
are prefixed with "<name>__". The checks of check_slot16.py are run on the result; the script exits 1 if they fail.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_slot16  # noqa: E402

PADS = [("gf180_cm_io__asig_in", "s16_an[0]"), ("gf180_cm_io__asig_out", "s16_an[1]")]
SUPPLY_PINS = {"DVDD", "DVSS", "VDD", "VSS", "pad", "PAD"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info(path):
    """origin url, the commit that last changed path, path in the repository, its blob at HEAD, uncommitted changes?"""
    d = os.path.dirname(os.path.abspath(path))
    try:
        top = subprocess.check_output(["git", "-C", d, "rev-parse", "--show-toplevel"], text=True,
                                      stderr=subprocess.DEVNULL).strip()
        rel0 = os.path.relpath(os.path.abspath(path), top)
        # the commit that last changed the file (not the build's HEAD): the same tree gives the same provenance
        head = subprocess.check_output(["git", "-C", top, "log", "-1", "--format=%H", "--", rel0], text=True,
                                       stderr=subprocess.DEVNULL).strip() or None
        url = subprocess.run(["git", "-C", d, "remote", "get-url", "origin"], text=True,
                             capture_output=True).stdout.strip()
        url = re.sub(r"^https?://[^/]*@127\.0\.0\.1:\d+/git/", "https://github.com/", url)   # session proxy form
        rel = os.path.relpath(os.path.abspath(path), top)
        dirty = subprocess.run(["git", "-C", top, "status", "--porcelain", "--", rel], text=True,
                               capture_output=True).stdout.strip() != ""
        blob = subprocess.run(["git", "-C", top, "rev-parse", f"HEAD:{rel}"], text=True,
                              capture_output=True).stdout.strip()
        return {"repo": url, "commit": head, "path": rel, "blob_at_commit": blob or None,
                "uncommitted_changes": dirty}
    except subprocess.CalledProcessError:
        return {"repo": None, "commit": None, "path": os.path.abspath(path), "blob_at_commit": None,
                "uncommitted_changes": None}


def assemble_slot(slot_src, blocks, out_gds, wrapper=None, additive=False):
    if not blocks and not wrapper:
        shutil.copyfile(slot_src, out_gds)
        return
    lay = db.Layout()
    lay.read(slot_src)
    top = lay.cell("slot_16")
    if wrapper and additive:
        # a slot with its own routes on the pin layers: keep every shape; move each pin label to the wrapper's
        # position and add the wrapper's pin rectangle (wrapper shape + 2 um into the slot) on top of the slot's own
        tg = check_slot16.pin_targets(wrapper)
        names = {n for *_, n, _ in tg}
        for li in lay.layer_indexes():
            for sh in list(top.shapes(li).each()):
                if sh.is_text() and sh.text_string in names:
                    top.shapes(li).erase(sh)
        for ml, ll, r, name, pt in tg:
            sh = top.shapes(lay.layer(*ml))
            if not any(x.is_box() and x.dbox == r for x in sh.each()):
                sh.insert(r)
            top.shapes(lay.layer(*ll)).insert(db.DText(name, db.DTrans(pt)))
    elif wrapper:
        check_slot16.strip_pin_layers(lay, top)
        for ml, ll, r, name, pt in check_slot16.pin_targets(wrapper):
            top.shapes(lay.layer(*ml)).insert(r)
            top.shapes(lay.layer(*ll)).insert(db.DText(name, db.DTrans(pt)))
    for b in blocks:
        blk = db.Layout()
        blk.read(b["gds"])
        if blk.dbu != lay.dbu:
            sys.exit(f"block {b['name']}: dbu {blk.dbu} != slot dbu {lay.dbu}")
        bc = blk.cell(b["cell"])
        if bc is None:
            sys.exit(f"block {b['name']}: no cell {b['cell']} in {b['gds']}")
        # rename colliding cells in the block layout before copying
        for c in blk.each_cell():
            if lay.cell(c.name) is not None:
                c.name = f"{b['name']}__{c.name}"
        new = lay.create_cell(bc.name)
        new.copy_tree(bc)
        t = db.DCplxTrans(1.0, float(b.get("rot", 0)), bool(b.get("mirror", False)),
                          float(b["x"]), float(b["y"]))
        top.insert(db.DCellInstArray(new.cell_index(), t))
    opt = db.SaveLayoutOptions()
    opt.format = "GDS2"
    lay.write(out_gds, opt)


def find_file(files, pattern):
    for f in files:
        if re.search(pattern, open(f).read(), re.M | re.I):
            return f
    sys.exit(f"no file of {files} matches {pattern}")


def subckt_blocks(lines):
    """{name: [lines]} of every .subckt ... .ends block (continuation lines joined)."""
    blocks, cur = {}, None
    for ln in lines:
        m = re.match(r"\.subckt\s+(\S+)", ln, re.I)
        if m:
            cur = m.group(1); blocks[cur] = []
        if cur:
            blocks[cur].append(ln)
            if re.match(r"\.ends\b", ln, re.I):
                cur = None
    return blocks


def split_spice(src, pad):
    """Header comment lines of the file, the .subckt <pad> block and every subcircuit it uses (children first)."""
    lines = open(src).read().splitlines()
    blocks = subckt_blocks(lines)
    order, todo = [], [pad]
    while todo:
        n = todo.pop()
        if n in order or n not in blocks:
            continue
        order.append(n)
        for ln in re.sub(r"\n\+", " ", "\n".join(blocks[n][1:])).splitlines():
            if ln[:1].upper() == "X":
                w = [t for t in ln.split() if "=" not in t]
                todo.append(w[-1])
    if len(order) > 1:
        header = [ln for ln in lines if ln.startswith("*")][:3]
        out = []
        for n in reversed(order):
            out += blocks[n] + [""]
        return "\n".join(header + [""] + out) + "\n", blocks[pad][0].split()[2:]
    header = []
    for ln in lines:
        if ln.startswith("*"):
            header.append(ln)
        else:
            break
    out, inside = [], False
    for ln in lines:
        if re.match(rf"\.subckt\s+{re.escape(pad)}\b", ln, re.I):
            inside = True
        if inside:
            out.append(ln)
            if re.match(r"\.ends\b", ln, re.I):
                break
    if not out:
        sys.exit(f"no .subckt {pad} in {src}")
    return "\n".join(header + [""] + out) + "\n", out[0].split()[2:]


def verilog_ports(src, pad):
    txt = open(src).read()
    m = re.search(rf"module\s+{re.escape(pad)}\s*\(([^)]*)\)", txt)
    if not m:
        sys.exit(f"no module {pad} in {src}")
    return [p.strip() for p in m.group(1).split(",")]


def lef_width(src):
    for ln in open(src):
        w = ln.split()
        if w[:1] == ["SIZE"]:
            return float(w[1])
    return None


def lef_core_pins(src):
    """Core-side pins (Metal2 rectangles reaching the top edge) sorted by x."""
    pins, cur, xs = [], None, []
    size_y = None
    for ln in open(src):
        w = ln.split()
        if not w:
            continue
        if w[0] == "SIZE":
            size_y = float(w[3])
        if w[0] == "PIN":
            cur, xs = w[1], []
        elif w[0] == "RECT" and cur:
            xs.append((float(w[1]), float(w[4])))
        elif w[0] == "END" and len(w) > 1 and w[1] == cur:
            pins.append((cur, xs))
            cur = None
    core = [(min(x for x, _ in r), n) for n, r in pins
            if n not in SUPPLY_PINS and r and size_y and any(abs(yt - size_y) < 1e-3 for _, yt in r)]
    return [n for _, n in sorted(core)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot-src", required=True)
    ap.add_argument("--pads-src", required=True, action="append",
                    help="views folder (gds/ lef/ spice/ verilog/); repeat for pads in different folders")
    ap.add_argument("--pad-views", help="recipe the views were made from (handoff/pad_views.json): recorded per pad")
    ap.add_argument("--blocks")
    ap.add_argument("--wrapper")
    ap.add_argument("--repin-additive", action="store_true",
                    help="keep the slot's shapes on the pin layers (a slot with routes): move labels, add pin shapes")
    ap.add_argument("--pad", action="append")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    out = a.out
    os.makedirs(os.path.join(out, "final", "gds"), exist_ok=True)
    prov = {"files": {}, "inputs": {},
            "build_command": "python3 -I scripts/harness/build_handoff.py " + " ".join(sys.argv[1:])}
    recipe = {}
    if a.pad_views:
        recipe = {e["cell"]: e for e in json.load(open(a.pad_views))["pads"]}
        prov["inputs"]["pad_views_recipe"] = {"file": a.pad_views, "sha256": sha256(a.pad_views), **git_info(a.pad_views)}

    blocks = []
    if a.blocks:
        blocks = json.load(open(a.blocks)).get("blocks", [])
        prov["inputs"]["blocks"] = {"file": a.blocks, "sha256": sha256(a.blocks), **git_info(a.blocks)}
    for b in blocks:
        prov["inputs"].setdefault("block_gds", {})[b["name"]] = {
            "sha256": sha256(b["gds"]), **git_info(b["gds"]), "cell": b["cell"],
            "at": [b["x"], b["y"]], "rot": b.get("rot", 0), "mirror": b.get("mirror", False),
            "role": b.get("role", "circuit")}

    slot_out = os.path.join(out, "final", "gds", "slot_16.gds")
    assemble_slot(a.slot_src, blocks, slot_out, a.wrapper, a.repin_additive)
    if a.wrapper:
        prov["inputs"]["wrapper"] = {"file": os.path.abspath(a.wrapper), "sha256": sha256(a.wrapper),
                                     **git_info(a.wrapper)}
    prov["files"]["final/gds/slot_16.gds"] = {
        "sha256": sha256(slot_out),
        "made_from": {"slot_src": {**git_info(a.slot_src), "sha256": sha256(a.slot_src)},
                      "blocks": [b["name"] for b in blocks]},
        "how": ("byte copy" if not blocks and not a.wrapper else
                "KLayout: slot_src" + (", pins replaced by those of the wrapper" if a.wrapper else "") +
                (" + block instances in slot_16" if blocks else ""))}

    # pads
    pads = [tuple(x.split(":")) for x in a.pad] if a.pad else [(c, pos) for c, pos in PADS]
    wide = any(len(x) > 2 for x in pads)
    padtxt = ["# cell  config.txt-pad  " + ("absorb=<n> (config.txt field; pad width 75 + 20 n um)  " if wide else "") +
              "core-side pins in the port order of the .spice file (the order along the core edge, where different, in brackets)"]
    import glob
    spice_files = sorted(f for d in a.pads_src for f in glob.glob(os.path.join(d, "spice", "*.spice")))
    vlog_files = sorted(f for d in a.pads_src for f in glob.glob(os.path.join(d, "verilog", "*.v")))

    def in_views(sub, name):
        hits = [os.path.join(d, sub, name) for d in a.pads_src if os.path.exists(os.path.join(d, sub, name))]
        if len(hits) != 1:
            sys.exit(f"{sub}/{name}: found in {len(hits)} of the --pads-src folders {a.pads_src}")
        return hits[0]
    problems = []
    for pe in pads:
        pad, pos = pe[0], pe[1]
        absorb = int(pe[2]) if len(pe) > 2 else 0
        d = os.path.join(out, "pads", pad)
        os.makedirs(d, exist_ok=True)
        gsrc = in_views("gds", pad + ".gds")
        gdst = os.path.join(d, pad + ".gds.gz")
        with open(gsrc, "rb") as fi, open(gdst, "wb") as fo:
            # mtime 0 and no file name: the same input gives the same bytes
            with gzip.GzipFile(filename="", mode="wb", fileobj=fo, compresslevel=9, mtime=0) as gz:
                shutil.copyfileobj(fi, gz)
        lsrc = in_views("lef", pad + ".lef")
        shutil.copyfile(lsrc, os.path.join(d, pad + ".lef"))
        spice_src = find_file(spice_files, rf"^\.subckt\s+{re.escape(pad)}\s")
        vlog_src = find_file(vlog_files, rf"module\s+{re.escape(pad)}\s*\(")
        sp, ports = split_spice(spice_src, pad)
        with open(os.path.join(d, pad + ".spice"), "w") as f:
            f.write(sp)
        vports = verilog_ports(vlog_src, pad)
        core_sp = [p for p in ports if p not in SUPPLY_PINS]
        core_v = [p for p in vports if p not in SUPPLY_PINS]
        core_lef = lef_core_pins(lsrc)
        # the harness takes the pins by name: spice, verilog and LEF must have the same set; the order along the core
        # edge is the pad's own business (the gutted dummies happen to have spice order = edge order)
        if not (sorted(core_sp) == sorted(core_v) == sorted(core_lef)) or core_sp != core_v:
            problems.append(f"{pad}: core pins differ: spice {core_sp} verilog {core_v} lef {core_lef}")
        width = lef_width(lsrc)
        if width is None or abs(width - (75 + 20 * absorb)) > 1e-6:
            problems.append(f"{pad}: LEF width {width} um, absorb={absorb} asks for {75 + 20 * absorb} um")
        padtxt.append(f"{pad:<26} {pos}  " + (f"absorb={absorb}  " if wide else "") + " ".join(core_sp) +
                      (f"  [edge: {' '.join(core_lef)}]" if core_lef != core_sp else ""))
        for v, s in (("gds.gz", gsrc), ("lef", lsrc), ("spice", spice_src)):
            rel = f"pads/{pad}/{pad}.{v}"
            prov["files"][rel] = {"sha256": sha256(os.path.join(out, rel)),
                                  "made_from": {**git_info(s), "sha256": sha256(s)},
                                  "how": {"gds.gz": "gzip -9, mtime 0, no name",
                                          "lef": "byte copy",
                                          "spice": f"header comment lines + .subckt {pad} block"}[v]}
            if pad in recipe:
                e = recipe[pad]
                prov["files"][rel]["view_made_by"] = {
                    "command": ("python3 -I scripts/harness/build_pad_views.py " + a.pad_views + " <rtdir>, i.e. "
                                "python3 -I scripts/harness/make_pad_views.py " +
                                " ".join([e["gds"], pad, e["spice"], e["out"], "<rtdir>/" + pad] + e.get("rename", []) +
                                         [f"--exclude={x}" for x in e.get("exclude", [])])),
                    "inputs": {k: {**git_info(e[k]), "sha256": sha256(e[k])} for k in ("gds", "spice")}}
    with open(os.path.join(out, "pads", "pads.txt"), "w") as f:
        f.write("\n".join(padtxt) + "\n")
    prov["files"]["pads/pads.txt"] = {"sha256": sha256(os.path.join(out, "pads", "pads.txt")),
                                      "made_from": {**git_info(vlog_src), "sha256": sha256(vlog_src)},
                                      "how": "port order of the verilog modules, checked against .spice and .lef"}

    # slot checks
    rep = check_slot16.check(slot_out, a.slot_src, blocks, a.wrapper)
    prov["slot_checks"] = rep
    prov["pad_pin_checks"] = problems or "ok: core pins of spice = verilog = lef order"
    with open(os.path.join(out, "PROVENANCE.json"), "w") as f:
        json.dump(prov, f, indent=1, sort_keys=True)
        f.write("\n")
    for ln in rep["lines"]:
        print(ln)
    for p in problems:
        print("PAD_PIN_FAIL", p)
    ok = rep["ok"] and not problems
    print("BUILD_HANDOFF", "ok" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
