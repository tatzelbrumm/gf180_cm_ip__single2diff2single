# Checks of the ring-widened wide pads (session l2-input-pad, 2026-12-02)

`gf180_cm_io__asig_in_wr4_4` (155 um, the pad of the delivered layout) and `gf180_cm_io__asig_in_wr4_3` (145 um, for
the unfinished compaction, `../pad_wr4_3/`), made by `scripts/layout/make_pad_lohi.py <lo> <hi>` from
g1-pad-devices' `gf180_cm_io__asig_in_w4_4`.

| Check | Command | File | Result |
| --- | --- | --- | --- |
| supply bands one net each | `python3 -I macros/gf180_cm_io/scripts/rail_groups.py <gds> <cell>` | `rail_groups.txt` | RAILS_JOINED [V] |
| Magic + netgen LVS against the pad netlist, plain extraction (the harness's way) | `NOTOPPORTS=0 bash macros/gf180_cm_io/scripts/lvs_magic.sh <gds> <cell> macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice gf180_cm_io__asig_in <dir>` | `magic_lvs_plain/*.lvs.out` | MATCH [V] |
| KLayout DRC, PDK deck, all but density / antenna | `klayout -b -r .../gf180mcu.drc ... -rd decks=all,-density,-antenna` | `*.drc.lyrdb` | 0 items [V] |
| contacts, w4_4 against wr4_4 (155 um only) | `scripts/layout/check_pad_contacts.py <w4_4> ... <wr4_4> ...` | `contacts_vs_w4_4.txt` | all nets keep every contact except the 1832 contacts of the old VSS ring, which were moved and redrawn on purpose; the ng / pg "FAIL" lines are expected here, because the bare pad has no gate ties and that rule applies only to the integrated layout [V] |
