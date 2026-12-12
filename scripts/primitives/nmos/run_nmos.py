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


LEGIBLE = [  # (layer, datatype, name, fill colour, frame colour, dither pattern index, visible)
    (35, 0, "Via1", 0xffff00, 0xffff00, 0, True),          # first in the list = drawn on top
    (33, 0, "Contact", 0xffffff, 0xffffff, 0, True),
    (36, 0, "Metal2", 0xff60ff, 0xff60ff, 1, True),
    (34, 0, "Metal1", 0x4080ff, 0x4080ff, 1, True),
    (30, 0, "Poly2", 0xff3030, 0xff3030, 5, True),
    (22, 0, "COMP", 0x30c030, 0x30c030, 9, True),
    (0, 0, "PR_bndry", 0xffffff, 0xffffff, 1, True),
]


def render_legible(gds, info, png, png_zoom, width=1800):
    """Few layers, distinct colours, light hatching: COMP green, Poly2 red, Contact white, Metal1 blue,
    Via1 yellow, Metal2 pink outline; whole cell and a zoom on the first gate abutment of line 0."""
    try:
        import klayout.lay as lay
        import klayout.db as db
    except ImportError:
        return "no klayout.lay"
    v = lay.LayoutView()
    v.load_layout(gds, True)
    v.clear_layers()
    for (l, dt, nm, fc, frc, dith, vis) in LEGIBLE:
        lp = lay.LayerPropertiesNode()
        lp.source = f"{l}/{dt}@1"
        lp.name = nm
        lp.fill_color = fc
        lp.frame_color = frc
        lp.dither_pattern = dith
        lp.visible = vis
        lp.width = 2 if nm in ("Metal1", "Metal2", "Poly2", "COMP") else 1
        if nm == "PR_bndry":
            lp.dither_pattern = 1   # hollow
            lp.fill_color = 0
        v.insert_layer(v.end_layers(), lp)
    v.set_config("background-color", "#000000")
    v.max_hier()
    v.zoom_fit()
    bb = v.active_cellview().cell.dbbox()
    v.save_image(png, width, max(300, int(width * bb.height() / bb.width() * 1.05) + 40))
    fs = [f for f in info.get("fingers", []) if f.get("row", 0) == 0]
    if len(fs) >= 2 and "y" in fs[0]:
        fs.sort(key=lambda f: (f["x"], f["y"]))
        a, b = fs[0], fs[1]
        same_y = abs(a["y"] - b["y"]) < 1e-3
        if same_y:   # horizontal gate line: zoom on the gap between the first two islands, whole terminal height
            hl = a["l"] / 2 + 2.0
            box = db.DBox(a["x"] - max(a["w"], 2.0), a["y"] - hl, b["x"] + max(b["w"], 2.0), a["y"] + hl)
        else:        # vertical gate line (cell rotated): zoom on the first two islands along y
            fs.sort(key=lambda f: (f["y"], f["x"]))
            a, b = fs[0], fs[1]
            hl = a["l"] / 2 + 2.0
            box = db.DBox(a["x"] - hl, a["y"] - max(a["w"], 2.0), a["x"] + hl, b["y"] + max(b["w"], 2.0))
        v.zoom_box(box)
        v.save_image(png_zoom, 1400, max(300, int(1400 * box.height() / box.width())))
    return "ok"


def has_ptap(arr):
    """True if the cell has a P+ substrate tap of its own (ring side or tap strip)."""
    import klayout.db as db
    ly, c = arr.ly, arr.cell
    comp = db.Region(c.begin_shapes_rec(ly.layer(22, 0)))
    pp = db.Region(c.begin_shapes_rec(ly.layer(31, 0)))
    return not (comp & pp).is_empty()


def build_fixture(arr, name, gds_path):
    """Test fixture of a cell without its own substrate tap (owner, task R step 1, proposal 4: "the block supplies
    the tap"): the cell inside a one-row P+ ring 0.30 um outside its outline, the ring tied to the cell's ring-net
    Metal2 pins (W / E, or S / N for a cell turned 90 degrees) by Metal2 + Via1, as the block will. Flattened, so that the cell's labels are the
    fixture's ports. Returns the fixture's cell name."""
    import klayout.db as db
    from mos_array import R
    ly, li = arr.ly, arr.li
    s = arr.s
    W, H = round(arr.info["width"] * 1000), round(arr.info["height"] * 1000)
    G, RW, RM = 300, 380, 400
    off = G + RW + RM
    co, sp, e, iq = R["co"], R["co_sp"], R["comp_enc_co"], R["imp_to_comp"]
    v1 = R["v1"]; land = v1 + 2 * R["mx_enc_v1"]
    fx = ly.create_cell(f"{name}_fixture")
    fx.insert(db.CellInstArray(arr.cell.cell_index(), db.Trans(off, off)))
    box = lambda layer, x0, y0, x1, y1: fx.shapes(li[layer]).insert(db.Box(x0, y0, x1, y1))
    x0i, y0i, x1i, y1i = off - G, off - G, off + W + G, off + H + G
    sides = dict(S=(x0i - RW, y0i - RW, x1i + RW, y0i), N=(x0i - RW, y1i, x1i + RW, y1i + RW),
                 W=(x0i - RW, y0i, x0i, y1i), E=(x1i, y0i, x1i + RW, y1i))
    ties = [p for p in arr.info["pins"] if p["net"] == s.ring_net and p["layer"] == "Metal2"]
    tie_y = sorted({round(off + p["y"] * 1000) for p in ties if p["side"] in "WE"})
    tie_x = sorted({round(off + p["x"] * 1000) for p in ties if p["side"] in "SN"})
    for k, (a, b, c, d) in sides.items():
        box("comp", a, b, c, d); box("m1", a, b, c, d)
        box("pplus", a - iq, b - iq, c + iq, d + iq)
        if k in "SN":
            yc = (b + d) // 2
            segs = [(a + e, c - e)]
            for tx in tie_x:                                    # no contact under a tie via
                sa, sb = segs.pop()
                segs += [(sa, tx - 400), (tx + 400, sb)]
            for (sa, sb) in segs:
                if sb - sa < co:
                    continue
                n = (sb - sa + sp) // (co + sp)
                xs = sa + ((sb - sa) - (n * co + (n - 1) * sp)) // 2
                for i in range(n):
                    box("contact", xs + i * (co + sp), yc - co // 2, xs + i * (co + sp) + co, yc + co // 2)
        else:
            xc = (a + c) // 2
            segs = [(b + 350, d - 350)]
            for ty in tie_y:
                sa, sb = segs.pop()
                segs += [(sa, ty - 400), (ty + 400, sb)]
            for (sa, sb) in segs:
                if sb - sa < co:
                    continue
                n = (sb - sa + sp) // (co + sp)
                ys = sa + ((sb - sa) - (n * co + (n - 1) * sp)) // 2
                for i in range(n):
                    box("contact", xc - co // 2, ys + i * (co + sp), xc + co // 2, ys + i * (co + sp) + co)
    for p in ties:
        y = round(off + p["y"] * 1000); bw = round(p["width"] * 1000)
        if p["side"] in "SN":
            x = round(off + p["x"] * 1000)
            if p["side"] == "S":                                # to the bus's own end (trimmed buses)
                yr = y0i - RW // 2
                box("m2", x - bw // 2, yr - land // 2, x + bw // 2, off + round(p.get("y0", 0.0) * 1000) + 400)
            else:
                yr = y1i + RW // 2
                box("m2", x - bw // 2, off + round(p.get("y1", H / 1000) * 1000) - 400, x + bw // 2, yr + land // 2)
            fx.shapes(li["via1"]).insert(db.Box(x - v1 // 2, yr - v1 // 2, x + v1 // 2, yr + v1 // 2))
            continue
        if p["side"] == "W":
            xr = x0i - RW // 2
            box("m2", xr - land // 2, y - bw // 2, off + round(p.get("x0", 0.0) * 1000) + 400, y + bw // 2)
        else:
            xr = x1i + RW // 2
            box("m2", off + round(p.get("x1", W / 1000) * 1000) - 400, y - bw // 2, xr + land // 2, y + bw // 2)
        fx.shapes(li["via1"]).insert(db.Box(xr - v1 // 2, y - v1 // 2, xr + v1 // 2, y + v1 // 2))
    FW, FH = W + 2 * off, H + 2 * off
    box("dualgate", 0, 0, FW, FH); box("prbnd", 0, 0, FW, FH)
    fx.flatten(-1, True)
    opt = db.SaveLayoutOptions(); opt.select_cell(fx.cell_index())
    ly.write(gds_path, opt)
    return fx.name, FW / 1000, FH / 1000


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
    if getattr(spec, "lines", None):
        from line_array import LineArray
        arr = LineArray(spec)
    elif getattr(spec, "stack", None):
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
    fixture = None
    if not has_ptap(arr):
        # no substrate tap in the cell (the block supplies it): the bare cell's DRC may show DF.14_MV only (tap
        # distance, the block's job); all checks and the negative test run on the fixture (cell + one-row ring)
        os.makedirs(os.path.join(d["verification"], name, "bare_drc"), exist_ok=True)
        bare = checks.drc(gds, name, os.path.join(d["verification"], name, "bare_drc"))
        extra = set(bare["violations"]) - {"DF.14_MV"}
        with open(os.path.join(d["verification"], name, "bare_drc", "result.txt"), "w") as fh:
            fh.write(f"bare cell (no substrate tap, the block supplies it): {bare['rules_executed']} rules, violations "
                     f"{bare['violations'] or 'none'}; allowed: DF.14_MV only -> {'PASS' if not extra else 'FAIL'}\n")
        fx_gds = os.path.join(d["layout/gds"], f"{name}_fixture.gds")
        fx_name, fw, fh_ = build_fixture(arr, name, fx_gds)
        nl = netlist(arr); nl.name = fx_name
        cdl = os.path.join(d["netlist/schematic"], f"{name}_fixture_klayout.cdl")
        spi = os.path.join(d["netlist/schematic"], f"{name}_fixture_magic.spice")
        nl.write(cdl, spi)
        fixture = dict(name=fx_name, w=fw, h=fh_, bare_ok=not extra)
        gds_chk, name_chk = fx_gds, fx_name
    else:
        gds_chk, name_chk = gds, name
    r = checks.run_all(gds_chk, name_chk, cdl=cdl, spice=spi, workdir=os.path.join(d["verification"], name),
                       only=["drc", "lvs", "magic_drc", "magic_lvs"])
    if fixture:
        r["pass"] = r["pass"] and fixture["bare_ok"]
        info["fixture"] = fixture
        with open(os.path.join(out, "layout", f"{name}.json"), "w") as fh:
            json.dump(info, fh, indent=1, default=str)
    with open(os.path.join(d["verification"], name, "summary.txt"), "w") as fh:
        fh.write(r["summary"].replace(os.path.abspath(out) + "/", "") + "\n")
    row = dict(name=name, w=info["width"], h=info["height"], area=info["area"],
               drc="PASS" if (r["drc"]["pass"] and (not fixture or fixture["bare_ok"])) else "FAIL", lvs="PASS" if r["lvs"]["pass"] else "FAIL",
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
    # negative test: one device of the reference 25 % narrower -> the PDK LVS deck must not match
    import re as _re
    neg = os.path.join(d["verification"], name, "negative")
    os.makedirs(neg, exist_ok=True)
    txt = open(cdl).read()
    m = _re.search(r"^M.*?W=([0-9.]+)u", txt, _re.M)
    i0, i1 = m.span(1)
    bad = os.path.join(neg, f"{name}_bad.cdl")
    open(bad, "w").write(txt[:i0] + f"{float(m.group(1)) * 0.75:g}" + txt[i1:])
    rn = checks.lvs(gds_chk, name_chk, bad, neg)
    row["neg"] = "PASS" if not rn["pass"] else "FAIL"
    with open(os.path.join(neg, "result.txt"), "w") as fh:
        fh.write(f"reference with the first device's W x 0.75 ({os.path.basename(bad)}): PDK KLayout LVS "
                 f"{'does not match' if not rn['pass'] else 'MATCHES'} -> {row['neg']}\n")
    row["ok"] &= row["neg"] == "PASS"
    render(gds, os.path.join(d["render"], f"{name}.png"))
    render_legible(gds, arr.info, os.path.join(d["render"], f"{name}_legible.png"),
                   os.path.join(d["render"], f"{name}_abutment.png"))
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
           + "  LVS-negative" + ("  ports" if ports else ""))
    lines = [hdr]
    for r in rows:
        lines.append(f"{r['name']:22s} {r['w']:7.2f} x {r['h']:6.2f} {r['area']:9.1f}  {r['drc']:11s}  {r['lvs']:11s}  "
                     f"{r['mdrc']:9s}  {r['mlvs']:10s}  {r['neg']}" + (f"        {r['ports']}" if ports else ""))
    txt = "\n".join(lines) + "\n"
    print(txt, end="")
    if names == list(nmos_arrays.PRIMITIVES):
        with open(os.path.join(out, "verification", "summary.txt"), "w") as fh:
            fh.write(txt)
    return 0 if all(r["ok"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
