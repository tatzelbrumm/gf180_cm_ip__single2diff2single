#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Draw xschem sheets and symbols of gf180mcu_IOPadDiff2Single from the source netlists (netlist/source/).

DRAFT style (skill xschem-analog-schematic): devices on a grid, every terminal on a short stub with a net label;
connectivity-exact, checked by check_sheets.py (xschem netlist back, device by device). Subcircuit parameters are
replaced by their defaults: the sheets carry plain values. Pin offsets, pin order and property names are read from
the PDK's .sym files."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
SRC = os.path.join(MAC, 'netlist', 'source')
SCH = os.path.join(MAC, 'schematic', 'xschem')          # the drawn sheets (scripts/draw_sheets.py) and the symbols
# this generator's label-only drafts (connectivity-exact, one label per terminal) go to their own folder, so that they
# never overwrite the drawn sheets; check them with SHEETS=../schematic/xschem_draft python3 check_sheets.py
DRAFT = os.environ.get('DRAFT_DIR', os.path.join(MAC, 'schematic', 'xschem_draft'))
PDKSYM = '/foss/pdks/gf180mcuD/libs.tech/xschem/symbols'

CELLS = [  # file, subckt, {port: dir}
    ('units.spice', 'd2s_unit_r2', dict(x='out', y='out')),
    ('bias_tree_pd.spice', 'bias_tree_pd', dict(vbp='out', vbn='out', vbpc='out', vbnc='out', vabp='out', vabn='out', vcn2='out')),
    ('d2s_mpdda_pd.spice', 'd2s_mpdda_pd', dict(a='out', b='out', dabp='inout', dabn='inout')),
    ('gf180mcu_IOPadDiff2Single.spice', 'd2s_sp2k', dict(core='out', pad='inout')),
    ('gf180mcu_IOPadDiff2Single.spice', 'en_delay', dict(en_hvd='out', en_bd='out')),
    # split (cut G7, 2026-12-03): the main file's top cell is the pad part; the drawn sheets of these cells are made by
    # draw_sheets.py, not here (do not run this generator over them)
    ('gf180mcu_IOPadDiff2Single.spice', 'gf180mcu_IOPadDiff2Single', dict(pad='inout')),
    ('d2s_slot.spice', 'd2s_amp_slot', dict(a='out', b='out', dabp='inout', dabn='inout')),
    ('d2s_slot.spice', 'd2s_slot', dict(en_hvd='out', en_bd='out', a='out', b='out', dabp='inout', dabn='inout')),
    ('d2s_sys.spice', 'd2s_sys', dict(pad='inout')),
]
SUPPLIES = {'vdd', 'vss', 'vddo', 'vsso', 'dvdd', 'dvss', 'DVDD', 'DVSS', 'VDD', 'VSS'}


def num(s):
    s = s.strip()
    mul = {'u': 1e-6, 'n': 1e-9, 'p': 1e-12, 'k': 1e3, 'm': 1e-3, 'f': 1e-15}
    if s and s[-1] in mul:
        return float(s[:-1]) * mul[s[-1]]
    return float(s)


def fmt_si(x):
    for suf, m in (('u', 1e-6),):
        v = x / m
        if abs(v - round(v, 4)) < 1e-9:
            return ('%g' % round(v, 4)) + suf
    return '%g' % x


def parse(fn, sub):
    t = open(os.path.join(SRC, fn)).read()
    t = re.sub(r'\n\+', ' ', t)
    m = re.search(r'^\.subckt %s (.*?)$(.*?)^\.ends' % sub, t, re.M | re.S)
    head = m.group(1).split()
    ports = [h for h in head if '=' not in h]
    params = dict(re.findall(r'(\w+)=(\S+)', m.group(1)))
    devs = []
    for line in m.group(2).splitlines():
        line = line.strip()
        if not line or line[0] in '*.':
            continue
        kv = dict(re.findall(r'(\w+)=(\{[^}]*\}|\'[^\']*\'|\S+)', line))
        toks = re.sub(r'(\w+)=(\{[^}]*\}|\'[^\']*\'|\S+)', '', line).split()
        if line[0] == 'B':
            devs.append(dict(name=toks[0], model='bsource', nets=toks[1:3], expr=line.split('=', 1)[1].strip()))
            continue
        name, nets, model = toks[0], toks[1:-1], toks[-1]
        val = {}
        for k, v in kv.items():
            v = v.strip('{}')
            for pk, pv in params.items():
                v = re.sub(r'\b%s\b' % pk, repr(num(pv)), v)
            try:
                val[k] = eval(v, {}, {}) if not re.fullmatch(r'[-\d.e]+[unpkmf]?', v) else num(v)
            except Exception:
                val[k] = num(v)
        devs.append(dict(name=name, model=model, nets=nets, val=val))
    return ports, devs


def sym_pins(path):
    s = open(path).read()
    pins = []
    for m in re.finditer(r'^B 5 ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) \{([^}]*)\}', s, re.M):
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4))
        a = dict(re.findall(r'(\w+)=(\S+)', m.group(5)))
        pins.append((a['name'], (x1 + x2) / 2, (y1 + y2) / 2))
    return pins


def write_sym(sub, ports, dirs):
    """Box symbol: inputs on the left, outputs on the right, supplies top / bottom. Pin order = .subckt order."""
    lefts = [p for p in ports if dirs.get(p, 'in') == 'in' and p not in SUPPLIES]
    rights = [p for p in ports if dirs.get(p, 'in') in ('out', 'inout') and p not in SUPPLIES]
    tops = [p for p in ports if p in SUPPLIES and ('dd' in p.lower())]
    bots = [p for p in ports if p in SUPPLIES and ('ss' in p.lower())]
    nside = max(len(lefts), len(rights), 1)
    h = 20 * nside + 40
    w = max(160, 80 * max(len(tops), len(bots), 1) + 40)
    pos = {}
    for i, p in enumerate(lefts):
        pos[p] = (-w // 2 - 20, -h // 2 + 30 + 20 * i, 'L')
    for i, p in enumerate(rights):
        pos[p] = (w // 2 + 20, -h // 2 + 30 + 20 * i, 'R')
    for i, p in enumerate(tops):
        pos[p] = (-w // 2 + 40 + 80 * i, -h // 2 - 20, 'T')
    for i, p in enumerate(bots):
        pos[p] = (-w // 2 + 40 + 80 * i, h // 2 + 20, 'B')
    o = ['v {xschem version=3.4.5 file_version=1.2}', 'G {}',
         'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}', 'V {}', 'S {}', 'E {}']
    o.append('P 4 5 %d %d %d %d %d %d %d %d %d %d {}' % (-w // 2, -h // 2, w // 2, -h // 2, w // 2, h // 2, -w // 2, h // 2, -w // 2, -h // 2))
    for p in ports:
        x, y, side = pos[p]
        d = dirs.get(p, 'in') if p not in SUPPLIES else 'inout'
        if side == 'L':
            o.append('L 4 %d %d %d %d {}' % (x, y, x + 20, y))
            o.append('T {%s} %d %d 0 0 0.2 0.2 {}' % (p, x + 25, y - 6))
        elif side == 'R':
            o.append('L 4 %d %d %d %d {}' % (x - 20, y, x, y))
            o.append('T {%s} %d %d 0 1 0.2 0.2 {}' % (p, x - 25, y - 6))
        elif side == 'T':
            o.append('L 4 %d %d %d %d {}' % (x, y, x, y + 20))
            o.append('T {%s} %d %d 0 0 0.2 0.2 {}' % (p, x - 8, y + 22))
        else:
            o.append('L 4 %d %d %d %d {}' % (x, y - 20, x, y))
            o.append('T {%s} %d %d 0 0 0.2 0.2 {}' % (p, x - 8, y - 36))
        o.append('B 5 %g %g %g %g {name=%s dir=%s}' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, p, d))
    o.append('T {@symname} %d %d 0 1 0.25 0.25 {}' % (w // 2 - 5, h // 2 - 22))
    o.append('T {@name} %d %d 0 0 0.25 0.25 {}' % (-w // 2 + 5, h // 2 - 22))
    open(os.path.join(DRAFT, sub + '.sym'), 'w').write('\n'.join(o) + '\n')
    return {p: pos[p][:2] for p in ports}


class Sheet:
    def __init__(self):
        self.o = ['v {xschem version=3.4.5 file_version=1.2}', 'G {}', 'K {}', 'V {}', 'S {}', 'E {}']

    def wire(self, x1, y1, x2, y2, net):
        self.o.append('N %d %d %d %d {lab=%s}' % (x1, y1, x2, y2, net))

    def label(self, x, y, net, right):
        self.o.append('C {devices/lab_pin.sym} %d %d 0 %d {name=l%d sig_type=std_logic lab=%s}' % (
            x, y, 1 if right else 0, len(self.o), net))

    def stub(self, px, py, dx, dy, net):
        """Wire from a pin outwards by (dx, dy), label at the end; text away from the pin."""
        self.wire(px, py, px + dx, py + dy, net)
        self.label(px + dx, py + dy, net, dx > 0 or (dx == 0))

    def text(self, s, x, y, size=0.4):
        self.o.append('T {%s} %d %d 0 0 %g %g {}' % (s, x, y, size, size))

    def save(self, path):
        open(path, 'w').write('\n'.join(self.o) + '\n')


MOS = {'nfet_06v0', 'pfet_06v0', 'nfet_06v0_dss', 'pfet_06v0_dss'}
RES = {'ppolyf_u_1k_6p0', 'ppolyf_u'}


def place_device(sh, d, x, y, subpins):
    m, nets, v = d['model'], d['nets'], d.get('val', {})
    name = d['name'][1:] if d['name'][0] in 'XD' and d['model'] not in subpins else d['name']
    if m in MOS:
        sym = 'symbols/%s.sym' % m
        pins = sym_pins(os.path.join(PDKSYM, m + '.sym'))  # D G S B
        props = 'name=%s L=%s W=%s nf=%d m=1 model=%s spiceprefix=X' % (
            d['name'][1:] if d['name'].startswith('X') else d['name'], fmt_si(v['l']), fmt_si(v['w']), int(v.get('nf', 1)), m)
        if 'dss' in m:
            props += ' d_sab=%s s_sab=%s' % (fmt_si(v['d_sab']), fmt_si(v['s_sab']))
        props += (" ad=\"'int((nf+1)/2) * W/nf * 0.18u'\" pd=\"'2*int((nf+1)/2) * (W/nf + 0.18u)'\""
                  " as=\"'int((nf+2)/2) * W/nf * 0.18u'\" ps=\"'2*int((nf+2)/2) * (W/nf + 0.18u)'\""
                  " nrd=\"'0.18u / W'\" nrs=\"'0.18u / W'\" sa=0 sb=0 sd=0")
        sh.o.append('C {%s} %d %d 0 0 {%s}' % (sym, x, y, props))
        net = dict(zip(['D', 'G', 'S', 'B'], nets))
        for pn, px, py in pins:
            if pn == 'G':
                sh.stub(x + px, y + py, -40, 0, net[pn])
            else:
                sh.stub(x + px, y + py, 40, 0, net[pn])
    elif m in RES:
        pins = sym_pins(os.path.join(PDKSYM, m + '.sym'))  # M P B
        net = dict(zip(['M', 'P', 'B'], nets))  # spice terminal order follows @pinlist (M P B)
        props = 'name=%s W=%s L=%s model=%s spiceprefix=X m=1' % (d['name'][1:], fmt_si(v['r_width']), fmt_si(v['r_length']), m)
        sh.o.append('C {symbols/%s.sym} %d %d 0 0 {%s}' % (m, x, y, props))
        for pn, px, py in pins:
            sh.stub(x + px, y + py, -40 if pn == 'B' else 40, 0, net[pn])
    elif m.startswith('cap_'):
        pins = sym_pins(os.path.join(PDKSYM, m + '.sym'))  # G B
        net = dict(zip(['G', 'B'], nets))
        props = 'name=%s W=%s L=%s model=%s spiceprefix=X m=1' % (d['name'][1:], fmt_si(v['c_width']), fmt_si(v['c_length']), m)
        sh.o.append('C {symbols/%s.sym} %d %d 0 0 {%s}' % (m, x, y, props))
        for pn, px, py in pins:
            sh.stub(x + px, y + py, 40, 0, net[pn])
    elif m.startswith('diode_'):
        pins = sym_pins(os.path.join(PDKSYM, m + '.sym'))  # p m
        net = dict(zip(['p', 'm'], nets))
        area, pj, mm = v['area'], v['pj'], int(v.get('m', 1))
        # area = rw * rl, pj = 2 (rw + rl): solve for rw <= rl
        sp = pj / 2
        disc = max(sp * sp - 4 * area, 0) ** 0.5
        rw, rl = (sp - disc) / 2, (sp + disc) / 2
        props = 'name=%s model=%s r_w=%s r_l=%s m=%d' % (d['name'], m, fmt_si(round(rw, 9)), fmt_si(round(rl, 9)), mm)
        sh.o.append('C {symbols/%s.sym} %d %d 0 0 {%s}' % (m, x, y, props))
        for pn, px, py in pins:
            sh.stub(x + px, y + py, 40, 0, net[pn])
    elif m == 'bsource':
        net = dict(zip(['p', 'm'], nets))
        func = d['expr']
        props = 'name=%s VAR=V FUNC="%s"' % (d['name'], func.replace('"', '\\"'))
        sh.o.append('C {devices/bsource.sym} %d %d 0 0 {%s}' % (x, y, props))
        for pn, px, py in ((('p', 0, -30), ('m', 0, 30))):
            sh.stub(x + px, y + py, 40, 0, net[pn])
    elif m in subpins:
        pp = subpins[m]
        ports = list(pp.keys())
        net = dict(zip(ports, nets))
        sh.o.append('C {%s.sym} %d %d 0 0 {name=%s}' % (m, x, y, d['name']))
        hh = max(abs(py) for (px, py) in pp.values())
        for p, (px, py) in pp.items():
            if p in SUPPLIES and py <= -hh + 0.1:
                sh.stub(x + px, y + py, 0, -30, net[p])
            elif p in SUPPLIES and py >= hh - 0.1:
                sh.stub(x + px, y + py, 0, 30, net[p])
            elif px < 0:
                sh.stub(x + px, y + py, -30, 0, net[p])
            else:
                sh.stub(x + px, y + py, 30, 0, net[p])
    else:
        raise SystemExit('no symbol for ' + m)


PADNET = os.path.join(MAC, '..', 'gf180_cm_io', 'netlist', 'schematic', 'gf180_cm_io__asig_out.spice')


def pad_symbol():
    """Symbol of the pad device cell (session g1-pad-devices): type primitive, its subckt comes from the pad's SPICE
    netlist (testbenches include it). Supplies top / bottom, gate stubs on the left, PAD / ana on the right."""
    t = re.sub(r'\n\+', ' ', open(PADNET).read())
    ports = re.search(r'^\.subckt gf180_cm_io__asig_out (.*)$', t, re.M).group(1).split()
    dirs = {'PAD': 'inout', 'ana': 'out', 'nrep': 'out', 'prep': 'out'}
    pos = write_sym('gf180_cm_io__asig_out', ports, dirs)
    f = os.path.join(DRAFT, 'gf180_cm_io__asig_out.sym')
    s = open(f).read().replace('K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}',
        'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=Xpad"\n'
        'spice_sym_def="tcleval(.include [file normalize [file dirname [abs_sym_path gf180_cm_io__asig_out.sym]]'
        '/../../../gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice])"\n}')
    open(f, 'w').write(s)
    return pos


STDINV = os.path.join(MAC, '..', 'glue', 'std_inv_2', 'netlist', 'schematic', 'std_inv_2_magic.spice')


def stdinv_symbol():
    """Symbol of glue std_inv_2 (Avalon inverter, 3.3 V devices; the level shifter's input inverters, layout
    back-annotation l2-output-pad item 1): its subckt comes from the glue cell's netlist."""
    t = re.sub(r'\n\+', ' ', open(STDINV).read())
    ports = re.search(r'^\.subckt std_inv_2 (.*)$', t, re.M).group(1).split()
    pos = write_sym('std_inv_2', ports, {'A': 'in', 'Y': 'out'})
    f = os.path.join(DRAFT, 'std_inv_2.sym')
    s = open(f).read().replace('K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}',
        'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=XI1"\n'
        'spice_sym_def="tcleval(.include [file normalize [file dirname [abs_sym_path std_inv_2.sym]]'
        '/../../../glue/std_inv_2/netlist/schematic/std_inv_2_magic.spice])"\n}')
    open(f, 'w').write(s)
    return pos


def main():
    import shutil
    os.makedirs(DRAFT, exist_ok=True)
    shutil.copy(os.path.join(SCH, 'xschemrc'), os.path.join(DRAFT, 'xschemrc'))
    subpins = {'gf180_cm_io__asig_out': pad_symbol(), 'std_inv_2': stdinv_symbol()}
    for fn, sub, dirs in CELLS:
        ports, devs = parse(fn, sub)
        if sub != 'gf180mcu_IOPadDiff2Single' or True:
            subpins[sub] = write_sym(sub, ports, dirs)
        sh = Sheet()
        # ports in one column at the left
        for i, p in enumerate(ports):
            d = dirs.get(p, 'in')
            symp = {'in': 'ipin', 'out': 'opin', 'inout': 'iopin'}[d if p not in SUPPLIES else 'inout']
            sh.o.append('C {devices/%s.sym} %d %d 0 0 {name=p%d lab=%s}' % (symp, 0, -300 + 30 * i, i, p))
        ncol = 5
        hier = any(dd['model'] in subpins for dd in devs)
        def half(d):
            if d['model'] in subpins:
                return max(abs(py) for (px, py) in subpins[d['model']].values()) + 40
            return 60
        rows = [devs[i:i + ncol] for i in range(0, len(devs), ncol)]
        y = -300
        top = None
        for row in rows:
            hmax = max(half(d) for d in row)
            y += hmax
            if top is None:
                top = y - hmax
            for k, d in enumerate(row):
                x = 300 + k * (560 if hier else 300)
                place_device(sh, d, x, y, subpins)
            y += hmax + 80
        sh.text('%s (gf180mcuD, 6 V devices): drawn from netlist/source/%s by scripts/gen_sheets.py, DRAFT style '
                '(labels on every terminal); connectivity checked by scripts/check_sheets.py' % (sub, fn), 0, top - 120, 0.35)
        sh.save(os.path.join(DRAFT, sub + '.sch'))
        print('wrote', sub, len(devs), 'devices')


if __name__ == '__main__':
    main()
