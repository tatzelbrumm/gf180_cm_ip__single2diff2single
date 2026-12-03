#!/usr/bin/env python3
"""slot_16 assembly and routing, phase 3 (session l2-slot). Placement from p3slot.py (PLACE, S2D); nets from g2-slot's
slot_16 sheet (macros/slot_16/netlist/source/slot_16.spice at the checkout given, 0c4561a9 or later: XS2D, the input
pad split); router of the blocks (s16_core.py glue mode, Metal1 to Metal3, 0.7 um grid) over the whole slot frame.

Terminals the router sees (all as labelled pins of cells it places):
  blocks         the phase 3 blocks and s2d_slot (l2-input-pad d062c2ed): their port stubs
  slot cells     l2s_pd, l2s_do, l2s_rbus (b7ad4fa8)
  p3_pad0        Metal2 stubs over the input pad's seven core-edge pins (x 0 .. 4.2: they abut s2d_slot's west pins;
                 vref 0 .. 2.8, into the lane); the overlap with the pad pins is checked (check_pad_stubs)
  p3_pinw1       the output pad's six Metal3 wrapper pins (west edge, 5 um apart: reached directly)
  p3_fane        the east harness pins: dig_out0..11, dig_in0..6 and enable, 0.58 um apart, each with a Metal3 stub
                 to a staggered column of its own, Via2 and an on-grid Metal2 landing (as slot_route.py did); the
                 unused pins of that run are drawn too (obstacles)
  p3_pinbus      analog_bus0..3 (Metal3, 2.3 um high: reached directly) and vbias / ibias0 / ibias1 (unused)
  p3_tap         supply taps: every supply port of a block gets a net of its own (e.g. vdd_5v0~XR), routed to a tap
                 beside it (Metal3 pad, Via3, Metal4 pad); the taps are joined after routing by Metal4 drops from
                 Metal5 trunks that run along the slot's top (vdd_5v0, vss_5v0) and bottom (vdd_3v3) edges to the
                 wrapper's Metal5 supply pins (supply routing above Metal3: owner, via the coordinator)
A keep-out over the middle of the slot (x 380 .. 1190, y above 14) keeps the routing in a corridor along the bottom
edge, so the free area stays in one piece (art later).

    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3slotroute.py <checkout of claude/g2-slot> [route|supplies|all]
"""
import json
import math
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402
import p3prims as P  # noqa: E402
import p3slot as SL  # noqa: E402
import router as R  # noqa: E402
import s16_core as B  # noqa: E402
import slot16_top as T  # noqa: E402

ROOT = PB.ROOT
W, H = SL.W, SL.H
OUT = os.path.join(ROOT, "macros", "slot_16", "layout")
HELP = os.path.join(OUT, "p3")                     # helper cells (pins, fan-in, taps)
SHEET = "macros/slot_16/netlist/source/slot_16.spice"
# the sheet's 0 V joins (one net each in the layout) and s16_ctrl's own (bg5 = en5, bg5_b = en5_b)
JOIN = {"s16_an_1_en_3v3": "en_3v3", "s16_an_1_en_3v3_b": "en_3v3_b", "s16_an_0_vcm": "vcm", "s16_an_1_vref": "vcm",
        "s16_an_0_vref": "vref", "bg5": "en5", "bg5_b": "en5_b"}
KEEPOUT = [(k, 380.0, 14.0, 1190.0, H) for k in range(3)]
EAST_USED = [f"dig_out[{k}]" for k in range(12)] + [f"dig_in[{k}]" for k in range(7)] + ["enable"]
SUPPLY_PORT = {"vdd": "vdd_5v0", "vss": "vss_5v0", "vdd5": "vdd_5v0", "vdd3": "vdd_3v3", "sub": "vss_5v0"}
# supply taps (lower left, slot frame; 1.4 x 1.4): instance port -> position; on the 0.7 grid + 0.35 - 0.7 (centre on
# a node)
TAPS = {
    ("XC", "vss"): (167.3, 171.5), ("XC", "vdd5"): (169.4, 168.7), ("XC", "vdd3"): (171.5, 165.9),
    ("XR", "vss"): (175.0, 196.0), ("XR", "vdd"): (177.1, 205.1),
    ("XD", "vdd"): (271.6, 93.8), ("XD", "vss"): (352.1, 93.8),
    ("XOA", "vdd"): (206.5, 86.8), ("XOA", "vss"): (217.0, 86.8),
    ("XBG", "vss"): (282.1, 86.8), ("XBG", "vdd"): (359.8, 86.8),
    ("XS2D", "vdd"): (123.2, 220.5), ("XS2D", "vss"): (138.6, 220.5),
    ("XPD", "vss"): (138.6, 140.7),
    ("XRB", "sub"): (1190.8, 196.0),
    ("XDO", "g"): (1220.1, 128.1), ("XDO", "vss"): (1242.5, 125.3),
}
TAP_NET = {("XDO", "g"): "vdd_3v3", ("XDO", "vss"): "vss_3v3"}


def tap_net(iname, port):
    """the local net of a supply port: <supply>~<instance>"""
    return f"{TAP_NET[(iname, port)] if (iname, port) in TAP_NET else SUPPLY_PORT[port]}~{iname}"
# Metal5 trunks (y range) and the Metal5 pins they reach on the east edge
TRUNK = {"vss_5v0": (391.0, 399.0), "vdd_5v0": (379.0, 387.0), "vdd_3v3": (9.0, 17.0), "vss_3v3": (116.0, 124.0)}
TRUNK_X0 = {"vss_5v0": 2.0, "vdd_5v0": 2.0, "vdd_3v3": 160.0, "vss_3v3": 1236.0}


def um(v):
    return int(round(v * 1000))


def wrapper():
    base = db.Layout()
    base.read(T.SLOT16)
    t = base.top_cell()
    pins = {}
    for s in t.shapes(base.layer(42, 10)).each():
        y = s.text.y
        for b in t.shapes(base.layer(42, 0)).each():
            bb = b.bbox()
            if bb.bottom <= y <= bb.top and bb.left <= s.text.x <= bb.right:
                pins[s.text_string] = bb.to_dtype(base.dbu)
    m5 = {}
    for s in t.shapes(base.layer(81, 10)).each():
        for b in t.shapes(base.layer(81, 0)).each():
            if b.bbox().contains(db.Point(s.text.x, s.text.y)):
                m5[s.text_string] = b.bbox().to_dtype(base.dbu)
    return pins, m5


def new_cell(name):
    ly = db.Layout()
    ly.dbu = 0.001
    return ly, ly.create_cell(name)


def save(ly, name):
    os.makedirs(HELP, exist_ok=True)
    ly.write(os.path.join(HELP, name + ".gds"))


def helper_cells(pins):
    """the helper cells, in slot coordinates (each placed at its own bounding box, i.e. untransformed)"""
    L = lambda ly, a, b: ly.layer(a, b)  # noqa: E731
    out = {}
    # input pad stubs
    ly, c = new_cell("p3_pad0")
    for n, y in SL.PAD0.items():
        x1 = 2.8 if n.endswith("vref") else SL.S2D[0]
        c.shapes(L(ly, 36, 0)).insert(db.Box(0, um(y - 0.19), um(x1), um(y + 0.19)))
        c.shapes(L(ly, 36, 10)).insert(db.Text(n, db.Trans(um(0.12), um(y))))
    save(ly, "p3_pad0")
    out["p3_pad0"] = c.bbox().to_dtype(0.001)
    # output pad pins (west)
    ly, c = new_cell("p3_pinw1")
    for n, bb in pins.items():
        if n.startswith("s16_an_1_"):
            c.shapes(L(ly, 42, 0)).insert(db.Box(um(bb.left), um(bb.bottom), um(bb.right), um(bb.top)))
            c.shapes(L(ly, 42, 10)).insert(db.Text(n, db.Trans(um(bb.left + 2.24), um((bb.bottom + bb.top) / 2))))
    save(ly, "p3_pinw1")
    out["p3_pinw1"] = c.bbox().to_dtype(0.001)
    # east digital run: every pin from dig_out[0] to clk (obstacles), the used ones with a staggered fan-in
    ly, c = new_cell("p3_fane")
    run = sorted([(n, bb) for n, bb in pins.items() if bb.left > 1260 and 150.0 < bb.bottom < 174.0],
                 key=lambda t: t[1].bottom)
    ranks, prev, r = {}, None, 0
    for n, bb in run:                     # rank within runs of used pins closer than 3 um
        if n not in EAST_USED:
            continue
        y = (bb.bottom + bb.top) / 2
        r = r + 1 if prev is not None and y - prev < 3.0 else 0
        ranks[n] = r
        prev = y
    g = R.Grid(0.35, 0.35, int((W - 0.35) / R.P) + 1, int((H - 0.35) / R.P) + 1)
    for n, bb in run:
        c.shapes(L(ly, 42, 0)).insert(db.Box(um(bb.left), um(bb.bottom), um(bb.right), um(bb.top)))
        if n not in EAST_USED:
            continue
        yb5 = math.ceil(bb.bottom / 0.005 - 1e-6) * 0.005
        yt5 = math.floor(bb.top / 0.005 + 1e-6) * 0.005
        yp = round((yb5 + yt5) / 2 / 0.005) * 0.005
        i = g.ci(bb.left) - 3 - 2 * ranks[n]
        x = g.x(i)
        j = g.cj(yp)
        c.shapes(L(ly, 42, 0)).insert(db.Box(um(x - 0.19), um(yb5), um(bb.left), um(yt5)))
        c.shapes(L(ly, 38, 0)).insert(db.Box(um(x - 0.13), um(yp - 0.13), um(x + 0.13), um(yp + 0.13)))
        m2 = db.Region(db.Box(um(x - 0.19), um(yp - 0.19), um(x + 0.19), um(yp + 0.19)))
        m2 += db.Region(db.Box(um(x - 0.19), um(min(yp, g.y(j)) - 0.19), um(x + 0.19), um(max(yp, g.y(j)) + 0.19)))
        c.shapes(L(ly, 36, 0)).insert(m2.merged())
        c.shapes(L(ly, 36, 10)).insert(db.Text(n, db.Trans(um(x), um(g.y(j)))))
    save(ly, "p3_fane")
    out["p3_fane"] = c.bbox().to_dtype(0.001)
    # east bus run: analog_bus0..3 (reached directly) and vbias / ibias0 / ibias1 (unused, obstacles)
    ly, c = new_cell("p3_pinbus")
    for n, bb in pins.items():
        if bb.left > 1260 and 174.0 < bb.bottom < 210.0:
            c.shapes(L(ly, 42, 0)).insert(db.Box(um(bb.left), um(bb.bottom), um(bb.right), um(bb.top)))
            if n.startswith("analog_bus"):
                c.shapes(L(ly, 42, 10)).insert(db.Text(n, db.Trans(um(bb.left + 1.0), um((bb.bottom + bb.top) / 2))))
    save(ly, "p3_pinbus")
    out["p3_pinbus"] = c.bbox().to_dtype(0.001)
    # supply tap: Metal3 pad 1.4 x 1.4, four Via3, Metal4 pad
    ly, c = new_cell("p3_tap")
    for a, b in ((42, 0), (46, 0), (0, 0)):
        c.shapes(L(ly, a, b)).insert(db.Box(0, 0, um(1.4), um(1.4)))
    for vx in (0.4, 1.0):
        for vy in (0.4, 1.0):
            c.shapes(L(ly, 40, 0)).insert(db.Box(um(vx - 0.13), um(vy - 0.13), um(vx + 0.13), um(vy + 0.13)))
    c.shapes(L(ly, 42, 10)).insert(db.Text("t", db.Trans(um(0.7), um(0.7))))
    save(ly, "p3_tap")
    out["p3_tap"] = c.bbox().to_dtype(0.001)
    return out


def sheet_ports(sheets, cell):
    """port order of a sheet subcircuit (the block's own sheet netlist, or s2d_slot's)"""
    if cell in PB.BLOCKS:
        f = os.path.join(sheets, PB.BLOCKS[cell]["netlist"])
    else:
        f = os.path.join(sheets, "macros", "gf180mcu_IOPadSingle2Diff", "netlist", "source", cell + ".spice")
    txt = open(f).read().replace("\n+", " ")
    for line in txt.splitlines():
        t = line.split()
        if t and t[0].lower() == ".subckt" and t[1] == cell:
            return [x for x in t[2:] if "=" not in x]
    raise SystemExit(f"no .subckt {cell} in {f}")


def prim_gds(c):
    if c in PB.BLOCKS:
        return PB.block_gds(c)
    if c.startswith("p3_"):
        return os.path.join(HELP, c + ".gds")
    return P.path(c)


def placements(sheets, boxes):
    """(instance, cell, x, y, orient, {cell pin: slot net}) for the router"""
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    subs = xs.read_spice(os.path.join(sheets, SHEET))
    inst = subs["slot_16"]["insts"]
    j = lambda n: JOIN.get(n, n)  # noqa: E731
    out = []
    for name, cell, x, y, orient in SL.PLACE + [("XS2D", "s2d_slot", SL.S2D[0], SL.S2D[1], None)]:
        if cell in PB.BLOCKS or cell == "s2d_slot":
            nets = {p: j(n) for p, n in zip(sheet_ports(sheets, cell), inst[name]["nodes"])}
            if cell == "s16_ctrl":
                nets = {p: n for p, n in nets.items() if p not in ("bg5", "bg5_b")}   # joined inside the block
        elif cell == "l2s_pd":
            nets = {"vcm": "vcm", "vref": "vref", "en_b": j(inst["XPDV"]["nodes"][1]), "vss": "vss_5v0"}
        elif cell == "l2s_do":
            nets = dict({f"do{k}": inst[f"XDO{k}"]["nodes"][0] for k in range(12)}, g="vdd_3v3", vss="vss_3v3")
        elif cell == "l2s_rbus":
            nets = {"sub": "vss_5v0"}
            for k in range(4):
                a, b = inst[f"XRB{k}"]["nodes"][:2]
                nets[a] = a
                nets[{0: "bus0_i", 1: "bus1_i", 2: "vcm", 3: "vref"}[k]] = j(b)
        for (iname, port) in TAPS:                # supply ports: a net of their own, to the tap
            if iname == name:
                nets[port] = tap_net(iname, port)
        out.append((name, cell, x, y, orient, nets))
    for c, bb in boxes.items():
        if c == "p3_tap":
            continue
        if c == "p3_pad0":
            nets = {n: j(n) for n in SL.PAD0}
        elif c == "p3_pinw1":
            nets = {n: j(n) for n in ("s16_an_1_vinp", "s16_an_1_vinn", "s16_an_1_vref", "s16_an_1_iref",
                                      "s16_an_1_en_3v3", "s16_an_1_en_3v3_b")}
        elif c == "p3_fane":
            nets = {n: n.replace("[", "").replace("]", "") for n in EAST_USED}
        else:
            nets = {f"analog_bus{k}": f"analog_bus{k}" for k in range(4)}
        out.append((c.upper(), c, bb.left, bb.bottom, None, nets))
    for (iname, port), (x, y) in TAPS.items():
        net = tap_net(iname, port)
        out.append((f"T_{iname}_{port}", "p3_tap", x, y, None, {"t": net}))
    return out


MAX_EXP = 4000000      # A* expansions per path: the harness pins' nets detour through the bottom corridor (about
#                        2000 grid steps, most of the west region explored); the block default (600000) is too few


def route(sheets):
    import functools
    if not getattr(R.Grid.route, "slot_patched", False):
        orig = R.Grid.route

        @functools.wraps(orig)
        def route_more(self, net, sources, targets, cost=None, max_exp=None):
            return orig(self, net, sources, targets, cost=cost, max_exp=MAX_EXP)
        route_more.slot_patched = True
        R.Grid.route = route_more
    pins, m5 = wrapper()
    boxes = helper_cells(pins)
    pl = placements(sheets, boxes)
    B.I.clear()
    for name, cell, x, y, orient, nets in pl:
        B.place(name, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = W, H, "slot_16"
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = {}, "vss_5v0", None, True
    B.GLUE_COST = {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (4.0, 4.0)}
    B.KEEPOUT, B.PORT_EDGE = list(KEEPOUT), "bottom"
    B.prim_gds = prim_gds
    B.prims = P
    B.M2_PIN_JOG = True
    B.WIDTH_FIX = True
    os.makedirs(OUT, exist_ok=True)
    gds = os.path.join(OUT, "slot_16_routed.gds")
    first = []
    for attempt in range(10):
        r = B.build(gds, os.path.join(OUT, "slot_16_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"slot_16: attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    print("merged", PB.dedupe(gds))
    return gds, r


BRANCH_W = 1.0       # Metal4 drop width (DC supply currents of a few uA to some 100 uA)
VDD5_RISER = (1259.0, 300.0, 1267.0, 387.0)   # Metal5 from the vdd_5v0 pin (y 251 .. 353) up to its trunk


def supplies(routed, final):
    """Metal5 trunks, Metal4 drops from every tap to its trunk with Via4 arrays, the wrapper's Metal5 pins and the
    top-level pin labels; checks that Metal4 of different supplies stays 0.3 um apart"""
    pins, m5 = wrapper()
    ly = db.Layout()
    ly.read(routed)
    top = ly.cell("slot_16")
    M4, M5, V4 = ly.layer(46, 0), ly.layer(81, 0), ly.layer(41, 0)
    m4_by_net = {}
    trunks = {n: db.Region() for n in TRUNK}
    for n, (y0, y1) in TRUNK.items():
        x1 = VDD5_RISER[2] if n == "vdd_5v0" else W - 0.02
        trunks[n].insert(db.Box(um(TRUNK_X0[n]), um(y0), um(x1), um(y1)))
    trunks["vdd_5v0"].insert(db.Box(*[um(v) for v in VDD5_RISER]))
    trunks["vdd_5v0"].insert(db.Box(um(VDD5_RISER[0]), um(VDD5_RISER[1]), um(W - 0.02), um(VDD5_RISER[1] + 10.0)))
    for (iname, port), (x, y) in TAPS.items():
        net = TAP_NET.get((iname, port)) or SUPPLY_PORT[port]
        y0, y1 = TRUNK[net]
        xc = x + 0.7
        lo, hi = (min(y, y0), max(y + 1.4, y1))
        br = db.Box(um(xc - BRANCH_W / 2), um(lo), um(xc + BRANCH_W / 2), um(hi))
        top.shapes(M4).insert(br)
        m4_by_net.setdefault(net, db.Region()).insert(br)
        m4_by_net[net].insert(db.Box(um(x), um(y), um(x + 1.4), um(y + 1.4)))      # the tap's Metal4 pad
        yv = y0 + 0.5
        while yv + 0.26 <= y1 - 0.5 + 1e-9:          # Via4 column where the drop meets the trunk
            top.shapes(V4).insert(db.Box(um(xc - 0.13), um(yv), um(xc + 0.13), um(yv + 0.26)))
            yv += 0.6
    for n, r in trunks.items():
        top.shapes(M5).insert(r.merged())
    # checks: different supplies' Metal4 at least 0.3 apart, and every drop's Metal5 trunk free of other supplies
    nets = list(m4_by_net)
    for a in range(len(nets)):
        for b in range(a + 1, len(nets)):
            near = m4_by_net[nets[a]].merged().sized(um(0.3)) & m4_by_net[nets[b]].merged()
            assert near.is_empty(), (nets[a], nets[b], near.bbox().to_dtype(0.001))
    for a in trunks:
        for b in trunks:
            if a < b:
                assert (trunks[a].merged().sized(um(0.5)) & trunks[b].merged()).is_empty(), (a, b)
    # wrapper Metal5 pins and labels; top-level labels of the Metal3 pins and the input pad stubs
    for n, bb in m5.items():
        top.shapes(M5).insert(db.Box(um(bb.left), um(bb.bottom), um(bb.right), um(bb.top)))
        top.shapes(ly.layer(81, 10)).insert(db.Text(n, db.Trans(um(bb.left + 3.155), um((bb.bottom + bb.top) / 2))))
    for n, bb in pins.items():
        if n.startswith("s16_an_0_"):
            continue
        top.shapes(ly.layer(42, 10)).insert(db.Text(n, db.Trans(um(bb.left + (2.24 if bb.left < 1 else 3.155)),
                                                                 um((bb.bottom + bb.top) / 2))))
    for n, y in SL.PAD0.items():
        top.shapes(ly.layer(36, 10)).insert(db.Text(n, db.Trans(um(0.12), um(y))))
    ly.write(final)
    return {n: round(r.merged().area() * 1e-6, 1) for n, r in trunks.items()}


def check_pad_stubs(final):
    """each input pad core-edge pin (Metal2, 0.38 high, at the slot's west edge) is overlapped by slot_16's Metal2 in
    the 0.24 um strip x 0 .. 0.24 over its whole height"""
    ly = db.Layout()
    ly.read(final)
    m2 = db.Region(ly.cell("slot_16").begin_shapes_rec(ly.layer(36, 0))).merged()
    res = {}
    for n, y in SL.PAD0.items():
        strip = db.Region(db.Box(0, um(y - 0.19), um(0.24), um(y + 0.19)))
        res[n] = (strip - m2).is_empty()
    return res


# LVS names: each joined group of the sheet is one net in the layout, named by its slot port where it has one; vss_3v3
# and vss_5v0 meet in the substrate (the harness joins them outside the slot too)
RN = {"en_3v3": "s16_an_1_en_3v3", "en_3v3_b": "s16_an_1_en_3v3_b", "vcm": "s16_an_0_vcm", "s16_an_1_vref": "s16_an_0_vcm",
      "vref": "s16_an_0_vref", "bg5": "en5", "bg5_b": "en5_b", "vss_3v3": "vss_5v0"}
BLOCK_CELLS = ["s16_ctrl", "pad_ref_rb", "bias_dist_pd", "oa_core_pd", "bg_core_pd"]


def subckt_line(f, cell):
    txt = open(f).read().replace("\n+", " ")
    for line in txt.splitlines():
        t = line.split()
        if t and t[0].lower() == ".subckt" and t[1] == cell:
            return [x for x in t[2:] if "=" not in x]
    raise SystemExit(f"no .subckt {cell} in {f}")


def refs(sheets, d):
    """slot_16's LVS references: the blocks' own (macros/<block>/netlist/lvs/), s2d_slot's (l2-input-pad), and the
    slot level from the sheet with the joins of RN; CDL (KLayout, through the PDK converter) and SPICE (netgen)"""
    import re
    import subprocess
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    subs = xs.read_spice(os.path.join(sheets, SHEET))
    rev = subprocess.run(["git", "-C", sheets, "rev-parse", "--short=8", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    rn = lambda n: RN.get(n, n)  # noqa: E731
    ports = list(dict.fromkeys(rn(p) for p in subs["slot_16"]["ports"]))
    s2d_ref = P.path("s2d_slot", "net")
    lines = []
    for iname, ins in subs["slot_16"]["insts"].items():
        cell = ins["cell"]
        if cell == "vsource":
            continue
        if cell in BLOCK_CELLS or cell == "s2d_slot":
            bmap = dict(zip(sheet_ports(sheets, cell), ins["nodes"]))
            if cell == "s16_ctrl":
                bmap = {p: (RN.get(n) if p in ("bg5", "bg5_b") else n) for p, n in bmap.items()}
            refp = subckt_line(s2d_ref, cell) if cell == "s2d_slot" else \
                subckt_line(os.path.join(ROOT, "macros", PB.BLOCKS[cell]["macro"], "netlist", "lvs", cell + ".spice"), cell)
            lines.append(f"{iname} {' '.join(rn(bmap[p]) for p in refp)} {cell}")
        else:
            ins2 = dict(ins, nodes=[rn(n) for n in ins["nodes"]])
            lines.append(PB.card({"join": {}}, subs, iname, ins2, "X"))
    os.makedirs(d, exist_ok=True)
    top = (f"* slot_16: slot-level LVS reference from g2-slot's sheet ({SHEET} at {rev}), written by "
           f"scripts/l2_slot/p3slotroute.py; joined nets: {RN}\n.subckt slot_16 {' '.join(ports)}\n"
           + "\n".join(lines) + "\n.ends slot_16\n")
    sp_top = os.path.join(d, "slot_16_top.spice")
    open(sp_top, "w").write(top)
    conv = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech",
                        "klayout", "tech", "lvs", "gf180_xschem_klayout_spice_convert.py")

    def convert(src, dst, calls):
        subprocess.run([sys.executable, conv, "-o", dst, src], check=True, capture_output=True)
        fixed = []
        for line in open(dst).read().splitlines():
            t = line.split()
            if t and not t[0].startswith(("*", ".", "X", "x")) and t[-1] in calls:
                line = "X" + line
            fixed.append(line)
        return "\n".join(fixed) + "\n"
    s2d_calls = set(re.findall(r"^\.subckt\s+(\S+)", open(s2d_ref).read(), re.M | re.I))
    cdl = [convert(sp_top, os.path.join(d, "slot_16_top.cdl"), set(BLOCK_CELLS) | {"s2d_slot"}),
           convert(s2d_ref, os.path.join(d, "s2d_slot.cdl"), s2d_calls)]
    spice = [top, open(s2d_ref).read()]
    for c in BLOCK_CELLS:
        base = os.path.join(ROOT, "macros", PB.BLOCKS[c]["macro"], "netlist", "lvs", c)
        cdl.insert(0, open(base + ".cdl").read())
        spice.insert(0, open(base + ".spice").read())
    out = dict(cdl=os.path.join(d, "slot_16.cdl"), spice=os.path.join(d, "slot_16.spice"), rev=rev, ports=ports)
    open(out["cdl"], "w").write("\n".join(cdl))
    open(out["spice"], "w").write("\n".join(spice))
    txt = open(out["cdl"]).read()
    i = txt.index(".subckt slot_16")                 # negative: the first MOS of the slot level (XPDV) W doubled
    m = re.compile(r"^(\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)", re.M | re.I).search(txt, i)
    neg = os.path.join(d, "slot_16_negative.cdl")
    open(neg, "w").write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    out["neg"], out["neg_dev"] = neg, m.group(1).split()[0]
    return out


def check(sheets):
    import shutil
    import subprocess
    sys.path.insert(0, PB.CHECKS)
    import l1_checks
    import relayout_prims as RP
    gds = os.path.join(OUT, "slot_16.gds")
    r = refs(sheets, os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs"))
    vd = os.path.join(ROOT, "macros", "slot_16", "verification", "layout")
    shutil.rmtree(vd, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, "slot_16", os.path.join(vd, "drc"))
    print(f"slot_16: KLayout DRC {n} {per or ''}", flush=True)
    ok, log = l1_checks.lvs(gds, "slot_16", r["cdl"], os.path.join(vd, "lvs"))
    print(f"slot_16: KLayout LVS {'match' if ok else 'MISMATCH'}", flush=True)
    nok, nlog = l1_checks.lvs(gds, "slot_16", r["neg"], os.path.join(vd, "lvs_negative"))
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, "slot_16", r["spice"], os.path.join(vd, "magic"))
    lu = subprocess.run([sys.executable, os.path.join(HERE, "lu_check.py"), "--per-well", gds], capture_output=True,
                        text=True).stdout.strip()
    rd = os.path.join(OUT, "render")
    os.makedirs(rd, exist_ok=True)
    RP.draw(gds, os.path.join(rd, "slot_16.png"), top_labels_only=True)
    RP.draw(gds, os.path.join(rd, "slot_16_west.png"), [0.0, 0.0, 380.0, 412.71])
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    res = dict(block="slot_16", sheets_commit=r["rev"], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok,
               lvs_log=rel(log), negative=dict(changed=r["neg_dev"], fails=not nok, log=rel(nlog)), magic_drc=mn,
               netgen=mok, magic_report=rel(mrpt), netgen_report=rel(mout), lu_check=lu, pad_stubs=check_pad_stubs(gds),
               primitives=json.load(open(os.path.join(P.CACHE, "provenance.json"))))
    with open(os.path.join(vd, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"slot_16: KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}; negative "
          f"{'fails as expected' if not nok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'}",
          flush=True)
    print(lu, flush=True)
    return res


if __name__ == "__main__":
    sheets = sys.argv[1]
    what = sys.argv[2] if len(sys.argv) > 2 else "route"
    if what == "refs":
        print(refs(sheets, os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs")))
    if what in ("check",):
        check(sheets)
    if what in ("route", "all"):
        route(sheets)
    if what in ("supplies", "all"):
        tr = supplies(os.path.join(OUT, "slot_16_routed.gds"), os.path.join(OUT, "slot_16.gds"))
        print("Metal5 trunks (um2):", tr)
        print("pad stub overlap:", check_pad_stubs(os.path.join(OUT, "slot_16.gds")))
