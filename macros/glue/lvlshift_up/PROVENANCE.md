# Provenance of `lvlshift_up`

Taken unchanged from the PDK pad library `gf180mcu_ocd_io` as installed (open_pdks `1.0.588-128-ge7a6777`, `/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/`), source repository `https://github.com/RTimothyEdwards/gf180mcu_ocd_io` (commit `6e0e354` read for comparison), Apache-2.0 (`macros/glue/LICENSES/Apache-2.0.txt`), (c) Open Circuit Design, LLC. Owner's decision of 2026-12-02: the glue logic uses the infrastructure's level shifters (this cell), not `ls_up_fs`.

| file here | from | sha256 of the source |
| --- | --- | --- |
| `layout/magic/lvlshift_up.mag` | `libs.ref/gf180mcu_ocd_io/mag/lvlshift_up.mag` (copied) | `4f28acb9793db85ba6f5859cd5c84ddee8425d7b8be9280dbd92c4c4dc5cc289` |
| `layout/lvlshift_up.gds` | cell `lvlshift_up` of `libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds`, copied with KLayout, geometry and origin unchanged | `808c1961c157856e3eb8453a54e9509b12fcf9e8759451d2900efdad0da27370` (whole library GDS) |
| `netlist/source/lvlshift_up.spice` | devices XM1, XM3, XM5, XM6 of `subckt io_lvlshft` in `libs.ref/gf180mcu_ocd_io/spice/gf180mcu_ocd_io.spice` | `b2f09400e286a12bd8741a441320add35636ca78a1c3ac2cb46ece3942894667` |

What is added here, and why:
- The delivered layout cell has **no pin labels** and holds only the 6 V latch (io_lvlshft's 3.3 V input inverter
  XM2/XM4 sits in the pad cells that use it). `layout/lvlshift_up_glue.gds` is a wrapper cell: one instance of the
  unchanged `lvlshift_up` plus labels on Metal1 (34/10): DVDD, DVSS, IN, INB, OUT. The label points were found by
  KLayout connectivity extraction and confirmed by LVS (a wrong OUT / net1 choice would not match).
- Schematic and symbol (`schematic/xschem/`) are generated from the netlist by `macros/glue/scripts/spice2sch.py`.
- The user supplies INB (the complement of IN), for example from `std_inv_2` on the 3.3 V supply.
