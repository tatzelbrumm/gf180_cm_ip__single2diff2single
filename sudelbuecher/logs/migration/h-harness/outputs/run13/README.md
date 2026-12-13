# Run 13 final chip GDS

`gf180mcu_ocd_chipalooza_final.gds.gz`: Tim's main cce0874 + gf180_cm_slot16 main a3e981e, with fill, top cell gf180mcu_ocd_chipalooza, md5 in MD5SUMS. Same file as gds/gf180mcu_ocd_chipalooza_final.gds.gz on branch chipalooza_artifacts_run13 (63c2cd1, bundle in ../../fork_bundles/chipalooza_artifacts_run13/). check_chip_final.log: slot_16 and both pads XOR 0 against the package; art boxes read from the slot (aloisius_art: no fill; papst_text: 5 COMP fill cells in a gap of its own NDMY).

`gf180mcu_ocd_chipalooza.extracted.spice.xz`: make extract-top (rc 0, 1639 s, as committed: no locking patch needed), netlist/layout/gf180mcu_ocd_chipalooza.spice.

`lvs-top.log.xz`, `comp_gf180mcu_ocd_chipalooza.lvs-top.out.xz`: make lvs-top as committed (no workaround): runs to the end; Netlists do not match, layout 841 devices / 1905 nets, reference 757 / 1848.

`lvs-top.padspice.log.xz`: lvs-top with the two slot 16 pads' spice read in as well (`padspice_applied.diff`, scratch only): same counts as without.

`gf180mcu_padframe.extracted.spice.xz`, `comp_gf180mcu_padframe.out.xz`, logs: make extract-padframe (rc 0, 834 s) and make lvs-padframe as committed.
