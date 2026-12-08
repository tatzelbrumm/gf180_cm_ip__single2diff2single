#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R, step 3: the output pad's strip cell d2s_slot, 75 um wide, at slot x = 0 in the output band
y = 87.355 .. 162.355 um (docs/migration/l2-output-pad/FLOORPLAN_REJOIN.md, template T9 / a2). It abuts the unchanged
pad cell gf180mcu_IOPadDiff2Single.

The placement follows the floorplan's composition (plan_rejoin.py) from the outlines of the cells in the working tree,
so an l1 cell pushed later is swapped in by rebuilding. Orientations come from plan_rejoin's optimiser; d2s_units4 is
turned by 270 deg so that its vinp / vinn end faces east and its vfb / vref end faces west (the vfb pin), and
deg_r4_ab is turned with it, centred in its channel.

Strip coordinates: x = slot x (0 .. L), y = slot y - 87.355 (0 .. 75). Interface as decided by l2-slot (8 Dec 17:25):
  west    the seven pad-cell nets at the same pad pins, y = 75 - pad x (Metal2 stubs, as before)
  east    (x = L) Metal2 pins 0.38 um: vinp, vinn, vref, iref, en_3v3, en_3v3_b at y 16 .. 64, pitch 5.5 um; supply
          landings with Metal2 AND Metal3 at the edge: vss y 0.3 .. 7.7, vdd3 (vdd_3v3) y 10.3 .. 13.0, vdd (vdd_5v0)
          y 67.3 .. 74.7
  supply  a Metal3 comb along x (2 um stripes from x 5.0: Tim's Metal3 / Via2 keep-out at x < 4.52, y 15.0 .. 59.9
          stays clear), tied by Metal4 straps across it, fed from the east zone: a Metal4 vdd spine and a vss spine
          (Via3 onto the stripes of their net) and the landings
  signals the long slot-side nets run east on Metal3 in the comb's gaps (Via2 at both ends); the router (Metal1 /
          Metal2) connects the cells to their west ends ("pickups")
  layers  the strip owns all layers in its band; it uses Metal1 .. Metal4

    export PDK_ROOT=/foss/pdks PDK=gf180mcuD
    python3 scripts/l2_output_pad/build_strip.py [--place-only] [--out <gds>]
      -> macros/gf180mcu_IOPadDiff2Single/layout/klayout/strip/d2s_slot.gds.gz (+ .terms.json, .place.json)
"""
import argparse
import json
import os
import re
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_d2s_slot as S  # noqa: E402  (router, supply taps, ports, write; B.CELLS of the split)
import plan_rejoin as P  # noqa: E402

B = S.B
um = B.um
V, G = "vdd", "vss"
WIDTH = 75.0
# this round's l1 cells (pushed 8 Dec): P8b units and P5 tails from l1-pmos-arrays, narrow-dummy fold cascodes from
# l1-nmos-arrays, P1 deg_r4_ab from l1-passives (same path as before)
L1P = "macros/l1_pmos_primitives/layout"
B.CELLS.update({"d2s_units4": f"{L1P}/d2s_units4.gds", "d2s_ptails2": f"{L1P}/d2s_ptails2.gds",
                "ncasc_d2s_pad": "macros/nmos_primitives/layout/gds/ncasc_d2s_pad.gds"})
UNITS_JSON = f"{L1P}/d2s_units4.json"
INV_PITCH = 3.36                     # std_inv_2 abutment pitch (l1-logic-macros P4: tap_2 1.12 + inv_2 2.24)
EZ = 4.0                             # east zone: supply spines, landings, pins (no cells, no router)

P.MARGIN = 0.5                       # to the strip's long edges (l2-slot keeps 0.5 um off the outline: drawing up to it is
                                     # allowed); with 1.0 the turned loads do not fit beside the 37.42 um P8b units
MAPS = {n: (c, m) for n, c, x, y, r, m in B.PLACE}
MAPS["Xncasc"] = ("ncasc_d2s_pad", dict(x="x", y="y", vbnc="vbnc", l1="l1", b="b", vss=G))
P.CELLS["Xncasc"] = "ncasc_d2s_pad"


class Spacer:
    """An empty block of width w along x (adds w + one GAP inside an H)."""
    def __init__(self, w):
        self.w = w

    def leaves(self):
        return []

    def size(self, sz):
        return self.w, 0.0

    def place(self, sz, u, v):
        return []


class VSpacer(Spacer):
    """An empty block of height h along y (adds h + one GAP inside a V)."""
    def size(self, sz):
        return 0.0, self.w


X, H, Vc = P.X, P.H, P.V
P.U_A = float(os.environ.get("STRIP_UA", "3.5"))   # blocks start here; the west pin stubs and a routing channel before
VSA = float(os.environ.get("STRIP_VSA", "4.0"))      # height of two horizontal channels inside section A
TURN = {"Xunits": 270}               # fixed orientations (degrees); the others follow the optimiser (0 / 90)
CHA = float(os.environ.get("STRIP_CHA", "2.0"))      # extra width of the channel between section A and the lanes
SEC_A = (Vc(H(X("Xnabs"), X("Xpabs")), VSpacer(VSA), X("Xptails2"), VSpacer(VSA), X("Xlcasc")) if VSA > 0
         else Vc(H(X("Xnabs"), X("Xpabs")), X("Xptails2"), X("Xlcasc")))
NCASC_FIRST = os.environ.get("STRIP_NCASC_FIRST", "1") == "1"   # fold cascodes next to section A (l1, b, x, y)
LANES = Vc(X("Xunits", True), H(Vc(X("Xncasc"), X("Xbpc")), X("Xloads"), X("Xtree")) if NCASC_FIRST
           else H(X("Xloads"), Vc(X("Xncasc"), X("Xbpc")), X("Xtree")))
COLS = [Vc(X("Xsink"), X("Xedp")), Vc(X("Xnmisc"), H(X("Xedn"), X("Xinvs", False)))]
SEC_B = Vc(X("Xptails"), X("Xlsp"), X("Xlsn"), X("Xedc"))
PLAN = H(*([SEC_A] + ([Spacer(CHA)] if CHA > 0 else []) + [LANES]
           + [Spacer(1.0)]           # signal channel: vinp / vinn / vref pickups east of the units
           + COLS
           + [Spacer(1.0)]           # pickups of iref / en_3v3 / vdd3
           + [SEC_B]))
SZ = P.Sizes(None, {"std_inv_2_pair": [4.22 + INV_PITCH, 4.78]})


def deg_xy(x, y, rot):
    """Lower-left of deg_r4_ab, turned like the units, centred in the units' channel (generator JSON channel)."""
    uj = json.load(open(os.path.join(B.R, UNITS_JSON)))
    ub, ch = db.DBox(*uj["bbox"]), db.DBox(*uj["channel"])
    ly = db.Layout()
    ly.read(os.path.join(B.R, B.CELLS["deg_r4_ab"]))
    dbb = ly.top_cells()[0].dbbox()
    r = db.DCplxTrans(1.0, rot, False, 0, 0)
    ubr = ub.transformed(r)
    chp = ch.transformed(db.DCplxTrans(1.0, rot, False, x - ubr.left, y - ubr.bottom))
    dr = dbb.transformed(r)
    return (chp.left + (chp.width() - dr.width()) / 2, chp.bottom + (chp.height() - dr.height()) / 2)


def placement():
    sc, length, tot, bx, err = P.optimise(PLAN, SZ, "auto")
    if err:
        raise SystemExit(f"placement fails its checks: {err}")
    out = []
    for inst, cell, turned, b in bx:
        if inst == "Xinvs":
            for k, i in enumerate(("Xinv1", "Xinv2")):
                out.append((i, "std_inv_2", b.left + k * INV_PITCH, b.bottom, 0, MAPS[i][1]))
            continue
        out.append((inst, MAPS[inst][0], b.left, b.bottom, TURN.get(inst, 90) if turned else 0, MAPS[inst][1]))
    u = next(o for o in out if o[0] == "Xunits")
    out.append(("Xdeg", "deg_r4_ab", *deg_xy(u[2], u[3], u[4]), u[4], MAPS["Xdeg"][1]))
    print(f"plan: blocks end at x {length - P.MARGIN:.2f} um (HPWL {tot:.0f} um), {len(out)} instances")
    return length, out, {i: b for i, *_, b in bx}


LENGTH, PLACE, BOXES = placement()
L = float(os.environ.get("STRIP_L", "240.0"))          # l2-slot allows L <= 245 (8 Dec); 235.0 did not route
E0 = round(L - EZ, 2)                                  # east zone x E0 .. L, no cells
if LENGTH > E0 + 1e-6:
    raise SystemExit(f"blocks end at {LENGTH - P.MARGIN:.2f}: they do not fit before the east zone at {E0}")
S.BOX = (L, WIDTH)
B.PLACE = PLACE
B.GRID = (0.3, 0.3, E0 - 0.3, WIDTH - 0.3)
S.WEST = [(n, round(WIDTH - px, 3)) for n, px in P.PINS]
S.NORTH, S.EAST = [], []

# Metal3 comb: explicit stripes; the gaps carry the signal tracks; no vss stripe crosses the vdd3 / vdd landings
# The bottom stripe and the one at 35.9 .. 37.9 are vdd: they lie over the units' Metal2 vdd straps (turned with the
# units, the straps run along the strip, under the stripes; Via2 rows in supply_straps()).
S.STRIPES = [(V, 1.0, 3.0), (G, 4.5, 6.5), (G, 14.5, 16.5), (V, 20.0, 22.0), (G, 25.5, 27.5), (V, 31.0, 33.0),
             (V, 35.9, 37.9), (G, 42.0, 44.0), (V, 47.5, 49.5), (G, 53.0, 55.0), (V, 58.5, 60.5), (G, 64.0, 66.0),
             (V, 69.5, 71.5)]
B.RAILS = S.STRIPES
STRIPE_X0 = 5.0
SPINE = {V: (E0, E0 + 1.5), G: (E0 + 2.0, E0 + 3.5)}  # Metal4 spines in the east zone, y 0.3 .. 74.7
LANDING = {G: (0.3, 7.7), "vdd3": (10.3, 13.0), V: (67.3, 74.7)}
TIES_X = [60.0, 120.0, 180.0]                          # Metal4 tie pairs across the comb (vdd at x, vss at x + 4.5)
TIE_W = 2.0
# east pins and their Metal3 tracks (y = track centre, in a comb gap); pickups: x of the west end of the track
_un, _tr, _sk = BOXES["Xunits"], BOXES["Xtree"], BOXES["Xsink"]
_nm, _pt = BOXES["Xnmisc"], BOXES["Xptails"]
CH1 = round((max(_un.right, _tr.right) + _sk.left) / 2, 2)    # signal channel centre (units / sink)
CH2 = round((_nm.right + _pt.left) / 2, 2)                     # second channel (nmisc / bias tails)
TRACKS = [("vinp", 18.25, CH1), ("vinn", 23.75, CH1), ("vref", 29.25, CH1), ("iref", 34.75, CH2),
          ("en_3v3", 40.25, CH2), ("vdd3", 11.65, CH2)]
EAST_STUB_ONLY = [("en_3v3_b", 45.75)]                         # port kept, nothing connected (as before)
# internal Metal3 tracks (STRIP_INNER=en_hvd): a long net carried from a west pickup to an east pickup in a comb gap;
# both pickups are one terminal of the router (already connected through the track)
_a = max(BOXES["Xptails2"].right, BOXES["Xlcasc"].right, BOXES["Xnabs"].right)
_ln = min(BOXES["Xunits"].left, BOXES["Xloads"].left)
INNER = {"en_hvd": (51.25, round((_a + _ln) / 2, 2), round((_sk.right + _nm.left) / 2, 2))}
INNER = {n: v for n, v in INNER.items() if n in os.environ.get("STRIP_INNER", "en_hvd").split(",")}
TRACK_W = {"vdd3": 2.7}
LAYER = {"m2": (36, 0), "m2_lbl": (36, 10), "m3": (42, 0), "m3_lbl": (42, 10), "via2": (38, 0), "via3": (40, 0),
         "m4": (46, 0), "m4_lbl": (46, 10)}


def _vias(x0, x1, y0, y1, pitch=0.52, half=0.13, enc=0.12):
    """Centres (dbu) of a via array inside the box shrunk by `enc` (5 nm grid)."""
    xs, ys = [], []
    x = x0 + enc + half
    while x <= x1 - enc - half + 1e-9:
        xs.append(int(round(x / 0.005)) * 5)
        x += pitch
    y = y0 + enc + half
    while y <= y1 - enc - half + 1e-9:
        ys.append(int(round(y / 0.005)) * 5)
        y += pitch
    return [(a, b) for a in xs for b in ys]


class StripBuild(S.SlotBuild):
    def _box(self, lay, x0, y0, x1, y1):
        self.top.shapes(self.lix[lay]).insert(db.Box(um(x0), um(y0), um(x1), um(y1)))

    def _via(self, lay, x0, x1, y0, y1):
        """A via array; vias that would come closer than 0.26 um to one already drawn on that layer are skipped
        (overlapping arrays where a landing and a stripe share a spine)."""
        done = self.__dict__.setdefault("_vdone", {}).setdefault(lay, db.Region())
        n = 0
        for xx, yy in _vias(x0, x1, y0, y1):
            v = db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13))
            if not done.interacting(db.Region(v.enlarged(um(0.255), um(0.255)))).is_empty():
                continue
            self.top.shapes(self.lix[lay]).insert(v)
            done.insert(v)
            n += 1
        return n

    def supplies_direct(self):
        """(copy of SlotBuild.supplies_direct with two fixes, see below) Each supply ring to the stripes of its net that cross it: a Via1 + Via2 stack on the ring's centre line
        inside the stripe (0.3 um from its edges), where no other metal of Metal2 comes within 0.29 um of the 0.38 um
        Metal2 pad; up to 2 stacks per ring and stripe, at most 6 per ring. Rings no stripe reaches are routed
        (build_pad.supplies_routed)."""
        m2 = db.Region(self.top.begin_shapes_rec(self.li["m2"])).merged()
        for _n, _t in self.terms.items():
            for _l, _r in _t:
                if _l == "m2" and _n not in B.SUPPLIES:
                    m2 += _r
        m2.merge()
        m3 = db.Region(self.top.begin_shapes_rec(self.ly.layer(42, 0))).merged()
        failed, n_ok, n_via = [], 0, 0
        for net in B.SUPPLIES:
            for pr in self.supply_rings(net):
                k = 0
                for snet, y0, y1 in S.STRIPES:
                    if snet != net or k >= 6:
                        continue
                    win = pr & db.Region(db.Box(um(0), um(y0 + 0.3), um(S.BOX[0]), um(y1 - 0.3)))
                    # no slivers (a ring side touching the window by a few nm joined two sides into one U-shaped
                    # piece, whose bounding box was then taken for one wide side)
                    win = win.sized(-um(0.13)).sized(um(0.13))
                    for piece in win.each():
                        bb = piece.bbox()
                        if bb.width() < um(0.26) or bb.height() < um(0.26):
                            continue
                        done = 0
                        cands = []
                        if bb.width() <= bb.height():       # vertical ring side: centre x, along y
                            xc = (bb.left + bb.right) // 2 // 5 * 5
                            cands = [(xc, (bb.bottom + bb.top) // 2 // 5 * 5)]
                        else:                               # horizontal ring side inside the stripe: along x
                            yc = (bb.bottom + bb.top) // 2 // 5 * 5
                            cands = [(xx // 5 * 5, yc) for xx in range(bb.left + um(0.3), bb.right - um(0.3), um(0.7))]
                        for xx, yy in cands:
                            if done >= 2:
                                break
                            pad = db.Box(xx - um(0.19), yy - um(0.19), xx + um(0.19), yy + um(0.19))
                            if not (db.Region(db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13)))
                                    - pr).is_empty():
                                continue                    # the cut must sit on the ring's own Metal1
                            if not (m2 & db.Region(pad.enlarged(um(0.29), um(0.29)))).is_empty():
                                continue
                            if not (db.Region(pad.enlarged(um(0.01), um(0.01))) - m3).is_empty():
                                continue
                            cut = db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13))
                            self.top.shapes(self.li["via1"]).insert(cut)
                            self.top.shapes(self.li["via2"]).insert(cut)
                            self.top.shapes(self.li["m2"]).insert(pad)
                            # Metal1 enclosure of the Via1 along the ring (the ring may be narrower than the pad)
                            if bb.width() <= bb.height():
                                self.top.shapes(self.li["m1"]).insert(db.Box(xx - um(0.13), yy - um(0.19),
                                                                             xx + um(0.13), yy + um(0.19)))
                            else:
                                self.top.shapes(self.li["m1"]).insert(db.Box(xx - um(0.19), yy - um(0.13),
                                                                             xx + um(0.19), yy + um(0.13)))
                            m2 += db.Region(pad)
                            done += 1
                            n_via += 1
                        k += done
                n_ok += k > 0
                if k == 0:
                    failed.append((net, pr))
        print(f"supplies: {n_ok} rings tapped in place ({n_via} stacks), {len(failed)} to route")
        self.supply_straps()
        return failed

    def ripup_reroute(self, rt, bad, rounds=None):
        """As SlotBuild.ripup_reroute, but the supply nets are never ripped up: their ring routes end in Via2s that
        are drawn from a list made before the signal routing, and a ripped-up supply route left such a Via2 under a
        signal wire (en_bd to vdd)."""
        orig = rt.blockers

        def blockers(net, terminals):
            hit = orig(net, terminals)
            return None if hit is None else [h for h in hit if h not in B.SUPPLIES]
        rt.blockers = blockers
        try:
            return super().ripup_reroute(rt, bad, rounds=rounds)
        finally:
            rt.blockers = orig

    def supply_straps(self):
        """Build.supply_straps (vertical straps), then the horizontal Metal2 supply straps (the turned units' vdd): a
        Via2 every 1.5 um along the strap where a stripe of its net covers it with 0.1 um to spare."""
        super().supply_straps()
        m3 = db.Region(self.top.begin_shapes_rec(self.ly.layer(42, 0))).merged()
        for net in B.SUPPLIES:
            n = 0
            for lay, reg in self.terms.get(net, []):
                if lay != "m2":
                    continue
                for poly in reg.each_merged():
                    bx = poly.bbox()
                    if bx.width() < um(5.0) or bx.height() > um(0.5):
                        continue
                    yc = (bx.bottom + bx.top) // 2 // 5 * 5
                    for snet, y0, y1 in S.STRIPES:
                        if snet != net or not (um(y0 + 0.1) <= bx.bottom and bx.top <= um(y1 - 0.1)):
                            continue
                        x = max(bx.left, um(STRIPE_X0)) + um(0.3)
                        while x <= min(bx.right, um(E0 - 1.0)) - um(0.3):
                            xc = x // 5 * 5
                            v = db.Box(xc - um(0.13), yc - um(0.13), xc + um(0.13), yc + um(0.13))
                            if (db.Region(v.enlarged(um(0.06), um(0.06))) - m3).is_empty():
                                self.top.shapes(self.li["via2"]).insert(v)
                                n += 1
                            x += um(1.5)
            if n:
                print(f"supplies: {net} horizontal Metal2 straps: {n} Via2 to the stripes")

    def supplies_routed(self, rt, failed):
        """As Build.supplies_routed, with the stripes' target windows starting where the stripes start (x 5.0): the
        window used to start at the router grid's edge, and a ring route could end west of its stripe."""
        g = B.GRID
        B.GRID = (STRIPE_X0 + 0.4, g[1], E0 - 1.5, g[3])
        try:
            return super().supplies_routed(rt, failed)
        finally:
            B.GRID = g

    def _label(self, lay, net, x, y):
        self.top.shapes(self.lix[lay]).insert(db.Text(net, db.Trans(um(x), um(y))))

    def prewire(self):
        """The Metal3 comb, the Metal4 ties and east spines with their Via3, the supply landings, and the Metal3 signal
        tracks with their Via2 at both ends (the west end is the pickup terminal for the router)."""
        self.lix = {k: self.ly.layer(*v) for k, v in LAYER.items()}
        nv3 = 0
        for net, y0, y1 in S.STRIPES:
            self._box("m3", STRIPE_X0, y0, SPINE[net][1], y1)
            nv3 += self._via("via3", SPINE[net][0], SPINE[net][1], y0, y1)
        for net, (x0, x1) in SPINE.items():
            self._box("m4", x0, 0.3, x1, WIDTH - 0.3)
        for x in TIES_X:
            for net, x0 in ((V, x), (G, x + 4.5)):
                if x0 + TIE_W > E0 - 1.0:
                    continue
                self._box("m4", x0, 0.3, x0 + TIE_W, WIDTH - 0.3)
                for snet, y0, y1 in S.STRIPES:
                    if snet == net:
                        nv3 += self._via("via3", x0, x0 + TIE_W, y0, y1)
        # supply landings at the east edge: Metal3 from the spine of their net to the edge, Metal2 at the edge, Via2
        for net in (G, V):
            y0, y1 = LANDING[net]
            x0 = SPINE[net][0]
            self._box("m3", x0, y0, L, y1)
            nv3 += self._via("via3", x0, SPINE[net][1], y0, y1)
            self._box("m2", L - 1.6, y0, L, y1)
            self._via("via2", L - 1.6, L, y0, y1)
            for lay in ("m2_lbl", "m3_lbl"):
                self._label(lay, net, L - 0.25, (y0 + y1) / 2)
        # signal tracks (Metal3) from the pickup to the edge; Metal2 pin at the edge; Via2 at both ends
        for net, yc, xp in TRACKS:
            w = TRACK_W.get(net, 0.38)
            y0, y1 = (LANDING["vdd3"] if net == "vdd3" else (yc - w / 2, yc + w / 2))
            self._box("m3", xp - 0.25, y0, L, y1)
            pad = db.Box(um(xp - 0.25), um(yc - 0.25), um(xp + 0.25), um(yc + 0.25))
            self.top.shapes(self.lix["m2"]).insert(pad)
            self.top.shapes(self.lix["via2"]).insert(pad.enlarged(-um(0.12), -um(0.12)))
            self.add_term(net, "m2", db.Region(pad))
            self._box("m2", L - 1.6, y0, L, y1)
            self._via("via2", L - 1.6, L, y0, y1) if net == "vdd3" else self.top.shapes(self.lix["via2"]).insert(
                db.Box(um(L - 0.8 - 0.13), um(yc - 0.13), um(L - 0.8 + 0.13), um(yc + 0.13)))
            for lay in (("m2_lbl", "m3_lbl") if net == "vdd3" else ("m2_lbl",)):
                self._label(lay, net, L - 0.25, yc if net != "vdd3" else (y0 + y1) / 2)
        for net, (yc, xw, xe) in INNER.items():
            self._box("m3", xw - 0.25, yc - 0.19, xe + 0.25, yc + 0.19)
            pads = db.Region()
            for xp in (xw, xe):
                pad = db.Box(um(xp - 0.25), um(yc - 0.25), um(xp + 0.25), um(yc + 0.25))
                self.top.shapes(self.lix["m2"]).insert(pad)
                self.top.shapes(self.lix["via2"]).insert(pad.enlarged(-um(0.12), -um(0.12)))
                pads.insert(pad)
            self.add_term(net, "m2", pads)
        for net, yc in EAST_STUB_ONLY:
            self._box("m2", L - 1.6, yc - 0.19, L, yc + 0.19)
            self._label("m2_lbl", net, L - 0.25, yc)
        self.ncasc_fanout()
        print(f"supply: {len(S.STRIPES)} Metal3 stripes from x {STRIPE_X0}, east spines vdd {SPINE[V]} vss {SPINE[G]},"
              f" ties at {TIES_X}, {nv3} Via3; landings {LANDING}; tracks {[(n, y) for n, y, _ in TRACKS]}")

    def write(self, path):
        """As SlotBuild.write, keeping the Metal3 / Metal4 labels of the east landings."""
        B.drop_close_vias(self.ly, self.top)
        B.fill_same_net_notches(self.ly, self.top)
        top = self.top
        for inst in list(top.each_inst()):
            inst.flatten()
        for c in list(self.ly.top_cells()):
            if c.cell_index() != top.cell_index():
                self.ly.prune_cell(c.cell_index(), -1)
        # notches inside one merged polygon (same net, e.g. a tap stack's enclosure next to a cell's tie line): filled
        for (ln, dt), space in (((34, 0), 0.23), ((36, 0), 0.28)):
            li = self.ly.layer(ln, dt)
            reg = db.Region(top.shapes(li)).merged()
            fill = db.Region()
            for ep in reg.notch_check(um(space)).each():
                bb = ep.bbox()                      # the notch as a rectangle, snapped outward to the 5 nm grid
                fill.insert(db.Box(bb.left // 5 * 5, bb.bottom // 5 * 5, -(-bb.right // 5) * 5, -(-bb.top // 5) * 5))
            if not fill.is_empty():
                top.shapes(li).insert(fill.merged())
                print(f"notch fill: layer {ln}/{dt}: {fill.count()} same-polygon notch(es) closed")
        keep = {(34, 0), (36, 0), (36, 10), (42, 10), (46, 10)}
        for li in self.ly.layer_indexes():
            info = self.ly.get_info(li)
            if (info.layer, info.datatype) not in keep:
                for s in [s for s in top.shapes(li).each() if s.is_text()]:
                    top.shapes(li).erase(s)
        top.shapes(self.ly.layer(23, 5)).clear()
        top.shapes(self.ly.layer(0, 0)).clear()
        top.shapes(self.ly.layer(0, 0)).insert(db.Box(0, 0, um(L), um(WIDTH)))
        B.write_gds(self.ly, path)

    def ncasc_fanout(self):
        """ncasc_d2s_pad brings vss, l1, b, vbnc out as four Metal2 buses at 0.66 um pitch; the router cannot reach the
        inner two (l1, b) end-on between their neighbours. At the cell's west end, l1 and b are extended west by
        different lengths (Metal2, their own width), so each extension's end is open from below; the extensions are
        terminals of their nets."""
        inst = next(p for p in PLACE if p[0] == "Xncasc")
        if inst[4] != 0:
            print("ncasc fan-out: skipped (cell turned)")
            return
        pins = json.load(open(os.path.join(B.R, "macros/nmos_primitives/layout/ncasc_d2s_pad.json")))["pins"]
        x0, y0 = inst[2], inst[3]
        for net, ext in (("l1", 1.2), ("b", 2.4)):
            p = next(q for q in pins if q["net"] == net and q["side"] == "W")
            yc, hw = y0 + p["y"], p["width"] / 2
            box = db.Box(um(x0 - ext), um(yc - hw), um(x0 + p["x"] + 0.3), um(yc + hw))
            self.top.shapes(self.lix["m2"]).insert(box)
            self.add_term(net, "m2", db.Region(box))
        print("ncasc fan-out: l1 / b extended west by 1.2 / 2.4 um")

    def ports(self):
        """West: the seven pad-cell nets (Metal2 stubs, as before). East: drawn in prewire()."""
        for net, y in S.WEST:
            box = db.Box(0, um(y - 0.25), um(2.0), um(y + 0.25))
            self.top.shapes(self.li["m2"]).insert(box)
            self.top.shapes(self.li["m2_lbl"]).insert(db.Text(net, db.Trans(um(0.25), um(y))))
            self.add_term(net, "m2", db.Region(box))


def supply_check(gds, terms):
    """Every supply terminal (cell rings, straps) must be on the same metal net as its east landing: a KLayout
    connectivity extraction over Metal1 .. Metal4 and their vias. Prints the terminals that are not, by position."""
    ly = db.Layout()
    ly.read(gds)
    top = ly.top_cells()[0]
    l2n = db.LayoutToNetlist(db.RecursiveShapeIterator(ly, top, []))
    lay = {}
    for name, (ln, dt) in (("m1", (34, 0)), ("via1", (35, 0)), ("m2", (36, 0)), ("via2", (38, 0)), ("m3", (42, 0)),
                           ("via3", (40, 0)), ("m4", (46, 0))):
        lay[name] = l2n.make_layer(ly.layer(ln, dt), name)
    for k in lay:
        l2n.connect(lay[k])
    for a, v, b2 in (("m1", "via1", "m2"), ("m2", "via2", "m3"), ("m3", "via3", "m4")):
        l2n.connect(lay[a], lay[v])
        l2n.connect(lay[v], lay[b2])
    l2n.extract_netlist()
    ref = {G: l2n.probe_net(lay["m3"], db.DPoint(L - 0.5, sum(LANDING[G]) / 2)),
           V: l2n.probe_net(lay["m3"], db.DPoint(L - 0.5, sum(LANDING[V]) / 2))}
    bad = []
    for net in (V, G):
        for lyr, reg in terms.get(net, []):
            for poly in reg.each_merged():
                # a point on the metal: the centre of the polygon's first edge, moved 10 nm inside
                e = next(poly.each_edge())
                c = e.bbox().center()
                pts = [db.DPoint((c.x + dx) * 0.001, (c.y + dy) * 0.001) for dx, dy in ((0, 10), (0, -10), (10, 0),
                                                                                         (-10, 0))]
                ok = any((n := l2n.probe_net(lay[lyr], p)) is not None and ref[net] is not None
                         and n.cluster_id == ref[net].cluster_id for p in pts)
                if not ok:
                    bad.append((net, lyr, str(poly.bbox().to_dtype(0.001))))
    print(f"supply check: {len(bad)} supply terminal(s) not on their landing's net")
    for b in bad:
        print("   ", b)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--place-only", action="store_true")
    ap.add_argument("--out", default=os.path.join(B.MAC, "layout", "klayout", "strip", S.TOP + ".gds.gz"))
    a = ap.parse_args()
    b = StripBuild()
    b.place()
    b.prewire()
    b.ports()
    if not a.place_only:
        b.route()
        b.net_labels()
        for line in b.rt.log:
            if any(n in line for n in b.failed):
                print("  ", line)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    b.write(a.out)
    print("wrote", a.out, f"({L} x {WIDTH} um)")
    supply_check(a.out, b.terms)
    json.dump({n: [(lay, str(r.bbox().to_dtype(0.001))) for lay, r in t] for n, t in b.terms.items()},
              open(re.sub(r"\.gds(\.gz)?$", ".terms.json", a.out), "w"), indent=1)
    json.dump({"length": L, "place": [(n, c, round(x, 3), round(y, 3), r) for n, c, x, y, r, m in PLACE],
               "west": S.WEST, "east_pins": [(n, y) for n, y, _ in TRACKS if n != "vdd3"] + EAST_STUB_ONLY,
               "pickups": {n: x for n, _, x in TRACKS}, "landings": LANDING, "spines": SPINE},
              open(re.sub(r"\.gds(\.gz)?$", ".place.json", a.out), "w"), indent=1)


if __name__ == "__main__":
    main()
