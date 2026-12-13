#!/usr/bin/env python3
"""Run the testbench pad_ref_rb_tb.sch (g2-slot, 13 Dec 2026): the rb_v6 bench drawn (scripts/g2slot/cace_rb.py writes
the sheet). Typical, 27 C; options: --vdd V (default 5.0), --ref 0|1 (OA / bandgap), --dut <netlist.spice> (replace
pad_ref_rb, e.g. by the extracted layout: same subckt name and ports). Prints vcm, vref, Ib, iref, start-up times and
writes results/pad_ref_rb_tb_typ.md (all four supplies, both references) with --all. The corners: the CACE deck
(../../verification/cace/pad_ref_rb.yaml)."""
import os, re, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[1:]
opt = lambda k, d: a[a.index(k) + 1] if k in a else d


def run(vdd, ref, dut=None):
    d = tempfile.mkdtemp()
    subprocess.run(["xschem", "--rcfile", f"{here}/xschemrc", "-n", "-s", "-q", "-x", "--no_x", "-o", d, f"{here}/pad_ref_rb_tb.sch"],
                   cwd=here, capture_output=True, text=True, env=dict(os.environ, PWD=here, PDK="gf180mcuD"), timeout=300)
    t = open(f"{d}/pad_ref_rb_tb.spice").read().replace(".param vdd=5.0 ref=0 tr=1u", f".param vdd={vdd} ref={ref} tr=1u")
    if dut:   # drop xschem's pad_ref_rb hierarchy, include the given netlist
        t = re.sub(r"^\.subckt pad_ref_rb .*?^\.ends\b.*?$", "", t, flags=re.M | re.S) + f"\n.include {os.path.abspath(dut)}\n"
    open(f"{d}/tb.spice", "w").write(t)
    out = subprocess.run(["ngspice", "-b", "tb.spice"], cwd=d, capture_output=True, text=True, timeout=600).stdout
    return {m.group(1): float(m.group(2)) for m in re.finditer(r"^MEAS (\S+) (\S+)", out, re.M)}


if __name__ == "__main__":
    cases = [(v, r) for r in (0, 1) for v in (3.0, 3.3, 5.0, 5.5)] if "--all" in a else [(float(opt("--vdd", 5.0)), int(opt("--ref", 0)))]
    L = ["| ref | vdd (V) | vcm (V) | vref (V) | Ib (uA) | iref (uA) | start-up vcm / vref (us) |", "| --- | ---: | ---: | ---: | ---: | ---: | --- |"]
    for v, r in cases:
        m = run(v, r, opt("--dut", None))
        L.append(f"| {'OA' if r == 0 else 'bandgap'} | {v} | {m['Vcm']:.4f} | {m['Vref']:.4f} | {m['Ib']*1e6:.2f} | {m['Iref']*1e6:.3f} | "
                 f"{m['Tcm']*1e6:.2f} / {m['Tref']*1e6:.2f} |")
        print(L[-1], flush=True)
    if "--all" in a:
        os.makedirs(f"{here}/results", exist_ok=True)
        open(f"{here}/results/pad_ref_rb_tb_typ.md", "w").write(
            "# pad_ref_rb_tb: typical, 27 C\n\nTestbench `pad_ref_rb_tb.sch` (the rb_v6 bench drawn); rerun "
            "`python3 macros/pad_ref_rb/testbenches/xschem/run_pad_ref_rb_tb.py --all`. Limits and corners: the CACE deck "
            "`macros/pad_ref_rb/verification/cace/pad_ref_rb.yaml` (results `verification/cace/results/`).\n\n" + "\n".join(L) + "\n")
