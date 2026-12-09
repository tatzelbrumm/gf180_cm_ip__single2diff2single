# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Matched MOS array for gf180mcuD 6 V devices (nfet_06v0 / pfet_06v0), polarity as a parameter.

An array is one or more ROWS of gate fingers inside one guard ring. In a row the caller names, for
every finger, its gate net and, for every diffusion terminal, its net; consecutive terminals and
fingers share one diffusion strip (COMP), a segment break starts a new strip. Matching structure
(interdigitated, common centroid, dummies) is chosen by the caller through those sequences; helpers
for it are in the polarity modules (nmos_arrays.py). One finger width W and one gate length L per array.

A row, drawn "up" (rows 0, 2, 4 ... are up, rows 1, 3 ... are mirrored "down"):

    S/D buses   one Metal2 line per diffusion net of the row, full width (pins at both ends)
    COMP        the fingers; every terminal has a contact column and a Metal1 strip down to its bus
    gate heads  poly bar 0.4 um above COMP over each run of consecutive fingers with the same gate
                net; contacts, Metal1, Via1 to the gate bus
    gate buses  one Metal2 line per gate net of the row

Bulk-net terminals of the first row (facing the south ring) and of the last row if it is "down"
(facing the north ring) run their Metal1 strip straight into the ring; other rows get a bulk-net
bus, tied to the west / east ring bars by Via1. Every net that has more than one bus (the same net
in several rows, or a gate net that is also a diffusion net: diode connection) gets one vertical
Metal1 strap in the east side gap with a Via1 on each of its buses. No metal is routed over a
channel; the only layers over channels are the fingers' own poly.

Guard ring: substrate tap (P+ COMP, n-polarity) or n-well tap (N+ COMP in n-well, p-polarity), one
contact row (0.38 um; 0.84 um gives two rows), Metal1 on it; every side can be left off for sharing with a neighbour: the bars of
the adjacent sides then run to the outline, so that they join the neighbour's on abutment.
Dualgate covers the whole outline; PR_bndry (0/0) marks it.

Units: database unit 1 nm, every coordinate on the 5 nm grid. Needs only the Python module
klayout.db (no KLayout window).
"""
from dataclasses import dataclass, field

try:
    import pya as kdb          # inside the KLayout application
except ImportError:
    import klayout.db as kdb   # standalone Python module

# ---- layers (gf180mcu.lyp of the PDK) -------------------------------------------------------------
LAYERS = dict(
    comp=(22, 0), nwell=(21, 0), dualgate=(55, 0), poly=(30, 0), nplus=(32, 0), pplus=(31, 0),
    contact=(33, 0), m1=(34, 0), via1=(35, 0), m2=(36, 0), m1_lbl=(34, 10), m2_lbl=(36, 10),
    prbnd=(0, 0),
)

# ---- rules, nm. Names as in the PDK KLayout deck (libs.tech/klayout/tech/drc/rule_decks) -----------
R = dict(
    co=220,            # CO.1 contact size
    co_sp=250,         # CO.2a contact space (no 4x4 contact arrays are drawn)
    comp_enc_co=70,    # CO.4
    poly_enc_co=70,    # CO.3
    co_poly=150,       # CO.7 COMP contact to poly
    polyco_comp=170,   # CO.8 poly contact to COMP
    m1_enc_co=60,      # CO.6a/b, drawn on all sides
    poly_endcap=220,   # PL.4_MV
    fpoly_comp=300,    # PL.5a_MV / PL.5b_MV field poly to COMP and to guard ring
    comp_sp=360,       # DF.3a_MV
    comp_ext_gate=400, # DF.6_MV
    imp_enc_comp=230,  # NP.5a / PP.5a gate overlap 0.23 (used on all sides; NP.5b / PP.5b need 0.16)
    imp_to_comp=160,   # NP.3 / PP.3 implant to opposite COMP; also tap implant beyond tap COMP
    nw_enc_pcomp=600,  # DF.4c_MV
    m1_sp=230, m2_sp=280,
    v1=260, v1_sp=260, mx_enc_v1=60,   # V1.1, V1.2a, V1.3 / V1.4 incl. end of line, drawn on all sides
    head_gap=400,      # COMP to poly head (>= PL.5b_MV 0.3; poly contact to COMP >= CO.8 0.17)
    m1_head_h=420,     # Metal1 over a gate head
)
GRID = 5


def snap(v):
    return int(round(v / GRID)) * GRID


@dataclass
class Segment:
    """One continuous diffusion strip: terms[0], gates[0], terms[1], ..., gates[n-1], terms[n].
    w, l: finger width and gate length of this strip (um); default: the array's."""
    terms: list
    gates: list
    w: float = None
    l: float = None

    def __post_init__(self):
        assert len(self.terms) == len(self.gates) + 1, "need one more terminal than gates"


@dataclass
class ArraySpec:
    name: str
    rows: list                     # list of rows; a row is a list of Segment
    w: float                       # finger width, um
    l: float                       # gate length, um
    polarity: str = "n"            # "n": nfet_06v0, "p": pfet_06v0
    ring_net: str = "vss"          # net of the guard ring (bulk of every device)
    ring: dict = field(default_factory=lambda: dict(N=True, S=True, E=True, W=True))
    ring_w: float = 0.38           # ring COMP width: one contact row (owner, 2026-12-03: "DOUBLE GUARD RING MAY BE
    #                                EXCESSIVE"); 0.84 um holds two rows
    sd: float = 0.60               # inner S/D length (contact plus 2 x 0.19 um to poly)
    bus_w: float = 0.50            # Metal2 bus width
    bus_sp: float = 0.40           # Metal2 bus space
    row_gap: float = 0.60          # between the outermost buses of neighbouring rows
    side_gap: float = 0.60         # COMP end to the inner ring edge (before straps), um
    open_margin: float = 0.50      # content to outline on a side without ring, um
    ring_margin: float = 0.40      # ring COMP to outline (>= DF.3a_MV 0.36 to a neighbour's bar), um
    bus_order: dict = None         # optional {row: (sd_order, gate_order)}, nearest to COMP first
    model: str = None              # device name; default nfet_06v0 / pfet_06v0
    alternate: bool = True         # rows 1, 3, ... mirrored ("down")
    strap_sp: float = 0.40         # space between the Metal1 straps in the east gap (>= M1.2a 0.23), um
    taps_after: list = field(default_factory=list)   # P+ substrate tap strips after these rows (LU.3 / LU.7)
    share_sd: bool = True          # rows facing with their S/D sides share ONE bus channel (no doubled routes)

    def __post_init__(self):
        if self.model is None:
            self.model = "nfet_06v0" if self.polarity == "n" else "pfet_06v0"


class MosArray:
    """Builds an ArraySpec into a cell; .info holds outline, pins, buses and the device list."""

    def __init__(self, spec: ArraySpec, layout=None):
        self.s = spec
        self.ly = layout or kdb.Layout()
        self.ly.dbu = 0.001
        self.cell = self.ly.create_cell(spec.name)
        self.li = {k: self.ly.layer(*v) for k, v in LAYERS.items()}
        self.info = dict(name=spec.name, pins=[], fingers=[], rows=[])
        self._build()

    # -- primitives ------------------------------------------------------------------------------
    def box(self, layer, x0, y0, x1, y1):
        x0, x1 = sorted((snap(x0), snap(x1)))
        y0, y1 = sorted((snap(y0), snap(y1)))
        if x1 > x0 and y1 > y0:
            self.cell.shapes(self.li[layer]).insert(kdb.Box(x0, y0, x1, y1))

    def text(self, layer, s, x, y):
        self.cell.shapes(self.li[layer]).insert(kdb.Text(s, kdb.Trans(snap(x), snap(y))))

    def contacts_x(self, x0, x1, yc):
        co, sp = R["co"], R["co_sp"]
        n = max(1, (x1 - x0 + sp) // (co + sp))
        xs = snap(x0 + ((x1 - x0) - (n * co + (n - 1) * sp)) // 2)
        for i in range(n):
            x = xs + i * (co + sp)
            self.box("contact", x, yc - co // 2, x + co, yc + co // 2)

    def contacts_y(self, xc, y0, y1):
        co, sp = R["co"], R["co_sp"]
        n = max(1, (y1 - y0 + sp) // (co + sp))
        ys = snap(y0 + ((y1 - y0) - (n * co + (n - 1) * sp)) // 2)
        for i in range(n):
            y = ys + i * (co + sp)
            self.box("contact", xc - co // 2, y, xc + co // 2, y + co)

    def via1(self, xc, yc):
        v = R["v1"]
        self.box("via1", xc - v // 2, yc - v // 2, xc + v // 2, yc + v // 2)

    # -- one row in local coordinates (x from 0, COMP from y = 0 to W, drawn "up") ---------------
    def _row_plan(self, ri, segments, ring_side_sd):
        s = self.s
        um = lambda v: snap(v * 1000)
        SD = um(s.sd)
        co = R["co"]
        end = snap(max(R["comp_ext_gate"], (SD - co) // 2 + co + R["comp_enc_co"]))
        assert SD >= co + 2 * R["co_poly"], "sd too short for a contact"
        W = max(um(seg.w if seg.w is not None else s.w) for seg in segments)
        fingers, terms, comps = [], [], []
        x = 0
        for si, seg in enumerate(segments):
            Ws = um(seg.w if seg.w is not None else s.w)
            Lg = um(seg.l if seg.l is not None else s.l)
            assert Ws >= co + 2 * R["comp_enc_co"], "finger width too small for a contact"
            if si > 0:
                x += R["comp_sp"]
            cx0 = x
            n = len(seg.gates)
            for i, net in enumerate(seg.terms):
                tl = end if i in (0, n) else SD
                gap = (SD - co) // 2                     # contact to poly, as on inner terminals
                if i == 0 and n > 0:
                    xc = x + tl - gap - co // 2
                elif i == n and n > 0:
                    xc = x + gap + co // 2
                else:
                    xc = x + tl // 2
                terms.append((x, x + tl, net, snap(xc), Ws))
                x += tl
                if i < n:
                    fingers.append((x, x + Lg, seg.gates[i], seg.terms[i], seg.terms[i + 1], si, Ws, Lg))
                    x += Lg
            comps.append((cx0, x, Ws))
        sd_nets, g_nets = [], []
        for t in terms:
            if t[2] not in sd_nets:
                sd_nets.append(t[2])
        for f in fingers:
            if f[2] not in g_nets:
                g_nets.append(f[2])
        order = (s.bus_order or {}).get(ri)
        sd_order = list(order[0]) if order else list(sd_nets)
        g_order = list(order[1]) if order else list(g_nets)
        tie_to_ring = ring_side_sd and s.ring_net in sd_nets
        bus_sd = [n for n in sd_order if n in sd_nets and not (n == s.ring_net and tie_to_ring)]
        bus_g = [n for n in g_order if n in g_nets]
        BP = um(s.bus_w) + um(s.bus_sp)
        BW = um(s.bus_w)
        head0 = W + R["head_gap"]
        head_h = co + 2 * R["poly_enc_co"]
        headc = head0 + head_h // 2
        yg = {net: headc + k * BP for k, net in enumerate(bus_g)}
        y_sd_top = -R["poly_endcap"] - 400
        ysd = {net: y_sd_top - BW // 2 - j * BP for j, net in enumerate(bus_sd)}
        lo = min([v - BW // 2 for v in ysd.values()] + [-R["poly_endcap"] - (0 if not tie_to_ring else 0)])
        hi = max([v + BW // 2 for v in yg.values()] + [headc + R["m1_head_h"] // 2])
        return dict(W=W, SD=SD, end=end, fingers=fingers, terms=terms, comps=comps, x_end=x,
                    sd_nets=sd_nets, g_nets=g_nets, ysd=ysd, yg=yg, lo=lo, hi=hi, headc=headc,
                    head0=head0, head_h=head_h, tie=tie_to_ring)

    # -- one S/D bus channel for two facing rows --------------------------------------------------
    def _merge_channel(self, pl, pu, strip, land):
        """Track order (bottom to top) of the channel between a lower "down" row pl and an upper "up" row pu.
        Where a terminal of pl and one of pu are closer in x than a via land plus Metal1 space, pl's net must lie
        below pu's (pl's stub ends at its bus before pu's begins). If no order of the nets satisfies all such
        pairs, the ring net gets two tracks, the bottom one for pl and the top one for pu. Among valid orders the
        one with the shortest stubs wins. strip: the ring-net track (the bottom one when split) is a P+ tap
        strip under its Metal2 bus."""
        import itertools
        rn = self.s.ring_net
        M1S, VV = R["m1_sp"], R["v1"] + R["v1_sp"]
        tl = [(t[3], t[2]) for t in pl["terms"] if t[2] in pl["ysd"]]
        tu = [(t[3], t[2]) for t in pu["terms"] if t[2] in pu["ysd"]]
        near = [(a, b) for (xa, a) in tl for (xb, b) in tu if abs(xa - xb) < land + M1S and a != b]
        close_same = [(a, xa, xb) for (xa, a) in tl for (xb, b) in tu if a == b and 0 < abs(xa - xb) < VV]
        nl = list(pl["ysd"])
        union = nl + [n for n in pu["ysd"] if n not in nl]

        def search(nets, lo_fixed, hi_fixed, skip):
            best = None
            for perm in itertools.permutations(nets):
                order = lo_fixed + list(perm) + hi_fixed
                pl_pos = {n: k for k, n in enumerate(order) if not (n == rn and hi_fixed and k == len(order) - 1)}
                pu_pos = {n: k for k, n in enumerate(order) if not (n == rn and lo_fixed and k == 0)}
                if any(pl_pos[a] >= pu_pos[b] for (a, b) in near if not (skip and rn in (a, b))):
                    continue
                score = sum(pl_pos[n] for _, n in tl) + sum(len(order) - 1 - pu_pos[n] for _, n in tu)
                if best is None or score < best[0]:
                    best = (score, order, pl_pos, pu_pos)
            return best

        res = None if close_same else search(union, [], [], False)
        split = False
        if res is None and rn in union:
            split = True
            res = search([n for n in union if n != rn], [rn], [rn], True)
        assert res is not None, f"no track order for the merged channel: {near} {close_same}"
        _, order, pl_pos, pu_pos = res
        lo = {n: pl_pos[n] for n in pl["ysd"]}
        hi = {n: pu_pos[n] for n in pu["ysd"]}
        k_strip = None
        if strip:
            if rn not in order:
                order = [rn] + order
                lo = {n: k + 1 for n, k in lo.items()}
                hi = {n: k + 1 for n, k in hi.items()}
            k_strip = 0 if split else order.index(rn)
        return dict(tracks=order, lo=lo, hi=hi, strip=k_strip, split=split)

    # -- build ------------------------------------------------------------------------------------
    def _build(self):
        s = self.s
        um = lambda v: snap(v * 1000)
        nrows = len(s.rows)
        ring = {k: s.ring.get(k, True) for k in "NSEW"}
        orient = [(-1 if (s.alternate and i % 2 == 1) else 1) for i in range(nrows)]
        plans = []
        for i, segs in enumerate(s.rows):
            facing = (i == 0 and orient[i] == 1 and ring["S"]) or \
                     (i == nrows - 1 and orient[i] == -1 and ring["N"])
            plans.append(self._row_plan(i, segs, facing))
        # stack rows: y0[i] is where the row's local y = 0 (COMP bottom edge for up rows) lands
        RG = um(s.row_gap)
        TW = um(s.ring_w)                                  # tap strip: as wide as the ring, one contact row
        taps_after = set(getattr(s, "taps_after", None) or [])
        tap_strips = []                                    # (y0, y1) of each tap strip between rows
        BW = um(s.bus_w)
        BP = BW + um(s.bus_sp)
        EC = R["poly_endcap"]
        land_ = R["v1"] + 2 * R["mx_enc_v1"]
        pairs = {}                                         # lower row index -> merged S/D channel
        if getattr(s, "share_sd", False):
            for i in range(1, nrows - 1, 2):
                if orient[i] == -1 and orient[i + 1] == 1 and plans[i]["ysd"] and plans[i + 1]["ysd"]:
                    pairs[i] = self._merge_channel(plans[i], plans[i + 1], i in taps_after, land_)
        yoff, top = [], None
        for i, p in enumerate(plans):
            lo, hi = (p["lo"], p["hi"]) if orient[i] == 1 else (-p["hi"], -p["lo"])
            if top is None:
                y0 = -lo
            elif (i - 1) in pairs:                         # one channel: tracks between the two rows' S/D sides
                ch = pairs[i - 1]
                ch["G0"] = yoff[i - 1] + EC + 400 + BW // 2
                y0 = ch["G0"] + (len(ch["tracks"]) - 1) * BP + BW // 2 + 400 + EC
            elif (i - 1) in taps_after:                    # 0.6 um, strip, 0.6 um: the ring's clearances
                tap_strips.append((top + 600, top + 600 + TW, None))
                y0 = top + 600 + TW + 600 - lo
            else:
                y0 = top + RG - lo
            yoff.append(y0)
            top = y0 + hi
        Y = lambda i, y: yoff[i] + orient[i] * y          # local -> global y
        x_end = max(p["x_end"] for p in plans)
        for i, ch in pairs.items():                        # bus y of the merged rows, in their local coordinates
            gy = [ch["G0"] + k * BP for k in range(len(ch["tracks"]))]
            ch["gy"] = gy
            for r, key in ((i, "lo"), (i + 1, "hi")):
                plans[r]["ysd"] = {net: (gy[k] - yoff[r]) * orient[r] for net, k in ch[key].items()}
                plans[r]["lo"] = min([v - BW // 2 for v in plans[r]["ysd"].values()] + [-EC])
            if ch["strip"] is not None:
                k = ch["strip"]
                tap_strips.append((gy[k] - TW // 2, gy[k] + TW // 2, i))

        # nets that need straps: more than one bus anywhere
        buses = {}   # net -> global y of its buses
        for i, p in enumerate(plans):
            for net, yy in list(p["ysd"].items()) + list(p["yg"].items()):
                buses.setdefault(net, set()).add(Y(i, yy))
        strap_nets = [n for n, ys in buses.items() if len(ys) > 1 and n != s.ring_net]
        v1 = R["v1"]; land = v1 + 2 * R["mx_enc_v1"]
        strap_pitch = land + um(s.strap_sp)
        x_strap0 = x_end + 600
        straps = {net: x_strap0 + k * strap_pitch + land // 2 for k, net in enumerate(strap_nets)}
        x_right = (max(straps.values()) + land // 2) if straps else x_end

        # ring and outline
        RWd, RM, OM, SG = um(s.ring_w), um(s.ring_margin), um(s.open_margin), um(s.side_gap)
        y_lo = min(min(Y(i, p["lo"]), Y(i, p["hi"])) for i, p in enumerate(plans))
        y_hi = max(max(Y(i, p["lo"]), Y(i, p["hi"])) for i, p in enumerate(plans))
        in_w = -SG
        in_e = max(x_end + SG, x_right + 600)
        in_s = y_lo - 600
        in_n = y_hi + 600
        ox0 = (in_w - RWd - RM) if ring["W"] else (-R["imp_enc_comp"] - OM)
        ox1 = (in_e + RWd + RM) if ring["E"] else (max(x_right, x_end + R["imp_enc_comp"]) + OM)
        oy0 = (in_s - RWd - RM) if ring["S"] else (y_lo - OM)
        oy1 = (in_n + RWd + RM) if ring["N"] else (y_hi + OM)
        iqo = R["imp_to_comp"]                             # at an open side the ring bars stop this far inside,
        rx0 = in_w - RWd if ring["W"] else ox0 + iqo       # so that their P+ still extends beyond COMP (PP.5di)
        rx1 = in_e + RWd if ring["E"] else ox1 - iqo
        ry0 = in_s - RWd if ring["S"] else oy0 + iqo
        ry1 = in_n + RWd if ring["N"] else oy1 - iqo
        ring_box = dict(S=(rx0, in_s - RWd, rx1, in_s), N=(rx0, in_n, rx1, in_n + RWd),
                        W=(in_w - RWd, ry0, in_w, ry1), E=(in_e, ry0, in_e + RWd, ry1))
        bus_x0, bus_x1 = ox0 + R["m2_sp"] // 2, ox1 - R["m2_sp"] // 2

        imp_dev = "nplus" if s.polarity == "n" else "pplus"
        imp_tap = "pplus" if s.polarity == "n" else "nplus"
        co = R["co"]
        m1e = R["m1_enc_co"]
        strip_w = co + 2 * m1e
        e = R["comp_enc_co"]

        drawn_buses = set()
        for i, p in enumerate(plans):
            W = p["W"]
            # diffusion, implant, poly fingers
            for (cx0, cx1, Ws) in p["comps"]:
                self.box("comp", cx0, Y(i, 0), cx1, Y(i, Ws))
            ie = R["imp_enc_comp"]
            self.box(imp_dev, -ie, Y(i, -ie), p["x_end"] + ie, Y(i, W + ie))
            for (fx0, fx1, g, a, b, si, Ws, Lg) in p["fingers"]:
                # gate head just above the finger's own COMP (owner, 9 Dec: "get rid of unnecessarily wide poly
                # gate connections"): a short device in a row of tall ones no longer runs its poly up to the row's head
                self.box("poly", fx0, Y(i, -R["poly_endcap"]), fx1, Y(i, Ws + R["head_gap"]))
                self.info["fingers"].append(dict(row=i, g=g, a=a, b=b, x=(fx0 + fx1) / 2000,
                                                 w=Ws / 1000, l=Lg / 1000))
            # S/D contacts, strips, vias
            for (tx0, tx1, net, xc, Ws) in p["terms"]:
                cy0, cy1 = e, Ws - e
                self.contacts_y(xc, Y(i, cy0) if orient[i] == 1 else Y(i, cy1),
                                Y(i, cy1) if orient[i] == 1 else Y(i, cy0))
                top = cy1 + m1e
                if net == s.ring_net and p["tie"]:
                    edge = in_s if orient[i] == 1 else in_n
                    self.box("m1", xc - strip_w // 2, Y(i, top), xc + strip_w // 2, edge - orient[i] * 10)
                else:
                    yb = p["ysd"][net]
                    self.box("m1", xc - land // 2, Y(i, yb - land // 2), xc + land // 2, Y(i, yb + land // 2))
                    self.box("m1", xc - strip_w // 2, Y(i, yb - land // 2), xc + strip_w // 2, Y(i, top))
                    self.via1(xc, Y(i, yb))
            # gate heads
            runs = []
            for f in p["fingers"]:
                if runs and runs[-1][2] == f[2] and runs[-1][3] == f[5] and f[0] - runs[-1][1] <= p["SD"]:
                    runs[-1][1] = f[1]
                else:
                    runs.append([f[0], f[1], f[2], f[5], f[6]])
            for (hx0, hx1, net, si, Ws) in runs:
                h0 = Ws + R["head_gap"]                          # this segment's head (its own W)
                hc = h0 + p["head_h"] // 2
                self.box("poly", hx0, Y(i, h0), hx1, Y(i, h0 + p["head_h"]))
                self.contacts_x(hx0 + R["poly_enc_co"], hx1 - R["poly_enc_co"], Y(i, hc))
                mh = R["m1_head_h"] // 2
                self.box("m1", hx0, Y(i, hc - mh), hx1, Y(i, hc + mh))
                yb = p["yg"][net]
                if yb != hc:
                    sx = snap((hx0 + hx1) // 2)
                    self.box("m1", sx - land // 2, Y(i, min(hc, yb) - land // 2 if yb < hc else hc),
                             sx + land // 2, Y(i, yb + land // 2))
                    self.via1(sx, Y(i, yb))
                else:
                    pitch = v1 + 2 * R["v1_sp"]
                    nv = max(1, (hx1 - hx0 - 2 * R["mx_enc_v1"] + 2 * R["v1_sp"]) // pitch)
                    span = nv * v1 + (nv - 1) * (pitch - v1)
                    vx = snap(hx0 + (hx1 - hx0 - span) // 2)
                    for k in range(nv):
                        self.via1(vx + v1 // 2 + k * pitch, Y(i, yb))
            # buses (a bus of a merged channel is drawn once)
            for net, yb in list(p["ysd"].items()) + list(p["yg"].items()):
                gy = Y(i, yb)
                if (net, gy) in drawn_buses:
                    continue
                drawn_buses.add((net, gy))
                self.box("m2", bus_x0, gy - BW // 2, bus_x1, gy + BW // 2)
                for xe, side in ((bus_x0, "W"), (bus_x1, "E")):
                    self.text("m2_lbl", net, xe + (200 if side == "W" else -200), gy)
                    self.info["pins"].append(dict(net=net, layer="Metal2", side=side, row=i,
                                                  x=xe / 1000, y=gy / 1000, width=s.bus_w))
                if net == s.ring_net:
                    for side in "WE":
                        if ring[side]:
                            bx0, _, bx1, _ = ring_box[side]
                            self.via1((bx0 + bx1) // 2, gy)
            self.info["rows"].append(dict(row=i, orient="up" if orient[i] == 1 else "down",
                                          comp_y=(min(Y(i, 0), Y(i, W)) / 1000, max(Y(i, 0), Y(i, W)) / 1000),
                                          sd_buses={k: Y(i, v) / 1000 for k, v in p["ysd"].items()},
                                          gate_buses={k: Y(i, v) / 1000 for k, v in p["yg"].items()},
                                          length=p["x_end"] / 1000))

        # straps
        for net, xs in straps.items():
            ys = sorted(buses[net])
            self.box("m1", xs - land // 2, ys[0] - land // 2, xs + land // 2, ys[-1] + land // 2)
            for yy in ys:
                self.via1(xs, yy)

        # guard ring
        for side in "SNWE":
            if not ring[side]:
                continue
            x0, y0, x1, y1 = ring_box[side]
            self.box("comp", x0, y0, x1, y1)
            self.box("m1", x0, y0, x1, y1)
            ie = R["imp_to_comp"]
            if side == "S":
                self.box(imp_tap, ox0 if ring["W"] else x0 - ie, oy0, ox1 if ring["E"] else x1 + ie, y1 + ie)
            elif side == "N":
                self.box(imp_tap, ox0 if ring["W"] else x0 - ie, y0 - ie, ox1 if ring["E"] else x1 + ie, oy1)
            elif side == "W":
                self.box(imp_tap, ox0, oy0 if ring["S"] else y0 - ie, x1 + ie, oy1 if ring["N"] else y1 + ie)
            else:
                self.box(imp_tap, x0 - ie, oy0 if ring["S"] else y0 - ie, ox1, oy1 if ring["N"] else y1 + ie)
            two = RWd >= 2 * (co + e) + R["co_sp"]                # two contact rows fit (0.84 um ring)
            if side in "SN":
                for yc in ((y0 + e + co // 2, y1 - e - co // 2) if two else ((y0 + y1) // 2,)):
                    self.contacts_x(x0 + e, x1 - e, yc)
            else:
                ya = (y0 + RWd + 350) if ring["S"] else (y0 + e)
                yb_ = (y1 - RWd - 350) if ring["N"] else (y1 - e)
                segs = [(ya, yb_)]
                if not two:                                      # no contact under the vias of the ring-net buses
                    for gy in sorted(buses.get(s.ring_net, [])):
                        sa, sb = segs.pop()
                        segs += [(sa, gy - 400), (gy + 400, sb)]
                for xc in ((x0 + e + co // 2, x1 - e - co // 2) if two else ((x0 + x1) // 2,)):
                    for sa, sb in segs:
                        if sb - sa >= co:
                            self.contacts_y(xc, sa, sb)
            self.text("m1_lbl", s.ring_net, (x0 + x1) // 2, (y0 + y1) // 2)
            self.info["pins"].append(dict(net=s.ring_net, layer="Metal1 ring", side=side,
                                          x=(x0 + x1) / 2000, y=(y0 + y1) / 2000, width=s.ring_w))
        # tap strips between rows: joined to the west ring; east end short of the straps, or into the east ring
        M1S = R["m1_sp"]
        for (ya, yb, prow) in tap_strips:
            assert ring["W"], "a tap strip needs the west ring"
            xa = in_w - RWd
            xb = (x_strap0 - land // 2 - 260) if straps else (in_e + RWd if ring["E"] else x_end + 150)
            self.box("comp", xa, ya, xb, yb)
            iq = R["imp_to_comp"]
            self.box(imp_tap, xa, ya - iq, xb + (0 if (not straps and ring["E"]) else iq), yb + iq)
            cb = (in_e - 300) if (not straps and ring["E"]) else (xb - e)
            yc = (ya + yb) // 2
            if prow is None:                               # between rows: plain strip
                self.box("m1", xa, ya, xb, yb)
                self.contacts_x(in_w + 300, cb, yc)
                continue
            # strip as the ring-net track of a merged channel: Metal1 broken where other stubs cross it,
            # no contact under a via; every Metal1 piece tied to the Metal2 bus above it by a via
            ch = pairs[prow]
            k = ch["strip"]
            cross, vias = [], []
            for r, key in ((prow, "lo"), (prow + 1, "hi")):
                for (tx0, tx1, net, xc, Ws) in plans[r]["terms"]:
                    kk = ch[key].get(net)
                    if kk is None:
                        continue
                    if kk == k:
                        vias.append(xc)
                    elif (r == prow and kk > k) or (r == prow + 1 and kk < k):
                        cross.append(xc)
            segs = [(xa, xb)]
            for xc in sorted(cross):
                g0, g1 = xc - strip_w // 2 - M1S, xc + strip_w // 2 + M1S
                nxt = []
                for (sa, sb) in segs:
                    if g1 <= sa or g0 >= sb:
                        nxt.append((sa, sb))
                    else:
                        nxt += [(sa, g0), (g1, sb)]
                segs = [(sa, sb) for (sa, sb) in nxt if sb - sa >= land]
            for (sa, sb) in segs:
                self.box("m1", sa, ya, sb, yb)
                own = [xv for xv in vias if sa + land // 2 <= xv <= sb - land // 2]
                if not own and sa > xa:                    # a piece without a landing stub gets its own via
                    xv = snap((sa + sb) // 2)
                    self.via1(xv, yc)
                    own = [xv]
                lo_x = max(sa + m1e, in_w + 300)
                hi_x = min(sb - m1e, cb)
                free = [(lo_x, hi_x)]
                for xv in own:
                    f0, f1 = xv - land // 2 - R["co_sp"], xv + land // 2 + R["co_sp"]
                    free = [q for (fa, fb) in free for q in ((fa, min(fb, f0)), (max(fa, f1), fb)) if q[1] > q[0]]
                for (fa, fb) in free:
                    if fb - fa >= R["co"]:
                        self.contacts_x(fa, fb, yc)
        if s.polarity == "p":
            self.box("nwell", ox0, oy0, ox1, oy1)
        self.box("dualgate", ox0, oy0, ox1, oy1)
        self.box("prbnd", ox0, oy0, ox1, oy1)
        # origin at the lower-left corner of the outline
        dx, dy = -ox0, -oy0
        self.cell.transform(kdb.Trans(dx, dy))
        for pn in self.info["pins"]:
            pn["x"] = round(pn["x"] + dx / 1000, 3); pn["y"] = round(pn["y"] + dy / 1000, 3)
        for f in self.info["fingers"]:
            f["x"] = round(f["x"] + dx / 1000, 3)
        for rw in self.info["rows"]:
            rw["comp_y"] = tuple(round(v + dy / 1000, 3) for v in rw["comp_y"])
            rw["sd_buses"] = {k: round(v + dy / 1000, 3) for k, v in rw["sd_buses"].items()}
            rw["gate_buses"] = {k: round(v + dy / 1000, 3) for k, v in rw["gate_buses"].items()}
            rw["comp_x"] = (round(dx / 1000, 3), round(rw["length"] + dx / 1000, 3))
        ox0, oy0, ox1, oy1 = 0, 0, ox1 + dx, oy1 + dy
        self.info.update(outline=(ox0 / 1000, oy0 / 1000, ox1 / 1000, oy1 / 1000),
                         width=(ox1 - ox0) / 1000, height=(oy1 - oy0) / 1000,
                         area=round((ox1 - ox0) * (oy1 - oy0) / 1e6, 2), straps=list(straps),
                         w=s.w, l=s.l, model=s.model, ring_net=s.ring_net, ring=ring,
                         tap_strips=[(round((a + dy) / 1000, 3), round((b + dy) / 1000, 3)) for a, b, _ in tap_strips],
                         merged_channels={i: dict(tracks=ch["tracks"], split=ch["split"], strip=ch["strip"])
                                          for i, ch in pairs.items()})

    # -- matching report -------------------------------------------------------------------------
    def centroids(self):
        """Per device (terminal, gate, terminal): finger count and centroid offset from the centre of
        all fingers, in um (x) and rows (y)."""
        fs = self.info["fingers"]
        xc = sum(f["x"] for f in fs) / len(fs)
        rc = sum(f["row"] for f in fs) / len(fs)
        acc = {}
        for f in fs:
            a, b = sorted((f["a"], f["b"]))
            acc.setdefault((a, f["g"], b), []).append(f)
        out = {}
        for k, lst in acc.items():
            out[" ".join(k)] = dict(fingers=len(lst), dx_um=round(sum(f["x"] for f in lst) / len(lst) - xc, 3),
                                    drow=round(sum(f["row"] for f in lst) / len(lst) - rc, 3))
        return out

    # -- netlist -----------------------------------------------------------------------------------
    def devices_merged(self):
        """Fingers merged into devices by (terminal, gate, terminal), S/D order normalised."""
        acc = {}
        for f in self.info["fingers"]:
            a, b = sorted((f["a"], f["b"]))
            k = (a, f["g"], b, f["l"])
            n, w = acc.get(k, (0, 0.0))
            acc[k] = (n + 1, round(w + f["w"], 4))
        return acc

    def pin_nets(self):
        nets = []
        for p in self.info["pins"]:
            if p["net"] not in nets:
                nets.append(p["net"])
        return nets

    def spice(self, style="M", names=None):
        """Reference netlist. style "M": M cards for KLayout's netlist comparison;
        style "X": PDK subcircuit calls with nf, for simulation and xschem.
        names: optional {(a, g, b): instance name}."""
        s = self.s
        lines = [f".subckt {s.name} " + " ".join(self.pin_nets())]
        for k, ((a, g, b, l), (nf, wt)) in enumerate(sorted(self.devices_merged().items())):
            nm = (names or {}).get((a, g, b), f"M{k}")
            if style == "M":
                lines.append(f"M{nm.lstrip('MX')} {a} {g} {b} {s.ring_net} {s.model} L={l:g}u W={wt:g}u")
            else:
                lines.append(f"X{nm.lstrip('MX')} {a} {g} {b} {s.ring_net} {s.model} L={l:g}u W={wt:g}u nf={nf}")
        lines.append(f".ends {s.name}")
        return "\n".join(lines) + "\n"
