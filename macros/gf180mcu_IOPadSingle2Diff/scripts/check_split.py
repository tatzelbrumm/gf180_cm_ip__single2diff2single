#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Identity check of the split input pad: flattened s2d_sys == the unsplit amplifier, device by device.

    python3 -I scripts/check_split.py [--sheet]

Reference: netlist/source/unsplit/gf180mcu_IOPadSingle2Diff.spice with s2d_units / s2d_mpdda / s2d_pd / s2d_pad_in
(today's amplifier before the split). Candidate: s2d_sys from netlist/source (s2d_sys.spice, s2d_slot.spice, the pad
part gf180mcu_IOPadSingle2Diff.spice and the same leaf cells); with --sheet also xschem's netlist of the drawn sheet
schematic/xschem/s2d_sys.sch (hierarchical, every sub-sheet netlisted by xschem).
Both are flattened to primitive devices (the pad cell gf180_cm_io__asig_in counts as one leaf device). Each reference
device is mapped to its candidate by instance path (Xa.Xs.XA1 / XM1 -> Xpad.XA1 / XM1, Xa.Xs.<dev> -> Xslot.<dev>,
Xa.XT.. -> Xslot.XT.., Xe / Xt -> Xslot.Xe / Xslot.Xt, Xp / Rsub -> Xpad.Xp / Xpad.Rsub); per device the model, the
sizes (as scripts/check_xschem.py) and the nets are compared, the nets through one net map that must be a bijection
with the 12 ports mapped to themselves. Exit status 0 only if everything matches. Pure Python standard library.
"""
import os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_xschem as G
import check_xschem as C

SRC = G.SRC
LEAF = {'gf180_cm_io__asig_in'}
COMMON = ['s2d_units.spice', 's2d_mpdda.spice', 's2d_pd.spice', 's2d_pad_in.spice']
MAP = [(r'^Xa\.Xs\.(X[AFM][12])\.', r'Xpad.\1.'),   # XM1 XM2 in the pad part since 13 Dec
       (r'^Xa\.Xs\.', 'Xslot.'), (r'^Xa\.(XT..)$', r'Xslot.\1'),
       (r'^Xe\.', 'Xslot.Xe.'), (r'^Xt\.', 'Xslot.Xt.'), (r'^Xp\.', 'Xpad.Xp.'), (r'^Xp$', 'Xpad.Xp'),
       (r'^Rsub$', 'Xpad.Rsub')]


def flatten(subs, cell, prefix='', netmap=None, out=None):
    out = [] if out is None else out
    c = subs[cell]
    netmap = netmap or {p: p for p in c['pins']}
    for name, model, nets, p in c['devs']:
        gnets = [netmap.get(n, prefix + n) for n in nets]
        path = prefix + name
        if model in subs and model not in LEAF:
            sub = subs[model]
            flatten(subs, model, path + '.', dict(zip(sub['pins'], gnets)), out)
        else:
            out.append((path, model, gnets, p))
    return out


def ref_path(path):
    for a, b in MAP:
        if re.search(a, path):
            return re.sub(a, b, path)
    return None


def compare(ref, cand, ports):
    errs, nmap, back = [], {}, {}
    R = {ref_path(d[0]): d for d in ref}
    if None in R:
        errs.append(f'reference device without a mapping: {R[None][0]}')
    K = {d[0]: d for d in cand}
    for k in sorted(set(R) - set(K) - {None}):
        errs.append(f'{R[k][0]} -> {k}: missing in the split')
    for k in sorted(set(K) - set(R)):
        errs.append(f'{k}: in the split only')
    for k in sorted(set(R) & set(K)):
        r, c = R[k], K[k]
        if r[1].lower() != c[1].lower():
            errs.append(f'{k}: model {r[1]} / {c[1]}')
        pr, pc = C.norm_params(r), C.norm_params(c)
        for key in sorted(set(pr) | set(pc)):
            a, b = pr.get(key), pc.get(key)
            if isinstance(a, float) and isinstance(b, float):
                if abs(a - b) > 1e-9 * max(abs(a), abs(b), 1e-18):
                    errs.append(f'{k}: {key} {a} / {b}')
            elif a != b:
                errs.append(f'{k}: {key} {a} / {b}')
        if len(r[2]) != len(c[2]):
            errs.append(f'{k}: {len(r[2])} / {len(c[2])} terminals')
            continue
        for a, b in zip(r[2], c[2]):
            a, b = a.lower(), b.lower()
            if nmap.setdefault(a, b) != b:
                errs.append(f'{k}: net {a} maps to {nmap[a]} and {b}')
            if back.setdefault(b, a) != a:
                errs.append(f'{k}: split net {b} comes from {back[b]} and {a}')
    for p in ports:
        if nmap.get(p.lower(), p.lower()) != p.lower():
            errs.append(f'port {p} maps to {nmap[p.lower()]}')
    return errs, len(R), len(nmap)


def parse_file(path):
    return G.parse([os.path.basename(path)], os.path.dirname(path))


def main():
    sheet = '--sheet' in sys.argv[1:]
    ref_subs = G.parse(COMMON + ['unsplit/gf180mcu_IOPadSingle2Diff.spice'], SRC)
    ref = flatten(ref_subs, 'gf180mcu_IOPadSingle2Diff')
    ports = ref_subs['gf180mcu_IOPadSingle2Diff']['pins']
    cands = [('source netlists', G.parse(COMMON + ['gf180mcu_IOPadSingle2Diff.spice', 's2d_slot.spice',
                                                      's2d_sys.spice'], SRC))]
    if sheet:
        d = tempfile.mkdtemp(prefix='check_split_')
        out, msg = C.netlist(os.path.join(G.MACRO, 'schematic', 'xschem'), 's2d_sys', d)
        if out is None:
            print('FAIL sheet: ' + msg)
            return 1
        txt = open(out).read()
        if 'IS MISSING' in txt:
            print('FAIL sheet: netlist contains IS MISSING')
            return 1
        cands.append((f'sheet schematic/xschem/s2d_sys.sch ({msg.split(";")[0]}; {out})', parse_file(out)))
    bad = 0
    for label, subs in cands:
        if subs['s2d_sys']['pins'] != ports:
            print(f'FAIL {label}: s2d_sys ports {subs["s2d_sys"]["pins"]} / {ports}')
            bad += 1
            continue
        errs, n, nn = compare(ref, flatten(subs, 's2d_sys'), ports)
        print(f'{"PASS" if not errs else "FAIL"} {label}: {n} devices, {nn} nets, '
              f'{len(errs)} mismatch(es) against the unsplit amplifier')
        for e in errs[:40]:
            print('    ' + e)
        bad += bool(errs)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
