#!/usr/bin/env python3
"""slot_16 with the art and the slot circuits (session l2-slot).

Starts from `final/gds/slot_16.gds` of tatzelbrumm/gf180_cm_slot16 @ 0033b25 (art cells and the 63 wrapper pins; read
only, path in SLOT16_GDS or the default below), adds
  s16_core  at the art box origin (232.0, 187.7): the circuits under papst_text, with the Metal4 shield;
  s16_bg    below the box, its grid aligned with s16_core's;
and routes the nets the two share (d0..d2, vpcl, vpc_bg, vpg_bg, ivcm, vdd) in the channel between them, outside the
box, on Metal1..Metal3 (scripts/l2_slot/router.py). Everything else of the slot (bypass, control, bus resistors, pad
nets, supplies) is not in this file yet.

Writes macros/slot_16/layout/klayout/slot_16.gds and s16_analog.gds (the two blocks and the channel only, for LVS).

    SLOT16_GDS=<path> python3 scripts/l2_slot/slot16_top.py
"""
import json
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import router as R  # noqa: E402
from router import um, DBU  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SLOT16 = os.environ.get("SLOT16_GDS", "/home/user/ext/gf180_cm_slot16/final/gds/slot_16.gds")
OUT = os.path.join(ROOT, "macros", "slot_16", "layout", "klayout")
BOX = (232.0, 187.7, 687.25, 225.05)
CORE = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout")
BG = os.path.join(ROOT, "macros", "s16_bg", "layout", "klayout")
BG_W, BG_H = 238.0, 52.0
CH = 8.4                                 # channel height between s16_bg and the box
BG_X = 232.0 + 0.7 * 310                 # 449.0: s16_bg's grid columns on s16_core's
BG_Y = BOX[1] - CH - BG_H                # 127.3
SHARED = ["d0", "d1", "d2", "vpcl", "vpc_bg", "vpg_bg", "ivcm", "vdd"]
# supplies (all outside the art box): wrapper pins on Metal5 at the east edge (slot16_wrapper)
VDD_PIN = (1269.94, 251.145, 1274.25, 352.985)
VSS_PIN = (1269.92, 368.95, 1274.25, 398.95)
SPINE = (BOX[2], 180.0, 698.0, BOX[3])          # Metal4 vss spine east of the box, abutting the shield strips
VSS_BAR_Y = (180.0, 181.5)                        # Metal4 bar in the channel from s16_bg's vss port to the spine
VSS_M5 = (689.0, 697.0)                           # Metal5 from the vss_5v0 pin down to the spine (x)
VSS_STRAP_Y = (372.0, 380.0)
VDD_M5 = (700.5, 707.8)                           # Metal5 from the vdd_5v0 pin down to the channel (x)
VDD_STRAP_Y = (255.0, 262.0)
SUP_X1 = 712.0                                    # the channel grid reaches the vdd landing


def write_ref():
    """s16_analog reference: s16_core and s16_bg, joined by the shared nets."""
    src = os.path.join(ROOT, "macros", "{0}", "netlist", "source", "{0}.{1}")
    core_p = ["vdd", "vss", "vref_rb", "ivcm", "vcm_rb", "en5", "en5_b", "iout1", "iout2", "d0", "d1", "d2", "vpcl",
              "vpc_bg", "vpg_bg", "selbg", "selbg_b", "oa5", "oa5_b", "bg5"]
    bg_p = ["vdd", "vss", "d0", "d1", "d2", "vpcl", "vpc_bg", "vpg_bg", "ivcm", "bg5_b"]
    ports = [p for p in core_p if p not in SHARED or p == "vdd"] + ["bg5_b"]
    d = os.path.join(ROOT, "macros", "slot_16", "netlist", "source")
    os.makedirs(d, exist_ok=True)
    for ext in ("cdl", "spice"):
        txt = "* s16_analog = s16_core + s16_bg + channel (session l2-slot, scripts/l2_slot/slot16_top.py)\n"
        for blk in ("s16_core", "s16_bg"):
            txt += "".join(l for l in open(src.format(blk, ext)) if not l.startswith("*"))
        txt += f".subckt s16_analog {' '.join(ports)}\nXc {' '.join(core_p)} s16_core\nXb {' '.join(bg_p)} s16_bg\n"
        txt += ".ends s16_analog\n"
        open(os.path.join(d, f"s16_analog.{ext}"), "w").write(txt)
        # slot_16: the 63 wrapper pins; so far only the supplies reach s16_analog, its other ports are internal nets
        pins = wrapper_pins()
        conn = {"vdd": "vdd_5v0", "vss": "vss_5v0"}
        top_txt = f"Xa {' '.join(conn.get(p, 'n_' + p) for p in ports)} s16_analog\n"
        flat = flatten(txt, top_txt)
        open(os.path.join(d, f"slot_16.{ext}"), "w").write(
            "* slot_16, flat (layout subcells without a counterpart are flattened by the deck's align)\n"
            f".subckt slot_16 {' '.join(pins)}\n" + flat + ".ends slot_16\n")


def flatten(lib, body):
    """Expand X instances of the subcircuits in `lib` (SPICE text) into their devices; nets get instance prefixes."""
    subs, cur = {}, None
    for line in lib.splitlines():
        t = line.split()
        if not t:
            continue
        if t[0].lower() == ".subckt":
            cur = t[1]
            subs[cur] = (t[2:], [])
        elif t[0].lower().startswith(".ends"):
            cur = None
        elif cur and not t[0].startswith("*"):
            subs[cur][1].append(t)

    def expand(lines, prefix, nmap):
        out = []
        for t in lines:
            name = t[0]
            # device or instance: nets are the tokens before the model / subckt name
            k = next(i for i in range(1, len(t)) if "=" in t[i] or t[i] in subs or t[i].startswith(("pfet", "nfet",
                     "ppolyf", "pnp", "cap_")))
            nets, rest = t[1:k], t[k:]
            m = [nmap.get(n, prefix + n) for n in nets]
            if name[0] in "Xx" and rest[0] in subs:
                pins, body = subs[rest[0]]
                out += expand(body, prefix + name + "/", dict(zip(pins, m)))
            else:
                out.append(" ".join([name[0] + prefix.replace("/", "_") + name[1:]] + m + rest))
        return out
    return "\n".join(expand([l.split() for l in body.splitlines() if l.strip()], "", {})) + "\n"


def wrapper_pins():
    ly = db.Layout()
    ly.read(SLOT16)
    names = []
    for lay in ((42, 10), (81, 10)):
        li = ly.find_layer(*lay)
        for sh in ly.top_cell().shapes(li).each():
            if sh.is_text() and sh.text_string not in names:
                names.append(sh.text_string)
    return names


def load(path, ly):
    src = db.Layout()
    src.read(path)
    c = ly.create_cell(src.top_cell().name)
    c.copy_tree(src.top_cell())
    return c


def build(first=()):
    ly = db.Layout()
    ly.read(SLOT16)
    top = ly.top_cell()
    assert top.name == "slot_16"
    core_ports = json.load(open(os.path.join(CORE, "s16_core_route.json")))["ports"]
    bg_ports = json.load(open(os.path.join(BG, "s16_bg_route.json")))["ports"]

    # the two blocks, in a cell of their own (s16_analog), instantiated in slot_16 at the origin
    ana = ly.create_cell("s16_analog")
    core = load(os.path.join(CORE, "s16_core.gds"), ly)
    bg = load(os.path.join(BG, "s16_bg.gds"), ly)
    ana.insert(db.CellInstArray(core.cell_index(), db.Trans(um(BOX[0]), um(BOX[1]))))
    ana.insert(db.CellInstArray(bg.cell_index(), db.Trans(um(BG_X), um(BG_Y))))

    # channel grid: columns on s16_core's grid (slot x = 232.35 + 0.7 i), rows from 0.35 below the box down
    x0, x1 = BOX[0] + 0.35, SUP_X1
    nx = int((x1 - x0) / R.P) + 1
    ytop = BOX[1] - 0.35
    ny = int((CH - 0.7) / R.P) + 1
    g = R.Grid(x0, ytop - R.P * (ny - 1), nx, ny)
    names = SHARED
    nid = {n: k + 1 for k, n in enumerate(names)}
    hp = R.PAD / 2
    metal = {0: db.Region(), 1: db.Region(), 2: db.Region()}
    vias = []
    rep = {"failed": []}
    terms = {}
    # vss of s16_bg: Metal3 up from its port stub, Via3, Metal4 bar to the spine (the shield's vss)
    xs = BG_X + bg_ports["vss"]
    ext = (xs - hp, BG_Y + BG_H, xs + hp, VSS_BAR_Y[1] + 0.06)
    g.block_box(2, *ext, -1)
    m4 = db.Region()
    ana.shapes(ly.layer(42, 0)).insert(db.Box(*[um(v) for v in ext]))
    ana.shapes(ly.layer(40, 0)).insert(db.Box(um(xs - 0.13), um(sum(VSS_BAR_Y) / 2 - 0.13), um(xs + 0.13),
                                              um(sum(VSS_BAR_Y) / 2 + 0.13)))
    m4.insert(db.Box(um(xs - hp), um(VSS_BAR_Y[0]), um(SPINE[2]), um(VSS_BAR_Y[1])))
    m4.insert(db.Box(*[um(v) for v in SPINE]))
    ana.shapes(ly.layer(46, 0)).insert(m4.merged())
    # vdd landing: a channel node east of the box, Via3 / Via4 up to the Metal5 drop from the vdd_5v0 pin
    iv = g.ci((VDD_M5[0] + VDD_M5[1]) / 2)
    jv = ny // 2
    xv, yv = g.x(iv), g.y(jv)
    for lay, h in ((42, hp), (46, hp)):
        ana.shapes(ly.layer(lay, 0)).insert(db.Box(um(xv - h), um(yv - h), um(xv + h), um(yv + h)))
    for lay in (40, 41):
        ana.shapes(ly.layer(lay, 0)).insert(db.Box(um(xv - 0.13), um(yv - 0.13), um(xv + 0.13), um(yv + 0.13)))
    g.commit(2, nid["vdd"], db.Region(db.Box(um(xv - hp), um(yv - hp), um(xv + hp), um(yv + hp))))
    # ports that leave the blocks elsewhere: their Metal3 stubs at the block edges are obstacles for the channel
    for n, x in core_ports.items():
        if n not in SHARED:
            g.block_box(2, BOX[0] + x - hp, BOX[1], BOX[0] + x + hp, BOX[1] + 0.35 + hp, -1)
    for n, x in bg_ports.items():
        if n not in SHARED:
            g.block_box(2, BG_X + x - hp, BG_Y + BG_H - 0.35 - hp, BG_X + x + hp, BG_Y + BG_H, -1)
    for n in names:
        tl = []
        xc = BOX[0] + core_ports[n]
        xb = BG_X + bg_ports[n]
        ic, ib = g.ci(xc), g.ci(xb)
        assert abs(g.x(ic) - xc) < 1e-6 and abs(g.x(ib) - xb) < 1e-6, (n, xc, xb)
        # stubs from the block edges to the channel's first / last row
        sc = db.Region(db.Box(um(xc - hp), um(g.y(ny - 1) - hp), um(xc + hp), um(BOX[1])))
        sb = db.Region(db.Box(um(xb - hp), um(BG_Y + BG_H), um(xb + hp), um(g.y(0) + hp)))
        for s in (sc, sb):
            g.commit(2, nid[n], s)
            metal[2] += s
        terms[n] = [(2, ic, ny - 1), (2, ib, 0)]
    terms["vdd"].append((2, iv, jv))
    order = sorted(names, key=lambda n: -abs(terms[n][0][1] - terms[n][1][1]))
    order = [n for n in first] + [n for n in order if n not in first]
    for n in order:
        tree = {terms[n][0]}
        for t in terms[n][1:]:
            p = g.route(nid[n], {t}, tree)
            if p is None:
                rep["failed"].append(n)
                continue
            regs, pv = g.path_geometry(p)
            for L in regs:
                if not regs[L].is_empty():
                    g.commit(L, nid[n], regs[L])
                    metal[L] += regs[L]
            vias += pv
            tree |= set(p)
    L = {k: ly.layer(*v) for k, v in R.GDS.items()}
    for Lr, nm in ((0, "M1"), (1, "M2"), (2, "M3")):
        out = db.Region()
        for n, reg in g.shapes[Lr].items():
            out += reg.merged().sized(um(0.15)).sized(-um(0.15)) | reg
        ana.shapes(L[nm]).insert(out.merged())
    for kind, x, y in set(vias):
        ana.shapes(L[kind]).insert(db.Box(um(x - 0.13), um(y - 0.13), um(x + 0.13), um(y + 0.13)))
    top.insert(db.CellInstArray(ana.cell_index(), db.Trans()))
    m5, v4 = ly.layer(81, 0), ly.layer(41, 0)
    top.shapes(m5).insert(db.Box(um(VSS_M5[0]), um(SPINE[1] + 8.0), um(VSS_M5[1]), um(VSS_STRAP_Y[1])))
    top.shapes(m5).insert(db.Box(um(VSS_M5[0]), um(VSS_STRAP_Y[0]), um(VSS_PIN[2]), um(VSS_STRAP_Y[1])))
    for k in range(12):                                # Via4 on the spine, below the Metal5 drop
        y = SPINE[1] + 9.0 + 2.5 * k
        x = (VSS_M5[0] + VSS_M5[1]) / 2
        top.shapes(v4).insert(db.Box(um(x - 0.13), um(y - 0.13), um(x + 0.13), um(y + 0.13)))
    top.shapes(m5).insert(db.Box(um(VDD_M5[0]), um(yv - 1.0), um(VDD_M5[1]), um(VDD_STRAP_Y[1])))
    top.shapes(m5).insert(db.Box(um(VDD_M5[0]), um(VDD_STRAP_Y[0]), um(VDD_PIN[2]), um(VDD_STRAP_Y[1])))
    os.makedirs(OUT, exist_ok=True)
    ly.write(os.path.join(OUT, "slot_16.gds"))
    # s16_analog alone (with its own labels: the ports of both blocks that leave it)
    la = db.Layout()
    la.dbu = ly.dbu
    a2 = la.create_cell("s16_analog")
    a2.copy_tree(ana)
    lab3 = la.layer(42, 10)
    for n, x in core_ports.items():
        if n not in SHARED or n == "vdd":
            a2.shapes(lab3).insert(db.Text(n, db.Trans(um(BOX[0] + x), um(BOX[1] + 0.2))))
    for n, x in bg_ports.items():
        if n not in SHARED:      # s16_bg's vss: joined to the shield's vss through the substrate only (no metal yet)
            a2.shapes(lab3).insert(db.Text(n, db.Trans(um(BG_X + x), um(BG_Y + BG_H - 0.2))))
    a2.shapes(la.layer(46, 10)).insert(db.Text("vss", db.Trans(um(BOX[2] - 2.0), um(BOX[1] + 9.0))))
    la.write(os.path.join(OUT, "s16_analog.gds"))
    rep["bg_origin"] = [BG_X, BG_Y]
    json.dump(rep, open(os.path.join(OUT, "slot_16_route.json"), "w"), indent=1)
    return rep


if __name__ == "__main__":
    write_ref()
    first = []
    for attempt in range(8):
        r = build(first)
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        if not r["failed"]:
            break
        first = list(dict.fromkeys(r["failed"] + first))
