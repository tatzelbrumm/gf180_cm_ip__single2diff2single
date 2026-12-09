#!/usr/bin/env python3
"""check_slot16.py: checks of an assembled slot_16.gds against the art slot it was built from (session h-harness).

Usage:  python3 -I scripts/harness/check_slot16.py <slot_16.gds> <source slot_16.gds> [<blocks.json> [<slot16_wrapper.gds>]]

With a wrapper (pin-list variant): the pins are compared with those the wrapper asks for (pin_targets()), and the
source comparison leaves out the top-level pin layers (42/0, 42/10, 81/0, 81/10 of slot_16, which hold only pins).

Checks (common rules section 2, "Slot layout under the art"; task H item 1):

  top        one top cell, named slot_16, bounding box (0,0)-(1274.27,412.71) um
  pins       the labels of slot_16 (text, layer, position) equal those of the source; the pin shapes are unchanged
  art        papst_text and aloisius_art: one instance each, same transformation, cell contents identical (XOR 0,
             same texts) to the source
  source     the slot without the block instances equals the source on every layer (XOR 0)
  inside     every block shape lies inside the slot outline
  papst_m45  no block shape on Metal5 / Via4 inside the papst_text box; Metal4 / Via3 there only from role "shield"
  papst_m3   Metal3 of circuit blocks inside the papst_text box (allowed, "if possible none": reported, WARN)
  aloisius   no block shape on any layer inside the aloisius_art box
  upper      Metal4 / Metal5 of role "circuit" blocks outside the box (guideline: WARN)
  shield     Metal4 of slot_16 (flattened) inside the papst_text box: reported only

Absent art (owner, 2026-12-03: "ignore the art and its shield for now; I'll add them back in the end if there is
space"): a piece of art missing from BOTH the slot and the source is reported "SKIP ... absent, not checked", and so
are the checks tied to it (papst_m45, papst_m3 and shield to papst_text; aloisius to aloisius_art); "upper" then counts
Metal4 / Metal5 of circuit blocks anywhere. Art in only one of slot and source is still a FAIL. When the art is
present, every check is as before.
"""
import json
import sys

import klayout.db as db

SLOT_W, SLOT_H = 1274.27, 412.71
PAPST_BOX = (232.0, 187.7, 687.25, 225.05)
ALOIS_BOX = (70.0, 103.2, 207.3, 310.0)
ART = ("papst_text", "aloisius_art")
L = {"metal3": (42, 0), "via3": (40, 0), "metal4": (46, 0), "via4": (41, 0), "metal5": (81, 0)}


PIN_LAYERS = [((42, 0), (42, 10)), ((81, 0), (81, 10))]
STUB = 2.0  # um: as dummies/slot_16/make_slot16_dummy.py of the harness fork (branch custom_padframe)


def pin_targets(wrapper_gds):
    """[(shape layer, label layer, DBox, name, DPoint)] for every labelled pin of slot16_wrapper: the wrapper's pin
    shape, reaching STUB um further into the slot, and its label (the rule of make_slot16_dummy.py)."""
    w = db.Layout(); w.read(wrapper_gds)
    wc = w.cell("slot16_wrapper")
    bbox = wc.dbbox()
    out = []
    for (ml, md), (ll, ld) in PIN_LAYERS:
        wm, wl = w.find_layer(ml, md), w.find_layer(ll, ld)
        if wm is None or wl is None:
            continue
        rects = [it.shape().dbox.transformed(it.dtrans()) for it in wc.begin_shapes_rec(wm).each() if it.shape().is_box()]
        for it in wc.begin_shapes_rec(wl).each():
            sh = it.shape()
            if not sh.is_text():
                continue
            t = sh.dtext.transformed(it.dtrans())
            hit = [r for r in rects if r.contains(t.position())]
            if len(hit) != 1:
                raise SystemExit(f"wrapper label {t.string}: {len(hit)} pin shapes on {ml}/{md}")
            r = hit[0]
            if r.left <= bbox.left + 1e-6:
                r = db.DBox(r.left, r.bottom, r.right + STUB, r.top)
            elif r.right >= bbox.right - 0.05:
                r = db.DBox(r.left - STUB, r.bottom, r.right, r.top)
            else:
                raise SystemExit(f"wrapper label {t.string}: pin shape {r} at neither edge")
            out.append(((ml, md), (ll, ld), r, t.string, t.position()))
    return out


def strip_pin_layers(lay, cell):
    """Remove the top-level shapes and labels of the pin layers of cell."""
    for pair in PIN_LAYERS:
        for k in pair:
            li = lay.find_layer(*k)
            if li is not None:
                cell.shapes(li).clear()


def dbox(lay, b):
    return db.Box(*(int(round(v / lay.dbu)) for v in b))


def flat_region(lay, cell, li):
    return db.Region(cell.begin_shapes_rec(li))


def texts(lay, cell):
    out = set()
    for li in lay.layer_indexes():
        info = lay.get_info(li)
        for s in cell.shapes(li).each():
            if s.is_text():
                t = s.text
                out.add((t.string, info.layer, info.datatype, t.x, t.y))
    return out


def layer_map(lay):
    return {(lay.get_info(li).layer, lay.get_info(li).datatype): li for li in lay.layer_indexes()}


def xor_layouts(la, ca, lb, cb):
    """Per-layer flat XOR area (dbu^2) of two cells in two layouts; {} if identical."""
    ma, mb = layer_map(la), layer_map(lb)
    diff = {}
    for k in sorted(set(ma) | set(mb)):
        ra = flat_region(la, ca, ma[k]) if k in ma else db.Region()
        rb = flat_region(lb, cb, mb[k]) if k in mb else db.Region()
        x = ra ^ rb
        if not x.is_empty():
            diff[f"{k[0]}/{k[1]}"] = x.area() * la.dbu * la.dbu
    return diff


def check(slot_gds, src_gds, blocks, wrapper_gds=None):
    lines, ok = [], True

    def rec(name, passed, detail, warn=False, skip=False):
        nonlocal ok
        tag = "SKIP" if skip else "PASS" if passed else ("WARN" if warn else "FAIL")
        if not passed and not warn and not skip:
            ok = False
        lines.append(f"CHECK {name:<10} {tag}  {detail}")

    lay = db.Layout(); lay.read(slot_gds)
    src = db.Layout(); src.read(src_gds)
    tops = [c.name for c in lay.top_cells()]
    top = lay.cell("slot_16")
    bb = top.dbbox() if top else None
    rec("top", tops == ["slot_16"] and bb is not None and
        abs(bb.left) < 1e-6 and abs(bb.bottom) < 1e-6 and abs(bb.right - SLOT_W) < 1e-6 and
        abs(bb.top - SLOT_H) < 1e-6, f"top cells {tops}, bbox {bb}")
    stop = src.cell("slot_16")

    # pins
    ta = texts(lay, top)
    if wrapper_gds is None:
        tb = texts(src, stop)
        rec("pins", ta == tb, f"{len(ta)} labels in slot_16, {len(tb)} in source, "
            f"missing {sorted(tb - ta)[:5]}, extra {sorted(ta - tb)[:5]}")
    else:
        tg = pin_targets(wrapper_gds)
        tb = {(n, ll[0], ll[1], int(round(pt.x / lay.dbu)), int(round(pt.y / lay.dbu))) for _, ll, _, n, pt in tg}
        shp_ok, full = [], []
        for ml, _, r, n, _ in tg:
            # the wrapper's pin rectangle must be covered by the slot's top-level shapes on that layer (a routed slot
            # has its pins merged into route polygons, so an identical box is not required)
            li = lay.find_layer(*ml)
            reg = db.Region(top.begin_shapes_rec(li)) if li is not None else db.Region()
            rr = db.Region(r.to_itype(lay.dbu))
            full.append((rr - reg).is_empty())
            # enough for the connection: the slot has metal at the label inside the wrapper's pin rectangle
            pt = [p for *_, nn, p in tg if nn == n][0]
            probe = db.Region(db.DBox(pt.x - 0.01, pt.y - 0.01, pt.x + 0.01, pt.y + 0.01).to_itype(lay.dbu))
            shp_ok.append(not ((reg & rr) & probe).is_empty())
        rec("pins", ta == tb and all(shp_ok),
            f"{len(ta)} labels in slot_16, {len(tb)} asked for by the wrapper {wrapper_gds}; missing "
            f"{sorted(tb - ta)[:5]}, extra {sorted(ta - tb)[:5]}; slot metal at the label inside the wrapper's pin rectangle: "
            f"{sum(shp_ok)}/{len(shp_ok)} (rectangle fully covered: {sum(full)}/{len(full)})")

    # art
    art_detail = []
    art_ok = True
    present = {}
    for name in ART:
        ia = [i.dcplx_trans for i in top.each_inst() if i.cell.name == name]
        ib = [i.dcplx_trans for i in stop.each_inst() if i.cell.name == name]
        present[name] = bool(ia)
        if not ia and not ib:
            art_detail.append(f"{name}: absent, not checked")
            continue
        if len(ia) != 1 or [str(t) for t in ia] != [str(t) for t in ib]:
            art_ok = False
            art_detail.append(f"{name}: instances {ia} vs source {ib}")
            continue
        d = xor_layouts(lay, lay.cell(name), src, src.cell(name))
        same_txt = texts(lay, lay.cell(name)) == texts(src, src.cell(name))
        if d or not same_txt:
            art_ok = False
        art_detail.append(f"{name} at {ia[0].disp}: XOR {d or 0}, texts {'same' if same_txt else 'DIFFER'}")
    rec("art", art_ok, "; ".join(art_detail), skip=art_ok and not any(present.values()))
    if present["papst_text"]:
        li = lay.find_layer(*L["metal4"])
        m4 = (db.Region(top.begin_shapes_rec(li)) & db.Region(dbox(lay, PAPST_BOX))) if li is not None else db.Region()
        m4a = m4.area() * lay.dbu * lay.dbu
        rec("shield", True, f"Metal4 of slot_16 in the papst_text box: {m4a:.2f} um2" +
            ("" if m4a else " (shield absent, not checked)"), skip=not m4a)
    else:
        rec("shield", True, "papst_text absent: shield not checked", skip=True)

    # source preserved: remove block instances from a copy
    src_cells = {i.cell.name for i in stop.each_inst()}
    cp = db.Layout(); cp.read(slot_gds)
    ct = cp.cell("slot_16")
    blk_inst = [i for i in ct.each_inst() if i.cell.name not in src_cells]
    names = [i.cell.name for i in blk_inst]
    for i in blk_inst:
        i.delete()
    note = ""
    if wrapper_gds is not None:
        src2 = db.Layout(); src2.read(src_gds)
        strip_pin_layers(cp, ct); strip_pin_layers(src2, src2.cell("slot_16"))
        d = xor_layouts(cp, ct, src2, src2.cell("slot_16"))
        note = ", top-level pin layers left out"
    else:
        d = xor_layouts(cp, ct, src, stop)
    rec("source", not d, f"slot without the {len(names)} block instance(s) {names} vs source{note}: XOR {d or 0}")

    # block geometry
    role_of = {b["cell"]: b.get("role", "circuit") for b in blocks}
    lm = layer_map(lay)
    outline = db.Region(dbox(lay, (0, 0, SLOT_W, SLOT_H)))
    # an absent piece of art has no box: nothing lies inside it
    papst = db.Region(dbox(lay, PAPST_BOX)) if present["papst_text"] else db.Region()
    alois = db.Region(dbox(lay, ALOIS_BOX)) if present["aloisius_art"] else db.Region()
    per_role = {}
    for inst in top.each_inst():
        if inst.cell.name in src_cells:
            continue
        cname = inst.cell.name
        role = role_of.get(cname)
        if role is None:  # renamed on collision: match by suffix
            role = next((r for c, r in role_of.items() if cname.endswith("__" + c) or cname == c), "circuit")
        for k, li in lm.items():
            it = inst.cell.begin_shapes_rec(li)
            r = db.Region(it).transformed(inst.cplx_trans)
            if r.is_empty():
                continue
            per_role.setdefault(role, {}).setdefault(k, db.Region())
            per_role[role][k] += r
    if not per_role:
        for n in ("inside", "papst_m45", "papst_m3", "aloisius", "upper"):
            if (n in ("papst_m45", "papst_m3") and not present["papst_text"]) or \
                    (n == "aloisius" and not present["aloisius_art"]):
                rec(n, True, "no blocks; art absent, not checked", skip=True)
            else:
                rec(n, True, "no blocks")
        return {"ok": ok, "lines": lines}
    out_area, alois_area = {}, {}
    m45, m4_nonshield, m3, upper = {}, {}, {}, {}
    a2 = lay.dbu * lay.dbu
    for role, layers in per_role.items():
        for k, r in layers.items():
            key = f"{role}:{k[0]}/{k[1]}"
            x = r - outline
            if not x.is_empty():
                out_area[key] = x.area() * a2
            x = r & alois
            if not x.is_empty():
                alois_area[key] = x.area() * a2
            inb = r & papst
            if k in (L["metal5"], L["via4"]) and not inb.is_empty():
                m45[key] = inb.area() * a2
            if k in (L["metal4"], L["via3"]) and role != "shield" and not inb.is_empty():
                m4_nonshield[key] = inb.area() * a2
            if k == L["metal3"] and role == "circuit" and not inb.is_empty():
                m3[key] = inb.area() * a2
            if k in (L["metal4"], L["metal5"]) and role == "circuit":
                o = r - papst
                if not o.is_empty():
                    upper[key] = o.area() * a2
    rec("inside", not out_area, f"block area outside the slot outline (um2): {out_area or 0}")
    if present["papst_text"]:
        rec("papst_m45", not m45 and not m4_nonshield,
            f"Metal5/Via4 of blocks in the papst_text box: {m45 or 0}; Metal4/Via3 of non-shield blocks there: "
            f"{m4_nonshield or 0}")
        rec("papst_m3", not m3, f"Metal3 of circuit blocks in the papst_text box (um2): {m3 or 0}", warn=True)
    else:
        rec("papst_m45", True, "papst_text absent, not checked", skip=True)
        rec("papst_m3", True, "papst_text absent, not checked", skip=True)
    if present["aloisius_art"]:
        rec("aloisius", not alois_area, f"block area in the aloisius_art box (um2): {alois_area or 0}")
    else:
        rec("aloisius", True, "aloisius_art absent, not checked", skip=True)
    rec("upper", not upper, (f"Metal4/Metal5 of circuit blocks outside the papst_text box (um2): {upper or 0}"
        if present["papst_text"] else f"Metal4/Metal5 of circuit blocks (no papst_text box) (um2): {upper or 0}"),
        warn=True)
    return {"ok": ok, "lines": lines}


def main():
    blocks = json.load(open(sys.argv[3])).get("blocks", []) if len(sys.argv) > 3 else []
    rep = check(sys.argv[1], sys.argv[2], blocks, sys.argv[4] if len(sys.argv) > 4 else None)
    for ln in rep["lines"]:
        print(ln)
    print("CHECK_SLOT16", "ok" if rep["ok"] else "FAIL")
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
