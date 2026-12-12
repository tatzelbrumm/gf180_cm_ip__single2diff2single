#!/usr/bin/env python3
"""Write docs/migration/g2-output-pad/DEVICES.md: every device of gf180mcu_IOPadDiff2Single with type, W, L, fingers,
current (tt, 27 C, DVDD 3.3 V and 5.5 V, vref 1.0 V, vd = 0, 1 kOhm to vref) and matching group.
Sizes are read from the source netlists (defaults of the subckt parameters), currents from dump_op.op_table."""
import os, re, sys
import dump_op, d2s_sim as S

ROOT = os.path.abspath(os.path.join(S.MAC, '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'migration', 'g2-output-pad', 'DEVICES.md')

def params(text, sub):
    m = re.search(r'\.subckt %s [^\n]*(\n\+[^\n]*)*' % sub, text)
    p = {}
    for k, v in re.findall(r'(\w+)=([^\s]+)', m.group(0)):
        p[k] = v
    return p

def ev(expr, p):
    expr = expr.strip('{}')
    def num(s):
        s = s.strip()
        mul = {'u': 1e-6, 'n': 1e-9, 'p': 1e-12, 'k': 1e3, 'm': 1e-3}
        if s[-1] in mul:
            return float(s[:-1]) * mul[s[-1]]
        return float(s)
    for k, v in p.items():
        expr = re.sub(r'\b%s\b' % k, repr(num(v)), expr)
    try:
        return eval(expr, {}, {})
    except Exception:
        return num(expr)

def devices(fn, sub, prefix):
    t = open(os.path.join(S.SRC, fn)).read()
    p = params(t, sub)
    body = re.search(r'\.subckt %s .*?\n(.*?)\.ends' % sub, t, re.S).group(1)
    rows = []
    for line in body.splitlines():
        if not line.startswith('X') and not line.startswith('D'):
            continue
        tok = line.split()
        name = tok[0]
        kv = dict(re.findall(r'(\w+)=(\{[^}]*\}|\S+)', line))
        model = [x for x in tok[1:] if '=' not in x][-1]
        nets = [x for x in tok[1:] if '=' not in x][:-1]
        w = kv.get('w') or kv.get('r_width') or kv.get('c_width') or kv.get('area')
        l = kv.get('l') or kv.get('r_length') or kv.get('c_length') or kv.get('pj')
        nf = kv.get('nf', '1')
        rows.append((prefix + name, model, nets, ev(w, p) if w else None, ev(l, p) if l else None, int(ev(nf, p))))
    return rows

GROUPS = [
    (r'X[ABC12]*\.XM[ab]', 'G1 input pairs: all 16 devices of the 4 units match (common centroid per unit pair, A/B/C1/C2)'),
    (r'X[ABC12]*\.XT[ab]', 'G2 unit tails: all 8 match each other and BP, PBN, PABN, PBNC, PCN2 (vbp mirror)'),
    (r'X[ABC12]*\.XR[0-3]', 'G3 unit resistors: all 16 segments match (ppolyf_u_1k_6p0, 1u wide)'),
    (r'XS[XY]$', 'G4 fold sinks SX = SY; mirror of BN, NBP...'),
    (r'XC[XY]$', 'G5 fold cascodes CX = CY'),
    (r'XP[LR]$', 'G6 PMOS mirror PL = PR'),
    (r'XPC[LR]$', 'G7 mirror cascodes PCL = PCR'),
    (r'X(ABP|RP2|FPL)$', 'G8 class-AB P: ABP ~ RP2 (translinear loop with OP / RP1); FPL copy'),
    (r'X(ABN|RN2|FNL)$', 'G9 class-AB N: ABN ~ RN2 (translinear loop with ON / RN1); FNL copy'),
    (r'XNC[AL]$', 'G10 cascodes NCA = NCL'),
    (r'Xpad$', 'G11 / G12 output block of the pad (gf180_cm_io__asig_out): OP 10 PMOS fingers + replica PMOS leg 2 (5 : 1), ON 6 NMOS fingers + replica NMOS leg 1 (3 : 1)'),
    (r'X(NI|NBP|NBPC|NABP|BN)$', 'G13 NMOS mirror of iref (NI, NBP, NBPC, NABP) and BN'),
    (r'XCM[AB]$', 'G14 Miller capacitors CMA = CMB'),
]

def group(full):
    short = full.split('.', 1)[1] if '.' in full else full
    for rx, g in GROUPS:
        if re.search(rx, short):
            return g.split(' ')[0]
    return ''

def main():
    rows = []
    rows += devices('unsplit/gf180mcu_IOPadDiff2Single.spice', 'gf180mcu_IOPadDiff2Single', '')
    rows = [r for r in rows if not r[1] in ('d2s_mpdda_pd', 'bias_tree_pd', 'gf180_cm_io__asig_out', 'd2s_sp2k', 'ls_ideal', 'en_delay')]
    rows += devices('d2s_mpdda_pd.spice', 'd2s_mpdda_pd', 'Xd.')
    for u in ('XA', 'XB', 'XC1', 'XC2'):
        rows += devices('units.spice', 'd2s_unit_r2', 'Xd.%s.' % u)
    rows += devices('bias_tree_pd.spice', 'bias_tree_pd', 'Xt.')
    rows += devices('unsplit/gf180mcu_IOPadDiff2Single.spice', 'en_delay', 'XED.')
    rows += devices('unsplit/gf180mcu_IOPadDiff2Single.spice', 'd2s_sp2k', 'XSPA.')
    rows += devices('unsplit/gf180mcu_IOPadDiff2Single.spice', 'd2s_sp2k', 'XSPB.')
    op3 = dump_op.op_table(vdd=3.3)
    op5 = dump_op.op_table(vdd=5.5)
    def cur(op, name):
        key = 'm.x1.' + name.lower() + '.m0'
        v = op.get(key)
        return v
    NF = ['xmn0', 'xmn1', 'xmn4', 'xmn5', 'xmn6', 'xmn7']
    def fmtI(op, fings):
        def get(f):
            k = ('m.x1.xpad.%s.m0' % f)[:20]
            return [v for kk, v in op.items() if kk.startswith(k)][0]
        return '%.3g' % (1e6 * sum(abs(get(f)['id']) for f in fings))
    lines = []
    for name, model, nets, w, l, nf in rows:
        o3, o5 = cur(op3, name), cur(op5, name)
        def fmt(x, s=1e6):
            return '%.3g' % (x * s) if x is not None else ''
        i3 = fmt(abs(o3['id'])) if o3 else ''
        i5 = fmt(abs(o5['id'])) if o5 else ''
        vds = ('%.2f / %.2f' % (abs(o3['vds']), abs(o5['vds']))) if o3 and o5 else ''
        if model.startswith('ppolyf') or model.startswith('cap_'):
            ws, ls = fmt(w), fmt(l)
        elif model.startswith('diode'):
            ws, ls = 'area %.3g um2' % (w * 1e12), 'pj %.3g um' % (l * 1e6)
        else:
            ws, ls = fmt(w), fmt(l)
        lines.append('| %s | %s | %s | %s | %s | %d | %s | %s | %s | %s |' % (
            name, model, ' '.join(nets), ws, ls, nf, i3, i5, vds, group(name)))
    hdr = open(os.path.join(S.MAC, 'scripts', 'DEVICES_head.md')).read()
    with open(OUT, 'w') as f:
        f.write(hdr)
        f.write('| instance | model | nets | W (um) | L (um) | nf | I 3.3 V (uA) | I 5.5 V (uA) | \\|Vds\\| 3.3 / 5.5 V | match |\n')
        f.write('|---|---|---|---:|---:|---:|---:|---:|---:|---|\n')
        f.write('\n'.join(lines) + '\n')
        f.write('| Xpad | gf180_cm_io__asig_out | pad ana b b dabn b b b b a a a dabp a a a a DVDD DVSS VDD VSS | 37 / 60 | 0.8 / 0.7 | 8 + 12 fingers | '
                'ON %s, RN1 %s | ON %s, RN1 %s | | G11 / G12 |\n' % (
                    fmtI(op3, NF), fmtI(op3, ['xmnrep1_0', 'xmnrep1_1']), fmtI(op5, NF), fmtI(op5, ['xmnrep1_0', 'xmnrep1_1'])))
        tail = os.path.join(S.MAC, 'scripts', 'DEVICES_tail.md')
        if os.path.exists(tail):
            f.write('\n' + open(tail).read())
        f.write('\n## Matching groups\n\n')
        for rx, g in GROUPS:
            f.write('- %s\n' % g)
    print('wrote', OUT, len(lines), 'devices')

if __name__ == '__main__':
    main()
