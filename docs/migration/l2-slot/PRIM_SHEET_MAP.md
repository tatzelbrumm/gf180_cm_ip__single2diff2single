# Primitive-to-schematic map: MOSFET primitives and their instances on the sheets under slot_16.sch

Session `l2-slot`, 2026-12-03; repartition task phase 1 item 5 (`docs/launch/l2_s16_core_REPARTITION_TASK.md` on
`migration` @ `eec51b5e`, owner). Part of `S16_CORE_PARTITION.md` (section 6 there).

- **Sheets:** `migration` @ `eec51b5e` (the owner's hand edits `e218eb73` included). Netlisted once more with
  g2-slot's checker (`python3 scripts/g2slot/check_sheets.py` on that checkout): 13 sheets, **TOTAL MISMATCHES 0** [V].
- **Primitives:** as the layout is built now: `s16_core` (`macros/s16_core/layout/klayout/s16_core.gds`), `s16_bg`
  (`eed32728`'s layout, with `bg_npair_slot` @ `2686c53`, not l1-nmos-arrays' new stacked `69808bb`, which is on
  hold), `slot_16` (`l2s_pd`, `l2s_do`, the bypass capacitors) and `s16_ctrl` (glue cells, whole cells). Library
  folders and commits as pinned in `scripts/l2_slot/prims.py`; the `l2s_*` cells are mine
  (`macros/s16_core/layout/klayout/prims/`, `scripts/l2_slot/extra_prims.py`).
- **Finger / row index:** from each primitive's own placement data (JSON at its commit). PMOS mirror arrays: pair
  slots `r<row>c<column>` (two fingers each). PMOS rows: device order from the left. NMOS rows: finger order from
  the left. Glue cells: the layout instance in `s16_ctrl`.
- **Images:** a copy of each sheet with a box and label in its primitive's colour around every mapped instance,
  exported by xschem (headless, light colours, as g2-slot's `render_sheet.sh`). Files are
  `render/<sheet>_prims.svg` and `.png` next to this file, and the copy's name shows in the title block. The sheets
  themselves are unchanged. Resistors, PNPs and block symbols are not boxed (not MOSFETs). The MOS capacitors CB,
  CBM, CBR are boxed.
- **Regenerate:** `git worktree add --detach /tmp/mig origin/migration; python3 scripts/l2_slot/prim_sheet_map.py
  /tmp/mig docs/migration/l2-slot/render > map.md`.

## 1. Map by primitive cell

Position = the instance's origin on the sheet (xschem units). Finger / row index = inside the primitive (its own placement data: the slot matrix of the PMOS mirror arrays, row order of the PMOS rows, finger order of the NMOS rows from the left), as the primitive is built now.

**`pmos_oa_mirror`** (macros/l1_pmos_primitives @ ff6264e; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | P0 | 480, -920 | pair slots r1c5 (1 of 3 x 12) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | P8 | 600, -920 | pair slots r0c4 r0c9 r2c2 r2c7 (4 of 3 x 12) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | P2 | 760, -920 | pair slots r1c6 (1 of 3 x 12) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PO0 | 400, -880 | pair slots r0c7 r0c8 r1c0 r1c1 r1c4 r1c7 r1c10 r1c11 r2c3 r2c4 (10 of 3 x 12) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PO1 | 880, -880 | pair slots r0c0 r0c1 r0c5 r1c2 r1c3 r1c8 r1c9 r2c6 r2c10 r2c11 (10 of 3 x 12) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PO2 | 1360, -880 | pair slots r0c2 r0c3 r0c6 r0c10 r0c11 r2c0 r2c1 r2c5 r2c8 r2c9 (10 of 3 x 12) |  |

**`pmos_oa_cascodes`** (macros/l1_pmos_primitives @ ff6264e; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | P0C | 480, -800 | device 4 of 6 in the row, left to right |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | P8C | 600, -800 | device 3 of 6 in the row, left to right |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | P2C | 760, -800 | device 5 of 6 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | POC0 | 400, -760 | device 1 of 6 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | POC1 | 880, -760 | device 2 of 6 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | POC2 | 1360, -760 | device 6 of 6 in the row, left to right |  |

**`pmos_slot_switches`** (macros/l1_pmos_primitives @ ff6264e; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | SVPG | 300, -920 | device 4 of 7 in the row, left to right |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | SPG | 810, -920 | device 5 of 7 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PS0 | 400, -640 | device 1 of 7 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PS1 | 880, -640 | device 2 of 7 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PS2 | 1360, -640 | device 3 of 7 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | TSP | 200, -180 | device 6 of 7 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | SPU | 360, -180 | device 7 of 7 in the row, left to right |  |

**`pmos_rb_tails`** (macros/l1_pmos_primitives @ ff6264e; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | BP | 600, -900 | device 1 of 5 in the tail row, 4 fingers |  |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | PBNC | 760, -900 | device 3 of 5 in the tail row, 4 fingers |  |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | MDPBN | 440, -900 | TD0 + TD1 (row-end dummies) | drawn as TD0 + TD1 (2 x W 4 L 4, gate vbp) |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | BT | 1210, -1140 | device 2 of 5 in the tail row, 4 fingers |  |

**`pmos_rb_tubs`** (macros/l1_pmos_primitives @ ff6264e; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | BA | 1110, -690 | device 1 of 2 in the row, left to right |  |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | BB | 1350, -690 | device 2 of 2 in the row, left to right |  |

**`oa_npair_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | M10 | 480, -320 | finger 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26, 28 of 29 (pattern ABAABAABAABAABAABAABAABAABA) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | M11 | 600, -320 | finger 3, 6, 9, 12, 15, 18, 21, 24, 27 of 29 (pattern ABAABAABAABAABAABAABAABAABA) |  |

**`oa_triode_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MCL | 480, -200 | finger 3, 4 of 6 (pattern *SLLS*) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MCS | 760, -200 | finger 2, 5 of 6 (pattern *SLLS*) |  |

**`oa_nsmall_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MS2 | 240, -200 | finger 2 of 4 (pattern MC10 | MS2 | SKS | MS3) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MS3 | 280, -560 | finger 4 of 4 (pattern MC10 | MS2 | SKS | MS3) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MC10 | 480, -560 | finger 1 of 4 (pattern MC10 | MS2 | SKS | MS3) |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | SKS | 160, -400 | finger 3 of 4 (pattern MC10 | MS2 | SKS | MS3) |  |

**`nmirror_rb_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | MDTN7 | 1240, -400 | the row's dummy fingers | drawn as the row's end dummies (W 2.4 L 6, gate ni) |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | NI | 440, -220 | finger 2, 3, 5, 7, 8 of 11 (pattern IIPIPII + SF) |  |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | NBP | 560, -220 | finger 4, 6 of 11 (pattern IIPIPII + SF) |  |
| `macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch` | SF | 500, -220 | finger 10, 11 of 11 (pattern IIPIPII + SF) |  |

**`nmirror_bd_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | BD | 1150, -200 | finger 2, 3, 8, 9 of 10 (pattern ABBA) |  |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | BM | 1310, -200 | finger 4, 5, 6, 7 of 10 (pattern ABBA) |  |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | MDM[1:0] | 1800, -480 | the row's dummy fingers | drawn as the row's end dummies (one W 3 L 6 in all, gate bd) |

**`nfold_rb_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | BNC | 800, -220 | finger 7 of 7 (pattern FFFF + BNC) |  |
| `macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch` | F | 380, -520 | finger 2, 3, 4, 5 of 7 (pattern FFFF + BNC) |  |

**`nsw_rb_slot`** (macros/nmos_primitives @ 2686c53; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | TGN | 200, -520 | finger 1 of 4 (pattern TGN TDN SPDcm | SPDref) |  |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | TDN | 200, -220 | finger 2 of 4 (pattern TGN TDN SPDcm | SPDref) |  |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | SPD | 920, -200 | finger 3 of 4 (pattern TGN TDN SPDcm | SPDref) |  |
| `macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch` | SPD | 380, -220 | finger 4 of 4 (pattern TGN TDN SPDcm | SPDref) |  |

**`l2s_su_oa`** (macros/s16_core/layout/klayout/prims; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MS1A | 1140, -960 | device 1 of 2 in the row, left to right |  |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | MS1B | 1140, -880 | device 2 of 2 in the row, left to right |  |

**`l2s_tgp`** (macros/s16_core/layout/klayout/prims; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | TGP | 320, -640 | device 1 of 1 in the row, left to right |  |

**`l2s_tsn`** (macros/s16_core/layout/klayout/prims; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | TSN | 200, -300 | finger 1 of 1 (pattern TSN) |  |

**`capb_cb`** (macros/passives @ a242703; in s16_core)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | CB | 1470, -170 | one MOS capacitor |  |

**`pmos_bg_mirror`** (macros/l1_pmos_primitives @ ff6264e; in s16_bg)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | PB | 480, -920 | pair slots r0c3 r1c2 (2 of 2 x 6) |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | PA | 990, -920 | pair slots r0c2 r1c3 (2 of 2 x 6) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PB0 | 600, -880 | pair slots r0c4 r1c1 (2 of 2 x 6) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PB1 | 1080, -880 | pair slots r0c0 r1c5 (2 of 2 x 6) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PB2 | 1560, -880 | pair slots r0c5 r1c0 (2 of 2 x 6) |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PBV | 1840, -880 | pair slots r0c1 r1c4 (2 of 2 x 6) |  |

**`pmos_bg_cascodes`** (macros/l1_pmos_primitives @ ff6264e; in s16_bg)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | PBC | 480, -800 | device 2 of 3 in the row, left to right |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | PAC | 990, -800 | device 1 of 3 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PBCV | 1840, -760 | device 3 of 3 in the row, left to right |  |

**`pmos_bg_leg_cascodes`** (macros/l1_pmos_primitives @ ff6264e; in s16_bg)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PBC0 | 600, -760 | device 1 of 3 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PBC1 | 1080, -760 | device 2 of 3 in the row, left to right |  |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | PBC2 | 1560, -760 | device 3 of 3 in the row, left to right |  |

**`bg_npair_slot`** (macros/nmos_primitives @ 2686c53; in s16_bg)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | NB | 480, -440 | finger 3, 4 of 6 (pattern ABBA) |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | NA | 990, -440 | finger 2, 5 of 6 (pattern ABBA) |  |

**`bg_nsmall_slot`** (macros/nmos_primitives @ 2686c53; in s16_bg)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | MS2 | 280, -440 | finger 2 of 3 (pattern MS2 | SKS | MS3) |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | MS3 | 320, -560 | finger 3 of 3 (pattern MS2 | SKS | MS3) |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | SKS | 200, -200 | finger 1 of 3 (pattern MS2 | SKS | MS3) |  |

**`l2s_su_bg`** (macros/s16_core/layout/klayout/prims; in s16_bg)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | MS1A | 1660, -960 | device 1 of 2 in the row, left to right |  |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | MS1B | 1660, -880 | device 2 of 2 in the row, left to right |  |

**`l2s_pd`** (macros/s16_core/layout/klayout/prims; in slot_16)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/slot_16/schematic/xschem/slot_16.sch` | PDV | 2040, -530 | segment finger 1 (vcm - vss) |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | PDR | 2040, -410 | segment finger 2 (vss - vref) |  |

**`l2s_do`** (macros/s16_core/layout/klayout/prims; in slot_16)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO0 | 3160, -750 | row 0, segment 1, finger 1 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO1 | 3160, -630 | row 0, segment 1, finger 2 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO2 | 3160, -510 | row 0, segment 2, finger 1 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO3 | 3160, -390 | row 0, segment 2, finger 2 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO4 | 3160, -270 | row 0, segment 3, finger 1 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO5 | 3160, -150 | row 0, segment 3, finger 2 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO6 | 3160, -30 | row 1, segment 1, finger 1 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO7 | 3160, 90 | row 1, segment 1, finger 2 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO8 | 3160, 210 | row 1, segment 2, finger 1 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO9 | 3160, 330 | row 1, segment 2, finger 2 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO10 | 3160, 450 | row 1, segment 3, finger 1 |  |
| `macros/slot_16/schematic/xschem/slot_16.sch` | DO11 | 3160, 570 | row 1, segment 3, finger 2 |  |

**`capb_vcm`** (macros/passives @ a242703; in slot_16)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bypass_rb.sch` | CBM | 300, -220 | one MOS capacitor |  |

**`capb_vref`** (macros/passives @ a242703; in slot_16)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bypass_rb.sch` | CBR | 500, -220 | one MOS capacitor |  |

**`hv_inv_1`** (macros/glue/hv_inv_1; in s16_ctrl)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XH1 | 1400, -400 | layout instance XH1 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XH2 | 1920, -810 | layout instance XH2 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ls5.sch` | XO | 1200, -840 | layout instance XLLD_XO, XLLX_XO, XLSB_XO, XLBD_XO, XLRC_XO, XLE_XO, XLO_XO, XLS_XO in s16_ctrl | glue cell, whole |

**`level_shift_5v`** (macros/glue/level_shift_5v; in s16_ctrl)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/s16_ctrl/schematic/xschem/s16_ls5.sch` | XL | 780, -870 | layout instance XLLD_XL, XLLX_XL, XLSB_XL, XLBD_XL, XLRC_XL, XLE_XL, XLO_XL, XLS_XL in s16_ctrl | glue cell, whole |

**`std_inv_2`** (macros/glue/std_inv_2; in s16_ctrl)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XI3 | 360, -900 | layout instance XM_XI3 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XIE | 360, -740 | layout instance XM_XIE in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XIE2 | 780, -710 | layout instance XM_XIE2 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XIS | 1620, -810 | layout instance XM_XIS in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XIM | 1620, -650 | layout instance XM_XIM in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XIX | 1620, -490 | layout instance XM_XIX in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XIB | 1620, -330 | layout instance XM_XIB in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ls5.sch` | XI | 360, -900 | layout instance XLLD_XI, XLLX_XI, XLSB_XI, XLBD_XI, XLRC_XI, XLE_XI, XLO_XI, XLS_XI in s16_ctrl | glue cell, whole |

**`std_nand2_2`** (macros/glue/std_nand2_2; in s16_ctrl)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XAS | 1200, -840 | layout instance XM_XAS in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XAM | 1200, -680 | layout instance XM_XAM in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XAF | 1200, -520 | layout instance XM_XAF in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XAX | 1200, -360 | layout instance XM_XAX in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XAB | 1200, -200 | layout instance XM_XAB in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XT1 | 2040, -780 | layout instance XM_XT1 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XT2 | 2040, -620 | layout instance XM_XT2 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XT3 | 2040, -460 | layout instance XM_XT3 in s16_ctrl | glue cell, whole |

**`std_nor2_2`** (macros/glue/std_nor2_2; in s16_ctrl)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XNV | 780, -870 | layout instance XM_XNV in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XOLD | 2460, -750 | layout instance XM_XOLD in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XOLX | 2460, -590 | layout instance XM_XOLX in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XOSB | 2460, -430 | layout instance XM_XOSB in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XOBD | 2460, -270 | layout instance XM_XOBD in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XORC | 2460, -110 | layout instance XM_XORC in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_mode.sch` | XOOA | 2460, 50 | layout instance XM_XOOA in s16_ctrl | glue cell, whole |

**`xgate`** (macros/glue/xgate; in s16_ctrl)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT1 | 1400, -180 | layout instance XT1 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT2 | 1400, 40 | layout instance XT2 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT3 | 1400, 260 | layout instance XT3 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT4 | 1400, 480 | layout instance XT4 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT5 | 1400, 700 | layout instance XT5 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT6 | 1920, -590 | layout instance XT6 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT7 | 1920, -370 | layout instance XT7 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT8 | 1920, -150 | layout instance XT8 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT9 | 1920, 70 | layout instance XT9 in s16_ctrl | glue cell, whole |
| `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch` | XT10 | 1920, 290 | layout instance XT10 in s16_ctrl | glue cell, whole |

**`(not drawn)`** (-; in -)

| sheet | instance | x, y | finger / row index | note |
| --- | --- | --- | --- | --- |
| `macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch` | MDTN6 | 1100, -400 | - | not drawn |
| `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch` | MDT[1:0] | 1800, -1060 | - | not drawn |

## 2. Annotated sheets

**slot_16** (`macros/slot_16/schematic/xschem/slot_16.sch`)

![slot_16](render/slot_16_prims.png) ([SVG](render/slot_16_prims.svg))

**oa_core_pd** (`macros/oa_core_pd/schematic/xschem/oa_core_pd.sch`)

![oa_core_pd](render/oa_core_pd_prims.png) ([SVG](render/oa_core_pd_prims.svg))

Primitive devices with no instance on this sheet (dummies): `pmos_oa_mirror`: DE0_r0 (vdd vdd vdd, W 4 L 4); DE25_r0 (vdd vdd vdd, W 4 L 4); DP0_r1c5 (vpg vdd vdd, W 4 L 4); DE0_r1 (vdd vdd vdd, W 4 L 4); DE25_r1 (vdd vdd vdd, W 4 L 4); DE0_r2 (vdd vdd vdd, W 4 L 4); DE25_r2 (vdd vdd vdd, W 4 L 4) | `oa_npair_slot`: finger 1: gate vnc, diffusions vres / vres; finger 29: gate vnc, diffusions vres / vres | `oa_triode_slot`: finger 1: gate vbr, diffusions vbr / vbr; finger 6: gate vbr, diffusions vbr / vbr.

**bg_core_pd** (`macros/bg_core_pd/schematic/xschem/bg_core_pd.sch`)

![bg_core_pd](render/bg_core_pd_prims.png) ([SVG](render/bg_core_pd_prims.svg))

Primitive devices with no instance on this sheet (dummies): `pmos_bg_mirror`: DE0_r0 (vdd vdd vdd, W 6 L 4); DE13_r0 (vdd vdd vdd, W 6 L 4); DE0_r1 (vdd vdd vdd, W 6 L 4); DE13_r1 (vdd vdd vdd, W 6 L 4) | `bg_npair_slot`: finger 1: gate vss, diffusions vss / vss; finger 6: gate vss, diffusions vss / vss.

**bias_dist_pd** (`macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch`)

![bias_dist_pd](render/bias_dist_pd_prims.png) ([SVG](render/bias_dist_pd_prims.svg))

Primitive devices with no instance on this sheet (dummies): `pmos_oa_mirror`: DE0_r0 (vdd vdd vdd, W 4 L 4); DE25_r0 (vdd vdd vdd, W 4 L 4); DP0_r1c5 (vpg vdd vdd, W 4 L 4); DE0_r1 (vdd vdd vdd, W 4 L 4); DE25_r1 (vdd vdd vdd, W 4 L 4); DE0_r2 (vdd vdd vdd, W 4 L 4); DE25_r2 (vdd vdd vdd, W 4 L 4) | `pmos_bg_mirror`: DE0_r0 (vdd vdd vdd, W 6 L 4); DE13_r0 (vdd vdd vdd, W 6 L 4); DE0_r1 (vdd vdd vdd, W 6 L 4); DE13_r1 (vdd vdd vdd, W 6 L 4).

**pad_ref_rb** (`macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch`): no MOSFET or glue instance (hierarchy only)

**bias_tree_rb** (`macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch`)

![bias_tree_rb](render/bias_tree_rb_prims.png) ([SVG](render/bias_tree_rb_prims.svg))

Primitive devices with no instance on this sheet (dummies): `nmirror_rb_slot`: finger 1: gate ni, diffusions vss / vss; finger 9: gate ni, diffusions vss / vss | `pmos_rb_tails`: TD0 (vdd vbp vdd, W 4 L 4, 4 fingers); TD1 (vdd vbp vdd, W 4 L 4, 4 fingers) | `nfold_rb_slot`: finger 1: gate vbnc, diffusions vdd / vdd; finger 6: gate vbnc, diffusions vdd / vdd.

**vcm_rb** (`macros/pad_ref_rb/schematic/xschem/vcm_rb.sch`)

![vcm_rb](render/vcm_rb_prims.png) ([SVG](render/vcm_rb_prims.svg))

Primitive devices with no instance on this sheet (dummies): `pmos_rb_tails`: TD0 (vdd vbp vdd, W 4 L 4, 4 fingers); TD1 (vdd vbp vdd, W 4 L 4, 4 fingers) | `nmirror_bd_slot`: finger 1: gate bd, diffusions vss / vss; finger 10: gate bd, diffusions vss / vss.

**vref_s2d_rb** (`macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch`)

![vref_s2d_rb](render/vref_s2d_rb_prims.png) ([SVG](render/vref_s2d_rb_prims.svg))

Primitive devices with no instance on this sheet (dummies): `nfold_rb_slot`: finger 1: gate vbnc, diffusions vdd / vdd; finger 6: gate vbnc, diffusions vdd / vdd | `nmirror_rb_slot`: finger 1: gate ni, diffusions vss / vss; finger 9: gate ni, diffusions vss / vss.

**bypass_rb** (`macros/pad_ref_rb/schematic/xschem/bypass_rb.sch`)

![bypass_rb](render/bypass_rb_prims.png) ([SVG](render/bypass_rb_prims.svg))

**s16_ctrl** (`macros/s16_ctrl/schematic/xschem/s16_ctrl.sch`)

![s16_ctrl](render/s16_ctrl_prims.png) ([SVG](render/s16_ctrl_prims.svg))

**s16_mode** (`macros/s16_ctrl/schematic/xschem/s16_mode.sch`)

![s16_mode](render/s16_mode_prims.png) ([SVG](render/s16_mode_prims.svg))

**s16_ls5** (`macros/s16_ctrl/schematic/xschem/s16_ls5.sch`)

![s16_ls5](render/s16_ls5_prims.png) ([SVG](render/s16_ls5_prims.svg))

