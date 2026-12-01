"""Grid router for the slot integration (session l2-slot): Metal1, Metal2, Metal3 on one grid, Via1 and Via2.

Geometry rules used (PDK deck gf180mcu.drc, rule_decks/metal.rb and via.rb): metal width 0.23 (M1) / 0.28 (M2, M3),
space 0.23 / 0.28, minimum area 0.1444 um2; vias 0.26 square, space 0.26, enclosure 0.01 (0.06 at a line end).
Here: wires 0.30 wide, a 0.40 square pad on both metals at every via and bend, grid pitch 0.70 um in x and y, so
two nets on neighbouring tracks keep 0.30 (pad to pad) / 0.35 (pad to wire) / 0.40 (wire to wire).

Fixed geometry (the primitives' metal) blocks a node when a pad there would come closer than the space rule, and an
edge when its wire would; a net owns the nodes and edges around its own routed metal (rasterised with the same halo),
so later nets keep the space. Pin access is off-grid: a via stack on the pin's centre line and a short Metal3 jog
to the nearest grid node, checked exactly against the other nets' Metal3 before it is committed.
"""
import heapq
import itertools

import numpy as np
import klayout.db as db

DBU = 0.001
P = 0.70          # grid pitch
WW = 0.30         # wire width
PAD = 0.40        # via / bend pad
SP = {0: 0.23, 1: 0.28, 2: 0.28}
LAYER_NAMES = {0: "M1", 1: "M2", 2: "M3"}
GDS = {"M1": (34, 0), "M2": (36, 0), "M3": (42, 0), "V1": (35, 0), "V2": (38, 0), "V3": (40, 0), "M4": (46, 0)}
VIA = 0.26


def um(v):
    return int(round(v / DBU))


class Grid:
    def __init__(self, x0, y0, nx, ny):
        self.x0, self.y0, self.nx, self.ny = x0, y0, nx, ny
        # owner arrays: 0 free, -1 blocked for every net, k > 0 owned by net k
        self.node = np.zeros((3, nx, ny), np.int32)
        self.he = np.zeros((3, nx, ny), np.int32)      # edge (i,j)-(i+1,j)
        self.ve = np.zeros((3, nx, ny), np.int32)      # edge (i,j)-(i,j+1)
        self.shapes = {k: {} for k in range(3)}        # layer -> net -> db.Region of committed metal
        self.vias = []                                 # (kind, x, y, net)

    def x(self, i):
        return self.x0 + P * i

    def y(self, j):
        return self.y0 + P * j

    def ci(self, x):
        return int(round((x - self.x0) / P))

    def cj(self, y):
        return int(round((y - self.y0) / P))

    # ---- rasterisation -------------------------------------------------------------------------
    def _rng(self, lo, hi, org, n, half):
        """indices k with org + P k - half < hi and org + P k + half > lo (strict: touching at the space is ok)"""
        a = int(np.floor((lo - half - org) / P + 1e-9)) + 1 if True else 0
        a = max(0, int(np.ceil((lo - half - org) / P - 1e-9)))
        while a > 0 and org + P * (a - 1) + half > lo + 1e-9:
            a -= 1
        while a < n and not (org + P * a + half > lo + 1e-9):
            a += 1
        b = min(n - 1, int(np.floor((hi + half - org) / P + 1e-9)))
        while b >= 0 and not (org + P * b - half < hi - 1e-9):
            b -= 1
        while b + 1 < n and org + P * (b + 1) - half < hi - 1e-9:
            b += 1
        return a, b

    def _mark(self, arr, ia, ib, ja, jb, net):
        if ia > ib or ja > jb:
            return
        sub = arr[ia:ib + 1, ja:jb + 1]
        if net < 0:
            sub[...] = -1
            return
        free = sub == 0
        other = (sub > 0) & (sub != net)
        sub[free] = net
        sub[other] = -1

    def block_box(self, layer, l, b, r, t, net=-1):
        """Mark what a box of metal on `layer` (owned by `net`, -1 = fixed / anybody's) forbids to other nets."""
        s = SP[layer]
        hp, hw = PAD / 2, WW / 2
        # nodes: a pad there would be closer than s
        ia, ib = self._rng(l - s, r + s, self.x0, self.nx, hp)
        ja, jb = self._rng(b - s, t + s, self.y0, self.ny, hp)
        self._mark(self.node[layer], ia, ib, ja, jb, net)
        # horizontal edges (i,j)-(i+1,j): wire x from x_i - hw to x_i + P + hw, y +-hw
        ia = max(0, int(np.ceil((l - s - hw - P - self.x0) / P - 1e-9)))
        while ia > 0 and self.x0 + P * (ia - 1) + P + hw > l - s + 1e-9:
            ia -= 1
        while ia < self.nx and not (self.x0 + P * ia + P + hw > l - s + 1e-9):
            ia += 1
        ib = min(self.nx - 2, int(np.floor((r + s + hw - self.x0) / P + 1e-9)))
        while ib >= 0 and not (self.x0 + P * ib - hw < r + s - 1e-9):
            ib -= 1
        ja, jb = self._rng(b - s, t + s, self.y0, self.ny, hw)
        self._mark(self.he[layer], ia, ib, ja, jb, net)
        # vertical edges
        ja = max(0, int(np.ceil((b - s - hw - P - self.y0) / P - 1e-9)))
        while ja > 0 and self.y0 + P * (ja - 1) + P + hw > b - s + 1e-9:
            ja -= 1
        while ja < self.ny and not (self.y0 + P * ja + P + hw > b - s + 1e-9):
            ja += 1
        jb = min(self.ny - 2, int(np.floor((t + s + hw - self.y0) / P + 1e-9)))
        while jb >= 0 and not (self.y0 + P * jb - hw < t + s - 1e-9):
            jb -= 1
        ia, ib = self._rng(l - s, r + s, self.x0, self.nx, hw)
        self._mark(self.ve[layer], ia, ib, ja, jb, net)

    def block_region(self, layer, region, net=-1):
        for poly in region.each():
            for tz in poly.decompose_trapezoids():
                bb = tz.bbox()
                self.block_box(layer, bb.left * DBU, bb.bottom * DBU, bb.right * DBU, bb.top * DBU, net)

    def commit(self, layer, net, region):
        """Committed metal of a net: kept for exact checks and rasterised as owned."""
        self.shapes[layer].setdefault(net, db.Region())
        self.shapes[layer][net] += region
        self.block_region(layer, region, net)

    def clash(self, layer, net, region):
        """True if `region` (metal of `net`) is closer than the space rule to committed metal of another net."""
        s = um(SP[layer])
        for n, reg in self.shapes[layer].items():
            if n == net:
                continue
            if not (reg.sized(s) & region).is_empty():
                return True
        return False

    # ---- search ----------------------------------------------------------------------------------
    def free(self, layer, i, j, net):
        v = self.node[layer, i, j]
        return v == 0 or v == net

    def route(self, net, sources, targets, cost=None, max_exp=600000):
        """A* from any node in `sources` to any node in `targets` (sets of (layer, i, j)). Returns the node path."""
        cost = cost or {0: (4.0, 4.0), 1: (2.5, 2.5), 2: (1.0, 1.0)}
        vcost = 4.0
        tl = list(targets)
        ti = np.array([t[1] for t in tl])
        tj = np.array([t[2] for t in tl])
        tset = set(tl)

        def h(i, j):
            return float(np.min(np.abs(ti - i) + np.abs(tj - j))) * 1.0

        openh = []
        g = {}
        prev = {}
        cnt = itertools.count()
        for s in sources:
            g[s] = 0.0
            heapq.heappush(openh, (h(s[1], s[2]), next(cnt), s))
        exp = 0
        while openh:
            f, _, cur = heapq.heappop(openh)
            if cur in tset:
                path = [cur]
                while path[-1] in prev:
                    path.append(prev[path[-1]])
                return path[::-1]
            exp += 1
            if exp > max_exp:
                return None
            L, i, j = cur
            gc = g[cur]
            nbrs = []
            if i + 1 < self.nx and self.he[L, i, j] in (0, net) and self.free(L, i + 1, j, net):
                nbrs.append(((L, i + 1, j), cost[L][0]))
            if i > 0 and self.he[L, i - 1, j] in (0, net) and self.free(L, i - 1, j, net):
                nbrs.append(((L, i - 1, j), cost[L][0]))
            if j + 1 < self.ny and self.ve[L, i, j] in (0, net) and self.free(L, i, j + 1, net):
                nbrs.append(((L, i, j + 1), cost[L][1]))
            if j > 0 and self.ve[L, i, j - 1] in (0, net) and self.free(L, i, j - 1, net):
                nbrs.append(((L, i, j - 1), cost[L][1]))
            if L < 2 and self.free(L + 1, i, j, net):
                nbrs.append(((L + 1, i, j), vcost))
            if L > 0 and self.free(L - 1, i, j, net):
                nbrs.append(((L - 1, i, j), vcost))
            for nb, c in nbrs:
                ng = gc + c
                if ng < g.get(nb, 1e18):
                    g[nb] = ng
                    prev[nb] = cur
                    heapq.heappush(openh, (ng + h(nb[1], nb[2]), next(cnt), nb))
        return None

    def path_geometry(self, path):
        """Metal per layer (db.Region in dbu) and vias [(kind, x, y)] for a node path."""
        regs = {0: db.Region(), 1: db.Region(), 2: db.Region()}
        vias = []
        hw, hp = WW / 2, PAD / 2
        for a, b in zip(path, path[1:]):
            if a[0] == b[0]:
                L = a[0]
                x1, y1, x2, y2 = self.x(a[1]), self.y(a[2]), self.x(b[1]), self.y(b[2])
                regs[L].insert(db.Box(um(min(x1, x2) - hw), um(min(y1, y2) - hw), um(max(x1, x2) + hw),
                                      um(max(y1, y2) + hw)))
            else:
                lo = min(a[0], b[0])
                x, y = self.x(a[1]), self.y(a[2])
                for L in (lo, lo + 1):
                    regs[L].insert(db.Box(um(x - hp), um(y - hp), um(x + hp), um(y + hp)))
                vias.append(("V1" if lo == 0 else "V2", x, y))
        # pads at the ends and at bends (line ends get the full pad: end-of-line rules and minimum area)
        for k, n in enumerate(path):
            L = n[0]
            ends = k == 0 or k == len(path) - 1
            bend = False
            if 0 < k < len(path) - 1:
                p0, p1 = path[k - 1], path[k + 1]
                if p0[0] == L == p1[0] and (p0[1] != p1[1]) and (p0[2] != p1[2]):
                    bend = True
            if ends or bend:
                x, y = self.x(n[1]), self.y(n[2])
                regs[L].insert(db.Box(um(x - hp), um(y - hp), um(x + hp), um(y + hp)))
        for L in regs:
            regs[L].merge()
        return regs, vias
