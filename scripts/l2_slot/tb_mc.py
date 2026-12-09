#!/usr/bin/env python3
"""Mismatch Monte Carlo of the slot's analog circuits (session l2-slot): s16_core + s16_bg, reference or extracted.

Same deck as tb_corners.py (typical corner, 27 C, both blocks, bypass caps, each pad's iref input as its NI diode),
with the PDK's mismatch switch on (`sw_stat_mismatch = 1`) and one ngspice seed per run (g2-slot's mc.py method, so
the numbers compare with docs/migration/g2-slot/results/mc_*.txt). Per mode (oa / bg): iout1, iout2, vcm_rb, vref_rb.

    python3 scripts/l2_slot/tb_mc.py <s16_core netlist> <s16_bg netlist> <out.json> <label> [n] [vdd]
"""
import json
import os
import statistics as st
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tb_corners as TC  # noqa: E402
import simlib  # noqa: E402  (scripts/g2slot, on the path through tb_corners)


def one(args):
    core, bg, mode, vdd, seed = args
    d = TC.deck(core, bg, "typical", 27, vdd, mode)
    d = d.replace("design.ngspice\n", f"design.ngspice\n.param sw_stat_mismatch=1\n.option seed={seed}\n", 1)
    v, out = simlib.run_deck(d)
    if "i1" not in v:
        return dict(mode=mode, seed=seed, error=out[-400:])
    return dict(mode=mode, seed=seed, i1=v["i1"] * 1e6, i2=v["i2"] * 1e6, vcm=v["vcm"], vref=v["vref"],
                idd=-v["idd"] * 1e6)


def main(core, bg, out, label, n=100, vdd=3.3):
    core, bg = os.path.abspath(core), os.path.abspath(bg)
    jobs = [(core, bg, m, vdd, s) for m in ("oa", "bg") for s in range(1, n + 1)]
    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, jobs))
    json.dump(dict(label=label, core=core, bg=bg, vdd=vdd, runs=res), open(out, "w"), indent=1)
    bad = [r for r in res if "error" in r]
    print(f"# {label}: mismatch MC, typical, 27 C, vdd {vdd} V, {n} seeds per mode, {len(bad)} runs without result")
    for m in ("oa", "bg"):
        rs = [r for r in res if r["mode"] == m and "error" not in r]
        i1 = [r["i1"] for r in rs]
        mu = st.mean(i1)
        print(f"{m}  iout1 mean {mu:.3f} uA  sigma {st.pstdev(i1) / mu * 100:.2f} %  min {min(i1):.3f}  max {max(i1):.3f}")
        d = [(r["i1"] - r["i2"]) / r["i2"] * 100 for r in rs]
        print(f"    iout1 vs iout2  mean {st.mean(d):+.3f} %  sigma {st.pstdev(d):.3f} %  extremes {min(d):+.2f} / {max(d):+.2f} %")
        for k in ("vcm", "vref"):
            x = [r[k] for r in rs]
            print(f"    {k}_rb  mean {st.mean(x):.4f} V  sigma {st.pstdev(x) * 1e3:.2f} mV  min {min(x):.4f}  max {max(x):.4f}")


if __name__ == "__main__":
    a = sys.argv
    main(a[1], a[2], a[3], a[4], int(a[5]) if len(a) > 5 else 100, float(a[6]) if len(a) > 6 else 3.3)
