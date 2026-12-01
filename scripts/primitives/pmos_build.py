# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Build and check every PMOS primitive of session l1-pmos-arrays with one command.

    python3 -I scripts/primitives/pmos_build.py [name ...]      (from the repository root; USER must be set)

For each primitive: generate (pmos_arrays.py), KLayout DRC with the PDK deck, KLayout LVS against the generated
reference netlist (check_ports and combine on), a negative LVS test (two pin labels swapped must fail), pictures.
Outputs under macros/l1_pmos_primitives/: layout/<cell>.gds, netlist/schematic/<cell>.cdl|.spice,
layout/<cell>.json (outline, pins), verification/drc/, verification/lvs/, render/img/<cell>*.png and
verification/RESULTS.md (the table cited in docs/migration/l1-pmos-arrays/).
"""
import datetime
import functools
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l1_checks  # noqa: E402
import pmos_arrays  # noqa: E402
import pmos_slot  # noqa: E402
import render  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "macros", "l1_pmos_primitives")

# name: (generator, kwargs, negative-test label pair)
PRIMITIVES = {
    # unit arrays with the resistor channel inside; tails L 4 in both pads (coordinator, 2026-12-01 17:12); no outer
    # substrate ring (the pad's guard structures and the integration's shared rings take its place)
    "pmos_unit_array6": (pmos_arrays.unit_array, dict(n_units=6, l_tail=4.0, sub_ring=False,
                                                      cell_name="pmos_unit_array6"), ("u0_gp", "u0_gn")),
    "pmos_unit_array4": (pmos_arrays.unit_array, dict(n_units=4, l_tail=4.0, sub_ring=False,
                                                      cell_name="pmos_unit_array4"), ("u1_x", "u1_y")),
    # compact unit arrays: no channel, tails of both halves in one 8-finger stack, all pins on the outer edges,
    # a unit's a and b in the same half (one-sided resistor arrays above and below)
    "pmos_unit_stack6": (pmos_arrays.unit_stack, dict(n_units=6, cell_name="pmos_unit_stack6"), ("u0_gp", "u0_gn")),
    "pmos_unit_stack4": (pmos_arrays.unit_stack, dict(n_units=4, cell_name="pmos_unit_stack4"), ("u0_gp", "u0_gn")),
    "pmos_unit_stack2": (pmos_arrays.unit_stack, dict(n_units=2, cell_name="pmos_unit_stack2"), ("u1_x", "u1_y")),
    # slot, under papst_text: Oguey-Aebischer PMOS mirror P0 / P2 / P8 and the three distribution legs PO0..PO2
    "pmos_oa_mirror": (pmos_slot.oa_mirror, dict(rows=3, cell_name="pmos_oa_mirror"), ("c2", "c8")),
    # slot: the cascodes of that mirror, gate vpc (P0C diode), one row
    "pmos_oa_cascodes": (pmos_slot.oa_cascodes, dict(cell_name="pmos_oa_cascodes"), ("d0", "vnc")),
    # input pad (g2-input-pad DEVICES.md v1): loads LP, LN and the CMFB diode D, W 24 L 4 as 4 fingers of 6 um,
    # gate vcmfb, 2 x 3 slots, D in the middle pair, LP / LN on the diagonals
    "pmos_s2d_loads": (functools.partial(pmos_slot.mirror_array, [("D", "dd", 4), ("LP", "lp", 4), ("LN", "ln", 4)]),
                       dict(rows=2, w=6.0, l=4.0, gate="vcmfb", cell_name="pmos_s2d_loads"), ("lp", "vcmfb")),
    # input pad: cascodes LPC, DC, LNC, W 10 L 2, gate vbpc (DC drain = vcmfb, the loads' gate)
    "pmos_s2d_load_cascodes": (functools.partial(pmos_slot.device_row, [
        ("LPC", 10.0, 1, "lp", "voutp"), ("DC", 10.0, 1, "dd", "vcmfb"), ("LNC", 10.0, 1, "ln", "voutn")]),
        dict(gate="vbpc", l=2.0, cell_name="pmos_s2d_load_cascodes"), ("voutp", "vbpc")),
    # output pad (g2-output-pad DEVICES.md): loads PL, PR, W 24 L 4 as 4 fingers of 6 um, gate l2, cross-coupled quad
    "pmos_d2s_loads": (functools.partial(pmos_slot.mirror_array, [("PL", "pl", 4), ("PR", "pr", 4)]),
                       dict(rows=2, w=6.0, l=4.0, gate="l2", cell_name="pmos_d2s_loads"), ("pl", "l2")),
    # output pad: cascodes PCL (drain l2, low-voltage cascode diode of the loads), PCR (drain a), W 30 L 3, 2 x 15 um
    "pmos_d2s_load_cascodes": (functools.partial(pmos_slot.device_row, [
        ("PCL", 15.0, 2, "pl", "l2"), ("PCR", 15.0, 2, "pr", "a")]),
        dict(gate="vbpc", l=3.0, cell_name="pmos_d2s_load_cascodes"), ("l2", "a")),
    # bias trees of the pads: BP (diode), PBN, PBNC on vbp, drawn as tails (match group T of the pad tables:
    # same 5 um horizontal fingers and orientation as the unit tails); PBNC W 8 = 4 fingers of 2 um
    "pmos_s2d_bias_tails": (functools.partial(pmos_slot.tail_row, [("BP", 5.0, "vbp"), ("PBN", 5.0, "vbn"),
                                                                   ("PBNC", 2.0, "vbnc")]),
                            dict(l=4.0, nf=4, cell_name="pmos_s2d_bias_tails"), ("vbn", "vbnc")),
    "pmos_d2s_bias_tails": (functools.partial(pmos_slot.tail_row, [("BP", 5.0, "vbp"), ("PBN", 5.0, "vbn"),
                                                                   ("PBNC", 2.0, "vbnc")]),
                            dict(l=4.0, nf=4, cell_name="pmos_d2s_bias_tails"), ("vbn", "vbnc")),
    # slot, replica bias (g2-slot pad_ref_rb.spice, provisional): BP, PBNC (W 8) and the replica tails TR, BT (W 20)
    "pmos_rb_tails": (functools.partial(pmos_slot.tail_row, [("BP", 2.0, "vbp"), ("TR", 5.0, "ts"), ("BT", 5.0, "bt"),
                                                             ("PBNC", 2.0, "vbnc")]),
                      dict(l=4.0, nf=4, cell_name="pmos_rb_tails"), ("ts", "vbnc")),
    # slot, replica bias: followers MR, BA, BB and averaging diodes SU, SL1, SL2, each in its own n-well
    "pmos_rb_tubs": (functools.partial(pmos_slot.tub_row, pmos_slot.RB_TUBS), dict(cell_name="pmos_rb_tubs"),
                     ("BA_g", "SU_d")),
    # slot, bandgap (g2-slot bg_core_pd.spice, bias_dist_pd.spice): core mirror PA, PB and the distribution's BG legs
    # PB0..PB2, all W 24 L 4 (4 fingers of 6 um), gate vpg_bg; 2 x 5 slots, PA / PB innermost
    "pmos_bg_mirror": (functools.partial(pmos_slot.mirror_array, [("PA", "ca", 4), ("PB", "cb", 4), ("PB0", "cb0", 4),
                                                                  ("PB1", "cb1", 4), ("PB2", "cb2", 4)]),
                       dict(rows=2, w=6.0, l=4.0, gate="vpg_bg", cell_name="pmos_bg_mirror"), ("ca", "vpg_bg")),
    # slot, bandgap: cascodes PAC, PBC (PBC closes the diode: drain vpg_bg) and the legs' PBC0..2, W 12 L 1, 2 x 6 um
    "pmos_bg_cascodes": (functools.partial(pmos_slot.device_row, [
        ("PBC0", 6.0, 2, "cb0", "d0"), ("PAC", 6.0, 2, "ca", "g"), ("PBC", 6.0, 2, "cb", "vpg_bg"),
        ("PBC1", 6.0, 2, "cb1", "d1"), ("PBC2", 6.0, 2, "cb2", "d2")]),
        dict(gate="vpc_bg", l=1.0, cell_name="pmos_bg_cascodes"), ("g", "vpc_bg")),
    # input pad power-down (g2-input-pad s2d_pd): TPP, TNP tie the outputs to vcm while disabled, W 1 L 1
    "pmos_s2d_pd_switches": (functools.partial(pmos_slot.switch_row, [
        ("TPP", 1.0, 1.0, "vcm", "voutp", "en_3v3"), ("TNP", 1.0, 1.0, "vcm", "voutn", "en_3v3")]),
        dict(cell_name="pmos_s2d_pd_switches"), ("voutp", "en_3v3")),
    # slot distribution: output switches PS0..2 (W 4 L 1, gate en<j>_b), OA core SVPG and BG core SPG (pull vpg to vdd)
    "pmos_slot_switches": (functools.partial(pmos_slot.switch_row, [
        ("PS0", 4.0, 1.0, "d0", "iout0", "en0_b"), ("PS1", 4.0, 1.0, "d1", "iout1", "en1_b"),
        ("PS2", 4.0, 1.0, "d2", "iout2", "en2_b"), ("SVPG", 1.0, 1.0, "vdd", "vpg", "en"),
        ("SPG", 1.0, 1.0, "vdd", "vpg_bg", "en_bg")]),
        dict(cell_name="pmos_slot_switches"), ("iout0", "vpg")),
}

VIEW_LAYERS = "--layers=21/0,22/0,30/0,33/0,34/0,35/0,36/0,34/10,36/10"


def build(name):
    gen, kw, neg = PRIMITIVES[name]
    ly, top, info, ports = gen(**kw)
    cell = info["cell"]
    lay = os.path.join(OUT, "layout")
    net = os.path.join(OUT, "netlist", "schematic")
    img = os.path.join(OUT, "render", "img")
    for d in (lay, net, img):
        os.makedirs(d, exist_ok=True)
    gds = os.path.join(lay, cell + ".gds")
    ly.write(gds)
    pmos_arrays.write_netlists(info, ports, os.path.join(net, cell))
    with open(os.path.join(lay, cell + ".json"), "w") as f:
        json.dump(info, f, indent=1)
    vd = os.path.join(OUT, "verification", "drc")
    vl = os.path.join(OUT, "verification", "lvs", cell)
    vn = os.path.join(OUT, "verification", "lvs", cell + "_negative")
    shutil.rmtree(os.path.join(vd, cell + ".klayout.drc"), ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, cell, vd)
    ok, log = l1_checks.lvs(gds, cell, os.path.join(net, cell + ".cdl"), vl)
    neg_ok, nlog = l1_checks.lvs_negative(gds, cell, os.path.join(net, cell + ".cdl"), vn, *neg)
    os.remove(os.path.join(vn, cell + ".gds"))           # the deliberately wrong copy is not kept
    lays = VIEW_LAYERS.split("=", 1)[1].split(",")
    render.render(gds, os.path.join(img, cell + ".png"), 1000, lays)
    if "detail" in info:                                  # close-up of the lower left corner of the upper half
        render.render(gds, os.path.join(img, cell + "_detail.png"), 1000, lays, info["detail"])
    line = l1_checks.summary_line(cell, n, per, ok, neg_ok)
    print(line, flush=True)
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    return dict(cell=cell, size=info["size"], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log),
                neg=neg_ok, neg_pair=neg, neg_log=rel(nlog), line=line)


def main(names):
    names = names or list(PRIMITIVES)
    res = [build(n) for n in names]
    path = os.path.join(OUT, "verification", "RESULTS.md")
    old = {}
    if os.path.exists(path):
        for ln in open(path):
            if ln.startswith("| `"):
                old[ln.split("`")[1]] = ln
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    for r in res:
        old[r["cell"]] = (f"| `{r['cell']}` | {r['size'][0]} x {r['size'][1]} | "
                          f"{'clean' if r['drc'] == 0 else r['drc']} (`{r['drc_report']}`) | "
                          f"{'match' if r['lvs'] else 'MISMATCH'} (`{r['lvs_log']}`) | "
                          f"{'fails as expected' if r['neg'] else 'DID NOT FAIL'}, labels {r['neg_pair'][0]} <-> "
                          f"{r['neg_pair'][1]} (`{r['neg_log']}`) | {stamp} |\n")
    with open(path, "w") as f:
        f.write("# Check results of the PMOS primitives (written by scripts/primitives/pmos_build.py)\n\n")
        f.write("| Cell | Size um | KLayout DRC, PDK deck, level macro | KLayout LVS, check_ports, combine | "
                "Negative LVS test | Run |\n| --- | --- | --- | --- | --- | --- |\n")
        for k in sorted(old):
            f.write(old[k])
    return all(r["drc"] == 0 and r["lvs"] and r["neg"] for r in res)


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
