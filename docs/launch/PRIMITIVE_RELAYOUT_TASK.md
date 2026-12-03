# Re-layout of the MOSFET layout primitives (owner remarks, 2026-12-03)

Owner: "first I need to have the layout primitives relaid out." The remarks below are the owner's, per cell, verbatim
in the second column. The per-sheet re-partition of s16_core (l2_s16_core_REPARTITION_TASK.md, decisions 1 to 3)
comes after this and is not part of it.

| Cell | Owner remark | Who |
| --- | --- | --- |
| `bg_npair_slot` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `nab_d2s_pad` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `ncasc_d2s_pad` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `ncasc_s2d_pad` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `nmirror_bd_slot` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `nmirror_rb_slot` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `oa_npair_slot` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `oa_triode_slot` | rotate transistors so gates are connected by abutment | l1-nmos-arrays |
| `nfold_rb_slot` | where is this in the schematics? Needs to be completely rearranged | l1-nmos-arrays |
| `pmos_oa_mirror` | rotate transistors so gates are connected by abutment | l1-pmos-arrays |
| `pmos_oa_cascodes` | abut gates, maybe rotate transistors, break out small transistors | l1-pmos-arrays |
| `pmos_rb_tails` | look ok | no change |
| `pmos_rb_tubs` | seem ok | no change |
| `bg_nsmall_slot` | transistors need to be completely rearranged by stretto | l2-slot |
| `nsw_rb_slot` | get rid of guard structures at stretto stage, abut gates and sources where possible | l2-slot |
| `oa_nsmall_slot` | break up into simple transistors | l2-slot |
| `pmos_slot_switches` | break up at stretto level | l2-slot |
| `l2s_su_oa` | put transistors side by side so gates are connected by abutment | l2-slot |
| `l2s_tgp` | route as simple transistor | l2-slot |
| `l2s_tsn` | route as simple transistor | l2-slot |
| `capb_cb` | possibly change aspect ratio | l2-slot (sets the box; regenerate with the passives generator) |

`nfold_rb_slot` today: BNC (`bias_tree_rb`, 1/15), F (`vref_s2d_rb`, 40/2 nf 4), and the end dummies DFLD
(20/2, on no sheet). See S16_CORE_PARTITION.md section 2.

## Rules

1. Device content unchanged (same devices, W, L, total nf, nets; dummies as now unless a remark says otherwise),
   unless the remark asks to break a cell up. "Gates connected by abutment": devices that share a gate net are
   placed so one poly gate runs through them (legal in gf180mcuD, l1-nmos-arrays 2026-12-02; cf. the stacked
   `bg_npair_slot` 69808bb, on hold until now).
2. Per cell: KLayout DRC 0, KLayout LVS match against its own netlist, Magic DRC 0, netgen match, one negative test
   (a changed device must fail); size before / after; a PNG render. Report to the coordinator, who accepts by rerun.
3. Keep the cell name and ports, so the blocks that place it (l2-slot, l2-input-pad, l2-output-pad) can swap it in.
   A cell broken up at stretto level is replaced by its devices in the block, not by a new primitive.
4. The pad blocks (l2-input-pad: `ncasc_s2d_pad`; l2-output-pad: `nab_d2s_pad`, `ncasc_d2s_pad`) rebuild only after
   the coordinator accepts the new cells.
