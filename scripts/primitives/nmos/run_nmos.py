# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""One command for the NMOS primitives of session l1-nmos-arrays: generate, check with the PDK decks, render.

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/primitives/nmos/run_nmos.py [all | <primitive> ...] [--out macros/nmos_primitives] [--ports]

Per primitive of nmos_arrays.PRIMITIVES, into <out>:
    layout/gds/<name>.gds                     the layout
    layout/<name>.json                        outline, pins, buses, fingers, centroids
    netlist/schematic/<name>_klayout.cdl      reference netlist for the PDK KLayout LVS deck (M lines, total W)
    netlist/schematic/<name>_magic.spice      the same circuit for Magic + netgen (X lines, nf)
    verification/<name>/drc/                  PDK KLayout DRC deck (gf180mcu.drc, all decks but density, antenna)
    verification/<name>/lvs/                  PDK KLayout LVS deck (gf180mcu.lvs, combine=true, check_ports=true)
    verification/<name>/magic/                Magic DRC and Magic extraction + netgen (sak-drc.sh, sak-lvs.sh)
    render/<name>.png, <name>_detail.png      pictures
The checks are those of docs/migration/g1-klayout-flow/FLOW.md, called through gf180prim.checks.run_all.
--ports also runs this session's Python ports (ports/drc_port.py, ports/lvs_port.py) with their mutation and
negative tests (they were the only checks possible before the container was repaired).
Summary table: <out>/verification/summary.txt. Exit code 1 if any check fails.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))           # scripts/primitives: the shared library gf180prim
sys.path.insert(0, os.path.join(HERE, "ports"))
import nmos_arrays                  # noqa: E402
from gf180prim import checks        # noqa: E402
from gf180prim.netlist import Netlist  # noqa: E402

LYP = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"),
                   "libs.tech/klayout/tech/gf180mcu.lyp")


def render(gds, png, width=2000):
    try:
        import klayout.lay as lay
        import klayout.db as db
    except ImportError:
        return "no klayout.lay"
    v = lay.LayoutView()
    v.load_layout(gds, True)
    if os.path.exists(LYP):
        v.load_layer_props(LYP)
    v.max_hier()
    v.zoom_fit()
    bb = v.active_cellview().cell.dbbox()
    v.save_image(png, width, max(200, int(width * bb.height() / bb.width() * 1.05) + 40))
    det = db.DBox(bb.left, bb.bottom, min(bb.right, bb.left + max(25.0, bb.height() * 1.6)), bb.top)
    v.zoom_box(det)
    v.save_image(png.replace(".png", "_detail.png"), 1600, max(300, int(1600 * det.height() / det.width() * 1.05)))
    return "ok"


def netlist(arr):
    s = arr.s
    nl = Netlist(s.name, arr.pin_nets())
    for k, ((a, g, b, l), (nf, wt)) in enumerate(sorted(arr.devices_merged().items())):
        nl.mos(str(k), a, g, b, s.ring_net, s.model, wt, l, nf)
    return nl


def one(name, out, ports=False):
    d = {k: os.path.join(out, k) for k in ("layout/gds", "netlist/schematic", "verification", "render")}
    for p in d.values():
        os.makedirs(p, exist_ok=True)
    spec = nmos_arrays.PRIMITIVES[name]()
    if getattr(spec, "stack", None):
        from stack_array import StackArray
        arr = StackArray(spec)
    else:
        arr = nmos_arrays.MosArray(spec)
    gds = os.path.join(d["layout/gds"], f"{name}.gds")
    arr.ly.write(gds)
    cdl = os.path.join(d["netlist/schematic"], f"{name}_klayout.cdl")
    spi = os.path.join(d["netlist/schematic"], f"{name}_magic.spice")
    netlist(arr).write(cdl, spi)
    info = dict(arr.info)
    info["meta"] = dict(getattr(spec, "meta", {}))
    info["centroids"] = arr.centroids()
    with open(os.path.join(out, "layout", f"{name}.json"), "w") as fh:
        json.dump(info, fh, indent=1, default=str)
    r = checks.run_all(gds, name, cdl=cdl, spice=spi, workdir=os.path.join(d["verification"], name),
                       only=["drc", "lvs", "magic_drc", "magic_lvs"])
    with open(os.path.join(d["verification"], name, "summary.txt"), "w") as fh:
        fh.write(r["summary"].replace(os.path.abspath(out) + "/", "") + "\n")
    row = dict(name=name, w=info["width"], h=info["height"], area=info["area"],
               drc="PASS" if r["drc"]["pass"] else "FAIL", lvs="PASS" if r["lvs"]["pass"] else "FAIL",
               mdrc="PASS" if r["magic_drc"]["pass"] else "FAIL", mlvs="PASS" if r["magic_lvs"]["pass"] else "FAIL",
               ok=r["pass"])
    if ports:
        import drc_port, lvs_port, test_drc_port, test_lvs_port   # noqa: E401
        pd = os.path.join(d["verification"], name, "ports")
        os.makedirs(pd, exist_ok=True)
        cname, res = drc_port.run(gds)
        with open(os.path.join(pd, "drc_port.txt"), "w") as fh:
            n = drc_port.report(cname, res, fh)
        okm = test_drc_port.main(gds, os.path.join(pd, "drc_mutation.txt"))
        okl, *_ = lvs_port.run(gds, cdl)
        okn = test_lvs_port.main(gds, cdl, os.path.join(pd, "lvs_negative.txt"))
        row["ports"] = "PASS" if (n == 0 and okm and okl and okn) else "FAIL"
        row["ok"] &= row["ports"] == "PASS"
    render(gds, os.path.join(d["render"], f"{name}.png"))
    return row


def main(argv):
    out = "macros/nmos_primitives"
    if "--out" in argv:
        out = argv[argv.index("--out") + 1]
        argv = [a for a in argv if a not in ("--out", out)]
    ports = "--ports" in argv
    names = [a for a in argv if not a.startswith("--")]
    if not names or names == ["all"]:
        names = list(nmos_arrays.PRIMITIVES)
    rows = [one(n, out, ports) for n in names]
    hdr = (f"{'primitive':22s} {'W x H um':>16s} {'area um2':>9s}  KLayout-DRC  KLayout-LVS  Magic-DRC  netgen-LVS"
           + ("  ports" if ports else ""))
    lines = [hdr]
    for r in rows:
        lines.append(f"{r['name']:22s} {r['w']:7.2f} x {r['h']:6.2f} {r['area']:9.1f}  {r['drc']:11s}  {r['lvs']:11s}  "
                     f"{r['mdrc']:9s}  {r['mlvs']}" + (f"        {r['ports']}" if ports else ""))
    txt = "\n".join(lines) + "\n"
    print(txt, end="")
    if names == list(nmos_arrays.PRIMITIVES):
        with open(os.path.join(out, "verification", "summary.txt"), "w") as fh:
            fh.write(txt)
    return 0 if all(r["ok"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
