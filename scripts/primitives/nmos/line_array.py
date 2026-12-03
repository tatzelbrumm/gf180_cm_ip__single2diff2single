# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Gate lines: transistors turned so that their gates are connected by abutment (gf180mcuD 6 V MOS).

Owner, 2026-12-03 (docs/launch/PRIMITIVE_RELAYOUT_TASK.md): "rotate transistors so gates are connected by
abutment". Every transistor (every finger of a device) is one COMP island whose width W runs along x; the
islands of all devices that share a gate net and a gate length sit side by side on ONE horizontal poly line,
so the gates are one piece of poly, with nothing but field poly between the islands. Same orientation for
every island: source on one side of the line, drain on the other.

One line ("up"; a "down" line is the same mirrored in y):

    drain-side buses  Metal2, horizontal, full width: the drain nets, then the gate net
    drain terminals   contact row along each island's top edge, Metal1 pad, Metal1 stub up to its bus
    gate line         poly, height L, through all islands; contact pads at both ends (field poly), Metal1
                      stub from each pad to the gate bus
    source terminals  contact row along each island's bottom edge, Metal1 pad, stub down to its bus
    source-side buses (or, for the ring net on an outer side, the stub runs straight into the ring)

Several lines stack in y, alternating up / down so that the outer lines face the ring with their source side.
Nets with more than one bus are strapped on Metal1 east of the lines. Guard ring, Dualgate, PR_bndry, labels
and pins as in mos_array.py. `rotate=90` turns the whole cell (gate lines vertical, pins on S / N).
"""
try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

from mos_array import MosArray, ArraySpec, R, snap   # noqa: F401


class LineSpec(ArraySpec):
    pass


class LineArray(MosArray):
    """spec.lines: list of dict(gate, l, islands=[dict(dev, w, s, d)]); spec.line_opts: dict(rotate=0|90,
    gap=island gap um, alternate=True)."""

    def _build(self):
        s = self.s
        lo_ = dict(rotate=0, gap=0.40, alternate=True)
        lo_.update(getattr(s, "line_opts", {}) or {})
        um = lambda v: snap(v * 1000)
        co, e, m1e = R["co"], R["comp_enc_co"], R["m1_enc_co"]
        pe = R["poly_enc_co"]
        SDg = (um(s.sd) - co) // 2                               # contact to gate, 0.19 um
        end = snap(max(R["comp_ext_gate"], SDg + co + e))        # terminal length across the line, 0.48 um
        BW, BS = um(s.bus_w), um(s.bus_sp)
        BP = BW + BS
        v1 = R["v1"]; land = v1 + 2 * R["mx_enc_v1"]
        strip = co + 2 * m1e
        GX = um(lo_["gap"])                                      # island to island (>= DF.3a_MV 0.36)
        PADG = 400                                               # outer island to gate contact column
        PADW = co + 2 * pe                                       # gate pad width (poly)
        ring_net = s.ring_net
        lines = s.lines
        nl = len(lines)
        orient = [(-1 if (lo_["alternate"] and i % 2 == 1) else 1) for i in range(nl)]

        # ---- per line plan, local coordinates (source side at y < 0 .. drain side) -------------------------
        plans = []
        for i, ln in enumerate(lines):
            Lg = um(ln["l"])
            x = 0
            isl = []
            for d in ln["islands"]:
                w = um(d["w"])
                isl.append(dict(d, x0=x, x1=x + w))
                x += w + GX
            x_last = x - GX
            src_out = (i == 0 and orient[i] == 1) or (i == nl - 1 and orient[i] == -1)   # source side faces a ring
            drn_out = (i == nl - 1 and orient[i] == 1) or (i == 0 and orient[i] == -1 and nl == 1)
            ytop = 2 * end + Lg
            d_nets, s_nets = [], []
            for d in isl:
                if d["d"] not in d_nets and not (d["d"] == ring_net and drn_out):
                    d_nets.append(d["d"])
                if d["s"] not in s_nets and not (d["s"] == ring_net and src_out):
                    s_nets.append(d["s"])
            g = ln["gate"]
            if g not in d_nets:
                d_nets.append(g)
            yd = {net: ytop + 400 + BW // 2 + j * BP for j, net in enumerate(d_nets)}
            ys = {net: -400 - BW // 2 - j * BP for j, net in enumerate(s_nets)}
            lo = min([v - BW // 2 for v in ys.values()] + [-R["poly_endcap"]])
            hi = max([v + BW // 2 for v in yd.values()] + [ytop])
            px0 = -PADG - PADW                                    # poly line extent incl. pads
            px1 = x_last + PADG + PADW
            plans.append(dict(Lg=Lg, isl=isl, x_last=x_last, ytop=ytop, yd=yd, ys=ys, lo=lo, hi=hi,
                              px0=px0, px1=px1, src_out=src_out, drn_out=drn_out))
        # common x origin: centre the lines on the longest one
        xmax = max(p["px1"] - p["px0"] for p in plans)
        for p in plans:
            p["dx"] = snap((xmax - (p["px1"] - p["px0"])) / 2) - p["px0"]
        # stack the lines
        RG = um(s.row_gap)
        yoff, top = [], None
        for i, p in enumerate(plans):
            lo, hi = (p["lo"], p["hi"]) if orient[i] == 1 else (-p["hi"], -p["lo"])
            y0 = -lo if top is None else top + RG - lo
            yoff.append(y0)
            top = y0 + hi
        Y = lambda i, y: yoff[i] + orient[i] * y
        X = lambda i, x: plans[i]["dx"] + x

        buses = {}
        for i, p in enumerate(plans):
            for net, yy in list(p["yd"].items()) + list(p["ys"].items()):
                buses.setdefault(net, []).append(Y(i, yy))
        strap_nets = [n for n, ys in buses.items() if len(ys) > 1 and n != ring_net]
        x_lines_end = xmax
        strap_pitch = land + um(s.strap_sp)
        straps = {net: x_lines_end + 600 + k * strap_pitch + land // 2 for k, net in enumerate(strap_nets)}
        x_right = (max(straps.values()) + land // 2) if straps else x_lines_end

        RWd, RM, SG = um(s.ring_w), um(s.ring_margin), um(s.side_gap)
        y_lo = min(min(Y(i, p["lo"]), Y(i, p["hi"])) for i, p in enumerate(plans))
        y_hi = max(max(Y(i, p["lo"]), Y(i, p["hi"])) for i, p in enumerate(plans))
        in_w, in_e = -SG, max(x_lines_end + SG, x_right + 600)
        in_s, in_n = y_lo - 600, y_hi + 600
        ox0, ox1 = in_w - RWd - RM, in_e + RWd + RM
        oy0, oy1 = in_s - RWd - RM, in_n + RWd + RM
        ring_box = dict(S=(in_w - RWd, in_s - RWd, in_e + RWd, in_s), N=(in_w - RWd, in_n, in_e + RWd, in_n + RWd),
                        W=(in_w - RWd, in_s - RWd, in_w, in_n + RWd), E=(in_e, in_s - RWd, in_e + RWd, in_n + RWd))
        bus_x0, bus_x1 = ox0 + R["m2_sp"] // 2, ox1 - R["m2_sp"] // 2

        # ---- draw the lines --------------------------------------------------------------------------
        ie = R["imp_enc_comp"]
        for i, p in enumerate(plans):
            Lg, ytop = p["Lg"], p["ytop"]
            g = lines[i]["gate"]
            self.box("nplus", X(i, -ie), Y(i, -ie), X(i, p["x_last"] + ie), Y(i, ytop + ie))
            self.box("poly", X(i, p["px0"]), Y(i, end), X(i, p["px1"]), Y(i, end + Lg))
            # gate pads at both ends: contacts in the poly, Metal1, stub to the gate bus (drain side)
            for xc in (p["px0"] + PADW // 2, p["px1"] - PADW // 2):
                y_a, y_b = end + pe, end + Lg - pe
                ya, yb = sorted((Y(i, y_a), Y(i, y_b)))
                self.contacts_y(X(i, xc), ya, yb)
                self.box("m1", X(i, xc) - strip // 2, Y(i, end + pe - m1e), X(i, xc) + strip // 2,
                         Y(i, p["yd"][g] + land // 2))
                self.box("m1", X(i, xc) - land // 2, Y(i, p["yd"][g] - land // 2), X(i, xc) + land // 2,
                         Y(i, p["yd"][g] + land // 2))
                self.via1(X(i, xc), Y(i, p["yd"][g]))
            for d in p["isl"]:
                x0, x1 = d["x0"], d["x1"]
                self.box("comp", X(i, x0), Y(i, 0), X(i, x1), Y(i, ytop))
                xm = (x0 + x1) // 2
                self.info["fingers"].append(dict(row=i, g=g, a=d["s"], b=d["d"], x=X(i, xm) / 1000,
                                                 y=Y(i, ytop // 2) / 1000, w=(x1 - x0) / 1000, l=Lg / 1000,
                                                 dev=d.get("dev", "?")))
                for side, net, yc in (("s", d["s"], e + co // 2), ("d", d["d"], ytop - e - co // 2)):
                    ya, yb = sorted((Y(i, yc - co // 2), Y(i, yc + co // 2)))
                    self.contacts_x(X(i, x0 + e), X(i, x1 - e), (ya + yb) // 2)
                    self.box("m1", X(i, x0 + e - m1e), Y(i, yc - co // 2 - m1e), X(i, x1 - e + m1e),
                             Y(i, yc + co // 2 + m1e))
                    sw = min(land, (x1 - x0) - 2 * (e - m1e))
                    if side == "s" and net == ring_net and p["src_out"]:
                        edge = in_s if orient[i] == 1 else in_n
                        self.box("m1", X(i, xm) - sw // 2, Y(i, yc), X(i, xm) + sw // 2, edge - orient[i] * 10)
                        continue
                    if side == "d" and net == ring_net and p["drn_out"]:
                        edge = in_n if orient[i] == 1 else in_s
                        self.box("m1", X(i, xm) - sw // 2, Y(i, yc), X(i, xm) + sw // 2, edge + orient[i] * 10)
                        continue
                    yb_ = p["ys"][net] if side == "s" else p["yd"][net]
                    self.box("m1", X(i, xm) - sw // 2, Y(i, yc), X(i, xm) + sw // 2, Y(i, yb_))
                    self.box("m1", X(i, xm) - land // 2, Y(i, yb_ - land // 2), X(i, xm) + land // 2,
                             Y(i, yb_ + land // 2))
                    self.via1(X(i, xm), Y(i, yb_))
            # buses
            for net, yy in list(p["yd"].items()) + list(p["ys"].items()):
                gy = Y(i, yy)
                self.box("m2", bus_x0, gy - BW // 2, bus_x1, gy + BW // 2)
                for xe, side in ((bus_x0, "W"), (bus_x1, "E")):
                    self.text("m2_lbl", net, xe + (200 if side == "W" else -200), gy)
                    self.info["pins"].append(dict(net=net, layer="Metal2", side=side, row=i,
                                                  x=xe / 1000, y=gy / 1000, width=s.bus_w))
                if net == ring_net:
                    for side in "WE":
                        bx0, _, bx1, _ = ring_box[side]
                        self.via1((bx0 + bx1) // 2, gy)
            self.info["rows"].append(dict(row=i, orient=("up" if orient[i] == 1 else "down") + f", gate {g}",
                                          comp_y=tuple(sorted((Y(i, 0) / 1000, Y(i, ytop) / 1000))),
                                          comp_x=(X(i, 0) / 1000, X(i, p["x_last"]) / 1000),
                                          sd_buses={k: Y(i, v) / 1000 for k, v in list(p["ys"].items()) +
                                                    [(k2, v2) for k2, v2 in p["yd"].items() if k2 != g]},
                                          gate_buses={g: Y(i, p["yd"][g]) / 1000},
                                          length=(p["px1"] - p["px0"]) / 1000))
        for net, xs in straps.items():
            ys = sorted(buses[net])
            self.box("m1", xs - land // 2, ys[0] - land // 2, xs + land // 2, ys[-1] + land // 2)
            for yv in ys:
                self.via1(xs, yv)

        # ---- ring, Dualgate, PR boundary ------------------------------------------------------------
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

        # ---- origin lower left; optional rotation --------------------------------------------------
        dx, dy = -ox0, -oy0
        self.cell.transform(kdb.Trans(dx, dy))
        for pn in self.info["pins"]:
            pn["x"] = round(pn["x"] + dx / 1000, 3); pn["y"] = round(pn["y"] + dy / 1000, 3)
        for f in self.info["fingers"]:
            f["x"] = round(f["x"] + dx / 1000, 3); f["y"] = round(f["y"] + dy / 1000, 3)
        W_, H_ = ox1 - ox0, oy1 - oy0
        if lo_["rotate"] == 90:
            self.cell.transform(kdb.Trans(kdb.Trans.R90, H_, 0))
            side_map = dict(W="S", E="N", N="W", S="E")
            for pn in self.info["pins"]:
                pn["x"], pn["y"] = round(H_ / 1000 - pn["y"], 3), pn["x"]
                pn["side"] = side_map[pn["side"]]
            for f in self.info["fingers"]:
                f["x"], f["y"] = round(H_ / 1000 - f["y"], 3), f["x"]
            for rw in self.info["rows"]:
                rw["orient"] += " (cell rotated 90 deg)"
            W_, H_ = H_, W_
        self.info.update(outline=(0, 0, W_ / 1000, H_ / 1000), width=W_ / 1000, height=H_ / 1000,
                         area=round(W_ * H_ / 1e6, 2), straps=list(straps), w=s.w, l=s.l, model=s.model,
                         ring_net=ring_net, ring=dict(N=True, S=True, E=True, W=True),
                         abutment=[dict(line=i, gate=lines[i]["gate"], l=lines[i]["l"],
                                        islands=len(lines[i]["islands"])) for i in range(nl)])

    def centroids(self):
        fs = [f for f in self.info["fingers"] if f.get("dev") not in ("dummy", "*")]
        out = {}
        for d in sorted(set(f["dev"] for f in fs)):
            lst = [f for f in fs if f["dev"] == d]
            grp = [f for f in fs if f["g"] == lst[0]["g"] and f["l"] == lst[0]["l"]]
            xc = sum(f["x"] for f in grp) / len(grp)
            yc = sum(f["y"] for f in grp) / len(grp)
            out[d] = dict(fingers=len(lst), dx_um=round(sum(f["x"] for f in lst) / len(lst) - xc, 3),
                          dy_um=round(sum(f["y"] for f in lst) / len(lst) - yc, 3), drow=0)
        return out
