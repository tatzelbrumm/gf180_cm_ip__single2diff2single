# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""More than one via per connection (owner's review, 9 Dec 2026: "more than just 1 via per connection where possible";
gate-line-mos-primitives skill, rule R2: two to four vias per terminal).

A post-pass on a flat cell: every Via1 that is alone (no other Via1 of its Metal1 / Metal2 pair of islands within one
via pitch) is grown into a via row of 4, 3 or 2 cuts (along x or y, at any offset that keeps the original cut) or a 2 x
2 block. The Metal1 and Metal2 pads grow to enclose the new cuts by 0.06 um. A candidate is taken only if:
- the grown pads stay `keep_in` inside the outline,
- the grown Metal1 keeps `m1_sp` from every other Metal1 polygon and the grown Metal2 `m2_sp` from every other Metal2
  polygon (other polygon = not the one the via sits on; measured with square sizing, i.e. conservatively, also at
  corners),
- every new cut keeps `v_sp` from every Via1 other than the cuts of its own group,
- the grown polygons get no new width or notch violation.
Among the legal candidates the one with the most cuts wins, then the one that adds the least metal. Connectivity does
not change: a new cut joins the same two polygons as the original one, and a grown pad touches no other polygon.

All values in um; gf180mcuD: Via1 0.26, space 0.26, Metal1 / Metal2 enclosure 0.06 (V1.1, V1.2a, V1.3 / V1.4),
Metal1 space 0.23 (M1.2a), Metal2 space 0.28 (M2.2a). Only the added metal is checked against the other polygons
(none of these cells has metal wider than 10 um, where the wide-metal spaces of 0.30 um would apply).
"""
import klayout.db as kdb


def add_vias(ly, top, outline, max_n=4, keep_in=0.30, v=0.26, v_sp=0.26, enc=0.06, m1_sp=0.23, m2_sp=0.28,
             m1_w=0.23, m2_w=0.28, layers=((34, 0), (35, 0), (36, 0)), stats=None):
    """Grow single vias into via groups in the flat cell `top`. `outline`: kdb.DBox. Returns a dict of counts."""
    dbu = ly.dbu
    um = lambda x: int(round(x / dbu))
    L1, LV, L2 = (ly.layer(*l) for l in layers)
    V, P, E = um(v), um(v + v_sp), um(enc)
    SP1, SP2, VSP = um(m1_sp), um(m2_sp), um(v_sp)
    lim = outline.to_itype(dbu).enlarged(-um(keep_in), -um(keep_in))
    m1 = kdb.Region(top.shapes(L1)).merged()
    m2 = kdb.Region(top.shapes(L2)).merged()
    vias = [s.bbox() for s in top.shapes(LV).each() if not s.is_text()]
    vreg = kdb.Region()
    for b in vias:
        vreg.insert(b)
    st = dict(single=0, grown=0, cuts_added=0, left_single=0)

    def square(r, d):
        return r.sized(d, d, 5)

    def bad_wn(reg, w):
        return reg.width_check(w).count() + reg.notch_check(w).count()

    # vias that already have a neighbour cut of the same pair of polygons within one pitch are not alone
    order = sorted(vias, key=lambda b: (b.center().x, b.center().y))
    for vb in order:
        c = vb.center()
        if vb.width() != V or vb.height() != V:
            continue
        here = kdb.Region(vb)
        near = vreg.interacting(kdb.Region(vb.enlarged(P, P))) - here
        if not near.is_empty():
            # another cut close by: alone only if it sits on different polygons
            p1 = m1.interacting(here)
            p2 = m2.interacting(here)
            if not (near.interacting(p1).interacting(p2)).is_empty():
                continue
        st["single"] += 1
        p1 = m1.interacting(here)
        p2 = m2.interacting(here)
        win = kdb.Box(c.x - 4 * P, c.y - 4 * P, c.x + 4 * P, c.y + 4 * P)
        # obstacles: the polygons other than the via's own (computed on the full polygons, then clipped)
        o1 = (m1 - p1) & kdb.Region(win)
        o2 = (m2 - p2) & kdb.Region(win)
        ov = (vreg & kdb.Region(win)) - here
        w1_0, w2_0 = bad_wn(p1, um(m1_w)), bad_wn(p2, um(m2_w))
        cands = []
        for n in range(max_n, 1, -1):
            for ax in ("x", "y"):
                for k in range(n):
                    pos = [((j - k) * P, 0) if ax == "x" else (0, (j - k) * P) for j in range(n)]
                    cands.append(pos)
        for dx in (0, -1):
            for dy in (0, -1):
                cands.append([((i + dx) * P, (j + dy) * P) for i in range(2) for j in range(2)])
        best = None
        for pos in cands:
            cuts = [kdb.Box(c.x + px - V // 2, c.y + py - V // 2, c.x + px + V // 2, c.y + py + V // 2)
                    for (px, py) in pos]
            bb = kdb.Box()
            for b in cuts:
                bb += b
            pad = bb.enlarged(E, E)
            if not (lim.contains(pad.p1) and lim.contains(pad.p2)):
                continue
            pr = kdb.Region(pad)
            a1, a2 = pr - p1, pr - p2                     # only the added metal can come too close to others
            if not a1.is_empty() and not (square(a1, SP1 - 1) & o1).is_empty():
                continue
            if not a2.is_empty() and not (square(a2, SP2 - 1) & o2).is_empty():
                continue
            new = kdb.Region()
            for b in cuts:
                if b != vb:
                    new.insert(b)
            if not (square(new, VSP - 1) & ov).is_empty():
                continue
            g1 = (p1 + pr).merged()
            g2 = (p2 + pr).merged()
            if bad_wn(g1, um(m1_w)) > w1_0 or bad_wn(g2, um(m2_w)) > w2_0:
                continue
            added = (pr - p1).area() + (pr - p2).area()
            key = (len(cuts), -added)
            if best is None or key > best[0]:
                best = (key, cuts, pad, new)
        if best is None:
            st["left_single"] += 1
            continue
        _, cuts, pad, new = best
        for b in cuts:
            if b != vb:
                top.shapes(LV).insert(b)
        top.shapes(L1).insert(pad)
        top.shapes(L2).insert(pad)
        pr = kdb.Region(pad)
        m1 = (m1 + pr).merged()
        m2 = (m2 + pr).merged()
        vreg = vreg + new
        st["grown"] += 1
        st["cuts_added"] += new.count()
    if stats is not None:
        stats.update(st)
    return st
