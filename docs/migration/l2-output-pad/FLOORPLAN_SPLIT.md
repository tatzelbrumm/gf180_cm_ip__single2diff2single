# Output pad split, option (c): floorplans (session l2-output-pad, 2026-12-03, plan)

**Option (c) is the working assumption.** The coordinator set it at 13:15 UTC (`docs/migration/coordinator/STATUS.md`,
`migration` bb445f6a) because the owner has not yet answered. Option (c) is G+AB with the pass switch XPS:
- 7 crossing nets `en_hvd vfb vabp a vcn2 b vabn` at pad x 26..56;
- 5 added devices: XPIP, XPIN, XPDH1, XPDH2, XPS;
- the proposal is `PARTITION_75UM.md`.

It is reversible to G7. The five devices would come out of the pad part, and `en_bd` would replace `vcn2`, `vabp`
and `vabn` on the crossing.

**This is a plan only:** placement and checks. There is no routing and no final layout before g2-output-pad's three
sheets are accepted.

| What | Command | Output |
| --- | --- | --- |
| plan cells (the divided cells re-made with the l1 generators, true sizes) | `python3 scripts/l2_output_pad/plan_split_cells.py` | `macros/gf180mcu_IOPadDiff2Single/layout/plan/prims/` |
| placement, checks, renders | `python3 scripts/l2_output_pad/plan_split.py` | `layout/plan/gf180mcu_IOPadDiff2Single_plan.gds.gz`, `layout/plan/d2s_slot_plan.gds.gz`, `render/plan_pad_part.png`, `render/plan_d2s_slot.png` |

Both commands need `export PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD` (and `USER=root` for the cells).

**Checks run by `plan_split.py`:**
- every cell lies inside its zone (pad: D0-D3 of `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`) or inside the box;
- the cell outlines are at least 1 um apart, except the pairs taken over from the DRC-clean 155 um layout;
- the Metal1 / Metal2 of the placed cells keep the spacing rule to the pad's own Metal1 / Metal2;
- there is no Metal3 or Via2 in the frame-strip keep-out.

**All checks pass.** The pad part has no Metal1 or Metal2 closer than the rule to the pad's own metal.

## 1. Pad part on the standard 75 um `gf180_cm_io__asig_out`

Pad coordinates in um, with the core edge at y = 350. Base cell: `macros/gf180_cm_io/layout/gf180_cm_io__asig_out.gds.gz`
(CDM block in place).

| instance | cell | x0 .. x1 | y0 .. y1 | size | why here |
| --- | --- | --- | --- | --- | --- |
| Xnab | `d2s_nab_pad` | 2.60 .. 18.52 | 211.00 .. 229.66 | 15.92 x 18.66 | NCA ABN RN2: over the nrep stubs ng2 / ng3 (dabn) and ng0 / ng1 (b) |
| Xpsw | `d2s_psw_pad` | 19.60 .. 33.16 | 211.00 .. 225.81 | 13.56 x 14.81 | XSA XSABP XPIP XPS: XPS between a and the OP gates ag, beside the PMOS stubs |
| Xpab | `d2s_pab_pad` | 46.00 .. 56.14 | 211.00 .. 223.76 | 10.14 x 12.76 | ABP RP2: right of the PAD strap, ABP between ag and b |
| Xnsw | `d2s_nsw_pad` | 60.00 .. 69.44 | 211.00 .. 220.41 | 9.44 x 9.41 | XSB XSABN XPIN: over the ON stubs ng4..ng7 (b) |
| Xdio | `d2s_dio` | 31.60 .. 34.80 | 228.00 .. 243.68 | 3.20 x 15.68 | as in the 155 um layout |
| Xcma | `d2s_cma` | 2.60 .. 29.04 | 237.80 .. 264.17 | 26.44 x 26.37 | as in the 155 um layout |
| Xrsa | `d2s_rsa` | 29.65 .. 36.25 | 250.00 .. 259.40 | 6.60 x 9.40 | as in the 155 um layout |
| Xrsb | `d2s_rsb` | 39.00 .. 45.60 | 250.00 .. 259.40 | 6.60 x 9.40 | as in the 155 um layout |
| Xcmb | `d2s_cmb` | 46.20 .. 72.64 | 237.80 .. 264.17 | 26.44 x 26.37 | as in the 155 um layout (right edge 72.64: 0.14 um into D0's 2 um margin to the side tap ring; DRC to confirm) |
| Xpdh | `d2s_npdh30` | 3.00 .. 12.16 | 271.00 .. 306.48 | 9.16 x 35.48 | XPDH1 / XPDH2 (L 30) in D2, beside the left lane |


![pad part](../../../macros/gf180mcu_IOPadDiff2Single/render/plan_pad_part.png)

- **Area:** about 2610 um2 of cells in the 7960 um2 free zone. Everything uses Metal1 / Metal2 only; Metal3-5 are the
  pad's rails.
- **D0 keeps the 155 um layout's arrangement** (the same pad base coordinates). `nab`, `tubs` and `psw3` are replaced
  by their pad halves `d2s_nab_pad` and `d2s_pab_pad`, and by `d2s_psw_pad` (which takes XPIP and XPS). `d2s_nsw_pad`
  replaces `d2s_nsb` and takes XSABN and XPIN.
- **XPDH1 / XPDH2 at L 30 um, not 50 (for g2-output-pad).**
  - The L 50 cell (`d2s_npdh`, 55.5 x 9.2 um) carries Metal2 buses over its whole width. It fits no free rectangle
    without crossing the CDM block's Metal2 (x 45-50, y 312-333) or a lane.
  - At L 30 (`d2s_npdh30`, 35.5 x 9.2 um), turned, it fits D2 beside the left lane, as XPDE1 / XPDE2 were drawn in
    the 155 um layout (BACKANNOTATION).
  - [I] The pull-down then draws about 1.7 / 6.2 uA from the slot's `en_hvd` driver at 3.0 / 5.5 V, instead of
    1.0 / 3.7 uA.
- **Xcmb:** its right edge (72.64) is 0.14 um into D0's conservative 2 um margin to the side tap ring, as in the
  155 um layout. DRC at build time decides; the fallback is Xcmb 0.2 um left with Xrsb 0.2 um left.

**Core-edge pins:** Metal2, 0.38 um wide, y 348.4-350, labels on 36/10:

| pin | `en_hvd` | `vfb` | `vabp` | `a` | `vcn2` | `b` | `vabn` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pad x | 26 | 31 | 36 | 41 | 46 | 51 | 56 |
| slot y (162.355 - x) | 136.355 | 131.355 | 126.355 | 121.355 | 116.355 | 111.355 | 106.355 |

**Routing lanes** (marked on layer 255/0 in the plan GDS):

| lane | x | y | use |
| --- | --- | --- | --- |
| band | 0.5 .. 74.5 | 333.3 .. 348.4 | Metal1 jogs from the pins to the lanes (Metal2 is free over the whole width; the VSS tap ring's Metal1 starts at 348.8) |
| left | 12.5 .. 19.25 | 264.5 .. 333.3 | Metal2 down to D0: `en_hvd` (→ Xpsw, Xnsw, Xpdh), `a` (→ XPS in Xpsw), `vcn2` (→ XNCA in Xnab) |
| right | 52.5 .. 74.25 | 264.25 .. 333.3 | Metal2 down to D0: `vabp` (→ Xpab, XSABP in Xpsw), `b` (→ Xnsw, Xpab, Xcmb, the ON stubs), `vabn` (→ Xnab, Xnsw) |
| vfb | x 31 | 309.7 .. 350 | `vfb` straight down onto the `ana` stub (Metal2 free x 19.25-45.25, y 312-350) |

**Internal nets of the pad part** (Metal1 / Metal2 in D0):

| net | joins |
| --- | --- |
| `ag` | the 7 OP-gate stubs `pg0 pg1 pg2 pg4 pg5 pg6 pg7` (x 11.5-63.5, top y 209.6) with a Metal1 bar over the stub tops; Xcma; XSA, XPS (Xpsw); XABP (Xpab); XNCA (Xnab) |
| `b` | the ON stubs `ng0 ng1` (x 4.9-6.3) and `ng4..ng7` (x 66.9-70.1); Xcmb, XSB (Xnsw), XABP drain (Xpab), XABN source (Xnab) |
| `dabp` | stub `pg3` (`prep`, x 29.2-36.9), RP2 (Xpab) |
| `dabn` | stubs `ng2 ng3` (`nrep`, x 6.7-8.1), RN2 (Xnab) |
| `en_bdp` | XPIP (Xpsw) and XPIN (Xnsw) to XSB, XSABN (Xnsw) and XPS (Xpsw) |
| `pa`, `pb`, `PAD` | as in the 155 um layout: Xrsa / Xrsb to the PAD strap, Xdio, Xcma / Xcmb |
| DVDD / DVSS | Via2 taps to the rails over D0 (windows in ROOM_AND_LAYERS.md section 3), as in the 155 um layout |

## 2. `d2s_slot` in 155 x 135 um at slot (4.2, 2)

Box coordinates in um; slot coordinates are box coordinates plus (4.2, 2).

| instance | cell | x0 .. x1 | y0 .. y1 | size | why here |
| --- | --- | --- | --- | --- | --- |
| Xlcasc | `pmos_d2s_load_cascodes` | 6.00 .. 26.34 | 113.50 .. 134.12 | 20.34 x 20.62 | PCR drives a (pin y 119.4) |
| Xpabs | `d2s_pab_slot` | 27.50 .. 32.22 | 113.50 .. 126.26 | 4.72 x 12.76 | FPL (l1 / l2) next to PCL |
| Xbpc | `d2s_pbpc` | 27.50 .. 36.02 | 127.50 .. 133.97 | 8.52 x 6.47 | BPC (vbpc) next to the cascodes |
| Xedp | `d2s_edp` | 37.50 .. 49.00 | 112.00 .. 126.86 | 11.50 x 14.86 | XD3 drives en_hvd (pin y 134.4) |
| Xloads | `pmos_d2s_loads` | 6.00 .. 40.28 | 83.00 .. 105.88 | 34.28 x 22.88 | PL PR under their cascodes |
| Xedn | `d2s_edn3` | 41.30 .. 50.80 | 96.00 .. 105.31 | 9.50 x 9.31 | en_delay NMOS |
| Xpt2 | `d2s_ptails2` | 6.00 .. 29.84 | 52.00 .. 75.27 | 23.84 x 23.27 | PABN / PCN2 drive vabn / vcn2 (pins y 104.4 / 114.4) |
| Xnabs | `d2s_nab_slot` | 32.00 .. 47.14 | 56.00 .. 72.86 | 15.14 x 16.86 | NCL FNL (l1 / l2 / ndl) |
| Xptails | `pmos_d2s_bias_tails` | 6.00 .. 32.48 | 20.00 .. 42.52 | 26.48 x 22.52 | BP PBN PBNC |
| Xedc | `d2s_edc` | 34.00 .. 47.72 | 25.00 .. 38.81 | 13.72 x 13.81 | en_delay gate capacitor |
| Xunits | `d2s_units4` | 52.50 .. 88.22 | 5.00 .. 129.08 | 35.72 x 124.08 | A B C1 C2 (vinp vinn vref from the north edge, vfb from the west) |
| Xdeg | `deg_r4_ab` | 54.86 .. 85.86 | 44.99 .. 89.09 | 31.00 x 44.09 | in the units' channel, as in the 155 um layout |
| Xnmisc | `d2s_nmisc4` | 91.50 .. 150.10 | 1.50 .. 24.91 | 58.60 x 23.41 | TGN TDN TDI IEN BNC DC1-3 PDE1-2 (DC3 on vcn2) |
| Xtree | `nmirror_tree_pad` | 91.50 .. 150.74 | 30.50 .. 57.66 | 59.24 x 27.16 | NI NBP NABP NBPC BN (NABP drives vabp) |
| Xsink | `nsink_d2s_pad` | 91.50 .. 149.96 | 63.50 .. 88.41 | 58.46 x 24.91 | SX SY (x / y) |
| Xncasc | `d2s_ncasc2` | 91.50 .. 122.48 | 94.50 .. 123.96 | 30.98 x 29.46 | CX CY (x / y, l1, b) |
| Xinv1 | `std_inv_2` | 124.50 .. 128.72 | 101.50 .. 106.28 | 4.22 x 4.78 | en_3v3 -> ls_inn (slot vdd_3v3), en_3v3 from the north edge |
| Xinv2 | `std_inv_2` | 130.50 .. 134.72 | 101.50 .. 106.28 | 4.22 x 4.78 | ls_inn -> ls_inp |
| Xlsn | `d2s_lsn` | 124.50 .. 137.90 | 110.00 .. 125.86 | 13.40 x 15.86 | level shifter NMOS |
| Xlsp | `d2s_lsp2` | 139.50 .. 153.56 | 108.50 .. 127.61 | 14.06 x 19.11 | level shifter PMOS + XIEP |


![d2s_slot](../../../macros/gf180mcu_IOPadDiff2Single/render/plan_d2s_slot.png)

- **Fill:** cell outlines take 13478 um2 of 20925 um2 (64.4 %). `deg_r4_ab` sits in the units' channel, as in the
  155 um layout.
- **Column W (x 5.5-50.8)** holds the drivers of the crossing nets next to the west pins:
  - PCR for `a` (Xlcasc);
  - XD3 for `en_hvd` (Xedp);
  - PABN / PCN2 for `vabn` / `vcn2` (Xpt2);
  - the class-AB copy branch (Xpabs, Xnabs), the loads and the bias tails.
- **Column M** holds the front end; `vinp`, `vinn` and `vref` arrive from the north.
- **Column E (x 91.5-154.5)** holds the fold cascodes and sinks, the bias tree (NABP for `vabp`), `nmisc4` and the
  level shifter (`en_3v3` from the north).
- **Channels:**
  - between the rows of column W: 7.6 / 7.7 / 9.5 um;
  - between column W and M: 1.7-3.5 um;
  - between column M and E: 3.3 um;
  - between the rows of column E: 5.6-6.1 um.
  - Spare: column W below y 20 (44 x 18 um), and column E right of Xncasc below the shifter.
- **West pins (Metal2 stubs, x 0-1.2):** en_hvd 134.355, vfb 129.355, vabp 124.355, a 119.355, vcn2 114.355,
  b 109.355, vabn 104.355 (box y = slot y - 2). They enter the channel between Xlcasc / Xedp and Xloads / Xedn
  (y 105.9-112) or run in the west strip x 1.2-5.5.
- **Frame-strip keep-out:** no Metal3 or Via2 at slot x 0-4.52, y 102.4-147.3 (box x < 0.32, y 100.4-145.3, checked
  with 0.3 um added). Inside the box, everything west of x 5.5 is Metal1 / Metal2 only.
- **North and east ports**, as l2-slot asked (coordinator 13:22; claude/l2-slot b4e1a753). Each is a Metal2 stub at
  the edge with a label on 36/10:

  | port | edge | box | slot | why |
  | --- | --- | --- | --- | --- |
  | `vinp`, `vinn`, `vref` | north | x 62 / 68 / 74 | x 66.2 / 72.2 / 78.2 | above the units; from `s16_ctrl` / `pad_ref_rb` |
  | `en_3v3`, `en_3v3_b` | north | x 126.6 / 131 | x 130.8 / 135.2 | above the shifter; `en_3v3_b` is a lone stub |
  | `vdd`, `vss` | north | x 136.5-142.5 / 145.5-151.5 | x 140.7-146.7 / 149.7-155.7 | east of `l2s_pd` (x 128.8-136.04) and its Metal4 drop (x 138.8-139.8) |
  | `iref` | east | y 112 | y 114 | toward `bias_dist_pd` (slot x 179.2, y 101.5-134.6) |
  | `vdd3` | east | y 7-9 | y 9-11 | beside the west end of the `vdd_3v3` Metal5 trunk (y 9-17 from x 160) |

  - The cell uses Metal1, Via1 and Metal2 only (pre-check below). Supply drops and trunk extensions on Metal4 /
    Metal5 can cross it.
- **l2-slot's pre-check `p3d2s.py`** (claude/l2-slot b4e1a753, run in a detached worktree on
  `layout/plan/d2s_slot_plan.gds.gz`; output `results/p3d2s_plan.json`):
  - **outline: pass.** Top cell `d2s_slot`, 155 x 135, with nothing outside it. The plan's annotation layer was
    dropped for this.
  - **west pins: pass.** Seven Metal2 pins at slot y 136.355 .. 106.355, each reaching x 0 and 0.38 um high.
  - **strip: pass.** No Metal3 or Via2 in x < 0.32, y 100.415-145.295.
  - **layers:** Metal1 2135, Via1 87, Metal2 2031 um2; no Metal4 / Metal5.
  - **cell names: three reported clashes**: `std_inv_2`, `gf180mcu_as_sc_mcu7t3v3__inv_2` and
    `gf180mcu_as_sc_mcu7t3v3__tap_2`.
    - These are a false positive of the check. Compared layer by layer, their shapes and texts are identical to
      `slot_16`'s; both come from `macros/glue/std_inv_2/layout/std_inv_2.gds`.
    - `p3d2s.py` compares the copies with `LayoutDiff`, which also reports layers that exist in only one file's layer
      table. The plan file lacks 23/5, 30/10, 38/0, 40/0, 41/0, 42/0, 42/10, 46/0, 81/0, which `slot_16.gds` uses
      elsewhere.
    - Any `d2s_slot` GDS with a different layer set fails the same way. Reported to the coordinator for l2-slot.
- **Fallback:** 155 x 145 um (with `l2s_pd` moved) adds 10 um of height for channels if routing does not close.

## 3. Open before the layout proper

1. g2-output-pad's sheets for option (c) are accepted: `gf180mcu_IOPadDiff2Single`, `d2s_slot`, `d2s_sys`. The
   placement then follows the sheets' instance names. XPDH1 / XPDH2 at L 30 (section 1) is to be settled there.
2. The divided cells. The plan cells are made with the owners' generators and parameters, only the device lists
   divided. The final cells come from their owners:
   - l1-pmos-arrays: `pmos_d2s_classab_tubs` → ABP + RP2 and FPL;
   - l1-nmos-arrays: `nab_d2s_pad` → NCA ABN RN2 and NCL FNL;
   - this session: `d2s_psw_pad`, `d2s_nsw_pad`, `d2s_npdh30`, `d2s_pbpc`, `d2s_nmisc4`.
3. Router set-up for the two new regions: the pad part on the standard pad, and `d2s_slot` as a block of its own with
   pins on its edges. Then DRC, LVS against each sheet, lu_check and renders per part (PARTITION_75UM.md, "Next").
