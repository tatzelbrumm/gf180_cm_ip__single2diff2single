#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Carry a drawn IHP sheet of the sg13cmos5l input pad over to gf180mcuD (one-off port; the result is then edited
as the drawn sheet, not regenerated).

    python3 -I scripts/port_ihp_sheet.py <template.sch> <cell>

Template: tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, branch claude/c5-slot7-schematics (commit 2c1903e),
macros/sg13cmos5l_IOPadSingle2Diff/schematic/xschem/<cell>.sch. Writes schematic/xschem/<cell>.sch.
Keeps positions, wires, ports and labels; replaces each IHP MOS (sg13_hv_nmos / sg13_hv_pmos) by the gf180mcuD device
of the same name in netlist/source (symbol, sizes); devices the source does not have are removed with the wires and
labels that touch only them; per-cell patches (PATCH) add what the IHP sheet does not have. The FET symbols of both
PDKs have the same pin geometry (D / S at (20, -+30), G at (-20, 0), B at (20, 0)), so the wires land on the same pins.
Check with scripts/check_xschem.py.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_xschem as G
import draw_xschem as D

IHP_FET = {'sg13cmos5l_pr/sg13_hv_nmos.sym': 'n', 'sg13cmos5l_pr/sg13_hv_pmos.sym': 'p'}
FET_PINS = {'n': [('D', 20, -30), ('G', -20, 0), ('S', 20, 30), ('B', 20, 0)],
            'p': [('S', 20, -30), ('G', -20, 0), ('D', 20, 30), ('B', 20, 0)]}


def elements(text):
    """split a .sch into elements (C items can span lines)"""
    out, cur, depth = [], '', 0
    for line in text.splitlines(keepends=True):
        cur += line
        depth += line.count('{') - line.count('}')
        if depth <= 0:
            out.append(cur)
            cur, depth = '', 0
    return out


def port(template, cell):
    subs = G.parse()
    devs = {d[0]: d for d in subs[cell]['devs']}
    els = elements(open(template).read())
    keep, removed_pins = [], []
    for e in els:
        m = re.match(r'C \{([^}]*)\} ([-\d.]+) ([-\d.]+) (\d) (\d) \{(.*)\}\s*$', e, re.S)
        if m and m.group(1) in IHP_FET:
            sym, x, y, rot, flip, props = m.groups()
            x, y, rot, flip = float(x), float(y), int(rot), int(flip)
            name = re.search(r'name=(\S+)', props).group(1)
            d = devs.get('X' + name)
            if d is None or d[1].startswith('cap_'):
                for pn, dx, dy in FET_PINS[IHP_FET[sym]]:
                    if d is not None and pn == 'G':
                        continue          # MOS capacitor: the gate wire stays (the cap's G pin goes there)
                    ox, oy = G.xform(dx, dy, rot, flip)
                    removed_pins.append((x + ox, y + oy))
                print('removed', name, '(not a MOS in the source)' if d else '(not in the source)')
                continue
            gsym, _, gprops = G.pdk_symbol(d)
            keep.append(f'C {{{gsym}}} {fmt(x)} {fmt(y)} {rot} {flip} {{name={name} {gprops}}}\n')
            continue
        keep.append(e)
    # drop wires and labels that touch a removed pin (and the wires chained only to them)
    rm = set(removed_pins)
    changed = True
    while changed:
        changed = False
        ends = {}
        for e in keep:
            w = re.match(r'N ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) ', e)
            if w:
                a = (float(w.group(1)), float(w.group(2))); b = (float(w.group(3)), float(w.group(4)))
                ends[a] = ends.get(a, 0) + 1; ends[b] = ends.get(b, 0) + 1
        nk = []
        for e in keep:
            w = re.match(r'N ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) ', e)
            l = re.match(r'C \{devices/lab_(pin|wire)\.sym\} ([-\d.]+) ([-\d.]+) ', e)
            if w:
                a = (float(w.group(1)), float(w.group(2))); b = (float(w.group(3)), float(w.group(4)))
                if a in rm or b in rm:
                    rm |= {p for p in (a, b) if ends.get(p, 0) <= 1}   # follow the dangling end
                    changed = True
                    continue
            if l and (float(l.group(2)), float(l.group(3))) in rm:
                changed = True
                continue
            nk.append(e)
        keep = nk
    return keep


def fmt(v):
    return str(int(v)) if v == int(v) else str(v)


# ---------------------------------------------------------------- per-cell patches
def patch_s2d_mpdda(keep, subs):
    s = D.Sheet('s2d_mpdda', subs)
    # texts: replace the IHP notes
    keep = [e for e in keep if not e.startswith('T ')]
    # leftovers of the removed IHP devices: the load dummies' vdd riser and label, the MOS caps' S / D stubs
    drop = ('N 2760 -970 2760 -1060 ', 'C {devices/lab_pin.sym} 2760 -1060 ', 'N 2780 -180 2780 -100 ',
            'N 2740 -180 2740 -100 ')
    keep = [e for e in keep if not e.startswith(drop)]
    s.text('s2d_mpdda: pad input -> fully differential, voutp - voutn = 2 (vin - vref), (voutp + voutn)/2 = vcm',
           60, -1280, 0.5)
    s.text('signal units A1 = A2 (vin, vref), F1 (vcm, vfbp), F2 (vfbn, vcm); CMFB units M1 (vfbp, vcm), '
           'M2 (vfbn, vcm); all unit_r2: x += f(gp - gn)', 60, -1220, 0.3)
    s.text('tie vfbp to voutp and vfbn to voutn; they are pins only so that the loops can be broken in simulation. '
           'CLP / CLN: built-in minimum load (cap_nmos_06v0 10 x 10 um).', 60, -1180, 0.3)
    s.text('sinks SX / SY: 5 fingers of 6u / 6u (BN is 6u / 6u), SXC / SYC: 3 fingers; loads LP / LN mirror the CMFB '
           'diode D 1:1; MDS1 / MDS2: the 19 dummy fingers of the sink array (layout back-annotation, l2-input-pad)',
           60, -40, 0.25)
    s.text('drawn after the IHP sheet macros/sg13cmos5l_IOPadSingle2Diff/schematic/xschem/s2d_mpdda.sch '
           '(tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single 2c1903e); netlist: ../../netlist/source/s2d_mpdda.spice',
           60, -10, 0.2)
    s.text('SPDX-FileCopyrightText: 2026 Christoph Maier   SPDX-License-Identifier: Apache-2.0', 60, 20, 0.2)
    # load capacitors: cap_nmos_06v0, gate (top) where the IHP MOS gate was, body (bottom) to the vss rail
    s.dev('XCLP', 2700, -190); s.dev('XCLN', 2820, -190)
    s.w('vss', 'XCLP.B', (2700, -100)); s.w('vss', 'XCLN.B', (2820, -100))
    # sink dummies MDS1 / MDS2 right of the caps: D = S = B = vss, gate on vbn
    for nm, x in [('XMDS1', 2960), ('XMDS2', 3120)]:
        s.dev(nm, x, -160)
        s.w('vss', nm + '.S', (x + 20, -100)); s.w('vss', nm + '.B', (x + 40, -160))
        s.w('vss', nm + '.D', (x + 40, -190), (x + 40, -100))
        s.w('vbn', nm + '.G', (x - 40, -160), (x - 40, -250))
    s.w('vbn', (2480, -220), (2600, -220), (2600, -250), (3080, -250)); s.w('vss', (2480, -100), (3160, -100))
    return keep + s.o


def patch_s2d_mpdda_pd(keep, subs):
    s = D.Sheet('s2d_mpdda_pd', subs)
    keep = [e.replace('{name=xs}', '{name=Xs}') for e in keep if not e.startswith('T ')]
    # the IHP dummy block right of x = 1150 (dashed box, rhigh dummies, labels): nothing of it exists here
    def right_of(e, x0=1150):
        m = (re.match(r'C \{[^}]*\} (\S+) ', e) or re.match(r'N (\S+) \S+ (\S+) ', e)
             or re.match(r'[BL] \d+ (\S+) ', e) or re.match(r'P \d+ \d+ (\S+) ', e) or re.match(r'T \{.*?\} (\S+) ', e, re.S))
        return bool(m) and all(float(v) >= x0 for v in m.groups())
    keep = [e for e in keep if not right_of(e)]
    # TPN / TNN: the IHP sheet has drain and source the other way round than its netlist; mirror them vertically
    keep = [re.sub(r'^(C \{symbols/nfet_06v0.sym\} \S+ \S+) 0 0 (\{name=T[PN]N )', r'\1 2 1 \2', e) for e in keep]
    s.text('s2d_mpdda_pd: s2d_mpdda with a fail-safe enable (en_3v3 active high; en_3v3_b = en_b from s2d_en)', 0, -760, 0.4)
    s.text('Disabled: TPN / TPP and TNN / TNP tie voutp and voutn to vcm; s2d_bias_tree switches off every tail, sink, '
           'cascode and the CMFB diode.', 0, -710, 0.25)
    s.text('Enabled: the four switches are off; s2d_mpdda unchanged. vin, vref, vcm drive gates only. '
           'Source: ../../netlist/source/s2d_pd.spice', 0, -680, 0.25)
    s.text('drawn after the IHP sheet s2d_mpdda_pd.sch (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single 2c1903e); '
           'the IHP dummies (MDT, MDTL, MDPC, MDSK, ...) have no counterpart here', 80, -95, 0.2)
    s.text('SPDX-FileCopyrightText: 2026 Christoph Maier   SPDX-License-Identifier: Apache-2.0', 80, -75, 0.2)
    return keep + s.o


PATCH = {'s2d_mpdda': patch_s2d_mpdda, 's2d_mpdda_pd': patch_s2d_mpdda_pd}

if __name__ == '__main__':
    tpl, cell = sys.argv[1], sys.argv[2]
    subs = G.parse()
    keep = port(tpl, cell)
    if cell in PATCH:
        keep = PATCH[cell](keep, subs)
    open(os.path.join(D.OUT, cell + '.sch'), 'w').write(''.join(keep))
    print('wrote', os.path.join(D.OUT, cell + '.sch'))
