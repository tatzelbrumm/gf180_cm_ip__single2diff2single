#!/usr/bin/env python3
"""Stretto of bg_core_pd (owner, 12 Dec, via the coordinator: "Go with bg_core_pd", in the style settled for
oa_core_pd: small transistors as ringless gate lines, one ring per well type where latch-up allows, shared ring sides
and wells, no free columns). Helpers from stretto_oa.py. Cells, pinned by commit:

    bgs_res     bg_res      l1-passives ecd95c71 (106.60 x 16.59; one dummy per end: the sheet's XDR2 / XDR3 are not
                            drawn, see p3block's drop list and BACKANNOTATION.md section 7)
    bgs_pnp     pnp8        l1-passives ecd95c71 (25.28 x 25.28; collector rings = substrate taps)
    bgs_npair   bg_npair_slot_line()  l1-nmos-arrays eb731a63 (NA / NB, matched, as l1 builds them)
    bgs_n3      MS2 (g), MS3 (ks), SKS (en_b): three lines, no ring
    bgs_spg     SPG (en): one line, no ring, made PMOS
    bgs_mirror  pmos_bg_mirror      l1-pmos-arrays 2fb8efe9, outline on its n-well at E (the cascodes' side), plus
                                    a Metal2 label vpg_bg on its gate strap (turned by 180 degrees it needed more
                                    Metal3: 7.8 um2 in 11 pieces against 6.9 in 10)
    bgs_casc    pmos_bg_cascodes    l1-pmos-arrays 2fb8efe9, outline on its n-well at W and E
    bgs_su      l2s_su_bg           l2-slot a5f9c000 (start-up, unchanged), outline on its n-well at S and E

    python3 scripts/l2_slot/stretto_bg.py [placement.gds]
"""
import json
import os
import klayout.db as db
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402
import stretto_oa as SO  # noqa: E402

ROOT = P.ROOT
PASSIVES = "ecd95c71"
SRC = {  # derived cell: (commit, path in the repository, cell name there, subckt ports)
    "bgs_res": (PASSIVES, "macros/passives/layout/gds/bg_res.gds", "bg_res", "ea vssr eb e2 vpc vpg sub"),
    "bgs_pnp": (PASSIVES, "macros/passives/layout/gds/pnp8.gds", "pnp8", "e2 ea vss"),
    "bgs_mirror": (SO.GEN["p"], "macros/l1_pmos_primitives/layout/pmos_bg_mirror.gds", "pmos_bg_mirror",
                   "vpg_bg ca cb vdd"),
    "bgs_casc": (SO.GEN["p"], "macros/l1_pmos_primitives/layout/pmos_bg_cascodes.gds", "pmos_bg_cascodes",
                 "cb ca vpg_bg g vpc_bg vdd"),
    "bgs_su": ("a5f9c000", "macros/l1_pmos_primitives/layout/l2s_su_bg.gds", "l2s_su_bg", "en_b ms1m ks vdd"),
}
TRIM = {"bgs_mirror": "E", "bgs_casc": "WE", "bgs_su": "SE"}
CELLS = ("bgs_res", "bgs_pnp", "bgs_npair", "bgs_n3", "bgs_spg", "bgs_mirror", "bgs_casc", "bgs_su")
LOOSE = ("bgs_n3", "bgs_spg")


def copy_cell(name):
    """a released cell from git, renamed (geometry unchanged)"""
    import klayout.db as db
    commit, path, orig, ports = SRC[name]
    data = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path}"], capture_output=True, check=True).stdout
    os.makedirs(P.CACHE, exist_ok=True)
    tmp = P.path(name) + ".src"
    with open(tmp, "wb") as f:
        f.write(data)
    ly = db.Layout()
    ly.read(tmp)
    os.remove(tmp)
    ly.top_cell().name = name
    ly.write(P.path(name))
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: {orig} at {commit} ({path}), renamed\n.subckt {name} {ports}\n.ends\n")


def specs():
    NA, LA = SO._nmos()
    I = SO._isl
    out = {}
    s = NA.bg_npair_slot_line()                     # closed ring: pnp8 beside it is outside Dualgate (no shared tap)
    s.name = "bgs_npair"
    out["bgs_npair"] = s
    out["bgs_n3"] = SO._spec(NA, LA, "bgs_n3", [
        dict(gate="g", l=1.0, islands=[I("MS2", 10.0, "vss", "ks")]),
        dict(gate="ks", l=2.0, islands=[I("MS3", 0.5, "vss", "vpg")]),
        dict(gate="en_b", l=1.0, islands=[I("SKS", 1.0, "vss", "ks")])], 10.0, 1.0, dict(SO.OFF))
    out["bgs_spg"] = SO._spec(NA, LA, "bgs_spg", [
        dict(gate="en", l=1.0, islands=[I("SPG", 1.0, "vdd", "vpg")])], 1.0, 1.0, dict(SO.OFF), ring_net="vdd")
    return out


IMP_CLOSE = 0.21     # NP.2 / PP.2 implant space 0.40: islands of different width stacked 0.22 apart get a seam


def close_implants(ly, top):
    """Close implant gaps below the implant space rule between stacked ringless islands (one implant per cell)."""
    for layer in (31, 32):
        li = ly.find_layer(layer, 0)
        if li is None:
            continue
        d = int(round(IMP_CLOSE / ly.dbu))
        r = db.Region(top.shapes(li)).merged()
        if r.is_empty():
            continue
        top.shapes(li).clear()
        top.shapes(li).insert(r.sized(d).sized(-d).merged())


def write(name, arr, pmos=False, loose=False):
    ly = arr.ly
    top = ly.top_cell()
    if pmos:
        SO.to_pmos(ly, top)
    if loose:
        SO.split_pins(ly, top)
        close_implants(ly, top)
    os.makedirs(P.CACHE, exist_ok=True)
    ly.write(P.path(name))
    ports = []
    for li in (ly.find_layer(34, 10), ly.find_layer(36, 10)):
        if li is None:
            continue
        for sh in top.shapes(li).each():
            if sh.is_text() and sh.text.string not in ports:
                ports.append(sh.text.string)
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: generated by scripts/l2_slot/stretto_bg.py\n.subckt {name} {' '.join(ports)}\n.ends\n")


def m2_label(name, net):
    """the gate pin of pmos_bg_mirror is a Metal1 label on its west gate head, where the Metal2 strap of the same net
    (7 Via1 on the head) leaves no via room: one Metal2 label of the same net on the strap (as oas_mirror)"""
    ly = db.Layout()
    ly.read(P.path(name))
    top = ly.top_cell()
    m1 = db.Region(top.begin_shapes_rec(ly.layer(34, 0))).merged()
    m2 = db.Region(top.begin_shapes_rec(ly.layer(36, 0))).merged()
    lab = [sh.text for sh in top.shapes(ly.layer(34, 10)).each() if sh.is_text() and sh.text.string == net][0]
    head = [q for q in m1.each() if q.inside(db.Point(lab.x, lab.y))][0]
    c = (m2 & db.Region(head)).bbox().center()
    top.shapes(ly.layer(36, 10)).insert(db.Text(net, db.Trans(c.x, c.y)))
    ly.write(P.path(name))


def generate():
    NA, LA = SO._nmos()
    rep = {}
    for name, s in specs().items():
        write(name, LA.LineArray(s), pmos=(name == "bgs_spg"), loose=(name in LOOSE))
        rep[name] = f"claude/l1-nmos-arrays {SO.GEN['n']} line_array.py"
    for name in SRC:
        copy_cell(name)
        rep[name] = f"{SRC[name][0]} {SRC[name][1]}"
    m2_label("bgs_mirror", "vpg_bg")
    for name, sides in TRIM.items():
        SO.trim(name, sides)
    sz = sizes()
    pf = os.path.join(P.CACHE, "provenance.json")
    prov = json.load(open(pf)) if os.path.exists(pf) else {}
    for name in CELLS:
        prov[name] = dict(commit=SRC[name][0] if name in SRC else SO.GEN["n"], source=rep[name], size=sz[name],
                          gds="generated / derived by scripts/l2_slot/stretto_bg.py", netlist="-")
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    return {n: dict(size=sz[n], source=rep[n]) for n in CELLS}


def sizes():
    import klayout.db as db
    out = {}
    for c in CELLS:
        ly = db.Layout()
        ly.read(P.path(c))
        t = ly.top_cell()
        pr = db.Region(t.shapes(ly.layer(0, 0))).bbox()
        b = (t.bbox() if pr.empty() else pr).to_dtype(ly.dbu)
        out[c] = (round(b.width(), 3), round(b.height(), 3))
    return out


# ---- placement ------------------------------------------------------------------------------------------------------
#   row 2:  pnp8 (outside Dualgate) | NA / NB pair | MS2 MS3 SKS (no ring) | mirror | cascodes | SPG
#                  start-up row over the pair and the single devices, its east end on the mirror's n-well (one n-well,
#                  its east ring side bridged to the mirror's west side)
#   row 1:  bg_res (full width; its substrate tap strip on the block's bottom edge)
GAP_Q = 0.20        # pnp8's p+ implant ends 0.20 um inside its outline, the pair's at its outline: PP.2 0.40


def place():
    S = sizes()
    wr, hr = S["bgs_res"]
    wq, hq = S["bgs_pnp"]
    wn, hn = S["bgs_npair"]
    w3, h3 = S["bgs_n3"]
    wm, hm = S["bgs_mirror"]
    wc, hc = S["bgs_casc"]
    wg, hg = S["bgs_spg"]
    ws, hs = S["bgs_su"]
    y0 = hr
    xn = round(wq + GAP_Q, 3)
    x3 = round(xn + wn, 3)
    xm = round(x3 + w3, 3)
    xc = round(xm + wm, 3)
    xg = round(xc + wc, 3)
    xs = round(xm - ws, 3)                     # start-up row: its east end against the mirror's west side
    ys = round(y0 + hn, 3)                     # on the pair's north ring side (its n-well 0.40 from the bar)
    assert xs >= wq + GAP_Q - 1e-6, ("start-up row runs into pnp8", xs, wq)
    assert ys + hs <= y0 + hq + 1e-6, "start-up row above pnp8's top"
    assert y0 + h3 <= ys - 0.1, "NMOS single devices too close to the start-up row's n-well"
    W = round(max(wr, xg + wg), 3)
    H = round(y0 + max(hq, hm, hn + hs, hc, hg), 3)
    return [("R", "bgs_res", 0.0, 0.0), ("Q", "bgs_pnp", 0.0, y0), ("N", "bgs_npair", xn, y0),
            ("N3", "bgs_n3", x3, y0), ("M", "bgs_mirror", xm, y0), ("K", "bgs_casc", xc, y0),
            ("G", "bgs_spg", xg, y0), ("SU", "bgs_su", xs, ys)], (W, H)


def exclude():
    """join() keeps out of pnp8: its units have separate n-wells (bases) and collector rings of their own, and it is a
    3.3 V structure: the block's Dualgate leaves its outline out"""
    pl, _ = place()
    S = sizes()
    x, y = [(p[2], p[3]) for p in pl if p[0] == "Q"][0]
    w, h = S["bgs_pnp"]
    return {"tap": [(x - 1.0, y - 1.0, x + w + 1.0, y + h + 1.0)],
            "nwell": [(x - 2.0, y - 2.0, x + w + 2.0, y + h + 2.0)], "dualgate": [(x, y, x + w, y + h)]}


def join(gds, top_name):
    return SO.join(gds, top_name, exclude=exclude())


def assemble(gds, name="bgs_place"):
    """placement only (no routing), (x, y) = the outline's lower left as in the router; then the post step"""
    import klayout.db as db
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(name)
    pl, (W, H) = place()
    for inst, cell, x, y in pl:
        src = db.Layout()
        src.read(P.path(cell))
        c = ly.create_cell(cell) if not ly.has_cell(cell) else ly.cell(cell)
        c.copy_tree(src.top_cell())
        pr = db.Region(c.shapes(ly.layer(0, 0))).bbox()
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(int(round(x * 1000)) - pr.left,
                                                             int(round(y * 1000)) - pr.bottom)))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, int(W * 1000), int(H * 1000)))
    ly.write(gds)
    join(gds, name)
    return W, H


def bridge_boxes():
    import klayout.db as db
    tmp = os.path.join(P.CACHE, "bgs_place.gds")
    assemble(tmp)
    ly = db.Layout()
    ly.read(tmp)
    top = ly.cell("bgs_place")
    return [p.bbox().to_dtype(ly.dbu) for p in db.Region(top.shapes(ly.layer(34, 0))).merged().each()]


if __name__ == "__main__":
    for k, v in generate().items():
        print(f"{k:11s} {v['size'][0]:7.2f} x {v['size'][1]:6.2f}  {v['source']}")
    if len(sys.argv) > 1:
        print(place())
        print("assembled", assemble(sys.argv[1]))
