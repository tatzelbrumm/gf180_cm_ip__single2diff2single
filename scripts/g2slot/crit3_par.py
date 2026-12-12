"""crit3.py's own loop with the decks in parallel (G2_JOBS, default 1; G2_TIMEOUT as simlib): the same combinations in
the same order, the same print line and the same json as crit3.py. Used for results/slot_modes_split/crit3_split.* (2026-12-03).
Usage: cd scripts/g2slot; G2_TIMEOUT=3000 G2_JOBS=4 python3 crit3_par.py <json> > <txt>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crit3
from simlib import run_deck
from concurrent.futures import ThreadPoolExecutor
combos = [(p, n, vf) for p in (1, 0) for n in crit3.NETS
          for vf in ((-0.5, 3.3, 5.5) if n.startswith(('bus', 'vcm_n', 'vref_n')) else (-0.5, 5.5))]
with ThreadPoolExecutor(int(os.environ.get("G2_JOBS", "1"))) as ex:
    res = list(ex.map(lambda c: run_deck(crit3.deck(c[1], c[2], c[0])), combos))
rows = []
for (powered, net, vf), (vals, out) in zip(combos, res):
    i = -vals.get("ifrc", float("nan"))
    r = dict(net=net, vforce=vf, powered=powered, i_into_slot=i, i5=-vals.get("i5", float("nan")), i3=-vals.get("i3", float("nan")))
    rows.append(r)
    print(f"{'on ' if powered else 'off'} {net:7s} {vf:+.1f} V: into slot {i*1e3:+8.4f} mA  I5 {r['i5']*1e6:+9.2f} uA  I3 {r['i3']*1e6:+8.2f} uA", flush=True)
json.dump(rows, open(sys.argv[1], "w"), indent=1)
