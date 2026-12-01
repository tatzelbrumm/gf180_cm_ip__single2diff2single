# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Harness views of the gutted pads, in the form of custom_pads/gf180_cm_io of the harness fork
(tatzelbrumm/gf180mcu_ocd_chipalooza, branch custom_padframe, custom_pads/README.md): gds/ mag/ lef/ spice/ verilog/.

From macros/gf180_cm_io/layout/<cell>.gds.gz:
  gds      the pad with (a) the bond pad label PAD renamed pad (top cell), (b) the core-side pins as Metal2 stubs at
           the core edge, 0.38 um wide, pad-local y 348.4-350, x = 20, 25, 30, ... um (as the fork's placeholders),
           labelled on Metal2 (36/10), (c) the internal stub labels (ng*, pg*, nrep, prep, ana) removed: they are
           not harness pins. The core-side pins connect to nothing yet: the pad circuits are not in the layout.
  mag      written by Magic from that GDS with "gds readonly true": our own cells (the pad, its base cell, the replica
           block) as .mag files whose GDS_FILE points to ../gds/<cell>.gds (uncompressed; Magic resolves the relative
           path from the .mag's directory and copies the cells verbatim, as the PDK's own pad views do); the PDK cells
           are referenced in $PDKPATH/libs.ref/gf180mcu_ocd_io/mag and copied from the PDK GDS.
           Check: a second Magic run loads the saved .mag files and writes roundtrip_<cell>.gds into <rtdir>, to be
           compared with gds/<cell>.gds by scripts/xor_gds.py.
           Top-cell properties LEFclass PAD INOUT, LEFsite GF_IO_Site, LEFsymmetry X Y R90, FIXED_BBOX 0 0 75 350.
  lef      Magic "lef write -hide" of the top cell.
  spice    one .subckt per pad, ports DVDD DVSS VDD VSS pad <core pins>, the devices of
           netlist/schematic/<cell>.spice inline (PAD -> pad), the core pins unconnected.
  verilog  one module per pad with the port directions as seen from the pad (read by scripts/parse_config.py).

usage: PDK_ROOT=... PDK=gf180mcuD python3 -I make_harness_views.py [--pins <pins.json>] <outdir> [<rtdir>]
       --pins: core-side pin lists other than CELLS below, {"<cell>": [["pin", "input|output|inout"], ...]}
       (pin-list variants, e.g. harness/variants/split/pins.json; added by h-harness)
       (e.g. macros/gf180_cm_io/harness/gf180_cm_io; rtdir default <outdir>/../roundtrip, not for the repository)
"""
import os
import re
import subprocess
import sys

import klayout.db as kdb

MACRO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIB = "gf180_cm_io"
RAILS = ["DVDD", "DVSS", "VDD", "VSS"]
CELLS = {
    "gf180_cm_io__asig_in": [("outp", "output"), ("outn", "output"), ("vcm", "input"), ("vref", "input"),
                             ("iref", "inout"), ("en_3v3", "input"), ("en_3v3_b", "input")],
    "gf180_cm_io__asig_out": [("vinp", "input"), ("vinn", "input"), ("vref", "input"), ("iref", "inout"),
                              ("en_3v3", "input"), ("en_3v3_b", "input")],
}
# wide pads (docs/launch/COMMON_RULES.md "Wide pads"): <cell>_w<n>_<n> from layout/<cell>_w<n>_<n>.gds.gz (made by
# make_pad_layouts.py --wide n), same pins, the devices of <cell>; abutment box from the PR boundary. The 75 um cells
# stay in the library as the fallback.
for _c in list(CELLS):
    for _f in sorted(os.listdir(os.path.join(MACRO, "layout"))):
        _m = re.match(re.escape(_c) + r"(_w\d+_\d+)\.gds\.gz$", _f)
        if _m:
            CELLS[_c + _m.group(1)] = CELLS[_c]
BOX = {}
X0, PITCH, W, Y1, Y2 = 20.0, 5.0, 0.38, 348.4, 350.0
INTERNAL = re.compile(r"^(ng\d|pg\d|nrep|prep|ana)$")
MAGDIR = {"input": "input", "output": "output", "inout": "bidirectional"}


def write_gds(cell, pins, out):
    ly = kdb.Layout(); ly.read(os.path.join(MACRO, "layout", cell + ".gds.gz"))
    top = ly.cell(cell)
    BOX[cell] = kdb.Region(top.begin_shapes_rec(ly.layer(0, 0))).merged().bbox().to_dtype(ly.dbu)
    dbu = ly.dbu
    for li in ly.layer_indexes():
        for sh in list(top.shapes(li).each()):
            if not sh.is_text():
                continue
            if INTERNAL.match(sh.text_string):
                top.shapes(li).erase(sh)
            elif sh.text_string == "PAD":
                t = sh.text
                t.string = "pad"
                sh.text = t
    m2, m2t = ly.layer(36, 0), ly.layer(36, 10)
    for j, (p, _) in enumerate(pins):
        x1 = X0 + PITCH * j
        box = kdb.DBox(x1, Y1, x1 + W, Y2)
        top.shapes(m2).insert(box)
        t = kdb.DText(p, kdb.DTrans(box.center().x, box.center().y))
        top.shapes(m2t).insert(t)
    os.makedirs(os.path.join(out, "gds"), exist_ok=True)
    path = os.path.join(out, "gds", cell + ".gds")      # uncompressed: GDS_FILE of the .mag views points here
    ly.write(path)
    return path


def pdk_mag_cells():
    d = os.path.join(os.environ["PDK_ROOT"], os.environ["PDK"], "libs.ref", "gf180mcu_ocd_io", "mag")
    return {f[:-4] for f in os.listdir(d) if f.endswith(".mag")}


def stub_labels(s, pins):
    """Replace 'rlabel metal2 s X Y X Y <pos> <pin>' by a label on the Metal2 rectangle that contains (X, Y)."""
    rects, layer = [], None
    for ln in s.splitlines():
        if ln.startswith("<< "):
            layer = ln[3:-3].strip()
        elif layer == "metal2" and ln.startswith("rect "):
            rects.append(tuple(int(v) for v in ln.split()[1:5]))

    def repl(m):
        x, y, pin = int(m.group(1)), int(m.group(2)), m.group(3)
        hit = [r for r in rects if r[0] <= x <= r[2] and r[1] <= y <= r[3]]
        if pin not in pins or len(hit) != 1:
            return m.group(0)
        r = hit[0]
        return f"rlabel metal2 s {r[0]} {r[1]} {r[2]} {r[3]} 0 {pin}"
    return re.sub(r"^rlabel metal2 s (-?\d+) (-?\d+) \1 \2 \d+ (\S+)$", repl, s, flags=re.M)


def write_mag_lef(out, rtdir):
    os.makedirs(os.path.join(out, "mag"), exist_ok=True)
    os.makedirs(os.path.join(out, "lef"), exist_ok=True)
    pdk = pdk_mag_cells()
    tcl = ["drc off", "crashbackups stop", "locking disable", "gds readonly true", "gds rescale false"]
    # wide pads first: cells shared with the 75 um pads (base cells, replica block) then keep the GDS_FILE of the 75 um
    # pad's GDS (Magic keeps the last read), so the fallback views do not depend on the wide files
    for cell, pins in sorted(CELLS.items(), key=lambda kv: not re.search(r"_w\d+_\d+$", kv[0])):
        tcl += [f"gds read ../gds/{cell}.gds", f"load {cell}", "select top cell",
                "property LEFclass {PAD INOUT}", "property LEFsite GF_IO_Site", "property LEFsymmetry {X Y R90}",
                "property FIXED_BBOX {0 0 1 1}"]       # value replaced in the saved .mag (Magic rescales its grid)
        for p, d in pins:
            tcl += [f"port {p} use signal", f"port {p} class {MAGDIR[d]}"]
        tcl += ["port pad use signal", "port pad class bidirectional"]
        tcl += ["port DVDD use power", "port VDD use power", "port DVSS use ground", "port VSS use ground"]
    tcl += ["foreach c [cellname list allcells] { if {[lsearch {%s} $c] < 0 && ![string match {(UNNAMED)} $c]} { catch {cellname writeable $c true}; "
            "load $c; save $c } }" % " ".join(sorted(pdk)), "quit -noprompt"]
    rc = os.path.join(os.environ["PDK_ROOT"], os.environ["PDK"], "libs.tech", "magic", os.environ["PDK"] + ".magicrc")
    r = subprocess.run(["magic", "-dnull", "-noconsole", "-rcfile", rc], input="\n".join(tcl) + "\n", text=True,
                       capture_output=True, cwd=os.path.join(out, "mag"))
    open(os.path.join(out, "mag", "make_harness_views.magic.log"), "w").write(r.stdout + r.stderr)
    # .mag post-processing: PDK cells by $PDKPATH, GDS_FILE relative to the mag directory
    for f in os.listdir(os.path.join(out, "mag")):
        if not f.endswith(".mag"):
            continue
        p = os.path.join(out, "mag", f)
        s = open(p).read()
        s = re.sub(r"^use (\S+) +(\S+)(?: +\S+)?$",
                   lambda m: f"use {m.group(1)} {m.group(2)}" +
                   (" $PDKPATH/libs.ref/gf180mcu_ocd_io/mag" if m.group(1) in pdk else ""), s, flags=re.M)
        # GDS_FILE relative to the .mag directory: Magic then copies these cells verbatim from gds/<cell>.gds. Without
        # it (or with a .gds.gz, which Magic does not copy from) Magic writes them from the .mag geometry and loses
        # ESD_MK (24/5) and some Metal2 pin geometry (found by XOR, 2026-12-01)
        s = re.sub(r"^string GDS_FILE .*/gds/(\S+)$", r"string GDS_FILE ../gds/\1", s, flags=re.M)
        b = BOX.get(f[:-4], kdb.DBox(0, 0, 75, 350))                           # Magic units of 5 nm
        s = re.sub(r"^string FIXED_BBOX .*$", f"string FIXED_BBOX {int(round(b.left * 200))} 0 "
                   f"{int(round(b.right * 200))} 70000", s, flags=re.M)
        # core-side pins: rectangle labels over the whole Metal2 stub instead of the point labels the GDS read gives.
        # The harness's label_left_signal (scripts/gen_padframe_template.tcl) paints its Metal3 strap from the label's
        # box; a point label gives a box of zero height, nothing is painted, Magic moves the label "to space" and the
        # pin is missing from slotN_wrapper (found by h-harness, 2026-12-01). The placeholders had rectangle labels.
        if f[:-4] in CELLS:
            s = stub_labels(s, [p for p, _ in CELLS[f[:-4]]])
        open(p, "w").write(s)
    # second run, from the saved .mag files as the harness reads them: LEF, and a GDS for the round-trip check
    tcl = ["drc off", "crashbackups stop", "locking disable", "addpath .", "gds compress 0"]
    for cell in CELLS:
        tcl += [f"load {cell} -silent", f"lef write ../lef/{cell}.lef -hide",
                f"gds write {os.path.join(rtdir, 'roundtrip_' + cell + '.gds')}"]
    tcl += ["quit -noprompt"]
    r2 = subprocess.run(["magic", "-dnull", "-noconsole", "-rcfile", rc], input="\n".join(tcl) + "\n", text=True,
                        capture_output=True, cwd=os.path.join(out, "mag"))
    open(os.path.join(out, "mag", "make_harness_views.magic2.log"), "w").write(r2.stdout + r2.stderr)
    r.stdout += r2.stdout; r.stderr += r2.stderr
    return r


def write_spice_verilog(out):
    sp = [f"* {LIB}: gutted custom pads of slot 16 (macros/gf180_cm_io of tatzelbrumm/gf180_cm_ip__single2diff2single)",
          "* devices of the pad only (output transistors, resistor-and-diode block); core-side pins not yet connected",
          "* models: $PDK_ROOT/$PDK/libs.tech/ngspice/sm141064.ngspice", ""]
    vl = [f"// {LIB}: gutted custom pads; port directions as seen from the pad.",
          "// scripts/parse_config.py reads this file for the core-side pins of each pad type.", ""]
    for cell, pins in CELLS.items():
        base = re.sub(r"_w\d+_\d+$", "", cell)
        txt = re.sub(r"\n\+", " ", open(os.path.join(MACRO, "netlist/schematic", base + ".spice")).read())
        devs = [l for l in txt.splitlines() if l[:1] in ("X", "D")]
        devs = [re.sub(r"(?<=\s)PAD(?=\s)", "pad", " " + l + " ").strip() for l in devs]
        names = [p for p, _ in pins]
        sp += [f".subckt {cell} {' '.join(RAILS)} pad {' '.join(names)}"] + devs + \
              ["* noconn " + " ".join(names), ".ends", ""]
        decl = [f"    inout {r};" for r in RAILS] + ["    inout pad;"] + [f"    {d} {p};" for p, d in pins]
        vl += [f"module {cell} ({', '.join(RAILS + ['pad'] + names)});"] + decl + ["endmodule", ""]
    os.makedirs(os.path.join(out, "spice"), exist_ok=True)
    os.makedirs(os.path.join(out, "verilog"), exist_ok=True)
    open(os.path.join(out, "spice", LIB + ".spice"), "w").write("\n".join(sp))
    open(os.path.join(out, "verilog", LIB + ".v"), "w").write("\n".join(vl))


def main():
    args = sys.argv[1:]
    if args[:1] == ["--pins"]:
        import json
        pins = json.load(open(args[1]))
        CELLS.clear()
        CELLS.update({c: [tuple(p) for p in v] for c, v in pins.items() if not c.startswith("_")})
        args = args[2:]
    out = os.path.abspath(args[0])
    rtdir = os.path.abspath(args[1]) if len(args) > 1 else os.path.join(out, "..", "roundtrip")
    os.makedirs(rtdir, exist_ok=True)
    for cell, pins in CELLS.items():
        print("gds", write_gds(cell, pins, out))
    r = write_mag_lef(out, rtdir)
    bad = [l for l in (r.stdout + r.stderr).splitlines() if "rror" in l or "couldn't" in l]
    print("magic exit", r.returncode, "; error lines:", bad[:10])
    write_spice_verilog(out)
    print("views in", out, sorted(os.listdir(out)))


if __name__ == "__main__":
    main()
