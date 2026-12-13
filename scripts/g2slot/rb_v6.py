"""pad_ref_rb after the re-sync to the input pad floor redesign (DEVICES v6, owner 13 Dec "Update the replica"):
vcm / vref / replica supply current over the joint corners with the MOS and the resistor corner varied independently,
and start-up. Bench: oa_core_pd + bg_core_pd + bias_dist_pd feed pad_ref_rb as in slot_16 (iref = dist output 0 from
the OA reference, ivcm = the bandgap leg); the slot-level bypass caps (macros/bypass_cap, vcm 576 / vref 1296 um2) on
the outputs; pad_ref_rb on its own supply source Vb (current without the reference, as the SPEC deck measures it).
Limits: vref band 0.47 .. 0.81 V, at 125 C 0.47 .. 0.85 V (g2-input-pad 3510adf9 section 9; 67dd4c07 vref125); vcm SPEC pad_ref_rb
1.03 .. 1.25 V (1.15 V at 3.0 V); replica current SPEC <= 35 uA typical 27 C, <= 46 uA all corners.
Usage: python3 scripts/g2slot/rb_v6.py recount <grid.json>         (the stored grid against the current limits)
       python3 scripts/g2slot/rb_v6.py corners <out.json> [oa|bg]  (5 MOS x 3 R x 3 T x 4 supplies = 180 runs; iref from the OA
                                                                 reference (default) or the bandgap, refsel)
       python3 scripts/g2slot/rb_v6.py startup <out.json>      (supply + enable ramp 0 -> V in 1 us, 7 corners)"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
INC = "".join(f".include {ROOT}/macros/{m}/netlist/source/{m}.spice\n"
              for m in ["oa_core_pd", "bg_core_pd", "bias_dist_pd", "pad_ref_rb", "bypass_cap"])
MOS, RES, TEMPS, VDDS = ["typical", "ff", "ss", "sf", "fs"], ["typical", "ff", "ss"], [-40, 27, 125], [3.0, 3.3, 5.0, 5.5]
ITYP, IMAX = 35e-6, 46e-6
# vref band: 0.47 .. 0.81 V; at 125 C 0.47 .. 0.85 V (owner 13 Dec; g2-input-pad 67dd4c07 docs/migration/g2-input-pad/vref125/README.md:
# vref 0.81 / 0.83 / 0.85 V at 125 C inside the verified window, no failure)
VREF_BAND = lambda t: (0.47, 0.85) if t == 125 else (0.47, 0.81)
VCM_BAND = lambda v: (1.03, 1.15 if v == 3.0 else 1.25)


def deck(m, r, t, v, ramp=5e-6, tstop=150e-6, startup=False, ref="oa"):
    h = header(m, res=f"res_{r}", cap="moscap_typical", temp=t).replace(".option savecurrents=0 klu", ".option savecurrents=0")
    meas = [("a_vcm", "v(vcm)"), ("a_vref", "v(vref)"), ("ib", "i(vb)"), ("iref", "i(vam)")]   # a_*: a meas named like a node shadows it
    ctl = "".join(f"meas tran {n} avg {e} from={tstop*0.8} to={tstop}\necho MEAS {n} $&{n}\n" for n, e in meas)
    if startup:   # first time vcm / vref are within 1 % of their final values, counted from the end of the ramp
        ctl += ("let lcm = 0.99*a_vcm\nlet lref = 0.99*a_vref\nmeas tran tcm when v(vcm)=$&lcm cross=1\necho MEAS tcm $&tcm\n"
                "meas tran tref when v(vref)=$&lref cross=1\necho MEAS tref $&tref\n")
    sel = "z vdd" if ref == "oa" else "vdd z"     # selbg selbg_b: 0 / vdd = OA reference, vdd / 0 = bandgap
    oaen = "en en_b" if ref == "oa" else "z vdd"  # as slot_16: the unselected OA core is powered down (the bandgap always runs, for vcm)
    return h + INC + f"""Vdd vdd 0 PWL(0 0 {ramp} {v})
Vb vb 0 PWL(0 0 {ramp} {v})
Ven en 0 PWL(0 0 {ramp} {v})
Venb en_b 0 0
Vz z 0 0
XC vdd 0 vpg vpc {oaen} oa_core_pd
XB vdd 0 bpg bpc en en_b bg_core_pd
XD vdd 0 vpg vpc bpg bpc ir o1 o2 ivcm z z z {sel} bias_dist_pd
XL1 o1 o1 0 0 nfet_06v0 W=10u L=4u nf=1
XL2 o2 o2 0 0 nfet_06v0 W=10u L=4u nf=1
Vam ir irr 0
XR vb 0 irr ivcm vcm vref en en_b pad_ref_rb
XCBM vcm 0 bypass_cap area=576
XCBR vref 0 bypass_cap area=1296
.control
tran 0.1u {tstop} 0 0.2u
{ctl}.endc
.end
"""


def run(case, startup=False):
    m, r, t, v, ref = case if len(case) == 5 else (*case, "oa")
    vals, out = run_deck(deck(m, r, t, v, ramp=1e-6 if startup else 5e-6, tstop=100e-6 if startup else 150e-6, startup=startup, ref=ref))
    row = dict(ref=ref, mos=m, res=r, temp=t, vdd=v, vcm=vals.get("a_vcm"), vref=vals.get("a_vref"),
               ib=-vals.get("ib", float("nan")), iref=vals.get("iref"))
    if startup:
        row.update(tcm=vals.get("tcm", float("nan")) - 1e-6, tref=vals.get("tref", float("nan")) - 1e-6)
    return row


def check(row):
    f = []
    lo, hi = VREF_BAND(row["temp"])
    if not lo <= row["vref"] <= hi:
        f.append(f"vref {row['vref']:.4f} outside {lo}..{hi}")
    lo, hi = VCM_BAND(row["vdd"])
    if not lo <= row["vcm"] <= hi:
        f.append(f"vcm {row['vcm']:.4f} outside {lo}..{hi}")
    if row["ib"] > IMAX:
        f.append(f"I {row['ib']*1e6:.2f} uA > 46")
    if row["mos"] == row["res"] == "typical" and row["temp"] == 27 and row["ib"] > ITYP:
        f.append(f"I typ {row['ib']*1e6:.2f} uA > 35")
    return f


if __name__ == "__main__":
    what, out = sys.argv[1], sys.argv[2]
    if what == "recount":   # re-evaluate a stored grid (json) against the current limits, no simulation
        rows = json.load(open(out))
        for r in rows:
            r["fail"] = check(r)
        for t in TEMPS:
            x = [r for r in rows if r["temp"] == t]
            print(f"{t:4d} C: {sum(not r['fail'] for r in x)} / {len(x)} pass, vref {min(r['vref'] for r in x):.4f} .. {max(r['vref'] for r in x):.4f} V, band {VREF_BAND(t)}")
        print(f"{len(rows)} runs, {sum(not r['fail'] for r in rows)} pass")
        sys.exit(0)
    if what == "corners":
        ref = sys.argv[3] if len(sys.argv) > 3 else "oa"
        cases = [(m, r, t, v, ref) for m in MOS for r in RES for t in TEMPS for v in VDDS]
        with ThreadPoolExecutor(int(os.environ.get("G2_JOBS", "4"))) as ex:
            rows = list(ex.map(run, cases))
        nfail = 0
        for row in rows:
            row["fail"] = check(row); nfail += bool(row["fail"])
            print(f"{row['mos']:8s} R {row['res']:8s} {row['temp']:4d} C {row['vdd']:.1f} V  vcm {row['vcm']:.4f}  vref {row['vref']:.4f}  "
                  f"I(rb) {row['ib']*1e6:6.2f} uA  iref {row['iref']*1e6:5.3f} uA  {'; '.join(row['fail']) or 'pass'}")
        for k in ("vcm", "vref", "ib"):
            a = min(rows, key=lambda r: r[k]); b = max(rows, key=lambda r: r[k])
            f = lambda r: f"{r[k]*(1e6 if k == 'ib' else 1):.4f} ({r['mos']}/{r['res']} {r['temp']} C {r['vdd']} V)"
            print(f"{k}: min {f(a)}  max {f(b)}")
        print(f"{len(rows)} runs, {len(rows) - nfail} pass, {nfail} fail")
    else:
        cases = [("typical", "typical", 27, 3.3), ("typical", "typical", 27, 5.0), ("ss", "ss", -40, 3.0), ("ss", "ff", -40, 3.0),
                 ("ff", "ss", -40, 3.0), ("ff", "ff", 125, 5.5), ("ss", "ss", 125, 3.0)]
        with ThreadPoolExecutor(4) as ex:
            rows = list(ex.map(lambda c: run(c, True), cases))
        for row in rows:
            print(f"{row['mos']:8s} R {row['res']:8s} {row['temp']:4d} C {row['vdd']:.1f} V  vcm {row['vcm']:.4f} after {row['tcm']*1e6:6.2f} us  "
                  f"vref {row['vref']:.4f} after {row['tref']*1e6:6.2f} us (1 %, from the end of a 1 us ramp)")
    json.dump(rows, open(out, "w"), indent=1)
