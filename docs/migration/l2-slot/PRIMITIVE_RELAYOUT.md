# Primitive re-layout, session l2-slot (2026-12-03)

The coordinator's task (`docs/launch/PRIMITIVE_RELAYOUT_TASK.md` on `migration`, 46ba5808) with the owner's remarks:
the l2-slot primitives are drawn again with the same devices, W / L / nf and nets. Each cell keeps its name and its
ports. A cell that is broken up is replaced in the block by its devices, so no new primitive comes in its place.
`s16_core` and `s16_bg` are **not** rebuilt with these cells until the coordinator has accepted the L1 sessions' cells.

Generator: `scripts/l2_slot/relayout_prims.py` (`fetch` first, then `<cell> ...`). Outputs go to
`macros/l2_slot_primitives/`: `layout/`, `netlist/`, `render/` and `verification/<cell>/`.
Checks per cell: KLayout DRC (PDK deck, 743 rules), KLayout LVS, a negative LVS test (two pin labels swapped, which
must fail), Magic DRC and Magic + netgen LVS.

**The owner, 2026-12-03:** `bg_nsmall_slot` probably needs to be laid out again by the stretto stage, and
`pmos_slot_switches` and `oa_nsmall_slot` need to be rearranged by the stretto stage; later: `pmos_slot_switches` needs to be broken up (section 2). Their final arrangement is
therefore made when the block is assembled, together with their neighbours: taps, wells and diffusions are shared
across cell boundaries there. What sections 1 and 2 show for these three is the starting point for that stage: the
`bg_nsmall_slot` cell (section 1), the generic simple transistors and the group previews (section 2). It is not their
final layout. See section 4.

## 1. Cells drawn again

| Cell | Owner's remark | Before (um) | After (um) | Area | Ports | Negative test (swapped) | Renders |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `l2s_su_oa` | side by side, gates abutted | 107.30 x 6.72 | 54.42 x 7.20 | -46 % | ks ms1 en_b vdd | ks / ms1 | `l2s_su_oa.png`, `_zoom` |
| `nsw_rb_slot` | no guard structures, abut gates and sources | 11.16 x 10.23 | 6.54 x 5.28 | -70 % | iref ni vcm vref en en_b vss | en / en_b | `nsw_rb_slot.png`, `_zoom` |
| `l2s_tgp` | route as a simple transistor | 6.22 x 5.94 | 4.78 x 4.48 | -42 % | en_b ni iref vdd | en_b / ni | `l2s_tgp.png` |
| `l2s_tsn` | route as a simple transistor | 5.64 x 7.53 | 3.50 x 3.68 | -70 % | vpc_bg vpcl selbg vss | selbg / vpcl | `l2s_tsn.png` |
| `bg_nsmall_slot` | completely rearranged by stretto | 12.26 x 18.33 | 8.44 x 12.68 | -52 % | ks vpg g en_b vss | g / en_b | `bg_nsmall_slot.png`, `_zoom` |

Every cell: KLayout DRC 0, KLayout LVS match, negative test fails as expected, Magic DRC 0, netgen match
(`verification/<cell>/RESULTS.json`). In `nsw_rb_slot` the pair vcm / vref is not a valid negative test: SPDC and
SPDR are the same switch on interchangeable nets, so that swap still matches. The test uses en / en_b instead.

## 2. Cells broken up into simple transistors

`oa_nsmall_slot` (owner: "break up into simple transistors") and `pmos_slot_switches` ("break up at stretto level").
A simple transistor is one device with a poly head and one bulk tap strip, without a closed ring; a PMOS sits in its
own n-well. There is one generic cell per device size. The block places these devices, so the two cells themselves
are not regenerated.

| Generic cell | Device | Used for | Size (um) | Negative test |
| --- | --- | --- | --- | --- |
| `l2s_n_w10l1` | nfet_06v0 W 10 L 1 | MC10, MS2 (`oa_nsmall_slot`) | 3.50 x 12.68 | g / d |
| `l2s_n_w1l1` | nfet_06v0 W 1 L 1 | SKS (`oa_nsmall_slot`) | 3.50 x 3.68 | g / d |
| `l2s_n_w0p5l2` | nfet_06v0 W 0.5 L 2 | MS3 (`oa_nsmall_slot`) | 4.50 x 3.18 | g / d |
| `l2s_p_w4l1` | pfet_06v0 W 4 L 1 | PS0, PS1, PS2 (`pmos_slot_switches`) | 4.78 x 7.48 | g / d |
| `l2s_p_w1l1` | pfet_06v0 W 1 L 1 | SVPG, SPG, TSP, SPU (`pmos_slot_switches`), P0C | 4.78 x 4.48 | g / d |
| `l2s_p_w2l1` | pfet_06v0 W 2 L 1 | P2C (`oa_core_pd`, out of `pmos_oa_cascodes`) | 4.78 x 5.48 | g / d |
| `l2s_n_w1l15` | nfet_06v0 W 1 L 15 | BNC (`bias_tree_rb`, out of `nfold_rb_slot`) | 17.50 x 3.68 | g / d |
| `l2s_p_w8l1nf2` | pfet_06v0 W 8 L 1 nf 2 | P8C (`oa_core_pd`, out of `pmos_oa_cascodes`, decision 2) | 6.30 x 7.48 | g / d |
| `l2s_p_w12l1nf2` | pfet_06v0 W 12 L 1 nf 2 | PBCV (`bias_dist_pd`, gate `vpc_bg`; coordinator 01:48) | 6.30 x 9.48 | g / d |

Ports are `d g s` plus the bulk (`vss` or `vdd`). Each cell passes all five checks. Group previews: the devices of
each former cell sit side by side with their outlines abutting, bottom-aligned, and share one joined tap strip (the
PMOS also share one n-well), as the block would place them at stretto. These are not primitives and are checked with
KLayout DRC only.

| Preview | Before (cell) | Preview | Area | KLayout DRC | Renders |
| --- | --- | --- | --- | --- | --- |
| `oa_nsmall_slot_preview` | 14.58 x 19.23 | 15.00 x 12.68 | 190 vs 280 um2 (-32 %) | 0 | `oa_nsmall_slot_preview.png`, `_zoom` |
| `ps_out_switches_preview` | PS0..PS2 of `pmos_slot_switches` (24.70 x 9.32, 7 devices) | 14.34 x 7.48 | 107 um2 | 0 | `ps_out_switches_preview.png`, `_zoom` |
| `ps_select_switches_preview` | TSP, SPU of `pmos_slot_switches` | 9.56 x 4.48 | 43 um2 | 0 | `ps_select_switches_preview.png`, `_zoom` |

**`pmos_slot_switches` is broken up** (the owner, 2026-12-03). Its seven devices sit on three sheets, so it keeps
no group of its own. The first preview put all seven in one row (33.46 x 7.48), which still read as a cell; it is
retired. The devices are grouped by destination instead:

| Devices | Sheet | Function, nets | Placed (stretto stage) |
| --- | --- | --- | --- |
| PS0, PS1, PS2 (`l2s_p_w4l1`) | `bias_dist_pd` | output switches, common gate `en5_b`, `d0..2` - `iout0..2` | together (`ps_out_switches_preview`); the stretto stage may abut their gates (one `en5_b` finger) |
| TSP, SPU (`l2s_p_w1l1`) | `bias_dist_pd` | `vpcl` select: TSP `vpc_bg` - `vpcl` (gate `selbg_b`), SPU `vpcl` - `vdd` (gate `selbg`) | together (`ps_select_switches_preview`), beside `l2s_tsn` (TSN, the NMOS half of the select) |
| SVPG (`l2s_p_w1l1`) | `oa_core_pd` | OA enable, `vpg_oa` - `vdd`, gate `oa5` | alone, in the `vdd` well of `l2s_su_oa` (MS1A / MS1B) |
| SPG (`l2s_p_w1l1`) | `bg_core_pd` (`s16_bg`) | bandgap enable, `vpg_bg` - `vdd`, gate `bg5` | alone, beside the bandgap start-up (`pmos_bg_startup`) |

The frame list (`S16_CORE_PARTITION.md` section 8) named l1-pmos-arrays cells for these devices
(`pmos_dist_switches`, `pmos_oa_core_misc`, `pmos_bg_startup`). The coordinator's rule 0 gives
`pmos_slot_switches` at block level to l2-slot, so the coordinator settles which of the two holds.

## 3. `capb_cb`: aspect ratio (proposal, the sheet is not changed)

The owner's remark: possibly change the aspect ratio if the floorplan gains, and regenerate the cell with the passives
generator. The PDK model of `cap_nmos_06v0_b` is area-only:
`c = corner * c_length * c_width * (cvar1 + cvar2 * tanh(...))` (`sm141064.spice`, line 39070). Any gate W x L of
144 um2 therefore gives exactly the capacitance of the current 12 x 12. Only the W / L on the `vcm_rb` sheet (XCB)
would change, and that sheet belongs to g2-slot.

Each variant comes from `scripts/primitives/passives/moscap.py` (`--kind nb --caps vcm:vss`, unchanged) and passes the
passives checks (`passives.checks`). It is written as `capb_cb_w<W>l<L>` in `macros/l2_slot_primitives/`. The
passives cell `macros/passives/layout/gds/capb_cb.gds` is not touched.

| Variant | Gate W x L (um) | Size (um) | Area (um2) | KLayout DRC / LVS | Magic DRC / netgen | Against the 12 x 12 netlist | Renders |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `capb_cb_w12l12` | 12 x 12 (as now) | 18.44 x 17.77 | 327.7 | 0 / match | 0 / match | (is the reference) | `capb_cb_w12l12.png`, `_zoom` |
| `capb_cb_w8l18` | 8 x 18 | 24.44 x 13.77 | 336.5 (+3 %) | 0 / match | 0 / match | fails (W / L): KLayout mismatch, netgen property errors | `capb_cb_w8l18.png`, `_zoom` |
| `capb_cb_w6l24` | 6 x 24 | 30.44 x 11.77 | 358.3 (+9 %) | 0 / match | 0 / match | fails (W / L), as above | `capb_cb_w6l24.png`, `_zoom` |

KLayout DRC 0 means 0 beyond the density rules (M1.4 .. MT.3), which a single cell cannot meet, as for every passives
cell. `w12l12` reproduces the existing `capb_cb` exactly (18.44 x 17.77), which confirms that the generator is
unchanged. The negative result is in `verification/capb_cb_w*/negative.json`.

The fixed overhead is the p+ ring with its 1.0 um gap: +6.44 um in x and +5.77 um in y. A flatter cell therefore costs
area, and a square one is the smallest. `w8l18` is useful only if the rebuilt `s16_core` puts CB in a row about 14 um
high (`pmos_rb_tubs` 14.26, `l2s_rvcm` 13.3); `w6l24` only for a row about 12 um high. That is decided when
`s16_core` is rebuilt, so until then `capb_cb` stays 12 x 12. A larger gain would come from dropping the ring in
favour of one tap strip, as in `nsw_rb_slot`: about 15.2 x 16.2 um for 12 x 12, -25 % [I, estimated]. That would be a
change to `moscap.py`, the l1-passives generator, which the owner's remark did not ask for.

## 4. Not yet done

- **Stretto stage** (block assembly, after the coordinator has accepted the L1 cells):
  - `bg_nsmall_slot` (MS2, SKS, MS3 of `bg_core_pd`, in `s16_bg`): laid out again with its neighbours, from the
    section 1 cell or from simple transistors. Its gate and source nets (`en_b`, `vss`) and its tap are shared with
    the cells next to it.
  - `oa_nsmall_slot` (MC10, MS2, SKS, MS3 of `oa_core_pd`): rearranged as simple transistors next to
    `oa_npair_slot` / `oa_triode_slot`, sharing their `vss` tap strips.
  - `pmos_slot_switches` (broken up, section 2): PS0..PS2 and TSP / SPU in `bias_dist_pd`, SVPG in `oa_core_pd`
    and SPG in `s16_bg`, each as simple transistors sharing the `vdd` well and tap of their neighbours.
  - P0C and P2C, broken out of `pmos_oa_cascodes` by l1-pmos-arrays (5f96ffe0): placed as simple transistors in the
    same way (`l2s_p_w1l1`, `l2s_p_w2l1`); P8C as well after decision 2 (coordinator 717ddc1a): `l2s_p_w8l1nf2`
    (two fingers; source and drain Metal2 bars 0.8 um apart so that neither crosses the other's via).
  - PBCV (W 12 L 1 nf 2, gate `vpc_bg`, `bias_dist_pd`): a single transistor `l2s_p_w12l1nf2` (6.30 x 9.48 um; all
    checks pass; LU.4 6.52 um, LU.7 2.8 % alone, decided at block level by rule 8). l1-pmos-arrays builds no
    `pmos_dist_bgv_cascode` (coordinator 01:48).
  - BNC (W 1 L 15, `bias_tree_rb`), taken out of `nfold_rb_slot` by l1-nmos-arrays (owner, migration 67245e31): a single
    transistor `l2s_n_w1l15` (17.50 x 3.68 um; KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen
    match).
  - Guard rings and latch-up: section 5.
  - `capb_cb`: the owner (via the coordinator, 01:26): "stretto may change aspect ratio". CB's W x L (144 um2) is
    chosen at this stage to fit its row: 12 x 12, 8 x 18, 6 x 24 (section 3) or another. If it changes, the
    `vcm_rb` sheet's W / L for XCB goes on the back-annotation list (`BACKANNOTATION.md`).
  - Dummies: end dummies on gate lines take the gate net (owner, compactness first).
- `s16_core` / `s16_bg` are not rebuilt with these cells; that waits for the coordinator's acceptance of the L1 cells.
  `s16_bg` stays on hold (WIP 54c47b31).
- The primitive frames on the sheets wait for the owner's decisions 1 and 2 (`S16_CORE_PARTITION.md` section 4).


## 5. Guard rings and latch-up (the owner: "DOUBLE GUARD RING MAY BE EXCESSIVE")

The owner (via the coordinator, migration 67245e31), for the l2-slot cells and the stretto stage:
- one contact row by default (tap strip or ring `ring_w` 0.36 um, one row of contacts);
- cells that sit together share one ring or tap strip;
- the block supplies the tie-down;
- wherever a ring is dropped, the PDK latch-up rule is quoted.

**The rule** (GF180MCU design manual, 14.3.1 "Core Latch-up Rules and Guidelines", gf180mcu-pdk.readthedocs.io,
`physical_verification/design_manual/drm_14_3_1`; read 2026-12-03) [V]. For MV devices (5 / 6 V, all of ours) outside
DNWELL:

- **LU.3**: "Max. LVPWELL (Psub) tap outside DNWELL space to every point on the boundary of NCOMP outside
  NWELL/DNWELL". The limit is 15 um for MV whatever the NWELL-to-NCOMP space y; LV gets 50 / 30 / 15 um.
- **LU.4**: "Max. Nwell tap space to every point on the boundary of PCOMP inside Nwell". The limit is 15 um for MV.
- **LU.7\*** (guideline, not coded): "Maximize the number of contacts in the substrate and well taps. Total equivalent
  contact area to the channel area generating substrate current (Poly2 intersecting COMP) should be more than 3%."
- **LU.8\*** (guideline): "Butted substrate contact to source is always the best for latch-up immunity wherever
  possible."
- LU.1 / LU.2 apply inside DNWELL (the `s16_bg` deep-n-well variant): 15 um for MV. LU.5 applies to native NMOS,
  which none of these cells has.

The KLayout deck codes none of these rules: its rule decks have no LU or latch-up rule [V, grep]. So
`scripts/l2_slot/lu_check.py` checks LU.3, LU.4 and LU.7 on the flattened cell. For each cell it takes the largest
distance from a point on the boundary of an NMOS (PMOS) source / drain diffusion to the nearest substrate (n-well) tap
with contacts in the same cell, and the ratio of tap contact area to gate area:

| cell | LU.3: NMOS diffusion to substrate tap, max (um; MV <= 15) | LU.4: PMOS diffusion to n-well tap, max (um; MV <= 15) | LU.7 NMOS: tap contacts / gate area (>= 3 %) | LU.7 PMOS |
| --- | --- | --- | --- | --- |
| `l2s_su_oa` | - | 0.84 (ok) | - | 21.9 % (ok) |
| `nsw_rb_slot` | 3.12 (ok) | - | 12.1 % (ok) | - |
| `l2s_tgp` | - | 1.52 (ok) | - | 19.4 % (ok) |
| `l2s_tsn` | 1.52 (ok) | - | 19.4 % (ok) | - |
| `bg_nsmall_slot` | 10.52 (ok) | - | 5.6 % (ok) | - |
| `l2s_n_w10l1` | 10.52 (ok) | - | 1.9 % (< 3 %) | - |
| `l2s_n_w1l1` | 1.52 (ok) | - | 19.4 % (ok) | - |
| `l2s_n_w0p5l2` | 1.02 (ok) | - | 29.0 % (ok) | - |
| `l2s_n_w1l15` | 1.52 (ok) | - | 10.3 % (ok) | - |
| `l2s_p_w4l1` | - | 4.52 (ok) | - | 4.8 % (ok) |
| `l2s_p_w2l1` | - | 2.52 (ok) | - | 9.7 % (ok) |
| `l2s_p_w1l1` | - | 1.52 (ok) | - | 19.4 % (ok) |
| `oa_nsmall_slot_preview` | 10.52 (ok) | - | 4.0 % (ok) | - |
| `ps_out_switches_preview` | - | 4.52 (ok) | - | 4.8 % (ok) |
| `ps_select_switches_preview` | - | 1.52 (ok) | - | 19.4 % (ok) |
| `capb_cb_w12l12` | - | - | - | - |
| `l2s_su_bg` | - | 1.28 (ok) | - | 60.1 % (ok) |

All cells meet LU.3 / LU.4, with a largest distance of 10.52 um against 15. `l2s_n_w10l1` alone is under the LU.7
guideline (1.9 %: four tap contacts under a 10 um gate). In its group (`oa_nsmall_slot_preview`, one shared strip) the
figure is 4.0 %, and at the stretto stage the shared strip runs the length of the row with contacts on the 0.5 um
pitch. `capb_cb` has neither NMOS diffusion in the substrate nor PCOMP in an n-well: LU.3 / LU.4 do not apply. Its
p+ ring is the substrate tie only, so the stretto stage can share it with the neighbours' strips.

**Stretto-stage rules (recorded, applied at the block rebuild after acceptance):**
1. One contact row per ring / strip. No double rings: a cell placed against another of the same bulk shares its
   strip (outlines abut on the strip, as in the group previews).
2. The tie-down is the block's: every NMOS diffusion within 15 um of a substrate tap, and every PMOS diffusion within
   15 um of an n-well tap, of the same well (LU.3 / LU.4, MV). `lu_check.py` is run on the assembled block, not only
   on the cells.
3. Tap contacts on the full strip length at the contact pitch, aiming at LU.7's 3 %. Where a source is on the bulk
   rail, its contact is butted to the tap (LU.8).
4. End dummies on gate lines take the gate net (section 4).
5. Blocks in Metal1 to Metal3 only; the art is no constraint (owner, migration f381e89e). Slot-level supply
   routing may go above Metal3, "just as long as there's space for WIR SIND PAPST with metal 4 shield underneath
   somewhere" (owner, 2026-12-03; `S16_CORE_PARTITION.md` section 4, question 5).
6. Compactness is the main layout goal outside the pads (owner, migration 7d7948c7: "Outside the pad, the
   constraint for layout is mostly compactness, and for current bias and voltage replica bias, try to stick to
   metals 1 and 2, metal 3 if necessary is ok").
7. The current bias (`oa_core_pd`, `bias_dist_pd`, `bg_core_pd`) and the voltage replica bias (`bias_tree_rb`,
   `vcm_rb`, `vref_s2d_rb`, `bypass_rb`) are routed in Metal1 / Metal2. Each Metal3 segment is listed with where
   and why in the block's results. Metal3 elsewhere (pads to the core, control row) stays within rule 5.
8. LU.7 shortfalls of cells (`l2s_n_w10l1` 1.9 %, l1-pmos-arrays' `pmos_oa_mirror` 2.3 %) are not fixed in
   the cells (no second ring row). `lu_check.py` runs on the flattened assembled block, which counts the taps
   the neighbours share, and its LU.3 / LU.4 / LU.7 values per well are reported with the block.
9. Cells with their own rings that sit side by side share the facing ring side (one ring strip between them, rule 1).
   The coordinator (2026-12-03 02:04): `pmos_tree_mirror` and `pmos_vcm_tail` (l1-pmos-arrays f1a75251) take
   686 um2 side by side against 529 um2 for the old `pmos_rb_tails`, because of the second ring.
