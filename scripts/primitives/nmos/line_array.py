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
    """spec.lines: list of dict(gate, l, islands=[dict(dev, w, s, d)], lying=[dict(dev, w, l, s, d, g, side)]);
    spec.line_opts: dict(rotate=0|90, gap=island gap um, alternate=True, orient=[+1|-1 per line],
    share=False, tb=0.40, ring_gap=0.60).

    share=True: the two sides of neighbouring lines that face each other get ONE set of buses between them
    (nets of the lower line only, then nets of both, then nets of the upper line only), instead of one set per
    line. orient: +1 = source below / drain above, -1 = mirrored. tb: COMP edge to the first bus, um.
    lying: devices turned the other way (gate length along x, W along y), in a band beyond the buses of a side
    that faces the ring; their gate contacts sit on the poly next to the island, towards the buses."""

    def _build(self):
        s = self.s
        lo_ = dict(rotate=0, gap=0.40, alternate=True, share=False, tb=0.40, orient=None, ring_gap=0.60)
        lo_.update(getattr(s, "line_opts", {}) or {})
        um = lambda v: snap(v * 1000)
        co, e, m1e = R["co"], R["comp_enc_co"], R["m1_enc_co"]
        pe = R["poly_enc_co"]
        SDg = (um(s.sd) - co) // 2                               # contact to gate, 0.19 um
        end = snap(max(R["comp_ext_gate"], SDg + co + e))        # terminal length across the line, 0.48 um
        BW, BS = um(s.bus_w), um(s.bus_sp)
        BP = BW + BS
        TB = um(lo_["tb"])                                       # COMP edge to the first bus
        v1 = R["v1"]; land = v1 + 2 * R["mx_enc_v1"]
        strip = co + 2 * m1e
        GX = um(lo_["gap"])                                      # island to island (>= DF.3a_MV 0.36)
        PADG = 400                                               # outer island to gate contact column
        PADW = co + 2 * pe                                       # gate pad width (poly)
        EC = R["poly_endcap"]
        RG = um(s.row_gap)
        M1S = R["m1_sp"]
        M1W = 230                                                # M1.1 minimum width
        LY_PAD, LY_CO = pe + co + pe, R["polyco_comp"]           # lying device: gate contact pad, contact to COMP
        ring_net = s.ring_net
        ring = dict(N=True, S=True, E=True, W=True)
        ring.update(getattr(s, "ring", None) or {})
        DSTRAP = lo_.get("dummy_strap", True)     # D = S = ring-net dummies: Metal1 strap over the island
        RUNS = lo_.get("runs", True)              # adjacent same-net terminals: one contact line, one stub
        BUS_ORDER = lo_.get("bus_order", True)    # shared buses ordered for the least stub crossing
        SPLIT = lo_.get("split", True)            # crossing stubs of facing lines share the overlap
        GVIAS = int(lo_.get("gate_vias", 3))      # gate connections: up to this many vias where there is room
        GSNAP = lo_.get("gate_snap", False)       # gate vias may sit right on a facing line's gate vias (needed when
                                                  # facing lines differ in length by less than a via pitch, e.g. the
                                                  # v8 input sink with BN's 6.075 um fingers); off: cells as released
        TRIM = lo_.get("trim", True)              # buses only as long as their landings (owner, 9 Dec, 2nd review)
        INTERNAL = set(lo_.get("internal", []))   # nets that get a bus but no pin (internal nodes, e.g. a switch node)
        TAPS = lo_.get("taps", False)             # a shared channel of the ring net only: P+ tap strip
        lines = s.lines
        nl = len(lines)
        orient = list(lo_["orient"]) if lo_["orient"] else \
            [(-1 if (lo_["alternate"] and i % 2 == 1) else 1) for i in range(nl)]
        share = lo_["share"]
        gh = lambda n: n * BP - BS if n else 0                   # height of a group of n buses

        # ---- per line plan, local coordinates (source side at y < 0 .. drain side at y > ytop) ---------------
        plans = []
        for i, ln in enumerate(lines):
            o = orient[i]
            Lg = um(ln["l"])
            x = 0
            isl = []
            for d in ln["islands"]:
                w = um(d["w"])
                isl.append(dict(d, x0=x, x1=x + w))
                x += w + GX
            x_last = x - GX
            ytop = 2 * end + Lg
            bot, top = ("s", "d") if o == 1 else ("d", "s")      # local side facing global bottom / top
            out = set()
            if i == 0 and ring["S"]:
                out.add(bot)
            if i == nl - 1 and ring["N"]:
                out.add(top)
            ly = [dict(d, side=d.get("side", "d"), W=um(d["w"]), L=um(d["l"])) for d in ln.get("lying", [])]
            for q in ly:
                assert q["side"] in out, "lying devices only on a side that faces the ring"
                q["len"] = 2 * end + q["L"]
            ly_sides = {q["side"] for q in ly}
            need = {"s": [], "d": []}

            def add(side, net, island=True):
                # a ring-net terminal on a ring side goes straight into the ring, unless lying devices sit there
                if net == ring_net and side in out and not (island and side in ly_sides):
                    return
                if net not in need[side]:
                    need[side].append(net)
            local = set(ln.get("local", []))
            for d in isl:
                d["strap"] = DSTRAP and d["s"] == d["d"] == ring_net
                if d["s"] not in local:
                    add("s", d["s"])
                if d["d"] not in local and not d["strap"]:
                    add("d", d["d"])
            add("d", ln["gate"])
            for q in ly:
                for t in ("s", "d", "g"):
                    add(q["side"], q[t], island=False)
            if ly:
                tot = sum(q["len"] for q in ly) + GX * (len(ly) - 1)
                xs = snap((x_last - tot) / 2)
                for q in ly:
                    q["x0"] = xs
                    q["x1"] = xs + q["len"]
                    xs = q["x1"] + GX
            px0 = -PADG - PADW                                    # poly line extent incl. pads
            px1 = x_last + PADG + PADW
            ex0 = min([px0] + [q["x0"] for q in ly])
            ex1 = max([px1] + [q["x1"] for q in ly])
            plans.append(dict(o=o, Lg=Lg, isl=isl, x_last=x_last, ytop=ytop, bot=bot, top=top, out=out, need=need,
                              ly=ly, px0=px0, px1=px1, ex0=ex0, ex1=ex1, local=local))

        def ext(p, side):
            """Extent of a line's own bus group (and lying band) beyond its COMP edge on a local side."""
            n = len(p["need"][side])
            base = (TB + gh(n)) if n else 0
            if side == "s":
                base = max(base, EC)
            base = max(base, lo_.get("min_ext", 0))
            lys = [q for q in p["ly"] if q["side"] == side]
            if lys:
                band0 = (TB + gh(n) + 400) if n else TB
                base = band0 + LY_PAD + LY_CO + max(q["W"] for q in lys) + EC
            return base

        def merged(k):
            lower = plans[k]["need"][plans[k]["top"]]
            upper = plans[k + 1]["need"][plans[k + 1]["bot"]]
            both = [n for n in lower if n in upper]
            if BUS_ORDER and 1 < len(both) <= 6:                 # the order of the shared buses with the least
                import itertools                                 # crossing between facing stubs (x overlap)
                pl, pu = plans[k], plans[k + 1]
                lo_t = [(pl["dx"] + d["x0"], pl["dx"] + d["x1"], d[pl["top"]]) for d in pl["isl"] if d[pl["top"]] in both]
                up_t = [(pu["dx"] + d["x0"], pu["dx"] + d["x1"], d[pu["bot"]]) for d in pu["isl"]
                        if d[pu["bot"]] in both]

                def cost(order):
                    ix = {n: j for j, n in enumerate(order)}
                    c = 0
                    for (a0, a1, na) in lo_t:
                        for (b0, b1, nb) in up_t:
                            if na != nb and ix[na] > ix[nb]:
                                c += max(0, min(a1, b1) - max(a0, b0))
                    return c
                both = list(min(itertools.permutations(both), key=lambda o: (cost(o), [both.index(n) for n in o])))
            return ([n for n in lower if n not in upper] + both
                    + list(reversed([n for n in upper if n not in lower])))

        # common x origin: centre the lines on the longest one
        xmax = max(p["ex1"] - p["ex0"] for p in plans)
        for p in plans:
            al = lines[plans.index(p)].get("align", "centre")   # a line may sit at the west or east end instead
            off = {"west": 0, "east": xmax - (p["ex1"] - p["ex0"])}.get(al, snap((xmax - (p["ex1"] - p["ex0"])) / 2))
            p["dx"] = off - p["ex0"]

        # ---- stack the lines and place the buses (global y) -------------------------------------------
        yoff, busy = [], [dict(s={}, d={}) for _ in range(nl)]
        gap_nets = {}
        TROWS = int(lo_.get("tap_rows", 1))                      # tap strip: one contact row, as wide as the ring;
        TW = um(s.ring_w) if TROWS == 1 else snap(2 * co + R["co_sp"] + 2 * e)   # two rows where LU.7 needs them
        TG = R["imp_enc_comp"] + R["imp_to_comp"] + 10           # N+ of the islands, P+ of the strip: 0.40 um
        taps = []                                                # (y0, y1) of the tap strips
        tap_side = {}                                            # (line, local side) -> (y0, y1) of its strip
        y = ext(plans[0], plans[0]["bot"])
        for i, p in enumerate(plans):
            core0 = y
            yoff.append(core0 if p["o"] == 1 else core0 + p["ytop"])
            y = core0 + p["ytop"]
            if i < nl - 1:
                q = plans[i + 1]
                if share and TAPS and merged(i) == [ring_net]:
                    ty0 = y + TG
                    taps.append((ty0, ty0 + TW))
                    tap_side[(i, p["top"])] = tap_side[(i + 1, q["bot"])] = (ty0, ty0 + TW)
                    gap_nets[i] = ["P+ tap " + ring_net]
                    y = ty0 + TW + TG
                elif share:
                    nets = merged(i)
                    gap_nets[i] = nets
                    for j, net in enumerate(nets):
                        gy = y + TB + BW // 2 + j * BP
                        if net in p["need"][p["top"]]:
                            busy[i][p["top"]][net] = gy
                        if net in q["need"][q["bot"]]:
                            busy[i + 1][q["bot"]][net] = gy
                    y += (TB + gh(len(nets)) + TB) if nets else RG + 2 * EC
                else:
                    for j, net in enumerate(p["need"][p["top"]]):
                        busy[i][p["top"]][net] = y + TB + BW // 2 + j * BP
                    y += ext(p, p["top"]) + RG + ext(q, q["bot"])
                    for j, net in enumerate(q["need"][q["bot"]]):
                        busy[i + 1][q["bot"]][net] = y - TB - BW // 2 - j * BP
        for j, net in enumerate(plans[0]["need"][plans[0]["bot"]]):
            busy[0][plans[0]["bot"]][net] = (yoff[0] if plans[0]["o"] == 1 else yoff[0] - plans[0]["ytop"]) \
                - TB - BW // 2 - j * BP
        pl = plans[-1]
        for j, net in enumerate(pl["need"][pl["top"]]):
            busy[nl - 1][pl["top"]][net] = y + TB + BW // 2 + j * BP
        y += ext(pl, pl["top"])
        y_lo, y_hi = 0, y
        Y = lambda i, yy: yoff[i] + plans[i]["o"] * yy
        X = lambda i, xx: plans[i]["dx"] + xx
        gdir = lambda i, side: plans[i]["o"] * (1 if side == "d" else -1)   # global direction away from COMP

        buses = {}                                               # net -> list of (global y, line index)
        for i in range(nl):
            for side in "ds":                                    # drain side first (strap order as before)
                for net, gy in busy[i][side].items():
                    if all(abs(gy - g0) > 1 for g0, _ in buses.get(net, [])):
                        buses.setdefault(net, []).append((gy, i))
        strap_nets = [n for n, ys in buses.items() if len(ys) > 1 and n != ring_net]
        x_lines_end = xmax
        strap_pitch = land + um(s.strap_sp)
        straps = {net: x_lines_end + 600 + k * strap_pitch + land // 2 for k, net in enumerate(strap_nets)}
        x_right = (max(straps.values()) + land // 2) if straps else x_lines_end

        RWd, RM, SG = um(s.ring_w), um(s.ring_margin), um(s.side_gap)
        RGP = um(lo_["ring_gap"])                                # outermost bus / band / strap to the ring
        in_w, in_e = -SG, max(x_lines_end + SG, x_right + RGP)
        in_s, in_n = y_lo - RGP, y_hi + RGP
        OMx = um(lo_.get("open_margin", 0.40))                   # content to outline without ring (DV.8: poly 0.40)
        ox0 = (in_w - RWd - RM) if ring["W"] else -OMx
        ox1 = (in_e + RWd + RM) if ring["E"] else max(x_lines_end, x_right) + OMx
        oy0 = (in_s - RWd - RM) if ring["S"] else y_lo - OMx
        oy1 = (in_n + RWd + RM) if ring["N"] else y_hi + OMx
        iqo = R["imp_to_comp"]                                   # at an open side the ring bars stop this far inside
        rx0 = in_w - RWd if ring["W"] else ox0 + iqo             # (their P+ still extends beyond COMP, PP.5di)
        rx1 = in_e + RWd if ring["E"] else ox1 - iqo
        ry0 = in_s - RWd if ring["S"] else oy0 + iqo
        ry1 = in_n + RWd if ring["N"] else oy1 - iqo
        ring_box = dict(S=(rx0, in_s - RWd, rx1, in_s), N=(rx0, in_n, rx1, in_n + RWd),
                        W=(in_w - RWd, ry0, in_w, ry1), E=(in_e, ry0, in_e + RWd, ry1))
        bus_x0, bus_x1 = ox0 + R["m2_sp"] // 2, ox1 - R["m2_sp"] // 2

        # ---- stubs (Metal1, vertical), collected first so that crossings in a shared gap can be resolved ----
        stubs = []

        VV = R["v1"] + R["v1_sp"]
        NV_MAX = int(lo_.get("nv_max") or 999)                   # owner, 9 Dec (2nd review): via strips over the
                                                                 # full width of the Metal1 contact line
        vland = lambda n: n * VV - R["v1_sp"] + 2 * R["mx_enc_v1"]   # Metal1 under a row of n vias

        def stub(net, x, xmin, xmax_, ya, yb, w, yend=None, via=True, nv=1, pad=None):
            """pad: (x0, x1) of the terminal's Metal1 pad; a wide stub (nv vias) stays inside it."""
            stubs.append(dict(net=net, x=x, xmin=xmin, xmax=xmax_, ya=ya, yb=yb, w=w,
                              yend=yb if yend is None else yend, via=via, nv=nv, nv0=nv, pad=pad, line=cur_line[0]))

        def fit_nv(pw):
            """Vias in a row on a stub as wide as the terminal pad allows."""
            return max(1, min(NV_MAX, (pw - 2 * R["mx_enc_v1"] + R["v1_sp"]) // VV))

        def set_nv(t, n):
            t["nv"] = n
            px0, px1 = t["pad"]
            t["w"] = max(strip, vland(n)) if n > 1 else t["w0"]
            if n > 1 and n == fit_nv(px1 - px0):
                t["w"] = px1 - px0                               # the full contact line
            lo, hi = px0 + t["w"] // 2, px1 - t["w"] // 2
            if hi < lo:
                lo = hi = (px0 + px1) // 2
            t["xmin"], t["xmax"] = lo, hi
            t["x"] = min(max(t["x"], lo), hi)

        ie = R["imp_enc_comp"]
        cur_line = [0]
        for i, p in enumerate(plans):
            cur_line[0] = i
            Lg, ytop, o = p["Lg"], p["ytop"], p["o"]
            g = lines[i]["gate"]
            gy = busy[i]["d"][g]
            for xc, inward in ((p["px0"] + PADW // 2, 1), (p["px1"] - PADW // 2, -1)):
                stub(g, X(i, xc), X(i, xc), X(i, xc), Y(i, end + pe - m1e), gy, strip,
                     yend=gy + gdir(i, "d") * (land // 2))
                stubs[-1]["inward"] = inward
            runs_ = []                                           # (side, net, first island, last island)
            for side in "sd":
                for k_, d in enumerate(p["isl"]):
                    net = d[side]
                    if (side == "d" and d["strap"]) or net in p["local"]:
                        continue                                 # drawn with the pads (strap / local bridge)
                    if RUNS and runs_ and runs_[-1][0] == side and runs_[-1][1] == net and runs_[-1][3] == k_ - 1:
                        runs_[-1][3] = k_
                    else:
                        runs_.append([side, net, k_, k_])
            p["runs"] = runs_
            for side, net, ka, kb in runs_:
                x0, x1 = p["isl"][ka]["x0"], p["isl"][kb]["x1"]
                xm = (x0 + x1) // 2
                sw = min(land, (x1 - x0) - 2 * (e - m1e))
                lo_x, hi_x = (X(i, x0 + land // 2), X(i, x1 - land // 2)) if x1 - x0 >= land else (X(i, xm),) * 2
                pad = (X(i, x0 + e - m1e), X(i, x1 - e + m1e))
                nv = fit_nv(pad[1] - pad[0])
                yc = e + co // 2 if side == "s" else ytop - e - co // 2
                if True:
                    if net == ring_net and (i, side) in tap_side:
                        ty0, ty1 = tap_side[(i, side)]
                        edge = ty0 if gdir(i, side) > 0 else ty1
                        stub(net, X(i, xm), X(i, xm), X(i, xm), Y(i, yc), edge + gdir(i, side) * 10,
                             max(sw, pad[1] - pad[0]), via=False)
                        continue
                    if net == ring_net and side in p["out"] and net not in busy[i][side]:
                        edge = in_n if gdir(i, side) > 0 else in_s
                        stub(net, X(i, xm), X(i, xm), X(i, xm), Y(i, yc), edge + gdir(i, side) * 10,
                             max(sw, pad[1] - pad[0]), via=False)
                        continue
                    stub(net, X(i, xm), lo_x, hi_x, Y(i, yc), busy[i][side][net], sw, nv=nv, pad=pad)
            # lying devices: band beyond the buses of their side
            for q in p["ly"]:
                sd = q["side"]
                n = len(p["need"][sd])
                band0 = (TB + gh(n) + 400) if n else TB
                base = (ytop + band0) if sd == "d" else -band0
                dr = 1 if sd == "d" else -1                      # local direction away from the line
                LY = lambda rel: Y(i, base + dr * rel)
                W_, L_ = q["W"], q["L"]
                xg0 = q["x0"] + end
                i0, i1 = LY_PAD + LY_CO, LY_PAD + LY_CO + W_
                self.box("nplus", X(i, q["x0"] - ie), LY(i0 - ie), X(i, q["x1"] + ie), LY(i1 + ie))
                self.box("comp", X(i, q["x0"]), LY(i0), X(i, q["x1"]), LY(i1))
                self.box("poly", X(i, xg0), LY(0), X(i, xg0 + L_), LY(i1 + EC))
                ya_, yb_ = sorted((LY(i0 + e), LY(i1 - e)))
                for tnet, xc in ((q["s"], xg0 - SDg - co // 2), (q["d"], xg0 + L_ + SDg + co // 2)):
                    self.contacts_y(X(i, xc), ya_, yb_)
                    self.box("m1", X(i, xc) - strip // 2, LY(i0 + e - m1e), X(i, xc) + strip // 2, LY(i1 - e + m1e))
                    if tnet == ring_net and sd in p["out"]:
                        edge = in_n if gdir(i, sd) > 0 else in_s
                        stub(tnet, X(i, xc), X(i, xc), X(i, xc), LY((i0 + i1) // 2), edge + gdir(i, sd) * 10, strip,
                             via=False)
                    else:
                        stub(tnet, X(i, xc), X(i, xc), X(i, xc), LY((i0 + i1) // 2), busy[i][sd][tnet], strip)
                gx0, gx1 = xg0 + 500, xg0 + L_ - 500
                if gx1 - gx0 < co:
                    gx0 = gx1 = xg0 + L_ // 2
                self.contacts_x(X(i, gx0), X(i, max(gx1, gx0 + co)), LY(pe + co // 2))
                self.box("m1", X(i, gx0) - co // 2 - m1e, LY(pe - m1e), X(i, max(gx1, gx0 + co)) + co // 2 + m1e,
                         LY(pe + co + m1e))
                gxm = X(i, xg0 + L_ // 2)
                stub(q["g"], gxm, X(i, gx0 + land // 2), X(i, max(gx1, gx0 + land) - land // 2), LY(pe + co // 2),
                     busy[i][sd][q["g"]], strip)
                self.info["fingers"].append(dict(row=i, g=q["g"], a=q["s"], b=q["d"],
                                                 x=X(i, (q["x0"] + q["x1"]) // 2) / 1000,
                                                 y=LY((i0 + i1) // 2) / 1000, w=W_ / 1000, l=L_ / 1000,
                                                 dev=q.get("dev", "?"), lying=True))

        for t in stubs:
            t["w0"] = t["w"]
            if t["pad"] is not None:
                set_nv(t, t["nv"])

        def lnd(t):
            """Landing at the bus: centre and width (a gate stub's landing may be wider than its body)."""
            if "lw" in t:
                return t["lx"], t["lw"]
            return t["x"], max(land, t["w"])

        def vxs(t):
            lx = lnd(t)[0]
            return [lx + (2 * k - (t["nv"] - 1)) * VV // 2 for k in range(t["nv"])]

        # fixed Metal1: the islands' terminal pads (a stub of the facing line may land next to them)
        pads = []
        extra_m1 = []                                            # dummy straps, local bridges (drawn as they are)
        for i, p in enumerate(plans):
            ytp = p["ytop"]
            for d in p["isl"]:
                for net, yc in ((d["s"], e + co // 2), (d["d"], ytp - e - co // 2)):
                    ya, yb = sorted((Y(i, yc - co // 2 - m1e), Y(i, yc + co // 2 + m1e)))
                    pads.append(dict(net=net, fixed=[(X(i, d["x0"] + e - m1e), ya, X(i, d["x1"] - e + m1e), yb)],
                                     via=False))
                if d["strap"]:                                   # D = S dummy: one Metal1 plate over the island
                    ya, yb = sorted((Y(i, e - m1e), Y(i, ytp - e + m1e)))
                    extra_m1.append(dict(net=ring_net, via=False,
                                         fixed=[(X(i, d["x0"] + e - m1e), ya, X(i, d["x1"] - e + m1e), yb)]))
            for net in sorted(p["local"]):                       # series node: bridge between adjacent terminals
                for side, yc in (("s", e + co // 2), ("d", ytp - e - co // 2)):
                    k_ = [k for k, d in enumerate(p["isl"]) if d[side] == net]
                    if not k_:
                        continue
                    assert k_ == list(range(k_[0], k_[-1] + 1)) and len(k_) > 1, \
                        f"local net {net}: terminals must be adjacent on one side"
                    ya, yb = sorted((Y(i, yc - co // 2 - m1e), Y(i, yc + co // 2 + m1e)))
                    extra_m1.append(dict(net=net, via=False,
                                         fixed=[(X(i, p["isl"][k_[0]]["x0"] + e - m1e), ya,
                                                 X(i, p["isl"][k_[-1]]["x1"] - e + m1e), yb)]))
            for side, net, ka, kb in p["runs"]:                  # a run's terminals: one contact line
                if kb > ka:
                    yc = e + co // 2 if side == "s" else ytp - e - co // 2
                    ya, yb = sorted((Y(i, yc - co // 2 - m1e), Y(i, yc + co // 2 + m1e)))
                    extra_m1.append(dict(net=net, via=False, run=True,
                                         fixed=[(X(i, p["isl"][ka]["x0"] + e - m1e), ya,
                                                 X(i, p["isl"][kb]["x1"] - e + m1e), yb)]))
        pads += extra_m1

        def rects(t):
            if "fixed" in t:
                return t["fixed"]
            out = [(t["x"] - t["w"] // 2, min(t["ya"], t["yend"]), t["x"] + t["w"] // 2, max(t["ya"], t["yend"]))]
            if t["via"]:
                lx, lw = lnd(t)
                out.append((lx - lw // 2, t["yb"] - land // 2, lx + lw // 2, t["yb"] + land // 2))
            return out

        def clash(a, b):
            """Different nets closer than M1.2a; same net: a gap narrower than M1.2a, or two vias on one bus
            closer than V1.2a without being the same via."""
            same = a["net"] == b["net"]
            if same and a["via"] and b["via"] and a["yb"] == b["yb"] and \
                    any(0 < abs(xa - xb) < VV for xa in vxs(a) for xb in vxs(b)):
                return True
            pad_pair = same and ("fixed" in a or "fixed" in b)
            for (ax0, ay0, ax1, ay1) in rects(a):
                for (bx0, by0, bx1, by1) in rects(b):
                    gx, gy = max(bx0 - ax1, ax0 - bx1), max(by0 - ay1, ay0 - by1)
                    if pad_pair and -gx >= M1W and 0 < gy < M1S:
                        continue                                 # same-net pad above / below: bridged below
                    g = (gx * gx + gy * gy) ** 0.5 if (gx > 0 and gy > 0) else max(gx, gy)   # corners: Euclidean
                    if (0 < g < M1S) if same else (g < M1S):
                        return True
            return False

        others = lambda a: [b for b in stubs if b is not a] + pads

        def bridges():
            out = []
            for t in stubs:
                for q in pads:
                    if q["net"] != t["net"]:
                        continue
                    for (ax0, ay0, ax1, ay1) in rects(t):
                        for (bx0, by0, bx1, by1) in q["fixed"]:
                            gx, gy = max(bx0 - ax1, ax0 - bx1), max(by0 - ay1, ay0 - by1)
                            if -gx >= M1W and 0 < gy < M1S:
                                out.append((max(ax0, bx0), min(ay1, by1), min(ax1, bx1), max(ay0, by0)))
            return out

        moved = 0
        if SPLIT:                                                # crossing stubs of facing lines: share the overlap
            isl_st = [t for t in stubs if t["pad"] is not None and t["via"]]
            for a in isl_st:
                for b in isl_st:
                    if a is b or a["line"] == b["line"] or a["net"] == b["net"] or not clash(a, b):
                        continue
                    ox0_, ox1_ = max(a["pad"][0], b["pad"][0]), min(a["pad"][1], b["pad"][1])
                    if ox1_ - ox0_ <= 0:
                        continue
                    mid = snap((ox0_ + ox1_) // 2)
                    left, right = (a, b) if sum(a["pad"]) <= sum(b["pad"]) else (b, a)
                    nl_ = (left["pad"][0], min(left["pad"][1], mid - M1S // 2 - 10))
                    nr_ = (max(right["pad"][0], mid + M1S // 2 + 10), right["pad"][1])
                    if nl_[1] - nl_[0] < land or nr_[1] - nr_[0] < land:
                        continue
                    for t, pd in ((left, nl_), (right, nr_)):
                        t["pad"] = pd
                        t["x"] = (pd[0] + pd[1]) // 2
                        set_nv(t, fit_nv(pd[1] - pd[0]))

        def place(a):
            same = {b["x"] for b in stubs if b is not a and b["net"] == a["net"] and b["via"] and a["via"]
                    and b["yb"] == a["yb"] and a["xmin"] <= b["x"] <= a["xmax"]}
            cands = sorted(set(range(a["xmin"], a["xmax"] + 1, 10)) | same, key=lambda xx: abs(xx - a["x"]))
            x_was = a["x"]
            for xx in cands:
                a["x"] = xx
                if not any(clash(a, b) for b in others(a)):
                    return True
            a["x"] = x_was
            return False

        for k, a in enumerate(stubs):
            if not any(clash(a, b) for b in others(a)):
                continue
            if a["pad"] is None and a["xmax"] <= a["xmin"]:
                continue                                         # fixed; the other one moves when its turn comes
            if place(a):
                moved += 1
                continue
            while a["pad"] is not None and a["nv"] > 1:          # fewer vias, narrower stub, more room to move
                set_nv(a, a["nv"] - 1)
                if place(a):
                    moved += 1
                    break
        gate_v = []
        for t in stubs:                                          # gate connections: 2 or 3 vias where there is room
            if "inward" not in t:
                continue
            same_v = sorted({xv for b in stubs if b is not t and b["net"] == t["net"] and b["via"]
                             and b["yb"] == t["yb"] for xv in vxs(b)})
            ok = False
            for k in range(GVIAS, 0, -1):
                lw = vland(k)
                base = t["x"] + t["inward"] * (lw - land) // 2
                cands = [base]
                for ox in (same_v if GSNAP else ()):             # or the vias right on a facing line's gate vias
                    for j in range(k):
                        lx = ox - (2 * j - (k - 1)) * VV // 2
                        if abs(lx - t["x"]) <= lw // 2 + strip // 2 - 10:
                            cands.append(lx)
                for lx in sorted(set(cands), key=lambda v: abs(v - base)):
                    t["nv"], t["lw"], t["lx"] = k, lw, lx
                    if not any(clash(t, b) for b in others(t)):
                        ok = True
                        break
                if ok:
                    break
            if not ok:
                t["nv"] = 1
                t.pop("lw", None); t.pop("lx", None)
            gate_v.append(t["nv"])
        self.info["gate_vias"] = gate_v
        self.info["vias_per_stub"] = sorted({(t["net"], t["nv"]) for t in stubs if t["via"] and t["pad"]})
        self.info["stubs_reduced"] = [(t["net"], round(t["x"] / 1000, 3), t["nv0"], t["nv"])
                                      for t in stubs if t["pad"] and t["nv"] < t["nv0"]]
        bad = [(a["net"], b["net"], a["x"]) for k, a in enumerate(stubs) for b in stubs[k + 1:] + pads if clash(a, b)]
        assert not bad, f"Metal1 stubs collide in a shared gap: {bad[:4]}"
        self.info["stubs_moved"] = moved

        # ---- draw the lines --------------------------------------------------------------------------
        for i, p in enumerate(plans):
            Lg, ytop = p["Lg"], p["ytop"]
            g = lines[i]["gate"]
            self.box("nplus", X(i, -ie), Y(i, -ie), X(i, p["x_last"] + ie), Y(i, ytop + ie))
            self.box("poly", X(i, p["px0"]), Y(i, end), X(i, p["px1"]), Y(i, end + Lg))
            for xc in (p["px0"] + PADW // 2, p["px1"] - PADW // 2):
                ya, yb = sorted((Y(i, end + pe), Y(i, end + Lg - pe)))
                self.contacts_y(X(i, xc), ya, yb)
            for d in p["isl"]:
                x0, x1 = d["x0"], d["x1"]
                self.box("comp", X(i, x0), Y(i, 0), X(i, x1), Y(i, ytop))
                xm = (x0 + x1) // 2
                self.info["fingers"].append(dict(row=i, g=g, a=d["s"], b=d["d"], x=X(i, xm) / 1000,
                                                 y=Y(i, ytop // 2) / 1000, w=(x1 - x0) / 1000, l=Lg / 1000,
                                                 dev=d.get("dev", "?")))
                for yc in (e + co // 2, ytop - e - co // 2):
                    ya, yb = sorted((Y(i, yc - co // 2), Y(i, yc + co // 2)))
                    self.contacts_x(X(i, x0 + e), X(i, x1 - e), (ya + yb) // 2)
                    self.box("m1", X(i, x0 + e - m1e), Y(i, yc - co // 2 - m1e), X(i, x1 - e + m1e),
                             Y(i, yc + co // 2 + m1e))
            own = {**busy[i]["s"], **busy[i]["d"]}
            self.info["rows"].append(dict(row=i, orient=("up" if p["o"] == 1 else "down") + f", gate {g}",
                                          comp_y=tuple(sorted((Y(i, 0) / 1000, Y(i, ytop) / 1000))),
                                          comp_x=(X(i, 0) / 1000, X(i, p["x_last"]) / 1000),
                                          sd_buses={k: v / 1000 for k, v in own.items() if k != g},
                                          gate_buses={g: busy[i]["d"][g] / 1000},
                                          length=(p["px1"] - p["px0"]) / 1000))
        for t in extra_m1:
            for (bx0, by0, bx1, by1) in t["fixed"]:
                self.box("m1", bx0, by0, bx1, by1)
        for (bx0, by0, bx1, by1) in bridges():                  # a landing next to a same-net pad: merge them
            self.box("m1", bx0, by0, bx1, by1)
        self.info["pad_bridges"] = len(bridges())
        for t in stubs:
            self.box("m1", t["x"] - t["w"] // 2, t["ya"], t["x"] + t["w"] // 2, t["yend"])
            if t["via"]:
                lx, lw = lnd(t)
                self.box("m1", lx - lw // 2, t["yb"] - land // 2, lx + lw // 2, t["yb"] + land // 2)
                for xv in vxs(t):
                    self.via1(xv, t["yb"])
        for net, lst in buses.items():
            for gy, i in lst:
                bx0, bx1 = bus_x0, bus_x1
                if TRIM:                                         # from the first to the last landing (strap, ring)
                    xs_ = []
                    for t in stubs:
                        if t["via"] and t["net"] == net and t["yb"] == gy:
                            lx, lw = lnd(t)
                            xs_ += [lx - lw // 2, lx + lw // 2]
                    if net in straps:
                        xs_ += [straps[net] - land // 2, straps[net] + land // 2]
                    if net == ring_net:
                        for side in "WE":
                            if ring[side]:
                                rb0, _, rb1, _ = ring_box[side]
                                xs_ += [(rb0 + rb1) // 2 - land // 2, (rb0 + rb1) // 2 + land // 2]
                    if xs_:
                        bx0, bx1 = min(xs_), max(xs_)
                self.box("m2", bx0, gy - BW // 2, bx1, gy + BW // 2)
                if net in INTERNAL:                              # an internal node: a bus, but no label, no pin
                    continue
                ends = ((bx0, "W"), (bx1, "E")) if bx1 - bx0 >= 1200 else (((bx0 + bx1) // 2, "W"),)
                for xe, side in ends:
                    dx_ = 0 if len(ends) == 1 else (200 if side == "W" else -200)
                    self.text("m2_lbl", net, xe + dx_, gy)
                    self.info["pins"].append(dict(net=net, layer="Metal2", side=side, row=i,
                                                  x=(xe + dx_) / 1000, y=gy / 1000, width=s.bus_w,
                                                  x0=bx0 / 1000, x1=bx1 / 1000))
                if net == ring_net:
                    for side in "WE":
                        if not ring[side]:
                            continue
                        bx0, _, bx1, _ = ring_box[side]
                        self.via1((bx0 + bx1) // 2, gy)
        for net, xs in straps.items():
            ys = sorted(gy for gy, _ in buses[net])
            self.box("m1", xs - land // 2, ys[0] - land // 2, xs + land // 2, ys[-1] + land // 2)
            for yv in ys:
                self.via1(xs, yv)

        # ---- ring, Dualgate, PR boundary ------------------------------------------------------------
        for side in "SNWE":
            if not ring[side]:
                continue
            x0, y0, x1, y1 = ring_box[side]
            self.box("comp", x0, y0, x1, y1)
            self.box("m1", x0, y0, x1, y1)
            iq = R["imp_to_comp"]
            if side == "S":
                self.box("pplus", ox0 if ring["W"] else x0 - iq, oy0, ox1 if ring["E"] else x1 + iq, y1 + iq)
            elif side == "N":
                self.box("pplus", ox0 if ring["W"] else x0 - iq, y0 - iq, ox1 if ring["E"] else x1 + iq, oy1)
            elif side == "W":
                self.box("pplus", ox0, oy0 if ring["S"] else y0 - iq, x1 + iq, oy1 if ring["N"] else y1 + iq)
            else:
                self.box("pplus", x0 - iq, oy0 if ring["S"] else y0 - iq, ox1, oy1 if ring["N"] else y1 + iq)
            two = RWd >= 2 * (co + e) + R["co_sp"]                # two contact rows fit (0.84 um ring)
            if side in "SN":
                for yc in ((y0 + e + co // 2, y1 - e - co // 2) if two else ((y0 + y1) // 2,)):
                    self.contacts_x(x0 + e, x1 - e, yc)
            else:
                cols = (x0 + e + co // 2, x1 - e - co // 2) if two else ((x0 + x1) // 2,)
                segs = [((y0 + RWd + 350) if ring["S"] else (y0 + e), (y1 - RWd - 350) if ring["N"] else (y1 - e))]
                if not two:                                      # no contact under the vias of the ring-net buses
                    for gy, _ in sorted(buses.get(ring_net, [])):
                        sa, sb = segs.pop()
                        segs += [(sa, gy - 400), (gy + 400, sb)]
                for xc in cols:
                    for ya, yb in segs:
                        if yb - ya >= co:
                            self.contacts_y(xc, ya, yb)
            self.text("m1_lbl", ring_net, (x0 + x1) // 2, (y0 + y1) // 2)
            self.info["pins"].append(dict(net=ring_net, layer="Metal1 ring", side=side,
                                          x=(x0 + x1) / 2000, y=(y0 + y1) / 2000, width=s.ring_w))
        # tap strips: P+ COMP, one contact row, Metal1; joined to the ring sides (east: short of the straps)
        for (ty0, ty1) in taps:
            xa = (in_w - RWd) if ring["W"] else rx0
            east = ring["E"] and not straps
            xb = (min(straps.values()) - land // 2 - 260) if straps else ((in_e + RWd) if ring["E"] else rx1)
            iq = R["imp_to_comp"]
            self.box("comp", xa, ty0, xb, ty1)
            self.box("m1", xa, ty0, xb, ty1)
            self.box("pplus", xa - (0 if ring["W"] else iq), ty0 - iq, xb + (0 if east else iq), ty1 + iq)
            for yc in (((ty0 + ty1) // 2,) if TROWS == 1 else (ty0 + e + co // 2, ty1 - e - co // 2)):
                self.contacts_x((in_w + 300) if ring["W"] else (xa + e), (in_e - 300) if east else (xb - e), yc)
        self.box("dualgate", ox0, oy0, ox1, oy1)
        self.box("prbnd", ox0, oy0, ox1, oy1)

        # ---- origin lower left; optional rotation --------------------------------------------------
        dx, dy = -ox0, -oy0
        self.cell.transform(kdb.Trans(dx, dy))
        for pn in self.info["pins"]:
            pn["x"] = round(pn["x"] + dx / 1000, 3); pn["y"] = round(pn["y"] + dy / 1000, 3)
            for k_ in ("x0", "x1"):
                if k_ in pn:
                    pn[k_] = round(pn[k_] + dx / 1000, 3)
        for f in self.info["fingers"]:
            f["x"] = round(f["x"] + dx / 1000, 3); f["y"] = round(f["y"] + dy / 1000, 3)
        for rw in self.info["rows"]:
            rw["comp_y"] = tuple(round(v + dy / 1000, 3) for v in rw["comp_y"])
            rw["comp_x"] = tuple(round(v + dx / 1000, 3) for v in rw["comp_x"])
            rw["sd_buses"] = {k: round(v + dy / 1000, 3) for k, v in rw["sd_buses"].items()}
            rw["gate_buses"] = {k: round(v + dy / 1000, 3) for k, v in rw["gate_buses"].items()}
        W_, H_ = ox1 - ox0, oy1 - oy0
        if lo_["rotate"] == 90:
            self.cell.transform(kdb.Trans(kdb.Trans.R90, H_, 0))
            side_map = dict(W="S", E="N", N="W", S="E")
            for pn in self.info["pins"]:
                pn["x"], pn["y"] = round(H_ / 1000 - pn["y"], 3), pn["x"]
                pn["side"] = side_map[pn["side"]]
                if "x0" in pn:                                   # a bus turned vertical: its y extent
                    pn["y0"], pn["y1"] = pn.pop("x0"), pn.pop("x1")
            for f in self.info["fingers"]:
                f["x"], f["y"] = round(H_ / 1000 - f["y"], 3), f["x"]
            for rw in self.info["rows"]:
                rw["orient"] += " (cell rotated 90 deg)"
            W_, H_ = H_, W_
        self.info.update(outline=(0, 0, W_ / 1000, H_ / 1000), width=W_ / 1000, height=H_ / 1000,
                         area=round(W_ * H_ / 1e6, 2), straps=list(straps), w=s.w, l=s.l, model=s.model,
                         ring_net=ring_net, ring=dict(ring), dummy_straps=DSTRAP,
                         tap_strips=[(round((a + dy) / 1000, 3), round((b + dy) / 1000, 3)) for a, b in taps],
                         shared_gaps={k: v for k, v in gap_nets.items()},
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
