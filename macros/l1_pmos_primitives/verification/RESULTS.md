# Check results of the PMOS primitives (written by scripts/primitives/pmos_build.py)

| Cell | Size um | KLayout DRC, PDK deck, level macro | KLayout LVS, check_ports, combine | Negative LVS test | Run |
| --- | --- | --- | --- | --- | --- |
| `pmos_unit_array4` | 38.44 x 132.8 | clean (`macros/l1_pmos_primitives/verification/drc/pmos_unit_array4.klayout.drc/pmos_unit_array4.lyrdb`) | match (`macros/l1_pmos_primitives/verification/lvs/pmos_unit_array4/pmos_unit_array4.lvs.log`) | fails as expected, labels u1_x <-> u1_y (`macros/l1_pmos_primitives/verification/lvs/pmos_unit_array4_negative/pmos_unit_array4.lvs.log`) | 2026-12-01 15:39 UTC |
| `pmos_unit_array6` | 52.32 x 116.8 | clean (`macros/l1_pmos_primitives/verification/drc/pmos_unit_array6.klayout.drc/pmos_unit_array6.lyrdb`) | match (`macros/l1_pmos_primitives/verification/lvs/pmos_unit_array6/pmos_unit_array6.lvs.log`) | fails as expected, labels u0_gp <-> u0_gn (`macros/l1_pmos_primitives/verification/lvs/pmos_unit_array6_negative/pmos_unit_array6.lvs.log`) | 2026-12-01 15:39 UTC |
