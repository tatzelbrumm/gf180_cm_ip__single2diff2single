#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Make a glue library entry std_<gate> from one Avalon 3.3 V standard cell plus its well tap, unchanged:

    make_std_macro.py inv_2 [nand2_2 nor2_2 tiel_4 tieh_4 ...]

The Avalon cells (gf180mcu_as_sc_mcu7t3v3, installed with the PDK) carry no well taps; the library pairs each gate
with one gf180mcu_as_sc_mcu7t3v3__tap_2 (nwell to VDD, substrate to VSS), abutted on the 0.56 um site grid:
  layout/std_<gate>.gds      tap_2 at x = 0, the gate at x = 1.12 um, both cells copied from the PDK GDS
                             (libs.ref/gf180mcu_as_sc_mcu7t3v3/gds); top-level labels VDD, VSS and the gate's pins
  schematic/xschem/std_<gate>.sch / .sym   the PDK's xschem symbols of tap_2 and the gate, VNW = VDD, VPW = VSS
Nothing inside the standard cells is changed. Writes PROVENANCE.md with the sha256 of the PDK files used.
"""
import hashlib, os, re, subprocess, sys
import klayout.db as db

GLUE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PDKPATH = os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD")
LIB = "gf180mcu_as_sc_mcu7t3v3"
LIBDIR = os.path.join(PDKPATH, "libs.ref", LIB)
GDS = os.path.join(LIBDIR, "gds", LIB + ".gds")
SITE_TAP = 1.12
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()


def sym_pins(gate):
    """Signal pins of the PDK symbol: [(name, dir, x, y)] from its 'B 5' boxes."""
    pins = []
    for line in open(os.path.join(LIBDIR, "xschem", gate + ".sym")):
        m = re.match(r"^B 5 (\S+) (\S+) (\S+) (\S+) \{(.*)\}", line)
        if m:
            x = (float(m.group(1)) + float(m.group(3))) / 2; y = (float(m.group(2)) + float(m.group(4))) / 2
            name = re.search(r"name=(\S+)", m.group(5)).group(1)
            d = re.search(r"dir=(\S+)", m.group(5)); d = d.group(1) if d else "inout"
            pins.append((name, d, x, y))
    return pins


def write_sch_sym(name, gate, pins, outdir):
    os.makedirs(outdir, exist_ok=True)
    sch = ["v {xschem version=3.4.6 file_version=1.2}", "G {}", "K {}", "V {}", "S {}", "E {}",
           f"T {{{name}: {LIB}__{gate} with its well tap tap_2 (glue library, macros/glue/scripts/make_std_macro.py)}} -200 -200 0 0 0.3 0.3 {{}}",
           f"C {{{gate}.sym}} 0 0 0 0 {{name=x1 VDD=VDD VNW=VDD VPW=VSS VSS=VSS prefix={LIB}__ }}",
           f"C {{tap_2.sym}} -150 -100 0 0 {{name=x0 VDD=VDD VSS=VSS prefix={LIB}__ }}",
           "C {iopin.sym} -200 120 0 0 {name=p_vdd lab=VDD}", "C {iopin.sym} -200 150 0 0 {name=p_vss lab=VSS}"]
    k = 0
    for (p, d, x, y) in pins:
        k += 1
        sym = "ipin.sym" if d == "in" else ("opin.sym" if d == "out" else "iopin.sym")
        rot = "0 0" if d == "in" else "0 0"
        sch.append(f"C {{{sym}}} {x:g} {y:g} {rot} {{name=p{k} lab={p}}}")
    open(os.path.join(outdir, name + ".sch"), "w").write("\n".join(sch) + "\n")
    ins = [p for p in pins if p[1] == "in"]; outs = [p for p in pins if p[1] != "in"]
    h = 20 * max(len(ins), len(outs), 2) + 20
    sym = ["v {xschem version=3.4.6 file_version=1.2}",
           "G {}", "K {type=subcircuit\nformat=\"@name @pinlist @symname\"\ntemplate=\"name=x1\"\n}", "V {}", "S {}", "E {}",
           f"P 4 5 -40 -{h // 2} 40 -{h // 2} 40 {h // 2} -40 {h // 2} -40 -{h // 2} {{}}",
           f"T {{@symname}} -35 -{h // 2 + 20} 0 0 0.25 0.25 {{}}", f"T {{@name}} -35 {h // 2 + 5} 0 0 0.2 0.2 {{}}",
           f"L 7 0 -{h // 2 + 20} 0 -{h // 2} {{}}", f"B 5 -2.5 -{h // 2 + 22.5} 2.5 -{h // 2 + 17.5} {{name=VDD dir=inout}}",
           f"T {{VDD}} 5 -{h // 2 + 22} 0 0 0.2 0.2 {{}}",
           f"L 7 0 {h // 2} 0 {h // 2 + 20} {{}}", f"B 5 -2.5 {h // 2 + 17.5} 2.5 {h // 2 + 22.5} {{name=VSS dir=inout}}",
           f"T {{VSS}} 5 {h // 2 + 10} 0 0 0.2 0.2 {{}}"]
    for i, (p, d, _, _) in enumerate(ins):
        y = -h // 2 + 20 + 20 * i
        sym += [f"L 4 -60 {y} -40 {y} {{}}", f"B 5 -62.5 {y - 2.5} -57.5 {y + 2.5} {{name={p} dir=in}}",
                f"T {{{p}}} -35 {y - 6} 0 0 0.2 0.2 {{}}"]
    for i, (p, d, _, _) in enumerate(outs):
        y = -h // 2 + 20 + 20 * i
        sym += [f"L 4 40 {y} 60 {y} {{}}", f"B 5 57.5 {y - 2.5} 62.5 {y + 2.5} {{name={p} dir={d}}}",
                f"T {{{p}}} 35 {y - 6} 0 1 0.2 0.2 {{}}"]
    open(os.path.join(outdir, name + ".sym"), "w").write("\n".join(sym) + "\n")


def write_gds(name, gate, pins, path):
    src = db.Layout(); src.read(GDS)
    ly = db.Layout(); ly.dbu = src.dbu
    top = ly.create_cell(name)
    for cname, x in ((f"{LIB}__tap_2", 0.0), (f"{LIB}__{gate}", SITE_TAP)):
        s = src.cell(cname)
        c = ly.cell(cname) or ly.create_cell(cname)
        if c.is_empty():
            c.copy_tree(s)
        top.insert(db.DCellInstArray(c.cell_index(), db.DTrans(db.DVector(x, 0))))
    # top-level copies of the gate's metal labels (VDD, VSS, signal pins), the layer the LVS decks read
    g = src.cell(f"{LIB}__{gate}")
    for li in src.layer_indexes():
        inf = src.get_info(li)
        if (inf.layer, inf.datatype) != (34, 10):
            continue
        tl = ly.layer(34, 10)
        for sh in g.shapes(li).each():
            if sh.is_text():
                t = sh.dtext
                top.shapes(tl).insert(db.DText(t.string, db.DTrans(db.DVector(t.x + SITE_TAP, t.y))))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ly.write(path)


def main():
    for gate in sys.argv[1:]:
        name = f"std_{gate}"; d = os.path.join(GLUE, name)
        pins = sym_pins(gate)
        write_sch_sym(name, gate, pins, os.path.join(d, "schematic", "xschem"))
        write_gds(name, gate, pins, os.path.join(d, "layout", name + ".gds"))
        open(os.path.join(d, "Makefile"), "w").write(
            "# SPDX-FileCopyrightText: 2026 Christoph Maier\n# SPDX-License-Identifier: Apache-2.0\n"
            f"# Glue library macro {name}: Avalon {gate} + tap_2 (scripts/make_std_macro.py). Targets: make help\n"
            f"TOP = {name}\nKLAYOUT_LVS_FLAT = 1\ninclude ../common.mk\n")
        rc = open(os.path.join(GLUE, "xgate", "schematic", "xschem", "xschemrc")).read()
        open(os.path.join(d, "schematic", "xschem", "xschemrc"), "w").write(rc)
        files = [os.path.join(LIBDIR, "gds", LIB + ".gds"), os.path.join(LIBDIR, "xschem", gate + ".sym"),
                 os.path.join(LIBDIR, "xschem", "tap_2.sym"), os.path.join(LIBDIR, "spice", LIB + ".spice")]
        tech = open(os.path.join(PDKPATH, "SOURCES")).read().strip() if os.path.exists(os.path.join(PDKPATH, "SOURCES")) else ""
        with open(os.path.join(d, "PROVENANCE.md"), "w") as f:
            f.write(f"# Provenance of `{name}`\n\n`{LIB}__{gate}` and `{LIB}__tap_2`, unchanged, from the PDK installed at "
                    f"`{PDKPATH}` (open_pdks; the Avalon Semiconductor 3.3 V standard cell library, Apache-2.0). "
                    f"Composed by `macros/glue/scripts/make_std_macro.py`: tap_2 at x = 0, the gate at x = {SITE_TAP} um.\n\n"
                    "| PDK file | sha256 |\n| --- | --- |\n")
            for p in files:
                f.write(f"| `{os.path.relpath(p, PDKPATH)}` | `{sha(p)}` |\n")
            f.write(f"| (generated) `layout/{name}.gds` | `{sha(os.path.join(d, 'layout', name + '.gds'))}` |\n")
            if tech:
                f.write(f"\nPDK `SOURCES`:\n\n```\n{tech}\n```\n")
        print(name, [p[0] for p in pins])


if __name__ == "__main__":
    main()
