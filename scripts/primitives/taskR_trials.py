# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R step 1 (8 Dec): trial builds of the proposed compact variants, written to <outdir> only (no cell in
macros/ is touched), each checked with KLayout DRC and LVS. Sizes quoted in docs/migration/l1-pmos-arrays/TASK_R_STEP1.md.

usage: python3 -I scripts/primitives/taskR_trials.py <outdir> [variant ...]
"""
import os, sys, json
sys.path.insert(0, os.path.abspath("scripts/primitives"))
import pmos_slot, pmos_build, pmos_arrays, l1_checks
OUT = sys.argv[1]
which = sys.argv[2:] or None
V = {
 "s2d_loads_rot": lambda: pmos_slot.rot_mirror([("D", "dd", 4), ("LP", "lp", 4), ("LN", "ln", 4)], w=6.0, l=4.0, gate="vcmfb", ncols=3, gap=1.60, cell_name="s2d_loads_rot"),
 "d2s_loads_rot": lambda: pmos_slot.rot_mirror([("PL", "pl", 4), ("PR", "pr", 4)], w=6.0, l=4.0, gate="l2", ncols=2, gap=1.60, cell_name="d2s_loads_rot"),
 "s2d_casc_stack1": lambda: pmos_slot.gate_stack([("LPC", 10.0, "lp", "voutp"), ("DC", 10.0, "dd", "vcmfb"), ("LNC", 10.0, "ln", "voutn")], nf=1, l=2.0, gate="vbpc", cell_name="s2d_casc_stack1"),
 "s2d_casc_stack2": lambda: pmos_slot.gate_stack([("LPC", 5.0, "lp", "voutp"), ("DC", 5.0, "dd", "vcmfb"), ("LNC", 5.0, "ln", "voutn")], nf=2, l=2.0, gate="vbpc", cell_name="s2d_casc_stack2"),
 "d2s_casc_stack2": lambda: pmos_slot.gate_stack([("PCL", 15.0, "pl", "l2"), ("PCR", 15.0, "pr", "a")], nf=2, l=3.0, gate="vbpc", cell_name="d2s_casc_stack2"),
 "d2s_casc_stack3": lambda: pmos_slot.gate_stack([("PCL", 10.0, "pl", "l2"), ("PCR", 10.0, "pr", "a")], nf=3, l=3.0, gate="vbpc", cell_name="d2s_casc_stack3"),
 "s2d_tails_g1": lambda: pmos_slot.tail_row([("BP", 5.0, "vbp"), ("PBN", 5.0, "vbn"), ("PBNC", 2.0, "vbnc")], l=4.0, nf=4, gap=1.0, cell_name="s2d_tails_g1"),
 "s2d_ip_split": lambda: pmos_slot.gate_stack([("IPA", 1.0, "vdd", "ipm"), ("IPB", 1.0, "en_b", "ipm")], nf=1, l=25.0, gate="vss", cell_name="s2d_ip_split"),
 "d2s_units4_r2": lambda: pmos_arrays.unit_array(n_units=4, l_tail=4.0, r_gap=54.0, sub_ring=False, tail_ring_rows=2, cell_name="d2s_units4_r2"),
 "d2s_ptails2_g1": lambda: pmos_slot.tail_row([("PABN", 10.0, "vabn"), ("PCN2", 2.0, "vcn2")], l=4.0, nf=4, gate="vbp", src="vdd", gap=1.0, cell_name="d2s_ptails2_g1"),
}
for name, gen in V.items():
    if which and name not in which: continue
    ly, top, info, ports = gen()
    pmos_build.finalize(ly, top, info)
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    gds = os.path.join(d, name + ".gds"); ly.write(gds)
    pmos_arrays.write_netlists(info, ports, os.path.join(d, name))
    json.dump(info, open(os.path.join(d, name + ".json"), "w"), indent=1)
    n, per, _ = l1_checks.drc(gds, name, os.path.join(d, "drc"))
    ok, _ = l1_checks.lvs(gds, name, os.path.join(d, name + ".cdl"), os.path.join(d, "lvs"))
    print(f"{name}: {info['size'][0]:.2f} x {info['size'][1]:.2f} um ({info['size'][0]*info['size'][1]:.0f} um2); DRC {n} {per if n else ''}; LVS {'match' if ok else 'MISMATCH'}", flush=True)
