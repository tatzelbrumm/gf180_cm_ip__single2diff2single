#!/usr/bin/env python3
"""Pre-check of a d2s_slot GDS (and its LVS netlist) against the room slot_16 has for it (session l2-slot). Run it on
l2-output-pad's cell before it is placed; it changes nothing.

The box (coordinator, 3 Dec 13:16): 155 x 135 um at slot (4.2, 2) (p3slot.D2S); the output pad's seven core-edge pins
at slot y p3slot.PAD1_Y (pad x 26 .. 56), reached by straight 4.2 um Metal2 stubs from the slot's west edge; the
harness Metal3 strip s16_an[1] over x 0.24 .. 4.24, y 102.695 .. 147.015 (p3slotroute.STRIPS) with the Metal3 space.

Checks:
  outline     top cell d2s_slot; outline (PR boundary 0/0, else the bounding box) 155 x 135; nothing outside it
  west pins   Metal2 labels on the west edge: seven, at slot y PAD1_Y; each on Metal2 reaching x 0, at least 0.38 high
  strip       no Metal3 and no Via2 at slot x < 4.24 + 0.28 in the strip's y range grown by 0.28 (cell frame:
              x < 0.32, y > 100.415)
  layers      metal / via layers used (Metal4 / Metal5 decide where supply drops and trunks may cross the cell)
  ports       every label with its edge and position; supply ports (vdd, vss, vdd3) for slot_16's taps
  netlist     (with the LVS netlist) .subckt d2s_slot ports = the cell's labels; subcircuit names shared with the other
              references of slot_16 (s2d_slot, the blocks) must have the same body
  cells       GDS cell names shared with slot_16's cells must have the same content

    python3 scripts/l2_slot/p3d2s.py <d2s_slot.gds[.gz]> [<d2s_slot_lvs.spice>]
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


def precheck(gds, net=None):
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
    res["west_pins"] = dict(pins=wp, ok=ys == sorted(SL.PAD1_Y) and all(p["reaches_x0"] and p["height_at_edge"] >= 0.38
                                                                         for p in wp))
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
    # GDS cell names shared with slot_16's cells
    s16 = db.Layout()
    s16.read(os.path.join(PR.OUT, "slot_16.gds"))
    clash = []
    for c in ly.each_cell():
        o = s16.cell(c.name)
        if o is not None and c.name != "slot_16":
            a, b = db.Layout(), db.Layout()
            a.create_cell(c.name).copy_tree(c)
            b.create_cell(c.name).copy_tree(o)
            if not db.LayoutDiff().compare(a, b):
                clash.append(c.name)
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


if __name__ == "__main__":
    r = precheck(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(r, indent=1))
    print("d2s_slot precheck:", "PASS" if r["ok"] else "FAIL")
