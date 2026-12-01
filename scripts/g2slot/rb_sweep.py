"""oa_core_pd + bias_dist_pd + pad_ref_rb: vcm, vref and the replica nodes over the joint corners.
mode 'oa': iref from the on-slot OA chain (dist output 0); mode 'ideal': iref = constant ideal 5 uA."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck, joint_corners
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
INC = "".join(f".include {ROOT}/macros/{m}/netlist/source/{m}.spice\n" for m in ["oa_core_pd", "bias_dist_pd", "pad_ref_rb"])

def deck(corner, temp, vdd, mode="oa", tstop=150e-6):
    src = ("XC vdd 0 vpg vpc en en_b oa_core_pd\nXD vdd 0 vpg vpc vdd vdd ir o1 o2 z z z bias_dist_pd\n"
           + "".join(f"XL{j} o{j} o{j} 0 0 nfet_06v0 W=10u L=4u nf=1\n" for j in (1, 2))) if mode == "oa" else "Iref vdd ir DC 5u\n"
    return header(corner, temp=temp) + INC + f"""Vdd vdd 0 PWL(0 0 5u {vdd})
Ven en 0 PWL(0 0 5u {vdd})
Venb en_b 0 0
Vz z 0 0
{src}Vam ir irr 0
XR vdd 0 irr vcm vref en en_b pad_ref_rb
.control
tran 0.2u {tstop}
""" + "".join(f"meas tran {n} avg {e} from={tstop*0.8} to={tstop}\necho MEAS {n} $&{n}\n" for n, e in
              [("vcm", "v(vcm)"), ("vref", "v(vref)"), ("gh", "v(xr.xc.gh)"), ("xp", "v(xr.xc.xp)"), ("vbnc", "v(xr.vbnc)"),
               ("vbp", "v(xr.vbp)"), ("iref", "i(vam)"), ("idd", "i(vdd)")]) + ".endc\n.end\n"

if __name__ == "__main__":
    mode = sys.argv[1]
    rows = []
    for c, t, v in joint_corners():
        vals, out = run_deck(deck(c, t, v, mode))
        r = dict(corner=c, temp=t, vdd=v, **{k: vals.get(k) for k in ["vcm", "vref", "gh", "xp", "vbnc", "vbp", "iref"]}, idd=-vals.get("idd", 0))
        rows.append(r)
        print(f"{c:8s} {t:5d} {v:4.1f} vcm={r['vcm']:.4f} vref={r['vref']:.4f} gh={r['gh']:.4f} xp={r['xp']:.4f} vdd-vbp={v-r['vbp']:.3f} iref={r['iref']*1e6:.3f}uA idd={r['idd']*1e6:.2f}uA", flush=True)
    for k in ["vcm", "vref"]:
        x = [r[k] for r in rows]
        print(f"{k.upper()} min {min(x):.4f} max {max(x):.4f}")
    if len(sys.argv) > 2:
        json.dump(rows, open(sys.argv[2], "w"), indent=1)
