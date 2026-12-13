# Run 13 final chip GDS

`gf180mcu_ocd_chipalooza_final.gds.gz`: Tim's main cce0874 + gf180_cm_slot16 main a3e981e, with fill, top cell gf180mcu_ocd_chipalooza, md5 in MD5SUMS. Same file as gds/gf180mcu_ocd_chipalooza_final.gds.gz on branch chipalooza_artifacts_run13 (63c2cd1, bundle in ../../fork_bundles/chipalooza_artifacts_run13/). check_chip_final.log: slot_16 and both pads XOR 0 against the package; art boxes read from the slot (aloisius_art: no fill; papst_text: 5 COMP fill cells in a gap of its own NDMY).

`gf180mcu_ocd_chipalooza.extracted.spice.xz`: make extract-top (rc 0, 1639 s, as committed: no locking patch needed), netlist/layout/gf180mcu_ocd_chipalooza.spice.

`lvs-top.log.xz`, `comp_gf180mcu_ocd_chipalooza.lvs-top.out.xz`: make lvs-top as committed (no workaround): runs to the end; Netlists do not match, layout 841 devices / 1905 nets, reference 757 / 1848.

`lvs-top.padspice.log.xz`: lvs-top with the two slot 16 pads' spice read in as well (`padspice_applied.diff`, scratch only): same counts as without.

`gf180mcu_padframe.extracted.spice.xz`, `comp_gf180mcu_padframe.out.xz`, logs: make extract-padframe (rc 0, 834 s) and make lvs-padframe as committed.

`drc/`: COMPLETE drc-final merge, 19 of 19 deck groups, all rc 0, 18:28 UTC (the `rest` group was OOM-killed at 11:19 while run 14 ran in parallel and was rerun alone). 4900 items in 26 rules: design 4558 in 25 rules, fill/density 342 (DPF.1); per rule identical to run 14 (only the uniquifying cell prefix differs, Y1_ vs ZZ_). Inside slot 16's box: **MSLOT5.1** (Metal5 wider than 30 um without slots), 1 item, chip (1621.76..1666.62, 2006.795..2108.635) = slot x 1246..1290.86, y 251.1..353.0: the slot's vdd_5v0 Metal5 pin plate (28.25 um wide in a3e981e, 15.25 um in 05e0f3ab) merges at the slot edge with the frame's solid Metal5 (project_control_area, chip x 1647.7..1668.6) into a 44.86 x 101.84 um plate. Not seen by the interface DRC (it has no frame). Nothing else in slot 16 or the pad boxes; metal1 clean.
