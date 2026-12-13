"""Adds one visible net label (lab_wire) per net onto its wires: on the longest segment of the net, at a 10-unit grid
point that no other net's wire or pin touches (a label there would join the nets). Net names come from the wires'
lab= hints written by the generators. Usage: label_wires.py sheet.sch [skip_net ...]"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from logic_sheet import split_elems, parse_C, prop, sym_pins
def on(p, s):
    x, y = p; x1, y1, x2, y2 = s
    return (x1 == x2 == x and min(y1, y2) <= y <= max(y1, y2)) or (y1 == y2 == y and min(x1, x2) <= x <= max(x1, x2))
def main(path, skip=()):
    els = split_elems(open(path).read())
    segs = []; pins = []
    for e in els:
        if e.startswith('N '):
            f = e.split(); m = re.search(r'lab=([^}\s]*)', e)
            segs.append((tuple(int(float(v)) for v in f[1:5]), m.group(1) if m else ''))
        elif e.startswith('C '):
            sym, x, y, r, fl, p = parse_C(e)
            if 'lab_wire' in sym: return print(path, 'already labelled')
            try:
                for pn, px, py, di in sym_pins(sym):
                    if fl: px = -px
                    if r == 1: px, py = -py, px
                    elif r == 2: px, py = -px, -py
                    elif r == 3: px, py = py, -px
                    pins.append((int(x + px), int(y + py)))
            except Exception: pass
    bynet = {}
    for s, n in segs: bynet.setdefault(n, []).append(s)
    new = []; k = 0; miss = []
    for net, ss in bynet.items():
        if not net or net in skip: continue
        others = [s for s, n in segs if n != net]
        done = False
        for s in sorted(ss, key=lambda s: -(abs(s[2] - s[0]) + abs(s[3] - s[1]))):
            x1, y1, x2, y2 = s; L = abs(x2 - x1) + abs(y2 - y1)
            if L < 20: continue
            pts = []
            for t in range(10, L, 10):
                if x1 == x2: pts.append((x1, min(y1, y2) + t))
                else: pts.append((min(x1, x2) + t, y1))
            pts.sort(key=lambda p: abs((p[0] - (x1 + x2) / 2)) + abs(p[1] - (y1 + y2) / 2) if True else 0)
            # prefer a point near the start of horizontal runs (readable next to the driver), else the middle
            for p in pts:
                if any(on(p, o) for o in others) or p in pins: continue
                if any((p == (o[0], o[1]) or p == (o[2], o[3])) for o in ss): continue
                k += 1
                new.append(f'C {{devices/lab_wire.sym}} {p[0]} {p[1]} 0 0 {{name=lw_{k} sig_type=std_logic lab={net}}}')
                done = True; break
            if done: break
        if not done: miss.append(net)
    open(path, 'a').write('\n'.join(new) + '\n')
    print(path, 'labels', len(new), 'nets without a free point', miss)
if __name__ == '__main__': main(sys.argv[1], set(sys.argv[2:]))
