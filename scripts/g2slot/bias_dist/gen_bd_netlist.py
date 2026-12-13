"""Writes macros/bias_dist_pd/netlist/source/bias_dist_pd.spice from bd_def.py (header comments kept from the file)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bd_def as B
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
fn = f'{R}/macros/bias_dist_pd/netlist/source/bias_dist_pd.spice'
old = open(fn).read().split('\n')
head = [l for l in old[:old.index(next(l for l in old if l.startswith('.subckt')))]]
note = '* Back-annotation (l2-slot BACKANNOTATION section 11, 3ae022ef): receiver MN1 / MN2 nf 2, NMOS line end dummies MDA / MDB.'
if note not in head: head.append(note)
L = head + ['.subckt bias_dist_pd ' + ' '.join(B.PORTS)]
L += [f"X{n} {d} {g} {s} {b} {m} W={W} L={Lg} nf={nf}" for (n, m, d, g, s, b, W, Lg, nf) in B.devices()]
L.append('.ends bias_dist_pd')
open(fn, 'w').write('\n'.join(L) + '\n'); print(fn, len(B.devices()), 'devices')
