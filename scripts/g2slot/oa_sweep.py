"""Oguey-Aebischer core oa_core_pd: iout over the joint corners (transient start-up, then the settled value)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck, joint_corners
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
NET = ROOT + "/macros/oa_core_pd/netlist/source/oa_core_pd.spice"

def deck(corner, temp, vdd, params="", tstop=100e-6):
    return header(corner, temp=temp) + f""".include {NET}
Vdd vdd 0 PWL(0 0 5u {vdd})
Ven en 0 PWL(0 0 5u {vdd})
Venb en_b 0 0
Vam iout nd 0
XND nd nd 0 0 nfet_06v0 W=10u L=4u nf=1
X1 vdd 0 iout en en_b oa_core_pd {params}
.control
tran 0.2u {tstop}
meas tran iout avg i(vam) from={tstop*0.8} to={tstop}
meas tran idd avg i(vdd) from={tstop*0.8} to={tstop}
meas tran vnd avg v(nd) from={tstop*0.8} to={tstop}
meas tran t90 when i(vam)=4.5e-6 cross=1
echo MEAS iout $&iout
echo MEAS idd $&idd
echo MEAS vnd $&vnd
echo MEAS t90 $&t90
.endc
.end
"""

if __name__ == "__main__":
    params = sys.argv[1] if len(sys.argv) > 1 else ""
    rows = []
    for c, t, v in joint_corners():
        vals, out = run_deck(deck(c, t, v, params))
        rows.append(dict(corner=c, temp=t, vdd=v, iout=vals.get("iout"), idd=-vals.get("idd", 0), vnd=vals.get("vnd"), t90=vals.get("t90")))
        r = rows[-1]
        print(f"{c:8s} {t:5d} {v:4.1f}  iout={r['iout']*1e6 if r['iout'] is not None else float('nan'):7.3f} uA  idd={r['idd']*1e6:7.2f} uA  vnd={r['vnd']}  t90={r['t90']}", flush=True)
    io = [r["iout"] for r in rows if r["iout"]]
    print("IOUT min %.3f max %.3f uA" % (min(io)*1e6, max(io)*1e6))
    if len(sys.argv) > 2:
        json.dump(rows, open(sys.argv[2], "w"), indent=1)
