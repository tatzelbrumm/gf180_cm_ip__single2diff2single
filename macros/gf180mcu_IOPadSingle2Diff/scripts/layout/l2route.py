# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Placement and wiring helpers of the input pad integration (session l2-input-pad).

Conventions: horizontal wires on Metal1 (channel tracks) or Metal3 (gap wires between the pad's rail bands),
vertical wires on Metal2 (pin stubs, corridor tracks). Every wire and via pad is 0.38 um wide; tracks sit on a
0.66 um pitch (0.28 um space, the Metal2/Metal3 rule; Metal1 needs 0.23). The Router records every wire with its
net and checks same-layer spacing between different nets before the PDK deck runs (a quick first filter only; the
PDK DRC and LVS are the checks that count).
"""
import itertools

import klayout.db as kdb

import l2lib as L
from l2lib import Box

PITCH = 0.66
W = 0.38
HW = W / 2


def read_pins(gds):
    """net -> list of (layer, x, y) from the text labels (datatype 10); outline (w, h); top cell name."""
    ly = kdb.Layout()
    ly.read(gds)
    top = ly.top_cells()[0]
    out = {}
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        if info.datatype != 10:
            continue
        it = top.begin_shapes_rec(li)
        while not it.at_end():
            s = it.shape()
            if s.is_text():
                p = it.trans() * s.text.trans.disp
                out.setdefault(s.text_string, []).append((info.layer, round(p.x * ly.dbu, 4), round(p.y * ly.dbu, 4)))
            it.next()
    b = top.dbbox()
    return out, (round(b.width(), 4), round(b.height(), 4)), top.name


class Inst:
    """A primitive placed in the builder's top cell. rot in {0, 90, 180, 270} (counter-clockwise) and mirror (about
    the x axis, before the rotation) as KLayout's DCplxTrans; (x, y) is where the outline's lower-left corner lands."""

    def __init__(self, b, name, gds, x, y, rot=0, mirror=False, isosub=False):
        self.name = name
        self.pins_raw, (self.w0, self.h0), cname = read_pins(gds)
        self.cell = L.load_cell(b, gds, cname)
        t = kdb.DCplxTrans(1.0, rot, mirror, 0, 0)
        bb = kdb.DBox(0, 0, self.w0, self.h0).transformed(t)
        self.t = kdb.DCplxTrans(x - bb.left, y - bb.bottom) * t
        b.cell.insert(kdb.DCellInstArray(self.cell.cell_index(), self.t))
        ob = kdb.DBox(0, 0, self.w0, self.h0).transformed(self.t)
        self.x, self.y, self.x1, self.y1 = ob.left, ob.bottom, ob.right, ob.top
        self.w, self.h = ob.width(), ob.height()
        self.pins = {}
        for n, v in self.pins_raw.items():
            self.pins[n] = []
            for ly, px, py in v:
                p = self.t * kdb.DPoint(px, py)
                self.pins[n].append((ly, round(p.x, 4), round(p.y, 4)))
        if isosub:
            L.m_box(b, (23, 5), self.x, self.y, self.x1, self.y1)

    def edge_of(self, px, py, tol=2.0):
        d = {"N": self.y1 - py, "S": py - self.y, "W": px - self.x, "E": self.x1 - px}
        e = min(d, key=d.get)
        return e if d[e] < tol else None

    def pin(self, net, edge=None, layer=36):
        """[(x, y)] of the pins of one net (label points), optionally only those on one edge."""
        out = [(px, py) for ly, px, py in self.pins.get(net, []) if ly == layer and
               (edge is None or self.edge_of(px, py) == edge)]
        if not out:
            raise KeyError(f"{self.name}: no pin {net} on edge {edge}")
        return out

    def buses(self, net):
        """y of the Metal2 buses (west/east pins) of an NMOS-style cell for one net (west labels)."""
        return sorted({py for ly, px, py in self.pins.get(net, []) if ly == 36 and self.edge_of(px, py) == "W"})


class Router:
    def __init__(self, b):
        self.b = b
        self.segs = {"m1": [], "m2": [], "m3": []}   # (net, box)

    def _add(self, layer, net, x1, y1, x2, y2):
        bx = Box(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
        self.b.box(layer, bx)
        self.segs[layer].append((net, bx))
        return bx

    def wire(self, layer, net, x1, y1, x2, y2, w=W):
        """Straight wire of width w between two points (horizontal or vertical); extends w/2 beyond both ends."""
        h = w / 2
        if abs(y1 - y2) < 1e-9:
            return self._add(layer, net, min(x1, x2) - h, y1 - h, max(x1, x2) + h, y1 + h)
        if abs(x1 - x2) < 1e-9:
            return self._add(layer, net, x1 - h, min(y1, y2) - h, x1 + h, max(y1, y2) + h)
        raise ValueError(f"wire {net} not straight: {x1, y1, x2, y2}")

    def box(self, layer, net, x1, y1, x2, y2):
        return self._add(layer, net, x1, y1, x2, y2)

    def via(self, net, x, y, lower, upper):
        """Via stack from `lower` to `upper` metal at (x, y), pads 0.38 um."""
        ms = ["m1", "m2", "m3"]
        i0, i1 = ms.index(lower), ms.index(upper)
        for m in ms[i0:i1 + 1]:
            self._add(m, net, x - HW, y - HW, x + HW, y + HW)
        for k in range(i0, i1):
            L.route.vias(self.b, Box(x - HW, y - HW, x + HW, y + HW), ms[k], ms[k + 1])

    def check(self, extra=None):
        """Same-layer spacing between wires of different nets (0.28 um on Metal2/3, 0.23 on Metal1)."""
        errs = []
        for layer, segs in self.segs.items():
            sp = 0.23 if layer == "m1" else 0.28
            segs = sorted(segs, key=lambda s: s[1].x1)
            for i, (n1, a) in enumerate(segs):
                for n2, c in segs[i + 1:]:
                    if c.x1 > a.x2 + sp:
                        break
                    if n1 == n2:
                        continue
                    if c.x1 < a.x2 + sp - 1e-6 and a.x1 < c.x2 + sp - 1e-6 and \
                            c.y1 < a.y2 + sp - 1e-6 and a.y1 < c.y2 + sp - 1e-6:
                        errs.append(f"{layer}: {n1} {a} / {n2} {c}")
        return errs


class Corridor:
    """Vertical Metal2 tracks at fixed x positions; allocate(net, lo, hi, prefer) picks a free position."""

    def __init__(self, xs):
        self.xs = list(xs)
        self.used = {x: [] for x in self.xs}   # x -> [(lo, hi, net)]

    def free(self, x, lo, hi, net):
        return all(n == net or hi + PITCH <= a or b + PITCH <= lo for a, b, n in self.used[x])

    def take(self, x, lo, hi, net):
        assert self.free(x, lo, hi, net), f"corridor x {x} busy for {net} [{lo}, {hi}]: {self.used[x]}"
        self.used[x].append((min(lo, hi), max(lo, hi), net))
        return x

    def allocate(self, net, lo, hi, order=None):
        lo, hi = min(lo, hi), max(lo, hi)
        for x in (order or self.xs):
            if self.free(x, lo, hi, net):
                return self.take(x, lo, hi, net)
        raise RuntimeError(f"no corridor track for {net} [{lo:.2f}, {hi:.2f}]")
