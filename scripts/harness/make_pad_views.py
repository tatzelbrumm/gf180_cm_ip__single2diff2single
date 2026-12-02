#!/usr/bin/env python3
"""make_pad_views.py: harness views (gds, mag, lef, spice, verilog) of a finished custom pad (session h-harness).

For a pad whose layout already has its core-side pins (Metal2 shapes reaching y = 350 with labels on 36/10), unlike
the gutted pads of macros/gf180_cm_io, whose stubs macros/gf180_cm_io/scripts/make_harness_views.py adds. The Magic
part (mag, lef, rectangle pin labels, GDS_FILE, FIXED_BBOX) is that script's write_mag_lef().

usage (repository root; PDK_ROOT, PDK set; Magic 8.3.706):
  python3 -I scripts/harness/make_pad_views.py <pad.gds[.gz]> <cell> <lvs.spice> <outdir> <rtdir> [<old>=<new> ...]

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

DIRS = {"outp": "output", "outn": "output", "vcm": "input", "vref": "input", "iref": "inout", "en_3v3": "input",
        "en_3v3_b": "input", "vinp": "input", "vinn": "input"}


def main():
    src, cell, spice, out, rtdir = sys.argv[1:6]
    renames = dict(a.split("=", 1) for a in sys.argv[6:])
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
    ly.write(os.path.join(out, "gds", cell + ".gds"))
    mhv.CELLS.clear(); mhv.CELLS[cell] = pins
    # abutment box of a wide pad: (-10 n, 0, 75 + 10 n, 350), what the fork's checks and parse_config expect; the
    # pad's own extent (+-0.16 um of rail overhang) is not it
    bb = top.dbbox()
    n = round(-bb.left / 10)                                  # fill10 stripes absorbed per side
    mhv.BOX[cell] = kdb.DBox(-10 * n, 0, 75 + 10 * n, 350)
    # pin labels only over the end of each pin's Metal2 at the core edge (y 348.4 to 350), as the dummies' stubs:
    # stub_labels() takes the whole Metal2 rectangle, which for a routed pin runs far into the pad, and the harness's
    # label_left_signal moves its strap by the label's length
    orig = mhv.stub_labels

    def stub_labels_clipped(txt, names):
        txt = orig(txt, names)
        return re.sub(r"^rlabel metal2 s (-?\d+) (-?\d+) (-?\d+) (-?\d+) 0 (\S+)$",
                      lambda m: (f"rlabel metal2 s {m.group(1)} {max(int(m.group(2)), 69680)} {m.group(3)} {m.group(4)} 0 "
                                 f"{m.group(5)}") if m.group(5) in names and int(m.group(4)) == 70000 else m.group(0),
                      txt, flags=re.M)
    mhv.stub_labels = stub_labels_clipped
    r = mhv.write_mag_lef(out, rtdir)
    bad = [l for l in (r.stdout + r.stderr).splitlines() if "rror" in l or "couldn't" in l]
    txt = open(spice).read()
    for a, b in renames.items():
        txt = re.sub(rf"(?<![\w$]){re.escape(a)}(?![\w$])", b, txt)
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
