"""Grid router for xschem sheets: orthogonal wires on a 10-unit grid that obey xschem's connection rules.
xschem joins two nets wherever a wire end, a bend or a pin of one lies on a wire or pin of the other; plain crossings do
not connect. So: no collinear overlap of different nets, bends / ends / pins are exclusive to one net, a net may cross
another one only straight through."""
import heapq
H, V = 0, 1
class Grid:
    def __init__(self, x0, y0, x1, y1, pitch=10):
        self.p = pitch; self.x0, self.y0 = x0 // pitch - 2, y0 // pitch - 2; self.x1, self.y1 = x1 // pitch + 2, y1 // pitch + 2
        self.block = set()           # body nodes
        self.occ = {}                # node -> [netH, netV, netEnd]
        self.pins = {}               # node -> net
    def n(self, x, y): return (round(x / self.p), round(y / self.p))
    def body(self, x1, y1, x2, y2):  # block the open interior of a box
        a, b = self.n(min(x1, x2), min(y1, y2)), self.n(max(x1, x2), max(y1, y2))
        for i in range(a[0] + 1, b[0]):
            for j in range(a[1] + 1, b[1]): self.block.add((i, j))
    def pin(self, x, y, net):
        k = self.n(x, y); self.pins[k] = net; o = self.occ.setdefault(k, [None, None, None]); o[2] = net
    def ok_through(self, k, d, net):
        if k in self.block: return False
        if self.pins.get(k, net) != net: return False
        o = self.occ.get(k)
        if not o: return True
        if o[2] is not None and o[2] != net: return False
        if o[d] is not None and o[d] != net: return False
        return True
    def ok_end(self, k, net):        # bend, end or T at k
        if k in self.block and self.pins.get(k) != net: return False
        if self.pins.get(k, net) != net: return False
        o = self.occ.get(k)
        return not o or all(v is None or v == net for v in o)
    def mark(self, path, net):
        for i, k in enumerate(path):
            o = self.occ.setdefault(k, [None, None, None])
            end = i == 0 or i == len(path) - 1
            if not end:
                a, b = path[i - 1], path[i + 1]
                dA = H if a[1] == k[1] else V; dB = H if b[1] == k[1] else V
                if dA != dB: end = True
                else: o[dA] = net
            if end:
                o[0] = o[1] = o[2] = net
            else:
                pass
        # straight segments next to the ends carry their direction too
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]; d = H if a[1] == b[1] else V
            for k in (a, b):
                o = self.occ[k]
                if o[2] != net: o[d] = net
    def wire_nodes(self, net):
        return [k for k, o in self.occ.items() if o[0] == net or o[1] == net or o[2] == net]
    def route(self, src, targets, net, bend=6, cross=3, maxexp=400000):
        """A* from node src to any node in targets (set). Returns the node path or None."""
        bx0 = min(t[0] for t in targets); bx1 = max(t[0] for t in targets)
        by0 = min(t[1] for t in targets); by1 = max(t[1] for t in targets)
        def h(k): return max(bx0 - k[0], 0, k[0] - bx1) + max(by0 - k[1], 0, k[1] - by1)
        best = {}
        pq = [(h(src), 0, src, -1, None)]
        prev = {}
        exp = 0
        while pq:
            f, g, k, d, par = heapq.heappop(pq)
            if (k, d) in prev: continue
            prev[(k, d)] = par
            if k in targets and k != src and self.ok_end(k, net):
                path = [k]; st = (k, d)
                while prev[st] is not None:
                    st = prev[st]; path.append(st[0])
                return path[::-1]
            exp += 1
            if exp > maxexp: return None
            for nd, (dx, dy) in ((H, (1, 0)), (H, (-1, 0)), (V, (0, 1)), (V, (0, -1))):
                q = (k[0] + dx, k[1] + dy)
                if not (self.x0 <= q[0] <= self.x1 and self.y0 <= q[1] <= self.y1): continue
                if d != -1 and nd != d:      # bend at k
                    if k != src and not self.ok_end(k, net): continue
                    c = bend
                else: c = 0
                if q in targets:
                    if not self.ok_end(q, net): continue
                elif not self.ok_through(q, nd, net): continue
                o = self.occ.get(q)
                c += 1 + (cross if o and o[1 - nd] not in (None, net) else 0)
                ng = g + c
                st = (q, nd)
                if st in prev: continue
                if best.get(st, 1e18) <= ng: continue
                best[st] = ng
                heapq.heappush(pq, (ng + h(q), ng, q, nd, (k, d)))
        return None
def segments(path, p=10):
    """node path -> list of straight segments in sheet units"""
    segs = []; i = 0
    while i < len(path) - 1:
        j = i + 1
        d = H if path[i][1] == path[j][1] else V
        while j + 1 < len(path) and (H if path[j][1] == path[j + 1][1] else V) == d: j += 1
        (a, b), (c, e) = path[i], path[j]
        segs.append((a * p, b * p, c * p, e * p)); i = j
    return segs
