"""oa_core_pd + bias_dist_pd (OA selected, BG legs off): the four output currents over the joint corners, loads = NMOS diodes (pad iref)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck, joint_corners
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))

def deck(corner, temp, vdd, tstop=100e-6, extra="", ref="oa", res=None):
    core = ("XC vdd 0 vpg vpc en en_b oa_core_pd\nXD vdd 0 vpg vpc vdd vdd o0 o1 o2 ov z z z z vdd bias_dist_pd\n" if ref == "oa" else
            "XC vdd 0 vpg vpc en en_b bg_core_pd\nXD vdd 0 vdd vdd vpg vpc o0 o1 o2 ov z z z vdd z bias_dist_pd\n")
    return header(corner, res=res, temp=temp) + f""".include {ROOT}/macros/oa_core_pd/netlist/source/oa_core_pd.spice
.include {ROOT}/macros/bg_core_pd/netlist/source/bg_core_pd.spice
.include {ROOT}/macros/bias_dist_pd/netlist/source/bias_dist_pd.spice
Vdd vdd 0 PWL(0 0 5u {vdd})
Ven en 0 PWL(0 0 5u {vdd})
Venb en_b 0 0
Vz z 0 0
{core}XLV ov ov 0 0 nfet_06v0 W=10u L=4u nf=1
""" + "".join(f"Vam{j} o{j} n{j} 0\nXL{j} n{j} n{j} 0 0 nfet_06v0 W=10u L=4u nf=1\n" for j in range(3)) + extra + f"""
.control
tran 0.2u {tstop}
""" + "".join(f"meas tran i{j} avg i(vam{j}) from={tstop*0.8} to={tstop}\necho MEAS i{j} $&i{j}\n" for j in range(3)) + f"""meas tran idd avg i(vdd) from={tstop*0.8} to={tstop}
echo MEAS idd $&idd
.endc
.end
"""

if __name__ == "__main__":
    ref = sys.argv[2] if len(sys.argv) > 2 else "oa"
    rows = []
    for c, t, v in joint_corners():
        vals, _ = run_deck(deck(c, t, v, ref=ref))
        r = dict(corner=c, temp=t, vdd=v, **{k: vals.get(k) for k in ["i0", "i1", "i2"]}, idd=-vals["idd"])
        rows.append(r)
        print(f"{c:8s} {t:5d} {v:4.1f} i0={r['i0']*1e6:6.3f} i1={r['i1']*1e6:6.3f} i2={r['i2']*1e6:6.3f} idd={r['idd']*1e6:6.2f}uA", flush=True)
    io = [r["i1"] for r in rows]
    print("I1 min %.3f max %.3f uA" % (min(io)*1e6, max(io)*1e6))
    # supply dependence per (corner, temp): (I(5.5) - I(3.0)) / I(3.3)
    sd = []
    for c in set(r["corner"] for r in rows):
        for t in set(r["temp"] for r in rows):
            g = {r["vdd"]: r["i1"] for r in rows if r["corner"] == c and r["temp"] == t}
            sd.append((g[5.5] - g[3.0]) / g[3.3])
    print("SUPPLY 3.0->5.5 V: min %.4f max %.4f (relative)" % (min(sd), max(sd)))
    if len(sys.argv) > 1:
        json.dump(rows, open(sys.argv[1], "w"), indent=1)
