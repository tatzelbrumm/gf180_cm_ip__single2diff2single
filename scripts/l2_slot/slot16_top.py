#!/usr/bin/env python3
"""RETIRED 3 Dec 2026 (coordinator): the flat slot assembly of 1..2 Dec (art box, s16_core / s16_bg, the flat control
row). The phase 3 flow is p3slot.py (floorplan) and p3slotroute.py (assembly, routing, checks); see
docs/migration/l2-slot/SUMMARY.md and SLOT_16.md. build() stops at once; the module stays only as history (its
constants and helpers are not used by the phase 3 flow; the slot frame's path is in slot_frame.py).

slot_16 with the art and the slot circuits (session l2-slot).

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
from slot_frame import SLOT16  # noqa: E402,F401  (the frame's path, shared with the phase 3 flow)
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
# pad pins on the west edge (Metal3, x 0 .. 6.24, 0.38 um high), y of the centre line. s16_an_0: the real input pad
# (claude/h-harness SUMMARY 2026-12-02 04:30: slot y = 332.355 - pad x; corrected 2026-12-02 from 332.37 by h-harness run 7, its wrapper's labels at
# claude/h-harness c35f07d handoff/gf180_cm_slot16, from its harness LEF); s16_an_1: the dummy
# positions of slot16_wrapper (output pad pins not final yet). Change a value here to move a pin.
PAD_PINS = {
    "s16_an_0_iref": 251.385, "s16_an_0_vcm": 252.705, "s16_an_0_en_3v3": 254.025, "s16_an_0_outp": 255.345,
    "s16_an_0_outn": 256.005, "s16_an_0_en_3v3_b": 256.665, "s16_an_0_vref": 335.315,
    "s16_an_1_vinp": 142.165, "s16_an_1_vinn": 137.165, "s16_an_1_vref": 132.165, "s16_an_1_iref": 127.165,
    "s16_an_1_en_3v3": 122.165, "s16_an_1_en_3v3_b": 117.165,
}
PIN_W = 6.24
# bypass capacitors of the replica outputs (pad_ref_rb's bypass_rb), below the box's west part: cell, origin, net,
# gate pin x in the cell (the Metal2 bar on the top edge); origins put the pin on a column of the slot grid
CAPS = {"CBR": ("capb_vref", (269.93, 136.23), "vref_rb", 21.22), "CBM": ("capb_vcm", (315.13, 148.23), "vcm_rb", 15.22)}
# core port -> target, routed at slot level: a pad pin (name) or a capacitor's gate bar ("m2", x, top edge y)
TOP_NETS = {"iout1": "s16_an_0_iref", "iout2": "s16_an_1_iref",
            "vref_rb": ("m2", 269.93 + 21.22, 136.23 + 41.77), "vcm_rb": ("m2", 315.13 + 15.22, 148.23 + 29.77)}
ALOISIUS = (70.0, 103.2, 207.3, 310.0)
# bus resistors RB0..RB3 (cell l2s_rbus, 15.4 x 55.4 um) next to the analog_bus pins, rotated by 270 degrees: its
# analog_bus<k> pins face east, its slot-side pins (bus0_i, bus1_i, vcm, vref) face west, toward the control row
RBUS_T = (1199.6, 207.4)
BUS_PINS = {"analog_bus0": 204.80, "analog_bus1": 201.405, "analog_bus2": 198.015, "analog_bus3": 194.625}   # 5 nm grid
BUS_JOG_X = {"analog_bus0": 1258.0, "analog_bus1": 1262.0, "analog_bus2": 1262.0, "analog_bus3": 1258.0}
TOP_Y = (92.15, 330.0)
# control row (s16_ctrl, scripts/l2_slot/s16_ctrl.py) in the free band along the slot's bottom edge, its grid on the
# slot grid (columns 0.65 + 0.7 i, rows 0.45 + 0.7 j); slot-level nets: scripts/l2_slot/slot_route.py
CTRL = os.path.join(ROOT, "macros", "s16_ctrl", "layout", "klayout")
CTRL_ORIGIN = (8.7, 11.3)
CTRL_SIZE = (1180.0, 88.0)
CAP_H = {"CBR": 41.77, "CBM": 29.77}      # top edge of each capacitor's gate bar above its origin
CHANNEL_VDD_Y = None                       # set by build(): y of the vdd landing in the channel
# wrapper pins joined in metal to another one (the deck merges their labels into one pin): pin -> the name kept
# (g2-slot slot_16.spice: Vse0/1, Vseb0/1, Vsv1 vcm s16_an_1_vref); vss_3v3 joins vss_5v0 through the substrate
JOINED = {"s16_an_1_en_3v3": "s16_an_0_en_3v3", "s16_an_1_en_3v3_b": "s16_an_0_en_3v3_b",
          "s16_an_1_vref": "s16_an_0_vcm", "vss_3v3": "vss_5v0"}
# slot-level nfets of g2-slot's slot_16.spice (cells made by extra_prims.py): XPDV / XPDR (l2s_pd, ring on vss_5v0,
# tied to the Metal4 vss strip of the control row) and XDO0..11 (l2s_do, gate vdd_3v3, ring = source on vss_3v3,
# tied to the vss_3v3 Metal5 pin by a Metal5 strap); origin of each cell in slot_16
SLOT_CELLS = {"PD": ("l2s_pd", (696.0, 140.0)), "DO": ("l2s_do", (1225.0, 120.0))}
VSS3_PIN = (1269.94, 113.405, 1274.25, 143.405)


def write_ref():
    """s16_analog reference: s16_core and s16_bg, joined by the shared nets."""
    src = os.path.join(ROOT, "macros", "{0}", "netlist", "source", "{0}.{1}")
    core_p = ["vdd", "vss", "vref_rb", "ivcm", "vcm_rb", "en5", "en5_b", "iout1", "iout2", "d0", "d1", "d2", "vpcl",
              "vpc_bg", "vpg_bg", "selbg", "selbg_b", "oa5", "oa5_b", "bg5"]
    bg_p = ["vdd", "vss", "d0", "d1", "d2", "vpcl", "vpc_bg", "vpg_bg", "ivcm", "bg5_b"]
    ports = [p for p in core_p if p not in SHARED or p == "vdd"] + ["bg5_b"]
    d = os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs")      # LVS references; netlist/source is g2-slot's design
    os.makedirs(d, exist_ok=True)
    for ext in ("cdl", "spice"):
        txt = "* s16_analog = s16_core + s16_bg + channel (session l2-slot, scripts/l2_slot/slot16_top.py)\n"
        for blk in ("s16_core", "s16_bg"):
            txt += "".join(l for l in open(src.format(blk, ext)) if not l.startswith("*"))
        txt += f".subckt s16_analog {' '.join(ports)}\nXc {' '.join(core_p)} s16_core\nXb {' '.join(bg_p)} s16_bg\n"
        txt += ".ends s16_analog\n"
        open(os.path.join(d, f"s16_analog.{ext}"), "w").write(txt)
        # slot_16: the 63 wrapper pins; so far only the supplies reach s16_analog, its other ports are internal nets
        pins = [p for p in wrapper_pins() if p not in JOINED]
        conn = {"vdd": "vdd_5v0", "vss": "vss_5v0", **{k: v for k, v in TOP_NETS.items() if isinstance(v, str)},
                "bg5": "n_en5", "bg5_b": "n_en5_b", "selbg": "n_bs5", "selbg_b": "n_bs5_b"}
        top_txt = f"Xa {' '.join(conn.get(p, 'n_' + p) for p in ports)} s16_analog\n"
        rb = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims", "l2s_rbus." + ext)
        txt += "".join(l for l in open(rb) if not l.startswith("*"))
        top_txt += ("Xrb analog_bus0 n_bus0 analog_bus1 n_bus1 analog_bus2 s16_an_0_vcm analog_bus3 s16_an_0_vref "
                    "vss_5v0 l2s_rbus\n")
        # control row: g2-slot's s16_ctrl at glue-cell level (scripts/l2_slot/s16_ctrl.py), ports -> slot nets
        cl = open(os.path.join(ROOT, "macros", "s16_ctrl", "netlist", "lvs", "s16_ctrl_cells.spice")).read()
        txt += "".join(l + "\n" for l in cl.splitlines() if not l.startswith("*"))
        cports = next(l.split()[2:] for l in cl.splitlines() if l.startswith(".subckt s16_ctrl "))
        cconn = {"vdd3": "vdd_3v3", "vdd5": "vdd_5v0", "vss": "vss_5v0", "enable": "enable",
                 **{f"d{k}": f"dig_in[{k}]" for k in range(7)},
                 "en_3v3": "s16_an_0_en_3v3", "en_3v3_b": "s16_an_0_en_3v3_b", "outp": "s16_an_0_outp",
                 "outn": "s16_an_0_outn", "vinp": "s16_an_1_vinp", "vinn": "s16_an_1_vinn",
                 "vcm_pad": "s16_an_0_vcm", "vref_pad": "s16_an_0_vref"}
        top_txt += f"Xctrl {' '.join(cconn.get(p, 'n_' + p) for p in cports)} s16_ctrl\n"
        # slot-level nfets (g2-slot slot_16.spice XPDV / XPDR, XDO0..11); vss_3v3 is vss_5v0 here (JOINED)
        pdir = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims")
        for cell in ("l2s_pd", "l2s_do"):
            txt += "".join(l for l in open(os.path.join(pdir, cell + ".cdl")) if not l.startswith("*"))
        top_txt += "Xpd s16_an_0_vcm s16_an_0_vref n_en5_b vss_5v0 l2s_pd\n"
        top_txt += ("Xdo " + " ".join(f"dig_out[{k}]" for k in range(6)) + " vdd_3v3 "
                    + " ".join(f"dig_out[{k}]" for k in range(6, 12)) + " vss_5v0 l2s_do\n")
        for name, (cell, _, net, _) in CAPS.items():
            w = {"capb_vref": 36, "capb_vcm": 24}[cell]
            top_txt += (f"C{name} n_{net} vss_5v0 cap_nmos_06v0_b W={w}u L={w}u\n" if ext == "cdl" else
                        f"X{name} n_{net} vss_5v0 cap_nmos_06v0_b c_width={w}u c_length={w}u\n")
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
                     "ppolyf", "pnp", "cap_", "diode")))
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


def place_rbus(ly, top):
    """RB0..RB3 at RBUS_T (rotation 270), each analog_bus<k> pin of the cell joined to the wrapper's pin on Metal3:
    Via2 on the cell's Metal2 pin, then east, a vertical jog at BUS_JOG_X, east into the wrapper pin."""
    rb = load(os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims", "l2s_rbus.gds"), ly)
    tr = db.Trans(db.Trans.R270, um(RBUS_T[0]), um(RBUS_T[1]))
    top.insert(db.CellInstArray(rb.cell_index(), tr))
    m3, v2 = ly.layer(42, 0), ly.layer(38, 0)
    xs = {"analog_bus0": 5.6, "analog_bus1": 7.0, "analog_bus2": 8.4, "analog_bus3": 9.8}   # pin x in the cell
    h = 0.2
    for n, xc in xs.items():
        yr = RBUS_T[1] - xc                         # (x, y) -> (y, -x) then translated
        xr = RBUS_T[0] + 55.4 - 0.6                 # on the pin stub, 0.6 um inside the cell's east edge
        yb, xj = BUS_PINS[n], BUS_JOG_X[n]
        top.shapes(v2).insert(db.Box(um(xr - 0.13), um(yr - 0.13), um(xr + 0.13), um(yr + 0.13)))
        r = db.Region()
        r.insert(db.Box(um(xr - h), um(yr - h), um(xj + h), um(yr + h)))
        r.insert(db.Box(um(xj - h), um(min(yr, yb) - h), um(xj + h), um(max(yr, yb) + h)))
        r.insert(db.Box(um(xj - h), um(yb - h), um(1270.5), um(yb + h)))
        top.shapes(m3).insert(r.merged())
    # the cell's substrate ring to vss_5v0 in metal: Via1-Via3 stacks on its west-facing bar (slot y 206.6 after the
    # rotation), a Metal4 bar along it and Metal4 up to the vss_5v0 strap (crossing the vdd_5v0 strap below it), Via4
    yr = RBUS_T[1] - 0.8
    xs4 = (1210.0, 1230.0)
    for x in xs4:
        for lay, hh in ((36, 0.2), (42, 0.2)):
            top.shapes(ly.layer(lay, 0)).insert(db.Box(um(x - hh), um(yr - hh), um(x + hh), um(yr + hh)))
        for lay in (35, 38, 40):
            top.shapes(ly.layer(lay, 0)).insert(db.Box(um(x - 0.13), um(yr - 0.13), um(x + 0.13), um(yr + 0.13)))
    m4 = db.Region()
    m4.insert(db.Box(um(xs4[0] - 0.5), um(yr - 0.5), um(xs4[1] + 0.5), um(yr + 0.5)))
    m4.insert(db.Box(um(xs4[1] - 0.5), um(yr - 0.5), um(xs4[1] + 0.5), um(VSS_STRAP_Y[1] - 1.0)))
    top.shapes(ly.layer(46, 0)).insert(m4.merged())
    yv = VSS_STRAP_Y[1] - 2.0
    top.shapes(ly.layer(41, 0)).insert(db.Box(um(xs4[1] - 0.13), um(yv - 0.13), um(xs4[1] + 0.13), um(yv + 0.13)))


def repin(ly, top):
    """Move the west-edge pad pins (Metal3 rectangle + 42/10 label) of slot_16 to PAD_PINS."""
    m3, lab = ly.layer(42, 0), ly.layer(42, 10)
    for sh in list(top.shapes(lab).each()):
        n = sh.text_string
        if n not in PAD_PINS:
            continue
        y_old = sh.text.y * DBU
        for b in list(top.shapes(m3).each()):
            bb = b.bbox()
            if bb.left == 0 and bb.bottom * DBU <= y_old <= bb.top * DBU:
                top.shapes(m3).erase(b)
        top.shapes(lab).erase(sh)
    for n, y in PAD_PINS.items():
        top.shapes(m3).insert(db.Box(0, um(y - 0.19), um(PIN_W), um(y + 0.19)))
        top.shapes(lab).insert(db.Text(n, db.Trans(um(2.24), um(y))))


def sn(v):
    """snap to the 5 nm manufacturing grid"""
    return round(round(v / 0.005) * 0.005, 3)


def place_caps(ly, top):
    """The bypass capacitors, each with its ring (vss) strapped to the shield: Via1-Via3 stacks on the ring's side bars,
    Metal4 straps up to the shield's bottom edge (outside the box, abutting it)."""
    boxes = []
    for name, (cell, (x, y), net, px) in CAPS.items():
        src = db.Layout()
        src.read(os.path.join(ROOT, "scripts", "l2_slot", ".cache", cell + ".gds"))
        bb = src.top_cell().dbbox()
        c = load(os.path.join(ROOT, "scripts", "l2_slot", ".cache", cell + ".gds"), ly)
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(um(x), um(y))))
        boxes.append((x, y, x + bb.width(), y + bb.height()))
        for xb in (x + 0.8, x + bb.width() - 0.8):            # centre lines of the ring's side bars
            for yb in (sn(y + bb.height() * 0.3), sn(y + bb.height() * 0.6)):
                for lay, hh in ((36, 0.2), (42, 0.2)):
                    top.shapes(ly.layer(lay, 0)).insert(db.Box(um(xb - hh), um(yb - hh), um(xb + hh), um(yb + hh)))
                for lay in (35, 38, 40):
                    top.shapes(ly.layer(lay, 0)).insert(db.Box(um(xb - 0.13), um(yb - 0.13), um(xb + 0.13),
                                                              um(yb + 0.13)))
            top.shapes(ly.layer(46, 0)).insert(db.Box(um(xb - 0.5), um(sn(y + bb.height() * 0.3) - 0.5), um(xb + 0.5),
                                                      um(BOX[1])))
    return boxes


def place_slot_cells(ly, top):
    """l2s_pd and l2s_do at SLOT_CELLS; Via1..Via3 stacks on each ring's bottom bar (below the cells' Metal2 pin bars);
    PD: Metal4 west to the control row's vss strip (vss_5v0); DO: Metal4 pads, Via4 and a Metal5 strap east into the
    vss_3v3 pin. Returns {key: (cell layout, origin)}."""
    out = {}
    pdir = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims")
    for key, (cell, (x0, y0)) in SLOT_CELLS.items():
        c = load(os.path.join(pdir, cell + ".gds"), ly)
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(um(x0), um(y0))))
        ring = db.Region(c.begin_shapes_rec(ly.layer(34, 0))).merged()
        bb = c.bbox().to_dtype(DBU)
        yb = y0 + 0.6                                   # ring bottom bar centre (ring 0.4 .. 0.8 above the origin)
        xs = [x0 + 1.5, x0 + bb.width() - 1.5]
        for x in xs:
            for lay, hh in ((36, 0.2), (42, 0.2), (46, 0.3)):
                top.shapes(ly.layer(lay, 0)).insert(db.Box(um(x - hh), um(yb - hh), um(x + hh), um(yb + hh)))
            for lay in (35, 38, 40):
                top.shapes(ly.layer(lay, 0)).insert(db.Box(um(x - 0.13), um(yb - 0.13), um(x + 0.13), um(yb + 0.13)))
        if key == "PD":
            top.shapes(ly.layer(46, 0)).insert(db.Box(um(694.0), um(yb - 0.3), um(xs[-1] + 0.3), um(yb + 0.3)))
        else:
            for x in xs:
                top.shapes(ly.layer(41, 0)).insert(db.Box(um(x - 0.13), um(yb - 0.13), um(x + 0.13), um(yb + 0.13)))
            top.shapes(ly.layer(81, 0)).insert(db.Box(um(xs[0] - 0.5), um(yb - 0.7), um(VSS3_PIN[2]), um(yb + 0.7)))
            assert VSS3_PIN[1] + 0.7 <= yb <= VSS3_PIN[3] - 0.7
        out[key] = (c, (x0, y0))
    return out


def load(path, ly):
    src = db.Layout()
    src.read(path)
    c = ly.create_cell(src.top_cell().name)
    c.copy_tree(src.top_cell())
    return c


RETIRED = ("retired 3 Dec: flat slot assembly; phase 3 flow is p3slot.py / p3slotroute.py, "
           "see docs/migration/l2-slot/SUMMARY.md")


def build(first=()):
    raise SystemExit(RETIRED)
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
    order = [n for n in first if n in names] + [n for n in order if n not in first]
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
    repin(ly, top)
    cap_boxes = place_caps(ly, top)
    place_rbus(ly, top)
    slot_cells = place_slot_cells(ly, top)
    ctrl = load(os.path.join(CTRL, "s16_ctrl.gds"), ly)
    top.insert(db.CellInstArray(ctrl.cell_index(), db.Trans(um(CTRL_ORIGIN[0]), um(CTRL_ORIGIN[1]))))
    ctrl_ports = json.load(open(os.path.join(CTRL, "s16_ctrl_route.json")))["ports"]
    global CHANNEL_VDD_Y
    CHANNEL_VDD_Y = yv
    import slot_route
    slot_route.route_slot(sys.modules[__name__], ly, top, core_ports, bg_ports, ctrl_ports, rep, cap_boxes, first,
                          slot_cells)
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
    raise SystemExit(RETIRED)        # before write_ref(), which would overwrite the phase 3 slot_16 reference
    write_ref()
    # optional: the routing order of a previous successful run (its failed nets, latest first), saves the retries
    first = [n for n in os.environ.get("SLOT_FIRST", "").split(",") if n]
    for attempt in range(8):
        r = build(first)
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        if not r["failed"]:
            break
        first = list(dict.fromkeys(r["failed"] + first))
