# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Draw the block diagram of slot 16 as delivered (both pads split: pad part in the pad, amplifier block in the slot).

    python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py [out.svg]

Connections follow docs/migration/g2-slot/INTERFACE.md (sections 1, 2, 4), docs/migration/g2-slot/CONTROL_PINLIST.md
and macros/slot_16/netlist/source/slot_16.spice on branch migration. Default output: slot16_block_diagram.svg here.
"""
import os
import sys

W, H = 1180, 640
SIG, BIAS, CTRL, BUS, TXT = '#1f5fbf', '#c25e00', '#7b3fa0', '#666666', '#222222'
o = []


def box(x, y, w, h, lines, fill='#f7f7f7', stroke='#444', size=13):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
    for i, t in enumerate(lines):
        o.append(f'<text x="{x + 8}" y="{y + 19 + i * (size + 4)}" font-size="{size + (1 if i == 0 else 0)}" '
                 f'font-weight="{"bold" if i == 0 else "normal"}" fill="{TXT}">{t}</text>')


def line(pts, c, w=2.0, dash=None, arrow=True):
    d = ' '.join(f'{"M" if i == 0 else "L"}{x},{y}' for i, (x, y) in enumerate(pts))
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"'
             + (f' stroke-dasharray="{dash}"' if dash else '') + (f' marker-end="url(#m{c[1:]})"' if arrow else '') + '/>')


def text(x, y, t, c=TXT, size=12, anchor='start', style='normal'):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-style="{style}">{t}</text>')


def region(x, y, w, h, label):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#999" stroke-width="1.2" stroke-dasharray="6 4"/>')
    text(x + 6, y + 16, label, '#555', 13, style='italic')


# regions
region(10, 30, 250, 590, 'pad frame (pad ring DVDD = vdd5v0)')
region(280, 30, 890, 590, 'slot_16, 1274.27 x 412.71 um (vdd_5v0, vdd_3v3)')

# pads
box(25, 70, 220, 200, ['input pad part', 'gf180mcu_IOPadSingle2Diff', '75 x 350 um, at s16_an[0]', 'pad cell, CDM block,',
                       'input pairs (4 PMOS units)', 'degeneration resistors', 'edge: outn outp vref vbp', 'vcm x y'],
    fill='#e8f0fb')
box(25, 380, 220, 200, ['output pad part', 'gf180mcu_IOPadDiff2Single', '75 x 350 um, at s16_an[1]', 'pad cell output devices,',
                        'Miller caps, class-AB stage,', 'clamps, pass switch XPS', 'edge: en_hvd vfb vabp a', 'vcn2 b vabn'],
    fill='#e8f0fb')
text(135, 290, 'pad s16_an[0]: single-ended in', SIG, 12, 'middle')
text(135, 600, 'pad s16_an[1]: single-ended out', SIG, 12, 'middle')

# slot blocks
box(300, 70, 210, 120, ['s2d_slot (112 x 133 um)', 'folded-cascode sinks,', 'loads, CMFB, enable', 'gain 2: outp - outn =', '2 (pad - vref)'], fill='#eef6ee')
box(300, 400, 210, 140, ['d2s_slot (155 x 135 um)', 'matched-pair front end,', 'folded cascode, bias tree,', 'en_delay', 'gain 1/2: pad = vcm +', '(vinp - vinn) / 2'], fill='#eef6ee')
box(560, 230, 200, 120, ['switch matrix', '10 transmission gates', 'direct / swap / mon / feed', 'analog_bus0/1 via 50 kOhm'], fill='#f2f2f2')
box(820, 70, 160, 90, ['Oguey-Aebischer', 'reference (primary)', 'about 5 uA'], fill='#fff1e0')
box(1000, 70, 150, 90, ['bandgap core', '(fallback; also', 'sets vcm)'], fill='#fff1e0')
box(820, 210, 330, 80, ['bias distribution bias_dist_pd', '5 uA legs: s2d_slot, d2s_slot, replica'], fill='#fff1e0')
box(820, 340, 330, 90, ['replica bias pad_ref_rb', 'vref = replica of the S2D fold node', 'vcm = I_BG x R, buffered (about 1.10 V)'], fill='#fff1e0')
box(820, 470, 330, 110, ['control s16_ctrl / s16_mode', 'enable, key dig_in[3]=1 / dig_in[4]=0,', 'mode bits dig_in[0,1,2,5],', 'reference select dig_in[6]; 3.3 V logic,', '5 V level shifters (level_shift_5v)'], fill='#f3eaf8')

# signal paths
line([(245, 120), (300, 120)], SIG)          # x, y into s2d_slot
text(252, 112, 'x, y', SIG, 11)
line([(300, 160), (245, 160)], SIG)
text(250, 175, '3 nets', SIG, 11)
line([(510, 130), (650, 130), (650, 230)], SIG)
text(520, 122, 'outp, outn', SIG, 11)
line([(650, 350), (650, 470), (510, 470)], SIG)
text(520, 462, 'vinp, vinn', SIG, 11)
line([(300, 450), (245, 450)], SIG)
text(250, 442, '6 nets', SIG, 11)
line([(245, 520), (300, 520)], SIG)
text(250, 512, 'vfb', SIG, 11)
# bias
line([(900, 160), (900, 210)], BIAS)
line([(1075, 160), (1075, 210)], BIAS)
line([(985, 290), (985, 340)], BIAS)
line([(820, 250), (560, 200), (510, 175)], BIAS, dash='5 3')
line([(820, 270), (600, 380), (510, 420)], BIAS, dash='5 3')
text(690, 196, 'iref legs (5 uA)', BIAS, 11)
line([(820, 390), (780, 390), (780, 600), (265, 600), (265, 200), (245, 200)], BIAS)
text(612, 595, 'vcm, vref to the input pad; vcm also to d2s_slot', BIAS, 11)
# control
line([(820, 525), (560, 525), (510, 525)], CTRL, dash='3 3')
text(600, 518, 'en_3v3, en_hvd', CTRL, 11)
line([(820, 500), (700, 380), (700, 350)], CTRL, dash='3 3')
text(706, 410, 'mode', CTRL, 11)
# buses
text(560, 372, 'analog_bus0/1', BUS, 11)
text(662, 386, 'mon / feed', BUS, 11)
text(1000, 620, 'analog_bus2 = vcm, analog_bus3 = vref (via 50 kOhm)', BUS, 11, 'middle')

head = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'font-family="DejaVu Sans, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/><defs>']
for c in (SIG, BIAS, CTRL, BUS):
    head.append(f'<marker id="m{c[1:]}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
                f'<path d="M0,0 L8,4 L0,8 z" fill="{c}"/></marker>')
head.append('</defs>')
text(10, 20, 'Slot 16 as delivered: blue signal, orange bias, violet control (blocks and nets per INTERFACE.md, slot_16.spice)', TXT, 13)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slot16_block_diagram.svg')
open(out, 'w').write('\n'.join(head + o + ['</svg>']))
print('wrote', out)
