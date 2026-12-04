# Output pad split, option (c): layout (session l2-output-pad, 2026-12-03)

**Option (c), G+AB + XPS** (owner, 3 Dec about 14:10, via the coordinator; g2-output-pad's sheets 7b459279 / 3165a258):
- 7 crossing nets `en_hvd vfb vabp a vcn2 b vabn` at pad x 26..56;
- 5 added devices: XPIP, XPIN, XPDH1, XPDH2, XPS;
- the proposal is `PARTITION_75UM.md`.

**Both parts are laid out, routed and checked** (2026-12-03, about 15:10 UTC):
- the pad part `gf180mcu_IOPadDiff2Single` on the standard 75 x 350 um `gf180_cm_io__asig_out`:
  `macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz`. It replaces the 155 um layout
  in that file; the 155 um layout stays in the history (`cfefa3e2`, `migration` 5b46acea) and is rebuilt by
  `build_wide.py`, which writes the same file name;
- `d2s_slot`, 155 x 135 um, for slot (4.2, 2): `macros/gf180mcu_IOPadDiff2Single/layout/klayout/d2s_slot.gds.gz`.

Results: section 3. The pad part carries XPS 40u / 0.7u nf 5, the sheet accepted on `migration` (a315b53d); all
checks of section 3 are rerun on it (16:10 UTC): unchanged except LU.4 of the pad part, 3.68 um (was 2.10 um at 8 um).

Cut G7 is kept as a configuration only (`SPLIT_CUT=g7` in the scripts); its pad part is not
built or pushed.

| What | Command | Output |
| --- | --- | --- |
| cells (the divided cells, made with the l1 generators; XPS as `d2s_pps`) | `python3 scripts/l2_output_pad/split_cells.py` | `layout/klayout/prims/` |
| pad part | `python3 scripts/l2_output_pad/build_split_pad.py` (about 20 s) | `layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz` |
| `d2s_slot` | `python3 scripts/l2_output_pad/build_d2s_slot.py` (about 25 s) | `layout/klayout/d2s_slot.gds.gz` |
| all checks, both parts | `L2SLOT=<checkout of claude/l2-slot> bash scripts/l2_output_pad/check_split.sh [--no-build]` | `verification/split/{pad,slot,sys}/` |

All commands run from the repository root and need `export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD`.
`check_split.sh` without `--no-build` rebuilds the cells and both parts first. **The rebuilds are byte-identical** to the
committed files (since 3 Dec about 16:30): GDS is written by `scripts/l2_output_pad/gdsio.py` without the write date in
BGNLIB / BGNSTR and gzipped with mtime 0 and no file name. Before that, a rebuild differed only in those timestamps;
the geometry was the same (XOR and labels: no difference, layouts and the ten split cells).

## 1. Pad part on the standard 75 um `gf180_cm_io__asig_out`

Pad coordinates in um, with the core edge at y = 350. Base cell: `macros/gf180_cm_io/layout/gf180_cm_io__asig_out.gds.gz`
(CDM block in place). One top cell `gf180mcu_IOPadDiff2Single`, PR boundary 0/0 = the pad's 75 x 350 um.

| instance | cell | x0 .. x1 | y0 .. y1 | size | devices, why here |
| --- | --- | --- | --- | --- | --- |
| Xnab | `d2s_nab_pad` | 2.60 .. 18.52 | 211.00 .. 229.66 | 15.92 x 18.66 | NCA ABN RN2: over the nrep stubs ng2 / ng3 (dabn) and ng0 / ng1 (b) |
| Xpsw | `d2s_psw_pad` | 19.60 .. 30.38 | 211.00 .. 218.47 | 10.78 x 7.47 | XSA XSABP XPIP: beside the PMOS gate stubs |
| Xpps | `d2s_pps` | 58.00 .. 67.62 | 222.40 .. 236.01 | 9.62 x 13.61 | XPS 40 / 0.7 um (5 x 8 um, the sheet since `migration` a315b53d) between a and the OP gates ag, with room to grow (below) |
| Xpab | `d2s_pab_pad` | 46.00 .. 56.14 | 211.00 .. 223.76 | 10.14 x 12.76 | ABP RP2: right of the PAD strap, ABP between ag and b |
| Xnsw | `d2s_nsw_pad` | 60.00 .. 69.44 | 211.00 .. 220.41 | 9.44 x 9.41 | XSB XSABN XPIN: over the ON stubs ng4..ng7 (b) |
| Xdio | `d2s_dio` | 31.60 .. 34.80 | 228.00 .. 243.68 | 3.20 x 15.68 | as in the 155 um layout |
| Xcma | `d2s_cma` | 2.60 .. 29.04 | 237.80 .. 264.17 | 26.44 x 26.37 | as in the 155 um layout |
| Xrsa | `d2s_rsa` | 29.65 .. 36.25 | 250.00 .. 259.40 | 6.60 x 9.40 | as in the 155 um layout |
| Xrsb | `d2s_rsb` | 39.00 .. 45.60 | 250.00 .. 259.40 | 6.60 x 9.40 | as in the 155 um layout |
| Xcmb | `d2s_cmb` | 46.20 .. 72.64 | 237.80 .. 264.17 | 26.44 x 26.37 | as in the 155 um layout; DRC clean at x 72.64 |
| Xpdh | `d2s_npdh30` | 3.00 .. 12.16 | 271.00 .. 306.48 | 9.16 x 35.48 | XPDH1 / XPDH2 (L 30, the sheet since 3165a258) in D2, turned |

![pad part](../../../macros/gf180mcu_IOPadDiff2Single/render/split_pad_part.png)

- **Metal:** everything is Metal1 / Metal2 (router of `build_pad.py`); Metal3-5 are the pad's rails. DVDD / DVSS:
  5 rings tapped in place with Via1 + Via2 stacks under the rails, 8 routed to rail windows.
- **XPS has its own cell `d2s_pps`, with room to grow** (coordinator, 3 Dec 14:32: "Leave room next to XPS in the pad
  part if you can, and tell me how wide XPS can get without moving other cells").
  - The switch row `d2s_psw_pad` keeps XSA, XSABP and XPIP; XPS's 8 um had set that row's height.
  - `d2s_pps` is a multi-finger PMOS with its own n-well and n+ ring on DVDD, source / drain alternating ag / a (ag
    outside), gate en_bdp. It sits in the largest free rectangle of D0: x 58..72.5, y 222.4..236.8.
  - Its width is a parameter: `XPS_W=<um> python3 scripts/l2_output_pad/split_cells.py`. At 8 um it is 2 x 4 um.
    From 16 um on it uses 8 um fingers: 13.61 um high, 3.12 + 1.30 nf um wide.
  - Built and checked with nothing else moved, at 8, 16, 32, 48 and 64 um (64 um = 8 x 8 um, 13.52 x 13.61): routing
    closes; KLayout DRC has only the die-coverage rules; antenna 0; Magic only the pre-existing CO.4; structural LVS
    matches; LU.4 max goes from 2.10 um (8 um) to 5.68 um (64 um). Above 64 um the cell leaves D0 or meets Xcmb.
  - At 32 um, 8 x 4 um fingers left ag unrouted, while 4 x 8 um routes: hence the 8 um fingers from 16 um on.
- **XPDH1 / XPDH2 at L 30 um** (g2-output-pad's sheet since 3165a258). The L 50 cell (55.5 x 9.2 um) carries Metal2
  buses over its whole width and fits no free rectangle without crossing the CDM block's Metal2 or a lane; at L 30,
  turned, it fits D2.

**Core-edge pins:** Metal2, 0.5 um wide, y 348.4-350, labels on 36/10 at y 349.6:

| pin | `en_hvd` | `vfb` | `vabp` | `a` | `vcn2` | `b` | `vabn` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pad x | 26 | 31 | 36 | 41 | 46 | 51 | 56 |
| slot y (162.355 - x) | 136.355 | 131.355 | 126.355 | 121.355 | 116.355 | 111.355 | 106.355 |

**Internal nets of the pad part:**

| net | joins |
| --- | --- |
| `ag` | the 7 OP-gate stubs `pg0 pg1 pg2 pg4 pg5 pg6 pg7` with a Metal1 bar over the stub tops; Xcma; XSA (Xpsw); XPS (Xpps); ABP source (Xpab); NCA (Xnab) |
| `b` | the ON stubs `ng0 ng1` and `ng4..ng7`; Xcmb, XSB (Xnsw), ABP drain (Xpab), ABN (Xnab) |
| `dabp` | stub `pg3` (`prep`), RP2 (Xpab) |
| `dabn` | stubs `ng2 ng3` (`nrep`), RN2 (Xnab) |
| `en_bdp` | XPIP (Xpsw) and XPIN (Xnsw) to XSB, XSABN (Xnsw) and XPS (Xpps) |
| `pa`, `pb`, `PAD` | as in the 155 um layout: Xrsa / Xrsb to the PAD strap, Xdio, Xcma / Xcmb |

## 2. `d2s_slot`, 155 x 135 um at slot (4.2, 2)

Box coordinates in um; slot coordinates are box coordinates plus (4.2, 2). One top cell `d2s_slot` (flat), PR boundary
0/0 = the box, no ISOSUB (the slot's vss is the substrate). Plan "east" (`SLOT_PLAN=east`, the default):

| instance | cell | x0 .. x1 | y0 .. y1 | size | devices |
| --- | --- | --- | --- | --- | --- |
| Xedp | `d2s_edp` | 6.00 .. 17.50 | 119.00 .. 133.86 | 11.50 x 14.86 | en_delay PMOS, XD3 drives en_hvd |
| Xedn | `d2s_edn3` | 18.50 .. 28.00 | 124.00 .. 133.31 | 9.50 x 9.31 | en_delay NMOS |
| Xedc | `d2s_edc` | 29.00 .. 42.72 | 120.00 .. 133.81 | 13.72 x 13.81 | en_delay gate capacitor |
| Xlcasc | `pmos_d2s_load_cascodes` | 6.00 .. 26.34 | 94.50 .. 115.12 | 20.34 x 20.62 | PCL PCR (PCR drives a) |
| Xpabs | `d2s_pab_slot` | 27.50 .. 32.22 | 101.50 .. 114.26 | 4.72 x 12.76 | FPL |
| Xbpc | `d2s_pbpc` | 34.00 .. 42.52 | 104.00 .. 110.47 | 8.52 x 6.47 | BPC |
| Xnabs | `d2s_nab_slot` | 6.00 .. 21.14 | 74.00 .. 90.86 | 15.14 x 16.86 | NCL FNL |
| Xncasc | `d2s_ncasc2` | 6.00 .. 36.98 | 41.00 .. 70.46 | 30.98 x 29.46 | CX CY (fold cascodes; drive b) |
| Xloads | `pmos_d2s_loads` | 6.00 .. 40.28 | 8.00 .. 30.88 | 34.28 x 22.88 | PL PR |
| Xnmisc | `d2s_nmisc4` | 50.50 .. 109.10 | 1.50 .. 24.91 | 58.60 x 23.41 | TGN TDN TDI IEN BNC DC1-3 PDE1-2 |
| Xtree | `nmirror_tree_pad` | 50.50 .. 109.74 | 30.00 .. 57.16 | 59.24 x 27.16 | bias tree (NABP drives vabp) |
| Xsink | `nsink_d2s_pad` | 50.50 .. 108.96 | 60.50 .. 85.41 | 58.46 x 24.91 | SX SY |
| Xptails | `pmos_d2s_bias_tails` | 50.50 .. 76.98 | 89.00 .. 111.52 | 26.48 x 22.52 | BP PBN PBNC |
| Xptails2 | `d2s_ptails2` | 78.50 .. 102.34 | 89.00 .. 112.27 | 23.84 x 23.27 | PABN PCN2 (drive vabn / vcn2) |
| Xinv1, Xinv2 | `std_inv_2` | 50.50 .. 60.22 | 115.50 .. 120.28 | 4.22 x 4.78 each | en_3v3 -> ls_inn -> ls_inp (vdd3) |
| Xlsn | `d2s_lsn` | 62.00 .. 75.40 | 115.50 .. 131.36 | 13.40 x 15.86 | level shifter NMOS |
| Xlsp | `d2s_lsp2` | 76.50 .. 90.56 | 115.00 .. 134.11 | 14.06 x 19.11 | level shifter PMOS + XIEP |
| Xunits | `d2s_units4` | 117.50 .. 153.22 | 5.00 .. 129.08 | 35.72 x 124.08 | A B C1 C2 |
| Xdeg | `deg_r4_ab` | 119.86 .. 150.86 | 44.99 .. 89.09 | 31.00 x 44.09 | in the units' channel, as in the 155 um layout |

![d2s_slot](../../../macros/gf180mcu_IOPadDiff2Single/render/split_d2s_slot.png)

- **Fill:** cell outlines cover 13478 of 20925 um2 (64.4 %; 70.9 % counting deg_r4_ab over the units' channel).
  Metal: Metal1 2567, Via1 103, Metal2 2784, Metal3 7645 (the supply comb), Via2 8 um2; no Metal4 / Metal5.
- **155 x 135 closes; the 155 x 145 fallback is not needed.** All 41 signal nets route in the first pass.
- **Why the east plan.** The units sit at the east edge, so nothing has to cross their 124 um tall array. The first
  plan (units in the middle, `SLOT_PLAN=middle`) left 8 nets open: they all crossed it.
- **Access lanes** (`SLOT_LANE`, default 0.9 um). The sink, tree, fold-cascode and nmisc cells bring their nets out on
  long Metal2 rails, reachable only at the rail ends. Without lanes 2-3 nets stayed open (x, y, vbn, vbnc), because a
  wire of another net ran along the cell edge right in front of the rail ends. `build_d2s_slot.py` now reserves a
  0.9 um lane in front of each rail end for the rail's own net (`router.Router.reserve`, empty by default, so the pad
  part builds as before). With lanes of 0.9 or 0.6 um every net routes in pass 0. The order (`SLOT_ORDER=local`:
  local many-terminal nets first) and `SLOT_SEED` / `SLOT_PASSES` / `SLOT_ROUNDS` stay as knobs.
- **Supplies:** a Metal3 comb, 24 stripes of 2 um every 5.5 um (vdd at k even, vss at k odd), vss spine x 1-3 (west),
  vdd spine x 152-154 (east). The rings tap the stripes with Via1 + Via2 stacks: 13 rings in place (63 stacks), 5
  routed; 18 Via2 under the vdd strap. Above the units, vdd has a Metal3 bar y 131.5-133.5 joined to the east spine.
- **Ports** (Metal2 stubs at the edges, label 0.25 um inside the edge; l2-slot, coordinator 13:22, b4e1a753):

  | port | edge | box | slot | note |
  | --- | --- | --- | --- | --- |
  | `en_hvd vfb vabp a vcn2 b vabn` | west | y 134.355 .. 104.355 (5 um steps) | y 136.355 .. 106.355 | the pad part's pins; stubs x 0-2, 0.5 um high |
  | `vinp`, `vinn`, `vref` | north | x 122 / 127 / 132 | x 126.2 / 131.2 / 136.2 | above the units |
  | `en_3v3`, `en_3v3_b` | north | x 52.5 / 57 | x 56.7 / 61.2 | above the shifter; `en_3v3_b` is a lone stub |
  | `vdd`, `vss` | north | x 136.5-142.5 / 145.5-151.5 | x 140.7-146.7 / 149.7-155.7 | Metal2 straps with Via2 onto the comb |
  | `iref` | east | y 132.5 | y 134.5 | above the units, toward `bias_dist_pd` |
  | `vdd3` | east | y 8 | y 10 | beside the `vdd_3v3` Metal5 trunk |

  - The north / east positions differ from the plan GDS (units in the middle there): `vinp vinn vref` were at x
    62 / 68 / 74, `en_3v3` at 93.5, `iref` at y 112.
- **Frame-strip keep-out:** no Metal3 or Via2 west of box x 0.6 (the vss spine starts at x 1.0); p3d2s confirms.

## 3. Checks (`check_split.sh`, outputs in `macros/gf180mcu_IOPadDiff2Single/verification/split/`)

Summary: `verification/split/check_split.txt`.

| check | pad part | `d2s_slot` |
| --- | --- | --- |
| KLayout DRC (PDK deck, all but antenna) | only DCF.1a (1) and PL.8 (1): die coverage / dummy fill | only DCF.1a (2), DCF.1b, M1.4, M2.4, M4.4, M5.4, MT.3: dummy COMP fill and metal density over the box; chip-level fill |
| antenna | 0 | 0 |
| Magic DRC (`drc(full)`) | 16 boxes CO.4 (8 errors), all in `d2s_dio`: the PDK diode PCell, unchanged; the same boxes as in the accepted 155 um layout | 15 boxes CO.1 ("MV Diffusion contact width"), at the corners of `pmos_d2s_loads` (l1 cell, unchanged); the same as in the 155 um layout |
| Magic + netgen LVS vs the structural reference (`lvs_ref_split.py`) | match | match |
| netgen LVS vs g2-output-pad's netlists (`lvs_split.py`) | `gf180mcu_IOPadDiff2Single`: match uniquely | `d2s_slot`: match uniquely |
| both parts joined vs `d2s_sys` (slot vdd = DVDD, vss = DVSS, vdd3 = VDD) | match uniquely | (same run) |
| latch-up | `lu_block.py`: LU.3 7.16 um, LU.4 3.68 um, LU.7 ok | `lu_check.py`: LU.3 12.78 um, LU.4 9.53 um (MV <= 15), LU.7 7.1 % / 5.2 % |
| l2-slot's pre-check `p3d2s.py` (claude/l2-slot 28626503) | - | PASS: outline 155 x 135, seven west pins reaching x 0, strip clean, no cell-name clashes |

- `lvs_split.py` now evaluates expressions in the design netlists' parameters (FNL `w={3*wab_n}`), which netgen
  leaves unresolved (it reported them as property errors).
- p3d2s files each label under its nearest edge. `en_hvd`'s stub is 0.645 um below the north edge, so the stub labels
  now sit 0.25 um inside their edge (they were at the stub centres, and `en_hvd` was counted as a north pin).

## 4. The divided cells and their owners

The pad part and `d2s_slot` use the cells of `plan_split_cells.py` / `split_cells.py`. They are made with the owners'
generators and parameters (not modified, only called); only the device lists are divided:

| cell | from (owner) | generator | devices |
| --- | --- | --- | --- |
| `d2s_pab_pad`, `d2s_pab_slot` | `pmos_d2s_classab_tubs` (l1-pmos-arrays) | `pmos_slot.tub_row` | ABP + RP2; FPL |
| `d2s_nab_pad`, `d2s_nab_slot` | `nab_d2s_pad` (l1-nmos-arrays) | `mos_array` / `finger_row` | NCA ABN RN2; NCL FNL |
| `d2s_psw_pad`, `d2s_pps`, `d2s_nsw_pad`, `d2s_npdh30`, `d2s_pbpc`, `d2s_nmisc4` | this session | `switch_row`, `mos_array` | as above |

Nothing in them needs a change for the layout: DRC, LVS and LU pass in both parts. l1-pmos-arrays and l1-nmos-arrays
may want to review or adopt the four divided cells as theirs; the layout does not wait for it.

## 5. Plan stage (history)

`plan_split_cells.py` and `plan_split.py` made the floorplan of 13:16-13:40 (`layout/plan/`, `render/plan_*.png`,
`results/p3d2s_plan.json`): units in the middle of the slot, plan cells only, no routing. The layout above supersedes
it; the plan files stay as the record. p3d2s at b4e1a753 reported three cell-name clashes on the plan GDS
(`std_inv_2` and its standard cells): a false positive of its layer-table comparison, fixed by l2-slot in 28626503
(per-layer regions and texts); the layout has no clashes.
