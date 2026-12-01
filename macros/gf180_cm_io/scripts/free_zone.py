# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Room and layers of a gutted pad: free rectangles per layer, Metal3 rails and where they can be tapped, gate stubs.

usage: python3 -I free_zone.py <pad.gds[.gz]> <top cell> <gut_report.json | -> <base y offset> <out prefix>
writes <out prefix>.md (tables), <out prefix>.json (numbers) and <out prefix>.png (drawing). Pad coordinates (um):
origin at the chip-side corner of the pad, y = 0 chip edge (bond pad), y = 350 core edge.

Free zone rules (stated, not DRC):
  device (COMP / Poly2): 2.0 um from every existing COMP, Poly2, Nwell, Nplus/Pplus, SAB, ISOSUB, ESD_MK, Latchup_MK,
                         DIODE_MK, RES_MK, V5_XTOR shape (the margin of scripts/pad_gut); Dualgate is not an obstacle
  Metal1, Metal2:        0.3 um from existing Metal1 resp. Metal2 (rules M1.2a 0.23, M2.2a 0.28)
  cell edges:            devices 2 um from the side and core edges, Metal1/Metal2 0.5 um from the side edges (the
                         neighbouring cells are not in the layout; added for the wide pads, no change for 75 um pads)
Area under the bond pad (y < 66) is excluded. Rectangles: greedy largest-empty-rectangle on a 0.25 um raster (a cell counts as free only if it is free entirely),
reported down to 25 um2 and 2 um minimum side.
"""
import gzip
import json
import os
import shutil
import sys
import tempfile

import klayout.db as kdb
import numpy as np

LY = dict(comp=(22, 0), poly=(30, 0), nwell=(21, 0), pplus=(31, 0), nplus=(32, 0), sab=(49, 0), isosub=(23, 5),
          esd_mk=(24, 5), lu_mk=(137, 5), dio_mk=(115, 5), res_mk=(110, 5), v5=(112, 1), m1=(34, 0), v1=(35, 0),
          m2=(36, 0), v2=(38, 0), m3=(42, 0), m3t=(42, 10), m2t=(36, 10), bnd=(0, 0))
DEV_OBST = ["comp", "poly", "nwell", "pplus", "nplus", "sab", "isosub", "esd_mk", "lu_mk", "dio_mk", "res_mk", "v5"]
G = 0.25  # raster, um
RAIL_NETS = ["DVDD", "DVSS", "VDD", "VSS"]


def load(gds, top):
    tmp = None
    if gds.endswith(".gz"):
        tmp = tempfile.mkdtemp()
        g = os.path.join(tmp, "pad.gds")
        with gzip.open(gds, "rb") as fi, open(g, "wb") as fo:
            shutil.copyfileobj(fi, fo)
        gds = g
    ly = kdb.Layout(); ly.read(gds)
    if tmp:
        shutil.rmtree(tmp)
    c = ly.cell(top)
    bs = base_stubs(ly, c)
    c.flatten(True)
    return ly, c, bs


def base_stubs(ly, top):
    """Stub nets as the gut report records them: the base cell's own Metal1/Metal2 shapes (not its sub-cells') of
    each net that carries a Metal2 label of the base cell, with Metal1/Via1/Metal2 connectivity through the whole
    hierarchy; bbox in pad coordinates."""
    inst = [i for i in top.each_inst() if i.cell.name.endswith("_base")][0]
    t = inst.dcplx_trans
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, top, []))
    m1, v1, m2 = (l2n.make_polygon_layer(ly.layer(*LY[k]), k) for k in ("m1", "v1", "m2"))
    tx = l2n.make_text_layer(ly.layer(*LY["m2t"]), "m2t")
    for r in (m1, v1, m2):
        l2n.connect(r)
    l2n.connect(m1, v1); l2n.connect(v1, m2); l2n.connect(m2, tx)
    l2n.extract_netlist()
    out = {}
    circ = l2n.netlist().circuit_by_name(inst.cell.name)
    for n in circ.each_net():
        nm = n.expanded_name()
        if not nm or nm.startswith("$"):
            continue
        bb = kdb.Box()
        for r in (m1, m2):
            bb += l2n.shapes_of_net(n, r, False).bbox()
        if bb.empty():
            continue
        db = kdb.DBox(bb.left * ly.dbu, bb.bottom * ly.dbu, bb.right * ly.dbu, bb.top * ly.dbu).transformed(t)
        out[nm] = [round(v, 3) for v in (db.left, db.bottom, db.right, db.top)]
    return out


def reg(ly, c, k):
    return kdb.Region(c.begin_shapes_rec(ly.layer(*LY[k]))).merged()


def raster_free(free, box, dbu):
    nx, ny = int(round(box.width() * dbu / G)), int(round(box.height() * dbu / G))
    pix = int(round(G / dbu))
    a = free.rasterize(kdb.Point(box.left, box.bottom), kdb.Vector(pix, pix), nx, ny)
    arr = np.array([[v for v in row] for row in a])   # [iy][ix], area in dbu^2
    return arr >= pix * pix * 0.999


def largest_rect(m):
    """Largest all-True axis-aligned rectangle in boolean array m[iy][ix]. Returns (area, ix0, iy0, ix1, iy1) excl."""
    ny, nx = m.shape
    h = np.zeros(nx, dtype=int)
    best = (0, 0, 0, 0, 0)
    for iy in range(ny):
        h = np.where(m[iy], h + 1, 0)
        stack = []
        for ix in range(nx + 1):
            cur = h[ix] if ix < nx else 0
            start = ix
            while stack and stack[-1][1] >= cur:
                s, hh = stack.pop()
                area = hh * (ix - s)
                if area > best[0]:
                    best = (area, s, iy - hh + 1, ix, iy + 1)
                start = s
            stack.append((start, cur))
    return best


def rects(free, box, dbu, nmax=10, amin=25.0, smin=2.0):
    m = raster_free(free, box, dbu)
    out = []
    while len(out) < nmax:
        a, x0, y0, x1, y1 = largest_rect(m)
        if a * G * G < amin:
            break
        m[y0:y1, x0:x1] = False
        r = (box.left * dbu + x0 * G, box.bottom * dbu + y0 * G, box.left * dbu + x1 * G, box.bottom * dbu + y1 * G)
        if min(r[2] - r[0], r[3] - r[1]) >= smin:
            out.append(tuple(round(v, 2) for v in r))
    return out


def rails(ly, c):
    """Metal3 polygons per labelled net (connectivity Metal3 only, labels 42/10)."""
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, c, []))
    m3 = l2n.make_polygon_layer(ly.layer(*LY["m3"]), "m3")
    t3 = l2n.make_text_layer(ly.layer(*LY["m3t"]), "m3t")
    l2n.connect(m3); l2n.connect(m3, t3)
    l2n.extract_netlist()
    out = {}
    circ = l2n.netlist().circuit_by_name(c.name)
    for n in circ.each_net():
        nm = n.expanded_name()
        if nm in RAIL_NETS:
            r = l2n.shapes_of_net(n, m3, True)
            r = (r if isinstance(r, kdb.Region) else kdb.Region(r)).merged()
            out.setdefault(nm, kdb.Region()).insert(r)
    return out


def stubs(ly, c, m2):
    out = {}
    it = c.begin_shapes_rec(ly.layer(*LY["m2t"]))
    while not it.at_end():
        s = it.shape()
        if s.is_text():
            p = s.text.trans.disp
            pt = kdb.Point(p.x, p.y)
            for poly in m2.each():
                if poly.inside(pt) or kdb.Region(poly).interacting(kdb.Region(kdb.Box(pt, pt).enlarged(1, 1))).count():
                    b = poly.bbox()
                    out[s.text_string] = dict(bbox=[round(v * ly.dbu, 3) for v in (b.left, b.bottom, b.right, b.top)],
                                              label=[round(p.x * ly.dbu, 3), round(p.y * ly.dbu, 3)])
                    break
        it.next()
    return out


def intervals_y(region, x0, x1, dbu):
    r = (region & kdb.Region(kdb.Box(int(x0 / dbu), -10 ** 7, int(x1 / dbu), 10 ** 7))).merged()
    iv = sorted({(round(p.bbox().bottom * dbu, 2), round(p.bbox().top * dbu, 2)) for p in r.each()})
    return iv


def main(gds, top, report, yoff, prefix):
    yoff = float(yoff)
    ly, c, bstubs = load(gds, top)
    dbu = ly.dbu
    box = reg(ly, c, "bnd").bbox()
    R = {k: reg(ly, c, k) for k in LY if not k.endswith("t")}
    boxr = kdb.Region(box) - kdb.Region(kdb.Box(box.left, box.bottom, box.right, int(66.0 / dbu)))  # not under the bond pad
    # edges of the cell: the neighbours (PDK fillers with MOS caps on COMP/Poly2 from x 1.33 um of their edge, Metal1
    # overhanging 0.16 um) are not in this layout: devices keep 2 um from the side and core edges, Metal1/Metal2
    # 0.5 um from the side edges (the core-side pins must still reach y = 350)
    m = int(round(2.0 / dbu)); mm = int(round(0.5 / dbu))
    dev_box = kdb.Region(kdb.Box(box.left + m, box.bottom, box.right - m, box.top - m))
    met_box = kdb.Region(kdb.Box(box.left + mm, box.bottom, box.right - mm, box.top))
    dev_obst = kdb.Region()
    for k in DEV_OBST:
        dev_obst += R[k]
    free = {"device (COMP/Poly2)": (boxr & dev_box) - dev_obst.sized(int(2.0 / dbu)),
            "Metal1": (boxr & met_box) - R["m1"].sized(int(0.3 / dbu)),
            "Metal2": (boxr & met_box) - R["m2"].sized(int(0.3 / dbu))}
    res = {"cell": top, "gds": gds, "box_um": [box.left * dbu, box.bottom * dbu, box.right * dbu, box.top * dbu]}
    res["free_rects"] = {k: rects(v, box, dbu) for k, v in free.items()}
    rl = rails(ly, c)
    # rails over the free device zone: y intervals within the zone's x span, and where Metal2 is free under them
    zone = res["free_rects"]["device (COMP/Poly2)"][0]
    res["rails"] = {}
    for n, r in rl.items():
        ivs = intervals_y(r, zone[0], zone[2], dbu)
        taps = []
        for y0, y1 in ivs:
            if y0 < 140:      # only rails above the output transistors
                continue
            band = kdb.Region(kdb.Box(int(zone[0] / dbu), int(y0 / dbu), int(zone[2] / dbu), int(y1 / dbu)))
            fr = (band & free["Metal2"]).merged()
            xs = sorted((round(p.bbox().left * dbu, 2), round(p.bbox().right * dbu, 2)) for p in fr.each()
                        if p.bbox().height() * dbu >= 0.9 * (y1 - y0) and p.bbox().width() * dbu >= 1.0)
            taps.append(dict(y=[y0, y1], m2_free_x=xs))
        res["rails"][n] = taps
    st = stubs(ly, c, R["m2"])
    for k, v in bstubs.items():
        if k in st:
            st[k]["merged_m2_bbox"] = st[k]["bbox"]
            st[k]["bbox"] = v
    res["stubs"] = st
    # agreement with the gut report (base coordinates + offset); report "-" skips it (layouts whose stub labels are
    # no longer in the base cell, e.g. the variants of scripts/move_cdm.py)
    rep = json.load(open(report)) if report != "-" else {"open_stubs": []}
    agree = []
    for s in rep["open_stubs"]:
        b = s["bbox"]
        exp = [round(b[0] - 0.16, 3), round(b[1] + yoff, 3), round(b[2] - 0.16, 3), round(b[3] + yoff, 3)]
        got = st.get(s["label"], {}).get("bbox")
        lab_exp = [round(s["label_at_um"][0] - 0.16, 3), round(s["label_at_um"][1] + yoff, 3)]
        lab_got = st.get(s["label"], {}).get("label")
        agree.append(dict(label=s["label"], gut_report_pad=exp, gds=got, label_gut=lab_exp, label_gds=lab_got,
                          ok=got is not None and all(abs(a - b2) < 0.006 for a, b2 in zip(exp, got))
                          and all(abs(a - b2) < 0.006 for a, b2 in zip(lab_exp, lab_got))))
    res["stub_agreement"] = agree
    # core edge on Metal2: free x intervals at y 348.4..350
    edge = (kdb.Region(kdb.Box(box.left, int(348.4 / dbu), box.right, box.top)) & free["Metal2"]).merged()
    res["core_edge_m2_free_x"] = sorted((round(p.bbox().left * dbu, 2), round(p.bbox().right * dbu, 2))
                                        for p in edge.each())
    json.dump(res, open(prefix + ".json", "w"), indent=1)
    write_md(res, prefix + ".md")
    draw(res, R, rl, dbu, prefix + ".png")
    print(open(prefix + ".md").read())


def write_md(res, path):
    L = [f"# Free zone of `{res['cell']}` (pad coordinates, um)", "",
         f"Source: `{res['gds']}`; made by `macros/gf180_cm_io/scripts/free_zone.py`. Rules in the script head.", ""]
    for k, rs in res["free_rects"].items():
        L += [f"## {k}: largest free rectangles", "", "| # | x0 | y0 | x1 | y1 | w x h | area um2 |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
        for i, r in enumerate(rs):
            L.append(f"| {i} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[2] - r[0]:.2f} x {r[3] - r[1]:.2f} | "
                     f"{(r[2] - r[0]) * (r[3] - r[1]):.0f} |")
        L.append("")
    L += ["## Metal3 rails over the device zone, and where Metal2 is free under them (Via2 tap windows)", "",
          "| Net | y0 | y1 | free Metal2 under the rail, x intervals |", "| --- | --- | --- | --- |"]
    rows = []
    for n, taps in res["rails"].items():
        for t in taps:
            rows.append((t["y"][0], n, t))
    for y0, n, t in sorted(rows):
        L.append(f"| {n} | {t['y'][0]} | {t['y'][1]} | {', '.join(f'{a}-{b}' for a, b in t['m2_free_x']) or 'none'} |")
    L += ["", "## Core edge (y 348.4 - 350) on Metal2: free x intervals", "",
          ", ".join(f"{a}-{b}" for a, b in res["core_edge_m2_free_x"]), "",
          "## Open stubs (Metal2), GDS against gut report", "",
          "Stub extent = the base cell's own Metal1 + Metal2 shapes of the stub net (as the gut report records it); "
          "the Metal2 label sits at the top of the stub.", "",
          "| Stub | extent in the GDS (x0 y0 x1 y1) | label at | gut report + base offset | agree |",
          "| --- | --- | --- | --- | --- |"]
    for a in res["stub_agreement"]:
        s = res["stubs"].get(a["label"], {})
        L.append(f"| `{a['label']}` | {a['gds']} | {s.get('label')} | {a['gut_report_pad']}, label {a['label_gut']} | "
                 f"{'yes' if a['ok'] else 'NO'} |")
    n_ok = sum(a["ok"] for a in res["stub_agreement"])
    L += ["", f"Agreement: {n_ok} of {len(res['stub_agreement'])} stubs (extent and label position within 6 nm)."]
    extra = sorted(set(res["stubs"]) - {a["label"] for a in res["stub_agreement"]})
    if extra:
        L += ["", "Other Metal2 labels in the cell: " + ", ".join(f"`{e}` {res['stubs'][e]['bbox']}" for e in extra)]
    open(path, "w").write("\n".join(L) + "\n")


def draw(res, R, rl, dbu, path, y0=180.0, y1=352.0):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(10, 10.5))
    col = dict(DVDD="#d62728", DVSS="#1f77b4", VDD="#ff7f0e", VSS="#17becf")
    win = kdb.Region(kdb.Box(int(-1 / dbu), int(y0 / dbu), int(76 / dbu), int(y1 / dbu)))

    def fill(region, fc, a, z):
        for p in (region & win).each():
            for t in p.decompose_trapezoids():
                pts = [(q.x * dbu, q.y * dbu) for q in t.each_point()]
                ax.add_patch(plt.Polygon(pts, fc=fc, alpha=a, ec="none", zorder=z))
    for k, c, a in (("comp", "#2ca02c", 0.55), ("poly", "#bcbd22", 0.8), ("m1", "#555555", 0.22),
                    ("m2", "#9467bd", 0.35)):
        fill(R[k], c, a, 1)
    # Metal3 rails: a bar right of the cell, and their outline across the cell
    for n, r in rl.items():
        for p in (r & win).each():
            b = p.bbox()
            ax.add_patch(Rectangle((75.4, b.bottom * dbu), 3.2, b.height() * dbu, fc=col[n], ec="none", zorder=2))
            ax.plot([0, 75], [b.bottom * dbu] * 2, color=col[n], lw=0.3, alpha=0.5, zorder=2)
            ax.text(79.0, (b.bottom + b.top) * dbu / 2, f"{n} {b.bottom * dbu:.0f}-{b.top * dbu:.0f}", fontsize=7,
                    va="center", color=col[n])
    styles = {"device (COMP/Poly2)": ("#008000", "//", "-"), "Metal1": ("#333333", None, ":"),
              "Metal2": ("#6a3d9a", None, "--")}
    for k, rs in res["free_rects"].items():
        cc, h, ls = styles[k]
        for i, r in enumerate(rs):
            if r[3] <= y0:
                continue
            ax.add_patch(Rectangle((r[0], r[1]), r[2] - r[0], r[3] - r[1], fill=False, ec=cc, lw=1.5,
                                   hatch=h, ls=ls, zorder=4))
            if k.startswith("device"):
                ax.text(r[0] + 0.6, r[3] - 2.2, f"D{i}", color=cc, fontsize=8, zorder=5, weight="bold")
    for a in res["stub_agreement"]:
        b = a["gds"]
        if not b:
            continue
        ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fc="#e377c2", ec="k", lw=0.5, zorder=6))
        lx, ly_ = res["stubs"][a["label"]]["label"]
        ax.text(lx, ly_ + 0.8, a["label"], fontsize=7, rotation=90, ha="center", va="bottom", zorder=7)
    for x in res.get("core_pins_x", []):
        ax.add_patch(Rectangle((x, 348.4), 0.38, 1.6, fc="k", zorder=7))
    bx = res["box_um"]
    ax.add_patch(Rectangle((bx[0], bx[1]), bx[2] - bx[0], bx[3] - bx[1], fill=False, ec="k", lw=1.2, zorder=8))
    ax.axhline(350, color="k", lw=2.5)
    ax.text(37.5, 350.6, "core edge, y = 350: core-side pins on Metal2 end here", ha="center", fontsize=8)
    leg = [Rectangle((0, 0), 1, 1, fill=False, ec="#008000", hatch="//", label="free for devices (COMP/Poly2), D0.."),
           Rectangle((0, 0), 1, 1, fill=False, ec="#333333", ls=":", label="free Metal1 rectangles"),
           Rectangle((0, 0), 1, 1, fill=False, ec="#6a3d9a", ls="--", label="free Metal2 rectangles"),
           Rectangle((0, 0), 1, 1, fc="#2ca02c", alpha=0.55, label="COMP (existing)"),
           Rectangle((0, 0), 1, 1, fc="#bcbd22", alpha=0.8, label="Poly2 (existing)"),
           Rectangle((0, 0), 1, 1, fc="#555555", alpha=0.22, label="Metal1 (existing)"),
           Rectangle((0, 0), 1, 1, fc="#9467bd", alpha=0.35, label="Metal2 (existing)"),
           Rectangle((0, 0), 1, 1, fc="#e377c2", ec="k", label="open stubs (Metal1/Metal2 of the base cell)")] + \
          [Rectangle((0, 0), 1, 1, fc=col[n], label=f"{n} rail, Metal3 (bar at right)") for n in RAIL_NETS]
    ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.05), ncol=3, fontsize=7.5)
    ax.set_xlim(-1, 92); ax.set_ylim(y0, y1 + 3); ax.set_aspect("equal")
    ax.set_xlabel("x (um, pad coordinates)"); ax.set_ylabel("y (um, pad coordinates; bond pad at y 2-62)")
    ax.set_title(f"{res['cell']}: free zone above the output transistors, rails, stubs", fontsize=10)
    ax.grid(True, lw=0.2, zorder=0)
    fig.savefig(path, dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    main(*sys.argv[1:6])
