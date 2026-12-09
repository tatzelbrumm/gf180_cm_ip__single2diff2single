# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Testbench of the fail-safe level shifter ls_up_fs (ports vddh vss in out out_b).

The input comes from an Avalon inv_2 on the slot's switched 3.3 V (vs), as the slot's logic drives it; vddh is the
slot's vdd_5v0. 50 fF on out and out_b. All corners and -40 / 27 / 125 C.
function(): vddh 3.0 / 3.3 / 5.0 / 5.5 V x vs 3.0 / 3.3 V: input threshold rising / falling (DC), delays in -> out
            (enable rising, disable falling), static vddh current with out high / low.
failsafe(): vddh 3.0 / 3.3 / 5.0 / 5.5 V, scenarios:
  up_1us / up_100us   vddh ramps 0 -> V in 1 us / 100 us with the slot's 3.3 V off: peak of out during the ramp and
                      out at the end (it must stay low)
  down_1us / down_100us  vddh at V, slot on and enabled (out high), then the slot's 3.3 V ramps to 0 in 1 / 100 us:
                      out at the end and the time from the start of the ramp until out < 10 % of vddh
"""
import os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glue_sim as g

INV = "gf180mcu_as_sc_mcu7t3v3__inv_2"
# DUAL = True: the cell has the complementary input in_b (ports vddh vss in in_b out out_b); the bench makes in_b from
# in with a second Avalon inv_2 on the slot's 3.3 V, as the slot's decoder does.
DUAL = os.environ.get("LSFS_DUAL", "0") == "1"
VSLOT = [3.0, 3.3]


def _head(net, corner, temp):
    return (f"* ls_up_fs testbench {corner} {temp} C\n.include {net}\n.include {g.STDCELLS}\n{g.models(corner)}"
            f".temp {temp}\n.option gmin=1e-15 reltol=1e-4 abstol=1e-14\n"
            # slot driver: in = NOT sin on the slot's 3.3 V
            f"Xdrv vs vs 0 0 in sin {INV}\n" +
            (f"Xdrvb vs vs 0 0 inb in {INV}\nX1 vh 0 in inb out outb ls_up_fs\n" if DUAL else "X1 vh 0 in out outb ls_up_fs\n") +
            "Co out 0 50f\nCob outb 0 50f\n")


def _fun(job):
    net, corner, temp, vh, vs, workdir, tagp = job
    tag = f"{tagp}_fun_{corner}_{temp}_{vh:.1f}_{vs:.1f}".replace("-", "m").replace(".", "p")
    per = 20e-6
    deck = (_head(net, corner, temp) + f"Vh vh 0 {vh}\nVs vs 0 {vs}\nVsin sin 0 0\n"
            f".control\ndc Vsin {vs} 0 -0.01\nwrdata {tag}_dc.up.dat v(out)\ndc Vsin 0 {vs} 0.01\nwrdata {tag}_dc.dn.dat v(out)\n"
            f".endc\n.end\n")
    # Vsin falling = in rising (in = NOT sin); thresholds are reported as levels of `in`
    _, d = g.run(deck, tag + "_dc", workdir)

    def cross(rows):
        for r0, r1 in zip(rows, rows[1:]):
            if (r0[1] - vh / 2) * (r1[1] - vh / 2) <= 0 and r0[1] != r1[1]:
                return vs - (r0[0] + (vh / 2 - r0[1]) * (r1[0] - r0[0]) / (r1[1] - r0[1]))   # as a level of `in`
        return float("nan")
    vth_up, vth_dn = cross(d["up"]), cross(d["dn"])
    tr = (_head(net, corner, temp) + f"Vh vh 0 {vh}\nVs vs 0 {vs}\n"
          f"Vsin sin 0 pulse({vs} 0 2u 100p 100p {per / 2} {per})\n"
          f".control\ntran 1n {2e-6 + 1.5 * per}\n"
          f"meas tran t_en trig v(in) val={vs / 2} rise=1 targ v(out) val={vh / 2} rise=1\n"
          f"meas tran t_dis trig v(in) val={vs / 2} fall=1 targ v(out) val={vh / 2} fall=1\n"
          f"meas tran i_on avg i(Vh) from={2e-6 + per / 2 - 2e-6} to={2e-6 + per / 2 - 0.2e-6}\n"
          f"meas tran i_off avg i(Vh) from={2e-6 + per - 2e-6} to={2e-6 + per - 0.2e-6}\n.endc\n.end\n")
    log, _ = g.run(tr, tag + "_tr", workdir)
    return dict(corner=corner, temp=temp, vddh=vh, vslot=vs, vth_up=vth_up, vth_dn=vth_dn,
                t_en=g.meas(log, "t_en"), t_dis=g.meas(log, "t_dis"),
                i_on=abs(g.meas(log, "i_on")), i_off=abs(g.meas(log, "i_off")))


SCEN = {
    "up_1us": "slot 3.3 V off; vddh ramps 0 -> V in 1 us",
    "up_100us": "slot 3.3 V off; vddh ramps 0 -> V in 100 us",
    "down_1us": "vddh at V, slot on and enabled; the slot's 3.3 V ramps 3.3 -> 0 V in 1 us",
    "down_100us": "vddh at V, slot on and enabled; the slot's 3.3 V ramps 3.3 -> 0 V in 100 us",
}


def _fs(job):
    net, corner, temp, vh, scen, workdir, tagp = job
    tag = f"{tagp}_fs_{scen}_{corner}_{temp}_{vh:.1f}".replace("-", "m").replace(".", "p")
    if scen.startswith("up"):
        tr = 1e-6 if scen == "up_1us" else 100e-6
        src = f"Vh vh 0 pwl(0 0 {tr} {vh})\nVs vs 0 0\nVsin sin 0 0\n"; t0, tend = 0.0, 3 * tr + 20e-6
    else:
        tr = 1e-6 if scen == "down_1us" else 100e-6
        src = f"Vh vh 0 {vh}\nVs vs 0 pwl(0 3.3 20u 3.3 {20e-6 + tr} 0)\nVsin sin 0 0\n"; t0, tend = 20e-6, 20e-6 + 3 * tr + 200e-6
    deck = (_head(net, corner, temp) + src +
            f".control\ntran 10n {tend}\nmeas tran vpk max v(out) from={t0} to={tend}\n"
            f"meas tran vend find v(out) at={tend * 0.999}\n"
            f"meas tran tlow when v(out)={0.1 * vh} fall=last\n"
            f"meas tran iend avg i(Vh) from={tend * 0.9} to={tend}\n.endc\n.end\n")
    log, _ = g.run(deck, tag, workdir)
    tl = g.meas(log, "tlow")
    return dict(scenario=scen, corner=corner, temp=temp, vddh=vh, vout_peak=g.meas(log, "vpk"),
                vout_end=g.meas(log, "vend"), t_low=(tl - t0) if tl == tl else float("nan"),
                i_vddh_end=abs(g.meas(log, "iend")))


def run_all(cell, net, tagp, title, do_function=True):
    here = os.path.join(g.GLUE, cell, "testbenches", "spice")
    workdir = os.path.join(here, "runs"); resdir = os.path.join(here, "results"); os.makedirs(resdir, exist_ok=True)
    L = [f"# {cell} ({tagp}): fail-safe level shifter\n", title + "\n",
         f"Generated by macros/glue/scripts/tb_lsfs.py (`testbenches/spice/run_lsfs.py`); netlist `{os.path.relpath(net, os.path.join(g.GLUE, cell))}`; "
         f"input from an Avalon inv_2 on the slot's switched 3.3 V; 50 fF on out and out_b; all corners, -40 / 27 / 125 C. "
         f"Rows in `{tagp}_function.csv`, `{tagp}_failsafe.csv`.\n"]
    fs = g.pmap(_fs, [(net, c, t, vh, s, workdir, tagp) for s in SCEN for c in g.CORNERS for t in g.TEMPS for vh in g.VDDS])
    with open(os.path.join(resdir, f"{tagp}_failsafe.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, list(fs[0].keys())); w.writeheader(); w.writerows(fs)
    L += ["## Fail-safe: the slot's 3.3 V absent, vddh up\n",
          "| scenario | vddh (V) | out peak (V), max | out at the end (V), max | time to out < 10 %, max | I(vddh) at the end (average over the last 10 %), max |",
          "| --- | --- | --- | --- | --- | --- |"]
    for s, txt in SCEN.items():
        for vh in g.VDDS:
            rs = [r for r in fs if r["scenario"] == s and r["vddh"] == vh]
            tl = [r["t_low"] for r in rs]
            tls = "n/a (never high)" if all(x != x for x in tl) else g.eng(max(x for x in tl if x == x), "s")
            L.append(f"| {txt} | {vh:.1f} | {max(r['vout_peak'] for r in rs):.3f} | {max(r['vout_end'] for r in rs):.4f} | "
                     f"{tls} | {g.eng(max(r['i_vddh_end'] for r in rs), 'A')} |")
    if do_function:
        fu = g.pmap(_fun, [(net, c, t, vh, vs, workdir, tagp) for c in g.CORNERS for t in g.TEMPS for vh in g.VDDS for vs in VSLOT])
        with open(os.path.join(resdir, f"{tagp}_function.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, list(fu[0].keys())); w.writeheader(); w.writerows(fu)
        L += ["\n## Function, range over corners and temperatures\n",
              "| vddh (V) | slot 3.3 V (V) | in threshold rising (V) | in threshold falling (V) | enable delay max | disable delay max | I(vddh) enabled max | I(vddh) disabled max |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for vh in g.VDDS:
            for vs in VSLOT:
                rs = [r for r in fu if r["vddh"] == vh and r["vslot"] == vs]
                L.append(f"| {vh:.1f} | {vs:.1f} | {min(r['vth_up'] for r in rs):.2f} .. {max(r['vth_up'] for r in rs):.2f} | "
                         f"{min(r['vth_dn'] for r in rs):.2f} .. {max(r['vth_dn'] for r in rs):.2f} | "
                         f"{g.eng(max(r['t_en'] for r in rs), 's')} | {g.eng(max(r['t_dis'] for r in rs), 's')} | "
                         f"{g.eng(max(r['i_on'] for r in rs), 'A')} | {g.eng(max(r['i_off'] for r in rs), 'A')} |")
    open(os.path.join(resdir, f"{tagp}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
