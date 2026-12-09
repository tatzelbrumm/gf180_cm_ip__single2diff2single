#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Output pad layout: the gutted pad gf180_cm_io__asig_out (variant cdm_right: resistor-and-diode block moved 19.6 um
right, macros/gf180_cm_io/layout/variants/cdm_right/) with the pad part d2s_pad_c of gf180mcu_IOPadDiff2Single placed
and routed in its free zone (session l2-output-pad, assumption A1: split at the fold nodes).

    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/cells.py          # the cells no l1 session drew
    python3 scripts/l2_output_pad/build_pad.py [--place-only]

Writes macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz (top cell gf180mcu_IOPadDiff2Single:
the pad cell and the circuit, flat routing in the top cell) and a picture.

Cells: l1 primitives from macros/{nmos_primitives,l1_pmos_primitives}/layout and this session's cells from
macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims. Each cell's own labels are read for its pin metal and then removed
(only the top cell carries labels: the ports). Placement: lower-left corner of the cell's bounding box, rotation.
"""
import argparse
import json
import re
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import router as RT
from gdsio import write_gds  # noqa: E402  (no timestamps: a rebuild gives the committed bytes)

MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
PAD_GDS = os.path.join(R, "macros", "gf180_cm_io", "layout", "variants", "cdm_right", "gf180_cm_io__asig_out.gds.gz")
CELLS = {
    "nab_d2s_pad": "macros/nmos_primitives/layout/gds/nab_d2s_pad.gds",
    "pmos_d2s_loads": "macros/l1_pmos_primitives/layout/pmos_d2s_loads.gds",
    "pmos_d2s_load_cascodes": "macros/l1_pmos_primitives/layout/pmos_d2s_load_cascodes.gds",
}
for c in ("d2s_pab_tubs", "d2s_psw", "d2s_nsw", "d2s_npde", "d2s_ncasc2", "d2s_cma", "d2s_cmb", "d2s_rsa", "d2s_rsb",
          "d2s_dio"):
    CELLS[c] = f"macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/{c}.gds"

TOP = "gf180mcu_IOPadDiff2Single"
PAD_CELL = "gf180_cm_io__asig_out"
PAD_PROBE = (56.6, 230.0)          # a point on the PAD strap / riser (Metal2)
GRID = (0.7, 209.7, 74.3, 350.0)   # router area x0 y0 x1 y1
SUPPLIES = ("DVDD", "DVSS")
PIN_VIAS = set()
PORT_Y0 = {}       # per port: lower end of its Metal2 stub (default 348.4)
BRIDGES = []       # (net, y, [x taps]): Metal3 track in a gap between rail bands, Via2 + Metal2 pad at each tap
DV, DS = "DVDD", "DVSS"
# instance, cell, x, y (lower-left of the placed bounding box), rotation (deg), {cell net: top net} (None: internal)
PLACE = [
    ("Xnab", "nab_d2s_pad", 2.5, 213.0, 0,
     dict(a="a", b="b", dabn="dabn", l1="l1", l2="l2", nda=None, ndl=None, vabn="vabn", vcn2="vcn2", vss=DS)),
    ("Xtubs", "d2s_pab_tubs", 29.0, 213.0, 0,
     dict(ABP_g="vabp", ABP_d="b", ABP_s="a", FPL_g="vabp", FPL_d="l1", FPL_s="l2", RP2_d="vabp", RP2_s="dabp")),
    ("Xnsw", "d2s_nsw", 29.6, 226.0, 0, dict(b="b", en_b="en_b", vabn="vabn", en_hv="en_hv", vss=DS)),
    ("Xpsw", "d2s_psw", 42.2, 226.0, 0, dict(a="a", vabp="vabp", en_b="en_b", en_hv="en_hv", vdd=DV)),
    ("Xloads", "pmos_d2s_loads", 2.5, 238.6, 0, dict(l2="l2", pl="pl", pr="pr", vdd=DV)),
    ("Xrsa", "d2s_rsa", 58.8, 213.0, 0, dict(pa="pa", pad="PAD", vss=DS)),
    ("Xrsb", "d2s_rsb", 65.8, 213.0, 0, dict(pb="pb", pad="PAD", vss=DS)),
    ("Xdio", "d2s_dio", 58.6, 223.6, 90, dict(pa="pa", pb="pb", vss=DS, vdd=DV)),
    ("Xpde", "d2s_npde", 62.2, 227.4, 90, dict(en_hv="en_hv", pde=None, vss=DS)),
    ("Xlcasc", "pmos_d2s_load_cascodes", 2.5, 265.2, 0,
     dict(a="a", l2="l2", pl="pl", pr="pr", vbpc="vbpc", vdd=DV)),
    ("Xcmb", "d2s_cmb", 2.5, 287.0, 0, dict(pb="pb", b="b", vss=DS)),
    ("Xncasc", "d2s_ncasc2", 2.5, 316.2, 0, dict(x="x", y="y", vbnc="vbnc", l1="l1", b="b", vss=DS)),
    ("Xcma", "d2s_cma", 40.0, 314.0, 0, dict(a="a", pa="pa", vss=DS)),
]
# pad stubs -> nets (pad cell labels on 36/10)
STUBS = dict(ng0="b", ng1="b", ng4="b", ng5="b", ng6="b", ng7="b", nrep="dabn", prep="dabp", ana="vfb",
             pg0="a", pg1="a", pg2="a", pg4="a", pg5="a", pg6="a", pg7="a")
# core-side pins: Metal2 stubs y 348.4 .. 350 (harness convention), x centre
PORTS = [("x", 40.0), ("y", 41.4), ("vbnc", 42.8), ("vbpc", 44.2), ("vabp", 45.6), ("vabn", 47.0), ("vcn2", 48.4),
         ("en_hv", 49.8), ("vfb", 57.0)]
# Metal3 rails (room map, both variants): (net, y0, y1)
RAILS = [(DS, 198.0, 205.0), (DV, 206.0, 229.0), (DS, 230.0, 245.0), ("VSS", 246.0, 253.0), ("VDD", 254.0, 261.0),
         (DV, 262.0, 285.0), (DS, 286.0, 293.0), (DV, 294.0, 301.0), (DS, 302.0, 309.0), ("VDD", 310.0, 317.0),
         ("VSS", 318.0, 325.0), (DS, 326.0, 333.0), (DV, 334.0, 341.0), (DS, 342.0, 348.39)]
ROUTE_ORDER = ["dabn", "dabp", "b", "a", "x", "y", "vbnc", "vabn", "vcn2", "l1", "l2", "pl", "pr", "pa", "pb", "PAD",
               "en_b", "en_hv", "vabp", "vbpc", "vfb"]
L = {"m1": (34, 0), "m2": (36, 0), "via1": (35, 0), "via2": (38, 0), "m1_lbl": (34, 10), "m2_lbl": (36, 10),
     "m3": (42, 0)}


def um(v):
    return int(round(v / 0.001))


class Build:
    def __init__(self):
        self.ly = db.Layout()
        self.ly.dbu = 0.001
        self.ly.read(PAD_GDS)
        self.pad = self.ly.cell(PAD_CELL)
        self.pad.name = PAD_CELL + "_gutted"
        self.top = self.ly.create_cell(TOP)
        self.top.insert(db.CellInstArray(self.pad.cell_index(), db.Trans()))
        self.li = {k: self.ly.layer(*v) for k, v in L.items()}
        self.terms = {}            # net -> list of (layer, Region)
        self.stub_terms()

    def texts(self, cell, keep=False):
        """(text, layer key, point) for every text on 34/10, 36/10 in cell (recursive); removes them unless keep."""
        out = []
        for key in ("m1_lbl", "m2_lbl"):
            it = cell.begin_shapes_rec(self.li[key])
            while not it.at_end():
                s = it.shape()
                if s.is_text():
                    d = s.text.trans.disp
                    out.append((s.text.string, "m1" if key == "m1_lbl" else "m2", it.trans() * db.Point(d.x, d.y)))
                it.next()
            if not keep:
                for c in [cell.cell_index()] + list(cell.called_cells()):
                    self.ly.cell(c).shapes(self.li[key]).clear()
        return out

    def poly_at(self, cell, layer, pt, trans):
        """The merged metal polygon of `cell` (flat) on layer containing point pt (cell coordinates), in top coords."""
        reg = db.Region(cell.begin_shapes_rec(self.li[layer])).merged()
        hit = reg.interacting(db.Region(db.Box(pt.x - 5, pt.y - 5, pt.x + 5, pt.y + 5)))
        return hit.transformed(trans)

    def add_term(self, net, layer, region):
        if net is None or region.is_empty():
            return
        self.terms.setdefault(net, []).append((layer, region))

    def stub_terms(self):
        # keep=True: the pad's subcells include PDK cells (comp018green_esd_cdm, ...) whose labels must stay as in the PDK
        # (a same-name cell with other content must not ship); only the stub labels of the pad cell itself go, below
        for name, lay, pt in self.texts(self.pad, keep=True):
            if name in STUBS:
                self.add_term(STUBS[name], lay, self.poly_at(self.pad, lay, pt, db.Trans()))
        # remove the stub labels from the pad cell (they would become ports); keep PAD and the rails
        keep = []
        for key in ("m1_lbl", "m2_lbl"):
            sh = self.pad.shapes(self.li[key])
            for s in list(sh.each()):
                if s.is_text() and s.text.string in STUBS:
                    sh.erase(s)
        # PAD: the moved strap / riser (Metal2) is the terminal of net PAD
        m2 = db.Region(self.pad.begin_shapes_rec(self.li["m2"])).merged()
        riser = m2.interacting(db.Region(db.Box(um(PAD_PROBE[0]), um(PAD_PROBE[1]), um(PAD_PROBE[0] + 0.2),
                                                 um(PAD_PROBE[1] + 0.2))))
        self.add_term("PAD", "m2", riser)
        self.top.shapes(self.li["m2_lbl"]).insert(db.Text("PAD", db.Trans(um(PAD_PROBE[0] + 0.1), um(PAD_PROBE[1] + 0.1))))

    def place(self):
        for inst, cname, x, y, rot, netmap in PLACE:
            src = db.Layout()
            src.read(os.path.join(R, CELLS[cname]))
            sc = src.top_cells()[0]
            # copy the cell into our layout
            c = self.ly.create_cell(inst + "_" + cname)
            c.copy_tree(sc)
            c.flatten(True)       # one cell per instance: every device under the Dualgate of its own cell (Magic)
            ct = db.DCplxTrans(1.0, rot, False, 0, 0)
            bb = c.dbbox().transformed(ct)
            t = db.DCplxTrans(1.0, rot, False, x - bb.left, y - bb.bottom)
            itrans = db.ICplxTrans(t, self.ly.dbu)
            for name, lay, pt in self.texts(c):
                if name not in netmap:
                    print(f"  {inst}: label {name} not mapped")
                    continue
                reg = self.poly_at(c, lay, pt, itrans)
                net = netmap[name]
                if inst in PIN_VIAS and lay == "m1" and net is not None and net not in SUPPLIES and net != "DVSS":
                    cb = reg.bbox().center()          # pin centre, on the 5 nm grid
                    p = db.Point(int(round(cb.x / 5)) * 5, int(round(cb.y / 5)) * 5)
                    pad = db.Box(p.x - um(0.19), p.y - um(0.19), p.x + um(0.19), p.y + um(0.19))
                    self.top.shapes(self.li["via1"]).insert(db.Box(p.x - um(0.13), p.y - um(0.13), p.x + um(0.13), p.y + um(0.13)))
                    self.top.shapes(self.li["m2"]).insert(pad)
                    reg, lay = db.Region(pad), "m2"
                self.add_term(net, lay, reg)
            self.top.insert(db.DCellInstArray(c.cell_index(), t))
            # a cell with p+ substrate taps (its ring on DVSS) stands in an ISOSUB (23/5) region, as the pad's own DVSS
            # devices and l2-input-pad's cells do: there the substrate is the cell's DVSS, outside it the substrate is
            # VSS (the pad's tap ring), so that extraction keeps DVSS and VSS apart
            rg = lambda l, d: db.Region(c.begin_shapes_rec(self.ly.layer(l, d))).merged()
            if not ((rg(22, 0) & rg(31, 0)) - rg(21, 0)).is_empty():
                self.top.shapes(self.ly.layer(23, 5)).insert(db.DBox(x, y, x + bb.width(), y + bb.height()))
            print(f"{inst:8s} {cname:24s} at ({x:.2f}, {y:.2f}) rot {rot}: "
                  f"{bb.width():.2f} x {bb.height():.2f} -> x {x + bb.width():.2f}, y {y + bb.height():.2f}")

    def prewire(self):
        """Hand-drawn: the a bus on Metal1 just above the PMOS gate stubs (pg0..pg2, pg4..pg7; pg3 is the replica
        leg prep), under the PAD jog (Metal2). Each stub's Metal1 strap is extended up into the bus."""
        straps = [(11.54, 19.28), (20.4, 21.21), (24.64, 28.08), (38.07, 45.79), (46.915, 50.37), (53.81, 54.62),
                  (55.745, 63.485)]
        m1 = self.top.shapes(self.li["m1"])
        bus = db.Box(um(11.54), um(209.65), um(63.485), um(210.15))
        m1.insert(bus)
        for x1, x2 in straps:
            m1.insert(db.Box(um(x1), um(209.2), um(x2), um(209.7)))
        # the bus replaces the gate stubs (pad part, below the bus); cell terminals of a elsewhere stay
        self.terms["a"] = [t for t in self.terms["a"] if not (t[0] == "m2" and t[1].bbox().top < um(209.7)
                                                              and t[1].bbox().left > um(0) and t[1].bbox().right < um(75))]
        self.add_term("a", "m1", db.Region(bus))

    def bridges(self):
        """Metal3 crossings between the rail bands (COMMON_RULES, "Metal3 crossings in wide pads"): one 0.38 um track
        per gap (0.31 um from the bands), Via2 and a Metal2 pad at each tap; the pads are terminals of the net."""
        li3 = self.ly.layer(42, 0)
        for net, y, xs in BRIDGES:
            self.top.shapes(li3).insert(db.Box(um(min(xs) - 0.19), um(y - 0.19), um(max(xs) + 0.19), um(y + 0.19)))
            taps = db.Region()
            for x in xs:
                pad = db.Box(um(x - 0.19), um(y - 0.19), um(x + 0.19), um(y + 0.19))
                self.top.shapes(self.li["via2"]).insert(db.Box(um(x - 0.13), um(y - 0.13), um(x + 0.13), um(y + 0.13)))
                self.top.shapes(self.li["m2"]).insert(pad)
                taps.insert(pad)
            # one terminal for all taps: they are joined by the Metal3 track, so the router must not join them again
            # on Metal1 / Metal2 through the crossing windows (it did so up to 2026-12-03: redundant same-net wires)
            self.add_term(net, "m2", taps)
            print(f"bridge {net}: Metal3 at y {y}, taps {xs}")

    def rail_labels(self):
        """Copy the pad cell's rail labels (Metal3 / Metal4 / Metal5 label layers) into the top cell, so that the supply
        nets are named at the top level too (harness view, contact check)."""
        for l in (42, 46, 81):
            li = self.ly.layer(l, 10)
            for sh in self.pad.shapes(li).each():
                if sh.is_text():
                    self.top.shapes(li).insert(sh.text)

    def ports(self):
        for net, x in PORTS:
            y0 = PORT_Y0.get(net, 348.4)
            b = db.Box(um(x - 0.25), um(y0), um(x + 0.25), um(350.0))
            self.top.shapes(self.li["m2"]).insert(b)
            self.top.shapes(self.li["m2_lbl"]).insert(db.Text(net, db.Trans(um(x), um(349.6))))
            self.add_term(net, "m2", db.Region(b))

    def obstacles(self):
        return {lay: db.Region(self.top.begin_shapes_rec(self.li[lay])).merged() for lay in ("m1", "m2")}

    def route(self, nets=None, passes=3):
        g = RT.Grid(*GRID)
        failed_rings = self.supplies_direct()
        order = list(nets or ROUTE_ORDER)
        best = None
        for it in range(passes):
            rt = RT.Router(g, self.obstacles())
            rt.reserve = getattr(self, "reserve", {})
            via2 = self.supplies_routed(rt, failed_rings)
            ok, bad = [], []
            for net in order:
                t = self.terms.get(net, [])
                if len(t) < 2:
                    continue
                p = rt.route(net, [(lay, reg) for lay, reg in t])
                (ok if p else bad).append(net)
            print(f"pass {it}: {len(ok)} nets routed, failed: {bad}")
            bad = self.ripup_reroute(rt, bad)
            print(f"pass {it} after rip-up: failed: {bad}")
            if best is None or len(bad) < len(best[2]):
                best = (rt, via2, bad)
            if not bad:
                break
            order = bad + [n for n in order if n not in bad]
        rt, via2, bad = best
        self.rt = rt
        self.close_gaps(rt)
        for bx in via2:
            self.top.shapes(self.li["via2"]).insert(bx)
        for lay in ("m1", "m2", "via1"):
            self.top.shapes(self.li[lay]).insert(rt.wires[lay])
        self.failed = bad
        return bad

    def close_gaps(self, rt, d=0.15):
        """Fill gaps narrower than 2 d between metal of the same net (two paths of one net, or a wire and its own pin
        line, a grid step apart), where no other net's metal comes within the spacing rule of the fill."""
        n_fill = 0
        dd = um(d)
        for lay, sp in (("m1", 0.23), ("m2", 0.28)):
            allw = rt.wires[lay].dup()
            for net, sh in rt.netshapes.items():
                own = sh[lay].dup()
                for l2, reg in self.terms.get(net, []):
                    if l2 == lay:
                        own += reg
                if own.is_empty():
                    continue
                own.merge()
                closed = own.sized(dd, dd, 2).sized(-dd, -dd, 2)   # mode 2: square corners on Manhattan shapes
                add = closed - own
                if add.is_empty():
                    continue
                foreign = (rt.obst[lay] - own) + (allw - sh[lay])
                ok = db.Region()
                for p in add.each():
                    if not p.is_box() and any(e.dx() != 0 and e.dy() != 0 for e in p.each_edge()):
                        continue                      # not Manhattan: skip
                    if any(q.x % 5 or q.y % 5 for q in p.each_point_hull()):
                        continue                      # off the 5 nm grid: skip
                    pr = db.Region(p)
                    if (pr.sized(um(sp)) & foreign).is_empty():
                        ok += pr
                if not ok.is_empty():
                    sh[lay] += ok
                    rt.wires[lay] += ok
                    n_fill += ok.count()
        for lay in ("m1", "m2"):
            rt.wires[lay].merge()
        print(f"close_gaps: {n_fill} fills")

    def ripup_reroute(self, rt, bad, rounds=6):
        """Rip up the nets that block a failed net, route it, route them again; repeat. The best state reached (fewest
        failed nets) is kept: a round can leave more nets open than it started with."""
        terms = lambda n: [(lay, reg) for lay, reg in self.terms.get(n, [])]
        snap = lambda: {n: {k: r.dup() for k, r in sh.items()} for n, sh in rt.netshapes.items()}
        best = (list(bad), snap())
        for _ in range(rounds):
            if not bad:
                break
            still = []
            for net in bad:
                hit = rt.blockers(net, terms(net))
                if hit is None:
                    still.append(net)
                    continue
                for h in hit:
                    rt.ripup(h)
                p = rt.route(net, terms(net))
                if not p:
                    still.append(net)
                for h in hit:
                    if not rt.route(h, terms(h)):
                        still.append(h)
            bad = list(dict.fromkeys(still))
            if len(bad) < len(best[0]):
                best = (list(bad), snap())
        if len(bad) > len(best[0]):
            rt.netshapes = best[1]
            rt.rebuild()
        return best[0] if len(bad) > len(best[0]) else bad

    def supply_rings(self, net):
        """The Metal1 terminals of a supply net, one merged polygon each (rings; Metal2 buses of the same net inside
        NMOS cells are tied to their ring by the cell itself)."""
        seen, out = [], []
        for lay, reg in self.terms.get(net, []):
            if lay != "m1":
                continue
            for poly in reg.each_merged():
                key = str(poly.bbox())
                if key not in seen:
                    seen.append(key); out.append(db.Region(poly))
        return out

    def supplies_direct(self):
        """Each ring to its rail by a Via1 + Via2 stack on the ring where the rail of its net lies above."""
        failed, n_ok = [], 0
        for net in SUPPLIES:
            bands = [(y0, y1) for n, y0, y1 in RAILS if n == net]
            for pr in self.supply_rings(net):
                done = False
                for y0, y1 in bands:
                    win = pr & db.Region(db.Box(um(GRID[0]), um(y0 + 0.6), um(GRID[2]), um(y1 - 0.6)))
                    for bx in [p.bbox() for p in win.each()]:
                        done = self.via_stack(None, net, "m1", bx)
                        if done:
                            break
                    if done:
                        break
                n_ok += done
                if not done:
                    failed.append((net, pr))
        print(f"supplies: {n_ok} rings tapped in place, {len(failed)} to route")
        self.supply_straps()
        return failed

    def supply_straps(self):
        """Metal2 supply straps of cells without a Metal1 ring of that net (the unit array's vdd): a Via2 centred on
        the strap every 2 um where a band of its net lies above (Metal3 checked), inside the strap's own width."""
        m3 = db.Region(self.top.begin_shapes_rec(self.ly.layer(42, 0))).merged()
        for net in SUPPLIES:
            bands = [(y0, y1) for n, y0, y1 in RAILS if n == net]
            m1t = db.Region()
            for lay, reg in self.terms.get(net, []):
                if lay == "m1":
                    m1t += reg
            n_via = 0
            for lay, reg in self.terms.get(net, []):
                if lay != "m2" or not reg.interacting(m1t).is_empty():
                    continue
                for y0, y1 in bands:
                    win = reg & db.Region(db.Box(um(GRID[0]), um(y0 + 0.6), um(GRID[2]), um(y1 - 0.6)))
                    for bx in [p.bbox() for p in win.each() if p.is_box()]:
                        if bx.width() < um(0.38) or bx.height() < um(0.5):
                            continue
                        xc = (bx.left + bx.right) // 2 // 5 * 5
                        for yy in range(bx.bottom + um(0.25), bx.top - um(0.25), um(2.0)):
                            v = db.Box(xc - um(0.13), yy - um(0.13), xc + um(0.13), yy + um(0.13))
                            if (db.Region(v) - m3).is_empty():
                                self.top.shapes(self.li["via2"]).insert(v)
                                n_via += 1
            if n_via:
                print(f"supplies: {net} Metal2 straps without ring: {n_via} Via2 to the rails")

    def supplies_routed(self, rt, failed):
        via2 = []
        for net, pr in failed:
            bands = [(y0, y1) for n, y0, y1 in RAILS if n == net]
            virt = [("m2", db.Region(db.Box(um(GRID[0]), um(y0 + 0.6), um(GRID[2]), um(y1 - 0.6)))) for y0, y1 in bands]
            paths = rt.route(net, [("m1", pr)], virtual=virt)
            if not paths:
                print(f"  supply {net}: ring at {pr.bbox().to_dtype(0.001)} FAILED")
                continue
            tg = set().union(*rt.last_virtual)
            end = paths[-1][-1] if paths[-1][-1] in tg else paths[-1][0]
            x, y = rt.g.xy(end[1], end[2])
            via2.append(db.Box(um(x - 0.13), um(y - 0.13), um(x + 0.13), um(y + 0.13)))
            # the landing pad keeps the wire's width (0.28 um) across the wire and 0.06 um end-of-line enclosure along
            # it: the router cleared the node for a wire, not for a 0.38 um square (M2.2a next to foreign Metal2)
            p = paths[-1]
            nb = (p[-2] if end == p[-1] else p[1]) if len(p) > 1 else None
            hx = hy = 0.19
            if nb is not None and nb[0] == end[0]:
                xn, yn = rt.g.xy(nb[1], nb[2])
                if abs(xn - x) < 1e-6:
                    hx = 0.14
                elif abs(yn - y) < 1e-6:
                    hy = 0.14
            pad = db.Box(um(x - hx), um(y - hy), um(x + hx), um(y + hy))
            rt.wires["m2"].insert(pad)
            rt.netshapes.setdefault(net, {"m1": db.Region(), "m2": db.Region(), "via1": db.Region()})["m2"].insert(pad)
        return via2

    def via_stack(self, rt, net, lay, bx):
        """Try Via1 (if the terminal is Metal1) + Via2 inside bx where Metal2 is free (0.3 um margin)."""
        m2 = db.Region(self.top.begin_shapes_rec(self.li["m2"])).merged()
        for _n, _t in self.terms.items():          # keep clear of every signal pin, too
            for _l, _r in _t:
                if _l == "m2" and _n not in SUPPLIES:
                    m2 += _r
        m3 = db.Region(self.top.begin_shapes_rec(self.ly.layer(42, 0))).merged()
        x0, y0, x1, y1 = bx.left, bx.bottom, bx.right, bx.top
        step = um(0.5)
        for yy in range(y0 + um(0.25), y1 - um(0.25), step):
            for xx in range(x0 + um(0.25), x1 - um(0.25), step):
                pad = db.Box(xx - um(0.19), yy - um(0.19), xx + um(0.19), yy + um(0.19))
                # the rail must cover the cut with V2.4a's enclosure (pad rails have notches)
                if not (db.Region(db.Box(xx - um(0.2), yy - um(0.2), xx + um(0.2), yy + um(0.2))) - m3).is_empty():
                    continue
                if lay == "m1":
                    if not (m2 & db.Region(pad.enlarged(um(0.29), um(0.29)))).is_empty():
                        continue
                    self.top.shapes(self.li["via1"]).insert(db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13)))
                    self.top.shapes(self.li["m2"]).insert(pad)
                    self.top.shapes(self.li["m1"]).insert(pad)
                self.top.shapes(self.li["via2"]).insert(db.Box(xx - um(0.13), yy - um(0.13), xx + um(0.13), yy + um(0.13)))
                self.top.shapes(self.li["m2"]).insert(pad)
                return True
        return False

    def net_labels(self):
        """A label on each routed signal net (its first Metal1 / Metal2 terminal), so that extraction names the node
        (PEX readability, LVS by name). Supplies are named by the rail labels, pins by the pin labels."""
        named = set(SUPPLIES) | {"VSS", "VDD"} | {n for n, _ in PORTS}
        for net, lst in self.terms.items():
            if net in named:
                continue
            for lay, reg in lst:
                if lay in ("m1", "m2") and not reg.is_empty():
                    bx = reg.decompose_trapezoids_to_region().each().__next__().bbox()
                    # on the drawing layer: Magic reads those texts as plain labels (the label purpose 10 makes ports)
                    self.top.shapes(self.li[lay]).insert(db.Text(net, db.Trans(bx.center().x, bx.center().y)))
                    break

    def write(self, path):
        drop_close_vias(self.ly, self.top)
        fill_same_net_notches(self.ly, self.top)
        finalize_hierarchy(self.ly, self.top, self.pad)
        write_gds(self.ly, path)


def drop_close_vias(ly, top, cuts=(((35, 0), (34, 0), (36, 0), 0.26), ((38, 0), (36, 0), (42, 0), 0.26))):
    """The grid router can put two vias of one net on neighbouring grid points (0.29 um: closer than the via spacing
    V1.2a / V2.2 of 0.26 um between the cuts, diagonal or straight). Where both cuts of such a pair sit in one merged
    polygon of the metal below and one of the metal above, the second cut is redundant: it is removed (connectivity
    unchanged). Top-level cuts only (the router's and the prewires'); the cells' own vias are left alone."""
    dbu = ly.dbu
    removed = 0
    for cut, lo, hi, space in cuts:
        li = ly.find_layer(*cut)
        if li is None:
            continue
        rlo = db.Region(top.begin_shapes_rec(ly.find_layer(*lo))).merged()
        rhi = db.Region(top.begin_shapes_rec(ly.find_layer(*hi))).merged()
        lo_polys, hi_polys = list(rlo.each()), list(rhi.each())

        def owner(polys, box):
            c = box.center()
            for i, p in enumerate(polys):
                if p.bbox().contains(c) and p.inside(c):
                    return i
            return None
        shapes = [s for s in top.shapes(li).each() if s.is_box()]
        gone = set()
        lim = int(round(space / dbu))
        for i, a in enumerate(shapes):
            if i in gone:
                continue
            ba = a.box
            for j in range(i + 1, len(shapes)):
                if j in gone:
                    continue
                bb = shapes[j].box
                dx = max(0, max(ba.left, bb.left) - min(ba.right, bb.right))
                dy = max(0, max(ba.bottom, bb.bottom) - min(ba.top, bb.top))
                if (dx * dx + dy * dy) >= lim * lim or ba == bb:
                    continue
                if owner(lo_polys, ba) is not None and owner(lo_polys, ba) == owner(lo_polys, bb) and \
                        owner(hi_polys, ba) is not None and owner(hi_polys, ba) == owner(hi_polys, bb):
                    gone.add(j)
        for j in sorted(gone, reverse=True):
            top.shapes(li).erase(shapes[j])
        removed += len(gone)
    if removed:
        print(f"drop_close_vias: {removed} redundant cut(s) closer than the via spacing removed")


def fill_same_net_notches(ly, top, rules=(((34, 0), 0.23), ((36, 0), 0.28))):
    """Spacing violations inside one net (a router wire meeting a cell pin a few nm off, a notch between a wire and its
    own via pad, two corners of the same net): extract Metal1 / Via1 / Metal2 / Via2 / Metal3 connectivity, run the
    spacing check on each net's own metal, and fill each violating gap with its bounding box where no other net's metal
    comes within the spacing rule of the fill. Top-level fills only."""
    dbu = ly.dbu
    l2n = db.LayoutToNetlist(db.RecursiveShapeIterator(ly, top, []))
    names = [("m1", (34, 0)), ("v1", (35, 0)), ("m2", (36, 0)), ("v2", (38, 0)), ("m3", (42, 0))]
    R = {n: l2n.make_polygon_layer(ly.layer(*ld), n) for n, ld in names}
    for n, _ in names:
        l2n.connect(R[n])
    for a, b in zip([n for n, _ in names], [n for n, _ in names][1:]):
        l2n.connect(R[a], R[b])
    l2n.extract_netlist()
    nl = l2n.netlist()
    circ = nl.circuit_by_name(top.name)
    n_fill = 0
    for (lay, sp) in rules:
        key = "m1" if lay == (34, 0) else "m2"
        allm = db.Region(top.begin_shapes_rec(ly.layer(*lay))).merged()
        sp_i = int(round(sp / dbu))
        fills = db.Region()
        g = 5                                                   # 5 nm grid
        for net in circ.each_net():
            own = l2n.shapes_of_net(net, R[key], True).merged()
            if own.count() == 0:
                continue
            for ep in own.space_check(sp_i).each():
                b = ep.bbox()
                b = db.Box(b.left // g * g, b.bottom // g * g, -(-b.right // g) * g, -(-b.top // g) * g)
                if b.width() == 0 or b.height() == 0:
                    b = b.enlarged(g if b.width() == 0 else 0, g if b.height() == 0 else 0)
                # the free area around the violation that touches it: the pocket between the two edges, closed
                # out to the rule distance
                free = db.Region(b.enlarged(sp_i, sp_i)) - own
                f = free.interacting(db.Region(b)).merged()
                if f.is_empty() or f.area() > int(1.0 / dbu / dbu):
                    continue
                if any(e.dx() != 0 and e.dy() != 0 for poly in f.each() for e in poly.each_edge()):
                    continue
                if (f.sized(sp_i) & (allm - own)).is_empty():
                    fills += f
        if not fills.is_empty():
            top.shapes(ly.layer(*lay)).insert(fills.merged())
            n_fill += fills.merged().count()
    if n_fill:
        print(f"fill_same_net_notches: {n_fill} same-net gap(s) closer than the spacing rule filled")
    fix_same_net_necks(ly, top, l2n, R)


def fix_same_net_necks(ly, top, l2n, R, rules=(("m1", (34, 0), 0.23, 0.23), ("m2", (36, 0), 0.28, 0.28))):
    """Width violations inside one net's metal (a router wire meeting a pin pad that is offset by less than the wire
    width: the union has a diagonal neck between two concave corners, M1.1 / M2.1): add the free area within half the
    rule width around the neck where no other net's metal comes within the spacing rule. Manhattan fills on the 5 nm
    grid only."""
    dbu = ly.dbu
    circ = l2n.netlist().circuit_by_name(top.name)
    n_fix = 0
    for key, lay, w, sp in rules:
        allm = db.Region(top.begin_shapes_rec(ly.layer(*lay))).merged()
        w_i, sp_i, g = int(round(w / dbu)), int(round(sp / dbu)), 5
        fills = db.Region()
        for net in circ.each_net():
            own = l2n.shapes_of_net(net, R[key], True).merged()
            if own.count() == 0:
                continue
            for ep in own.width_check(w_i).each():
                b = ep.bbox()
                b = db.Box(b.left // g * g, b.bottom // g * g, -(-b.right // g) * g, -(-b.top // g) * g)
                f = (db.Region(b.enlarged(w_i // 2, w_i // 2)) - own).merged()
                f = f.interacting(db.Region(b.enlarged(g, g)))
                if f.is_empty() or f.area() > int(0.5 / dbu / dbu):
                    continue
                if any(e.dx() != 0 and e.dy() != 0 for poly in f.each() for e in poly.each_edge()):
                    continue
                if (f.sized(sp_i) & (allm - own)).is_empty():
                    fills += f
        if not fills.is_empty():
            top.shapes(ly.layer(*lay)).insert(fills.merged())
            n_fix += fills.merged().count()
    if n_fix:
        print(f"fix_same_net_necks: {n_fix} same-net neck(s) narrower than the width rule filled")


def finalize_hierarchy(ly, top, pad):
    """One top cell whose children are the pad cell and the ISOSUB cell, and one PR boundary (L2_integration_TASK "Finalizing the layouts",
    as l2-input-pad): the placed primitives are flattened into the top cell (each carries Dualgate itself, so Magic
    extracts its devices as 6 V devices either way), the cells left unreferenced are pruned, the 0/0 shapes the primitives
    brought along are removed, and the pad's abutment box (its own 0/0 box) is the top cell's only 0/0 shape."""
    for inst in list(top.each_inst()):
        if inst.cell_index != pad.cell_index():
            inst.flatten()
    for c in list(ly.top_cells()):
        if c.cell_index() != top.cell_index():
            ly.prune_cell(c.cell_index(), -1)
    # texts: only the ones the build makes (net labels on the drawing layers, pins 36/10, rail labels); the std cells'
    # well labels (VNW 21/10, VPW 204/10) would become top-level ports once flattened into the top cell
    keep = {(34, 0), (36, 0), (36, 10), (42, 10), (46, 10), (81, 10)}
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        if (info.layer, info.datatype) in keep:
            continue
        for s in [s for s in top.shapes(li).each() if s.is_text()]:
            top.shapes(li).erase(s)
    # ISOSUB (23/5) of the placed cells: in a sub-cell at the origin, not in the top cell (the harness's gds-final
    # rewrites a custom pad's top cell from Magic's geometry and drops 23/5 shapes drawn directly in it; h-harness)
    li_iso = ly.layer(23, 5)
    if not top.shapes(li_iso).is_empty():
        iso = ly.cell(top.name + "_isosub") or ly.create_cell(top.name + "_isosub")
        iso.shapes(li_iso).insert(top.shapes(li_iso))
        top.shapes(li_iso).clear()
        top.insert(db.CellInstArray(iso.cell_index(), db.Trans()))
    l0 = ly.layer(0, 0)
    box = db.Region(pad.shapes(l0)).bbox()
    top.shapes(l0).clear()
    top.shapes(l0).insert(box)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--place-only", action="store_true")
    ap.add_argument("--out", default=os.path.join(MAC, "layout", "klayout", TOP + ".gds.gz"))
    a = ap.parse_args()
    b = Build()
    b.place()
    b.prewire()
    b.bridges()
    b.rail_labels()
    b.ports()
    if not a.place_only:
        b.route()
        b.net_labels()
        for line in b.rt.log:
            if any(n in line for n in b.failed):
                print("  ", line)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    b.write(a.out)
    print("wrote", a.out)
    json.dump({n: [(l, str(r.bbox().to_dtype(0.001))) for l, r in t] for n, t in b.terms.items()},
              open(re.sub(r"\.gds(\.gz)?$", ".terms.json", a.out), "w"), indent=1)


if __name__ == "__main__":
    main()
