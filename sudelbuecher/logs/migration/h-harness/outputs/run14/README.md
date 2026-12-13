# Run 14 (Tim's main cce0874 + gf180_cm_slot16 main d5da800)

`gf180mcu_ocd_chipalooza_final.gds.gz`: final chip GDS with fill, top cell gf180mcu_ocd_chipalooza (md5 in MD5SUMS). Same flow as run 13: PDK overlay with the three new analog pad types; KLayout CONTEXT_INFO cells of slots 1 and 12 stripped before gds-final (Magic 8.3.706). `check_chip_final.log`: slot_16 and both pads against the package; fill inside the art boxes (positions read from the slot).

Extraction and LVS (as committed): `gf180mcu_ocd_chipalooza.extracted.spice.xz`, `gf180mcu_padframe.extracted.spice.xz`, `comp_gf180mcu_padframe.out.xz`, logs and statuses. lvs-top: Circuit 1 contains 841 devices, Circuit 2 contains 757 devices. Circuit 1 contains 1905 nets,    Circuit 2 contains 1848 nets.  lvs-padframe: Circuit 1 contains 522 devices, Circuit 2 contains 438 devices. Circuit 1 contains 435 nets,    Circuit 2 contains 383 nets. 
