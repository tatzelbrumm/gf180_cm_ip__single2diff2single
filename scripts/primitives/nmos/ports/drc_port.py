# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Python port of the gf180mcuD KLayout DRC rules for the layers of the matched-array primitives.

NOT the PDK deck. The PDK deck (libs.tech/klayout/tech/drc/gf180mcu.drc) is Ruby and needs the KLayout
application, which this container does not have (only the Python module klayout.db). This file repeats,
with the same operations and values, the rules of the deck's rule_decks/{comp,poly2,contact,dualgate,
nplus,pplus,metal,via}.rb that can fire on cells made of 6 V MOS devices, substrate / well taps,
Metal1, Via1 and Metal2 (outside DNWELL, no MVSD/MVPSD, OTP, SRAM, fuse, resistor or ESD layers).
Each check names its deck rule. Rules not repeated here: antenna, density, die coverage, and
everything for layers the primitives do not draw. Where the port is simpler than the deck it is
stricter (more errors, never fewer), stated at the check.

    python3 drc_port.py <file.gds> [<top cell>] [--report out.txt]

Exit code 0 always; read the report (the summary line counts violations per rule).
"""
import sys

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

UM = 1000  # dbu per um (dbu = 1 nm)


def run(gds, top=None):
    ly = kdb.Layout()
    ly.read(gds)
    cell = ly.cell(top) if top else ly.top_cells()[0]

    def lay(l, d):
        li = ly.find_layer(l, d)
        if li is None:
            return kdb.Region()
        r = kdb.Region(cell.begin_shapes_rec(li))
        r.merged_semantics = True
        return r

    comp, nwell, dnwell, dualgate = lay(22, 0), lay(21, 0), lay(12, 0), lay(55, 0)
    poly, nplus, pplus = lay(30, 0), lay(32, 0), lay(31, 0)
    contact, m1, via1, m2 = lay(33, 0), lay(34, 0), lay(35, 0), lay(36, 0)
    v5_xtor = lay(112, 1)

    res = {}

    def out(rule, x):
        if isinstance(x, kdb.EdgePairs):
            n = x.count()
            boxes = [ep.bbox() for ep in x.each()][:5]
        elif isinstance(x, kdb.Edges):
            n = x.count()
            boxes = [e.bbox() for e in x.each()][:5]
        else:
            n = x.count()
            boxes = [p.bbox() for p in x.each()][:5]
        res[rule] = (n, boxes)

    E = kdb.Region.Euclidian
    P = kdb.Region.Projection

    # derived layers (deck: drc/rule_decks/generic_layers? and lvs general_derivations)
    tgate = poly & comp
    ngate = nplus & tgate
    pgate = pplus & tgate
    ncomp = comp & nplus
    pcomp = comp & pplus
    comp_mv = comp.overlapping(dualgate)
    poly_mv = poly.overlapping(dualgate)
    ngate_6v = (ngate & dualgate) - v5_xtor - nwell
    pgate_6v = (pgate & dualgate & nwell) - v5_xtor

    # ---------------- COMP (comp.rb) ----------------
    out("DF.1a_MV width 0.3", comp_mv.width_check(int(0.3 * UM)))
    out("DF.3a_MV space 0.36", comp_mv.space_check(int(0.36 * UM)))
    df6_comp = comp.interacting(tgate)
    out("DF.6_MV COMP beyond gate 0.4", (comp_mv & df6_comp).enclosing_check(poly, int(0.4 * UM)))
    out("DF.9 COMP area 0.2025", comp.with_area(None, int(0.2025 * UM * UM), False))
    out("DF.12 COMP without implant", (comp - nplus) - pplus)
    # DF.14_MV: substrate tap within 15 um of NCOMP outside n-well (stricter: plain distance to any tap)
    ptap = (pcomp - nwell) - dnwell
    ncomp_out = (ncomp - nwell) - dnwell
    far = ncomp_out - ptap.sized(int(15 * UM))
    out("DF.14_MV substrate tap farther than 15 um", far)
    ntap = ncomp & nwell
    pcomp_in = pcomp & nwell
    out("DF.13_MV n-well tap farther than 15 um", pcomp_in - ntap.sized(int(15 * UM)))

    # ---------------- Poly2 (poly2.rb) ----------------
    out("PL.1_MV width 0.2", poly_mv.width_check(int(0.2 * UM)))
    gl_n = ngate_6v.edges().inside_part(comp)
    gl_p = pgate_6v.edges().inside_part(comp)
    out("PL.2_MV nfet_06v0 L >= 0.7", gl_n.width_check(int(0.7 * UM)))
    out("PL.2_MV pfet_06v0 L >= 0.55", gl_p.width_check(int(0.55 * UM)))
    out("PL.3a space 0.24", (tgate | (poly - comp)).space_check(int(0.24 * UM)))
    out("PL.4_MV end cap 0.22", comp.enclosed_check(poly_mv, int(0.22 * UM)))
    out("PL.5a/5b_MV field poly to COMP 0.3", poly_mv.separation_check(comp, int(0.3 * UM)))

    # ---------------- Contact (contact.rb) ----------------
    bad_size = kdb.Region()
    for p in contact.each():
        b = p.bbox()
        if not (p.is_box() and b.width() == 220 and b.height() == 220):
            bad_size.insert(p)
    out("CO.1 size 0.22", bad_size)
    out("CO.2a space 0.25", contact.space_check(int(0.25 * UM)))
    el = (0.22 * 3) + (3 * 0.28)
    poss = contact.sized(160, 160, 2).merged().sized(-160, -160, 2)
    allx = poss.with_bbox_min(int(el * UM), None, False)
    allx = kdb.Region([p for p in allx.each()
                       if kdb.Region(p).interacting(contact).count() >= 0 and
                       contact.interacting(kdb.Region(p)).count() >= 16])
    exc = allx.width_check(int(el * UM), False, P, None, int(el * UM), None).polygons()
    loc = allx.not_interacting(exc)
    out("CO.2b space 0.28 in 4x4 arrays", contact.interacting(loc).space_check(int(0.28 * UM)))
    co_poly = contact & poly
    co_comp = contact & comp
    out("CO.3 poly enclosure 0.07", poly.enclosing_check(contact.interacting(poly - comp), int(0.07 * UM)))
    out("CO.4 COMP enclosure 0.07", comp.enclosing_check(contact.interacting(comp), int(0.07 * UM)))
    out("CO.6 Metal1 enclosure >= 0.005", (contact - m1) | contact.enclosed_check(m1, 5).polygons(1))
    # CO.6a/b (stricter): every side of every contact enclosed by Metal1 >= 0.06
    out("CO.6a/b Metal1 enclosure 0.06 (all sides, stricter)", m1.enclosing_check(contact, int(0.06 * UM), False, P))
    out("CO.7 COMP contact to poly 0.15", contact.inside(comp).separation_check(poly, int(0.15 * UM)))
    out("CO.8 poly contact to COMP 0.17", contact.inside(poly).separation_check(comp, int(0.17 * UM)))
    out("CO.10 contact on gate", contact & tgate)
    out("CO.11 contact on field", (contact - comp) - poly)

    # ---------------- Dualgate (dualgate.rb) ----------------
    out("DV.2 space 0.44", dualgate.space_check(int(0.44 * UM)))
    out("DV.5 width 0.7", dualgate.width_check(int(0.7 * UM)))
    comp_nontap = comp.interacting(tgate)
    out("DV.6 enclose COMP 0.24 (except taps)", dualgate.enclosing_check(comp_nontap, int(0.24 * UM)))
    out("DV.7 COMP partly in Dualgate", comp_nontap.overlapping(dualgate) - dualgate)
    out("DV.8 enclose poly 0.4", dualgate.enclosing_check(poly_mv, int(0.4 * UM)))

    # ---------------- Nplus / Pplus (nplus.rb, pplus.rb) ----------------
    for nm, imp, other_comp, gate, own_comp in (("NP", nplus, pcomp, ngate, ncomp), ("PP", pplus, ncomp, pgate, pcomp)):
        out(f"{nm}.1 width 0.4", imp.width_check(int(0.4 * UM)))
        out(f"{nm}.2 space 0.4", imp.space_check(int(0.4 * UM)))
        # NP.3ci/PP.3ci: 0.16 for opposite COMP closer than 0.43 to n-well; 0.08 else (stricter: 0.16 always)
        out(f"{nm}.3 space to opposite COMP 0.16 (stricter)", imp.separation_check(other_comp, int(0.16 * UM)))
        a = gate.enclosed_check(imp, int(0.23 * UM)).polygons(1)
        out(f"{nm}.5a gate overlap 0.23", a | (gate.not_outside(imp) - imp))
        out(f"{nm}.5b COMP extension 0.16", own_comp.edges().enclosed_check(imp.edges(), int(0.16 * UM), False, P))
        out(f"{nm}.8a area 0.35", imp.with_area(None, int(0.35 * UM * UM), False))
    out("NP/PP overlap", nplus & pplus)

    # ---------------- Metal (metal.rb) ----------------
    for nm, m, w, s in (("M1", m1, 0.23, 0.23), ("M2", m2, 0.28, 0.28)):
        out(f"{nm}.1 width {w}", m.width_check(int(w * UM)))
        out(f"{nm}.2a space {s}", m.space_check(int(s * UM)))
        wide = m.sized(-5000, 0, 2).sized(0, -5000, 2).sized(5000, 0, 2).sized(0, 5000, 2) & m
        out(f"{nm}.2b space to wide metal 0.3", m.separation_check(wide, int(0.3 * UM), True))
        out(f"{nm}.3 area 0.1444", m.with_area(None, int(0.1444 * UM * UM), False))

    # ---------------- Via1 (via.rb) ----------------
    bad_v = kdb.Region()
    for p in via1.each():
        b = p.bbox()
        if not (p.is_box() and b.width() == 260 and b.height() == 260):
            bad_v.insert(p)
    out("V1.1 size 0.26", bad_v)
    out("V1.2a space 0.26", via1.space_check(int(0.26 * UM)))
    el = (0.26 * 3) + (3 * 0.36)
    possv = via1.sized(200, 200, 2).merged().sized(-200, -200, 2)
    allv = kdb.Region([p for p in possv.with_bbox_min(int(el * UM), None, False).each()
                       if via1.interacting(kdb.Region(p)).count() >= 16])
    excv = allv.width_check(int(el * UM), False, P, None, int(el * UM), None).polygons()
    out("V1.2b space 0.36 in 4x4 arrays", via1.interacting(allv.not_interacting(excv)).space_check(int(0.36 * UM)))
    out("V1.3a/b Metal1 overlap >= 0.01", (via1 - m1) | via1.enclosed_check(m1, 10).polygons(1))
    out("V1.3c/d Metal1 enclosure 0.06 (all sides, stricter)", m1.enclosing_check(via1, int(0.06 * UM), False, P))
    out("V1.4a Metal2 overlap >= 0.01", (via1 - m2) | via1.enclosed_check(m2, 10).polygons(1))
    out("V1.4b/c Metal2 enclosure 0.06 (all sides, stricter)", m2.enclosing_check(via1, int(0.06 * UM), False, P))

    # ---------------- grid ----------------
    off = 0
    for li in ly.layer_indexes():
        for sh in cell.begin_shapes_rec(li).each() if False else []:
            pass
    rgn_all = kdb.Region()
    for r in (comp, poly, nplus, pplus, contact, m1, via1, m2, dualgate, nwell):
        rgn_all += r
    offg = kdb.Region([p for p in rgn_all.each() if any((pt.x % 5) or (pt.y % 5) for pt in p.each_point_hull())])
    out("GRID 5 nm", offg)
    return cell.name, res


def report(name, res, fh):
    total = sum(n for n, _ in res.values())
    fh.write(f"DRC port (gf180mcuD rules, see drc_port.py) of cell {name}: {total} violations\n")
    for rule, (n, boxes) in res.items():
        flag = "FAIL" if n else "ok"
        fh.write(f"  {flag:4s} {n:5d}  {rule}" + (f"   first: {[str(b) for b in boxes]}" if n else "") + "\n")
    return total


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rep = None
    if "--report" in sys.argv:
        rep = sys.argv[sys.argv.index("--report") + 1]
        args = [a for a in args if a != rep]
    name, res = run(args[0], args[1] if len(args) > 1 else None)
    report(name, res, sys.stdout)
    if rep:
        with open(rep, "w") as fh:
            report(name, res, fh)
