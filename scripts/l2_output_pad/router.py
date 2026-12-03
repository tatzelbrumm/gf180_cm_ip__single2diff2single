# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""A small two-layer grid router (Metal1 / Metal2, Via1) for the output pad integration (session l2-output-pad).

Nets are routed one after the other on a uniform grid (pitch PITCH um). A grid node is blocked on a layer when its
centre lies within BLOAT um of any metal of that layer that does not belong to the net being routed (existing pad
metal, placed cells, wires of nets routed before). A net's terminals are polygons of its own metal (pin lines of the
cells, rings, rail windows); every grid node inside a terminal polygon (shrunk by half a wire width, or the polygon's
centre line if it is narrow) is a terminal node. Each net is a tree: start from one terminal, A* to the nearest node
of any other terminal, add the path, repeat. Wires are WIRE um wide; a layer change is a Via1 with 0.38 um pads.

Everything in um. Needs only klayout.db and numpy.
"""
import heapq
import math

import numpy as np
import klayout.db as db

PITCH = 0.29
WIRE = 0.28
VIA = 0.26
VPAD = 0.38
# clearance of a node from foreign metal: for a wire through the node (spacing + half wire) and for a via pad
BLOAT_W = {"m1": 0.23 + 0.14 + 0.005, "m2": 0.28 + 0.14 + 0.005}
BLOAT = {"m1": 0.23 + 0.19 + 0.005, "m2": 0.28 + 0.19 + 0.005}
VIA_COST = 6.0
DBU = 0.001
LAYERS = {"m1": (34, 0), "m2": (36, 0), "via1": (35, 0)}


def snap(v):
    return round(round(v / 0.005) * 0.005, 4)


class Grid:
    def __init__(self, x0, y0, x1, y1, pitch=PITCH):
        self.x0, self.y0, self.p = x0, y0, pitch
        self.nx = int((x1 - x0) / pitch) + 1
        self.ny = int((y1 - y0) / pitch) + 1

    def xy(self, i, j):
        return snap(self.x0 + i * self.p), snap(self.y0 + j * self.p)

    def ij(self, x, y):
        return int(round((x - self.x0) / self.p)), int(round((y - self.y0) / self.p))

    def raster(self, region):
        """Boolean array [nx, ny]: node centre inside region."""
        out = np.zeros((self.nx, self.ny), dtype=bool)
        if region.is_empty():
            return out
        px = 10  # tiny pixel (dbu) around each node centre
        org = db.Point(int(round(self.x0 / DBU)) - px // 2, int(round(self.y0 / DBU)) - px // 2)
        step = int(round(self.p / DBU))
        a = region.rasterize(org, db.Vector(step, step), db.Vector(px, px), self.nx, self.ny)
        for j, row in enumerate(a):
            for i, v in enumerate(row):
                if v > 0:
                    out[i, j] = True
        return out


class Router:
    def __init__(self, grid, obstacles):
        """obstacles: {'m1': Region, 'm2': Region} of all metal already drawn (in dbu)."""
        self.g = grid
        self.obst = {k: v.dup() for k, v in obstacles.items()}
        self.wires = {"m1": db.Region(), "m2": db.Region(), "via1": db.Region()}
        self.netshapes = {}     # net -> {'m1': Region, 'm2': Region}
        self.reserve = {}       # net -> {'m1': Region, 'm2': Region}: access lanes, foreign metal for every other net
        self.log = []

    @staticmethod
    def box(x1, y1, x2, y2):
        return db.Box(int(round(x1 / DBU)), int(round(y1 / DBU)), int(round(x2 / DBU)), int(round(y2 / DBU)))

    def terminal_nodes(self, layer, region):
        """Grid nodes inside the region (shrunk by half a wire, or its middle if too narrow)."""
        nodes = set()
        for poly in region.each_merged():
            pr = db.Region(poly)
            sh = pr.sized(-int(WIRE / 2 / DBU))
            src = sh if not sh.is_empty() else pr
            r = self.g.raster(src)
            idx = np.argwhere(r)
            if len(idx) == 0:  # narrow: take nodes within half a pitch of the polygon
                r = self.g.raster(pr.sized(int(self.g.p * 0.55 / DBU)))
                idx = np.argwhere(r)
            for i, j in idx:
                nodes.add((layer, int(i), int(j)))
        return nodes

    def rebuild(self):
        for lay in ("m1", "m2", "via1"):
            self.wires[lay] = db.Region()
        for n, sh in self.netshapes.items():
            for lay in ("m1", "m2", "via1"):
                if lay in sh:
                    self.wires[lay] += sh[lay]
        for lay in ("m1", "m2", "via1"):
            self.wires[lay].merge()

    def ripup(self, net):
        self.netshapes.pop(net, None)
        self.rebuild()

    def blockers(self, net, terminals):
        """Nets whose wires lie on the path this net would take if no other wire existed."""
        saved = self.wires
        self.wires = {"m1": db.Region(), "m2": db.Region(), "via1": db.Region()}
        keep = self.netshapes
        self.netshapes = {}
        try:
            paths = self._route_paths(net, terminals)
        finally:
            self.wires, self.netshapes = saved, keep
        if not paths:
            return None
        hw = WIRE / 2
        probe = {"m1": db.Region(), "m2": db.Region()}
        for path in paths:
            for n in path:
                x, y = self.g.xy(n[1], n[2])
                b = BLOAT[n[0]]
                probe[n[0]].insert(self.box(x - b, y - b, x + b, y + b))
        hit = []
        for other, sh in self.netshapes.items():
            if other == net or other in ("DVDD", "DVSS", "VDD", "VSS"):
                continue
            for lay in ("m1", "m2"):
                if lay in sh and not (sh[lay] & probe[lay]).is_empty():
                    hit.append(other)
                    break
        return hit

    def _route_paths(self, net, terminals):
        """route() without emitting: returns the paths or None."""
        emit, self.emit = self.emit, (lambda *a, **k: None)
        try:
            return self.route(net, terminals)
        finally:
            self.emit = emit

    def route(self, net, terminals, allow=None, virtual=None):
        """terminals: list of (layer, Region) of the net's own metal; virtual: list of (layer, Region) target areas
        that are not metal (rail windows): reached by any free node inside. Returns list of paths."""
        own = {"m1": db.Region(), "m2": db.Region()}
        for lay, reg in terminals:
            own[lay] += reg
        self._own_terms = {k: v.dup() for k, v in own.items()}
        if allow:
            for lay, reg in allow:
                own[lay] += reg
        blocked, vblock = {}, {}
        for lay in ("m1", "m2"):
            foreign = (self.obst[lay] - own[lay]) + (self.wires[lay] - self.netshapes.get(net, {}).get(lay, db.Region()))
            for other, rs in self.reserve.items():
                if other != net and lay in rs:
                    foreign += rs[lay]
            blocked[lay] = self.g.raster(foreign.sized(int(BLOAT_W[lay] / DBU)))
            vblock[lay] = self.g.raster(foreign.sized(int(BLOAT[lay] / DBU)))
        self._vblock = vblock
        tsets = []
        for lay, reg in terminals:
            ns = {n for n in self.terminal_nodes(lay, reg) if not blocked[n[0]][n[1], n[2]]}
            if not ns:
                ns = self.terminal_nodes(lay, reg)   # terminal under its own bloat: allow it
                if not ns:
                    ns = self.terminal_nodes(lay, reg.sized(int(self.g.p / DBU)))
                for n in ns:
                    blocked[n[0]][n[1], n[2]] = False
            tsets.append(ns)
        for lay, reg in (virtual or []):
            ns = {n for n in self.terminal_nodes(lay, reg) if not blocked[n[0]][n[1], n[2]]}
            tsets.append(ns)
        self.last_virtual = [tsets[len(terminals) + k] for k in range(len(virtual or []))]
        tree = set(tsets[0])
        todo = [t for t in tsets[1:]]
        paths = []
        if virtual:                       # reach one of the virtual targets, not all
            todo = todo[:len(terminals) - 1] + [set().union(*todo[len(terminals) - 1:])]
        while todo:
            targets = set().union(*todo)
            path = self.astar(tree, targets, blocked)
            if path is None:
                miss = []
                for t in todo:
                    xs = [self.g.xy(n[1], n[2]) for n in t]
                    miss.append((min(x for x, _ in xs), min(y for _, y in xs), max(x for x, _ in xs),
                                 max(y for _, y in xs)) if xs else "empty")
                self.log.append(f"{net}: no path for {len(todo)} terminal(s): {miss}")
                self.emit(net, paths)
                return None
            paths.append(path)
            tree |= set(path)
            end = path[-1]
            todo = [t for t in todo if end not in t]
        self.emit(net, paths)
        return paths

    def astar(self, starts, targets, blocked, margin=60):
        """Bounded search first (bounding box of starts and targets + margin nodes), then the whole grid."""
        if not targets or not starts:
            return None
        if margin is not None:
            pts = [(n[1], n[2]) for n in starts] + [(n[1], n[2]) for n in targets]
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            box = (min(xs) - margin, min(ys) - margin, max(xs) + margin, max(ys) + margin)
            p = self._astar(starts, targets, blocked, box)
            if p is not None:
                return p
        return self._astar(starts, targets, blocked, None)

    def _astar(self, starts, targets, blocked, box):
        tx = np.array([[n[1], n[2]] for n in targets])

        def h(n):
            d = np.abs(tx[:, 0] - n[1]) + np.abs(tx[:, 1] - n[2])
            return float(d.min())

        openq, came, gs = [], {}, {}
        for s in starts:
            gs[s] = 0.0
            heapq.heappush(openq, (h(s), 0.0, s))
        nx, ny = self.g.nx, self.g.ny
        seen = set()
        while openq:
            f, gc, n = heapq.heappop(openq)
            if n in seen:
                continue
            seen.add(n)
            if n in targets:
                path = [n]
                while path[-1] in came:
                    path.append(came[path[-1]])
                return path[::-1]
            lay, i, j = n
            # preferred directions: m1 horizontal, m2 vertical (cheaper)
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ii, jj = i + di, j + dj
                if not (0 <= ii < nx and 0 <= jj < ny) or blocked[lay][ii, jj]:
                    continue
                if box is not None and not (box[0] <= ii <= box[2] and box[1] <= jj <= box[3]):
                    continue
                c = 1.0 if (lay == "m1" and dj == 0) or (lay == "m2" and di == 0) else 1.6
                m = (lay, ii, jj)
                ng = gc + c
                if ng < gs.get(m, 1e18):
                    gs[m], came[m] = ng, n
                    heapq.heappush(openq, (ng + h(m), ng, m))
            ol = "m2" if lay == "m1" else "m1"
            if not self._vblock[ol][i, j] and not self._vblock[lay][i, j]:
                m = (ol, i, j)
                ng = gc + VIA_COST
                if ng < gs.get(m, 1e18):
                    gs[m], came[m] = ng, n
                    heapq.heappush(openq, (ng + h(m), ng, m))
        return None

    def emit(self, net, paths):
        ns = self.netshapes.setdefault(net, {"m1": db.Region(), "m2": db.Region(), "via1": db.Region()})
        ns.setdefault("via1", db.Region())
        hw = WIRE / 2
        for path in paths:
            k = 0
            while k < len(path) - 1:
                a, b = path[k], path[k + 1]
                if a[0] != b[0]:            # via
                    x, y = self.g.xy(a[1], a[2])
                    v = self.box(x - VIA / 2, y - VIA / 2, x + VIA / 2, y + VIA / 2)
                    p = self.box(x - VPAD / 2, y - VPAD / 2, x + VPAD / 2, y + VPAD / 2)
                    self.wires["via1"].insert(v); ns["via1"].insert(v)
                    for lay in ("m1", "m2"):
                        self.wires[lay].insert(p); ns[lay].insert(p)
                    k += 1
                    continue
                # extend a straight run
                m = k + 1
                d = (b[1] - a[1], b[2] - a[2])
                while m + 1 < len(path) and path[m + 1][0] == a[0] and \
                        (path[m + 1][1] - path[m][1], path[m + 1][2] - path[m][2]) == d:
                    m += 1
                x1, y1 = self.g.xy(a[1], a[2])
                x2, y2 = self.g.xy(path[m][1], path[m][2])
                bx = self.box(min(x1, x2) - hw, min(y1, y2) - hw, max(x1, x2) + hw, max(y1, y2) + hw)
                self.wires[a[0]].insert(bx); ns[a[0]].insert(bx)
                k = m
            # path ends: a connector box = bounding box of the node's wire square and the touched terminal metal
            # near it, so that the wire covers the pin line's full width (no notch, no sliver gap)
            for n in (path[0], path[-1]):
                x, y = self.g.xy(n[1], n[2])
                bx = self.box(x - hw, y - hw, x + hw, y + hw)
                t = getattr(self, "_own_terms", {}).get(n[0])
                if t is not None and not t.is_empty():
                    near = t & db.Region(bx.enlarged(int(0.30 / DBU), int(0.30 / DBU)))
                    if not near.is_empty():
                        cb = bx + near.bbox()
                        lay = n[0]
                        sp = int((0.23 if lay == "m1" else 0.28) / DBU)
                        foreign = (self.obst[lay] - t) + (self.wires[lay] - ns[lay])
                        extra = db.Region(cb) - db.Region(bx) - t
                        if extra.is_empty() or (extra.sized(sp) & foreign).is_empty():
                            bx = cb
                self.wires[n[0]].insert(bx); ns[n[0]].insert(bx)
        for lay in ("m1", "m2", "via1"):
            self.wires[lay].merge()
