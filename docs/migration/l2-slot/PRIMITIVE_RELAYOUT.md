# Primitive re-layout, session l2-slot (2026-12-03)

The coordinator's task (`docs/launch/PRIMITIVE_RELAYOUT_TASK.md` on `migration`, 46ba5808) with the owner's remarks:
the l2-slot primitives are drawn again with the same devices, W / L / nf and nets. Each cell keeps its name and its
ports. A cell that is broken up is replaced in the block by its devices, so no new primitive comes in its place.
`s16_core` and `s16_bg` are **not** rebuilt with these cells until the coordinator has accepted the L1 sessions' cells.

Generator: `scripts/l2_slot/relayout_prims.py` (`fetch` first, then `<cell> ...`). Outputs go to
`macros/l2_slot_primitives/`: `layout/`, `netlist/`, `render/` and `verification/<cell>/`.
Checks per cell: KLayout DRC (PDK deck, 743 rules), KLayout LVS, a negative LVS test (two pin labels swapped, which
must fail), Magic DRC and Magic + netgen LVS.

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
| `l2s_p_w1l1` | pfet_06v0 W 1 L 1 | SVPG, SPG, TSP, SPU (`pmos_slot_switches`) | 4.78 x 4.48 | g / d |

Ports are `d g s` plus the bulk (`vss` or `vdd`). Each cell passes all five checks. Group previews: the devices of
each former cell sit side by side with their outlines abutting, bottom-aligned, and share one joined tap strip (the
PMOS also share one n-well), as the block would place them at stretto. These are not primitives and are checked with
KLayout DRC only.

| Preview | Before (cell) | Preview | Area | KLayout DRC | Renders |
| --- | --- | --- | --- | --- | --- |
| `oa_nsmall_slot_preview` | 14.58 x 19.23 | 15.00 x 12.68 | 190 vs 280 um2 (-32 %) | 0 | `oa_nsmall_slot_preview.png`, `_zoom` |
| `pmos_slot_switches_preview` | 24.70 x 9.32 | 33.46 x 7.48 | 250 vs 230 um2 (+9 %) | 0 | `pmos_slot_switches_preview.png`, `_zoom` |

`pmos_slot_switches` in one row is 9 % larger than the old cell. The block can fold it into two rows. Under the
repartition (`S16_CORE_PARTITION.md`, frame list) the group is split up anyway: PS0..2, TSP and SPU go to
`pmos_dist_switches`, SVPG to `pmos_oa_core_misc` and SPG to `pmos_bg_startup` (all l1-pmos-arrays). Until those cells
exist, the generic `l2s_p_*` cells are the reference.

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

- `s16_core` / `s16_bg` are not rebuilt with these cells; that waits for the coordinator's acceptance of the L1 cells.
  `s16_bg` stays on hold (WIP 54c47b31).
- The primitive frames on the sheets wait for the owner's decisions 1 and 2 (`S16_CORE_PARTITION.md` section 4).
