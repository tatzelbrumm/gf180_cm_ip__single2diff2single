# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Drawing core of the PMOS primitives of session l1-pmos-arrays (polarity-parametric), gf180mcuD, 6 V devices.

Written before the shared library `gf180prim` (session g1-klayout-flow) was published; it is this session's own
module, used by pmos_arrays.py. Polarity is a parameter (`pol` = 'p' or 'n'). Pure klayout.db, no GUI. Everything is drawn directly (no PDK PCells), so that fingers, dummies, straps and guard
rings can be shared or opened by the integration sessions. Coordinates are in um and snapped to the 5 nm grid.

Building blocks:
  Geo            layout/cell wrapper: box(), label(), contact/via arrays, transform stack
  fingers()      one multi-finger device: COMP, gates (with end caps), S/D contacts and Metal1 strips, implant
  tap_ring()     a closed tap ring (n+ in n-well for PMOS, p+ substrate for NMOS) with contacts and Metal1
  RULES          the 6 V (MV) design rules used, from the PDK DRC deck rule_decks/*.rb

Layer numbers: PDK libs.tech/klayout/tech/pymacros/cells/layers_def.py.
"""
import math

try:
    import pya as kdb          # inside the KLayout application
except ImportError:
    import klayout.db as kdb   # standalone Python module

GRID = 0.005

LAYERS = {
    "comp": (22, 0), "nwell": (21, 0), "dualgate": (55, 0), "poly": (30, 0), "pplus": (31, 0), "nplus": (32, 0),
    "contact": (33, 0), "m1": (34, 0), "via1": (35, 0), "m2": (36, 0), "via2": (38, 0), "m3": (42, 0),
    "m1_label": (34, 10), "m2_label": (36, 10), "m3_label": (42, 10), "poly_label": (30, 10),
}

# 6 V (MV) rules, PDK deck gf180mcuD (rule names in comments). Values are the ones used, some above the minimum.
RULES = dict(
    co=0.22,            # CO.1 contact size
    co_pitch=0.50,      # CO.2b: 0.28 space in arrays of 4x4 or more; used everywhere
    co_enc=0.07,        # CO.3 / CO.4: poly / COMP overlap of contact
    co_gate=0.15,       # CO.7 COMP contact to gate
    sd_end=0.44,        # end S/D length: co_enc + co + co_gate
    sd_mid=0.52,        # S/D length between two gates: 2 co_gate + co
    endcap=0.22,        # PL.4 poly end cap beyond COMP
    poly_comp=0.30,     # PL.5a/b_MV field poly to COMP / guard ring
    poly_sp=0.24,       # PL.3a
    m1_w=0.23, m1_sp=0.23, m1_enc=0.06,      # M1.1, M1.2a, CO.6a
    m2_w=0.28, m2_sp=0.28,                   # M2.1, M2.2a
    via=0.26, via_sp=0.26, via_enc=0.06,     # V1.1, V1.2a, V1.3c/V1.4b end of line
    comp_sp=0.36,       # DF.3a_MV
    imp_enc=0.16,       # PP/NP extension beyond COMP
    imp_gate=0.23,      # PP.5a / NP.5a overlap of gate (beyond the COMP edge along the gate)
    nw_enc_p=0.60,      # DF.4c_MV nwell overlap of PCOMP
    nw_enc_n=0.16,      # DF.4d_MV nwell overlap of NCOMP
    nw_sp=1.70,         # NW.2b_MV nwell space, different potential
    nw_ncomp=0.60,      # DF.16_MV nwell to NCOMP outside
    dg_enc=0.40,        # DV.6 (0.24 COMP), DV.8 (0.4 poly)
    ring_w=0.36,        # tap ring COMP width: contact + 2 co_enc
    ring_gap=0.40,      # device COMP to tap ring COMP (DF.3a_MV 0.36, plus implant room)
)
R = RULES


def snap(v):
    return round(round(v / GRID) * GRID, 3)


def snap_dn(v):
    return round(math.floor(v / GRID + 1e-6) * GRID, 3)


def positions(a, b, size, pitch, enc):
    """Start coordinates of the largest centred row of cuts of `size` at `pitch` inside [a + enc, b - enc]."""
    length = b - a - 2 * enc
    if length < size - 1e-9:
        return []
    n = int((length - size) / pitch + 1e-9) + 1
    span = (n - 1) * pitch + size
    start = a + enc + snap_dn((length - span) / 2)
    return [round(start + i * pitch, 3) for i in range(n)]


class Geo:
    """Shapes into one cell, in um, through an optional transformation (DCplxTrans)."""

    def __init__(self, layout, cell):
        self.ly, self.cell = layout, cell
        self.li = {k: layout.layer(*v) for k, v in LAYERS.items()}
        self.t = kdb.DCplxTrans()

    def box(self, lay, x1, y1, x2, y2):
        b = kdb.DBox(snap(min(x1, x2)), snap(min(y1, y2)), snap(max(x1, x2)), snap(max(y1, y2)))
        b = b.transformed(self.t)
        self.cell.shapes(self.li[lay]).insert(b)
        return b

    def label(self, lay, text, x, y):
        p = self.t * kdb.DPoint(snap(x), snap(y))
        self.cell.shapes(self.li[lay]).insert(kdb.DText(text, kdb.DTrans(p.x, p.y)))

    def cuts(self, lay, x1, y1, x2, y2, size, pitch, enc_x, enc_y=None, max_x=None, max_y=None):
        """Fill [x1,x2] x [y1,y2] with square cuts (contacts or vias), centred; returns the count."""
        enc_y = enc_x if enc_y is None else enc_y
        xs = positions(x1, x2, size, pitch, enc_x)
        ys = positions(y1, y2, size, pitch, enc_y)
        if max_x and len(xs) > max_x:
            xs = positions(x1, x1 + (max_x - 1) * pitch + size + 2 * enc_x, size, pitch, enc_x)
            off = snap_dn(((x2 - x1) - ((max_x - 1) * pitch + size + 2 * enc_x)) / 2)
            xs = [round(x + off, 3) for x in xs]
        if max_y and len(ys) > max_y:
            ys = positions(y1, y1 + (max_y - 1) * pitch + size + 2 * enc_y, size, pitch, enc_y)
            off = snap_dn(((y2 - y1) - ((max_y - 1) * pitch + size + 2 * enc_y)) / 2)
            ys = [round(y + off, 3) for y in ys]
        for x in xs:
            for y in ys:
                self.box(lay, x, y, x + size, y + size)
        return len(xs) * len(ys)

    def contacts(self, x1, y1, x2, y2, enc=None, enc_y=None):
        e = R["co_enc"] if enc is None else enc
        return self.cuts("contact", x1, y1, x2, y2, R["co"], R["co_pitch"], e, enc_y)

    def vias(self, x1, y1, x2, y2, enc=None, enc_y=None, max_x=3, max_y=None):
        """Via1 array; at most 3 columns by default so that the 4x4 array rule (V1.2b) never applies."""
        e = R["via_enc"] if enc is None else enc
        return self.cuts("via1", x1, y1, x2, y2, R["via"], R["via"] + R["via_sp"], e, enc_y, max_x, max_y)

    def via_at(self, x, y, m1=True, m2=True, w1=0.38, h1=0.38, w2=0.38, h2=0.38):
        """One Via1 centred at (x, y), with Metal1 / Metal2 landing pads."""
        v = R["via"] / 2
        self.box("via1", x - v, y - v, x + v, y + v)
        if m1:
            self.box("m1", x - w1 / 2, y - h1 / 2, x + w1 / 2, y + h1 / 2)
        if m2:
            self.box("m2", x - w2 / 2, y - h2 / 2, x + w2 / 2, y + h2 / 2)


def fingers(g, x0, y0, wf, l, nf, pol="p", orient="v", sd_m1=True, implant=True):
    """One device of `nf` fingers, each `wf` wide and `l` long, COMP lower left corner at (x0, y0).

    orient 'v': gates vertical, current along x; 'h': gates horizontal, current along y (the drawing is transposed).
    Local coordinates: u along the current (across the gates), v along the finger width. S/D regions alternate,
    starting with S at u = 0 (S D S D ... for even nf, the last one S; for odd nf the last one D).
    Draws COMP, gates with end caps (v from -endcap to wf + endcap), the S/D contacts and, if `sd_m1`, Metal1 strips
    over the S/D regions (0.38 wide, over the full COMP width), and the implant over the device.
    Returns a dict with, in absolute coordinates of the cell: 'comp' (x1,y1,x2,y2), 'gates' [(u1,u2)], 'sd' [(u1,u2)],
    'sd_c' [u centre], 'kind' ['s'|'d'], all u/v lists also as absolute 'x' or 'y' depending on orient.
    """
    lu = []
    u = 0.0
    sd, gates = [], []
    for i in range(nf + 1):
        ln = R["sd_end"] if i in (0, nf) else R["sd_mid"]
        sd.append((round(u, 3), round(u + ln, 3)))
        u += ln
        if i < nf:
            gates.append((round(u, 3), round(u + l, 3)))
            u += l
    lu = round(u, 3)

    def B(lay, u1, v1, u2, v2):
        if orient == "v":
            return g.box(lay, x0 + u1, y0 + v1, x0 + u2, y0 + v2)
        return g.box(lay, x0 + v1, y0 + u1, x0 + v2, y0 + u2)

    B("comp", 0, 0, lu, wf)
    for (a, b) in gates:
        B("poly", a, -R["endcap"], b, wf + R["endcap"])
    sd_c = []
    for i, (a, b) in enumerate(sd):
        # contact column: R["co_gate"] from the gate (CO.7), i.e. centred between gates, off-centre at the ends
        if i == 0:
            c = round(b - R["co_gate"] - R["co"] / 2, 3)
        elif i == nf:
            c = round(a + R["co_gate"] + R["co"] / 2, 3)
        else:
            c = round((a + b) / 2, 3)
        sd_c.append(c)
        cu = c - R["co"] / 2
        for vv in positions(0, wf, R["co"], R["co_pitch"], R["co_enc"]):
            B("contact", cu, vv, cu + R["co"], vv + R["co"])
        if sd_m1:
            B("m1", c - 0.19, 0, c + 0.19, wf)
    if implant:
        B("pplus" if pol == "p" else "nplus", -R["imp_enc"], -R["imp_gate"], lu + R["imp_enc"], wf + R["imp_gate"])
    off = x0 if orient == "v" else y0
    voff = y0 if orient == "v" else x0
    return dict(
        lu=lu, wf=wf, orient=orient,
        comp=(x0, y0, x0 + (lu if orient == "v" else wf), y0 + (wf if orient == "v" else lu)),
        gates=[(round(off + a, 3), round(off + b, 3)) for a, b in gates],
        sd=[(round(off + a, 3), round(off + b, 3)) for a, b in sd],
        sd_c=[round(off + c, 3) for c in sd_c],
        kind=["s" if i % 2 == 0 else "d" for i in range(nf + 1)],
        v0=voff, v1=voff + wf,
    )


def tap_ring(g, x1, y1, x2, y2, pol="p", w=None, m1=True, implant=True, well=True, rows=1, open_=None, rows_lr=None):
    """Closed tap ring whose inner edge is the box (x1,y1)-(x2,y2).

    rows: contact rows across the ring (owner, 2026-12-03: a second row where LU.7 stays below 3 %); the default
    width is then ring_w + (rows - 1) * co_pitch (0.36 um for one row, 0.86 um for two).

    pol 'p' (ring around PMOS): n+ COMP in n-well, the well covering the ring by nw_enc_n (the n-well of the
    devices inside is drawn by this call too if `well`). pol 'n' (ring around NMOS): p+ substrate tap.
    Contacts along every side at co_pitch, Metal1 over the full ring. Returns the outer box.

    open_: {side: edge} with side "W" or "E" (task R, owner 8 Dec: two cells whose gate bars continue across their
    common edge). That ring side is left out; the bottom and top sides' Metal1, their implant and the n-well run to
    the x coordinate `edge` (the cell's outline there), their COMP and contacts stop 0.18 um short of it (n-well
    enclosure DF.4d 0.16 in the cell alone; 0.36 between the two cells' COMP ends, DF.3a, when abutted), so that the
    neighbour's open side closes the ring in Metal1.
    """
    w = (R["ring_w"] + (rows - 1) * R["co_pitch"]) if w is None else w
    rows_lr = rows if rows_lr is None else rows_lr             # P8b (owner, 8 Dec): rows on the left / right sides
    wl = R["ring_w"] + (rows_lr - 1) * R["co_pitch"] if rows_lr != rows else w
    open_ = dict(open_ or {})
    assert set(open_) <= {"W", "E"}, open_
    X1, Y1, X2, Y2 = x1 - wl, y1 - w, x2 + wl, y2 + w
    XL, XR = open_.get("W", X1), open_.get("E", X2)            # extent of the bottom / top sides (Metal1)
    CL = round(XL + 0.18, 3) if "W" in open_ else X1           # extent of their COMP
    CR = round(XR - 0.18, 3) if "E" in open_ else X2
    for (a, b, c, d) in [(XL, Y1, XR, y1), (XL, y2, XR, Y2)]:
        g.box("comp", CL, b, CR, d)
        if m1:
            g.box("m1", a, b, c, d)
    sides = []
    if "W" not in open_:
        sides.append((X1, y1, x1, y2))
    if "E" not in open_:
        sides.append((x2, y1, X2, y2))
    for s in sides:
        g.box("comp", *s)
        if m1:
            g.box("m1", *s)
    # contacts: full rows on the bottom and top sides, columns on the left and right sides between them
    co, p, e = R["co"], R["co_pitch"], R["co_enc"]
    off = [(w - co) / 2] if rows == 1 else [e + r * p for r in range(rows)]   # contact offsets across the ring
    off_lr = [(wl - co) / 2] if rows_lr == 1 else [e + r * p for r in range(rows_lr)]
    for yy in (Y1, y2):
        for o in off:
            for xx in positions(CL, CR, co, p, e):
                g.box("contact", xx, yy + o, xx + co, yy + o + co)
    for xx, side in ((X1, "W"), (x2, "E")):
        if side in open_:
            continue
        for o in off_lr:
            for yy in positions(Y1 + w + 0.21 - e, Y2 - w - 0.21 + e, co, p, e):
                g.box("contact", xx + o, yy, xx + o + co, yy + co)
    if implant:
        imp = "nplus" if pol == "p" else "pplus"
        ie = R["imp_enc"]
        il = XL if "W" in open_ else X1 - ie
        ir = XR if "E" in open_ else X2 + ie
        boxes = [(il, Y1 - ie, ir, y1 + ie), (il, y2 - ie, ir, Y2 + ie)]
        if "W" not in open_:
            boxes.append((X1 - ie, y1 + ie, x1 + ie, y2 - ie))
        if "E" not in open_:
            boxes.append((x2 - ie, y1 + ie, X2 + ie, y2 - ie))
        for b in boxes:
            g.box(imp, *b)
    if well and pol == "p":
        ne = R["nw_enc_n"]
        g.box("nwell", XL if "W" in open_ else X1 - ne, Y1 - ne, XR if "E" in open_ else X2 + ne, Y2 + ne)
    return (XL, Y1, XR, Y2)


def new_layout():
    ly = kdb.Layout()
    ly.dbu = 0.001
    return ly
