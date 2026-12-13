"""Redraws a gate-level xschem sheet as a human-readable, wired sheet: cells in columns by logic level (signal flow left
to right), supply rails beside each column, inputs on the left, outputs on the right, every signal a routed wire
(router.py). Nets the router cannot place fall back to labels on their pins (reported). Instance names, symbols and
properties are copied from the original sheet; connectivity comes from its xschem netlist."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import xs, router
from router import Grid, segments

def split_elems(text):
    out = []; i = 0; n = len(text)
    while i < n:
        if text[i] in ' \n\t': i += 1; continue
        j = i; depth = 0; started = False
        while j < n:
            c = text[j]
            if c == '\\': j += 2; continue
            if c == '{': depth += 1; started = True
            elif c == '}':
                depth -= 1
                if depth == 0:
                    k = text.find('\n', j); rest = text[j + 1:k if k >= 0 else n]
                    if rest.strip() == '': j = k if k >= 0 else n; break
            elif c == '\n' and depth == 0 and started: break
            j += 1
        out.append(text[i:j].rstrip('\n')); i = j + 1
    return out
def parse_C(e):
    m = re.match(r'C \{([^}]*)\} ([-\d.]+) ([-\d.]+) (\d) (\d) \{(.*)\}\s*$', e, re.S)
    return m.group(1), float(m.group(2)), float(m.group(3)), int(m.group(4)), int(m.group(5)), m.group(6)
def prop(props, k):
    m = re.search(r'(?:^|\s)' + k + r'=("(?:[^"\\]|\\.)*"|\S+)', props); return m and m.group(1).strip('"')
def sym_pins(sym):
    s = open(xs.find_sym(sym)).read(); pins = []
    for m in re.finditer(r'^B 5 ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) \{([^}]*)\}', s, re.M):
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4)); a = dict(re.findall(r'(\w+)=(\S+)', m.group(5)))
        pins.append((a['name'], round((x1 + x2) / 2), round((y1 + y2) / 2), a.get('dir', '')))
    return pins
def expand(name):
    m = re.match(r'(.*)\[(\d+):(\d+)\]$', name)
    if not m: return [name]
    a, b = int(m.group(2)), int(m.group(3)); st = -1 if a > b else 1
    return [f'{m.group(1)}[{k}]' for k in range(a, b + st, st)]

class Sheet:
    def __init__(self): self.E = ['v {xschem version=3.4.8RC file_version=1.3}', 'G {}', 'K {}', 'V {}', 'S {}', 'E {}']; self.k = 0
    def wire(self, x1, y1, x2, y2, net): self.E.append(f'N {x1} {y1} {x2} {y2} {{lab={net}}}')
    def label(self, x, y, net, flip=0):
        self.k += 1; self.E.append(f'C {{devices/lab_pin.sym}} {x} {y} 0 {flip} {{name=lw{self.k} sig_type=std_logic lab={net}}}')
    def raw(self, e): self.E.append(e)
    def write(self, path): open(path, 'w').write('\n'.join(self.E) + '\n')

def build(orig_sch, netlist, cell, out_sch, supplies, rails, outdirs=('out',), col_of=None, gap=80, report=print,
          keep_text=True, extra_right=(), right=()):
    """rails: {cell symbol basename: [(pin, net, rail_dx, stub_dy)]}: each supply pin gets a stub stub_dy up/down, then
    right to a vertical rail at x + rail_dx."""
    text = open(orig_sch).read(); els = split_elems(text)
    src = xs.read_spice(netlist)[cell]
    insts = {}; texts = []; ports = []
    for e in els:
        if e.startswith('C '):
            sym, x, y, r, f, p = parse_C(e); nm = prop(p, 'name')
            if sym.endswith(('ipin.sym', 'opin.sym', 'iopin.sym')): ports.append((sym.split('/')[-1][:-4], prop(p, 'lab')))
            elif sym.endswith(('lab_pin.sym', 'lab_wire.sym', 'noconn.sym', 'title.sym')): pass
            else: insts[nm] = dict(sym=sym, props=p, rf=(r, f))
        elif e.startswith('T ') and keep_text: texts.append(e)
    # nets per instance pin
    for nm, d in insts.items():
        key = 'X' + nm if ('X' + nm) in src['insts'] else nm
        if key not in src['insts']: key = next(k for k in src['insts'] if k.lstrip('Xx') == nm.lstrip('Xx'))
        si = src['insts'][key]; pins = sym_pins(d['sym']); r, f = d['rf']
        nodes = list(si['nodes']); out_ = []
        for pn, px, py, di in pins:
            bits = expand(pn); grp = nodes[:len(bits)]; nodes = nodes[len(bits):]
            net = pn if len(bits) > 1 and grp == bits else grp[0]
            assert len(bits) == 1 or grp == bits, (nm, pn, grp)
            if f: px = -px
            if r == 1: px, py = -py, px
            elif r == 2: px, py = -px, -py
            elif r == 3: px, py = py, -px
            out_.append((pn, px, py, di, net))
        assert not nodes, (nm, nodes)
        d['pins'] = out_
    # drivers / sinks
    drv = {}; sinks = {}
    for nm, d in insts.items():
        for pn, px, py, di, net in d['pins']:
            if net in supplies: continue
            if di == 'out' or pn in outdirs: drv[net] = nm
            else: sinks.setdefault(net, []).append(nm)
    portnets = {}
    busnets = {net for d in insts.values() for _, _, _, _, net in d['pins'] if re.search(r'\[\d+:\d+\]$', net)}
    for kind, lab in ports:
        for b in ([lab] if lab in busnets else expand(lab)): portnets[b] = kind
    # levels
    lvl = {}
    def level(nm, stack=()):
        if nm in lvl: return lvl[nm]
        if nm in stack: return 0
        L = 0
        for pn, px, py, di, net in insts[nm]['pins']:
            if net in supplies or drv.get(net) == nm: continue
            if net in drv: L = max(L, level(drv[net], stack + (nm,)) + 1)
        lvl[nm] = L; return L
    for nm in insts: level(nm)
    if col_of:
        for nm in insts:
            c = col_of(nm, insts[nm], lvl[nm])
            if c is not None: lvl[nm] = c
    used = sorted(set(lvl.values())); remap = {v: i for i, v in enumerate(used)}
    for nm in lvl: lvl[nm] = remap[lvl[nm]]
    ncol = max(lvl.values()) + 1
    cols = [[nm for nm in insts if lvl[nm] == c] for c in range(ncol)]
    # vertical sizes
    def ext(nm):
        ys = [py for _, _, py, _, _ in insts[nm]['pins']]; xs_ = [px for _, px, _, _, _ in insts[nm]['pins']]
        return min(ys), max(ys), min(xs_), max(xs_)
    # order: inputs by first use, then barycentre passes
    ypos = {}
    order_in = [b for kind, lab in ports for b in ([lab] if lab in busnets else expand(lab)) if kind != 'opin' and b not in supplies and b not in right]
    for i, b in enumerate(order_in): ypos[('port', b)] = i * 40
    def ysrc(net):
        if net in drv and drv[net] in ycell: return ycell[drv[net]]
        return ypos.get(('port', net), None)
    ycell = {}
    for it in range(3):
        for c, col in enumerate(cols):
            def bc(nm):
                v = [ysrc(net) for pn, px, py, di, net in insts[nm]['pins'] if net not in supplies and drv.get(net) != nm]
                v = [a for a in v if a is not None]
                if it > 0:  # pull towards sinks too
                    for pn, px, py, di, net in insts[nm]['pins']:
                        if drv.get(net) == nm:
                            v += [ycell[s] for s in sinks.get(net, []) if s in ycell]
                return sum(v) / len(v) if v else 0
            col.sort(key=bc)
            y = 0
            for nm in col:
                y0, y1, _, _ = ext(nm); y += -y0 + 40
                ycell[nm] = y; y += y1 + 40 + gap
    # column x: channel width from the nets that pass
    x = 300 + 40 * len(order_in) // 4
    colx = []
    for c, col in enumerate(cols):
        through = set()
        for net, d in drv.items():
            sc = [lvl[s] for s in sinks.get(net, [])]
            if sc and lvl[d] < c <= max(sc): through.add(net)
            if net in portnets and lvl[d] < c: through.add(net)
        for b in order_in:
            if any(lvl[s] >= c for s in sinks.get(b, [])): through.add(b)
        x += 20 * len(through) + 160
        w0 = min(ext(nm)[2] for nm in col); w1 = max(ext(nm)[3] for nm in col)
        x -= w0; colx.append(x)
        x += w1 + max([r[2] for nm in col for r in rails.get(os.path.basename(insts[nm]['sym'])[:-4], [])] + [0]) + 40
    xout = x + 20 * len([p for p in portnets if portnets[p] == 'opin']) // 2 + 300
    # scale y of columns to a common height
    H = max(max(ycell[nm] + ext(nm)[1] for nm in col) for col in cols) + 200
    for col in cols:
        hc = max(ycell[nm] + ext(nm)[1] for nm in col) + 200
        off = (H - hc) // 2 // 10 * 10
        for nm in col: ycell[nm] += off
    ytop, ybot = -200, H + 200
    g = Grid(-100, ytop - 200, xout + 200, ybot + 200)
    sh = Sheet()
    if texts:
        tys = [float(re.match(r'T \{.*?\} ([-\d.]+) ([-\d.]+)', t, re.S).group(2)) for t in texts]
        dy = (ytop - 600) - max(tys)
        for t in texts:
            m = re.match(r'(T \{.*?\}) ([-\d.]+) ([-\d.]+)(.*)$', t, re.S)
            sh.raw(f"{m.group(1)} {m.group(2)} {float(m.group(3)) + dy:g}{m.group(4)}")
    # instances
    pinxy = {}
    for c, col in enumerate(cols):
        for nm in col:
            d = insts[nm]; X, Y = colx[c], ycell[nm]; d['xy'] = (X, Y)
            sh.raw(f"C {{{d['sym']}}} {X} {Y} {d['rf'][0]} {d['rf'][1]} {{{d['props']}}}")
            y0, y1, x0, x1 = ext(nm); g.body(X + x0, Y + y0, X + x1, Y + y1)
            for pn, px, py, di, net in d['pins']:
                pinxy[(nm, pn)] = (X + px, Y + py); g.pin(X + px, Y + py, net)
    # supply rails per column
    railspan = {}
    for c, col in enumerate(cols):
        for nm in col:
            X, Y = insts[nm]['xy']; base = os.path.basename(insts[nm]['sym'])[:-4]
            for pn, net, rdx, sdy in rails.get(base, []):
                px, py = pinxy[(nm, pn)]
                path = [g.n(px, py), g.n(px, py + sdy), g.n(X + rdx, py + sdy)]
                full = []
                for a, b in zip(path, path[1:]):
                    st = 1 if (b[0] - a[0]) + (b[1] - a[1]) > 0 else -1
                    if a[0] == b[0]: seg = [(a[0], j) for j in range(a[1], b[1] + st, st)]
                    else: seg = [(i, a[1]) for i in range(a[0], b[0] + st, st)]
                    full += seg if not full else seg[1:]
                g.mark(full, net)
                for s_ in segments(full): sh.wire(*s_, net)
                railspan.setdefault((c, net, X + rdx), []).append(py + sdy)
    busx = {}
    for (c, net, rx), ys in railspan.items():
        yA = ytop - 40 * supplies.index(net) if net in supplies[:-1] else None
        if net == supplies[-1]: y0, y1 = min(ys), ybot
        else: y0, y1 = ytop - 40 * supplies.index(net), max(ys)
        full = [g.n(rx, y) for y in range(y0, y1 + 10, 10)]
        g.mark(full, net); sh.wire(rx, y0, rx, y1, net)
        busx.setdefault(net, []).append((rx, y0 if net != supplies[-1] else y1))
    for net, pts in busx.items():
        yb = pts[0][1]; xr = max(p[0] for p in pts)
        full = [g.n(x_, yb) for x_ in range(60, xr + 10, 10)]
        g.mark(full, net); sh.wire(60, yb, xr, yb, net)
        sh.raw(f"C {{devices/iopin.sym}} 60 {yb} 0 1 {{name=p_{net} lab={net}}}")
    # ports
    ins = [b for b in order_in]
    # order inputs by mean y of their sinks
    def ysink(b):
        v = [pinxy[(s, pn)][1] for s in sinks.get(b, []) for pn, px, py, di, net in insts[s]['pins'] if net == b]
        return sum(v) / len(v) if v else 0
    ins.sort(key=ysink)
    yin = max(0, int(min(ysink(b) for b in ins)) // 10 * 10 - 20 * len(ins) // 2) if ins else 0
    term = {}
    for i, b in enumerate(ins):
        y = yin + 30 * i
        sh.raw(f"C {{devices/ipin.sym}} 60 {y} 0 0 {{name=p_{re.sub(r'\W', '_', b)} lab={b}}}")
        g.pin(60, y, b); term.setdefault(b, []).append((60, y))
    outs = [b for b in portnets if portnets[b] in ('opin', 'iopin') and b not in supplies and b not in ins]
    def ydrv(b):
        if b in drv: return pinxy[next((drv[b], pn) for pn, px, py, di, net in insts[drv[b]]['pins'] if net == b)][1]
        return 0
    outs.sort(key=ydrv)
    yo = 0
    for i, b in enumerate(outs):
        y = max(yo, ydrv(b) // 10 * 10); yo = y + 30
        kind = portnets[b]
        sh.raw(f"C {{devices/{kind}.sym}} {xout} {y} 0 {1 if kind == 'iopin' else 0} {{name=p_{re.sub(r'\W', '_', b)} lab={b}}}")
        g.pin(xout, y, b); term.setdefault(b, []).append((xout, y))
    # terminals of every signal net
    for nm, d in insts.items():
        for pn, px, py, di, net in d['pins']:
            if net in supplies: continue
            term.setdefault(net, []).append(pinxy[(nm, pn)])
    nets = sorted(term, key=lambda n: (max(p[0] for p in term[n]) - min(p[0] for p in term[n])) + (max(p[1] for p in term[n]) - min(p[1] for p in term[n])))
    failed = []; nc = []
    for net in nets:
        pts = [g.n(*p) for p in term[net]]
        if len(pts) == 1:
            if net not in portnets: nc.append((net, term[net][0]))
            continue
        tree = {pts[0]}; okk = True; paths = []
        rest = sorted(pts[1:], key=lambda q: abs(q[0] - pts[0][0]) + abs(q[1] - pts[0][1]))
        for q in rest:
            if q in tree: continue
            p = g.route(q, tree, net) or g.route(q, tree, net, maxexp=3000000)
            if p is None: okk = False; break
            g.mark(p, net); paths.append(p); tree |= set(p)
        if not okk:
            failed.append(net)
            for x_, y_ in term[net]: sh.label(x_, y_, net)
        for p in paths:
            for s_ in segments(p): sh.wire(*s_, net)
    for net, (x_, y_) in nc:
        sh.raw(f"C {{devices/noconn.sym}} {x_} {y_} 0 0 {{name=nc_{re.sub(r'\W', '_', net)}}}")
    sh.write(out_sch)
    report(f'{cell}: {len(insts)} instances, {len(nets)} signal nets, {ncol} columns, failed (labels): {len(failed)} {failed[:20]}')
    return failed
