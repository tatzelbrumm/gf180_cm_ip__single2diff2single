"""Netlists every drawn g2-slot sheet with xschem and compares it device by device with its source netlist (xs.compare:
cell, nodes in pin order, sizes, port order; internal nets may carry other names if they map one to one).
Prints one line per sheet and TOTAL MISMATCHES <n>; exit status 1 if any."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs
R = xs.ROOT
SHEETS = [  # (sheet, source netlist, subckt)
    ("macros/oa_core_pd/schematic/xschem/oa_core_pd.sch", "macros/oa_core_pd/netlist/source/oa_core_pd.spice", "oa_core_pd"),
    ("macros/bg_core_pd/schematic/xschem/bg_core_pd.sch", "macros/bg_core_pd/netlist/source/bg_core_pd.spice", "bg_core_pd"),
    ("macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch", "macros/bias_dist_pd/netlist/source/bias_dist_pd.spice", "bias_dist_pd"),
] + [(f"macros/pad_ref_rb/schematic/xschem/{c}.sch", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", c)
     for c in ("bias_tree_rb", "vcm_rb", "vref_s2d_rb", "pad_ref_rb")] + [
    ("macros/bypass_cap/schematic/xschem/bypass_cap.sch", "macros/bypass_cap/netlist/source/bypass_cap.spice", "bypass_cap")] + [
    (f"macros/s16_ctrl/schematic/xschem/{c}.sch", "macros/s16_ctrl/netlist/source/s16_ctrl.spice", c) for c in ("s16_ls5", "s16_mode", "s16_ctrl")] + [
    ("macros/s16_ctrl/schematic/xschem/s16_bias_rx.sch", "macros/s16_ctrl/netlist/source/s16_bias_rx.spice", "s16_bias_rx")] + [
    ("macros/slot_16/schematic/xschem/slot_16.sch", "macros/slot_16/netlist/source/slot_16.spice", "slot_16"),
    ("schematic/xschem/gf180_cm_ip__single2diff2single.sch", "netlist/source/gf180_cm_ip__single2diff2single.spice",
     "gf180_cm_ip__single2diff2single")]
if __name__ == "__main__":
    tot = 0
    for sch, src, cell in SHEETS:
        bad = xs.compare(f"{R}/{sch}", f"{R}/{src}", cell)
        n = sum(1 for _ in xs.read_spice(f"{R}/{src}")[cell]["insts"])
        print(f"{cell:14s} {n:3d} devices  MISMATCHES {len(bad)}  {sch}")
        for b in bad[:10]:
            print("   ", b)
        tot += len(bad)
    print("TOTAL MISMATCHES", tot)
    sys.exit(1 if tot else 0)
