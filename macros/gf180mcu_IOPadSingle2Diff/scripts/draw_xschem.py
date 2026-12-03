#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Drawn xschem sheets (wires, analog style) of the input pad, from the source netlists.

    python3 -I scripts/draw_xschem.py [cell ...]      (default: all cells in CELLS)

Writes schematic/xschem/<cell>.sch and <cell>.sym. Device sizes and model names come from netlist/source (parsed by
gen_xschem.parse); this file holds only placement and wiring. Layout follows the IHP sheets of
tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single (branch claude/c5-slot7-schematics, commit 2c1903e):
macros/sg13cmos5l_IOPadDiff2Single/schematic/xschem/unit_r2.sch and macros/sg13cmos5l_IOPadSingle2Diff/schematic/
xschem/*.sch (same block structure, gf180mcuD devices). Check with scripts/check_xschem.py (round trip, device by device).
The label-only drafts of scripts/gen_xschem.py go to schematic/xschem_draft/ (gen_xschem.py --out).
Pure Python standard library.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_xschem as G

OUT = os.path.join(G.MACRO, 'schematic', 'xschem')
HDR = 'v {xschem version=3.4.5 file_version=1.2}\n'
PDKSYM = os.path.join(os.environ.get('PDK_ROOT', '/foss/pdks'), os.environ.get('PDK', 'gf180mcuD'),
                      'libs.tech', 'xschem')
GENERIC = {'ipin': [('p', 0, 0)], 'opin': [('p', 0, 0)], 'iopin': [('p', 0, 0)]}


def sym_pins(path):
    """[(name, dx, dy)] in @pinlist order from the B 5 boxes of a .sym"""
    return [(n, x, y) for n, x, y in G.read_sym_pins(path)]


class Sheet:
    def __init__(self, cell, subs):
        self.cell, self.subs = cell, subs
        self.devs = {d[0]: d for d in subs[cell]['devs']}
        self.o, self.pins, self.nl, self.ports = [], {}, 0, {}

    # ---- instances
    def dev(self, name, x, y, rot=0, flip=0):
        """a device of the source subcircuit, by its source name (XTa, XR3, Xs, Rsub ...)"""
        d = self.devs[name]
        model = d[1]
        if model in self.subs or model in G.VENDORED:
            path = self.sym_path(model)
            pins = sym_pins(path)
            self.o.append(f'C {{{model}.sym}} {x} {y} {rot} {flip} {{name={name}}}\n')
        else:
            sym, pins, props = G.pdk_symbol(d)
            inst = name if model == 'res' or model.startswith('diode_') else G.strip_x(d)
            self.o.append(f'C {{{sym}}} {x} {y} {rot} {flip} {{name={inst} {props}}}\n')
        for pn, dx, dy in pins:
            self.pins[(name, pn)] = (x + G.xform(dx, dy, rot, flip)[0], y + G.xform(dx, dy, rot, flip)[1])
        self.pins[(name, '_nets')] = d[2]

    def sym_path(self, model):
        for d in (OUT, os.path.join(G.MACRO, '..', 'gf180_cm_io', 'schematic', 'xschem')):
            p = os.path.join(d, model + '.sym')
            if os.path.exists(p):
                return p
        raise FileNotFoundError(model)

    def port(self, kind, net, x, y, flip=None):
        """kind ipin / opin / iopin; ports on the left read right (flip 1 for iopin as in the IHP sheets)"""
        if flip is None:
            flip = 1 if kind == 'iopin' and x < 200 else 0
        self.ports[net] = f'C {{devices/{kind}.sym}} {x} {y} 0 {flip} {{name=p_{net} lab={net}}}\n'

    def label(self, x, y, net, right=False, wire=False):
        self.nl += 1
        s = 'lab_wire' if wire else 'lab_pin'
        self.o.append(f'C {{devices/{s}.sym}} {x} {y} 0 {1 if right else 0} {{name=l{self.nl} sig_type=std_logic lab={net}}}\n')

    def text(self, s, x, y, size=0.25):
        self.o.append(f'T {{{s}}} {x} {y} 0 0 {size} {size} {{}}\n')

    # ---- wires: points are (x, y) or 'Inst.Pin'
    def P(self, p):
        if isinstance(p, str):
            i, pn = p.rsplit('.', 1)
            return self.pins[(i, pn)]
        return p

    def w(self, net, *pts):
        q = [self.P(p) for p in pts]
        for (x1, y1), (x2, y2) in zip(q, q[1:]):
            assert x1 == x2 or y1 == y2, (self.cell, net, pts)
            if (x1, y1) != (x2, y2):
                self.o.append(f'N {x1} {y1} {x2} {y2} {{lab={net}}}\n')

    def write(self, title, notes=()):
        hdr = [HDR, 'G {}\n', 'K {}\n', 'V {}\n', 'S {}\n', 'E {}\n']
        t = [f'T {{{title}}} 60 {self.top - 140} 0 0 0.4 0.4 {{}}\n']
        for i, n in enumerate(notes):
            t.append(f'T {{{n}}} 60 {self.top - 95 + 25 * i} 0 0 0.25 0.25 {{}}\n')
        pins = self.subs[self.cell]['pins']
        assert sorted(pins) == sorted(self.ports), (self.cell, pins, list(self.ports))
        ports = [self.ports[p] for p in pins]     # in .subckt order (stand-alone netlist header)
        open(os.path.join(OUT, self.cell + '.sch'), 'w').write(''.join(hdr + t + ports + self.o))


def write_sym(cell, body, pins, texts=()):
    """body: (x1, y1, x2, y2) box; pins: [(name, x, y, dir)] in .subckt order; pin stub towards the box"""
    x1, y1, x2, y2 = body
    o = [HDR, 'G {}\n', 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}\n',
         'V {}\n', 'S {}\n', 'E {}\n', f'P 4 5 {x1} {y1} {x2} {y1} {x2} {y2} {x1} {y2} {x1} {y1} {{}}\n']
    for t, x, y, s in texts:
        o.append(f'T {{{t}}} {x} {y} 0 0 {s} {s} {{}}\n')
    for n, x, y, d in pins:
        if x < x1:
            o.append(f'L 4 {x} {y} {x1} {y} {{}}\nT {{{n}}} {x1 + 5} {y - 7} 0 0 0.2 0.2 {{}}\n')
        elif x > x2:
            o.append(f'L 4 {x2} {y} {x} {y} {{}}\nT {{{n}}} {x2 - 5} {y - 7} 0 1 0.2 0.2 {{}}\n')
        elif y < y1:
            o.append(f'L 4 {x} {y} {x} {y1} {{}}\nT {{{n}}} {x - 10} {y1 + 4} 0 0 0.2 0.2 {{}}\n')
        else:
            o.append(f'L 4 {x} {y2} {x} {y} {{}}\nT {{{n}}} {x - 4} {y2 - 20} 0 0 0.2 0.2 {{}}\n')
        o.append(f'B 5 {x - 2.5} {y - 2.5} {x + 2.5} {y + 2.5} {{name={n} dir={d}}}\n')
    open(os.path.join(OUT, cell + '.sym'), 'w').write(''.join(o))


# ====================================================================================== cells
def unit_r2(subs):
    # symbol: geometry of the IHP unit_r2.sym (inputs left, vdd / vbp on top, x / y / vss at the bottom)
    write_sym('unit_r2', (-80, -60, 80, 60),
              [('x', -40, 80, 'out'), ('y', 0, 80, 'out'), ('gp', -100, -20, 'in'), ('gn', -100, 20, 'in'),
               ('vdd', -40, -80, 'inout'), ('vss', 40, 80, 'inout'), ('vbp', 40, -80, 'in')],
              [('@symname', -45, -38, 0.25), ('@name', -45, -14, 0.3), ('x,y += f(gp-gn)', -45, 12, 0.15)])
    s = Sheet('unit_r2', subs)
    s.top = -400
    # tails (columns at x = 220 and 760), input pair below them, degeneration chain between the sources
    s.dev('XTa', 240, -340, 0, 1); s.dev('XTb', 740, -340, 0, 0)
    s.dev('XMa', 200, -140, 0, 0); s.dev('XMb', 780, -140, 0, 1)
    for i, r in enumerate(['XR3', 'XR2', 'XR1', 'XR0']):      # rot 1 flip 1: M left, P right, B down
        s.dev(r, 340 + 100 * i, -240, 1, 1)
    s.port('iopin', 'vdd', 60, -400); s.port('ipin', 'vbp', 60, -280); s.port('ipin', 'gp', 60, -140)
    s.port('ipin', 'gn', 60, -60); s.port('iopin', 'vss', 60, 100)
    s.port('opin', 'x', 900, -20); s.port('opin', 'y', 900, 20)
    # vdd rail; tail sources and bulks
    s.w('vdd', (60, -400), (780, -400))
    s.w('vdd', 'XTa.S', (220, -400)); s.w('vdd', 'XTa.B', (200, -340), (200, -400))
    s.w('vdd', 'XTb.S', (760, -400)); s.w('vdd', 'XTb.B', (780, -340), (780, -400))
    # vbp: port -> Ta gate -> Tb gate
    s.w('vbp', (60, -280), (280, -280), (280, -340), 'XTb.G'); s.w('vbp', 'XTa.G', (280, -340))
    # sources sa / sb: tail drain -> input source, bulk on its source, chain ends
    s.w('sa', 'XTa.D', 'XMa.S'); s.w('sa', 'XMa.B', (240, -140), (240, -240), 'XR3.M'); s.w('sa', (220, -240), (240, -240))
    s.w('sb', 'XTb.D', 'XMb.S'); s.w('sb', 'XMb.B', (740, -140), (740, -240), 'XR0.P'); s.w('sb', (760, -240), (740, -240))
    s.label(280, -240, 'sa', wire=True); s.label(700, -240, 'sb', right=True, wire=True)
    s.w('n1', 'XR3.P', 'XR2.M'); s.w('n2', 'XR2.P', 'XR1.M'); s.w('n3', 'XR1.P', 'XR0.M')
    s.label(380, -240, 'n1', wire=True); s.label(480, -240, 'n2', wire=True); s.label(580, -240, 'n3', wire=True)
    # resistor bodies to vss: one wire under the chain, trunk down to the vss rail
    s.w('vss', 'XR3.B', 'XR0.B'); s.w('vss', (490, -220), (490, 100)); s.w('vss', (60, 100), (490, 100))
    # inputs
    s.w('gp', (60, -140), 'XMa.G')
    s.w('gn', (60, -60), (820, -60), (820, -140), 'XMb.G')
    # outputs: gp drains to y, gn drains to x
    s.w('y', 'XMa.D', (220, 20), (900, 20))
    s.w('x', 'XMb.D', (760, -20), (900, -20))
    s.write('unit_r2: split-tail PMOS pair, poly degeneration (unit of s2d_mpdda)',
            ['gp drains to y, gn drains to x; x and y go to the folding nodes',
             '4 x ppolyf_u_1k_6p0 1u / 36.3u in series (150 kOhm), sa -> n1 -> n2 -> n3 -> sb, body vss'])


def pdiode(s, name, x, y, rail_y, node_y, loop_x):
    """PMOS diode (flip 0 at x, y): source and bulk to the rail at rail_y, drain down to node_y, gate loop at loop_x"""
    s.dev(name, x, y)
    s.w('vdd', name + '.S', (x + 20, rail_y)); s.w('vdd', name + '.B', (x + 40, y), (x + 40, rail_y))
    net = s.pins[(name, '_nets')][0]
    s.w(net, name + '.D', (x + 20, node_y)); s.w(net, (x + 20, y + 50), (loop_x, y + 50), (loop_x, y), name + '.G')
    return net


def ndiode(s, name, x, y, rail_y, node_y, loop_x):
    """NMOS diode (flip 0 at x, y): source and bulk to the rail at rail_y, drain up to node_y, gate loop at loop_x"""
    s.dev(name, x, y)
    s.w('vss', name + '.S', (x + 20, rail_y)); s.w('vss', name + '.B', (x + 40, y), (x + 40, rail_y))
    net = s.pins[(name, '_nets')][0]
    s.w(net, name + '.D', (x + 20, node_y)); s.w(net, (x + 20, y - 50), (loop_x, y - 50), (loop_x, y), name + '.G')
    return net


def s2d_bias_diodes(subs):
    # symbol: bias lines on top (they hang under the bias bus of s2d_bias_tree), vdd left, vss bottom
    write_sym('s2d_bias_diodes', (-100, -60, 100, 60),
              [('vdd', -120, 0, 'inout'), ('vss', 0, 80, 'inout'), ('vbp', -60, -80, 'inout'),
               ('vbn', 60, -80, 'inout'), ('vbpc', -20, -80, 'inout'), ('vbnc', 20, -80, 'inout')],
              [('@symname', -90, 10, 0.2), ('@name', -90, 30, 0.25)])
    s = Sheet('s2d_bias_diodes', subs)
    s.top = -420
    for n, y in [('vdd', -420), ('vbp', -250), ('vbpc', -210), ('vbnc', -150), ('vbn', -110), ('vss', 40)]:
        s.port('iopin', n, 60, y)
    s.w('vdd', (60, -420), (620, -420)); s.w('vss', (60, 40), (620, 40))
    # PMOS diodes on vdd: BP (vbp) and its cascode-bias replica BPC (vbpc); NMOS diodes on vss: BN, BNC
    pdiode(s, 'XBP', 300, -320, -420, -270, 240); pdiode(s, 'XBPC', 580, -320, -420, -210, 520)
    ndiode(s, 'XBN', 300, -20, 40, -70, 240); ndiode(s, 'XBNC', 580, -20, 40, -150, 520)
    s.w('vbp', (60, -250), (240, -250), (240, -270)); s.w('vbpc', (60, -210), (600, -210))
    s.w('vbn', (60, -110), (240, -110), (240, -70)); s.w('vbnc', (60, -150), (600, -150))
    s.write('s2d_bias_diodes: the four bias diodes of the input pad (vbp, vbpc, vbn, vbnc)',
            ['fed by the mirrors of s2d_bias_tree; one diode per bias line'])


def s2d_en(subs):
    write_sym('s2d_en', (-80, -60, 80, 60),
              [('vdd', 0, -80, 'inout'), ('vss', 0, 80, 'inout'), ('en_3v3', -100, 0, 'in'), ('en_b', 100, 0, 'out')],
              [('@symname', -70, -50, 0.2), ('@name', -70, 30, 0.25)])
    s = Sheet('s2d_en', subs)
    s.top = -420
    s.port('iopin', 'vdd', 60, -420); s.port('ipin', 'en_3v3', 60, -260); s.port('iopin', 'vss', 60, 40)
    s.port('opin', 'en_b', 900, -210)
    s.w('vdd', (60, -420), (620, -420)); s.w('vss', (60, 40), (700, 40))
    # keeper (left): KP1 / KP2 in series from en_3v3 to vss, gates on en_b; on only while disabled
    s.dev('XKP1', 340, -200, 0, 1); s.dev('XKP2', 340, -60, 0, 1)
    s.w('vss', 'XKP2.S', (320, 40)); s.w('vss', 'XKP1.B', (300, -200), (300, 40)); s.w('vss', 'XKP2.B', (300, -60))
    s.w('kpm', 'XKP1.S', 'XKP2.D'); s.label(320, -130, 'kpm', right=True, wire=True)
    # ratioed inverter (right): IN on en_3v3 against the always-on long PMOS IP (gate on vss)
    s.dev('XIP', 640, -320, 0, 1); s.dev('XIN', 600, -100, 0, 0)
    s.w('vdd', 'XIP.S', (620, -420)); s.w('vdd', 'XIP.B', (600, -320), (600, -420))
    s.w('vss', 'XIN.S', (620, 40)); s.w('vss', 'XIN.B', (640, -100), (640, 40))
    s.w('vss', 'XIP.G', (700, -320), (700, 40))
    s.w('en_b', 'XIP.D', 'XIN.D'); s.w('en_b', (620, -210), (900, -210))
    # en_3v3: port -> keeper drain -> inverter gate; en_b back to the keeper gates
    s.w('en_3v3', (60, -260), (560, -260), (560, -100), 'XIN.G'); s.w('en_3v3', 'XKP1.D', (320, -260))
    s.w('en_b', (620, -180), (400, -180), (400, -60), 'XKP2.G'); s.w('en_b', 'XKP1.G', (400, -200), (400, -180))
    s.write('s2d_en: fail-safe enable on the ring (en_3v3 low alone turns the pad off)',
            ['en_b = NOT en_3v3, ratioed: IN 2u/1u against the always-on IP 1u/50u; no static current while disabled',
             'keeper KP1 + KP2 (1u/25u each) pulls en_3v3 low while en_b is high (slot unpowered or driver off)'])


def s2d_pad_in(subs):
    write_sym('s2d_pad_in', (-80, -80, 80, 80),
              [('DVDD', 40, -100, 'inout'), ('DVSS', 40, 100, 'inout'), ('VDD', -40, -100, 'inout'),
               ('VSS', -40, 100, 'inout'), ('PAD', -100, 0, 'inout'), ('ana', 100, 0, 'out')],
              [('@symname', -70, -60, 0.2), ('@name', -70, 40, 0.25)])
    s = Sheet('s2d_pad_in', subs)
    s.top = -400
    s.port('iopin', 'VDD', 60, -400); s.port('iopin', 'DVDD', 60, -360)
    s.port('iopin', 'DVSS', 60, 360); s.port('iopin', 'VSS', 60, 400)
    s.port('iopin', 'PAD', 1000, -20, flip=0); s.port('iopin', 'ana', 1000, 20, flip=0)
    s.dev('Xpad', 700, 0)
    s.w('VDD', (60, -400), (740, -400), 'Xpad.VDD'); s.w('DVDD', (60, -360), (660, -360), 'Xpad.DVDD')
    s.w('DVSS', (60, 360), (660, 360), 'Xpad.DVSS'); s.w('VSS', (60, 400), (740, 400), 'Xpad.VSS')
    s.w('PAD', 'Xpad.PAD', (1000, -20)); s.w('ana', 'Xpad.ana', (1000, 20))
    # clamp gates: ng0..7 and pg0..7 each on a trunk at x = 540
    for i in range(8):
        s.w('ng', (540, -150 + 20 * i), f'Xpad.ng{i}'); s.w('pg', (540, 10 + 20 * i), f'Xpad.pg{i}')
    s.w('ng', (540, -150), (540, -10)); s.w('pg', (540, 10), (540, 150))
    s.label(540, -150, 'ng', wire=True); s.label(540, 150, 'pg', wire=True)
    # gate tie-off resistors: RP holds the PMOS clamp gates at DVDD, RN the NMOS clamp gates at DVSS; bodies VSS
    s.dev('XRP', 440, -130, 0, 0); s.dev('XRN', 360, 170, 2, 1)
    s.w('DVDD', 'XRP.P', (440, -360)); s.w('pg', 'XRP.M', (440, 80), (540, 80))
    s.w('DVSS', 'XRN.P', (360, 360)); s.w('ng', 'XRN.M', (360, -80), (540, -80))
    s.w('VSS', 'XRP.B', (400, -130)); s.label(400, -130, 'VSS')
    s.w('VSS', 'XRN.B', (320, 170)); s.label(320, 170, 'VSS')
    s.write('s2d_pad_in: gutted analog input pad gf180_cm_io__asig_in (g1-pad-devices) with its clamp gate tie-offs',
            ['the pad cell keeps the primary diodes and the CDM diodes; its 8 + 8 clamp fingers are held off',
             'RN, RP: ppolyf_u_1k_6p0 1u / 5u, as in the extracted layout (l2-input-pad back-annotation: body VSS)',
             'ana: the protected node to the amplifier input'])


def s2d_bias_tree(subs):
    write_sym('s2d_bias_tree', (-100, -120, 100, 120),
              [('vdd', 0, -140, 'inout'), ('vss', 0, 140, 'inout'), ('iref', -120, -80, 'in'),
               ('vbp', 120, -60, 'out'), ('vbn', 120, 60, 'out'), ('vbpc', 120, -20, 'out'), ('vbnc', 120, 20, 'out'),
               ('en_3v3', -120, 40, 'in'), ('en_3v3_b', -120, 80, 'in')],
              [('@symname', -90, -110, 0.2), ('@name', -90, 95, 0.25)])
    s = Sheet('s2d_bias_tree', subs)
    s.top = -460
    s.port('iopin', 'vdd', 60, -460); s.port('ipin', 'iref', 60, -300); s.port('ipin', 'en_3v3', 60, -200)
    s.port('ipin', 'en_3v3_b', 60, -40); s.port('iopin', 'vss', 60, 120)
    for n, y in [('vbn', -260), ('vbnc', -220), ('vbpc', -180), ('vbp', -140)]:
        s.port('iopin', n, 1600, y, flip=0)
    s.w('vdd', (60, -460), (1140, -460)); s.w('vss', (60, 120), (1350, 120))
    # input switch TGN (iref -> ni while enabled), discharge TDN (ni -> vss while disabled), diode NI
    s.dev('XTGN', 400, -200); s.dev('XTDN', 240, -40); s.dev('XNI', 440, -40, 0, 1)
    s.w('iref', (60, -300), (420, -300), 'XTGN.D'); s.w('en_3v3', (60, -200), 'XTGN.G')
    s.w('vss', 'XTGN.B', (440, -200), (440, -250), (520, -250)); s.label(520, -250, 'vss', right=True)
    s.w('ni', 'XTGN.S', 'XNI.D'); s.w('en_3v3_b', (60, -40), 'XTDN.G')
    s.w('vss', 'XTDN.S', (260, 120)); s.w('vss', 'XTDN.B', (280, -40), (280, 120))
    s.w('vss', 'XNI.S', (420, 120)); s.w('vss', 'XNI.B', (400, -40), (400, 120))
    # NMOS mirrors from ni: NBPC -> vbpc, NBP -> vbp (gates on the ni line at y = -100)
    s.dev('XNBPC', 600, -40); s.dev('XNBP', 760, -40)
    for m, x in [('XNBPC', 620), ('XNBP', 780)]:
        s.w('vss', m + '.S', (x, 120)); s.w('vss', m + '.B', (x + 20, -40), (x + 20, 120))
    s.w('ni', 'XTDN.D', (260, -100), (420, -100)); s.w('ni', (420, -100), (720, -100))
    s.w('ni', 'XNI.G', (480, -40), (480, -100)); s.w('ni', 'XNBPC.G', (560, -40), (560, -100))
    s.w('ni', 'XNBP.G', (720, -40), (720, -100)); s.label(340, -100, 'ni', wire=True)
    # PMOS mirrors from vbp (gate trunk between them): PBN -> vbn, PBNC -> vbnc
    s.dev('XPBN', 1000, -380, 0, 1); s.dev('XPBNC', 1100, -380)
    s.w('vdd', 'XPBN.S', (980, -460)); s.w('vdd', 'XPBN.B', (960, -380), (960, -460))
    s.w('vdd', 'XPBNC.S', (1120, -460)); s.w('vdd', 'XPBNC.B', (1140, -380), (1140, -460))
    s.w('vbp', 'XPBN.G', 'XPBNC.G'); s.w('vbp', (1050, -380), (1050, -140))
    # bias bus to the outputs; the diodes Xd hang under it
    s.w('vbn', 'XPBN.D', (980, -260), (1600, -260)); s.w('vbnc', 'XPBNC.D', (1120, -220), (1600, -220))
    s.w('vbpc', 'XNBPC.D', (620, -180), (1600, -180)); s.w('vbp', 'XNBP.D', (780, -140), (1600, -140))
    s.dev('Xd', 1350, -10)
    for n in ['vbp', 'vbpc', 'vbnc', 'vbn']:
        x, y = s.P('Xd.' + n)
        s.w(n, (x, {'vbn': -260, 'vbnc': -220, 'vbpc': -180, 'vbp': -140}[n]), (x, y))
    s.w('vss', 'Xd.vss', (1350, 120)); s.w('vdd', 'Xd.vdd', (1210, -10)); s.label(1210, -10, 'vdd')
    s.write('s2d_bias_tree: bias lines of the input pad from iref (vbp, vbn, vbpc, vbnc), with power-down',
            ['enabled: TGN passes iref into the diode NI; NBP / NBPC mirror it into the PMOS diodes (vbp, vbpc),',
             'PBN / PBNC mirror vbp into the NMOS diodes (vbn, vbnc); the diodes are in s2d_bias_diodes (Xd).',
             'disabled: TGN open, TDN pulls ni to vss, every mirror is off; no current from iref'])


def top(subs):
    """pad part of the split input pad (since 2026-12-03; the unsplit sheet is in schematic/xschem_unsplit/)"""
    cell = 'gf180mcu_IOPadSingle2Diff'
    # symbol: pad pins left / top / bottom, the seven core-edge pins on the right in the order of the pad's core edge
    write_sym(cell, (-160, -160, 160, 160),
              [('DVDD', 40, -180, 'inout'), ('DVSS', 40, 180, 'inout'), ('VDD', -40, -180, 'inout'),
               ('VSS', -40, 180, 'inout'), ('pad', -180, 0, 'inout'), ('outn', 180, -120, 'in'),
               ('outp', 180, -80, 'in'), ('vref', 180, -40, 'in'), ('vbp', 180, 0, 'in'), ('vcm', 180, 40, 'in'),
               ('x', 180, 80, 'out'), ('y', 180, 120, 'out')],
              [('@symname', -150, -130, 0.25), ('@name', -150, 110, 0.3), ('pad part: Xp + A1 A2 F1 F2', -150, -30, 0.2)])
    s = Sheet(cell, subs)
    s.top = -1260
    for n, y in [('DVDD', -1240), ('VDD', -1220), ('pad', -620), ('VSS', -280), ('DVSS', -200)]:
        s.port('iopin', n, 60, y)
    for n, y in [('vbp', -1160), ('vref', -880), ('vcm', -860), ('outp', -840), ('outn', -820), ('x', -460),
                 ('y', -440)]:
        s.port('iopin', n, 1800, y, flip=0)
    # [P] the gutted pad with its clamp tie-offs; ana = the protected node
    s.dev('Xp', 260, -620)
    s.w('VDD', (60, -1220), (220, -1220), 'Xp.VDD'); s.w('DVDD', 'Xp.DVDD', (300, -1240))
    s.w('pad', (60, -620), 'Xp.PAD')
    s.w('VSS', (60, -280), (220, -280), 'Xp.VSS'); s.w('DVSS', 'Xp.DVSS', (300, -200))
    s.dev('Rsub', 180, -250, 2, 0); s.w('DVSS', 'Rsub.P', (180, -200))
    # [A] the four signal units of the DDA: A1 = A2 (ana, vref), F1 (vcm, outp), F2 (outn, vcm)
    s.w('DVDD', (60, -1240), (1460, -1240)); s.w('DVSS', (60, -200), (1540, -200))
    s.w('vbp', (640, -1160), (1800, -1160))
    gp_bus = {'XA1': -900, 'XA2': -900, 'XF1': -860, 'XF2': -820}
    gn_bus = {'XA1': -880, 'XA2': -880, 'XF1': -840, 'XF2': -860}
    for u, x in [('XA1', 600), ('XA2', 900), ('XF1', 1200), ('XF2', 1500)]:
        s.dev(u, x, -1060)
        nets = s.pins[(u, '_nets')]          # x y gp gn vdd vss vbp
        s.w('DVDD', u + '.vdd', (x - 40, -1240)); s.w('vbp', u + '.vbp', (x + 40, -1160))
        s.w(nets[2], u + '.gp', (x - 140, -1080), (x - 140, gp_bus[u]))
        s.w(nets[3], u + '.gn', (x - 120, -1040), (x - 120, gn_bus[u]))
        s.w('x', u + '.x', (x - 40, -460)); s.w('y', u + '.y', (x, -440)); s.w('DVSS', u + '.vss', (x + 40, -200))
    s.w('ana', 'Xp.ana', (400, -620), (400, -900), (760, -900)); s.label(420, -900, 'ana', wire=True)
    s.w('vref', (480, -880), (1800, -880)); s.w('vcm', (1060, -860), (1800, -860))
    s.w('outp', (1080, -840), (1800, -840)); s.w('outn', (1360, -820), (1800, -820))
    s.w('x', (560, -460), (1800, -460)); s.w('y', (600, -440), (1800, -440))
    s.write('gf180mcu_IOPadSingle2Diff: PAD PART of the split input pad (input pair in the 75 um pad, owner 2026-12-03)',
            ['the gutted pad Xp (clamp tie-offs) and the four signal units A1 A2 F1 F2 of the DDA; the rest is s2d_slot, '
             's2d_sys joins both (l2-input-pad SPLIT_PROPOSAL.md)',
             'core-edge pins on the right: outn outp vref vbp vcm x y; Rsub: VSS to DVSS through the p-substrate '
             '(1 Ohm, LVS: open). Unsplit sheet: ../xschem_unsplit/',
             'netlist: ../../netlist/source/gf180mcu_IOPadSingle2Diff.spice'])


def s2d_slot_sym():
    # left side faces the pad part (same order and spacing as its core edge, without vref); iref / enables at the bottom
    write_sym('s2d_slot', (-160, -160, 160, 160),
              [('vdd', 0, -180, 'inout'), ('vss', 60, 180, 'inout'), ('iref', -100, 180, 'in'),
               ('en_3v3', -60, 180, 'in'), ('en_3v3_b', -20, 180, 'in'), ('vcm', -180, 40, 'in'),
               ('vbp', -180, 0, 'out'), ('x', -180, 80, 'in'), ('y', -180, 120, 'in'), ('outp', -180, -80, 'out'),
               ('outn', -180, -120, 'out')],
              [('@symname', -150, -150, 0.25), ('@name', 20, -20, 0.3)])


def s2d_sys(subs):
    s2d_slot_sym()
    s = Sheet('s2d_sys', subs)
    s.top = -1020
    for n, y in [('DVDD', -1000), ('VDD', -960), ('vref', -860), ('pad', -500), ('vcm', -280), ('iref', -240),
                 ('en_3v3', -200), ('en_3v3_b', -160), ('VSS', -80), ('DVSS', -40)]:
        s.port('ipin' if n in ('vref', 'vcm', 'en_3v3', 'en_3v3_b') else 'iopin', n, 60, y)
    s.port('opin', 'outp', 1600, -840); s.port('opin', 'outn', 1600, -820)
    s.dev('Xpad', 500, -500); s.dev('Xslot', 1100, -500)
    s.w('DVDD', (60, -1000), (1100, -1000)); s.w('VDD', (60, -960), (460, -960))
    s.w('VDD', 'Xpad.VDD', (460, -960)); s.w('DVDD', 'Xpad.DVDD', (540, -1000)); s.w('DVDD', 'Xslot.vdd', (1100, -1000))
    s.w('VSS', (60, -80), (460, -80), 'Xpad.VSS'); s.w('DVSS', (60, -40), (1160, -40))
    s.w('DVSS', 'Xpad.DVSS', (540, -40)); s.w('DVSS', 'Xslot.vss', (1160, -40))
    s.w('pad', (60, -500), 'Xpad.pad')
    for n in ['outn', 'outp', 'vbp', 'vcm', 'x', 'y']:       # the core edge: straight across
        s.w(n, 'Xpad.' + n, 'Xslot.' + n)
    s.w('outp', (740, -580), (740, -840), (1600, -840)); s.w('outn', (760, -620), (760, -820), (1600, -820))
    s.w('vref', (60, -860), (700, -860), (700, -540), 'Xpad.vref')
    s.w('vcm', (60, -280), (780, -280), (780, -460))
    for n, y, x in [('iref', -240, 1000), ('en_3v3', -200, 1040), ('en_3v3_b', -160, 1080)]:
        s.w(n, (60, y), (x, y), 'Xslot.' + n)
    for n, x in [('vbp', 820), ('x', 820), ('y', 820)]:
        _, py = s.P('Xpad.' + n); s.label(x, py, n, wire=True)
    s.write('s2d_sys: the split input pad for simulation (pad part + slot part), the 12 pins of the unsplit pad',
            ['Xpad = gf180mcu_IOPadSingle2Diff (pad part, in the pad frame), Xslot = s2d_slot (slot part); '
             'vdd = DVDD, vss = DVSS. No layout cell (sheet only).',
             'the seven core-edge signals run straight across; flattened, this equals the unsplit amplifier device by '
             'device (scripts/check_split.py --sheet)'])


CELLS = {'unit_r2': unit_r2, 's2d_bias_diodes': s2d_bias_diodes, 's2d_en': s2d_en, 's2d_pad_in': s2d_pad_in,
         's2d_bias_tree': s2d_bias_tree, 'gf180mcu_IOPadSingle2Diff': top, 's2d_sys': s2d_sys}

if __name__ == '__main__':
    subs = G.parse()
    for c in (sys.argv[1:] or list(CELLS)):
        CELLS[c](subs)
        print('wrote', c)
