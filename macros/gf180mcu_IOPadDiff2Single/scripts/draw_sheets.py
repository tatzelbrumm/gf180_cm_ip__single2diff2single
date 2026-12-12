#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Analog-style xschem sheets of gf180mcu_IOPadDiff2Single (drawn wires, skill xschem-analog-schematic).

Placement and signal flow follow the IHP output pad's sheets (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, branch
claude/c4-replica-bias, macros/sg13cmos5l_IOPadDiff2Single/schematic/xschem/ and macros/bias_tree_pd/); devices, sizes
and connections are those of netlist/source/ (the source of truth). Every coordinate is written out here, one function
per cell, so the drawing is reviewable as text; check_sheets.py netlists each sheet back and compares it with the
source device by device. The label-only drafts of gen_sheets.py go to schematic/xschem_draft/.

d2s_mpdda_pd.sch and the block symbols d2s_mpdda_pd / bias_tree_pd / d2s_sp2k / d2s_unit_r2 (IHP unit_r2) are converted from the IHP
files, read from $IHP_SHEETS: git clone https://github.com/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, then
  git show origin/claude/c4-replica-bias:macros/sg13cmos5l_IOPadDiff2Single/schematic/xschem/<f> > $IHP_SHEETS/<f>
for d2s_mpdda_pd.sch / .sym, unit_r2.sym, d2s_sp2k.sym, and macros/bias_tree_pd/schematic/xschem/bias_tree_pd.sym.
The other sheets are written out here in full. The pad cell's symbol and sheet are the owner's (macros/gf180_cm_io,
on the xschemrc path; no local copy, so that both pads resolve the same file in the project top); the top-level symbol, en_delay.sym and std_inv_2.sym stay as gen_sheets.py made them
(the top-level symbol is placed by the testbenches and the CACE templates).

Split (option (c), 2026-12-03): gf180mcu_IOPadDiff2Single is now the PAD PART (padpart()); d2s_slot (top(split=True))
with d2s_amp_slot (d2s_mpdda_pd pruned) is the slot part; d2s_sys joins both. The unsplit pad: cell 'unsplit' (top()),
written to ../schematic/xschem_unsplit/ with its symbol there.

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

    def box(self, x1, y1, x2, y2):
        """A dashed frame (graphics only)."""
        self.o.append('B 4 %d %d %d %d {dash=5 fill=false}' % (x1, y1, x2, y2))

    def inst(self, sym, name, x, y, rot=0, flip=0):
        self.o.append('C {%s.sym} %d %d %d %d {name=%s}' % (sym, x, y, rot, flip, name))

    def save(self, cell, out=None):
        self.top = getattr(self, 'top', 0)
        o = self.o[:6] + ['T {%s} %d %d 0 0 0.45 0.45 {}' % (self.title, 0, self.top - 60 - 25 * len(self.notes))] + \
            ['T {%s} %d %d 0 0 0.25 0.25 {}' % (t, 0, self.top - 40 - 25 * (len(self.notes) - 1 - i)) for i, t in enumerate(self.notes)] + \
            self.o[6:]
        open(os.path.join(out or OUT, cell + '.sch'), 'w').write('\n'.join(o) + '\n')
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


def d2s_unit_r2():
    """Split-tail PMOS pair with the 4-segment ppolyf degeneration (IHP unit_r2: same device places and wires)."""
    s = Sheet('d2s_unit_r2 (IHP: unit_r2): split-tail PMOS pair, ppolyf_u_1k_6p0 degeneration (unit of d2s_mpdda_pd)',
              ['Ta / Tb pfet_06v0 20u / 4u nf 2 (tails, 5 uA each); Ma / Mb pfet_06v0 20u / 1u nf 2 in their own n-wells (bulk = source).',
               'R: 4 x ppolyf_u_1k_6p0 1u x 36.3u in series sa -> n1 -> n2 -> n3 -> sb (rl default; about 155 kOhm), bodies on vss.',
               'gp drains to y, gn drains to x; x and y go to the folding nodes.',
               SRC % ('units.spice', 'd2s_unit_r2')])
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
    s.save('d2s_unit_r2')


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
            sym = {'unit_r2.sym': 'd2s_unit_r2.sym'}.get(sym, sym)
            s.o.append('C {%s} %d %d %d %d {name=%s}' % (sym, x, y, rot, flip, name))


def d2s_mpdda_pd(save=True):
    """MP-DDA front end, fold, mirror, class-AB control, power-down switches (IHP d2s_mpdda_pd, converted: same
    places and wires). gf180 changes: the cascodes NCL / NCA (gate vcn2) in the places of FNL / ABN, which move one row
    down; the clamps on the delayed enables en_hvd / en_bd; no dummies on the sheet (they are layout only)."""
    ports, dl = G.parse('d2s_mpdda_pd.spice', 'd2s_mpdda_pd')
    devs = {d['name']: d for d in dl}
    s = Sheet('d2s_mpdda_pd: MP-DDA (4 x d2s_unit_r2), folded cascode, class-AB drive of the output gates a / b, power down',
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
    if save:
        s.save('d2s_mpdda_pd')
    return s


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
    # the unit: the IHP unit_r2.sym (same pins and order), renamed d2s_unit_r2 so that it does not clash with the input
    # pad's unit_r2 when both pads are in one hierarchy (coordinator / g2-slot, 2026-12-02)
    t = open(os.path.join(IHP, 'unit_r2.sym')).read()
    open(os.path.join(OUT, 'd2s_unit_r2.sym'), 'w').write(t)
    print('wrote d2s_unit_r2.sym (IHP unit_r2.sym, same pins)')
    # the pad cell: the owner's symbol in macros/gf180_cm_io (on the xschemrc path); xschem descends into its sheet



def top(split=False):
    """split=False: the UNSPLIT pad, written to schematic/xschem_unsplit (netlist/source/unsplit/); split=True: the slot
    part d2s_slot (the same drawing without the pad cell and the devices that moved into the pad part; supplies renamed
    DVDD -> vdd, DVSS -> vss, VDD -> vdd3), written to schematic/xschem.

    The pad (IHP sg13cmos5l_IOPadDiff2Single top sheet: bias tree under the amplifier, amplifier in the middle, output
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
               'DECIDED (owner, 2026-12-03): no keepers. Operating rule instead: enable 0 while the supplies change; vdd_3v3 (VDD) on before vdd_5v0 (DVDD), DVDD off before VDD',
               '(verification/sim/results/POWERUP_LS.md: without a keeper ls_s1n can be left undriven when VDD is lost first).',
               SRC % ('unsplit/gf180mcu_IOPadDiff2Single.spice', 'gf180mcu_IOPadDiff2Single')])
    if split:
        s = Sheet('d2s_slot: SLOT PART of the split output pad (option (c)): enable, level shifter, bias tree, en_delay, amplifier d2s_amp_slot',
                  ['Everything of the unsplit pad (schematic/xschem_unsplit) except the pad part: the pad cell, CMA / CMB with XSPA / XSPB, SA SB ABP NCA ABN RP2 RN2 SABP SABN.',
                   'Supplies: vdd / vss = the slot\'s vdd_5v0 / vss_5v0 (DVDD / DVSS in d2s_sys), vdd3 = vdd_3v3 (only XI1 / XI2, on the pad\'s VDD before the split).',
                   'Enable (top left): XPDE1 / XPDE2 pull en_3v3 down (disabled when low or floating; en_3v3_b is a port, not used inside). XI1 / XI2 (std_inv_2) feed the level shifter',
                   '(XM1 .. XM10, inputs SWAPPED: its output is en_b, its power-up state with vdd3 off means disabled). XIEP / XIEN make en_hv; XED (en_delay) makes en_hvd (to the pad part).',
                   'en_bd of XED drives nothing now (the pad part makes its own en_bdp = not en_hvd). No keepers (owner, 2026-12-03): enable 0 while the supplies change,',
                   'vdd_3v3 on before vdd_5v0, vdd_5v0 off before vdd_3v3. Core-edge outputs (right) to the pad part: en_hvd vfb vabp a vcn2 b vabn (vfb comes back from the pad).',
                   SRC % ('d2s_slot.spice', 'd2s_slot')])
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
    s.pin('iopin', 60, 60, 'DVSS', 1)
    s.w((60, -1000), (1600 if split else 2320, -1000), net='DVDD')
    s.w((60, -960), (520, -960), net='VDD')
    s.w((60, 60), (1340 if split else 2320, 60), net='DVSS')
    if not split:
        s.pin('iopin', 60, 20, 'VSS', 1)
        s.pin('iopin', 2700, -420, 'pad')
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
    if split:   # en_hvd to the pad part; en_bd drives nothing (the pad part makes en_bdp)
        s.w((1420, -570), (2100, -570), net='en_hvd')
        s.pin('opin', 2100, -570, 'en_hvd')
        s.w((1420, -550), (1460, -550), net='en_bd')
        s.lab(1460, -550, 'en_bd', 1)
    else:
        s.w((1420, -570), (1470, -570), (1470, -460), (1520, -460), net='en_hvd')
        s.w((1420, -550), (1450, -550), (1450, -440), (1520, -440), net='en_bd')
        s.lab(1490, -460, 'en_hvd', 1, wire=True)
        s.lab(1490, -440, 'en_bd', 1, wire=True)
    # ---- amplifier Xd (d2s_mpdda_pd; split: d2s_amp_slot, the same symbol without the moved devices' pins)
    s.inst('d2s_amp_slot' if split else 'd2s_mpdda_pd', 'Xd', 1700, -400)
    s.w((60, -340), (1480, -340), (1480, -420), (1520, -420), net='vinp')
    s.w((60, -320), (1490, -320), (1490, -400), (1520, -400), net='vinn')
    s.w((60, -300), (1500, -300), (1500, -360), (1520, -360), net='vref')
    s.w((1600, -500), (1600, -1000), net='DVDD')
    s.w((1580, -300), (1580, -280), net='DVSS')
    s.lab(1580, -280, 'DVSS', 1)
    if not split:
        s.lab(1520, -380, 'en_hv', 0)
        s.lab(1520, -340, 'en_b', 0)
        s.w((1820, -500), (1820, -1000), net='DVDD')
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
    if split:   # core-edge outputs to the pad part (right edge); vfb comes back from the pad
        for (x, y, n) in ((1680, -130, 'vabp'), (1720, -110, 'vabn'), (1700, -50, 'vcn2')):
            s.w((x, y), (2100, y), net=n)
            s.pin('opin', 2100, y, n)
        for y, n, k in ((-440, 'a', 'opin'), (-400, 'vfb', 'ipin'), (-360, 'b', 'opin')):
            s.w((1880, y), (2100, y), net=n)
            s.pin(k, 2100, y, n, 1 if k == 'ipin' else 0)
        import re
        ren = {'DVDD': 'vdd', 'DVSS': 'vss', 'VDD': 'vdd3'}
        s.o = [re.sub(r'\blab=(DVDD|DVSS|VDD)(?=[ }])', lambda m: 'lab=' + ren[m.group(1)], l) for l in s.o]
        s.save('d2s_slot')
        return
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
    s.save('gf180mcu_IOPadDiff2Single', UNSPLIT)


# ---------------------------------------------------------------------------------------------------------------------
# The split (option (c), coordinator GO 2026-12-03; docs/migration/l2-output-pad/PARTITION_75UM.md): pad part
# gf180mcu_IOPadDiff2Single (the cell in the 75 um pad frame), slot part d2s_slot (with d2s_amp_slot), wrapper d2s_sys.
# The unsplit pad sheet and symbol are kept in schematic/xschem_unsplit (top(), netlist/source/unsplit/).
UNSPLIT = os.path.join(os.path.dirname(OUT.rstrip('/')), 'xschem_unsplit')
SRC2 = 'Netlist reference: ../../netlist/source/%s (.subckt %s); output stage as in the unsplit sheet (../xschem_unsplit).'
SYMLIB = [OUT, os.path.join(G.MAC, '..', 'gf180_cm_io', 'schematic', 'xschem'),
          os.path.join(os.environ.get('PDK_ROOT', '/foss/pdks'), 'gf180mcuD', 'libs.tech', 'xschem'),
          '/foss/tools/xschem/share/xschem/xschem_library']


def sym_pins(ref):
    """Pin centres of a symbol (by its reference as written in the sheet)."""
    import re
    for d in SYMLIB:
        f = os.path.join(d, ref)
        if os.path.exists(f):
            return [((float(a) + float(c)) / 2, (float(b) + float(e)) / 2)
                    for a, b, c, e in re.findall(r'^B 5 (\S+) (\S+) (\S+) (\S+) \{', open(f).read(), re.M)]
    raise SystemExit('symbol not found: ' + ref)


def place(x0, y0, rot, flip, px, py):
    """xschem's placement of a symbol point: mirror x (flip), then rotate by rot x 90 degrees."""
    if flip:
        px = -px
    rx, ry = [(px, py), (-py, px), (-px, -py), (py, -px)][rot]
    return (round(x0 + rx), round(y0 + ry))


def prune(s, drop_inst, drop_nets):
    """Remove the instances named in drop_inst, the pins / labels of drop_nets, then the wires left dangling: a wire end
    that touches no pin of a remaining device or port, no other wire end and no other wire is cut back to the last point
    where something attaches (removed if nothing does); repeated until stable. Labels left off every wire go too."""
    import re
    head, body = s.o[:6], s.o[6:]
    insts, wires, other = [], [], []
    for l in body:
        m = re.match(r'^C \{([^}]*)\} (\S+) (\S+) (\d) (\d) \{(.*)\}$', l)
        if m:
            props = m.group(6)
            name = re.search(r'name=(\S+)', props).group(1)
            lab = re.search(r'lab=([^ }]+)', props)
            lab = lab.group(1) if lab else None
            if name in drop_inst or (lab is not None and lab in drop_nets):
                continue
            pins = [place(float(m.group(2)), float(m.group(3)), int(m.group(4)), int(m.group(5)), px, py)
                    for px, py in sym_pins(m.group(1))]
            insts.append((l, m.group(1).startswith('devices/lab_'), pins))
            continue
        m = re.match(r'^N (\S+) (\S+) (\S+) (\S+) \{lab=([^}]*)\}$', l)
        if m:
            if m.group(5) in drop_nets:
                continue
            wires.append([(round(float(m.group(1))), round(float(m.group(2)))), (round(float(m.group(3))), round(float(m.group(4)))), m.group(5)])
            continue
        other.append(l)
    anchors = {p for l, islab, pins in insts if not islab for p in pins}

    def on(p, w):   # p strictly inside segment w
        (x1, y1), (x2, y2) = w[0], w[1]
        return (x1 == x2 == p[0] and min(y1, y2) < p[1] < max(y1, y2)) or (y1 == y2 == p[1] and min(x1, x2) < p[0] < max(x1, x2))

    changed = True
    while changed:
        changed = False
        for w in list(wires):
            for k in (0, 1):
                p, q = w[k], w[1 - k]
                others = [v for v in wires if v is not w]
                if p in anchors or any(p in v[:2] or on(p, v) for v in others):
                    continue
                # cut back to the attachment point nearest to p (anchors, other wire ends on w)
                pts = [a for a in anchors if on(a, w)] + [e for v in others for e in v[:2] if on(e, w)]
                if pts:
                    w[k] = min(pts, key=lambda a: abs(a[0] - p[0]) + abs(a[1] - p[1]))
                else:
                    wires.remove(w)
                changed = True
                break
            if changed:
                break
    keep = []
    for l, islab, pins in insts:
        if islab and not any(pins[0] in w[:2] or on(pins[0], w) for w in wires) and pins[0] not in anchors:
            continue
        keep.append(l)
    s.o = head + other + keep + ['N %d %d %d %d {lab=%s}' % (w[0][0], w[0][1], w[1][0], w[1][1], w[2]) for w in wires]
    return s


MOVED = ('SA', 'SB', 'ABP', 'NCA', 'ABN', 'RP2', 'RN2', 'SABP', 'SABN')


def d2s_amp_slot():
    """d2s_mpdda_pd as drawn, without the nine devices that moved into the pad part and their wires (pruned)."""
    s = d2s_mpdda_pd(save=False)
    s.title = 'd2s_amp_slot: the amplifier in the slot (split, option (c)): d2s_mpdda_pd without the devices that moved into the pad part'
    s.notes = ['[1] units A: vinp - vref, B: vref - vinn, C1 = C2: vref - vfb -> with vfb on the pad: pad - vref = (vinp - vinn) / 2.',
               '[2] fold: sinks SX / SY (vbn), cascodes CX / CY (vbnc); CY drives b. [3] mirror PL / PCL -> PR / PCR, PCR drives a (cascode gates vbpc).',
               '[5] FPL / NCL / FNL: the copy of the class-AB control in the mirror input branch (vabp, vcn2, vabn).',
               'Moved into the pad part (gf180mcu_IOPadDiff2Single): ABP NCA ABN (class-AB control between a and b), RP2 RN2 (replica halves), SA SB SABP SABN (clamps).',
               'Placement and wires: those of d2s_mpdda_pd.sch (scripts/draw_sheets.py prune()); a / b / vabp / vabn / vcn2 are ports to the pad part.',
               SRC % ('d2s_slot.spice', 'd2s_amp_slot')]
    prune(s, set(MOVED), {'vddo', 'vsso', 'dabp', 'dabn', 'en_hv', 'en_b', 'en_hvd', 'en_bd', 'nda'})
    s.save('d2s_amp_slot')


def padpart():
    """The pad part: the pad cell with CMA / CMB and their 2 kOhm stages (right, as in the unsplit sheet), the class-AB
    control ABP / NCA / ABN between the gate rails ag (top) and b (bottom), the clamps SA / SB, the replica halves RP2 /
    RN2 with their clamps SABP / SABN (left), and the five ADDED devices (XPIP / XPIN, XPDH1 / XPDH2, XPS)."""
    s = Sheet('gf180mcu_IOPadDiff2Single (split, option (c)): the PAD PART, in the 75 x 350 um pad frame (gf180_cm_io__asig_out)',
              ['Pad cell Xpad (10 PMOS fingers on ag, 6 NMOS fingers on b, replica legs prep -> dabp / nrep -> dabn, pad resistors and diodes; ana = vfb, back to the slot).',
               'CMA ag -> pa and CMB pb -> b (cap_nmos_06v0_b 20u x 20u) behind the 2 kOhm stages XSPA / XSPB. Class-AB control ABP (vabp) / NCA (vcn2) + ABN (vabn) between ag and b;',
               'RP2 / RN2: upper halves of the class-AB diode stacks (on the replica legs). Clamps: SA ag -> DVDD and SABP vabp -> DVDD on en_hvd; SB b -> DVSS and SABN vabn -> DVSS on en_bdp.',
               'ADDED by the split (5 devices; remove them to undo it, G7 alternative): XPIP / XPIN (2 / 1 um) make en_bdp = not en_hvd locally (was en_bd of en_delay);',
               'XPDH1 / XPDH2 (0.5 / 30 um, in series; L 30 so that it fits the pad) pull en_hvd low while the slot is unpowered (enabled: 1.7 / 6.1 uA at 3.0 / 5.5 V, tt 27 C); XPS (40 / 0.7 um as 5 x 8 um, gate en_bdp, body DVDD) passes a (slot) -> ag (OP gates), open when disabled.',
               'Without them: ag = a, SB / SABN gates on en_bd (a port again). scripts/check_split.py: d2s_sys = the unsplit pad + exactly these five.',
               'No keepers (owner, 2026-12-03): enable 0 while the supplies change; vdd_3v3 on before vdd_5v0, vdd_5v0 off before vdd_3v3. Core-edge pins at pad x 26 .. 56 um: en_hvd vfb vabp a vcn2 b vabn.',
               SRC2 % ('gf180mcu_IOPadDiff2Single.spice', 'gf180mcu_IOPadDiff2Single')])
    s.top = -1060
    N, P = 'nfet_06v0', 'pfet_06v0'
    # ---- ports: supplies, the core-edge pins (left, in the pad-edge order), pad (right)
    s.pin('iopin', 60, -1000, 'DVDD', 1)
    s.pin('iopin', 60, -960, 'VDD', 1)
    for y, n in ((-880, 'en_hvd'), (-840, 'vfb'), (-800, 'vabp'), (-760, 'a'), (-720, 'vcn2'), (-680, 'b'), (-640, 'vabn')):
        s.pin('iopin' if n == 'vfb' else 'ipin', 60, y, n, 1 if n == 'vfb' else 0)
    s.pin('iopin', 60, 20, 'VSS', 1)
    s.pin('iopin', 60, 60, 'DVSS', 1)
    s.pin('iopin', 2700, -420, 'pad')
    s.w((60, -1000), (2320, -1000), net='DVDD')
    s.w((60, 60), (2320, 60), net='DVSS')
    s.w((60, -960), (120, -960), net='VDD')
    s.lab(120, -960, 'VDD', 1)
    s.w((60, 20), (120, 20), net='VSS')
    s.lab(120, 20, 'VSS', 1)
    s.w((60, -840), (120, -840), net='vfb')
    s.lab(120, -840, 'vfb', 1)
    s.w((60, -880), (1620, -880), (1620, -830), net='en_hvd')
    s.w((60, -800), (300, -800), (300, -380), (1280, -380), net='vabp')
    s.w((60, -760), (840, -760), (840, -560), (910, -560), net='a')
    s.w((60, -720), (1460, -720), (1460, -460), (1480, -460), net='vcn2')
    s.w((60, -680), (1000, -680), (1000, -200), (2040, -200), (2040, -470), (2120, -470), net='b')
    s.w((60, -640), (260, -640), (260, -320), (1480, -320), net='vabn')
    s.lab(1100, -380, 'vabp', 1, wire=True)
    s.lab(1100, -320, 'vabn', 1, wire=True)
    s.lab(1240, -720, 'vcn2', 1, wire=True)
    s.lab(1200, -200, 'b', 1, wire=True)
    # ---- replica halves and their clamps (left): RP2 / SABP on vabp, RN2 / SABN on vabn
    s.mos('RP2', P, 400, -460, W='6.5u', L='1u')
    s.w((420, -430), (420, -380), net='vabp')
    s.w((380, -460), (360, -460), (360, -410), (420, -410), net='vabp')
    s.w((420, -490), (420, -520), net='dabp')
    s.lab(420, -520, 'dabp', 1)
    s.w((420, -460), (450, -460), (450, -505), (420, -505), net='dabp')
    s.mos('SABP', P, 560, -460, W='1u', L='0.7u')
    s.w((580, -430), (580, -380), net='vabp')
    s.w((580, -490), (580, -520), net='DVDD')
    s.lab(580, -520, 'DVDD', 1)
    s.w((580, -460), (610, -460), (610, -505), (580, -505), net='DVDD')
    s.w((540, -460), (480, -460), (480, -880), net='en_hvd')
    s.mos('RN2', N, 400, -260, W='3.25u', L='1u')
    s.w((420, -290), (420, -320), net='vabn')
    s.w((380, -260), (360, -260), (360, -305), (420, -305), net='vabn')
    s.w((420, -230), (420, -200), net='dabn')
    s.lab(420, -200, 'dabn', 1)
    s.w((420, -260), (450, -260), net='DVSS')
    s.lab(450, -260, 'DVSS', 1)
    s.mos('SABN', N, 560, -260, W='1u', L='0.7u')
    s.w((580, -290), (580, -320), net='vabn')
    s.w((580, -230), (580, -200), (610, -200), net='DVSS')
    s.w((580, -260), (610, -260), (610, -200), net='DVSS')
    s.lab(610, -200, 'DVSS', 1)
    s.w((540, -260), (480, -260), (480, -140), net='en_bdp')
    # ---- ADDED: XPIP / XPIN (en_bdp = not en_hvd), XPS (a -> ag, gate en_bdp), XPDH1 / XPDH2 (pull-down on en_hvd)
    s.box(690, -670, 990, -470)
    s.text('ADDED', 880, -662, 0.3)
    s.mos('PIP', P, 760, -600, W='2u', L='0.7u')
    s.mos('PIN', N, 760, -480, W='1u', L='0.7u')
    s.w((780, -630), (780, -660), net='DVDD')
    s.lab(780, -660, 'DVDD', 1)
    s.w((780, -600), (810, -600), (810, -650), (780, -650), net='DVDD')
    s.w((780, -450), (780, -420), net='DVSS')
    s.lab(780, -420, 'DVSS', 1)
    s.w((780, -480), (810, -480), (810, -430), (780, -430), net='DVSS')
    s.w((740, -600), (720, -600), (720, -480), (740, -480), net='en_hvd')
    s.w((720, -880), (720, -600), net='en_hvd')
    s.w((780, -570), (780, -510), net='en_bdp')
    s.w((780, -540), (860, -540), (860, -140), net='en_bdp')
    s.lab(860, -260, 'en_bdp', 1, wire=True)
    s.w((860, -500), (940, -500), (940, -520), net='en_bdp')
    s.w((480, -140), (1680, -140), net='en_bdp')
    s.mos('PS', P, 940, -540, rot=1, flip=1, W='40u', L='0.7u', nf=5)   # 5 x 8u (was 8u: Zout_1k, zout_xps.md)
    s.w((940, -560), (940, -580), (970, -580), (970, -620), net='DVDD')
    s.lab(970, -620, 'DVDD', 1)
    s.box(1530, -860, 1700, -600)
    s.text('ADDED', 1540, -910, 0.3)
    s.mos('PDH1', N, 1600, -800, W='0.5u', L='30u')   # L 30, not 50: fits the 75 um pad (l2-output-pad FLOORPLAN_SPLIT.md)
    s.mos('PDH2', N, 1600, -680, W='0.5u', L='30u')
    s.w((1580, -800), (1560, -800), (1560, -850), (1620, -850), net='en_hvd')
    s.w((1580, -680), (1560, -680), (1560, -800), net='en_hvd')
    s.w((1620, -770), (1620, -710), net='pdh')
    s.lab(1620, -740, 'pdh', 1, wire=True)
    s.w((1620, -650), (1620, -620), (1650, -620), net='DVSS')
    s.w((1620, -800), (1650, -800), (1650, -620), net='DVSS')
    s.w((1620, -680), (1650, -680), net='DVSS')
    s.lab(1650, -620, 'DVSS', 1)
    # ---- class-AB control and clamps between the gate rails ag (y -560) and b (y -200)
    s.w((970, -560), (2060, -560), (2060, -310), (2120, -310), net='ag')
    s.lab(1200, -560, 'ag', 1, wire=True)
    s.mos('SA', P, 1100, -640, W='2u', L='0.7u')
    s.w((1120, -610), (1120, -560), net='ag')
    s.w((1120, -670), (1120, -700), net='DVDD')
    s.lab(1120, -700, 'DVDD', 1)
    s.w((1120, -640), (1150, -640), (1150, -690), (1120, -690), net='DVDD')
    s.w((1080, -640), (1060, -640), (1060, -880), net='en_hvd')
    s.mos('ABP', P, 1300, -380, W='8u', L='1u')
    s.w((1320, -410), (1320, -560), net='ag')
    s.w((1320, -380), (1350, -380), (1350, -470), (1320, -470), net='ag')
    s.w((1320, -350), (1320, -200), net='b')
    s.mos('NCA', N, 1500, -460, W='8u', L='1u')
    s.w((1520, -490), (1520, -560), net='ag')
    s.w((1520, -430), (1520, -350), net='nda')
    s.lab(1520, -390, 'nda', 1, wire=True)
    s.w((1520, -460), (1550, -460), net='DVSS')
    s.lab(1550, -460, 'DVSS', 1)
    s.mos('ABN', N, 1500, -320, W='4u', L='1u')
    s.w((1520, -290), (1520, -200), net='b')
    s.w((1520, -320), (1550, -320), net='DVSS')
    s.lab(1550, -320, 'DVSS', 1)
    s.mos('SB', N, 1700, -140, W='2u', L='0.7u')
    s.w((1720, -170), (1720, -200), net='b')
    s.w((1720, -110), (1720, 60), net='DVSS')
    s.w((1720, -140), (1750, -140), (1750, -90), (1720, -90), net='DVSS')
    # ---- output stage: the pad cell Xpad; gate buses b (ng*) and ag (pg*) on its left (as in the unsplit sheet)
    s.inst('gf180_cm_io__asig_out', 'Xpad', 2300, -400)
    for y in (-540, -520, -480, -460, -440, -420):
        s.w((2160, y), (2120, y), net='b')
    for y in (-400, -380, -360, -320, -300, -280, -260):
        s.w((2160, y), (2120, y), net='ag')
    s.w((2120, -760), (2120, -420), net='b')
    s.w((2120, -400), (2120, -40), net='ag')
    s.w((2160, -500), (2080, -500), net='dabn')
    s.lab(2080, -500, 'dabn', 0)
    s.w((2160, -340), (2080, -340), net='dabp')
    s.lab(2080, -340, 'dabp', 0)
    s.w((2440, -380), (2480, -380), net='vfb')
    s.lab(2480, -380, 'vfb', 1)
    s.w((2260, -580), (2260, -600), net='DVDD')
    s.lab(2260, -600, 'DVDD', 0)
    s.w((2340, -580), (2340, -600), net='VDD')
    s.lab(2340, -600, 'VDD', 1)
    s.w((2260, -220), (2260, -200), net='DVSS')
    s.lab(2260, -200, 'DVSS', 0)
    s.w((2340, -220), (2340, -200), net='VSS')
    s.lab(2340, -200, 'VSS', 1)
    # ---- pad trunk, Miller capacitors behind their 2 kOhm stages (CMB on b above, CMA on ag below)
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
    s.w((2120, -40), (2170, -40), net='ag')
    s.inst('d2s_sp2k', 'XSPA', 2320, -40, 0, 1)
    s.w((2230, -40), (2240, -40), net='pa')
    s.lab(2240, -40, 'pa', 0, wire=True)
    s.w((2400, -40), (2500, -40), net='pad')
    s.w((2320, -120), (2320, -140), net='DVDD')
    s.lab(2320, -140, 'DVDD', 1)
    s.w((2320, 40), (2320, 60), net='DVSS')
    s.save('gf180mcu_IOPadDiff2Single')


def d2s_slot():
    top(split=True)


def d2s_sys():
    """The wrapper: slot part Xslot (left) and pad part Xpad (right), the seven core-edge nets straight across; the 11
    pins of the unsplit pad (the deck DUT)."""
    s = Sheet('d2s_sys: the split output pad = slot part d2s_slot (Xslot) + pad part gf180mcu_IOPadDiff2Single (Xpad), the 11 pins of the unsplit pad',
              ['For simulation and the deck only (the project top places the two parts itself: Xpad in the pad frame, Xslot = XD2S in slot_16).',
               'Pins as the unsplit gf180mcu_IOPadDiff2Single (same symbol geometry): DVDD / DVSS = vdd_5v0 / vss_5v0 (slot vdd / vss), VDD = vdd_3v3 (slot vdd3), en_3v3 / en_3v3_b as in the deck.',
               'scripts/check_split.py --sheet: flattened d2s_sys = the unsplit pad + the five devices the split adds (XPIP XPIN XPDH1 XPDH2 XPS in Xpad).',
               SRC2 % ('d2s_sys.spice', 'd2s_sys')])
    s.top = -400
    s.inst('d2s_slot', 'Xslot', 400, 0)
    s.inst('gf180mcu_IOPadDiff2Single', 'Xpad', 840, 0, 0, 0)
    for i, n in enumerate(('en_hvd', 'vfb', 'vabp', 'a', 'vcn2', 'b', 'vabn')):
        y = -120 + 40 * i
        s.w((580, y), (660, y), net=n)
        s.lab(620, y, n, 1, wire=True)
    for i, n in enumerate(('vinp', 'vinn', 'vref', 'iref', 'en_3v3', 'en_3v3_b')):
        y = -100 + 40 * i
        s.pin('ipin' if n != 'iref' else 'iopin', 60, y, n, 0 if n != 'iref' else 1)
        s.w((60, y), (220, y), net=n)
    s.pin('iopin', 60, -300, 'DVDD', 1)
    s.pin('iopin', 60, -260, 'VDD', 1)
    s.pin('iopin', 60, 260, 'DVSS', 1)
    s.pin('iopin', 60, 300, 'VSS', 1)
    s.pin('iopin', 1160, 0, 'pad')
    s.w((60, -300), (800, -300), (800, -180), net='DVDD')
    s.w((360, -300), (360, -180), net='DVDD')
    s.w((60, -260), (440, -260), (440, -180), net='VDD')
    s.w((440, -260), (880, -260), (880, -180), net='VDD')
    s.w((60, 260), (800, 260), (800, 180), net='DVSS')
    s.w((360, 260), (360, 180), net='DVSS')
    s.w((60, 300), (880, 300), (880, 180), net='VSS')
    s.w((1020, 0), (1160, 0), net='pad')
    s.save('d2s_sys')


def box_sym(cell, fn, box, pins, notes=()):
    """A block symbol: pins (name -> (x, y, dir)) on the box edges, written in the .subckt port order of fn."""
    import re
    ports, _ = G.parse(fn, cell)
    assert sorted(ports) == sorted(pins), (cell, sorted(ports), sorted(pins))
    x0, y0, x1, y1 = box
    o = ['v {xschem version=3.4.5 file_version=1.2}', 'G {}', 'K {type=subcircuit', 'format="@name @pinlist @symname"',
         'template="name=x1"', '}', 'V {}', 'S {}', 'E {}',
         'P 4 5 %d %d %d %d %d %d %d %d %d %d {}' % (x0, y0, x1, y0, x1, y1, x0, y1, x0, y0),
         'T {@symname} %d %d 0 0 0.25 0.25 {}' % (x0, y0 - 50), 'T {@name} %d %d 0 0 0.3 0.3 {}' % (x0, y0 - 80)]
    for i, t in enumerate(notes):   # in the middle band, clear of the pin labels
        o.append('T {%s} %d %d 0 0 0.2 0.2 {}' % (t, x0 + 70, -40 + 20 * i))
    for n in ports:
        x, y, d = pins[n]
        if x < x0:
            o += ['L 4 %d %d %d %d {}' % (x, y, x0, y), 'T {%s} %d %d 0 0 0.2 0.2 {}' % (n, x0 + 5, y - 7)]
        elif x > x1:
            o += ['L 4 %d %d %d %d {}' % (x1, y, x, y), 'T {%s} %d %d 0 1 0.2 0.2 {}' % (n, x1 - 5, y - 7)]
        elif y < y0:
            o += ['L 4 %d %d %d %d {}' % (x, y, x, y0), 'T {%s} %d %d 0 0 0.2 0.2 {}' % (n, x - 10, y0 + 4)]
        else:
            o += ['L 4 %d %d %d %d {}' % (x, y1, x, y), 'T {%s} %d %d 0 0 0.2 0.2 {}' % (n, x - 10, y1 - 20)]
        o.append('B 5 %g %g %g %g {name=%s dir=%s}' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, n, d))
    open(os.path.join(OUT, cell + '.sym'), 'w').write('\n'.join(o) + '\n')
    print('wrote', cell + '.sym')


CORE = ('en_hvd', 'vfb', 'vabp', 'a', 'vcn2', 'b', 'vabn')


def split_syms():
    """Symbols of the split: pad part (core-edge pins left in the pad-edge order, pad right), d2s_slot (core-edge pins
    right, at the same heights, so that d2s_sys wires them straight), d2s_amp_slot (d2s_mpdda_pd.sym without the moved
    devices' pins), d2s_sys (the unsplit pad's symbol, same pins and places, so a testbench only renames the symbol)."""
    import re
    cdir = {'en_hvd': 'in', 'vfb': 'out', 'vabp': 'in', 'a': 'in', 'vcn2': 'in', 'b': 'in', 'vabn': 'in'}
    pins = {n: (-180, -120 + 40 * i, cdir[n]) for i, n in enumerate(CORE)}
    pins.update(DVDD=(-40, -180, 'inout'), VDD=(40, -180, 'inout'), DVSS=(-40, 180, 'inout'), VSS=(40, 180, 'inout'),
                pad=(180, 0, 'inout'))
    box_sym('gf180mcu_IOPadDiff2Single', 'gf180mcu_IOPadDiff2Single.spice', (-160, -160, 160, 160), pins,
            ['pad part (split, (c))', 'output stage, CMA / CMB,', 'class-AB control, clamps,', '+ 5 ADDED'])
    sdir = {'en_hvd': 'out', 'vfb': 'in', 'vabp': 'out', 'a': 'out', 'vcn2': 'out', 'b': 'out', 'vabn': 'out'}
    pins = {n: (180, -120 + 40 * i, sdir[n]) for i, n in enumerate(CORE)}
    for i, n in enumerate(('vinp', 'vinn', 'vref', 'iref', 'en_3v3', 'en_3v3_b')):
        pins[n] = (-180, -100 + 40 * i, 'inout' if n == 'iref' else 'in')
    pins.update(vdd=(-40, -180, 'inout'), vdd3=(40, -180, 'inout'), vss=(-40, 180, 'inout'))
    box_sym('d2s_slot', 'd2s_slot.spice', (-160, -160, 160, 160), pins,
            ['slot part (split, (c))', 'enable, level shifter,', 'bias, en_delay,', 'amplifier'])
    # d2s_amp_slot: d2s_mpdda_pd.sym minus the pins of the moved devices
    gone = ('vddo', 'vsso', 'dabp', 'dabn', 'en_hv', 'en_b', 'en_hvd', 'en_bd')
    t = open(os.path.join(OUT, 'd2s_mpdda_pd.sym')).read().splitlines()
    ctr = {}
    for l in t:
        m = re.match(r'^B 5 (\S+) (\S+) (\S+) (\S+) \{name=(\S+)', l)
        if m:
            ctr[m.group(5)] = ((float(m.group(1)) + float(m.group(3))) / 2, (float(m.group(2)) + float(m.group(4))) / 2)
    dead = {ctr[n] for n in gone}
    out = []
    for l in t:
        m = re.match(r'^L 4 (\S+) (\S+) (\S+) (\S+)', l)
        if m and {(float(m.group(1)), float(m.group(2))), (float(m.group(3)), float(m.group(4)))} & dead:
            continue
        if re.match(r'^B 5 .*name=(%s) ' % '|'.join(gone), l) or re.match(r'^T \{(%s)\}' % '|'.join(gone), l):
            continue
        if l.startswith('A 4 -165 -40 '):   # the bubble of en_bd
            continue
        out.append(l.replace('gates a / b of the output devices; vfb = the pad', 'a / b to the pad part; vfb = the pad'))
    ports, _ = G.parse('d2s_slot.spice', 'd2s_amp_slot')
    bl = {re.search(r'name=(\S+)', l).group(1): l for l in out if l.startswith('B 5')}
    assert sorted(bl) == sorted(ports), (sorted(bl), sorted(ports))
    rest = [l for l in out if not l.startswith('B 5')]
    open(os.path.join(OUT, 'd2s_amp_slot.sym'), 'w').write('\n'.join(rest + [bl[p] for p in ports]) + '\n')
    print('wrote d2s_amp_slot.sym')
    # d2s_sys: the unsplit pad's symbol (same 11 pins, same places)
    t = open(os.path.join(UNSPLIT, 'gf180mcu_IOPadDiff2Single.sym')).read()
    ports, _ = G.parse('d2s_sys.spice', 'd2s_sys')
    assert re.findall(r'^B 5 .*?name=(\S+)', t, re.M) == ports
    open(os.path.join(OUT, 'd2s_sys.sym'), 'w').write(t)
    print('wrote d2s_sys.sym (the unsplit symbol, same pins)')


CELLS = {'d2s_sp2k': d2s_sp2k, 'd2s_unit_r2': d2s_unit_r2, 'en_delay': en_delay, 'bias_tree_pd': bias_tree_pd,
         'd2s_mpdda_pd': d2s_mpdda_pd, 'unsplit': top, 'd2s_amp_slot': d2s_amp_slot, 'd2s_slot': d2s_slot,
         'gf180mcu_IOPadDiff2Single': padpart, 'd2s_sys': d2s_sys}

if __name__ == '__main__':
    if not sys.argv[1:] or 'syms' in sys.argv[1:]:
        write_syms()
        split_syms()
    for c in (sys.argv[1:] or list(CELLS)):
        if c != 'syms':
            CELLS[c]()
