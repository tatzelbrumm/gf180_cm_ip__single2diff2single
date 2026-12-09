#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Generate the xschem sheets and symbols of the input pad from the source netlists.

    python3 -I scripts/gen_xschem.py            (from the macro folder or anywhere)

Reads   netlist/source/{s2d_units,s2d_mpdda,s2d_pd,s2d_pad_in,gf180mcu_IOPadSingle2Diff}.spice
Writes  schematic/xschem_draft/<cell>.sch and <cell>.sym (label drafts; the drawn sheets: scripts/draw_xschem.py) for unit_r2, s2d_mpdda, s2d_mpdda_pd, s2d_bias_diodes,
        s2d_bias_tree, s2d_en, s2d_pad_in, gf180mcu_IOPadSingle2Diff.
Places the pad cell gf180_cm_io__asig_in of session g1-pad-devices from macros/gf180_cm_io/schematic/xschem (on the xschemrc path).

Style: DRAFT. Devices are placed in rows (PMOS on top, NMOS below, mirror pairs flipped), every terminal ends in a
short stub with a net label (a MOS bulk on its own source is wired to the source instead) (connectivity-exact, checked by scripts/check_xschem.py), not in drawn wires.
PDK symbol pin orders were read from the gf180mcuD .sym files and confirmed by netlisting a one-device sheet:
pfet_06v0 / nfet_06v0 / *_dss  D G S B;  ppolyf_u_1k_6p0  M P B;  cap_nmos_06v0  G B;  diode_*  p m.
Pure Python standard library.
"""
import os, re, math

HERE = os.path.dirname(os.path.abspath(__file__))
MACRO = os.path.normpath(os.path.join(HERE, '..'))
SRC = os.path.join(MACRO, 'netlist', 'source')
OUT = os.path.join(MACRO, 'schematic', 'xschem_draft')   # label drafts; the drawn sheets are in schematic/xschem (draw_xschem.py)
FILES = ['s2d_units.spice', 's2d_mpdda.spice', 's2d_pd.spice', 's2d_pad_in.spice', 'gf180mcu_IOPadSingle2Diff.spice',
         's2d_slot.spice', 's2d_sys.spice']
CELLS = ['unit_r2', 's2d_mpdda', 's2d_mpdda_pd', 's2d_bias_diodes', 's2d_bias_tree', 's2d_en', 's2d_pad_in',
         'gf180mcu_IOPadSingle2Diff', 's2d_slot', 's2d_sys']
# since the split (2026-12-03) gf180mcu_IOPadSingle2Diff is the pad part; the unsplit amplifier is
# netlist/source/unsplit/gf180mcu_IOPadSingle2Diff.spice with its sheet in schematic/xschem_unsplit/
VENDORED = {'gf180_cm_io__asig_in'}   # symbols taken from macros/gf180_cm_io (not generated here)
HDR = 'v {xschem version=3.4.5 file_version=1.2}\n'


def parse(files=FILES, src=SRC):
    """Return {cell: {'pins': [...], 'devs': [(name, model, nets, params(dict, ordered))]}}."""
    subs = {}
    for f in files:
        lines, cur = [], None
        for raw in open(os.path.join(src, f)):
            raw = raw.rstrip('\n')
            if raw.startswith('+') and lines:
                lines[-1] += ' ' + raw[1:]
            else:
                lines.append(raw)
        for l in lines:
            s = l.strip()
            if not s or s.startswith('*'):
                continue
            low = s.lower()
            if low.startswith('.subckt'):
                p = s.split()
                cur = p[1]
                subs[cur] = {'pins': [x for x in p[2:] if '=' not in x], 'devs': []}
            elif low.startswith('.ends'):
                cur = None
            elif cur is not None and s[0] in 'XxRrCcDd':
                subs[cur]['devs'].append(parse_dev(s))
    return subs


def parse_dev(s):
    # keep quoted expressions together: area='20u * 1u'
    toks = re.findall(r"\S+='[^']*'|\S+", s)
    name = toks[0]
    pos = [t for t in toks[1:] if '=' not in t]
    params = {}
    for t in toks[1:]:
        if '=' in t:
            k, v = t.split('=', 1)
            params[k] = v
    if name[0] in 'Rr' and len(pos) == 3 and re.match(r'^[\d.]+[a-zA-Z]*$', pos[2]):
        return (name, 'res', pos[:2], {'value': pos[2]})
    if name[0] in 'Dd':
        return (name, pos[2], pos[:2], params)
    return (name, pos[-1], pos[:-1], params)


# ---------------------------------------------------------------- PDK symbols (pins in @pinlist order, offsets)
FET_PINS = {'p': [('D', 20, 30), ('G', -20, 0), ('S', 20, -30), ('B', 20, 0)],
            'n': [('D', 20, -30), ('G', -20, 0), ('S', 20, 30), ('B', 20, 0)]}
FET_EXTRA = ('ad="\'int((nf+1)/2) * W/nf * 0.18u\'" pd="\'2*int((nf+1)/2) * (W/nf + 0.18u)\'" '
             'as="\'int((nf+2)/2) * W/nf * 0.18u\'" ps="\'2*int((nf+2)/2) * (W/nf + 0.18u)\'" '
             'nrd="\'0.18u / W\'" nrs="\'0.18u / W\'" sa=0 sb=0 sd=0')
DSS_SAB = {'nfet_06v0_dss': 'd_sab=3.78u s_sab=0.28u', 'pfet_06v0_dss': 'd_sab=2.78u s_sab=0.28u'}


def pdk_symbol(dev):
    """(symbol path, pins [(name, dx, dy)] in @pinlist order, property string without name)"""
    name, model, nets, p = dev
    P = {k.lower(): v for k, v in p.items()}
    if model in ('pfet_06v0', 'nfet_06v0', 'pfet_06v0_dss', 'nfet_06v0_dss'):
        props = f"L={P['l']} W={P['w']} nf={P.get('nf', '1')} m={P.get('m', '1')} {FET_EXTRA}"
        if model in DSS_SAB:
            props += ' ' + DSS_SAB[model]
        return f'symbols/{model}.sym', FET_PINS[model[0]], props + f' model={model} spiceprefix=X'
    if model.startswith('ppolyf_u'):
        return (f'symbols/{model}.sym', [('M', 0, 30), ('P', 0, -30), ('B', -20, 0)],
                f"W={P['r_width']} L={P['r_length']} model={model} spiceprefix=X m={P.get('m', '1')}")
    if model.startswith('cap_'):
        return (f'symbols/{model}.sym', [('G', 0, -30), ('B', 0, 30)],
                f"W={P['c_width']} L={P['c_length']} model={model} spiceprefix=X m={P.get('m', '1')}")
    if model.startswith('diode_'):
        a = P['area'].strip("'").replace(' ', '').split('*')
        return (f'symbols/{model}.sym', [('p', 0, -30), ('m', 0, 30)],
                f"model={model} r_w={a[0]} r_l={a[1]} m={P.get('m', '1')}")
    if model == 'res':
        return ('devices/res.sym', [('P', 0, -30), ('M', 0, 30)],
                f"value={p['value']} footprint=1206 device=resistor m=1 lvs_ignore=open")
    raise KeyError(model)


# ---------------------------------------------------------------- own subcircuit symbols
SYM_SIDES = {   # which pins go on the left; the rest on the right (order kept)
    'unit_r2': ['gp', 'gn', 'vdd', 'vss', 'vbp'],
    's2d_mpdda': ['vdd', 'vss', 'vin', 'vref', 'vcm', 'vfbp', 'vfbn', 'vbp', 'vbn', 'vbpc', 'vbnc'],
    's2d_mpdda_pd': ['vdd', 'vss', 'vin', 'vref', 'vcm', 'vfbp', 'vfbn', 'vbp', 'vbn', 'vbpc', 'vbnc', 'en_3v3',
                     'en_3v3_b'],
    's2d_bias_diodes': ['vdd', 'vss'],
    's2d_bias_tree': ['vdd', 'vss', 'iref', 'en_3v3', 'en_3v3_b'],
    's2d_en': ['vdd', 'vss', 'en_3v3'],
    's2d_pad_in': ['DVDD', 'DVSS', 'VDD', 'VSS', 'PAD'],
    'gf180mcu_IOPadSingle2Diff': ['DVDD', 'DVSS', 'VDD', 'VSS', 'pad'],
    's2d_slot': ['vdd', 'vss', 'iref', 'en_3v3', 'en_3v3_b'],
    's2d_sys': ['DVDD', 'DVSS', 'VDD', 'VSS', 'pad', 'vcm', 'vref', 'iref', 'en_3v3', 'en_3v3_b'],
}


def sym_geometry(cell, pins):
    left = [p for p in pins if p in SYM_SIDES.get(cell, pins[:(len(pins) + 1) // 2])]
    right = [p for p in pins if p not in left]
    n = max(len(left), len(right))
    h = 40 * n
    geo = {}
    for i, p in enumerate(left):
        geo[p] = (-120, -h // 2 + 20 + 40 * i)
    for i, p in enumerate(right):
        geo[p] = (120, -h // 2 + 20 + 40 * i)
    return geo, h


def write_sym(cell, pins):
    geo, h = sym_geometry(cell, pins)
    y0, y1 = -h // 2, h // 2
    o = [HDR, 'G {}\n', 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}\n',
         'V {}\n', 'S {}\n', 'E {}\n',
         f'L 4 -100 {y0} 100 {y0} {{}}\n', f'L 4 -100 {y1} 100 {y1} {{}}\n',
         f'L 4 -100 {y0} -100 {y1} {{}}\n', f'L 4 100 {y0} 100 {y1} {{}}\n']
    for p in pins:   # B 5 boxes in port order: that is the @pinlist order
        x, y = geo[p]
        xi = -100 if x < 0 else 100
        o.append(f'L 4 {x} {y} {xi} {y} {{}}\n')
        o.append(f'B 5 {x - 2.5} {y - 2.5} {x + 2.5} {y + 2.5} {{name={p} dir=inout}}\n')
        if x < 0:
            o.append(f'T {{{p}}} -95 {y - 6} 0 0 0.2 0.2 {{}}\n')
        else:
            o.append(f'T {{{p}}} 95 {y - 6} 0 1 0.2 0.2 {{}}\n')
    o.append(f'T {{@symname}} -95 {y0 - 30} 0 0 0.25 0.25 {{}}\n')
    o.append(f'T {{@name}} -95 {y1 + 6} 0 0 0.2 0.2 {{}}\n')
    open(os.path.join(OUT, cell + '.sym'), 'w').write(''.join(o))
    return geo, h


def read_sym_pins(path):
    s = open(path).read()
    pins = []
    for m in re.finditer(r'^B 5 ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) \{([^}]*)\}', s, re.M):
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4))
        a = dict(re.findall(r'(\w+)=(\S+)', m.group(5)))
        pins.append((a['name'], (x1 + x2) / 2, (y1 + y2) / 2))
    return pins


# ---------------------------------------------------------------- placement
# rows of instance names (without the leading X of PDK devices); '!' prefix = flip (mirror image)
ROWS = {
    'unit_r2': [['!Ta', 'Tb'], ['R3', 'R2', 'R1', 'R0'], ['Ma', '!Mb']],
    's2d_mpdda': [['LP', '!LN', 'D'], ['LPC', '!LNC', 'DC'], ['XA1', 'XA2', 'XF1', 'XF2'], ['XM1', 'XM2'],
                  ['CX', '!CY', 'CXC', 'CYC'], ['SX', '!SY', 'SXC', '!SYC'], ['CLP', 'CLN', 'MDS1', 'MDS2']],
    's2d_mpdda_pd': [['Xs'], ['TPP', 'TNP'], ['TPN', 'TNN']],
    's2d_bias_diodes': [['BP', 'BPC'], ['BN', 'BNC']],
    's2d_bias_tree': [['PBN', 'PBNC'], ['NBP', 'NBPC', '!NI'], ['TGN', 'TDN'], ['Xd']],
    's2d_en': [['IP', 'KP1'], ['IN', 'KP2']],
    's2d_pad_in': [['Xpad'], ['RN', 'RP']],
    'gf180mcu_IOPadSingle2Diff': [['Xp'], ['XA1', 'XA2', 'XF1', 'XF2'], ['Rsub']],
    's2d_slot': [['LP', '!LN', 'D'], ['LPC', '!LNC', 'DC'], ['XM1', 'XM2'], ['CX', '!CY', 'CXC', 'CYC'],
                 ['SX', '!SY', 'SXC', '!SYC'], ['CLP', 'CLN', 'MDS1', 'MDS2'], ['TPP', 'TNP', 'TPN', 'TNN'], ['Xe', 'Xt']],
    's2d_sys': [['Xpad', 'Xslot']],
}


def xform(dx, dy, rot, flip):
    if flip:
        dx = -dx
    for _ in range(rot % 4):
        dx, dy = -dy, dx
    return dx, dy


class Sheet:
    def __init__(self):
        self.lines, self.nlab = [], 0

    def wire(self, x1, y1, x2, y2, net):
        self.lines.append(f'N {x1} {y1} {x2} {y2} {{lab={net}}}\n')

    def label(self, x, y, net, textright):
        self.nlab += 1
        self.lines.append(f'C {{devices/lab_pin.sym}} {x} {y} 0 {1 if textright else 0} {{name=l{self.nlab} lab={net}}}\n')

    def stub(self, px, py, dx, dy, net, length=20):
        """stub from pin (px, py) outward in the direction of the pin offset (dx, dy), label at its end"""
        if abs(dx) >= abs(dy):
            sx = 1 if dx > 0 else -1
            ex, ey = px + sx * length, py
            self.wire(px, py, ex, ey, net)
            self.label(ex, ey, net, textright=(sx > 0))
        else:
            sy = 1 if dy > 0 else -1
            ex, ey = px, py + sy * length
            self.wire(px, py, ex, ey, net)
            self.label(ex, ey, net, textright=True)


def gen_cell(cell, subs, symgeo):
    c = subs[cell]
    devs = {d[0]: d for d in c['devs']}
    sh = Sheet()
    # ports, in .subckt order, one column at the left
    for i, p in enumerate(c['pins']):
        sh.lines.append(f'C {{devices/iopin.sym}} -200 {-40 * len(c["pins"]) + 40 * i} 0 1 {{name=p{i + 1} lab={p}}}\n')
    placed = set()
    y = 0
    rows = [list(r) for r in ROWS[cell]]
    # any device not named in ROWS gets its own row at the end
    named = {r.lstrip('!') for row in rows for r in row}
    extra = [d[0] for d in c['devs'] if strip_x(d) not in named]
    if extra:
        rows.append([strip_x(devs[e]) for e in extra])
    for row in rows:
        items = []
        for tok in row:
            flip = tok.startswith('!')
            nm = tok.lstrip('!')
            dev = devs.get(nm) or devs.get('X' + nm)
            if dev is None:
                raise KeyError(f'{cell}: {nm} not in the netlist')
            items.append((dev, flip))
        # row height and pitch
        hmax, wmax = 60, 340
        for dev, _ in items:
            if dev[1] in subs or dev[1] in symgeo:
                hmax = max(hmax, symgeo[dev[1]][1])
                wmax = max(wmax, 560)
        y += hmax // 2 + 80
        for i, (dev, flip) in enumerate(items):
            x = 200 + i * wmax
            place(sh, dev, x, y, flip, subs, symgeo)
            placed.add(dev[0])
        y += hmax // 2 + 80
    missing = {d[0] for d in c['devs']} - placed
    assert not missing, missing
    o = [HDR, 'G {}\n', 'K {}\n', 'V {}\n', 'S {}\n', 'E {}\n']
    o.append(f'T {{{cell}: generated by scripts/gen_xschem.py from netlist/source (DRAFT: nets by label).\n'
             f'Do not edit by hand without updating the generator or the source netlist.}} -200 '
             f'{-40 * len(c["pins"]) - 100} 0 0 0.3 0.3 {{}}\n')
    open(os.path.join(OUT, cell + '.sch'), 'w').write(''.join(o + sh.lines))


def strip_x(dev):
    name, model = dev[0], dev[1]
    if model in SUBS_ALL or model in VENDORED:
        return name
    return name[1:] if name[0] in 'Xx' else name


def place(sh, dev, x, y, flip, subs, symgeo):
    name, model, nets, p = dev
    if model in subs or model in symgeo:
        geo = symgeo[model][0]
        order = symgeo[model][2]
        sh.lines.append(f'C {{{model}.sym}} {x} {y} 0 {1 if flip else 0} {{name={name}}}\n')
        for pin, net in zip(order, nets):
            dx, dy = xform(*geo[pin], 0, flip)
            if abs(dx) >= 100:      # side pins of a box symbol: always horizontal stubs
                sh.stub(x + dx, y + dy, dx, 0, net)
            else:
                sh.stub(x + dx, y + dy, dx, dy, net)
        return
    sym, pins, props = pdk_symbol(dev)
    inst = name if model == 'res' or model.startswith('diode_') else strip_x(dev)
    rot = 0
    sh.lines.append(f'C {{{sym}}} {x} {y} {rot} {1 if flip else 0} {{name={inst} {props}}}\n')
    assert len(pins) == len(nets), (name, pins, nets)
    pinnet = {pn: net for (pn, _, _), net in zip(pins, nets)}
    for (pin, dx0, dy0), net in zip(pins, nets):
        dx, dy = xform(dx0, dy0, rot, flip)
        if pin == 'B' and 'S' in pinnet and 'fet' in model:
            sdx, sdy = xform(*[(a, b) for (n, a, b) in pins if n == 'S'][0], rot, flip)
            if pinnet['S'] == net:   # bulk on its source: a wire along the source lead
                sh.wire(x + dx, y + dy, x + sdx, y + sdy, net)
            else:                    # bulk elsewhere: a long stub, its label clear of the device text
                sh.stub(x + dx, y + dy, dx, dy, net, length=80)
            continue
        sh.stub(x + dx, y + dy, dx, dy, net)


SUBS_ALL = set()


def main():
    subs = parse()
    SUBS_ALL.update(subs)
    symgeo = {}
    for v in VENDORED:
        pins = read_sym_pins(os.path.join(OUT, '..', '..', '..', 'gf180_cm_io', 'schematic', 'xschem', v + '.sym'))
        ys = [p[2] for p in pins]
        symgeo[v] = ({p[0]: (p[1], p[2]) for p in pins}, int(max(ys) - min(ys)) + 40, [p[0] for p in pins])
    for cell in CELLS:
        geo, h = write_sym(cell, subs[cell]['pins'])
        symgeo[cell] = (geo, h, subs[cell]['pins'])
    for cell in CELLS:
        gen_cell(cell, subs, symgeo)
        print('wrote', os.path.join(OUT, cell + '.sch'), 'and .sym')


if __name__ == '__main__':
    main()
