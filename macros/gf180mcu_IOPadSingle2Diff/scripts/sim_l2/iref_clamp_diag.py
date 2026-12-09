#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""DIAGNOSTIC (session l2-input-pad, 2026-12-02): the enable test with a compliance clamp on the reference current.

Finding: the deck's `acc_iref` (scripts/acceptance/iref_source.spice, g1-test-decks) is an ideal 5 uA source without
a compliance limit. While the pad is disabled (t < 1 us) nothing takes its current (the switch TGN is open), so the
iref pin rises to 13.5 kV in the source AND the extracted netlist (ngspice, `meas tran find v(iref) at=0.9u`). At the
enable edge it collapses to about 1 V within the 5 ns edge. The source netlist has no wiring capacitance from iref
to its neighbours, so nothing notices. The extracted netlist does (about 25 fF and 17 fF to two internal nodes, 8.5 fF to the
tree's diode, 2.6 fF to vcm), and the collapse kicks those nodes to tens of volts: "Timestep too small" at the
edge and output common-mode excursions of -17 .. -74 V, not physical. A real slot reference (a PMOS mirror output) cannot
rise above its supply: its output transistor's drain / n-well junction clamps it. This script adds that junction
(a diode from iref to the source's supply vslot, IS 1e-15) to each testbench of a CACE enable_params run, swaps in
the netlist to test, runs ngspice and tabulates the results. It does not change the deck.

usage: iref_clamp_diag.py <CACE .../parameters/enable_params dir> <DUT netlist (.spice, subckt gf180mcu_IOPadSingle2Diff)>
                          <out dir> [--noclamp] [-j N]
prints one line per run: conditions | t_on Vc_max Vc_min Vd_end Iio_on | ngspice error if any; writes <out>/table.md
"""
import concurrent.futures as cf
import os
import re
import subprocess
import sys


def main():
    args = [a for a in sys.argv[1:]]
    noclamp = "--noclamp" in args
    jobs = 6
    if "-j" in args:
        k = args.index("-j")
        jobs = int(args[k + 1])
        del args[k:k + 2]
    args = [a for a in args if not a.startswith("--")]
    src, dut, out = (os.path.abspath(a) for a in args[:3])
    os.makedirs(out, exist_ok=True)
    runs = sorted(d for d in os.listdir(src) if d.startswith("run_"))

    def one(r):
        d = os.path.join(out, r)
        os.makedirs(d, exist_ok=True)
        tb = open(os.path.join(src, r, "tb_enable.spice")).read()
        cond = open(os.path.join(src, r, "conditions.yaml")).read()
        c = " ".join(f"{k}={v}" for k, v in re.findall(r"^(vdd|corner_mos|temp): '?([^'\n]+)'?$", cond, re.M))
        tb = re.sub(r"^\.include \S+/netlist/schematic/gf180mcu_IOPadSingle2Diff\.spice$", f".include {dut}", tb,
                    flags=re.M)
        if not noclamp:
            tb, n = re.subn(r"^(Xir iref vslot 0 acc_iref .*)$",
                            r"\1\nDclamp iref vslot dclamp_iref\n.model dclamp_iref D(IS=1e-15 N=1)", tb, flags=re.M)
            assert n == 1, r
        tb = re.sub(r"> tb_enable_\d+\.data", f"> {d}/out.data", tb)
        open(os.path.join(d, "tb.spice"), "w").write(tb)
        p = subprocess.run(["timeout", "1500", "ngspice", "-b", "tb.spice"], cwd=d, capture_output=True, text=True)
        open(os.path.join(d, "ng.log"), "w").write(p.stdout + p.stderr)
        data = open(os.path.join(d, "out.data")).read().split() if os.path.exists(os.path.join(d, "out.data")) else []
        err = re.search(r"Timestep too small[^\n]*", p.stdout + p.stderr)
        return r, c, data, err.group(0)[:90] if err else ""

    with cf.ThreadPoolExecutor(jobs) as ex:
        res = list(ex.map(one, runs))
    lines = ["| run | conditions | t_on (s) | Vc_max (V) | Vc_min (V) | Vd_end (V) | Iio_on (A) | ngspice |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r, c, data, err in res:
        vals = (data + [""] * 5)[:5]
        lines.append(f"| {r} | {c} | " + " | ".join(vals) + f" | {err} |")
        print(r, c, "|", " ".join(data), "|", err)
    hdr = (f"# enable test, {'no clamp' if noclamp else 'iref clamped to vslot by a junction'}\n\n"
           f"testbenches: {src}\nnetlist: {dut}\n\n")
    open(os.path.join(out, "table.md"), "w").write(hdr + "\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
