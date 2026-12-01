"""Tracking (task acceptance 2): the voltage the reference puts across a pad unit resistor, V = I_ref x R_unit,
R_unit = the pads' unit resistor, 4 stripes of ppolyf_u_1k_6p0 1 x 36.3 um in series (about 150 kOhm; DEVICES.md of the pads), every joint corner
(MOS corner + its resistor corner, temperature, supply), for iref from the Oguey-Aebischer chain, the bandgap chain and
a constant ideal 5 uA. Reads results/dist_corners_{oa,bg}.json; simulates R_unit per corner / temperature."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck, MOS_CORNERS, TEMPS
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../docs/migration/g2-slot/results"))

def runit(corner, temp):
    d = header(corner, temp=temp) + "V1 a 0 1\nXR1 a n1 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u\nXR2 n1 n2 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u\nXR3 n2 n3 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u\nXR4 n3 0 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u\n.control\nop\necho MEAS i $&v1#branch\n.endc\n.end\n"
    d = d.replace("$&v1#branch", "\"$&i(v1)\"") if False else d
    d = d.replace(".control\nop\necho MEAS i $&v1#branch\n", ".control\nop\nlet ii = -i(v1)\necho MEAS i $&ii\n")
    vals, out = run_deck(d)
    return 1.0 / vals["i"]

if __name__ == "__main__":
    rr = {(c, t): runit(c, t) for c in MOS_CORNERS for t in TEMPS}
    out = {"R_unit": {f"{c},{t}": v for (c, t), v in rr.items()}}
    lines = ["corner temp vdd  R_unit(kOhm)  V_oa(V)  V_bg(V)  V_ideal(V)"]
    for ref in ("oa", "bg"):
        rows = json.load(open(f"{R}/dist_corners_{ref}.json"))
        out[ref] = [dict(r, R=rr[(r["corner"], r["temp"])], V=r["i1"] * rr[(r["corner"], r["temp"])]) for r in rows]
    for a, b in zip(out["oa"], out["bg"]):
        lines.append(f"{a['corner']:8s} {a['temp']:4d} {a['vdd']:4.1f}  {a['R']/1e3:8.2f}  {a['V']:.4f}  {b['V']:.4f}  {5e-6*a['R']:.4f}")
    for ref in ("oa", "bg"):
        v = [r["V"] for r in out[ref]]
        lines.append(f"V = I x R_unit, {ref}: {min(v):.4f} .. {max(v):.4f} V (nominal 0.75 V: {min(v)/0.75-1:+.1%} .. {max(v)/0.75-1:+.1%})")
    v = [5e-6 * r for r in rr.values()]
    lines.append(f"V = I x R_unit, ideal 5 uA: {min(v):.4f} .. {max(v):.4f} V ({min(v)/0.75-1:+.1%} .. {max(v)/0.75-1:+.1%})")
    open(f"{R}/tracking.txt", "w").write("\n".join(lines) + "\n")
    json.dump(out, open(f"{R}/tracking.json", "w"), indent=1)
    print("\n".join(lines[-3:]))
