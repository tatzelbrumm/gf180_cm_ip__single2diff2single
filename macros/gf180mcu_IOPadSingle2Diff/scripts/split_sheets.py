#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Slot-part sheet of the split input pad, derived from the drawn s2d_mpdda sheet (one-off; the result is then the
drawn sheet, edited by hand, not regenerated).

    python3 -I scripts/split_sheets.py

Reads schematic/xschem/s2d_mpdda.sch, writes schematic/xschem/s2d_slot.sch (its symbol: draw_xschem.s2d_slot_sym).
Removes the four signal units XA1 XA2 XF1 XF2 (they are in the pad part) and every wire left dangling by that (a wire
end must touch a pin, another wire or a port; a label alone does not hold it), the ports vin vref vfbp vfbn vbn vbpc
vbnc, and renames voutp / vfbp -> outp, voutn / vfbn -> outn. Adds in the freed area: the bias tree Xt, the enable
Xe, the four power-down switches of s2d_mpdda_pd, and the ports iref en_3v3 en_3v3_b x y.
Check with scripts/check_xschem.py s2d_slot and scripts/check_split.py --sheet.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_xschem as G
import draw_xschem as D
from port_ihp_sheet import elements

UNITS = ['XA1', 'XA2', 'XF1', 'XF2']
DROP_PORTS = {'vin', 'vref', 'vfbp', 'vfbn', 'vbn', 'vbpc', 'vbnc'}
RENAME = {'voutp': 'outp', 'vfbp': 'outp', 'voutn': 'outn', 'vfbn': 'outn'}


def pt(x, y):
    return (round(float(x), 3), round(float(y), 3))


def main():
    subs = G.parse()
    src = open(os.path.join(D.OUT, 's2d_mpdda.sch')).read()
    els = elements(src)
    unit_pins = G.read_sym_pins(os.path.join(D.OUT, 'unit_r2.sym'))
    keep, pins = [], set()
    for e in els:
        m = re.match(r'C \{([^}]*)\} (\S+) (\S+) (\d) (\d) \{(.*)\}\s*$', e, re.S)
        if m:
            sym, x, y, rot, flip, props = m.groups()
            name = re.search(r'name=(\S+)', props).group(1)
            lab = re.search(r'lab=([^\s}]+)', props)
            lab = lab.group(1) if lab else None
            if sym == 'unit_r2.sym' and name in UNITS:
                continue
            if sym in ('devices/ipin.sym', 'devices/opin.sym', 'devices/iopin.sym') and lab in DROP_PORTS:
                continue
            if lab in ('vin', 'vref'):
                continue
            if sym.startswith('devices/') and not sym.startswith('devices/lab_'):
                pins.add(pt(x, y))            # a port holds the wire at its own point
            elif not sym.startswith('devices/'):
                # remaining instance: its pins hold wires
                pl = []
                for d in (D.OUT, D.PDKSYM, '/usr/local/share/xschem/xschem_library',
                          '/usr/local/share/xschem/xschem_library/devices'):
                    if os.path.exists(os.path.join(d, sym)):
                        pl = G.read_sym_pins(os.path.join(d, sym))
                        break
                for _, dx, dy in pl:
                    ox, oy = G.xform(dx, dy, int(rot), int(flip))
                    pins.add(pt(float(x) + ox, float(y) + oy))
        keep.append(e)
    # buses that stay: bias buses start where the bias tree's risers land, x / y run on to their new left ports,
    # the M1 / M2 feedback buses (vfbp / vfbn) are held at their right ends and joined to outp / outn below
    MOVE = {'N 60 -340 1960 -340 ': 'N 700 -340 1960 -340 ', 'N 60 -600 1960 -600 ': 'N 680 -600 1960 -600 ',
            'N 60 -920 2260 -920 ': 'N 660 -920 2260 -920 '}
    keep = [next((e.replace(a, b) for a, b in MOVE.items() if e.startswith(a)), e) for e in keep]
    # x, y and vcm buses as one wire each (a bus piece ending where a new riser crosses would join them)
    MERGE = {-460: ('x', 60, 2360), -440: ('y', 60, 2540), -760: ('vcm', 60, 1380)}
    def piece(e):
        w = re.match(r'N (\S+) (\S+) (\S+) (\S+) ', e)
        return w and w.group(2) == w.group(4) and int(float(w.group(2))) in MERGE and \
            max(float(w.group(1)), float(w.group(3))) <= MERGE[int(float(w.group(2)))][2]
    keep = [e for e in keep if not piece(e)]
    keep += [f'N {x1} {y} {x2} {y} {{lab={n}}}\n' for y, (n, x1, x2) in MERGE.items()]
    keep = [e for e in keep if not re.match(r'C \{devices/lab_pin\.sym\} (200 -460|240 -440) ', e)]
    pins |= {pt(700, -340), pt(680, -600), pt(660, -920), pt(60, -460), pt(60, -440), pt(1960, -820), pt(1960, -800)}
    # trim dangling wires (iteratively): an end must touch a pin, a port, another wire's end or interior
    while True:
        wires = []
        for i, e in enumerate(keep):
            w = re.match(r'N (\S+) (\S+) (\S+) (\S+) ', e)
            if w:
                wires.append((i, pt(w.group(1), w.group(2)), pt(w.group(3), w.group(4))))
        ends = {}
        for _, a, b in wires:
            ends[a] = ends.get(a, 0) + 1; ends[b] = ends.get(b, 0) + 1

        def on_interior(p, me):
            for j, a, b in wires:
                if j == me:
                    continue
                if a[0] == b[0] == p[0] and min(a[1], b[1]) < p[1] < max(a[1], b[1]):
                    return True
                if a[1] == b[1] == p[1] and min(a[0], b[0]) < p[0] < max(a[0], b[0]):
                    return True
            return False
        drop = set()
        for i, a, b in wires:
            for p in (a, b):
                if p not in pins and ends[p] <= 1 and not on_interior(p, i):
                    drop.add(i)
        if not drop:
            break
        keep = [e for i, e in enumerate(keep) if i not in drop]
    # labels left without a wire or pin under them
    wpts = set()
    for e in keep:
        w = re.match(r'N (\S+) (\S+) (\S+) (\S+) ', e)
        if w:
            a, b = pt(w.group(1), w.group(2)), pt(w.group(3), w.group(4))
            if a[0] == b[0]:
                wpts |= {(a[0], y) for y in range(int(min(a[1], b[1])), int(max(a[1], b[1])) + 1, 10)}
            else:
                wpts |= {(x, a[1]) for x in range(int(min(a[0], b[0])), int(max(a[0], b[0])) + 1, 10)}
    out = []
    for e in keep:
        l = re.match(r'C \{devices/lab_(pin|wire)\.sym\} (\S+) (\S+) ', e)
        if l and pt(l.group(2), l.group(3)) not in wpts and pt(l.group(2), l.group(3)) not in pins:
            continue
        if e.startswith('T '):
            continue
        for a, b in RENAME.items():
            e = re.sub(r'lab=%s([}\s])' % a, r'lab=%s\1' % b, e)
        out.append(e)
    # output ports further right: room for the power-down switches
    out = [re.sub(r'^C \{devices/opin\.sym\} 2860 (-8[02]0) ', r'C {devices/opin.sym} 3800 \1 ', e) for e in out]
    s = D.Sheet('s2d_slot', subs)
    s.w('outp', (2860, -820), (3800, -820)); s.w('outn', (2860, -800), (3800, -800))
    # new ports on the left
    for n, kind, y in [('iref', 'ipin', -1040), ('en_3v3', 'ipin', -920), ('en_3v3_b', 'ipin', -700),
                       ('x', 'ipin', -460), ('y', 'ipin', -440)]:
        s.o.append(f'C {{devices/{kind}.sym}} 60 {y} 0 0 {{name=p_{n} lab={n}}}\n')
    s.w('outp', (1960, -820), (2360, -820)); s.w('outn', (1960, -800), (2540, -800))
    s.w('en_3v3_b', (60, -700), (120, -700))
    s.text('en_3v3_b: not connected (s2d_en makes en_b on the ring)', 130, -710, 0.2)
    # [B] bias tree: outputs to the bias buses (vbp rail, vbpc / vbnc / vbn buses of the folded cascode)
    s.dev('Xt', 500, -960)
    s.w('vdd', 'Xt.vdd', (500, -1200)); s.w('vss', 'Xt.vss', (500, -220))
    s.w('iref', (60, -1040), 'Xt.iref'); s.w('en_3v3', (60, -920), 'Xt.en_3v3')
    s.w('vbp', 'Xt.vbp', (640, -1020), (640, -1160))
    s.w('vbpc', 'Xt.vbpc', (660, -980), (660, -920))
    s.w('vbnc', 'Xt.vbnc', (680, -940), (680, -600))
    s.w('vbn', 'Xt.vbn', (700, -900), (700, -340))
    # [E] fail-safe enable: en_b to the bias tree and the pd switches
    s.dev('Xe', 300, -620)
    s.w('en_3v3', (160, -920), (160, -620), 'Xe.en_3v3')
    s.w('en_b', 'Xe.en_b', (420, -620), (420, -700), (340, -700), (340, -880), 'Xt.en_3v3_b')
    s.label(420, -660, 'en_b', right=True, wire=True)
    s.w('vdd', 'Xe.vdd', (300, -720)); s.label(300, -720, 'vdd', right=True)
    s.w('vss', 'Xe.vss', (300, -220))
    # [PD] power-down switches (s2d_mpdda_pd): disabled, outp / outn tied to vcm. NMOS mirrored (drain at the bottom)
    for nm, x, rot, flip, onet in [('XTPP', 3000, 0, 0, 'outp'), ('XTPN', 3200, 2, 1, 'outp'),
                                   ('XTNP', 3400, 0, 0, 'outn'), ('XTNN', 3600, 2, 1, 'outn')]:
        s.dev(nm, x, -900, rot, flip)
        s.w(onet, nm + '.D', (x + 20, -820 if onet == 'outp' else -800))
        s.w('vcm', nm + '.S', (x + 20, -960))
        gate = 'en_3v3' if nm.endswith('P') else 'en_b'
        gx, gy = s.P(nm + '.G'); s.w(gate, (gx, gy), (gx - 40, gy)); s.label(gx - 40, gy, gate)
        bx, by = s.P(nm + '.B'); s.w('vdd' if nm.endswith('P') else 'vss', (bx, by), (bx + 20, by), (bx + 20, by - 40))
        s.label(bx + 20, by - 40, 'vdd' if nm.endswith('P') else 'vss', right=True)
    s.w('vcm', (3020, -960), (3620, -960)); s.label(3620, -960, 'vcm', right=True)
    s.text('s2d_slot: SLOT PART of the split input pad (owner 2026-12-03: input pair in the 75 um pad)', 60, -1440, 0.5)
    s.text('the rest of s2d_mpdda (CMFB units M1 M2, folded cascode, loads, CMFB diode, CLP / CLN, sink dummies), the '
           'power-down switches of s2d_mpdda_pd, the enable Xe and the bias tree Xt; vdd / vss = DVDD / DVSS', 60, -1380, 0.3)
    s.text('from the pad part (gf180mcu_IOPadSingle2Diff): x, y (fold nodes); to it: vbp, vcm, outp, outn. '
           'Derived from the drawn s2d_mpdda by scripts/split_sheets.py; netlist ../../netlist/source/s2d_slot.spice',
           60, -1340, 0.3)
    s.text('SPDX-FileCopyrightText: 2026 Christoph Maier   SPDX-License-Identifier: Apache-2.0', 60, 0, 0.2)
    hdr = [D.HDR, 'G {}\n', 'K {}\n', 'V {}\n', 'S {}\n', 'E {}\n']
    body = [e for e in out if not e.startswith(('v {', 'G {', 'K {', 'V {', 'S {', 'E {', 'F {'))]
    # ports first, in .subckt order (stand-alone netlist header)
    order = subs['s2d_slot']['pins']
    allp = body + s.o
    isport = lambda e: re.match(r'C \{devices/(i|o|io)pin\.sym\}', e)
    ports = {re.search(r'lab=([^\s}]+)', e).group(1): e for e in allp if isport(e)}
    assert sorted(ports) == sorted(order), (sorted(ports), sorted(order))
    rest = [e for e in allp if not isport(e)]
    open(os.path.join(D.OUT, 's2d_slot.sch'), 'w').write(''.join(hdr + [ports[p] for p in order] + rest))
    print('wrote', os.path.join(D.OUT, 's2d_slot.sch'))


if __name__ == '__main__':
    main()
