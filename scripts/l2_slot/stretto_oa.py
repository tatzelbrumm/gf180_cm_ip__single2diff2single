#!/usr/bin/env python3
"""Stretto of oa_core_pd (owner, 12 Dec, via the coordinator): one substrate region for the NMOS, one n-well for the
PMOS, one shared tap ring per region, single devices on gate lines instead of cells in rings, matched groups as the
l1 cells build them. The sub-cells come from the revised l1 generators, unchanged, pinned by commit:

    NMOS gate lines   claude/l1-nmos-arrays eb731a63  scripts/primitives/nmos (line_array.py, nmos_arrays.py)
    PMOS mirror       claude/l1-pmos-arrays 2fb8efe9  macros/l1_pmos_primitives/layout/pmos_oa_core_mirror.gds
    start-up          l2s_su_oa (l2-slot b7ad4fa8, unchanged: "leave the start-up circuits as they are")

Sub-cells (written into p3prims' cache, so that p3block places and routes them like any primitive):

    oas_npair    oa_npair_slot as l1-nmos-arrays builds it (three vnc gate lines, M10 : M11, closed ring)
    oas_triode   oa_triode_slot (dummy MCS MCL MCL MCS dummy on one vbr line, L 17.5), ring S and E sides left
                 off: it stands on oas_npair's north ring side and leans on oas_nvbr's west side
    oas_nvbr     one vbr gate line, L 1: MC10 and MS2 (10 um islands, no dummies: single devices), SKS and MS3 lying
                 beside it; turned by 90 degrees, ring S side off (stands on oas_npair's ring)
    oas_psing    one vpc gate line, L 1: P8C (2 x 4 um), P2C, P0C, and SVPG lying beside it; drawn with the NMOS
                 gate-line generator (it has no PMOS option) and turned into PMOS here: implants swapped, the n-well
                 over the whole outline, the ring an n+ well tap on vdd; turned by 90 degrees, ring E side off (leans
                 on the mirror's west ring side)
    oas_mirror   pmos_oa_core_mirror as released, plus a Metal2 label on its gate strap (see mirror())
    l2s_su_oa    the released start-up cell

    python3 scripts/l2_slot/stretto_oa.py      # (re)generate the sub-cells into scripts/l2_slot/.cache/p3
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402

ROOT = P.ROOT
GEN = {"n": "eb731a63", "p": "2fb8efe9"}
SRC = os.path.join(HERE, ".cache", "stretto")
CELLS = ("oas_npair", "oas_triode", "oas_nvbr", "oas_pvpc", "oas_svpg", "oas_mirror", "oas_su")


def gen_src(kind):
    """the l1 generator sources at their pinned commit (git archive into the git-ignored cache)"""
    d = os.path.join(SRC, kind)
    mark = os.path.join(d, "COMMIT")
    if not (os.path.exists(mark) and open(mark).read().strip() == GEN[kind]):
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        tar = subprocess.run(["git", "-C", ROOT, "archive", GEN[kind], "scripts/primitives"], capture_output=True,
                             check=True).stdout
        subprocess.run(["tar", "-x", "-C", d], input=tar, check=True)
        with open(mark, "w") as f:
            f.write(GEN[kind] + "\n")
    return os.path.join(d, "scripts", "primitives")


def _nmos():
    p = os.path.join(gen_src("n"), "nmos")
    if p not in sys.path:
        sys.path.insert(0, p)
    import nmos_arrays as NA
    import line_array as LA
    return NA, LA


# rotate=90 turns the cell counter-clockwise: the ring side named in the generator's frame ends up on
# S -> E, E -> N, N -> W, W -> S. ring_rot() takes the sides wanted after the turn.
def ring_rot(N=True, S=True, E=True, W=True):
    return dict(S=E, E=N, N=W, W=S)


def _isl(dev, w, s, d):
    return dict(dev=dev, w=w, s=s, d=d)


def _spec(NA, LA, name, lines, w, l, ring, ring_net="vss", opts=None):
    s = LA.LineSpec(name=name, rows=[], w=w, l=l, polarity="n", ring_net=ring_net, ring=ring, ring_w=0.38, **NA.CKW)
    s.lines = lines
    s.line_opts = dict(NA.COMPACT, **(opts or {}))
    return s


OFF = dict(N=False, S=False, E=False, W=False)
LOOSE_N = ("oas_nvbr",)
LOOSE_P = ("oas_pvpc", "oas_svpg")


def specs():
    """owner, 12 Dec: "BREAK UP THE MIDDLE CELLS. THE SMALL TRANSISTORS DON'T BELONG INTO THE GUARD RING." / "move them
    wherever they fit": the single devices are gate lines without any ring (ring sides all off, as l1-nmos-arrays'
    nsw_s2d_pad / nen_s2d_pad), placed loose in the block; their bulk is the substrate tapped by the pair's and the
    triode's rings (NMOS) or the n-well tapped by the mirror's and the start-up row's ring (PMOS), within the latch-up
    distances. Same-gate devices share one gate line (vbr: MC10, MS2; vpc: P8C, P2C, P0C)."""
    NA, LA = _nmos()
    out = {}
    s = NA.oa_npair_slot_line()
    s.name = "oas_npair"
    out["oas_npair"] = s
    s = NA.oa_triode_slot_line(ring=dict(N=True, S=False, E=True, W=True))
    s.name = "oas_triode"
    out["oas_triode"] = s
    out["oas_nvbr"] = _spec(NA, LA, "oas_nvbr", [                     # four lines, no ring: MS2, MC10 (vbr), MS3, SKS
        dict(gate="vbr", l=1.0, islands=[_isl("MS2", 10.0, "vss", "ks")]),
        dict(gate="vbr", l=1.0, islands=[_isl("MC10", 10.0, "d10", "vpc")]),
        dict(gate="ks", l=2.0, islands=[_isl("MS3", 0.5, "vss", "vpc")]),
        dict(gate="en_b", l=1.0, islands=[_isl("SKS", 1.0, "vss", "ks")])], 10.0, 1.0, dict(OFF))
    out["oas_pvpc"] = _spec(NA, LA, "oas_pvpc", [dict(
        gate="vpc", l=1.0, islands=[_isl("P8C", 4.0, "c8", "vnc"), _isl("P8C", 4.0, "c8", "vnc"),
                                    _isl("P2C", 2.0, "c2", "vbr"), _isl("P0C", 1.0, "vpg", "vpc")])], 4.0, 1.0,
        dict(OFF), ring_net="vdd")
    out["oas_svpg"] = _spec(NA, LA, "oas_svpg", [dict(
        gate="en", l=1.0, islands=[_isl("SVPG", 1.0, "vdd", "vpg")])], 1.0, 1.0, dict(OFF), ring_net="vdd")
    return out


def to_pmos(ly, top):
    """the NMOS gate-line cell as PMOS: device implant n+ -> p+, tap implant p+ -> n+, n-well 0.10 um beyond the
    outline (it merges with the n-well of the neighbours it is placed against)"""
    import klayout.db as db
    top.flatten(True)
    nplus, pplus, nw = ly.layer(32, 0), ly.layer(31, 0), ly.layer(21, 0)
    a, b = db.Region(top.shapes(nplus)), db.Region(top.shapes(pplus))
    top.shapes(nplus).clear()
    top.shapes(pplus).clear()
    top.shapes(pplus).insert(a)
    top.shapes(nplus).insert(b)
    pr = db.Region(top.shapes(ly.layer(0, 0))).bbox()
    top.shapes(nw).insert(pr.enlarged(100, 100))     # devices 0.50 um inside the outline; DF.4c_MV wants 0.60


def split_pins(ly, top):
    """a ringless gate-line cell does not join the buses of one net in different channels (the generator ties bulk
    buses to the ring bars, which are left off): label every separate pin polygon of a net with its own name
    (net@1, net@2 ...), so that the router connects each of them; the block maps them back to the net"""
    import klayout.db as db
    for ll, dl in ((34, 34), (36, 36)):
        li, ld = ly.find_layer(ll, 10), ly.layer(dl, 0)
        if li is None:
            continue
        draw = db.Region(top.begin_shapes_rec(ld)).merged()
        polys = list(draw.each())
        seen = {}
        for sh in list(top.shapes(li).each()):
            if not sh.is_text():
                continue
            t = sh.text
            hit = [k for k, q in enumerate(polys) if q.inside(db.Point(t.x, t.y))]
            if not hit:
                continue
            ids = seen.setdefault(t.string, [])
            if hit[0] not in ids:
                ids.append(hit[0])
            k = ids.index(hit[0])
            if k:
                sh.text = db.Text(f"{t.string}@{k}", t.trans)


def write(name, arr, pmos=False):
    import klayout.db as db
    ly = arr.ly
    top = ly.top_cell()
    if pmos:
        to_pmos(ly, top)
    if name in LOOSE_N + LOOSE_P:
        split_pins(ly, top)
    os.makedirs(P.CACHE, exist_ok=True)
    gds = P.path(name)
    ly.write(gds)
    ports = []
    for li in (ly.find_layer(34, 10), ly.find_layer(36, 10)):
        if li is None:
            continue
        for sh in top.shapes(li).each():
            if sh.is_text() and sh.text.string not in ports:
                ports.append(sh.text.string)
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: generated by scripts/l2_slot/stretto_oa.py\n.subckt {name} {' '.join(ports)}\n.ends\n")
    i = arr.info
    return dict(size=[round(i["width"], 3), round(i["height"], 3)], ports=ports)


def mirror():
    """oas_mirror: pmos_oa_core_mirror (claude/l1-pmos-arrays 2fb8efe9) unchanged, plus one label: its gate pin is a
    Metal1 label on the west gate head, which the Metal2 strap of the same net beside it leaves no via room on; the
    strap (7 Via1 on the head) gets a Metal2 label vpg_oa (owner: pins are suggestions, move them freely)"""
    import klayout.db as db
    P.fetch(["pmos_oa_core_mirror"]) if not os.path.exists(P.path("pmos_oa_core_mirror")) else None
    ly = db.Layout()
    ly.read(P.path("pmos_oa_core_mirror"))
    top = ly.top_cell()
    top.name = "oas_mirror"
    m1 = db.Region(top.begin_shapes_rec(ly.layer(34, 0))).merged()
    m2 = db.Region(top.begin_shapes_rec(ly.layer(36, 0))).merged()
    lab = [sh.text for sh in top.shapes(ly.layer(34, 10)).each() if sh.is_text() and sh.text.string == "vpg_oa"][0]
    head = [q for q in m1.each() if q.inside(db.Point(lab.x, lab.y))][0]
    c = (m2 & db.Region(head)).bbox().center()
    top.shapes(ly.layer(36, 10)).insert(db.Text("vpg_oa", db.Trans(c.x, c.y)))
    ly.write(P.path("oas_mirror"))
    with open(P.path("oas_mirror", "net"), "w") as f:
        f.write("* oas_mirror: pmos_oa_core_mirror (2fb8efe9) plus a Metal2 label vpg_oa\n"
                ".subckt oas_mirror vpg_oa c2 c8 vdd\n.ends\n")
    b = db.Region(top.shapes(ly.layer(0, 0))).bbox().to_dtype(ly.dbu)
    return dict(size=[round(b.width(), 3), round(b.height(), 3)], ports=["vpg_oa", "c2", "c8", "vdd"])


# Outline trimming (rework): the generators' outlines carry margins for abutting any neighbour (0.85 um beyond a
# PMOS cell's n-well: half of NW.2b_MV; 0.40 um beyond an NMOS ring). Inside this block the neighbours are known, so
# the outline (PR boundary, layer 0/0) of a side is moved to the n-well edge (PMOS: DF.17_MV n-well to p+ tap 0.16,
# DF.16_MV n-well to n+ device COMP 0.60; the NMOS neighbours' outlines are their p+ implant edges, 0.40 um beyond
# their tap bars, which keeps a PMOS ring bar 0.16 um inside its n-well clear of them). Geometry unchanged.
TRIM_N = 0.20


def trim(name, sides, src=None, new=None):
    """move the outline of `sides` ("N", "S", "E", "W") onto the n-well (PMOS) or tap bar + TRIM_N (NMOS)"""
    import klayout.db as db
    ly = db.Layout()
    ly.read(P.path(src or name))
    top = ly.top_cell()
    if new:
        top.name = new
    li = ly.layer(0, 0)
    pr = db.Region(top.shapes(li)).bbox()
    nw = db.Region(top.begin_shapes_rec(ly.layer(21, 0))).bbox()
    if nw.empty():
        tap = (db.Region(top.begin_shapes_rec(ly.layer(22, 0))) & db.Region(top.begin_shapes_rec(ly.layer(31, 0))))
        f = tap.bbox().enlarged(int(TRIM_N * 1000), int(TRIM_N * 1000))
    else:
        f = nw
    l, b, r, t = pr.left, pr.bottom, pr.right, pr.top
    l, b = (f.left if "W" in sides else l), (f.bottom if "S" in sides else b)
    r, t = (f.right if "E" in sides else r), (f.top if "N" in sides else t)
    top.shapes(li).clear()
    top.shapes(li).insert(db.Box(l, b, r, t))
    ly.write(P.path(new or name))
    if new:
        txt = open(P.path(src, "net")).read().replace(src, new)
        with open(P.path(new, "net"), "w") as fh:
            fh.write(txt)
    return [round((r - l) / 1000, 3), round((t - b) / 1000, 3)]


def generate():
    NA, LA = _nmos()
    rep = {}
    rep["oas_mirror"] = mirror()
    rep["oas_mirror"]["generator"] = f"claude/l1-pmos-arrays {GEN['p']} pmos_oa_core_mirror.gds plus a label"

    for name, s in specs().items():
        arr = LA.LineArray(s)
        rep[name] = write(name, arr, pmos=(name in LOOSE_P))
        rep[name]["generator"] = f"claude/l1-nmos-arrays {GEN['n']} scripts/primitives/nmos/line_array.py"
    # outlines onto the wells / bars where the neighbour is known (geometry unchanged)
    rep["oas_mirror"]["size"] = trim("oas_mirror", "NSW")
    if not os.path.exists(P.path("l2s_su_oa")):
        P.fetch(["l2s_su_oa"])
    rep["oas_su"] = dict(size=trim("oas_su", "S", src="l2s_su_oa", new="oas_su"), ports=["ks", "ms1", "en_b", "vdd"],
                         generator="l2-slot b7ad4fa8 l2s_su_oa (unchanged), outline on its n-well at the south side")
    pf = os.path.join(P.CACHE, "provenance.json")
    prov = json.load(open(pf)) if os.path.exists(pf) else {}
    for name, r in rep.items():
        prov[name] = dict(commit={"oas_mirror": GEN["p"], "oas_su": "b7ad4fa8"}.get(name, GEN["n"]),
                          gds="generated by scripts/l2_slot/stretto_oa.py", netlist="-",
                          generator=r["generator"], size=r["size"])
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    return rep


# ---- placement ------------------------------------------------------------------------------------------------------
# Abutment: a generator cell with a ring side left off runs its neighbouring ring bars to 0.16 um inside its outline;
# a closed side's bar lies 0.40 um inside an NMOS gate-line cell's outline, TRIM_N inside a trimmed one, and 0.16 um
# inside a PMOS cell's n-well (= its trimmed outline). The cells abut (the router keeps outlines apart); join() closes
# the short gaps between bar ends and bars, and between the parallel bars of the mirror and the start-up row (tap
# COMP, implant and Metal1), so that each region has one continuous ring.
#
#   start-up oas_su (one row, its south ring side shared by the mirror below)
#   oas_triode | loose devices: PMOS (oas_svpg, oas_pvpc) under the start-up row against the mirror, NMOS (oas_nvbr:
#                MS2, MC10, MS3, SKS on four lines) on the pair's tap beside the triode | oas_mirror (E open: P1 joint)
#   oas_npair (closed ring; its north side the tap of the NMOS above)


def sizes():
    import klayout.db as db
    out = {}
    for c in CELLS:
        ly = db.Layout()
        ly.read(P.path(c))
        t = ly.top_cell()
        pr = db.Region(t.begin_shapes_rec(ly.layer(0, 0))).bbox()
        b = (t.bbox() if pr.empty() else pr).to_dtype(ly.dbu)
        out[c] = (round(b.width(), 3), round(b.height(), 3))
    return out


GAP_D = 0.70        # between loose devices (their outlines carry 0.50 um margins already)


def place():
    """[(instance, cell, x, y)] (lower left of the outline) and the block size"""
    S = sizes()
    wn, hn = S["oas_npair"]
    wt, ht = S["oas_triode"]
    wm, hm = S["oas_mirror"]
    ws, hs = S["oas_su"]
    W = round(max(wn, ws, wt + wm), 3)
    yb = hn                                          # triode, NMOS devices and the mirror stand on the pair's tap
    ys = round(yb + max(hm, ht), 3)                  # start-up row on the mirror
    xm = round(W - wm, 3)
    H = round(ys + hs, 3)
    pl = [("NP", "oas_npair", 0.0, 0.0), ("TR", "oas_triode", 0.0, yb), ("PM", "oas_mirror", xm, yb),
          ("SU", "oas_su", round(W - ws, 3), ys)]
    # NMOS: the four single-device lines (no ring) on the pair's tap beside the triode
    wv, hv = S["oas_nvbr"]
    pl.append(("NV", "oas_nvbr", wt, yb))
    # PMOS: the vpc line under the start-up row against the mirror, SVPG west of it (one n-well with both)
    wp, hp = S["oas_pvpc"]
    xp = round(xm - wp, 3)
    pl.append(("PV", "oas_pvpc", xp, round(ys - hp, 3)))
    wg, hg = S["oas_svpg"]
    pl.append(("PG", "oas_svpg", round(xp - wg, 3), round(ys - hg, 3)))
    assert wt + wv <= xm - 0.6 + 0.5, "NMOS devices too close to the mirror's n-well"
    assert yb + hv - 0.5 + 0.6 <= round(ys - hp, 3) - 0.1, "NMOS devices too close to the PMOS n-well"
    return pl, (W, H)


def assemble(gds, name="oas_place"):
    """placement only (no routing): for the abutment DRC"""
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
        pr = db.Region(c.shapes(ly.layer(0, 0))).bbox()          # (x, y) is the outline's lower left, as in the router
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(int(round(x * 1000)) - pr.left,
                                                             int(round(y * 1000)) - pr.bottom)))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, int(W * 1000), int(H * 1000)))
    ly.write(gds)
    join(gds, name)
    return W, H


JOIN_N, JOIN_P, JOIN_NW = 0.32, 0.62, 0.90     # closing half-widths: tap gaps below 0.64 / 1.24 um, wells below 1.8


def bridge_boxes():
    """the Metal1 that join() will add (tap bridges between abutted rings), in the block frame: the router gets them
    as keep-outs, so that no route passes through a gap that the post step closes"""
    import klayout.db as db
    tmp = os.path.join(P.CACHE, "oas_place.gds")
    assemble(tmp)
    ly = db.Layout()
    ly.read(tmp)
    top = ly.cell("oas_place")
    return [p.bbox().to_dtype(ly.dbu) for p in db.Region(top.shapes(ly.layer(34, 0))).merged().each()]


NW_SEP = 1.70      # NW.2b_MV: n-wells of different potential


def join(gds, top_name, exclude=None):
    """block post step: (1) close the gaps between ring bars of abutted cells (NMOS: p+ substrate taps outside the
    n-well; PMOS: n+ well taps inside it) with tap COMP, its implant and Metal1; (2) merge the n-wells of the PMOS
    cells (gaps below 1.8 um, NW.2b_MV 1.7 between separate wells); (3) one Dualgate over the whole block.
    exclude: {"tap": [(x1, y1, x2, y2) um], "nwell": [...], "dualgate": [...]}: no fill / no Dualgate there (pnp8:
    its units keep their own n-wells, and it is a 3.3 V structure outside Dualgate); "nwell_keep": boxes around n-wells
    of another potential, which no n-well fill may come nearer than NW.2b_MV; "implant_seam": True closes implant gaps
    below the implant space between abutted cells (not inside the "tap" boxes, 0.5 um in from their edges)."""
    import klayout.db as db
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell(top_name)
    L = {k: ly.layer(*v) for k, v in dict(comp=(22, 0), nw=(21, 0), np=(32, 0), pp=(31, 0), m1=(34, 0),
                                           dg=(55, 0), pr=(0, 0)).items()}
    reg = {k: db.Region(top.begin_shapes_rec(li)).merged() for k, li in L.items()}
    um = lambda v: int(round(v * 1000))  # noqa: E731
    added = {}
    for kind, d, imp in (("n", JOIN_N, "pp"), ("p", JOIN_P, "np")):
        tap = (reg["comp"] & reg[imp])
        tap = (tap - reg["nw"]) if kind == "n" else (tap & reg["nw"])
        tap.merge()
        fill = (tap.sized(um(d)).sized(-um(d)) - tap).merged()
        for b in (exclude or {}).get("tap", []):
            fill -= db.Region(db.Box(um(b[0]), um(b[1]), um(b[2]), um(b[3])))
        if fill.is_empty():
            continue
        top.shapes(L["comp"]).insert(fill)
        top.shapes(L["m1"]).insert(fill)
        top.shapes(L[imp]).insert(fill.sized(um(0.16)) - reg[{"pp": "np", "np": "pp"}[imp]])
        added[kind] = fill.count()
    nw = reg["nw"]
    nwf = (nw.sized(um(JOIN_NW)).sized(-um(JOIN_NW)) - nw).merged()
    for b in (exclude or {}).get("nwell", []):
        nwf -= db.Region(db.Box(um(b[0]), um(b[1]), um(b[2]), um(b[3])))
    for b in (exclude or {}).get("nwell_keep", []):     # wells of another potential (e.g. pmos_rb_tubs on bt): no
        keep = nw & db.Region(db.Box(um(b[0]), um(b[1]), um(b[2]), um(b[3])))    # fill within NW.2b_MV of them
        nwf -= keep.sized(um(NW_SEP))
    top.shapes(L["nw"]).insert(nwf)
    added["nwell"] = nwf.count()
    if (exclude or {}).get("implant_seam"):            # abutted cells whose implants stop short of their outlines
        for imp, other in (("pp", "np"), ("np", "pp")):  # (a cap's p+ 0.10 inside, a ring's at it): gaps < 0.40
            r = db.Region(top.begin_shapes_rec(L[imp])).merged()        # (NP.2 / PP.2) closed, never onto the
            f = (r.sized(um(0.2)).sized(-um(0.2)) - r - db.Region(top.begin_shapes_rec(L[other])).merged()).merged()
            for b in (exclude or {}).get("tap", []):     # other implant
                f -= db.Region(db.Box(um(b[0]) + um(0.5), um(b[1]) + um(0.5), um(b[2]) - um(0.5), um(b[3]) - um(0.5)))
            top.shapes(L[imp]).insert(f)
            added[imp + "_seam"] = f.count()
    dgr = db.Region(reg["pr"].bbox())
    for b in (exclude or {}).get("dualgate", []):        # e.g. pnp8: a 3.3 V structure without Dualgate
        dgr -= db.Region(db.Box(um(b[0]), um(b[1]), um(b[2]), um(b[3])))
    top.shapes(L["dg"]).insert(dgr)
    ly.write(gds)
    return added





if __name__ == "__main__":
    for k, v in generate().items():
        print(f"{k:12s} {v['size'][0]:7.2f} x {v['size'][1]:6.2f}  ports {v['ports']}")
    if len(sys.argv) > 1:
        print(place())
        print("assembled", assemble(sys.argv[1]))
