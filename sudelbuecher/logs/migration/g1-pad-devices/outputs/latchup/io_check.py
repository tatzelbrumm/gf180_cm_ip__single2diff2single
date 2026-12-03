#!/usr/bin/env python3
"""I/O latch-up rules IO.1-IO.4 of the GF180MCU design manual, section 14.3.2 (tables 56_IO_Latch-up1/2), on a flat
pad cell. Not coded in the KLayout deck; this is a geometric reading, not a sign-off check.

Pad diffusion: COMP (minus Poly2) connected to the bond pad (Metal5 under the Pad opening 37/0) through
Contact-Metal1-...-Metal5, found with LayoutToNetlist; plus, separately, COMP under Latchup_MK (137/5).
  IO.1 (a1) NCOMP in Psub to pad: enclosed by a closed Psub tap ring (P+ COMP outside Nwell), no PCOMP-in-Nwell inside
       (a2) enclosed by a closed Nwell guard ring (N+ COMP in Nwell); space ring - NCOMP <= 15 um
       (b)  within 15 um of that NCOMP: PCOMP in Nwell max distance to an Nwell tap <= 2 um
  IO.2 Nwell guard ring width >= 2 um
  IO.3 (a1) PCOMP in Nwell to pad: enclosed by a closed Nwell tap ring
       (a2) enclosed by a closed PCOMP (Psub) guard ring outside Nwell; space <= 15 um
       (b)  within 10 um of that PCOMP: NCOMP outside Nwell max distance to a Psub tap <= 5 um
  IO.4 PCOMP guard ring width >= 2 um
Space of a ring = largest gap between the bounding box of the enclosed pad diffusion and the ring's inner edge, per
side (DRC 'space' edge to edge); width = smallest ring width found by width checks.

    python3 io_check.py <cell.gds> [...]
"""
import math
import sys

import numpy as np
import klayout.db as kdb

L = dict(comp=(22, 0), nwell=(21, 0), dnwell=(12, 0), poly=(30, 0), pplus=(31, 0), nplus=(32, 0), cont=(33, 0),
         m1=(34, 0), v1=(35, 0), m2=(36, 0), v2=(38, 0), m3=(42, 0), v3=(40, 0), m4=(46, 0), v4=(41, 0), m5=(81, 0),
         pad=(37, 0), lumk=(137, 5))
UM = 1000  # dbu 0.001


def reg(ly, top, ln):
    li = ly.find_layer(*ln)
    return kdb.Region(top.begin_shapes_rec(li)).merged() if li is not None else kdb.Region()


def pts_of(r, step=0.25):
    out = []
    for p in r.each():
        for e in p.each_edge():
            n = max(1, int(math.ceil(e.length() / UM / step)))
            for k in range(n):
                out.append((e.p1.x + (e.p2.x - e.p1.x) * k / n, e.p1.y + (e.p2.y - e.p1.y) * k / n))
    return np.array(out, float).reshape(-1, 2)


def edges_of(r):
    return np.array([(e.p1.x, e.p1.y, e.p2.x, e.p2.y) for p in r.each() for e in p.each_edge()], float).reshape(-1, 4)


def max_dist(src, taps):
    """largest distance (um) from boundary points of src to the nearest tap edge, 0 for points on/in a tap"""
    if src.is_empty():
        return None
    if taps.is_empty():
        return math.inf
    P, E = pts_of(src), edges_of(taps)
    worst = 0.0
    for i in range(0, len(P), 2000):
        p = P[i:i + 2000]
        x1, y1, x2, y2 = (E[:, k][None, :] for k in range(4))
        dx, dy = x2 - x1, y2 - y1
        L2 = np.where(dx * dx + dy * dy == 0, 1, dx * dx + dy * dy)
        t = np.clip(((p[:, :1] - x1) * dx + (p[:, 1:] - y1) * dy) / L2, 0, 1)
        d = np.hypot(p[:, :1] - (x1 + t * dx), p[:, 1:] - (y1 + t * dy)).min(axis=1)
        inside = np.array([taps.interacting(kdb.Region(kdb.Box(int(a) - 1, int(b) - 1, int(a) + 1, int(b) + 1))).count() > 0
                           for a, b in p[d > 1]])
        dd = d[d > 1]
        if len(dd):
            dd = np.where(inside, 0, dd)
            worst = max(worst, dd.max())
    return worst / UM


def rings(tap):
    """(ring polygon region, hole region) for every merged tap polygon with holes"""
    out = []
    for p in tap.each():
        for h in range(p.holes()):
            hole = kdb.Polygon(list(p.each_point_hole(h)))
            out.append((kdb.Region(p), kdb.Region(hole)))
    return out


def ring_width(ring):
    for w in (4.0, 3.0, 2.5, 2.0, 1.5, 1.0, 0.5):
        if ring.width_check(int(w * UM)).is_empty():
            return w  # every part at least w wide
    return 0.0


def enclosing(target, tap_rings):
    """innermost ring whose hole contains all of target; None if none"""
    best = None
    for ring, hole in tap_rings:
        if (target - hole).is_empty():
            if best is None or hole.area() < best[1].area():
                best = (ring, hole)
    return best


def ring_report(tgt, tap_rings, forbid, lim15=False):
    """every piece of tgt in its innermost enclosing ring; group pieces per ring; gaps per group, ring widths"""
    groups, missing = {}, 0
    for p in tgt.each():
        pr = kdb.Region(p)
        e = enclosing(pr, tap_rings)
        if e is None:
            missing += 1
            continue
        key = (str(e[0].bbox()), str(e[1].bbox()))
        groups.setdefault(key, [e, kdb.Region()])[1].insert(p)
    if not groups:
        return f"none of {tgt.count()} pieces enclosed"
    worst_gap, min_w, bad = 0.0, 9.9, 0.0
    for (e, grp) in groups.values():
        worst_gap = max(worst_gap, max(gaps(grp, e[1])))
        min_w = min(min_w, ring_width(e[0]))
        if forbid is not None:
            bad += (forbid & e[1]).area() / UM**2
    s = f"{tgt.count() - missing}/{tgt.count()} pieces enclosed, {len(groups)} ring(s)/hole(s), max gap {worst_gap:.2f} um"
    if lim15:
        s += f" (<= 15: {worst_gap <= 15})"
    s += f", ring width >= {min_w} um" + (f" (>= 2: {min_w >= 2})" if lim15 else "")
    if forbid is not None:
        s += f", PCOMP-in-Nwell inside {bad:.1f} um2"
    return s


def gaps(target, hole):
    b, h = target.bbox(), hole.bbox()
    return [(b.left - h.left) / UM, (h.right - b.right) / UM, (b.bottom - h.bottom) / UM, (h.top - b.top) / UM]


def check(gds):
    ly = kdb.Layout()
    ly.read(gds)
    top = ly.top_cell()
    R = {k: reg(ly, top, v) for k, v in L.items()}
    nw, dnw = R["nwell"], R["dnwell"]
    diff = R["comp"] - R["poly"]
    ndiff, pdiff = diff & R["nplus"], diff & R["pplus"]
    # connectivity from the bond pad
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, top, []))
    # LayoutToNetlist from flat regions: use a DeepShapeStore-free path (flat regions are accepted via register)
    names = ["ndiff", "pdiff", "poly", "cont", "m1", "v1", "m2", "v2", "m3", "v3", "m4", "v4", "m5"]
    regs = dict(ndiff=ndiff, pdiff=pdiff, poly=R["poly"], cont=R["cont"], m1=R["m1"], v1=R["v1"], m2=R["m2"],
                v2=R["v2"], m3=R["m3"], v3=R["v3"], m4=R["m4"], v4=R["v4"], m5=R["m5"])
    for n in names:
        l2n.register(regs[n], n)
        l2n.connect(regs[n])
    for a, b in (("ndiff", "cont"), ("pdiff", "cont"), ("poly", "cont"), ("cont", "m1"), ("m1", "v1"), ("v1", "m2"),
                 ("m2", "v2"), ("v2", "m3"), ("m3", "v3"), ("v3", "m4"), ("m4", "v4"), ("v4", "m5")):
        l2n.connect(regs[a], regs[b])
    l2n.extract_netlist()
    pc = R["pad"].bbox().center()
    net = l2n.probe_net(regs["m5"], kdb.DPoint(pc.x * ly.dbu, pc.y * ly.dbu))
    padn = kdb.Region()
    padp = kdb.Region()
    if net is not None:
        padn = l2n.shapes_of_net(net, regs["ndiff"], True).merged()
        padp = l2n.shapes_of_net(net, regs["pdiff"], True).merged()
    lumk = R["lumk"]
    psub_tap = pdiff - nw - dnw
    nw_tap = ndiff & nw
    nc_pad = padn - nw - dnw            # NCOMP in Psub to pad
    pc_pad = padp & nw                  # PCOMP in Nwell to pad
    nc_mk = (ndiff - nw - dnw) & lumk   # Latchup_MK-marked, for comparison
    pc_mk = (pdiff & nw) & lumk
    pring, nring = rings(psub_tap), rings(nw_tap)
    pcomp_nw = pdiff & nw
    ncomp_out = ndiff - nw - dnw
    res = dict(cell=top.name, pad_net=net is not None, nc_area=nc_pad.area() / UM**2, pc_area=pc_pad.area() / UM**2,
               nc_mk_area=nc_mk.area() / UM**2, pc_mk_area=pc_mk.area() / UM**2,
               nc_pad_unmarked=(nc_pad - lumk).area() / UM**2, pc_pad_unmarked=(pc_pad - lumk).area() / UM**2)
    # IO.1
    for tag, tgt, tapr, guardr, near, nearsrc, neartap, lim in (
            ("IO.1", nc_pad, pring, nring, 15.0, pcomp_nw, nw_tap, 2.0),
            ("IO.3", pc_pad, nring, pring, 10.0, ncomp_out, psub_tap, 5.0)):
        if tgt.is_empty():
            res[tag] = "no such pad diffusion"
            continue
        a1s = ring_report(tgt, tapr, pcomp_nw if tag == "IO.1" else None)
        a2s = ring_report(tgt, guardr, None, lim15=True)
        zone = tgt.sized(int(near * UM))
        src = nearsrc & zone
        md = max_dist(src, neartap)
        res[tag] = dict(a1=a1s, a2=a2s, b=("none in zone" if md is None else f"{md:.2f} um (<= {lim}: {md <= lim})"),
                        pieces=tgt.count(), bbox=str(tgt.bbox()))
    return res


def main():
    for g in sys.argv[1:]:
        r = check(g)
        print(f"## {r.pop('cell')}")
        for k, v in r.items():
            if isinstance(v, dict):
                print(f"- {k}:")
                for kk, vv in v.items():
                    print(f"  - {kk}: {vv}")
            else:
                print(f"- {k}: {v}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
