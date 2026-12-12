#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Identity check of the split output pad: flattened d2s_sys == the unsplit pad, device by device, plus exactly the five
devices the split adds (option (c), docs/migration/l2-output-pad/PARTITION_75UM.md).

    python3 -I scripts/check_split.py [--sheet]

Reference: netlist/source/unsplit/gf180mcu_IOPadDiff2Single.spice with units.spice, bias_tree_pd.spice and
d2s_mpdda_pd.spice (today's pad before the split). Candidate: d2s_sys from netlist/source (d2s_sys.spice, d2s_slot.spice,
the pad part gf180mcu_IOPadDiff2Single.spice and the same leaf cells); with --sheet also xschem's netlist of the drawn
sheet schematic/xschem/d2s_sys.sch (hierarchical, every sub-sheet netlisted by xschem).

Both are flattened to primitive devices; the pad cell gf180_cm_io__asig_out and the glue std_inv_2 count as leaf
devices. Every reference device is mapped to its candidate by instance path (MAP below); per device the model, the sizes
(w, l, nf, r_width, r_length, c_width, c_length, area, pj, m) and the nets are compared, the nets through ONE net map that
must be a bijection with the 11 ports mapped to themselves. Two identifications are declared, nothing else:
  ag  == a        the pass switch XPS splits today's net a into a (slot side) and ag (the OP gates, pad side);
  en_bdp == en_bd  SB / SABN now take the pad part's local en_bdp instead of en_delay's en_bd.
The candidate devices left over must be exactly ADDED. Exit status 0 only if everything matches. Standard library only.
"""
import os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
SRC = os.path.join(MAC, 'netlist', 'source')
SCH = os.path.join(MAC, 'schematic', 'xschem')
LEAF = {'gf180_cm_io__asig_out', 'std_inv_2'}
PRIM = re.compile(r'^(nfet|pfet|ppolyf|cap_|diode_)')
SIZE = ('w', 'l', 'nf', 'r_width', 'r_length', 'c_width', 'c_length', 'area', 'pj', 'm')
MOVED = ('XSA', 'XSB', 'XABP', 'XNCA', 'XABN', 'XRP2', 'XRN2', 'XSABP', 'XSABN')
MAP = [(r'^Xd\.(%s)$' % '|'.join(MOVED), r'Xpad.\1'),        # class-AB control, replica halves, clamps -> pad part
       (r'^Xd\.', 'Xslot.Xd.'),                                # the rest of the amplifier -> d2s_amp_slot
       (r'^(Xt|XED)\.', r'Xslot.\1.'),                         # bias tree, en_delay
       (r'^(XI1|XI2|XM\d+|XIEP|XIEN|XPDE\d)$', r'Xslot.\1'),   # level shifter, complement, pull-down on en_3v3
       (r'^(Xpad|XCMA|XCMB)$', r'Xpad.\1'), (r'^(XSPA|XSPB)\.', r'Xpad.\1.')]
ADDED = {'Xpad.XPIP', 'Xpad.XPIN', 'Xpad.XPDH1', 'Xpad.XPDH2', 'Xpad.XPS'}
IDENT = {'Xpad.ag': 'a', 'Xpad.en_bdp': 'Xslot.en_bd'}
PORTS = 'DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b'.split()
UNIT = {'f': 1e-15, 'p': 1e-12, 'n': 1e-9, 'u': 1e-6, 'm': 1e-3, 'k': 1e3, 'meg': 1e6}


def num(s, env=None):
    s = s.strip().strip("'\"{}")
    for k, v in (env or {}).items():
        s = re.sub(r'\b%s\b' % re.escape(k), '(%r)' % v, s)
    s = re.sub(r'(\d+(?:\.\d*)?(?:[eE][-+]?\d+)?)(meg|[fpnumk])\b', lambda m: '(%s*%r)' % (m.group(1), UNIT[m.group(2).lower()]), s)
    return float(eval(s, {'__builtins__': {}}, {}))


def read(paths):
    """{subckt: (ports, defaults, [(name, nets, model, params)])}"""
    cells = {}
    for p in paths:
        t = re.sub(r'\n\+', ' ', open(p).read())
        for m in re.finditer(r'^\.subckt\s+(\S+)(.*?)$(.*?)^\.ends', t, re.M | re.S | re.I):
            head = m.group(2).split()
            ports = [h for h in head if '=' not in h]
            dflt = dict(kv.split('=', 1) for kv in head if '=' in kv)
            insts = []
            for ln in m.group(3).splitlines():
                ln = ln.strip()
                if not ln or ln[0] in '*.':
                    continue
                kv = dict((k.lower(), v) for k, v in re.findall(r'(\w+)\s*=\s*(\'[^\']*\'|"[^"]*"|\{[^}]*\}|\S+)', ln))
                toks = re.sub(r'(\w+)\s*=\s*(\'[^\']*\'|"[^"]*"|\{[^}]*\}|\S+)', ' ', ln).split()
                insts.append((toks[0], toks[1:-1], toks[-1], kv))
            cells[m.group(1)] = (ports, dflt, insts)
    return cells


def flatten(cells, top):
    """[(path, model, [global nets], {size: value})]; nets are 'path.local' or a top port / top-level name"""
    out = []

    def walk(cell, pfx, netmap, env):
        ports, dflt, insts = cells[cell]
        e = {k: num(v, env) for k, v in dflt.items()}
        e.update(env)
        g = lambda n: netmap.get(n, (pfx + n) if pfx else n)  # noqa: E731
        for name, nets, model, kv in insts:
            path = pfx + name
            if model in cells and model not in LEAF:
                sub_ports = cells[model][0]
                senv = {k: num(v, e) for k, v in kv.items() if k not in ('m',)}
                walk(model, path + '.', {sp: g(n) for sp, n in zip(sub_ports, nets)}, senv)
            else:
                sz = {}
                for k in SIZE:
                    if k in kv:
                        try:
                            sz[k] = num(kv[k], e)
                        except Exception:  # noqa: BLE001
                            sz[k] = kv[k]
                out.append((path, model, [g(n) for n in nets], sz))

    walk(top, '', {p: p for p in cells[top][0]}, {})
    return out


def xschem_netlist(sch):
    out = tempfile.mkdtemp()
    d = os.path.dirname(sch)
    env = dict(os.environ, PWD=d)
    subprocess.run(['xschem', '--rcfile', os.path.join(d, 'xschemrc'), '-n', '-s', '-q', '-x', '--no_x', '--tcl',
                    'set top_is_subckt 1', '-o', out, sch], cwd=d, env=env, capture_output=True, text=True, timeout=300)
    f = os.path.join(out, os.path.basename(sch)[:-4] + '.spice')
    txt = open(f).read()
    if 'IS MISSING' in txt:
        raise SystemExit('missing symbol in ' + sch)
    return f


def mapped(path):
    for a, b in MAP:
        if re.search(a, path):
            return re.sub(a, b, path)
    return None


def canon_size(model, sz):
    s = dict(sz)
    if model.startswith('diode_') and 'area' not in s and 'r_w' in s:
        pass
    return {k: (round(v, 15) if isinstance(v, float) else v) for k, v in s.items()}


def compare(ref, cand, label):
    bad = []
    cand_by = {p: (m, n, s) for p, m, n, s in cand}
    ident = lambda n: IDENT.get(n, n)  # noqa: E731
    nmap, rmap = {p: p for p in PORTS}, {p: p for p in PORTS}
    used = set()
    for path, model, nets, sz in ref:
        cp = mapped(path)
        if cp is None or cp not in cand_by:
            bad.append(f'{path}: no candidate (mapped {cp})')
            continue
        used.add(cp)
        cm, cn, cs = cand_by[cp]
        if cm != model:
            bad.append(f'{path} -> {cp}: model {model} vs {cm}')
        for k in set(sz) | set(cs):
            a, b = sz.get(k, 1.0 if k in ('m', 'nf') else None), cs.get(k, 1.0 if k in ('m', 'nf') else None)
            if isinstance(a, float) and isinstance(b, float):
                if abs(a - b) > 1e-9 * max(abs(a), abs(b), 1e-15):
                    bad.append(f'{path} -> {cp}: {k} {a} vs {b}')
            elif a != b:
                bad.append(f'{path} -> {cp}: {k} {a} vs {b}')
        if len(nets) != len(cn):
            bad.append(f'{path}: {len(nets)} vs {len(cn)} terminals')
            continue
        for r, c in zip(nets, cn):
            c = ident(c)
            if nmap.setdefault(r, c) != c or rmap.setdefault(c, r) != r:
                bad.append(f'{path} -> {cp}: net {r} -> {c}, already {nmap[r]} / {rmap.get(c)}')
    left = {p for p, *_ in cand} - used
    if left != ADDED:
        bad.append(f'left-over candidate devices {sorted(left)} != ADDED {sorted(ADDED)}')
    print(f'{label}: reference {len(ref)} devices, candidate {len(cand)} devices ({len(cand) - len(ADDED)} mapped 1:1 + '
          f'{len(ADDED)} ADDED: {" ".join(sorted(ADDED))}), nets mapped {len(nmap)}; MISMATCHES {len(bad)}')
    for b in bad[:30]:
        print('   ', b)
    return len(bad)


def main():
    common = [os.path.join(SRC, f) for f in ('units.spice', 'bias_tree_pd.spice')]
    ref = flatten(read(common + [os.path.join(SRC, 'd2s_mpdda_pd.spice'),
                                 os.path.join(SRC, 'unsplit', 'gf180mcu_IOPadDiff2Single.spice')]), 'gf180mcu_IOPadDiff2Single')
    cand = flatten(read(common + [os.path.join(SRC, f) for f in ('gf180mcu_IOPadDiff2Single.spice', 'd2s_slot.spice',
                                                                 'd2s_sys.spice')]), 'd2s_sys')
    n = compare(ref, cand, 'source: d2s_sys vs unsplit gf180mcu_IOPadDiff2Single')
    if '--sheet' in sys.argv:
        net = xschem_netlist(os.path.join(SCH, 'd2s_sys.sch'))
        cs = read([net])
        n += compare(ref, flatten(cs, 'd2s_sys'), 'sheet: xschem netlist of schematic/xschem/d2s_sys.sch vs unsplit')
    print('TOTAL MISMATCHES', n)
    sys.exit(1 if n else 0)


if __name__ == '__main__':
    main()
