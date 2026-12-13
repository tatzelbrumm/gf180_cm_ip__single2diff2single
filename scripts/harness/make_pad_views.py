#!/usr/bin/env python3
"""make_pad_views.py: harness views (gds, mag, lef, spice, verilog) of a finished custom pad (session h-harness).

For a pad whose layout already has its core-side pins (Metal2 shapes reaching y = 350 with labels on 36/10), unlike
the gutted pads of macros/gf180_cm_io, whose stubs macros/gf180_cm_io/scripts/make_harness_views.py adds. The Magic
part (mag, lef, rectangle pin labels, GDS_FILE, FIXED_BBOX) is that script's write_mag_lef().

usage (repository root; PDK_ROOT, PDK set; Magic 8.3.706):
  python3 -I scripts/harness/make_pad_views.py <pad.gds[.gz]> <cell> <lvs.spice> <outdir> <rtdir> [<old>=<new> ...]
        [--exclude=<prefix>]     subcircuits with this name prefix are left out of the spice view (e.g. the
                                 standard cells gf180mcu_as_sc_mcu7t3v3__, which the harness LVS reads from the PDK)

  <outdir>/gds/<cell>.gds          the pad's cell tree only (other top cells of the file dropped), label PAD -> pad
  <outdir>/mag/*.mag, lef/<cell>.lef
  <outdir>/spice/<cell>.spice      <lvs.spice> with each subcircuit <old> renamed <new> (name clashes in the harness's
                                   one custom spice file, custom_pads/gf180_cm_io/spice/gf180_cm_io.spice)
  <outdir>/verilog/<cell>.v        module with the port directions as seen from the pad
  <rtdir>/roundtrip_<cell>.gds     Magic's GDS from the saved views, for an XOR against gds/<cell>.gds
"""
import os
import re
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "macros", "gf180_cm_io", "scripts"))
import make_harness_views as mhv  # noqa: E402

# Port directions as seen from the pad. The 75 um input pad of the split (l2-input-pad a3bb07f8; SPLIT_PROPOSAL.md
# of l2-input-pad d5a19fc7, "The 7 signals across the pad's core edge"): vbp, outn, outp (gates driven by s2d_slot),
# vref, vcm (driven by the slot's replica bias) are inputs; x, y (A/F drains) are outputs. outp / outn were outputs of
# the earlier whole-converter input pad (wide-pad views, frozen). Output pad: vinp, vinn, vref, iref, en_3v3, en_3v3_b.
# The 75 um output pad of the split, option (c) (l2-output-pad 16c69ca0, PARTITION_75UM.md, crossing-net table and
# "Option (c)"): en_hvd (en_delay in the slot), vabp / vabn (10 uA feeds of the slot's tree), vcn2 (cascode bias),
# a / b (the slot's folded-cascode nodes) are inputs; vfb (the pad's protected node `ana`) is an output.
DIRS = {"outp": "input", "outn": "input", "vbp": "input", "vcm": "input", "vref": "input", "x": "output", "y": "output",
        "xc": "output", "yc": "output",          # the input pad cell with all six DDA units (l2-slot, 13 Dec): M1 / M2 drains
        "iref": "inout", "en_3v3": "input", "en_3v3_b": "input", "vinp": "input", "vinn": "input",
        "en_hvd": "input", "vfb": "output", "vabp": "input", "a": "input", "vcn2": "input", "b": "input", "vabn": "input"}


def subckt_blocks(lines):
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


def prune_spice(txt, top, excl):
    """Only the subcircuits under <top> (children first), without those whose names start with a prefix in excl;
    the file's comment lines up to the first .subckt and its .include/.lib lines are kept."""
    lines = txt.splitlines()
    blocks = subckt_blocks(lines)
    order, todo = [], [top]
    while todo:
        n = todo.pop()
        if n in order or n not in blocks or any(n.startswith(e) for e in excl):
            continue
        order.append(n)
        for ln in re.sub(r"\n\+", " ", "\n".join(blocks[n][1:])).splitlines():
            if ln[:1].upper() == "X":
                todo.append([t for t in ln.split() if "=" not in t][-1])
    head = []
    for ln in lines:
        if re.match(r"\.subckt", ln, re.I):
            break
        head.append(ln)
    out = head[:]
    for n in reversed(order):
        out += blocks[n] + [""]
    return "\n".join(out) + "\n"


def normalize_top(txt, cell):
    """Ports of the pad's own subcircuit in the harness order DVDD DVSS VDD VSS pad <core pins>; net PAD -> pad there."""
    lines = txt.split("\n")
    out, inside = [], False
    for ln in lines:
        m = re.match(rf"\.subckt\s+{re.escape(cell)}\s+(.*)$", ln, re.I)
        if m:
            ports = ["pad" if p == "PAD" else p for p in m.group(1).split()]
            core = [p for p in ports if p not in mhv.RAILS + ["pad"]]
            out.append(f".subckt {cell} {' '.join(mhv.RAILS + ['pad'] + core)}")
            inside = True
            continue
        if inside:
            ln = re.sub(r"(?<![\w$])PAD(?![\w$])", "pad", ln)
            if re.match(r"\.ends\b", ln, re.I):
                inside = False
        out.append(ln)
    return "\n".join(out)


def main():
    src, cell, spice, out, rtdir = sys.argv[1:6]
    excl = [a.split("=", 1)[1] for a in sys.argv[6:] if a.startswith("--exclude=")]
    renames = dict(a.split("=", 1) for a in sys.argv[6:] if not a.startswith("--"))
    out, rtdir = os.path.abspath(out), os.path.abspath(rtdir)
    for d in ("gds", "spice", "verilog"):
        os.makedirs(os.path.join(out, d), exist_ok=True)
    os.makedirs(rtdir, exist_ok=True)
    ly = kdb.Layout(); ly.read(src)
    top = ly.cell(cell)
    keep = {top.cell_index()} | set(top.called_cells())
    for c in [c for c in ly.each_cell() if c.cell_index() not in keep]:
        ly.delete_cell(c.cell_index())
    pins = []
    for li in ly.layer_indexes():
        for sh in list(top.shapes(li).each()):
            if not sh.is_text():
                continue
            if sh.text_string == "PAD":
                t = sh.text; t.string = "pad"; sh.text = t
            elif ly.get_info(li).layer == 36 and sh.dtext.y > 349:
                pins.append((sh.dtext.x, sh.text_string))
    pins = [(p, DIRS[p]) for _, p in sorted(pins)]           # order along the core edge
    opt = kdb.SaveLayoutOptions(); opt.format = "GDS2"
    opt.gds2_write_timestamps = False                         # no write time in the file: the same input gives the same bytes
    ly.write(os.path.join(out, "gds", cell + ".gds"), opt)
    mhv.CELLS.clear(); mhv.CELLS[cell] = pins
    # abutment box of a wide pad: (-10 n, 0, 75 + 10 n, 350), what the fork's checks and parse_config expect; the
    # pad's own extent (+-0.16 um of rail overhang) is not it
    bb = top.dbbox()
    n = round(-bb.left / 10)                                  # fill10 stripes absorbed per side
    mhv.BOX[cell] = kdb.DBox(-10 * n, 0, 75 + 10 * n, 350)
    # pin labels only over the end of each pin's Metal2 at the core edge (y 348.4 to 350), as the dummies' stubs:
    # stub_labels() takes a whole Metal2 rectangle, which for a routed pin runs far into the pad (and for a pin whose
    # Metal2 is one large routed polygon need not reach the edge at all), and the harness's label_left_signal moves its
    # strap by the label's length. So each pin's label rectangle is taken from the Metal2 at the core edge itself:
    # x = the Metal2 crossing y 349.9..350 at the label, y = 348.4..350 where that column is all Metal2, else 349.9..350.
    m2 = kdb.Region(top.begin_shapes_rec(ly.layer(36, 0))); m2.merge()
    unit = 200                                                # Magic internal units per um (magscale 1 10, lambda 0.05)
    edge_rect = {}
    for sh in top.shapes(ly.layer(36, 10)).each():
        if not sh.is_text() or sh.dtext.y <= 349:
            continue
        x = sh.dtext.x
        cut = m2 & kdb.Region(kdb.DBox(x - 1, 349.9, x + 1, 350).to_itype(ly.dbu))
        polys = [p.bbox().to_dtype(ly.dbu) for p in cut.each() if p.bbox().to_dtype(ly.dbu).left <= x <= p.bbox().to_dtype(ly.dbu).right]
        if not polys:
            sys.exit(f"pin {sh.text_string}: no Metal2 at the core edge at x {x}")
        x0, x1 = polys[0].left, polys[0].right
        full = kdb.Region(kdb.DBox(x0, 348.4, x1, 350).to_itype(ly.dbu))
        y0 = 348.4 if (full - m2).is_empty() else 349.9
        edge_rect[sh.text_string] = tuple(round(v * unit) for v in (x0, y0, x1, 350))
    orig = mhv.stub_labels

    def stub_labels_clipped(txt, names):
        txt = orig(txt, names)
        return re.sub(r"^rlabel metal2 s (-?\d+) (-?\d+) (-?\d+) (-?\d+) 0 (\S+)$",
                      lambda m: ("rlabel metal2 s {} {} {} {} 0 {}".format(*edge_rect[m.group(5)], m.group(5))
                                 if m.group(5) in names and m.group(5) in edge_rect else m.group(0)),
                      txt, flags=re.M)
    mhv.stub_labels = stub_labels_clipped
    r = mhv.write_mag_lef(out, rtdir)
    bad = [l for l in (r.stdout + r.stderr).splitlines() if "rror" in l or "couldn't" in l]
    txt = prune_spice(open(spice).read(), cell, excl)
    for a, b in renames.items():
        txt = re.sub(rf"(?<![\w$]){re.escape(a)}(?![\w$])", b, txt)
    txt = normalize_top(txt, cell)
    hdr = f"* harness view of {cell} (made by scripts/harness/make_pad_views.py from {os.path.relpath(spice)})\n"
    open(os.path.join(out, "spice", cell + ".spice"), "w").write(hdr + txt)
    m = re.search(rf"^\.subckt\s+{cell}\s+(.*)$", txt, re.M | re.I)
    ports = m.group(1).split()
    core = [p for p in ports if p not in mhv.RAILS + ["pad"]]
    if sorted(core) != sorted(p for p, _ in pins):
        sys.exit(f"spice ports {core} != layout pins {[p for p, _ in pins]}")
    decl = [f"    inout {p};" for p in mhv.RAILS + ["pad"]] + [f"    {DIRS[p]} {p};" for p in core]
    open(os.path.join(out, "verilog", cell + ".v"), "w").write(
        f"// {cell}: port directions as seen from the pad (read by the harness's scripts/parse_config.py)\n"
        f"module {cell} ({', '.join(ports)});\n" + "\n".join(decl) + "\nendmodule\n")
    for f in os.listdir(os.path.join(out, "mag")):
        if f.endswith(".log"):
            os.replace(os.path.join(out, "mag", f), os.path.join(rtdir, f))
    print("pins along the core edge:", " ".join(p for p, _ in pins))
    print("magic exit", r.returncode, "; error lines:", bad[:10])


if __name__ == "__main__":
    main()
