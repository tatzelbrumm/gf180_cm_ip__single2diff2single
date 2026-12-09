# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Vertical transistor stack with abutted gates, for gf180mcuD 6 V MOS (session l1-nmos-arrays).

Devices that share a gate net and L are stacked along their width: each poly finger runs straight through
a column of COMP islands (one transistor per island), so their gates connect by abutment, with no metal
between them. Owner's request for the bandgap pair, 2026-12-02: "rearrange the transistors so that they're
side by side, with abutted gates" and "stack the transistors vertically so that the gates connect by
abutment".

Layout, one active column (x) with `levels` islands (y), plus `dummies` columns on each side:

    ring
    gate head (poly bar, contacts, Metal1) + gate bus (Metal2)        <- top
    level n-1 island   [s | finger | d]
    gap: buses of the level above, if its terminals hang down
    ...
    level 0 island     [s | finger | d]
    buses of level 0
    ring

Every island is drawn with its source on the left (same orientation and current direction for all).
A level's terminals reach Metal2 buses through Metal1 stubs into the gap below it ("down") or above it
("up"); two neighbouring levels with the same nets and the same orientation are joined by continuous
Metal1 strips across their gap ("join") and get their buses there. Dummy columns: one finger per level,
all terminals and the gate on the ring net, their strips run straight into the bottom ring, their gate
head into the top ring. Nets with more than one bus are strapped on Metal1 in the east gap.
"""
try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

from mos_array import MosArray, ArraySpec, R, snap   # noqa: F401


class StackSpec(ArraySpec):
    pass


class StackArray(MosArray):
    """spec.rows is unused; spec.stack = dict(levels=[dict(dev, s, d, g, route)], dummies=1)."""

    def _build(self):
        s = self.s
        st = s.stack
        um = lambda v: snap(v * 1000)
        W, Lg = um(s.w), um(s.l)
        co, e, m1e = R["co"], R["comp_enc_co"], R["m1_enc_co"]
        SDg = (um(s.sd) - co) // 2                       # contact to poly, 0.19 um
        end = snap(max(R["comp_ext_gate"], SDg + co + e))
        BW, BS = um(s.bus_w), um(s.bus_sp)
        BP = BW + BS
        v1 = R["v1"]; land = v1 + 2 * R["mx_enc_v1"]
        strip_w = co + 2 * m1e
        levels = st["levels"]
        nd = st.get("dummies", 1)
        ring_net = s.ring_net
        gate = levels[0]["g"]
        clear = 400                                      # Metal1 / COMP clearance in a gap

        # ---- x: columns (dummies, active, dummies) -----------------------------------------------
        pitch = 2 * end + Lg + R["comp_sp"]
        cols = ["dummy"] * nd + ["active"] + ["dummy"] * nd
        cx0 = [k * pitch for k in range(len(cols))]
        x_end = cx0[-1] + 2 * end + Lg

        # ---- y: levels and gaps ------------------------------------------------------------------
        # gap k lies below level k (k = 0: below level 0); gap n above the top level holds nothing
        n = len(levels)
        gap_nets = [[] for _ in range(n + 1)]
        for k, lv in enumerate(levels):
            gk = k if lv["route"] == "down" else k + 1
            if lv["route"] == "join":
                gk = k + 1           # joined with the level above: buses in the gap between them
            for net in (lv["s"], lv["d"]):
                if net not in gap_nets[gk]:
                    gap_nets[gk].append(net)
        joined_gap = set(k + 1 for k, lv in enumerate(levels) if lv["route"] == "join")
        hs = []
        for k in range(n + 1):
            nb = len(gap_nets[k])
            h = (clear + nb * BP - BS + clear) if nb else R["comp_sp"] + 40
            if k == 0:
                h = max(h, R["poly_endcap"] + clear)
            hs.append(h)
        for k in range(1, n):                            # inner gaps mirror-symmetric: centroids exact in y
            hs[k] = hs[n - k] = max(hs[k], hs[n - k])
        y = 0
        gap_y, lev_y = [], []
        for k in range(n + 1):
            h = hs[k]
            gap_y.append((y, y + h))
            y += h
            if k < n:
                lev_y.append((y, y + W))
                y += W
        top_level = lev_y[-1][1]
        head0 = top_level + R["head_gap"]
        head_h = co + 2 * R["poly_enc_co"]
        headc = head0 + head_h // 2
        ygate = headc                                    # gate bus on the head row
        bus_y = {}                                       # net -> list of y
        for k in range(n):
            pass
        for k, nets in enumerate(gap_nets):
            lo, hi = gap_y[k]
            for j, net in enumerate(nets):
                yb = lo + clear + BW // 2 + j * BP if k > 0 else hi - clear - BW // 2 - j * BP
                bus_y.setdefault(net, []).append(yb)
        bus_y.setdefault(gate, []).append(ygate)
        y_lo = min(gap_y[0][0], min(v - BW // 2 for vs in bus_y.values() for v in vs))
        y_hi = headc + max(R["m1_head_h"], BW) // 2

        # straps
        strap_nets = [k for k, v in bus_y.items() if len(v) > 1 and k != ring_net]
        strap_pitch = land + um(s.strap_sp)
        straps = {net: x_end + 600 + i * strap_pitch + land // 2 for i, net in enumerate(strap_nets)}
        x_right = (max(straps.values()) + land // 2) if straps else x_end

        # ring and outline (all four sides)
        RWd, RM, SG = um(s.ring_w), um(s.ring_margin), um(s.side_gap)
        in_w, in_e = -SG, max(x_end + SG, x_right + 600)
        in_s, in_n = y_lo - 600, y_hi + 600
        ox0, ox1 = in_w - RWd - RM, in_e + RWd + RM
        oy0, oy1 = in_s - RWd - RM, in_n + RWd + RM
        ring_box = dict(S=(in_w - RWd, in_s - RWd, in_e + RWd, in_s), N=(in_w - RWd, in_n, in_e + RWd, in_n + RWd),
                        W=(in_w - RWd, in_s - RWd, in_w, in_n + RWd), E=(in_e, in_s - RWd, in_e + RWd, in_n + RWd))
        bus_x0, bus_x1 = ox0 + R["m2_sp"] // 2, ox1 - R["m2_sp"] // 2

        # ---- islands, poly, contacts, stubs ------------------------------------------------------
        ie = R["imp_enc_comp"]
        self.box("nplus", -ie, lev_y[0][0] - ie, x_end + ie, lev_y[-1][1] + ie)
        heads = []
        for c, kind in enumerate(cols):
            x0 = cx0[c]
            fx0, fx1 = x0 + end, x0 + end + Lg
            xl, xr = x0 + end - SDg - co // 2, fx1 + SDg + co // 2       # contact columns
            g = gate if kind == "active" else ring_net
            self.box("poly", fx0, lev_y[0][0] - R["poly_endcap"], fx1, head0)
            heads.append((fx0, fx1, g))
            for k, (ya, yb) in enumerate(lev_y):
                self.box("comp", x0, ya, x0 + 2 * end + Lg, yb)
                self.contacts_y(xl, ya + e, yb - e)
                self.contacts_y(xr, ya + e, yb - e)
                if kind == "active":
                    lv = levels[k]
                    self.info["fingers"].append(dict(row=k, g=g, a=lv["s"], b=lv["d"], x=(fx0 + fx1) / 2000,
                                                     w=s.w, l=s.l, dev=lv["dev"]))
                else:
                    self.info["fingers"].append(dict(row=k, g=g, a=ring_net, b=ring_net, x=(fx0 + fx1) / 2000,
                                                     w=s.w, l=s.l, dev="dummy"))
            if kind == "dummy":
                # all terminals on the ring net: one strip per contact column from the top level to the S ring
                for xc in (xl, xr):
                    self.box("m1", xc - strip_w // 2, in_s - 10, xc + strip_w // 2, lev_y[-1][1] - e + m1e)
                continue
            for k, (ya, yb) in enumerate(lev_y):
                lv = levels[k]
                for xc, net in ((xl, lv["s"]), (xr, lv["d"])):
                    top, bot = yb - e + m1e, ya + e - m1e
                    if lv["route"] == "join":         # continuous strip up through the gap into the next level
                        nya, nyb = lev_y[k + 1]
                        self.box("m1", xc - strip_w // 2, bot, xc + strip_w // 2, nyb - e + m1e)
                        ylist = [v for v in bus_y[net] if top < v < nya]
                        for yv in ylist:
                            self.box("m1", xc - land // 2, yv - land // 2, xc + land // 2, yv + land // 2)
                            self.via1(xc, yv)
                        continue
                    if k > 0 and levels[k - 1]["route"] == "join":
                        continue                       # drawn with the level below
                    if lv["route"] == "down":
                        gl, gh = gap_y[k]
                        yv = [v for v in bus_y[net] if gl < v < gh][0]
                        self.box("m1", xc - strip_w // 2, yv - land // 2, xc + strip_w // 2, top)
                    else:                              # up
                        gl, gh = gap_y[k + 1]
                        yv = [v for v in bus_y[net] if gl < v < gh][0]
                        self.box("m1", xc - strip_w // 2, bot, xc + strip_w // 2, yv + land // 2)
                    self.box("m1", xc - land // 2, yv - land // 2, xc + land // 2, yv + land // 2)
                    self.via1(xc, yv)

        # ---- gate heads ------------------------------------------------------------------------
        for (hx0, hx1, g) in heads:
            self.box("poly", hx0, head0, hx1, head0 + head_h)
            self.contacts_x(hx0 + R["poly_enc_co"], hx1 - R["poly_enc_co"], headc)
            mh = R["m1_head_h"] // 2
            self.box("m1", hx0, headc - mh, hx1, headc + mh)
            if g == ring_net:                          # dummy gate: Metal1 straight up into the N ring
                xm = (hx0 + hx1) // 2
                self.box("m1", xm - strip_w // 2, headc, xm + strip_w // 2, in_n + 10)
            else:
                pitchv = v1 + 2 * R["v1_sp"]
                nv = max(1, (hx1 - hx0 - 2 * R["mx_enc_v1"] + 2 * R["v1_sp"]) // pitchv)
                span = nv * v1 + (nv - 1) * (pitchv - v1)
                vx = snap(hx0 + (hx1 - hx0 - span) // 2)
                for i in range(nv):
                    self.via1(vx + v1 // 2 + i * pitchv, ygate)

        # ---- buses, labels, pins ----------------------------------------------------------------
        for net, ys in bus_y.items():
            for yb in ys:
                self.box("m2", bus_x0, yb - BW // 2, bus_x1, yb + BW // 2)
                for xe, side in ((bus_x0, "W"), (bus_x1, "E")):
                    self.text("m2_lbl", net, xe + (200 if side == "W" else -200), yb)
                    self.info["pins"].append(dict(net=net, layer="Metal2", side=side, x=xe / 1000, y=yb / 1000,
                                                  width=s.bus_w))
        for net, xs in straps.items():
            ys = sorted(bus_y[net])
            self.box("m1", xs - land // 2, ys[0] - land // 2, xs + land // 2, ys[-1] + land // 2)
            for yv in ys:
                self.via1(xs, yv)

        # ---- ring ------------------------------------------------------------------------------
        for side in "SNWE":
            x0, y0, x1, y1 = ring_box[side]
            self.box("comp", x0, y0, x1, y1)
            self.box("m1", x0, y0, x1, y1)
            iq = R["imp_to_comp"]
            if side == "S":
                self.box("pplus", ox0, oy0, ox1, y1 + iq)
            elif side == "N":
                self.box("pplus", ox0, y0 - iq, ox1, oy1)
            elif side == "W":
                self.box("pplus", ox0, oy0, x1 + iq, oy1)
            else:
                self.box("pplus", x0 - iq, oy0, ox1, oy1)
            if side in "SN":
                for yc in (y0 + e + co // 2, y1 - e - co // 2):
                    self.contacts_x(x0 + e, x1 - e, yc)
            else:
                for xc in (x0 + e + co // 2, x1 - e - co // 2):
                    self.contacts_y(xc, y0 + RWd + 350, y1 - RWd - 350)
            self.text("m1_lbl", ring_net, (x0 + x1) // 2, (y0 + y1) // 2)
            self.info["pins"].append(dict(net=ring_net, layer="Metal1 ring", side=side,
                                          x=(x0 + x1) / 2000, y=(y0 + y1) / 2000, width=s.ring_w))
        self.box("dualgate", ox0, oy0, ox1, oy1)
        self.box("prbnd", ox0, oy0, ox1, oy1)

        # ---- origin to the lower-left corner, info ----------------------------------------------
        dx, dy = -ox0, -oy0
        self.cell.transform(kdb.Trans(dx, dy))
        for p in self.info["pins"]:
            p["x"] = round(p["x"] + dx / 1000, 3); p["y"] = round(p["y"] + dy / 1000, 3)
        for f in self.info["fingers"]:
            f["x"] = round(f["x"] + dx / 1000, 3)
            f["y"] = round((lev_y[f["row"]][0] + W / 2 + dy) / 1000, 3)
        for k, (ya, yb) in enumerate(lev_y):
            lv = levels[k]
            self.info["rows"].append(dict(row=k, orient="level " + lv["dev"],
                                          comp_y=(round((ya + dy) / 1000, 3), round((yb + dy) / 1000, 3)),
                                          comp_x=(round(dx / 1000, 3), round((x_end + dx) / 1000, 3)),
                                          sd_buses={net: [round((v + dy) / 1000, 3) for v in bus_y[net]]
                                                    for net in (lv["s"], lv["d"])},
                                          gate_buses={gate: round((ygate + dy) / 1000, 3)},
                                          length=x_end / 1000))
        W_, H_ = ox1 - ox0, oy1 - oy0
        if st.get("rotate") == 90:
            # turn the whole drawing by 90 degrees counter-clockwise, origin back to the lower-left corner:
            # (x, y) -> (H - y, x); the shared gate then runs horizontally, the transistors sit side by side
            self.cell.transform(kdb.Trans(kdb.Trans.R90, H_, 0))
            side_map = dict(W="S", E="N", N="W", S="E")
            for p in self.info["pins"]:
                p["x"], p["y"] = round(H_ / 1000 - p["y"], 3), p["x"]
                p["side"] = side_map[p["side"]]
            for f in self.info["fingers"]:
                f["x"], f["y"] = round(H_ / 1000 - f["y"], 3), f["x"]
            for rw in self.info["rows"]:
                rw["orient"] += " (cell rotated 90 deg: y here is x in the cell)"
            W_, H_ = H_, W_
        self.info.update(outline=(0, 0, W_ / 1000, H_ / 1000), width=W_ / 1000, height=H_ / 1000,
                         area=round(W_ * H_ / 1e6, 2), straps=list(straps), w=s.w, l=s.l, model=s.model,
                         ring_net=ring_net, ring=dict(N=True, S=True, E=True, W=True))

    def centroids(self):
        """Per device: number of cells, centroid offset from the stack's centre (x and y, um)."""
        fs = [f for f in self.info["fingers"] if f.get("dev") != "dummy"]
        xc = sum(f["x"] for f in fs) / len(fs)
        yc = sum(f["y"] for f in fs) / len(fs)
        out = {}
        for d in sorted(set(f["dev"] for f in fs)):
            lst = [f for f in fs if f["dev"] == d]
            out[d] = dict(fingers=len(lst), dx_um=round(sum(f["x"] for f in lst) / len(lst) - xc, 3),
                          dy_um=round(sum(f["y"] for f in lst) / len(lst) - yc, 3), drow=0)
        return out
