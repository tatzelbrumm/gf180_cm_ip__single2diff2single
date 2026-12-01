#!/usr/bin/env python3
"""Operating point of every MOS device (id, vgs, vds, vdsat) at one condition, for DEVICES.md and headroom checks."""
import re, sys, json
import d2s_sim as S

def op_table(vdd=3.3, vref=1.0, mos='typical', temp=27, vd=0.0, p=None):
    deck = S.head(mos, 'typical', temp) + S.bench(vdd, vref, 'ideal', p=p, vd=vd) + """
RL pad vref 1k
.control
op
show m : id vgs vds vdsat gm gds
.endc
.end
"""
    d, out = S.run(deck, 'op')
    devs = {}
    cols = None
    for line in out.splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == 'device':
            cols = t[1:]
            continue
        if cols and t[0] in ('id', 'vgs', 'vds', 'vdsat', 'gm', 'gds') and len(t) == len(cols) + 1:
            for c, v in zip(cols, t[1:]):
                devs.setdefault(c, {})[t[0]] = float(v)
    return devs

if __name__ == '__main__':
    vdd = float(sys.argv[1]) if len(sys.argv) > 1 else 3.3
    t = op_table(vdd=vdd)
    for k in sorted(t):
        v = t[k]
        print('%-28s id %10.3e vgs %7.3f vds %7.3f vdsat %6.3f' % (k, v.get('id', 0), v.get('vgs', 0), v.get('vds', 0), v.get('vdsat', 0)))
