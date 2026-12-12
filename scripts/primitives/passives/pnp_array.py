# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Bandgap PNP array 1 : 8, common centroid 3 x 3: Q1 in the centre, 8 x Q2 around it (IHP bg_pnp_c, Banba core).

Each device is the PDK's fixed layout of the vertical PNP (libs.tech/klayout/tech/pymacros/klayout_api_cells/bjt/
<device>.gds: emitter, n-well base ring, p+ collector ring, DRC_BJT and LVS_BJT markers), copied without its text
labels, collector rings 0.34 um apart (DF.3c_LV 0.32 inside DRC_BJT), p+ implant filled across the gaps.
Base = collector = vss, as in the Banba core (`XQ1 vss vss ea pnp_05p00x05p00`): every base ring is joined to its collector ring by Metal1 at the four corners,
and all collector rings form one Metal1 grid tied to an outer p+ ring.

Metal2: e2 runs as a "C" through the eight outer emitters (left column, top row, right column, bottom right pair),
open between the bottom-left and bottom-centre device. ea is a Metal2 pad with a Via1 array on the centre emitter
and its pin is a label there (owner, 11 Dec: no pin line; l2 routes to it, in Metal2 through the opening of the C
or from above). Pins: e2 on the top edge (Metal2), ea on the centre emitter (Metal2), vss on the collector grid
(Metal1 label).

  PYTHONPATH=scripts/primitives python3 -m passives.pnp_array --out macros/passives --name pnp8
"""
import argparse
import json
import os

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

from . import layers as Ly
from .geom import Cell, cut_row, p_ring, snap, d

PDK_BJT = os.path.join(os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD"),
                       "libs.tech/klayout/tech/pymacros/klayout_api_cells/bjt")
SKIP = {(34, 10), (22, 10), (36, 10), (30, 10)}     # the PDK cell's text labels are not copied


def load_unit(device):
    """Regions per layer of the PDK device cell, shifted so that its bounding box starts at (0, 0); geometry dict."""
    ly = kdb.Layout()
    ly.read(os.path.join(PDK_BJT, f"{device}.gds"))
    top = ly.cell(device)
    bb = top.bbox()
    t = kdb.Trans(-bb.left, -bb.bottom)
    regs = {}
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        if (info.layer, info.datatype) in SKIP:
            continue
        r = kdb.Region(top.begin_shapes_rec(li)).transformed(t)
        if not r.is_empty():
            regs[(info.layer, info.datatype)] = r
    size = bb.width() * ly.dbu
    # rings from the COMP layer: emitter (no hole), base ring, collector ring (holes), in um relative to the bbox
    comp = regs[(22, 0)].merged()
    rings = []
    for p in comp.each():
        b = p.bbox()
        hole = None
        if p.holes():
            pts = list(p.each_point_hole(0))
            hole = (min(q.x for q in pts), min(q.y for q in pts), max(q.x for q in pts), max(q.y for q in pts))
        rings.append(((b.left, b.bottom, b.right, b.top), hole))
    rings.sort(key=lambda r: -(r[0][2] - r[0][0]))          # collector, base, emitter
    return regs, size, rings


def generate(out, name, device="pnp_05p00x05p00", sub="vss", e1="ea", e2="e2", ring=True, share=False, gap=0.34):
    regs, size, rings = load_unit(device)
    (col_box, col_hole), (base_box, base_hole), (em_box, _) = rings
    um = lambda v: v * 0.001
    # shared collector rings (owner request, 9 Dec; opt-in, NOT legal under the PDK KLayout deck): neighbours overlap so
    # that the right collector-ring segment of one device is the left segment of the next (pitch = hole edge - ring
    # outer edge). Magic DRC and netgen accept it. The KLayout deck does not: BJT.2 (drc_bjt.rb:41) wants each DRC_BJT
    # to cover all p+ COMP in psub it touches, i.e. the whole shared collector grid, while the LVS deck takes the
    # collector terminal from the extents of p+ inside DRC_BJT (bjt_derivations.lvs), so merged markers short e1/e2/sub.
    # Cut markers give BJT.2 x9 and DF.3c_LV x28 (COMP cut at the marker gap). Default: separate rings, PP.2 between.
    # separate rings (default): collector-ring COMP gap `gap` between neighbours. 0.34 um (owner, 9 Dec: as close as
    # legal): DF.3c_LV wants 0.32 um COMP space inside DRC_BJT; the PDK's DRC_BJT sits 0.16 um beyond the collector
    # COMP, so 0.34 keeps the neighbours' markers 0.02 um apart (separate collector terminals for the LVS deck) and
    # 0.18 um from the other device's COMP (BJT.3, 0.1). The p+ implant is filled across the gap (else PP.2, 0.40).
    # Until 9 Dec the pitch was cell + 0.40 um (PPlus 0.40 apart), i.e. gap 0.72.
    P = snap((col_hole[2] - col_box[0]) * 0.001) if share else snap((col_box[2] - col_box[0]) * 0.001 + gap)
    ly = kdb.Layout()
    ly.dbu = 0.001
    c = Cell(ly, name)
    centers, roles = {}, {}
    m1 = kdb.Region()
    for i in range(3):
        for j in range(3):
            ox, oy = d(i * P), d(j * P)
            t = kdb.Trans(ox, oy)
            for ld, r in regs.items():
                if ld == (34, 0) or (share and ld in ((33, 0), (127, 5))):
                    continue
                c.cell.shapes(ly.layer(*ld)).insert(r.transformed(t))
            if share:
                # contacts: a shared collector-ring segment keeps the contacts of the cell to its left / below only
                for q in regs[(33, 0)].each():
                    b = q.bbox()
                    cxl, cyl = b.center().x, b.center().y
                    if (i > 0 and cxl < col_hole[0]) or (j > 0 and cyl < col_hole[1]):
                        continue
                    c.cell.shapes(ly.layer(33, 0)).insert(b.moved(ox, oy))
                # DRC_BJT per device, cut at the centre line of each shared ring segment with a 0.02 um gap: the
                # PDK LVS deck takes the collector terminal from the extents of p+ COMP inside DRC_BJT
                # (bjt_derivations.lvs:84, 94); one merged marker would give all nine devices one collector region
                g = 10
                cl, cr = (col_box[0] + col_hole[0]) // 2, (col_hole[2] + col_box[2]) // 2
                cb, ct = (col_box[1] + col_hole[1]) // 2, (col_hole[3] + col_box[3]) // 2
                full = int(round(size / 0.001))
                x1 = 0 if i == 0 else cl + g
                x2 = full if i == 2 else cr - g
                y1 = 0 if j == 0 else cb + g
                y2 = full if j == 2 else ct - g
                c.cell.shapes(ly.layer(127, 5)).insert(kdb.Box(ox + x1, oy + y1, ox + x2, oy + y2))
            # Metal1: emitter, base ring, collector ring (from the PDK cell), plus corner bridges base <-> collector
            m1 += regs[(34, 0)].transformed(t)
            # bridges from the collector ring into the base ring at the four corners (0.1 um into the collector
            # ring, up to the base ring's inner edge; 0.32 um short of the emitter)
            ch, bh, o = col_hole, base_hole, 100
            for (xa, xb) in ((ch[0] - o, bh[0]), (bh[2], ch[2] + o)):
                for (ya, yb) in ((ch[1] - o, bh[1]), (bh[3], ch[3] + o)):
                    m1 += kdb.Region(kdb.Box(ox + xa, oy + ya, ox + xb, oy + yb))
            cx = snap(i * P + um((em_box[0] + em_box[2]) / 2))
            cy = snap(j * P + um((em_box[1] + em_box[3]) / 2))
            centers[(i, j)] = (cx, cy)
            roles[(i, j)] = e1 if (i, j) == (1, 1) else e2
    # collector rings joined into one grid: the array's collector box minus each cell's collector hole
    arr = kdb.Box(d(um(col_box[0])), d(um(col_box[1])), d(2 * P + um(col_box[2])), d(2 * P + um(col_box[3])))
    grid = kdb.Region(arr)
    for i in range(3):
        for j in range(3):
            grid -= kdb.Region(kdb.Box(col_hole[0], col_hole[1], col_hole[2], col_hole[3]).moved(d(i * P), d(j * P)))
    m1 = (m1 + grid).merged()
    if not share:
        # p+ implant filled across the gaps between the cells (one implant region; PPlus 0.02 um apart otherwise)
        pp = regs[(31, 0)].bbox()
        outer = kdb.Region()
        for i in range(3):
            for j in range(3):
                outer += kdb.Region(pp.moved(d(i * P), d(j * P)))
        fill = kdb.Region(outer.bbox()) - outer
        c.cell.shapes(ly.layer(31, 0)).insert(fill)
    c.cell.shapes(ly.layer(*Ly.METAL1)).insert(m1)
    ex = um(em_box[2] - em_box[0]) / 2                     # half emitter
    # Metal2 and Via1
    def pad(x1, y1, x2, y2):
        c.box(Ly.METAL2, x1, y1, x2, y2)
        cut_row(c, Ly.VIA1, x1, y1, x2, y2, Ly.V1_SIZE, Ly.V1_SPACE, 0.1, 0.1)
    h = 0.6                                                # half width of the e2 strips
    for (i, j), (x, y) in centers.items():
        if roles[(i, j)] == e2 and (i, j) != (1, 0):
            pad(x - h, y - h, x + h, y + h)
    xb, yb = centers[(1, 0)]
    pad(xb + 0.4, yb - h, xb + 0.4 + 2 * h, yb + h)        # bottom-centre Q2: pad right of the ea channel
    xq, yq = centers[(1, 1)]
    ea_x = (xq - 2.0, xq - 0.8)                            # free Metal2 channel from the bottom edge up to the ea pad
    he = 1.2                                               # ea pad 2.4 x 2.4 um on the centre emitter, 4 x 4 Via1
    pad(xq - he, yq - he, xq + he, yq + he)
    (x00, y00), (x02, y02), (x20, y20), (x22, y22) = centers[(0, 0)], centers[(0, 2)], centers[(2, 0)], centers[(2, 2)]
    c.box(Ly.METAL2, x00 - h, y00 - h, x00 + h, y02 + h)   # left column
    c.box(Ly.METAL2, x20 - h, y20 - h, x20 + h, y22 + h)   # right column
    c.box(Ly.METAL2, x02 - h, y02 - h, x22 + h, y22 + h)   # top row
    c.box(Ly.METAL2, xb + 0.4, yb - h, x20 + h, yb + h)    # bottom-centre to bottom-right
    # guard ring and boundary
    ax1, ay1, ax2, ay2 = 0.0, 0.0, snap(2 * P + size), snap(2 * P + size)
    gap = 1.0
    if ring:
        outer = p_ring(c, ax1 - gap, ay1 - gap, ax2 + gap, ay2 + gap, w=0.6)
        # Metal1 frame from the collector grid to the ring
        cx1, cy1, cx2, cy2 = um(arr.left), um(arr.bottom), um(arr.right), um(arr.top)
        for (a, b, e, f) in ((ax1 - gap, ay1 - gap, cx1, ay2 + gap), (cx2, ay1 - gap, ax2 + gap, ay2 + gap),
                             (ax1 - gap, ay1 - gap, ax2 + gap, cy1), (ax1 - gap, cy2, ax2 + gap, ay2 + gap)):
            c.box(Ly.METAL1, a, b, e, f)
        ox1, oy1, ox2, oy2 = outer[0] - 0.5, outer[1] - 0.5, outer[2] + 0.5, outer[3] + 0.5
    else:
        # no outer ring: boundary 0.2 beyond the PPlus of the cells (PP.2 with a neighbour's 0.2)
        ox1, oy1, ox2, oy2 = ax1 - 0.2, ay1 - 0.2, ax2 + 0.2, ay2 + 0.2
    c.box(Ly.PR_BNDRY, ox1, oy1, ox2, oy2)
    # pins
    xt = centers[(1, 2)][0]
    c.box(Ly.METAL2, xt - 0.3, y02, xt + 0.3, oy2)
    c.label(Ly.METAL2_LABEL, e2, xt, oy2 - 0.2)
    c.label(Ly.METAL2_LABEL, e1, xq, yq)                   # ea: label on its emitter pad, no pin line
    if ring:
        lx, lyy = snap(ax1 - gap - 0.3), snap((ay1 + ay2) / 2)
    else:
        # no outer ring: the label goes on the collector grid (left edge of the array, middle)
        lx, lyy = snap(um(col_box[0]) + 0.2), snap((ay1 + ay2) / 2)
    c.label(Ly.METAL1_LABEL, sub, lx, lyy)
    pins = {e2: ("Metal2", xt, oy2 - 0.2), e1: ("Metal2", xq, yq), sub: ("Metal1", lx, lyy)}
    # origin at the lower-left corner
    dx, dy = -ox1, -oy1
    t = kdb.Trans(d(dx), d(dy))
    for li in ly.layer_indexes():
        c.cell.shapes(li).transform(t)
    r3 = lambda v: round(snap(v), 3)
    pins = {k: (v[0], r3(v[1] + dx), r3(v[2] + dy)) for k, v in pins.items()}
    W, H = r3(ox2 - ox1), r3(oy2 - oy1)
    os.makedirs(f"{out}/layout/gds", exist_ok=True)
    os.makedirs(f"{out}/netlist/source", exist_ok=True)
    gds = f"{out}/layout/gds/{name}.gds"
    ly.write(gds)
    with open(f"{out}/netlist/source/{name}.spice", "w") as f:
        f.write(f"* {name}: bandgap PNP array 1 : 8, 3 x 3 common centroid of {device} (Q1 centre on {e1}, "
                f"8 x Q2 on {e2}); base = collector = {sub}; generated by scripts/primitives/passives/pnp_array.py\n")
        f.write(f".subckt {name} {e1} {e2} {sub}\n")
        k = 0
        for (i, j) in sorted(roles):
            f.write(f"XQ{k} {sub} {sub} {roles[(i, j)]} {device}\n")
            k += 1
        f.write(f".ends {name}\n")
    meta = {"cell": name, "gds": gds, "device": device, "pitch_um": P, "array_um": (ax2 - ax1, ay2 - ay1),
            "outline_um": (0.0, 0.0, W, H), "size_um": (W, H), "area_um2": round(W * H, 1), "pins": pins,
            "roles": {f"{i},{j}": r for (i, j), r in roles.items()},
            "ea_channel_x_um": (r3(ea_x[0] + dx), r3(ea_x[1] + dx)),
            "emitter_centres_um": {f"{i},{j}": (r3(x + dx), r3(y + dy)) for (i, j), (x, y) in centers.items()},
            "ports": [e1, e2, sub]}
    with open(f"{out}/layout/gds/{name}.json", "w") as f:
        json.dump(meta, f, indent=1)
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--device", default="pnp_05p00x05p00")
    ap.add_argument("--no-ring", action="store_true")
    ap.add_argument("--gap", type=float, default=0.34, help="collector-ring COMP gap between neighbours (um)")
    ap.add_argument("--share", action="store_true",
                    help="shared collector rings (fails PDK KLayout DRC BJT.2/DF.3c_LV; Magic/netgen pass)")
    ap.add_argument("--out", default="macros/passives")
    ap.add_argument("--name", default="pnp8")
    a = ap.parse_args()
    m = generate(a.out, a.name, a.device, ring=not a.no_ring, share=a.share, gap=a.gap)
    print(json.dumps({k: m[k] for k in ("cell", "device", "pitch_um", "size_um", "area_um2")}))
