#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Analog-style xschem sheets of gf180mcu_IOPadDiff2Single (drawn wires, skill xschem-analog-schematic).

Placement and signal flow follow the IHP output pad's sheets (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, branch
claude/c4-replica-bias, macros/sg13cmos5l_IOPadDiff2Single/schematic/xschem/ and macros/bias_tree_pd/); devices, sizes
and connections are those of netlist/source/ (the source of truth). Every coordinate is written out here, one function
per cell, so the drawing is reviewable as text; check_sheets.py netlists each sheet back and compares it with the
source device by device. The label-only drafts of gen_sheets.py go to schematic/xschem_draft/.

d2s_mpdda_pd.sch and the block symbols d2s_mpdda_pd / bias_tree_pd / d2s_sp2k / unit_r2 are converted from the IHP
files, read from $IHP_SHEETS: git clone https://github.com/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, then
  git show origin/claude/c4-replica-bias:macros/sg13cmos5l_IOPadDiff2Single/schematic/xschem/<f> > $IHP_SHEETS/<f>
for d2s_mpdda_pd.sch / .sym, unit_r2.sym, d2s_sp2k.sym, and macros/bias_tree_pd/schematic/xschem/bias_tree_pd.sym.
The other sheets are written out here in full. The pad cell's symbol is the owner's (macros/gf180_cm_io) with the
include of its netlist added; the top-level symbol, en_delay.sym and std_inv_2.sym stay as gen_sheets.py made them
(the top-level symbol is placed by the testbenches and the CACE templates).

Run: python3 draw_sheets.py [syms] [cell ...]   (writes ../schematic/xschem/<cell>.sch; SHEETS=<folder> elsewhere)
"""
import os
import sys

import gen_sheets as G

OUT = os.environ.get('SHEETS', G.SCH)


class Sheet:
    def __init__(self, title, notes=()):
        self.o = ['v {xschem version=3.4.5 file_version=1.2}', 'G {}', 'K {}', 'V {}', 'S {}', 'E {}']
        self.n = 0
        self.title = title
        self.notes = list(notes)

    def _id(self):
        self.n += 1
        return self.n

    def w(self, *pts, net=''):
        """Orthogonal polyline through the points (x, y)."""
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            assert x1 == x2 or y1 == y2, ('diagonal', (x1, y1), (x2, y2))
            self.o.append('N %d %d %d %d {lab=%s}' % (x1, y1, x2, y2, net))

    def pin(self, kind, x, y, net, flip=0):
        self.o.append('C {devices/%s.sym} %d %d 0 %d {name=p%d lab=%s}' % (kind, x, y, flip, self._id(), net))

    def lab(self, x, y, net, flip=0, wire=False):
        """lab_pin (text left of the pin, flip=1: right); wire=True: lab_wire on a wire."""
        sym = 'lab_wire' if wire else 'lab_pin'
        self.o.append('C {devices/%s.sym} %d %d 0 %d {name=l%d sig_type=std_logic lab=%s}' % (sym, x, y, flip, self._id(), net))

    def text(self, s, x, y, size=0.25):
        self.o.append('T {%s} %d %d 0 0 %g %g {}' % (s, x, y, size, size))

    def mos(self, name, model, x, y, rot=0, flip=0, W='1u', L='1u', nf=1):
        props = ('name=%s L=%s W=%s nf=%d m=1 model=%s spiceprefix=X' % (name, L, W, nf, model)
                 + " ad=\"'int((nf+1)/2) * W/nf * 0.18u'\" pd=\"'2*int((nf+1)/2) * (W/nf + 0.18u)'\""
                 " as=\"'int((nf+2)/2) * W/nf * 0.18u'\" ps=\"'2*int((nf+2)/2) * (W/nf + 0.18u)'\""
                 " nrd=\"'0.18u / W'\" nrs=\"'0.18u / W'\" sa=0 sb=0 sd=0")
        self.o.append('C {symbols/%s.sym} %d %d %d %d {%s}' % (model, x, y, rot, flip, props))

    def res(self, name, x, y, rot=0, flip=0, W='1u', L='1u', model='ppolyf_u_1k_6p0'):
        self.o.append('C {symbols/%s.sym} %d %d %d %d {name=%s W=%s L=%s model=%s spiceprefix=X m=1}' % (
            model, x, y, rot, flip, name, W, L, model))

    def cap(self, name, x, y, rot=0, flip=0, W='1u', L='1u', model='cap_nmos_06v0_b'):
        self.o.append('C {symbols/%s.sym} %d %d %d %d {name=%s W=%s L=%s model=%s spiceprefix=X m=1}' % (
            model, x, y, rot, flip, name, W, L, model))

    def dio(self, name, model, x, y, rot=0, flip=0, r_w='1u', r_l='1u'):
        self.o.append('C {symbols/%s.sym} %d %d %d %d {name=%s model=%s r_w=%s r_l=%s m=1}' % (
            model, x, y, rot, flip, name, model, r_w, r_l))

    def inst(self, sym, name, x, y, rot=0, flip=0):
        self.o.append('C {%s.sym} %d %d %d %d {name=%s}' % (sym, x, y, rot, flip, name))

    def save(self, cell):
        self.top = getattr(self, 'top', 0)
        o = self.o[:6] + ['T {%s} %d %d 0 0 0.45 0.45 {}' % (self.title, 0, self.top - 60 - 25 * len(self.notes))] + \
            ['T {%s} %d %d 0 0 0.25 0.25 {}' % (t, 0, self.top - 40 - 25 * (len(self.notes) - 1 - i)) for i, t in enumerate(self.notes)] + \
            self.o[6:]
        open(os.path.join(OUT, cell + '.sch'), 'w').write('\n'.join(o) + '\n')
        print('wrote', cell)


SRC = 'Netlist reference: ../../netlist/source/%s (.subckt %s); placement after the IHP sheet of the same cell.'


def d2s_sp2k():
    """2 kOhm secondary protection stage (IHP d2s_sp2k): pad -[R0]- core, diodes core -> vdd / vss."""
    s = Sheet('d2s_sp2k: 2 kOhm protection stage in front of CMA / CMB (2 instances)',
              ['XR0 ppolyf_u_1k_6p0 2u x 4u (body on vss = DVSS: the p-substrate, layout back-annotation item 2);',
               'D0 diode_pd2nw_06v0 core -> vdd, D1 diode_nd2ps_06v0 vss -> core (2 um x 1 um each).',
               SRC % ('gf180mcu_IOPadDiff2Single.spice', 'd2s_sp2k')])
    s.top = -340
    # ports, in .subckt order core vdd vss pad: supplies left (top / bottom), pad left, core right
    s.pin('iopin', 560, -100, 'core')
    s.pin('iopin', 60, -300, 'vdd', 1)
    s.pin('iopin', 60, 100, 'vss', 1)
    s.pin('iopin', 60, -100, 'pad', 1)
    s.w((60, -300), (360, -300), net='vdd')
    s.w((60, 100), (360, 100), net='vss')
    # R0: horizontal (rot 1, flip): M (pad) left at 190, P (core) right at 250, B below at (220, -80)
    s.res('R0', 220, -100, 1, 1, W='2u', L='4u')
    s.w((60, -100), (190, -100), net='pad')
    s.w((250, -100), (560, -100), net='core')
    s.w((220, -80), (220, 100), net='vss')
    # D0: core (anode p) below, vdd (cathode m) on top: rot 2
    s.dio('D0', 'diode_pd2nw_06v0', 360, -200, 2, 0, r_w='1u', r_l='2u')
    s.w((360, -230), (360, -300), net='vdd')
    s.w((360, -170), (360, -100), net='core')
    # D1: vss (anode p) below, core (cathode m) on top: rot 2
    s.dio('D1', 'diode_nd2ps_06v0', 360, 0, 2, 0, r_w='1u', r_l='2u')
    s.w((360, -30), (360, -100), net='core')
    s.w((360, 30), (360, 100), net='vss')
    s.save('d2s_sp2k')


def unit_r2():
    """Split-tail PMOS pair with the 4-segment ppolyf degeneration (IHP unit_r2: same device places and wires)."""
    s = Sheet('unit_r2: split-tail PMOS pair, ppolyf_u_1k_6p0 degeneration (unit of d2s_mpdda_pd)',
              ['Ta / Tb pfet_06v0 20u / 4u nf 2 (tails, 5 uA each); Ma / Mb pfet_06v0 20u / 1u nf 2 in their own n-wells (bulk = source).',
               'R: 4 x ppolyf_u_1k_6p0 1u x 36.3u in series sa -> n1 -> n2 -> n3 -> sb (rl default; about 155 kOhm), bodies on vss.',
               'gp drains to y, gn drains to x; x and y go to the folding nodes.',
               SRC % ('units.spice', 'unit_r2')])
    s.top = -440
    P = 'pfet_06v0'
    # ports (.subckt order x y gp gn vdd vss vbp): vdd top, vbp at the tails, gp / gn at the pair, vss bottom, x / y right
    s.pin('opin', 520, -20, 'x')
    s.pin('opin', 520, 20, 'y')
    s.pin('ipin', 60, -140, 'gp')
    s.pin('ipin', 60, -60, 'gn')
    s.pin('iopin', 60, -400, 'vdd', 1)
    s.pin('iopin', 60, 100, 'vss', 1)
    s.pin('ipin', 60, -280, 'vbp')
    # tails (mirror pair, gates inward on vbp)
    s.mos('Ta', P, 240, -340, 0, 1, W='20u', L='4u', nf=2)
    s.mos('Tb', P, 380, -340, 0, 0, W='20u', L='4u', nf=2)
    s.w((60, -400), (420, -400), net='vdd')
    s.w((220, -400), (220, -370), net='vdd')
    s.w((200, -400), (200, -340), (220, -340), net='vdd')
    s.w((400, -400), (400, -370), net='vdd')
    s.w((420, -400), (420, -340), (400, -340), net='vdd')
    s.w((60, -280), (260, -280), (260, -340), (360, -340), net='vbp')
    # input pair (gates outward), bulk on source
    s.mos('Ma', P, 200, -140, 0, 0, W='20u', L='1u', nf=2)
    s.mos('Mb', P, 420, -140, 0, 1, W='20u', L='1u', nf=2)
    s.w((220, -310), (220, -170), net='sa')
    s.w((220, -220), (240, -220), (240, -140), (220, -140), net='sa')
    s.w((400, -310), (400, -170), net='sb')
    s.w((400, -220), (380, -220), (380, -140), (400, -140), net='sb')
    s.lab(240, -220, 'sa', 0, wire=True)
    s.lab(380, -220, 'sb', 1, wire=True)
    s.w((60, -140), (180, -140), net='gp')
    s.w((60, -60), (460, -60), (460, -140), (440, -140), net='gn')
    s.w((220, -110), (220, 20), (520, 20), net='y')
    s.w((400, -110), (400, -20), (520, -20), net='x')
    # degeneration chain right of the pair: R3 (sa -> n1), R2, R1, R0 (n3 -> sb); M left, P right, B below
    xs = [700, 820, 940, 1060]
    for nm, x in zip(('R3', 'R2', 'R1', 'R0'), xs):
        s.res(nm, x, -220, 1, 1, W='1u', L='36.3u')
        s.w((x, -200), (x, 100), net='vss')
    s.w((640, -220), (670, -220), net='sa')
    s.lab(640, -220, 'sa', 0)
    for (xa, xb), n in zip(zip(xs, xs[1:]), ('n1', 'n2', 'n3')):
        s.w((xa + 30, -220), (xb - 30, -220), net=n)
        s.lab((xa + xb) // 2, -220, n, 1, wire=True)
    s.w((xs[-1] + 30, -220), (xs[-1] + 60, -220), net='sb')
    s.lab(xs[-1] + 60, -220, 'sb', 1)
    s.w((60, 100), (xs[-1], 100), net='vss')
    s.save('unit_r2')


def en_delay():
    """Delayed release of the output-gate and class-AB clamps (no IHP counterpart): starved inverter into a gate
    capacitor, then two squaring inverters."""
    s = Sheet('en_delay: delayed release of the clamps SA / SB / SABP / SABN (gf180 only)',
              ['Disabled (en_b high): XDIN pulls x low at once, en_bd high, en_hvd low. Enabled: XDLP (1/10 of BP on vbp) charges',
               'the gate of XDC (nfet 10u x 10u, about 0.3 pF) through XDIP, so the clamps let go after the bias tree runs;',
               'XD2 / XD3 square the ramp. All on the ring DVDD / DVSS.',
               SRC % ('gf180mcu_IOPadDiff2Single.spice', 'en_delay')])
    s.top = -460
    N, P = 'nfet_06v0', 'pfet_06v0'
    s.pin('ipin', 60, -140, 'en_b')
    s.pin('ipin', 60, -320, 'vbp')
    s.pin('opin', 1400, -160, 'en_hvd')
    s.pin('opin', 1400, 100, 'en_bd')
    s.pin('iopin', 60, -400, 'dvdd', 1)
    s.pin('iopin', 60, 200, 'dvss', 1)
    s.w((60, -400), (1310, -400), net='dvdd')
    s.w((60, 200), (1310, 200), net='dvss')
    bo = 130   # bulk wires run this far right of the device column, clear of its text
    # starved inverter: XDLP (current source on vbp) / XDIP / XDIN, one column at x = 300
    s.mos('DLP', P, 280, -320, W='2u', L='4u')
    s.mos('DIP', P, 280, -200, W='1u', L='0.7u')
    s.mos('DIN', N, 280, -80, W='1u', L='0.7u')
    s.w((300, -350), (300, -400), net='dvdd')
    s.w((300, -320), (300 + bo, -320), net='dvdd')
    s.w((300, -200), (300 + bo, -200), (300 + bo, -400), net='dvdd')
    s.w((300, -290), (300, -230), net='xs')
    s.lab(300, -260, 'xs', 1, wire=True)
    s.w((300, -170), (300, -110), net='x')
    s.w((300, -50), (300, 200), net='dvss')
    s.w((300, -80), (300 + bo, -80), (300 + bo, 200), net='dvss')
    s.w((60, -320), (260, -320), net='vbp')
    s.w((60, -140), (220, -140), net='en_b')
    s.w((260, -200), (220, -200), (220, -80), (260, -80), net='en_b')
    # node x and the gate capacitor XDC (D, B, S on dvss)
    s.w((300, -140), (500, -140), net='x')
    s.lab(380, -140, 'x', 1, wire=True)
    s.mos('DC', N, 520, -140, W='10u', L='10u')
    s.w((540, -170), (540 + bo, -170), (540 + bo, 200), net='dvss')
    s.w((540, -140), (540 + bo, -140), net='dvss')
    s.w((540, -110), (540 + bo, -110), net='dvss')
    # squaring inverters XD2 (x -> en_bd) and XD3 (en_bd -> en_hvd)
    s.w((480, -140), (480, -250), (840, -250), net='x')
    for (xc, nm, wp, wn, g, out) in ((880, 'D2', '1u', '1u', 'x', 'en_bd'), (1160, 'D3', '2u', '1u', 'en_bd', 'en_hvd')):
        s.mos(nm + 'P', P, xc, -280, W=wp, L='0.7u')
        s.mos(nm + 'N', N, xc, -40, W=wn, L='0.7u')
        d = xc + 20
        s.w((d, -310), (d, -400), net='dvdd')
        s.w((d, -280), (d + bo, -280), (d + bo, -400), net='dvdd')
        s.w((d, -10), (d, 200), net='dvss')
        s.w((d, -40), (d + bo, -40), (d + bo, 200), net='dvss')
        s.w((d, -250), (d, -70), net=out)
        s.w((xc - 20, -280), (xc - 40, -280), (xc - 40, -40), (xc - 20, -40), net=g)
    s.w((900, -160), (1120, -160), net='en_bd')
    s.w((1060, -160), (1060, 100), (1400, 100), net='en_bd')
    s.w((1180, -160), (1400, -160), net='en_hvd')
    s.save('en_delay')


def bias_tree_pd():
    """Bias tree from iref (IHP bias_tree_pd: same rows and columns, NMOS row on the ni bus, PMOS row under vdd, one
    column per bias line). gf180 changes: no TGP (XTDI in its place), enable gates en_hv / en_b, the vcn2 column
    (PCN2 + DC3 / DC2 / DC1) added right of the tree, output pins moved right of it."""
    s = Sheet('bias_tree_pd: bias lines from iref, with power down',
              ['iref (5 uA, sourced into the pin) -> TGN (gate en_hv) -> NI diode on ni; NBP / NBPC / NABP mirror ni down; BP / BPC diodes, PBN / PBNC / PABN mirror vbp.',
               'Disabled: TDN pulls ni to vss, XTDI takes a still-running iref leg to vss. vcn2: 2 uA from PCN2 into three stacked NMOS diodes (gate line of NCA / NCL).',
               'All devices 6 V (nfet_06v0 / pfet_06v0); every PMOS on vbp at L 4 um like the unit tails.',
               SRC % ('bias_tree_pd.spice', 'bias_tree_pd')])
    s.top = -1120
    N, P = 'nfet_06v0', 'pfet_06v0'
    XO = 1900   # output pin column
    s.pin('iopin', 100, -1060, 'vdd', 1)
    s.pin('iopin', 100, -160, 'vss', 1)
    s.pin('iopin', 100, -620, 'iref', 1)
    for y, n in ((-800, 'vbp'), (-440, 'vbn'), (-760, 'vbpc'), (-480, 'vbnc'), (-720, 'vabp'), (-520, 'vabn'), (-700, 'vcn2')):
        s.pin('opin', XO, y, n)
    s.pin('ipin', 100, -420, 'en_hv')
    s.pin('ipin', 100, -540, 'en_b')
    s.w((100, -1060), (1620, -1060), net='vdd')
    s.w((100, -160), (1620, -160), net='vss')
    # input: TGN (iref -> ni, gate en_hv), TDN (ni -> vss, gate en_b), XTDI (iref -> vss, gate en_b)
    s.mos('TGN', N, 200, -420, W='2u', L='0.7u')
    s.mos('TDN', N, 200, -260, W='1u', L='0.7u')
    s.mos('TDI', N, 280, -540, W='1u', L='0.7u')
    s.w((100, -620), (300, -620), net='iref')
    s.w((220, -620), (220, -450), net='iref')
    s.w((300, -620), (300, -570), net='iref')
    s.w((100, -420), (180, -420), net='en_hv')
    s.w((100, -540), (160, -540), (260, -540), net='en_b')
    s.w((160, -540), (160, -260), (180, -260), net='en_b')
    s.w((220, -420), (240, -420), (240, -260), net='vss')
    s.w((220, -260), (240, -260), (240, -160), net='vss')
    s.w((220, -230), (220, -160), net='vss')
    s.w((300, -510), (340, -510), net='vss')
    s.w((300, -540), (340, -540), (340, -160), net='vss')
    s.w((220, -390), (220, -290), net='ni')
    s.w((220, -360), (860, -360), net='ni')
    s.lab(250, -360, 'ni', 1, wire=True)
    # NMOS row on ni: NI (diode), NABP, NBPC, NBP
    s.mos('NI', N, 440, -260, 0, 1, W='6u', L='6u')
    s.w((420, -360), (420, -290), net='ni')
    s.w((460, -360), (460, -260), net='ni')
    s.w((420, -260), (400, -260), (400, -160), net='vss')
    s.w((420, -230), (420, -160), net='vss')
    for nm, x, wd, nf, out, yo in (('NABP', 560, '12u', 2, 'vabp', -720), ('NBPC', 720, '2.4u', 1, 'vbpc', -760),
                                   ('NBP', 880, '6u', 1, 'vbp', -800)):
        s.mos(nm, N, x, -260, W=wd, L='6u', nf=nf)
        s.w((x - 20, -360), (x - 20, -260), net='ni')
        s.w((x + 20, -230), (x + 20, -160), net='vss')
        s.w((x + 20, -260), (x + 40, -260), (x + 40, -160), net='vss')
        s.w((x + 20, -290), (x + 20, yo), net=out)
        s.lab(x + 20, yo, out, 0, wire=True)
    s.w((580, -720), (XO, -720), net='vabp')
    s.w((740, -760), (XO, -760), net='vbpc')
    s.w((900, -800), (XO, -800), net='vbp')
    # PMOS diodes BPC, BP (flipped, gates inward)
    for nm, x, wd, nf, n in (('BPC', 760, '1u', 1, 'vbpc'), ('BP', 920, '20u', 2, 'vbp')):
        s.mos(nm, P, x, -980, 0, 1, W=wd, L='4u', nf=nf)
        d = x - 20
        s.w((d, -1060), (d, -1010), net='vdd')
        s.w((d, -980), (d - 20, -980), (d - 20, -1060), net='vdd')
        s.w((d, -950), (d, {'vbpc': -760, 'vbp': -800}[n]), net=n)
        s.w((x + 20, -980), (x + 20, {'vbpc': -760, 'vbp': -800}[n]), net=n)
    # PMOS mirrors of vbp: PABN -> vabn, PBNC -> vbnc (BNC diode), PBN -> vbn (BN diode)
    for nm, x, wd, nf, out, yo in (('PABN', 1060, '40u', 4, 'vabn', -520), ('PBNC', 1200, '8u', 1, 'vbnc', -480),
                                   ('PBN', 1360, '20u', 2, 'vbn', -440)):
        s.mos(nm, P, x, -980, W=wd, L='4u', nf=nf)
        d = x + 20
        s.w((d, -1060), (d, -1010), net='vdd')
        s.w((d, -980), (d + 20, -980), (d + 20, -1060), net='vdd')
        s.w((x - 20, -980), (x - 20, -800), net='vbp')
        s.w((d, -950), (d, yo), net=out)
        s.lab(d, yo, out, 0, wire=True)
        s.w((d, yo), (XO, yo), net=out)
    for nm, x, L, out, yo in (('BNC', 1240, '12u', 'vbnc', -480), ('BN', 1400, '6u', 'vbn', -440)):
        s.mos(nm, N, x, -260, 0, 1, W={'BNC': '1u', 'BN': '6u'}[nm], L=L)
        d = x - 20
        s.w((d, yo), (d, -290), net=out)
        s.w((x + 20, -260), (x + 20, yo), (d, yo), net=out)
        s.w((d, -230), (d, -160), net='vss')
        s.w((d, -260), (d - 20, -260), (d - 20, -160), net='vss')
    # vcn2: PCN2 (vbp mirror, 2 uA) into DC3 / DC2 / DC1 (NMOS diodes in series); bulks on vss
    s.mos('PCN2', P, 1560, -980, W='8u', L='4u')
    s.w((1580, -1060), (1580, -1010), net='vdd')
    s.w((1580, -980), (1620, -980), (1620, -1060), net='vdd')
    s.w((1540, -980), (1540, -800), net='vbp')
    s.w((1580, -950), (1580, -670), net='vcn2')
    s.w((1580, -700), (XO, -700), net='vcn2')
    s.lab(1700, -700, 'vcn2', 0, wire=True)
    for nm, y, d_net, s_net in (('DC3', -640, 'vcn2', 'dc2'), ('DC2', -380, 'dc2', 'dc1'), ('DC1', -260, 'dc1', 'vss')):
        s.mos(nm, N, 1560, y, W='2u', L='2u')
        s.w((1540, y), (1540, y - 40), (1580, y - 40), net=d_net)
        s.w((1580, y), (1620, y), net='vss')
    s.w((1620, -640), (1620, -160), net='vss')
    s.w((1580, -610), (1580, -410), net='dc2')
    s.lab(1580, -580, 'dc2', 1, wire=True)
    s.w((1580, -350), (1580, -290), net='dc1')
    s.lab(1580, -320, 'dc1', 1, wire=True)
    s.w((1580, -230), (1580, -160), net='vss')
    s.save('bias_tree_pd')


IHP = os.environ.get('IHP_SHEETS', '/home/user/work/ihp')   # the IHP sheets (git show of claude/c4-replica-bias)
IHPSYM = {'sg13cmos5l_pr/sg13_hv_nmos.sym': 'nfet_06v0', 'sg13cmos5l_pr/sg13_hv_pmos.sym': 'pfet_06v0'}


def ihp_blocks(sheet):
    """The IHP sheet as a list of elements: ('C', sym, x, y, rot, flip, props_text) / ('N', x1, y1, x2, y2, lab) / other lines."""
    import re
    t = open(os.path.join(IHP, sheet)).read()
    out = []
    for m in re.finditer(r'^(C) \{([^}]*)\} ([-\d.]+) ([-\d.]+) (\d) (\d) \{(.*?)\}\s*$|^(N) ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) \{lab=([^}]*)\}', t, re.M | re.S):
        if m.group(1):
            props = m.group(7)
            name = re.search(r'name=(\S+)', props).group(1)
            lab = re.search(r'lab=(\S+)', props)
            out.append(('C', m.group(2), int(float(m.group(3))), int(float(m.group(4))), int(m.group(5)), int(m.group(6)), name,
                        lab.group(1) if lab else None))
        else:
            out.append(('N',) + tuple(int(float(m.group(i))) for i in range(9, 13)) + (m.group(13),))
    return out


def convert(s, blocks, devs, drop=lambda e: False, rename=None):
    """Copy the IHP elements into sheet s: devices get the gf180 symbol and the source's sizes (by name), pins and
    labels keep their place (lab renamed by `rename`), wires stay; `drop` removes elements."""
    rename = rename or {}
    for e in blocks:
        if drop(e):
            continue
        if e[0] == 'N':
            s.w((e[1], e[2]), (e[3], e[4]), net=rename.get(e[5], e[5]))
            continue
        _, sym, x, y, rot, flip, name, lab = e
        if sym in IHPSYM:
            d = devs['X' + name]
            v = d['val']
            s.mos(name, d['model'], x, y, rot, flip, W=G.fmt_si(v['w']), L=G.fmt_si(v['l']), nf=int(v.get('nf', 1)))
        elif sym.startswith('devices/') and sym.split('/')[1][:-4] in ('ipin', 'opin', 'iopin'):
            s.o.append('C {%s} %d %d %d %d {name=%s lab=%s}' % (sym, x, y, rot, flip, name, rename.get(lab, lab)))
        elif sym.startswith('devices/lab_'):
            s.o.append('C {%s} %d %d %d %d {name=%s sig_type=std_logic lab=%s}' % (sym, x, y, rot, flip, name, rename.get(lab, lab)))
        elif sym == 'devices/title.sym':
            continue
        else:
            s.o.append('C {%s} %d %d %d %d {name=%s}' % (sym, x, y, rot, flip, name))


def d2s_mpdda_pd():
    """MP-DDA front end, fold, mirror, class-AB control, power-down switches (IHP d2s_mpdda_pd, converted: same
    places and wires). gf180 changes: the cascodes NCL / NCA (gate vcn2) in the places of FNL / ABN, which move one row
    down; the clamps on the delayed enables en_hvd / en_bd; no dummies on the sheet (they are layout only)."""
    ports, dl = G.parse('d2s_mpdda_pd.spice', 'd2s_mpdda_pd')
    devs = {d['name']: d for d in dl}
    s = Sheet('d2s_mpdda_pd: MP-DDA (4 x unit_r2), folded cascode, class-AB drive of the output gates a / b, power down',
              ['[1] units A: vinp - vref, B: vref - vinn, C1 = C2: vref - vfb -> with vfb on the pad: pad - vref = (vinp - vinn) / 2.',
               '[2] fold: sinks SX / SY (vbn), cascodes CX / CY (vbnc). [3] mirror PL / PCL -> PR / PCR into a (cascode gates vbpc).',
               '[4] class-AB control ABP (vabp) / ABN (vabn) between a and b, NCA (vcn2) on the drain of ABN; [5] FPL / NCL / FNL: its copy in the mirror input branch.',
               '[8] RP2 / RN2: upper halves of the class-AB diode stacks (sources dabp / dabn on the replica legs RP1 / RN1 in the pad cell).',
               '[E] clamps on the DELAYED enables (en_delay in the top cell): SA a -> vddo, SABP vabp -> vdd (en_hvd); SB b -> vsso, SABN vabn -> vss (en_bd).',
               '    en_hv / en_b are ports of the cell (the parent ties them) and drive nothing here. Dummies are layout only (not on this sheet).',
               SRC % ('d2s_mpdda_pd.spice', 'd2s_mpdda_pd')])
    s.top = -1480
    blocks = ihp_blocks('d2s_mpdda_pd.sch')
    # IHP wires replaced below (bulks of FPL / ABP / SA / SB, the FNL / ABN columns, the b and l1 routes)
    gone = {(1540, -940, 1540, -780), (1540, -780, 1560, -780), (1940, -940, 1940, -780), (1920, -780, 1940, -780),
            (2260, -1210, 2280, -1210), (2280, -1280, 2280, -1210), (2260, -210, 2280, -210), (2280, -210, 2280, -140),
            (1240, -780, 1260, -780), (1240, -780, 1240, -580), (1300, -750, 1300, -720), (1300, -720, 1560, -720),
            (1300, -720, 1300, -550), (2100, -780, 2120, -780), (2100, -780, 2100, -580), (2160, -750, 2160, -720),
            (2160, -720, 2160, -550), (1920, -720, 2160, -720), (2160, -720, 2260, -720), (1920, -750, 1920, -720)}
    moved = {'FNL': (1280, -680), 'ABN': (2140, -680)}

    def drop(e):
        if e[0] == 'C':
            return e[6].startswith(('MD', 'RD', 'ldm')) or e[6] in ('l3', 'l8')
        return min(e[1], e[3]) >= 2700 or e[1:5] in gone

    blocks = [('C', e[1], moved[e[6]][0], moved[e[6]][1]) + e[4:] if e[0] == 'C' and e[6] in moved else e for e in blocks]
    blocks = [e[:7] + ('dabp',) if e[0] == 'C' and e[6] == 'l81' else e for e in blocks]   # RP2 bulk on its source
    convert(s, blocks, devs, drop=drop, rename={'en_3v3': 'en_hvd', 'en_3v3_b': 'en_bd'})
    N = 'nfet_06v0'
    # bulks: FPL and ABP on their sources (own n-wells), SA on vddo, SB on vsso
    s.w((1560, -780), (1540, -780), (1540, -820), (1560, -820), net='l2')
    s.w((1920, -780), (1940, -780), (1940, -820), (1920, -820), net='a')
    s.w((2260, -1210), (2300, -1210), (2300, -1300), net='vddo')
    s.w((2260, -1300), (2300, -1300), net='vddo')
    s.w((2260, -210), (2300, -210), (2300, -120), net='vsso')
    s.w((2260, -120), (2300, -120), net='vsso')
    # mirror input branch: NCL (vcn2) in the old place of FNL, FNL one row down; ndl between them, l1 below
    s.mos('NCL', N, 1280, -780, W='8u', L='1u')
    s.w((1300, -750), (1300, -710), net='ndl')
    s.lab(1300, -730, 'ndl', 0, wire=True)
    s.w((1300, -680), (1320, -680), net='vss')
    s.w((1300, -650), (1300, -550), net='l1')
    s.w((1300, -620), (1560, -620), (1560, -720), net='l1')
    s.lab(1440, -620, 'l1', 0, wire=True)
    s.w((1560, -750), (1560, -720), net='l1')
    s.w((1240, -680), (1240, -580), net='vabn')
    s.w((1240, -680), (1260, -680), net='vabn')
    # output branch: NCA (vcn2) in the old place of ABN, ABN one row down; nda between them, b below
    s.mos('NCA', N, 2140, -780, W='8u', L='1u')
    s.w((2160, -750), (2160, -710), net='nda')
    s.lab(2160, -730, 'nda', 0, wire=True)
    s.w((2160, -680), (2180, -680), net='vss')
    s.w((2160, -650), (2160, -550), net='b')
    s.w((1920, -750), (1920, -620), (2160, -620), net='b')
    s.w((2160, -620), (2260, -620), net='b')
    s.lab(2040, -620, 'b', 0, wire=True)
    s.w((2100, -680), (2100, -580), net='vabn')
    s.w((2100, -680), (2120, -680), net='vabn')
    # vcn2 from the left to both cascode gates, along y = -880
    s.pin('ipin', 100, -540, 'vcn2')
    s.w((100, -540), (1220, -540), (1220, -880), (2100, -880), (2100, -780), (2120, -780), net='vcn2')
    s.w((1220, -780), (1260, -780), net='vcn2')
    s.lab(1700, -880, 'vcn2', 0, wire=True)
    # en_hv / en_b: ports of the cell, no device on them here
    s.pin('ipin', 100, -1180, 'en_hv')
    s.pin('ipin', 100, -240, 'en_b')
    s.save('d2s_mpdda_pd')


def write_syms():
    """Block symbols in the IHP shapes (from the IHP .sym files), pins renamed / added for gf180 and written in the
    .subckt port order (the @pinlist order). Only this pad's sheets place them; the top-level symbol
    gf180mcu_IOPadDiff2Single.sym (placed by the testbenches and CACE templates), en_delay.sym, std_inv_2.sym and the
    pad-cell symbol stay as gen_sheets.py writes them."""
    import re

    def build(ihp, cell, fn, rename, add, box=None, move=None):
        t = open(os.path.join(IHP, ihp + '.sym')).read()
        ports, _ = G.parse(fn, cell)
        for o, n in rename.items():
            t = re.sub(r'name=%s dir' % o, 'name=%s dir' % n, t)
            t = re.sub(r'^T \{%s\}' % o, 'T {%s}' % n, t, flags=re.M)
        for n, (x, y) in (move or {}).items():
            t = re.sub(r'^B 5 [-\d.]+ [-\d.]+ [-\d.]+ [-\d.]+ \{name=%s (dir=\w+)\}' % n,
                       lambda m: 'B 5 %g %g %g %g {name=%s %s}' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, n, m.group(1)), t, flags=re.M)
        extra = []
        for n, (x, y, d, side) in add.items():
            extra.append('B 5 %g %g %g %g {name=%s dir=%s}' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, n, d))
            if side == 'L':
                extra += ['L 4 %d %d %d %d {}' % (x, y, x + 20, y), 'T {%s} %d %d 0 0 0.2 0.2 {}' % (n, x + 25, y - 6)]
            elif side == 'R':
                extra += ['L 4 %d %d %d %d {}' % (x - 20, y, x, y), 'T {%s} %d %d 0 1 0.2 0.2 {}' % (n, x - 25, y - 6)]
            else:   # bottom
                extra += ['L 4 %d %d %d %d {}' % (x, y - 20, x, y), 'T {%s} %d %d 1 1 0.2 0.2 {}' % (n, x + 5, y - 20)]
        lines = t.splitlines()
        bl = {re.search(r'name=(\S+)', l).group(1): l for l in lines + extra if l.startswith('B 5')}
        rest = [l for l in lines + extra if not l.startswith('B 5')]
        if box:
            rest = [box if l.startswith('P 4 5') else l for l in rest]
        k = max(i for i, l in enumerate(rest) if l.startswith(('L 4', 'P 4', 'A 4'))) + 1
        out = rest[:k] + [bl[p] for p in ports] + rest[k:]
        assert sorted(bl) == sorted(ports), (cell, sorted(bl), sorted(ports))
        open(os.path.join(OUT, cell + '.sym'), 'w').write('\n'.join(out) + '\n')
        print('wrote', cell + '.sym')

    build('d2s_mpdda_pd', 'd2s_mpdda_pd', 'd2s_mpdda_pd.spice', {'en_3v3': 'en_hvd', 'en_3v3_b': 'en_bd'},
          {'en_hv': (-180, 20, 'in', 'L'), 'en_b': (-180, 60, 'in', 'L'), 'vcn2': (0, 100, 'in', 'B')})
    build('bias_tree_pd', 'bias_tree_pd', 'bias_tree_pd.spice', {'en_3v3': 'en_hv', 'en_3v3_b': 'en_b'},
          {'vcn2': (100, 70, 'out', 'R')}, box='P 4 5 -80 -70 -80 90 80 90 80 -70 -80 -70 {}', move={'vss': (-60, 110)})
    t = open(os.path.join(OUT, 'bias_tree_pd.sym')).read()
    t = t.replace('L 4 -60 70 -60 90 {}', 'L 4 -60 90 -60 110 {}').replace('T {vss} -66 66 3 0', 'T {vss} -66 86 3 0')
    t = t.replace('T {@symname} -80 74 0 0', 'T {@symname} -80 94 0 0')
    open(os.path.join(OUT, 'bias_tree_pd.sym'), 'w').write(t)
    build('d2s_sp2k', 'd2s_sp2k', 'gf180mcu_IOPadDiff2Single.spice', {'iovdd': 'vdd', 'iovss': 'vss'}, {})
    t = open(os.path.join(IHP, 'unit_r2.sym')).read()
    open(os.path.join(OUT, 'unit_r2.sym'), 'w').write(t)
    print('wrote unit_r2.sym (IHP, same pins)')
    # the pad cell: the owner's symbol (macros/gf180_cm_io, session g1-pad-devices) with the include of its netlist
    t = open(os.path.join(G.MAC, '..', 'gf180_cm_io', 'schematic', 'xschem', 'gf180_cm_io__asig_out.sym')).read()
    t = t.replace('template="name=x1"\n}', 'template="name=Xpad"\n'
                  'spice_sym_def="tcleval(.include [file normalize [file dirname [abs_sym_path gf180_cm_io__asig_out.sym]]'
                  '/../../../gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice])"\n}', 1)
    assert 'spice_sym_def' in t
    open(os.path.join(OUT, 'gf180_cm_io__asig_out.sym'), 'w').write(t)
    print('wrote gf180_cm_io__asig_out.sym (owner symbol + netlist include)')


def top():
    """The pad (IHP sg13cmos5l_IOPadDiff2Single top sheet: bias tree under the amplifier, amplifier in the middle, output
    stage and Miller / protection branches right, pad on the right edge). gf180: the output stage, its replicas and the
    pad's resistors / diodes are one device cell (gf180_cm_io__asig_out); the enable path (pull-down, level shifter,
    complement, en_delay) is added at the top left."""
    s = Sheet('gf180mcu_IOPadDiff2Single: differential in, single-ended out (pad - vref = (vinp - vinn) / 2), class-AB, gf180mcuD 6 V',
              ['Bias tree Xt (from iref) under the amplifier Xd (MP-DDA, fold, class-AB control); Xd drives the gates a / b of the output fingers in the pad cell Xpad',
               '(gf180_cm_io__asig_out: 10 PMOS fingers on a, 6 NMOS fingers on b, replica legs prep -> dabp / nrep -> dabn, the pad resistors and diodes; vfb = ana).',
               'CMA a -> pa and CMB pb -> b (cap_nmos_06v0_b 20u x 20u): Miller capacitors, each behind a 2 kOhm stage XSPA / XSPB from the pad.',
               'Enable (top left): XPDE1 / XPDE2 pull en_3v3 down (disabled when low or floating; en_3v3_b is not used inside). XI1 / XI2 (glue std_inv_2 on VDD, ground DVSS)',
               'feed level_shift_5v (XM1 .. XM10, 6 V devices) with its inputs SWAPPED (XM8 gate ls_inn, XM1 gate ls_inp): its output is en_b, so the state it powers up in',
               'with VDD off (ls_s1n high) means disabled. XIEP / XIEN (8 / 4 um) make en_hv. XED (en_delay) makes the delayed en_hvd / en_bd for the clamps.',
               'OPEN (owner decision): a weak keeper on ls_s1n (pfet 0.5 / 50 um from DVDD) would also disable the pad on a VDD loss and on the extracted layout',
               '(verification/sim/results/POWERUP_LS.md); it is not in this netlist.',
               SRC % ('gf180mcu_IOPadDiff2Single.spice', 'gf180mcu_IOPadDiff2Single')])
    s.top = -1060
    N, P = 'nfet_06v0', 'pfet_06v0'
    # ---- ports (left column), pad on the right edge
    s.pin('iopin', 60, -1000, 'DVDD', 1)
    s.pin('iopin', 60, -960, 'VDD', 1)
    s.pin('ipin', 60, -800, 'en_3v3')
    s.pin('ipin', 60, -760, 'en_3v3_b')
    s.pin('ipin', 60, -340, 'vinp')
    s.pin('ipin', 60, -320, 'vinn')
    s.pin('ipin', 60, -300, 'vref')
    s.pin('iopin', 60, -170, 'iref', 1)
    s.pin('iopin', 60, 20, 'VSS', 1)
    s.pin('iopin', 60, 60, 'DVSS', 1)
    s.pin('iopin', 2700, -420, 'pad')
    s.w((60, -1000), (2320, -1000), net='DVDD')
    s.w((60, -960), (520, -960), net='VDD')
    s.w((60, 60), (2320, 60), net='DVSS')
    s.w((60, 20), (120, 20), net='VSS')
    s.lab(120, 20, 'VSS', 1)
    # ---- en_3v3 weak pull-down XPDE1 / XPDE2 (diode-connected, in series)
    s.w((60, -800), (200, -800), net='en_3v3')
    s.mos('PDE1', N, 160, -760, W='0.5u', L='50u')
    s.mos('PDE2', N, 160, -620, W='0.5u', L='50u')
    s.w((180, -800), (180, -780), net='en_3v3')
    s.w((140, -760), (140, -780), (180, -780), net='en_3v3')
    s.w((140, -760), (140, -620), net='en_3v3')
    s.w((180, -730), (180, -650), net='pde')
    s.lab(180, -690, 'pde', 0, wire=True)
    s.w((180, -760), (210, -760), (210, -560), net='DVSS')
    s.w((180, -620), (210, -620), net='DVSS')
    s.w((180, -590), (180, -560), (210, -560), net='DVSS')
    s.lab(210, -560, 'DVSS', 1)
    # ---- input inverters (glue std_inv_2 on VDD) and the level shifter (inputs swapped), local DVSS bus at y = -680
    s.w((240, -680), (1470, -680), net='DVSS')
    s.lab(240, -680, 'DVSS', 0)
    s.inst('std_inv_2', 'XI1', 300, -800)
    s.inst('std_inv_2', 'XI2', 560, -800)
    s.w((260, -850), (260, -960), net='VDD')
    s.w((520, -850), (520, -960), net='VDD')
    s.w((260, -750), (260, -680), net='DVSS')
    s.w((520, -750), (520, -680), net='DVSS')
    s.w((400, -800), (460, -800), net='ls_inn')
    s.lab(430, -800, 'ls_inn', 1, wire=True)
    s.w((430, -800), (430, -700), (740, -700), (740, -740), (760, -740), net='ls_inn')
    s.w((660, -800), (700, -800), (700, -660), (1060, -660), (1060, -740), (1020, -740), net='ls_inp')
    s.lab(880, -660, 'ls_inp', 1, wire=True)
    s.mos('M10', P, 820, -880, 0, 1, W='2u', L='0.55u', nf=2)
    s.mos('M9', P, 960, -880, 0, 0, W='2u', L='0.55u', nf=2)
    s.mos('M8', N, 780, -740, 0, 0, W='8u', L='0.7u', nf=2)
    s.mos('M1', N, 1000, -740, 0, 1, W='8u', L='0.7u', nf=2)
    s.w((800, -910), (800, -1000), net='DVDD')
    s.w((800, -880), (770, -880), (770, -1000), net='DVDD')
    s.w((980, -910), (980, -1000), net='DVDD')
    s.w((980, -880), (1010, -880), (1010, -1000), net='DVDD')
    s.w((800, -850), (800, -770), net='ls_net1')
    s.w((980, -850), (980, -770), net='ls_s1n')
    s.lab(800, -800, 'ls_net1', 0, wire=True)
    s.lab(980, -830, 'ls_s1n', 1, wire=True)
    s.w((840, -880), (860, -880), (860, -820), (980, -820), net='ls_s1n')
    s.w((940, -880), (920, -880), (920, -800), (800, -800), net='ls_net1')
    s.w((800, -710), (800, -680), net='DVSS')
    s.w((800, -740), (830, -740), (830, -680), net='DVSS')
    s.w((980, -710), (980, -680), net='DVSS')
    s.w((980, -740), (950, -740), (950, -680), net='DVSS')
    # XM4 / XM3 (s1n -> s2n), XM2 / XM5 (s2n -> en_b), XIEP / XIEN (en_b -> en_hv)
    for (xc, pn, nn, wp, wn, nfp, nfn, g, out) in ((1140, 'M4', 'M3', '4u', '2u', 2, 2, 'ls_s1n', 'ls_s2n'),
                                                   (1280, 'M2', 'M5', '8u', '4u', 4, 4, 'ls_s2n', 'en_b'),
                                                   (1420, 'IEP', 'IEN', '8u', '4u', 4, 4, 'en_b', 'en_hv')):
        s.mos(pn, P, xc, -880, W=wp, L='0.55u', nf=nfp)
        s.mos(nn, N, xc, -740, W=wn, L='0.7u', nf=nfn)
        d = xc + 20
        s.w((d, -910), (d, -1000), net='DVDD')
        s.w((d, -880), (d + 30, -880), (d + 30, -1000), net='DVDD')
        s.w((d, -710), (d, -680), net='DVSS')
        s.w((d, -740), (d + 30, -740), (d + 30, -680), net='DVSS')
        s.w((d, -850), (d, -770), net=out)
        s.w((xc - 20, -880), (xc - 40, -880), (xc - 40, -740), (xc - 20, -740), net=g)
    s.w((980, -790), (1100, -790), net='ls_s1n')
    s.w((1160, -810), (1240, -810), net='ls_s2n')
    s.lab(1200, -810, 'ls_s2n', 1, wire=True)
    s.w((1300, -810), (1380, -810), net='en_b')
    s.lab(1340, -810, 'en_b', 1, wire=True)
    s.w((1440, -810), (1500, -810), net='en_hv')
    s.lab(1500, -810, 'en_hv', 1)
    # ---- en_delay (delayed enables for the clamps), outputs straight into Xd
    s.inst('en_delay', 'XED', 1320, -560)
    s.lab(1220, -570, 'en_b', 0)
    s.lab(1220, -550, 'vbp', 0)
    s.w((1280, -620), (1280, -640), net='DVDD')
    s.lab(1280, -640, 'DVDD', 1)
    s.w((1280, -500), (1280, -480), net='DVSS')
    s.lab(1280, -480, 'DVSS', 1)
    s.w((1420, -570), (1470, -570), (1470, -460), (1520, -460), net='en_hvd')
    s.w((1420, -550), (1450, -550), (1450, -440), (1520, -440), net='en_bd')
    s.lab(1490, -460, 'en_hvd', 1, wire=True)
    s.lab(1490, -440, 'en_bd', 1, wire=True)
    # ---- amplifier Xd (d2s_mpdda_pd)
    s.inst('d2s_mpdda_pd', 'Xd', 1700, -400)
    s.w((60, -340), (1480, -340), (1480, -420), (1520, -420), net='vinp')
    s.w((60, -320), (1490, -320), (1490, -400), (1520, -400), net='vinn')
    s.w((60, -300), (1500, -300), (1500, -360), (1520, -360), net='vref')
    s.lab(1520, -380, 'en_hv', 0)
    s.lab(1520, -340, 'en_b', 0)
    s.w((1600, -500), (1600, -1000), net='DVDD')
    s.w((1820, -500), (1820, -1000), net='DVDD')
    s.w((1580, -300), (1580, -280), net='DVSS')
    s.lab(1580, -280, 'DVSS', 1)
    s.w((1800, -300), (1800, -280), net='DVSS')
    s.lab(1800, -280, 'DVSS', 1)
    # ---- bias tree Xt under Xd, bias lines as a staircase into Xd's bottom pins
    s.inst('bias_tree_pd', 'Xt', 1400, -120)
    s.w((60, -170), (1300, -170), net='iref')
    s.lab(1300, -150, 'en_hv', 0)
    s.lab(1300, -130, 'en_b', 0)
    s.w((1360, -210), (1360, -230), net='DVDD')
    s.lab(1360, -230, 'DVDD', 1)
    s.w((1340, -10), (1340, 60), net='DVSS')
    for y, x, n in ((-170, 1640, 'vbp'), (-150, 1660, 'vbpc'), (-130, 1680, 'vabp'), (-110, 1720, 'vabn'),
                    (-90, 1740, 'vbnc'), (-70, 1760, 'vbn'), (-50, 1700, 'vcn2')):
        s.w((1500, y), (x, y), (x, -300), net=n)
    for y, n in ((-170, 'vbp'), (-150, 'vbpc'), (-130, 'vabp'), (-110, 'vabn'), (-90, 'vbnc'), (-70, 'vbn'), (-50, 'vcn2')):
        s.lab(1560, y, n, 1, wire=True)
    # ---- output stage: the pad cell Xpad; gate buses b (ng*) and a (pg*) on its left
    s.inst('gf180_cm_io__asig_out', 'Xpad', 2300, -400)
    for y in (-540, -520, -480, -460, -440, -420):
        s.w((2160, y), (2120, y), net='b')
    for y in (-400, -380, -360, -320, -300, -280, -260):
        s.w((2160, y), (2120, y), net='a')
    s.w((2120, -760), (2120, -420), net='b')
    s.w((2120, -400), (2120, -40), net='a')
    s.w((1880, -440), (2040, -440), (2040, -330), (2120, -330), net='a')
    s.lab(1960, -440, 'a', 1, wire=True)
    s.w((1880, -360), (2000, -360), (2000, -470), (2120, -470), net='b')
    s.lab(1940, -360, 'b', 1, wire=True)
    s.w((1880, -460), (1920, -460), net='dabp')
    s.lab(1920, -460, 'dabp', 1)
    s.w((1880, -340), (1920, -340), net='dabn')
    s.lab(1920, -340, 'dabn', 1)
    s.w((2160, -500), (2080, -500), net='dabn')
    s.lab(2080, -500, 'dabn', 0)
    s.w((2160, -340), (2080, -340), net='dabp')
    s.lab(2080, -340, 'dabp', 0)
    s.w((1880, -400), (1920, -400), net='ana')
    s.lab(1920, -400, 'ana', 1)
    s.w((2440, -380), (2480, -380), net='ana')
    s.lab(2480, -380, 'ana', 1)
    s.w((2260, -580), (2260, -600), net='DVDD')
    s.lab(2260, -600, 'DVDD', 0)
    s.w((2340, -580), (2340, -600), net='VDD')
    s.lab(2340, -600, 'VDD', 1)
    s.w((2260, -220), (2260, -200), net='DVSS')
    s.lab(2260, -200, 'DVSS', 0)
    s.w((2340, -220), (2340, -200), net='VSS')
    s.lab(2340, -200, 'VSS', 1)
    # ---- pad trunk, Miller capacitors behind their 2 kOhm stages (CMB on b above, CMA on a below)
    s.w((2440, -420), (2500, -420), net='pad')
    s.w((2500, -420), (2700, -420), net='pad')
    s.w((2500, -760), (2500, -40), net='pad')
    s.cap('CMB', 2200, -760, 1, 0, W='20u', L='20u')
    s.w((2120, -760), (2170, -760), net='b')
    s.inst('d2s_sp2k', 'XSPB', 2320, -760, 0, 1)
    s.w((2230, -760), (2240, -760), net='pb')
    s.lab(2240, -760, 'pb', 0, wire=True)
    s.w((2400, -760), (2500, -760), net='pad')
    s.w((2320, -840), (2320, -1000), net='DVDD')
    s.w((2320, -680), (2320, -660), net='DVSS')
    s.lab(2320, -660, 'DVSS', 1)
    s.cap('CMA', 2200, -40, 3, 0, W='20u', L='20u')
    s.w((2120, -40), (2170, -40), net='a')
    s.inst('d2s_sp2k', 'XSPA', 2320, -40, 0, 1)
    s.w((2230, -40), (2240, -40), net='pa')
    s.lab(2240, -40, 'pa', 0, wire=True)
    s.w((2400, -40), (2500, -40), net='pad')
    s.w((2320, -120), (2320, -140), net='DVDD')
    s.lab(2320, -140, 'DVDD', 1)
    s.w((2320, 40), (2320, 60), net='DVSS')
    s.save('gf180mcu_IOPadDiff2Single')


CELLS = {'d2s_sp2k': d2s_sp2k, 'unit_r2': unit_r2, 'en_delay': en_delay, 'bias_tree_pd': bias_tree_pd,
         'd2s_mpdda_pd': d2s_mpdda_pd, 'gf180mcu_IOPadDiff2Single': top}

if __name__ == '__main__':
    if not sys.argv[1:] or 'syms' in sys.argv[1:]:
        write_syms()
    for c in (sys.argv[1:] or list(CELLS)):
        if c != 'syms':
            CELLS[c]()
