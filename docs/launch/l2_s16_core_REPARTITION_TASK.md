# l2-slot: s16_core re-partition and layout from the drawn schematics

Owner, 2026-12-03: the `s16_core` layout is a mess. First partition it and correlate it to the existing schematic
macros, then lay it out. Schematic is master (COMMON_RULES section 2).

## State found by the coordinator

`macros/s16_core/layout/klayout/s16_core.gds` is one flat cell built by `scripts/l2_slot/s16_core.py` from
`macros/s16_core/netlist/source/s16_core.spice`, a flat netlist older than the drawn sheets.

| Drawn macro (sheet) | Devices in s16_core | Only in the sheet |
| --- | --- | --- |
| `oa_core_pd` | all 17 | none |
| `bias_dist_pd` | PO0..2, POC0..2, PS0..2, SPU, TSN, TSP | PB0..2, PBC0..2, PBV, PBCV; sheet has en0_b, en1_b, en2_b, layout one en5_b |
| `pad_ref_rb` (bias_tree_rb, vcm_rb, vref_s2d_rb, bypass_rb) | BA BB BD BM BNC BP BT CB NBP NI PBNC SF TDN TGN TGP F | CBM CBR MDM MDPBN MDT MDTN6 MDTN7 SPD |
| none of the three | DFLD DNBD DNPR DNRB DOAE DOAP0 DTL DTRI SPDC SPDR SPG (SPG is in `bg_core_pd`) | |

## Phase 1: partition (report, no layout)

1. One table per drawn macro: sheet instance, its device in s16_core (or "missing"), W/L/nf in both, nets in both.
2. List every s16_core device not in a sheet (dummies, renamed switches) and every port difference.
3. Proposed cell hierarchy: one layout cell per drawn macro (sub-sheets of `pad_ref_rb` as cells where useful),
   placement inside the current s16_core footprint under the art (FLOORPLAN.md section 2).
4. MOSFET primitive inventory (owner, 2026-12-03: the blocks are re-laid out starting from the MOSFET primitives):
   per drawn macro, the matched groups (mirrors, pairs, cascodes, switches, dummies) with W, L, nf, m and the
   matching or abutment each needs; for each group the existing cell in `macros/nmos_primitives` or
   `macros/l1_pmos_primitives` that fits, or "new cell needed" with its parameters.
5. Primitive-to-schematic map (owner, 2026-12-03), human readable, for every sheet under `slot_16.sch`
   (oa_core_pd, bg_core_pd, bias_dist_pd, pad_ref_rb and its sub-sheets, s16_ctrl, s16_ls5, s16_mode):
   - table per primitive cell: cell name, library folder, sheet file, instance names, xschem position (x, y of
     each instance), finger/row index inside the primitive;
   - one image per sheet (`render/<sheet>_prims.svg` and `.png`, from xschem's own export) with every MOSFET
     instance boxed and labelled with its primitive cell; primitive devices with no instance on the sheet
     (dummies) listed under the image;
   - netlist the sheets once more and state 0 mismatches, so the map refers to the sheets as they are on
     `migration` (owner hand edits included).
6. Push `docs/migration/l2-slot/S16_CORE_PARTITION.md` on `claude/l2-slot`, report to the coordinator.

Dummies or devices the layout needs that are not in a sheet: list them for the owner; do not edit the sheets.

## Phase 2: MOSFET primitives (after the coordinator accepts phase 1)

New or changed primitive cells from the phase 1 inventory: NMOS by l1-nmos-arrays, PMOS by l1-pmos-arrays (on hold
until the owner lifts it). Each primitive: KLayout DRC 0, LVS match against its own netlist, Magic DRC 0.

## Phase 3: blocks from the primitives (l2-slot)

1. One cell per drawn macro, built only from phase 2 primitives plus routing (no flat generator); reference netlist exported from its xschem sheet; KLayout DRC 0, LVS match, Magic DRC
   0, netgen match, negative test (one device changed must fail).
2. Assemble them as the s16_core block in `slot_16`; slot-level LVS against the slot_16 sheet's netlist; box check.
3. The old flat cell stays in git history; replace it on the branch, do not delete the builder outputs others use
   until the new block is accepted.

s16_bg stays on hold (owner's l1 array review). No harness changes.

## Owner, 2026-12-03 ~01:45 UTC: the rebuild ignores the art

"For the rebuild, do not take the art into account. Do not go above metal 3, but Aloisius can be removed entirely if
necessary and so can WIR SIND PAPST. They completely got in the way for the first premature layout."

1. Floorplan of the rebuilt slot: the art (`aloisius_art`, the "WIR SIND PAPST" text `papst_text`) is no constraint;
   the art box (455.25 x 37.35 um) and its frame no longer bound s16_core. Place the blocks for the circuit.
2. Metal stack of the rebuilt circuit: Metal1 to Metal3 only. No Metal4 shield, no Via3 or above in the circuit.
3. The art may be removed entirely if it is in the way; if it stays, it goes where the circuit leaves room, and it
   must not cover or short anything (its own DRC and the slot's DRC with it).
4. The box check (Metal5 = art, Metal4 = shield) is replaced by: no shape of the circuit on Via3, Metal4, Via4,
   Metal5; slot boundary and pins as before.

## Owner, 2026-12-03 ~01:50 UTC: compactness first, Metal1 and Metal2

"Outside the pad, the constraint for layout is mostly compactness, and for current bias and voltage replica bias,
try to stick to metals 1 and 2, metal 3 if necessary is ok."

1. Slot blocks (everything outside the pads): compactness is the main layout goal.
2. Current bias (oa_core_pd, bias_dist_pd, bg_core_pd) and voltage replica bias (pad_ref_rb: bias_tree_rb, vcm_rb,
   vref_s2d_rb, bypass_rb): route in Metal1 and Metal2; Metal3 only where needed (say where and why). This tightens
   the Metal1-Metal3 limit of the previous section.
3. Coordinator, following 1: the LU.7 guideline shortfall of pmos_oa_mirror (2.3 % < 3 %) is not fixed in the cell
   (no second ring row); l2-slot's block-level lu_check decides, with the shared taps of the assembled block.

## Owner's answers to the partition questions, 2026-12-03 ~01:45 UTC (given in the l2-slot session)

Source: `docs/migration/l2-slot/S16_CORE_PARTITION.md` section 4, `claude/l2-slot` @ e8299413 (quotes as recorded there).

| Question | Owner | Who acts |
| --- | --- | --- |
| 1, bandgap legs | "(a) move the legs" | PB0..2 / PBV become their own array in the `bias_dist_pd` cell. In `s16_bg`: `pmos_bg_mirror` keeps PA / PB, `pmos_bg_cascodes` keeps PBC / PAC, `pmos_bg_leg_cascodes` goes away. l1-pmos-arrays (its cells; the `s16_bg` hold ends) |
| 2, OA mirror | "split with the two arrays abutted" | `pmos_oa_mirror` splits into `pmos_oa_core_mirror` (P0, P2, P8) and `pmos_dist_oa_mirror` (PO0..2), abutted: l1-pmos-arrays. Cascodes split too. Coordinator: P8C (W 8, L 1, nf 2) becomes a single transistor placed by l2-slot at the block stage, like P0C / P2C; `pmos_oa_cascodes` keeps POC0..2 (l1-pmos-arrays) |
| 3, cross-sheet copies | "separate cells side by side" | BT next to BP, SF next to NI, separate cells (l2-slot, block stage) |
| 4, dummies | "go on the sheets" | g2-slot adds the dummies of section 4's table to its sheets, gate-line end dummies on the gate net; then each cell's LVS reference is the sheet alone |
| 5, supply pins on Metal5 | "the blocks should not go above metal 3, but supply routing can, just as long as there's space for WIR SIND PAPST with metal 4 shield underneath somewhere" | Blocks: Metal1 to Metal3. Slot-level supply routing may use Via3 to Metal5. `papst_text` keeps a place in the slot with a Metal4 shield under it; `aloisius_art` may go (l2-slot) |

Still open: question 6 (drawing the 8 non-adjacent frames), being explained to the owner by l2-slot.

## Owner, 2026-12-03 ~02:00 UTC: guard rings and per-block testbenches

1. l1-nmos-arrays' other 13 cells get the single-contact-row guard ring: "yes" (done, claude/l1-nmos-arrays 89ed17e7).
2. One xschem testbench per block, in `macros/<block>/testbenches/xschem/`: "for the slot blocks for now". g2-slot
   (its sheets). Blocks: `oa_core_pd`, `bias_dist_pd`, `bg_core_pd`, `pad_ref_rb`, `bias_tree_rb`, `vcm_rb`,
   `vref_s2d_rb`, `bypass_rb`, `s16_ctrl`, `s16_mode`, `s16_ls5` (`slot_16` already has its acceptance testbenches).
   Each testbench instantiates the block's symbol alone, with ideal sources and loads standing in for its
   neighbours, and checks the block's own job against written limits (pass / fail). The same testbench must run
   later on the block's extracted layout netlist.
3. Pad sink cells (l1-nmos-arrays) `nsink_s2d_pad` (LU.3 18.47 um), `nsink_s2d_narrow` (19.82 um), `nsink_s2d_el`
   (15.00 um), `nsink_d2s_pad`: "tap strip". A P+ substrate tap strip inside each cell, between the grid rows, so that
   LU.3 <= 15 um with margin and LU.7 >= 3 % with the single ring. l1-nmos-arrays; the pad sessions re-place them.

## Owner, 2026-12-03 ~02:10 UTC: layout hierarchy follows the schematic hierarchy

"s16_core, s16_bg, slot_16 must be consolidated with the macro hierarchy in single2diff2single." Asked how, the
owner chose: **layout follows sheets**.

1. `s16_core`, `s16_bg` and `s16_analog` are retired as layout cells (they have no sheet). Their folders stay until the
   new `slot_16` is accepted, marked retired.
2. Every layout cell above the primitives has a sheet of the same name, and its layout lives in that macro's folder:
   `macros/<block>/layout/` for `oa_core_pd`, `bias_dist_pd`, `bg_core_pd`, `pad_ref_rb` (its sub-sheets
   `bias_tree_rb`, `vcm_rb`, `vref_s2d_rb`, `bypass_rb` under `macros/pad_ref_rb/`), `s16_ctrl` (`s16_mode`, `s16_ls5`).
3. The `slot_16` layout instantiates exactly the instances of `slot_16.sch`: the blocks above plus the sheet's own
   loose devices (dig_out hold-low NMOS, bus resistors; as primitives or single transistors). Art: `papst_text` with
   its Metal4 shield; `aloisius_art` may go.
4. LVS at every level against that level's sheet (each block against its own sheet, `slot_16` against `slot_16.sch`
   with the blocks as black boxes or flattened, both reported). The top `gf180_cm_ip__single2diff2single` follows
   `schematic/xschem/gf180_cm_ip__single2diff2single.sch` the same way.
5. Consumers of the old cells (h-harness slot checks, pad sessions' references to `s16_core` / `s16_analog`) are
   updated when the new `slot_16` is accepted.

## Coordinator, 2026-12-03 ~02:15 UTC: cell vs sheet differences (l2-slot CELL_VS_SHEET.md)

| Item | Decision | Who |
| --- | --- | --- |
| Dummies of oa_npair_slot, oa_triode_slot, nmirror_bd_slot differ from the sheets | The sheets change: sheet dummies are copied from the accepted cells' reference netlists (l1-nmos-arrays 89ed17e7), as for the PMOS mirrors | g2-slot |
| bias_tree_rb mirror: no cell (nmirror_rb_slot holds NI, NBP, MDTN7 and SF, no MDTN6) | New cell nmirror_tree_rb (NI, NBP, MDTN6, MDTN7); nmirror_rb_slot retired after acceptance. SF: single transistor l2s_n_w2l6nf2 next to NI | l1-nmos-arrays; l2-slot |
| nsw_tree_rb, nsw_vcm_rb, nfold_vref_rb never built | Not built. TGN, TDN, SPD = l2s_n_w1l1; F = nfold_rb_slot | l2-slot |
| Frames | New rectangle list after the sheet changes; supersedes l2-slot 56ed83e6 | l2-slot, then g2-slot |

Block order: bias_dist_pd, bg_core_pd (no differences), then vcm_rb, oa_core_pd, bias_tree_rb, vref_s2d_rb.

## Owner, 2026-12-03 ~02:15 UTC: art and shield out for now

"ignore the art and its shield for now. I'll add them back in the end if there is space."
The slot_16 rebuild places neither `papst_text` nor `aloisius_art` nor a Metal4 shield; no space is reserved for them.
This replaces "papst_text keeps a place with a Metal4 shield under it" (answer 5) for the rebuild. The owner adds the
art at the end if space allows. Supply routing above Metal3 at slot level stays allowed.

## Owner, 2026-12-03 ~02:30 UTC: input pad floorplan

"input pair in the 75um pad for now." That is option B of `docs/migration/l2-input-pad/PAD75_PROPOSAL.md`
(claude/l2-input-pad): in the 75 um gutted pad, `rtie_pair` and the 4-unit array (A1 A2 F1 F2), in the `cdm_right`
variant (resistor-and-diode block moved 19.6 um right, made and LVS-checked by g1-pad-devices). The rest of the
input amplifier becomes a compact block in the slot, right behind the pad (estimate 20000 um2 routed).

Consequences:
1. Layout follows sheets: the slot part needs its own xschem sheet, and the pad sheet instantiates only what stays in
   the pad. l2-input-pad proposes the split (cell names, ports, the 7 core-edge signals); g2-input-pad (owner of the
   input pad sheets) draws it; check_sheets / netlist identity of the whole amplifier before and after.
2. l2-input-pad builds the pad part and the slot part; l2-slot reserves room for the slot part right behind the
   pad in the slot_16 floorplan and instantiates it there (slot_16.sch gets the instance: g2-slot).
3. "for now": the choice may be revisited; keep the split reversible (the whole amplifier netlist unchanged).

## Owner, 2026-12-03 ~02:35 UTC: LU.7 below 3 %, second contact row

Asked about bias_dist_pd (claude/l2-slot eea9710f): three PMOS wells below the LU.7 guideline (OA mirror 2.2 %, BG
mirror 2.9 %, PBCV 2.8 %), LU.3 / LU.4 pass. Owner: **"Second contact row"** on those rings.

- l1-pmos-arrays: second contact row on the ring of pmos_dist_oa_mirror and pmos_dist_bg_mirror.
- l2-slot: second contact row on l2s_p_w12l1nf2 (PBCV); rebuild bias_dist_pd.
- Coordinator, following this answer: the same applies to any well of an assembled block whose LU.7 stays below 3 %
  (block-level lu_check --per-well); the cell's generator adds the second row. This replaces item 3 of the
  "compactness first" section (7d7948c7) for LU.7.
