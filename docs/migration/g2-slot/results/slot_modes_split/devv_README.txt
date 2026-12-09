devv (criterion 2: voltage across every device) after the input pad split, ring 5.5 V, ff, -40 C, cases default / bg_select /
disabled, on claude/g2-slot 4e994ed0 (devv.py with three fixes, see below).
  cd scripts/g2slot; G2_TIMEOUT=3000 python3 devv.py 5.5 ff -40 default,bg_select,disabled > devv_5v5_ff_m40_split.txt
(here run as three parallel processes, one per case; the raws were then evaluated with the final devv.py:
 python3 devv.py 5.5 ff -40 default,bg_select,disabled --raws=default=<raw>,bg_select=<raw>,disabled=<raw>)
devv_5v5_ff_m40_split_by_model.txt: the worst |V| per device type and case (same raws).

Result: 555 devices, 0 without node data, in all three cases. Worst: 5.500 V (the ring) on 5 V / 6 V devices; 3.300 V on the
3.3 V standard cells (vdd_3v3); MOS capacitors <= 1.26 V; resistors <= 0.044 V. No device above its supply.

Three pre-existing blind spots of devv, fixed 2026-12-03 (b9433f86, 4e994ed0):
 1. The slot_modes deck's meas results are named like nodes (outp, outn, bus0, bus1). They replaced those node vectors
    before devv wrote its raw, and max() skipped the resulting NaN silently. Unchecked or partly checked here: 14 devices
    (s2d_slot's xm1.xma, xm2.xma, xcx, xcy, xlpc, xlnc, xclp, xcln, xtpn, xtpp, xtnn, xtnp; the bus resistors xrb0, xrb1).
    At 02a1852d (where ../devv_5v5_ff_m40.txt and ../devv_5v5_ss_125.txt were made) no meas name equalled a slot node.
 2. The glue cells' quoted parameter expressions (ad='int((nf+1)/2) * W/nf * 0.18u') were split into fake nodes, so the
    cell name read as W' and their transistors were never checked: 104 here (level_shift_5v 64, hv_inv_1 20, xgate 20),
    136 at 02a1852d. These include the 5 V latches and the analog switches.
 3. The PDK standard cells (gf180mcu_as_sc_mcu7t3v3) were not opened: 180 transistors here; at 02a1852d inv_2 x8,
    inv_4 x20, tap / diode / fillcap.
 Before: 271 devices (first run of this rerun), 96 (02a1852d: ../devv_5v5_ff_m40.txt) / 103 (../devv_5v5_ss_125.txt).
 Both earlier files therefore left the glue and standard cells unchecked; their claim "every device of slot_16"
 (SUMMARY.md criterion 2) did not hold.
ss 125 C (same command with "5.5 ss 125", three parallel processes, final devv.py): devv_5v5_ss_125_split.txt and
_by_model.txt. 555 devices, 0 without node data in all three cases; worst 5.500 V (the ring) on 5 V / 6 V devices, 3.300 V on
the 3.3 V standard cells, MOS capacitors <= 1.22 V, resistors <= 0.043 V. ../devv_5v5_ff_m40.txt and ../devv_5v5_ss_125.txt
are marked superseded (first line).
