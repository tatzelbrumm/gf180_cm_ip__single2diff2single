#!/usr/bin/env python3
"""Pre-check of a d2s_slot GDS (and its LVS netlist) against the room slot_16 has for it (session l2-slot). Run it on
l2-output-pad's cell before it is placed; it changes nothing.

The box (coordinator, 3 Dec 13:16): 155 x 135 um at slot (4.2, 2) (p3slot.D2S); the output pad's seven core-edge pins
at slot y p3slot.PAD1_Y (pad x 26 .. 56), reached by straight 4.2 um Metal2 stubs from the slot's west edge; the
harness Metal3 strip s16_an[1] over x 0.24 .. 4.24, y 102.695 .. 147.015 (p3slotroute.STRIPS) with the Metal3 space.

Checks:
  outline     top cell d2s_slot; outline (PR boundary 0/0, else the bounding box) 155 x 135; nothing outside it
  west pins   Metal2 labels on the west edge: seven, at slot y PAD1_Y, named top to bottom as PAD1_NETS[PAD1_CUT] (cut
              option (c): en_hvd vfb vabp a vcn2 b vabn); each on Metal2 reaching x 0, at least 0.38 high
  strip       no Metal3 and no Via2 at slot x < 4.24 + 0.28 in the strip's y range grown by 0.28 (cell frame:
              x < 0.32, y > 100.415)
  layers      metal / via layers used (Metal4 / Metal5 decide where supply drops and trunks may cross the cell)
  ports       every label with its edge and position; supply ports (vdd, vss, vdd3) for slot_16's taps
  netlist     (with the LVS netlist) .subckt d2s_slot ports = the cell's labels; subcircuit names shared with the other
              references of slot_16 (s2d_slot, the blocks) must have the same body
  cells       GDS cell names shared with slot_16's cells must have the same content: flattened, every layer that
              carries shapes in either cell has the same merged region and texts (layer tables may differ)

    python3 scripts/l2_slot/p3d2s.py <d2s_slot.gds[.gz]> [<d2s_slot_lvs.spice>]
    python3 scripts/l2_slot/p3d2s.py --selftest      # mock cells: a good one passes, planted faults are caught
"""
import gzip
import json
import os
import re
import sys
import tempfile

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402
import p3prims as P  # noqa: E402
import p3slot as SL  # noqa: E402
import p3slotroute as PR  # noqa: E402

ROOT = PB.ROOT
LAYERS = {(34, 0): "Metal1", (35, 0): "Via1", (36, 0): "Metal2", (38, 0): "Via2", (42, 0): "Metal3", (40, 0): "Via3",
          (46, 0): "Metal4", (41, 0): "Via4", (81, 0): "Metal5", (82, 0): "Via5", (53, 0): "MetalTop"}
SUPPLIES = ("vdd", "vss", "vdd3")


def read(path):
    if path.endswith(".gz"):
        tmp = tempfile.NamedTemporaryFile(suffix=".gds", delete=False)
        tmp.write(gzip.open(path).read())
        tmp.close()
        path = tmp.name
    ly = db.Layout()
    ly.read(path)
    return ly


def subckts(text):
    """{name: (ports, body lines normalised)} of a SPICE file"""
    out, cur = {}, None
    for line in text.replace("\n+", " ").splitlines():
        t = line.split()
        if not t or t[0].startswith("*"):
            continue
        if t[0].lower() == ".subckt":
            cur = t[1]
            out[cur] = ([x for x in t[2:] if "=" not in x], [])
        elif t[0].lower() == ".ends":
            cur = None
        elif cur:
            out[cur][1].append(" ".join(t).lower())
    return out


def layer_content(ly, c):
    """{(layer, datatype): (merged region in um-scaled dbu 0.001, sorted texts)} of a cell, flattened, for the layers
    that carry shapes in it (a layer that is only in the file's layer table counts as empty)"""
    mag = db.ICplxTrans(ly.dbu / 0.001)
    out = {}
    for li in ly.layer_indexes():
        inf = ly.get_info(li)
        r = db.Region(c.begin_shapes_rec(li)).transformed(mag).merged()
        tx = sorted((t.string, t.x, t.y) for t in db.Texts(c.begin_shapes_rec(li)).transformed(mag).each())
        if not r.is_empty() or tx:
            out[(inf.layer, inf.datatype)] = (r, tx)
    return out


def same_cell(la, ca, lb, cb):
    """two cells (of two layouts) are the same if, flattened, every layer carrying shapes in either has the same
    merged region (XOR empty) and the same texts; layer tables and hierarchy may differ (LayoutDiff compares those)"""
    a, b = layer_content(la, ca), layer_content(lb, cb)
    empty = (db.Region(), [])
    for key in set(a) | set(b):
        ra, ta = a.get(key, empty)
        rb, tb = b.get(key, empty)
        if not (ra ^ rb).is_empty() or ta != tb:
            return False
    return True


def precheck(gds, net=None, slot_gds=None):
    ly = read(gds)
    u = ly.dbu
    res = {"gds": gds}
    t = ly.top_cell()
    res["top_cell"] = t.name
    pr = db.Region(t.begin_shapes_rec(ly.layer(0, 0))).bbox()
    ob = (t.bbox() if pr.empty() else pr).to_dtype(u)
    w, h = SL.D2S[2] - SL.D2S[0], SL.D2S[3] - SL.D2S[1]
    allbb = t.bbox().to_dtype(u)
    inside = ob.enlarged(0.0005, 0.0005).contains(allbb.p1) and ob.enlarged(0.0005, 0.0005).contains(allbb.p2)
    res["outline"] = dict(box=[ob.left, ob.bottom, ob.right, ob.top], size=[round(ob.width(), 3), round(ob.height(), 3)],
                          shapes_bbox=str(allbb), all_inside=inside,
                          ok=abs(ob.width() - w) < 0.0051 and abs(ob.height() - h) < 0.0051 and t.name == "d2s_slot"
                          and inside)
    to_slot = lambda x, y: (round(SL.D2S[0] + x - ob.left, 3), round(SL.D2S[1] + y - ob.bottom, 3))  # noqa: E731
    # labels
    labels = []
    for (a, b), name in LAYERS.items():
        li = ly.find_layer(a, 10)
        if li is None:
            continue
        for s in t.shapes(li).each():
            if s.is_text():
                x, y = s.text.x * u, s.text.y * u
                edge = min((x - ob.left, "west"), (ob.right - x, "east"), (y - ob.bottom, "south"), (ob.top - y, "north"))
                labels.append(dict(name=s.text_string, layer=name, cell=[round(x, 3), round(y, 3)], slot=to_slot(x, y),
                                   edge=edge[1] if edge[0] < 1.5 else "inside"))
    res["labels"] = labels
    # west pins
    m2 = db.Region(t.begin_shapes_rec(ly.layer(36, 0))).merged()
    west = [lab for lab in labels if lab["edge"] == "west" and lab["layer"] == "Metal2"]
    wp = []
    for lab in west:
        x, y = lab["cell"]
        hit = [p for p in m2.each() if p.inside(db.Point(round(x / u), round(y / u)))]
        reach = bool(hit) and hit[0].bbox().left * u - ob.left < 0.0005
        high = 0.0
        if hit:     # the Metal2 height at the west edge
            edge = db.Region(db.Box(round(ob.left / u), round((y - 2) / u), round((ob.left + 0.01) / u), round((y + 2) / u)))
            high = round(((edge & db.Region(hit[0])).bbox().height()) * u, 3)
        wp.append(dict(name=lab["name"], slot_y=lab["slot"][1], reaches_x0=reach, height_at_edge=high))
    ys = sorted(p["slot_y"] for p in wp)
    order = [p["name"] for p in sorted(wp, key=lambda p: -p["slot_y"])]          # top to bottom
    res["west_pins"] = dict(pins=wp, order=order, expected=SL.PAD1_NETS[SL.PAD1_CUT],
                            ok=ys == sorted(SL.PAD1_Y) and order == SL.PAD1_NETS[SL.PAD1_CUT]
                            and all(p["reaches_x0"] and p["height_at_edge"] >= 0.38 for p in wp))
    # the harness strip
    sx0, sy0, sx1, sy1 = PR.STRIPS["s16_an[1]"]
    g = PR.M3_SPACE
    zone = db.Box(round((ob.left - 1) / u), round((ob.bottom + sy0 - g - SL.D2S[1]) / u),
                  round((ob.left + sx1 + g - SL.D2S[0]) / u), round((ob.bottom + sy1 + g - SL.D2S[1]) / u))
    bad = {}
    for lay in ((42, 0), (38, 0)):
        li = ly.find_layer(*lay)
        if li is None:
            continue
        r = db.Region(t.begin_shapes_rec(li)) & db.Region(zone)
        if not r.is_empty():
            bad[LAYERS[lay]] = [str(p.bbox().to_dtype(u)) for p in r.each()][:10]
    res["strip"] = dict(zone_cell=str(zone.to_dtype(u)), hits=bad, ok=not bad)
    # layers
    used = {}
    for lay, name in LAYERS.items():
        li = ly.find_layer(*lay)
        if li is not None:
            r = db.Region(t.begin_shapes_rec(li))
            if not r.is_empty():
                used[name] = round(r.area() * u * u, 1)
    res["layers_um2"] = used
    res["supplies"] = [lab for lab in labels if lab["name"] in SUPPLIES]
    # GDS cell names shared with slot_16's cells: the same name must carry the same geometry
    s16 = db.Layout()
    s16.read(slot_gds or os.path.join(PR.OUT, "slot_16.gds"))
    shared = [c.name for c in ly.each_cell() if s16.has_cell(c.name) and c.name != "slot_16"]
    clash = [n for n in shared if not same_cell(ly, ly.cell(n), s16, s16.cell(n))]
    res["cells_shared"] = dict(same=[n for n in shared if n not in clash], clash=clash)
    res["cell_name_clashes"] = clash
    # netlist
    if net:
        sk = subckts(open(net).read())
        mine = sk.get("d2s_slot")
        labs = {lab["name"] for lab in labels}
        others = subckts(open(P.path("s2d_slot", "net")).read())
        for c in PR.BLOCK_CELLS:
            others.update(subckts(open(os.path.join(ROOT, "macros", PB.BLOCKS[c]["macro"], "netlist", "lvs",
                                                    c + ".spice")).read()))
        shared = {n: (sk[n] == others[n]) for n in sk if n in others}
        res["netlist"] = dict(ports=mine[0] if mine else None,
                              ports_without_label=[p for p in (mine[0] if mine else []) if p not in labs],
                              labels_not_ports=sorted(labs - set(mine[0] if mine else [])),
                              shared_subckts_same_body=shared,
                              ok=bool(mine) and all(shared.values()))
    res["ok"] = all(res[k]["ok"] for k in ("outline", "west_pins", "strip")) and not clash and \
        (res.get("netlist", {}).get("ok", True))
    return res


def cell_labels(path):
    """top-level label names of a cell GDS (the router's pins: Metal1 / Metal2 / Metal3 labels)"""
    ly = read(path)
    t = ly.top_cell()
    out = set()
    for a in (34, 36, 42):
        li = ly.find_layer(a, 10)
        if li is not None:
            out |= {s.text_string for s in t.shapes(li).each() if s.is_text()}
    return out


def plan_check(sheets, gds, net):
    """everything up to routing with g2-slot's sheet with XD2S, d2s_slot taken from `gds` / `net` (stand-ins until the
    accepted cell exists): the output pad stubs' names, the placements, every placed cell's pins present as labels,
    terminals per net, the slot LVS reference (KLayout reads it; d2s_slot's calls match its subcircuit) and its ports
    against the top-level labels the layout will carry. Works in a temp dir; routes nothing, writes nothing else"""
    import shutil
    d = tempfile.mkdtemp()
    if gds.endswith(".gz"):
        g = os.path.join(d, "d2s_slot.gds")
        open(g, "wb").write(gzip.open(gds).read())
        gds = g
    orig_path, orig_help = P.path, PR.HELP
    P.path = lambda c, kind="gds": (gds if kind == "gds" else net) if c == "d2s_slot" else orig_path(c, kind)
    PR.HELP = os.path.join(d, "p3")
    res = {}
    try:
        pad1 = PR.d2s_pad1(sheets)
        res["pad1"] = pad1
        pins, m5 = PR.wrapper()
        boxes = PR.helper_cells(pins, pad1)
        pl = PR.placements(sheets, boxes, pad1)
        missing, terms = {}, {}
        labels = {}
        for name, cell, x, y, orient, nets in pl:
            if cell not in labels:
                labels[cell] = cell_labels(PR.prim_gds(cell))
            miss = [p for p in nets if p not in labels[cell]]
            if miss:
                missing[name] = miss
            for p, n in nets.items():
                terms.setdefault(n, []).append(f"{name}.{p}")
        res["instances"] = len(pl)
        res["xd2s_nets"] = next(nets for name, cell, x, y, o, nets in pl if name == "XD2S")
        res["pins_without_label"] = missing
        res["single_terminal_nets"] = {n: t for n, t in terms.items() if len(t) < 2}
        r = PR.refs(sheets, os.path.join(d, "lvs"))
        sk = subckts(open(r["cdl"]).read())           # the CDL as the LVS deck reads it (PDK models, X calls)
        top, sub = sk.get("slot_16"), sk.get("d2s_slot")
        calls = [ln.split() for ln in (top[1] if top else []) if ln.split()[-1] == "d2s_slot"]
        res["reference"] = dict(ports=r["ports"], slot_pins=len(top[0]) if top else None,
                                d2s_slot_pins=len(sub[0]) if sub else None, d2s_calls=len(calls),
                                call_nodes=[len(c) - 2 for c in calls], lines=len(top[1]) if top else 0)
        calls = [c for c in calls if sub and len(c) - 2 == len(sub[0])]
        expect = {n for n in pins if not n.startswith(("s16_an_0_", "s16_an_1_"))} | set(SL.PAD0) | set(pad1) | set(m5)
        res["ports_without_layout_label"] = [p for p in r["ports"] if p not in expect]
        res["ok"] = bool(pad1) and not missing and not res["ports_without_layout_label"] and bool(sub) and len(calls) == 1
    finally:
        P.path, PR.HELP = orig_path, orig_help
        shutil.rmtree(d, ignore_errors=True)
    return res


def selftest():
    """mock d2s_slot cells in a temporary directory: a good one (with a copy of slot_16's std_inv_2 tree in a layout
    with another layer table) passes; each planted fault is caught"""
    import shutil
    d = tempfile.mkdtemp()
    um = lambda v: int(round(v * 1000))  # noqa: E731
    s16 = db.Layout()
    s16.read(os.path.join(PR.OUT, "slot_16.gds"))

    def mock(name, pin_shift=0.0, strip=False, borrow=False, alter_inv=False, cut=None):
        ly = db.Layout()
        ly.dbu = 0.001
        t = ly.create_cell("d2s_slot")
        t.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, um(155), um(135)))
        for k, (n, y) in enumerate(zip(SL.PAD1_NETS[cut or SL.PAD1_CUT], SL.PAD1_Y)):
            yc = y - SL.D2S[1] + (pin_shift if k == 3 else 0.0)
            t.shapes(ly.layer(36, 0)).insert(db.Box(0, um(yc - 0.19), um(1.2), um(yc + 0.19)))
            t.shapes(ly.layer(36, 10)).insert(db.Text(n, db.Trans(um(0.3), um(yc))))
        inv = ly.create_cell("std_inv_2")
        inv.copy_tree(s16.cell("std_inv_2"))                 # same geometry, another layer table
        if alter_inv:           # a shape where the cell has none (Metal3: std_inv_2 carries no Metal3)
            inv.shapes(ly.layer(42, 0)).insert(db.Box(0, 0, 300, 300))
        t.insert(db.CellInstArray(inv.cell_index(), db.Trans(um(60), um(60))))
        if strip:
            t.shapes(ly.layer(42, 0)).insert(db.Box(um(0.2), um(120), um(3), um(120.4)))
            t.shapes(ly.layer(38, 0)).insert(db.Box(um(0.1), um(130), um(0.36), um(130.26)))
        if borrow:
            c = ly.create_cell("s16_ctrl")
            c.shapes(ly.layer(34, 0)).insert(db.Box(0, 0, 1000, 1000))
            t.insert(db.CellInstArray(c.cell_index(), db.Trans(um(20), um(20))))
        p = os.path.join(d, name + ".gds")
        ly.write(p)
        return p
    other = next(k for k in SL.PAD1_NETS if k != SL.PAD1_CUT)       # the cut not chosen: its names must fail
    s2d = subckts(open(P.path("s2d_slot", "net")).read())
    body = "\n".join(s2d["deg_r2_ab"][1])
    ports = " ".join(SL.PAD1_NETS[SL.PAD1_CUT])
    net_ok = os.path.join(d, "ok.spice")
    open(net_ok, "w").write(f".subckt d2s_slot {ports}\n.ends d2s_slot\n.subckt deg_r2_ab {' '.join(s2d['deg_r2_ab'][0])}"
                            f"\n{body}\n.ends\n")
    net_bad = os.path.join(d, "bad.spice")
    open(net_bad, "w").write(f".subckt d2s_slot {ports}\n.ends d2s_slot\n.subckt deg_r2_ab a b\nR1 a b 1k\n.ends\n")
    cases = [("good", precheck(mock("good"), net_ok), lambda r: r["ok"] and "std_inv_2" in r["cells_shared"]["same"]),
             ("pin shifted 0.7 um", precheck(mock("shift", pin_shift=0.7)), lambda r: not r["west_pins"]["ok"]),
             (f"pins named for cut {other}, not {SL.PAD1_CUT}", precheck(mock("other", cut=other)),
              lambda r: not r["west_pins"]["ok"] and r["west_pins"]["order"] == SL.PAD1_NETS[other]),
             ("Metal3 / Via2 in the strip zone", precheck(mock("strip", strip=True)),
              lambda r: set(r["strip"]["hits"]) == {"Metal3", "Via2"}),
             ("borrowed name s16_ctrl, other body", precheck(mock("borrow", borrow=True)),
              lambda r: r["cell_name_clashes"] == ["s16_ctrl"] and not r["ok"]),
             ("std_inv_2 with an extra shape", precheck(mock("alter", alter_inv=True)),
              lambda r: "std_inv_2" in r["cell_name_clashes"] and not r["ok"]),
             ("subcircuit deg_r2_ab with another body", precheck(mock("net"), net_bad),
              lambda r: r["netlist"]["shared_subckts_same_body"] == {"deg_r2_ab": False} and not r["ok"])]
    shutil.rmtree(d, ignore_errors=True)
    ok = True
    for name, r, want in cases:
        good = want(r)
        ok &= good
        print(f"  {name}: {'as expected' if good else 'UNEXPECTED'} (ok={r['ok']}, clashes={r['cell_name_clashes']})")
    print("p3d2s selftest:", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        sys.exit(0 if selftest() else 1)
    if sys.argv[1] == "--plan":          # --plan <sheets checkout> <d2s_slot gds> <d2s_slot netlist>
        r = plan_check(*sys.argv[2:5])
        print(json.dumps(r, indent=1))
        print("d2s_slot plan check:", "PASS" if r["ok"] else "FAIL")
        sys.exit(0 if r["ok"] else 1)
    r = precheck(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(r, indent=1))
    print("d2s_slot precheck:", "PASS" if r["ok"] else "FAIL")
