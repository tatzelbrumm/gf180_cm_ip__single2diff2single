# Pad part of the split input pad: `gf180mcu_IOPadSingle2Diff` (session l2-input-pad, 2026-12-03)

Owner, 2026-12-03 (`docs/launch/l2_s16_core_REPARTITION_TASK.md`): "input pair in the 75um pad for now" = option B
(`PAD75_PROPOSAL.md`); split, cells and pins as `SPLIT_PROPOSAL.md` (approved by the coordinator). Sheet: g2-input-pad's
split, `claude/g2-input-pad` `98cbd21c` (accepted, not yet on `migration`). Numbers: [V] measured, with the command and
file named; [I] estimate.

- Layout: `macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz`, cell
  `gf180mcu_IOPadSingle2Diff`, 75 x 350 um, abutment box 0 0 75 350 (one 0/0 shape).
- Builder: `macros/gf180mcu_IOPadSingle2Diff/scripts/layout/build_pad75.py` (module docstring = the floorplan).
- Results: `macros/gf180mcu_IOPadSingle2Diff/verification/gf180mcu_IOPadSingle2Diff/` (`RESULTS.txt` lists each).
  The 155 um results that were there are on `claude/archive-wide-pads-20261202` (`3b7568e3`), unchanged.
- Renders: `.../verification/gf180mcu_IOPadSingle2Diff/render/pad75_{full,upper,core_edge,south}.png`.

## 1. What is where (pad-local um, core edge y = 350)

| Item | Where | Notes |
| --- | --- | --- |
| Pad | `cdm_right` variant of g1-pad-devices (`macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in.gds.gz`, `0615202e`): resistor-and-diode block moved 19.6 um right | stub labels ng*/pg* dropped, `ana` / `IP_IN` dropped (internal), `PAD` renamed `pad` |
| Gate ties `rtie_pair` | (59.5, 214.0), right of the PAD riser (Metal2 x 56.1-58.1) | ng / pg bars as in `s2d_pad_in`; the pg bar lengthened from x 63.485 to 65.29 to reach the pg pin |
| `pmos_unit_array4_g53` + `deg_r4_ab` | lower left (2.5, 215.5), 36.42 x 123.78; resistor centred in the array's channel (ISOSUB box), source jogs as in the 155 um layout | A1 A2 = u0 u1 (`ana` / `vref`), F2 = u2 (`outn` / `vcm`), F1 = u3 (`vcm` / `outp`) |
| South channel | Metal1 tracks y 213.3 + 0.66 k (k = 0..4), between the ng bar (top 212.8) and the array | k 0: `vref` west + `ana` east; k 1 empty (no fold node beside `ana`); k 2 `y`, 3 `vcm`, 4 `x` |
| Right lane | Metal1 x 38.9 (`x`), 39.8 (`vcm`), 40.7 (`y`), between the array's Metal1 (37.91) and the moved block's Metal1 (42.41); to Metal2 at y 335 | equal pitch, `vcm` in the middle |
| Left lane | Metal1 x 2.0 (`vref`), between the pad's VSS ring Metal1 (0.41) and the array's Metal1 (3.51) | |
| `ana` | south: Metal2 riser x 41.75 into the left end of the block's `ana` stub (y 292.1..294.6); north: track east to x 57.075, Metal2 down onto the stub top (y 309.8) | not a port; the block's stub joins both |
| North channel | Metal1 tracks y 338.75 + 0.66 k (k = 0..5): `ana`, `vref`, `x`, `y`, `outp`, `outn` | `outp` above `vref` and `x` (its riser at 25 passes their pin stubs at 24.61 / 25.37) |
| `vbp` | the array's east vbp line (Metal2 x 36.97, ends 15.1 um below the array top) extended straight up to the core edge | |

**Core-edge pins [V]** (Metal2 0.38 um wide reaching y = 350, labels 36/10; `pad_edge_check.py --pins`, file
`pad_edge_check.txt`): `outn` 20.0, `outp` 25.0, `vref` 30.0, `vbp` 36.97, `vcm` 39.8, `x` 45.0, `y` 50.0. Changed
from the proposal: `vbp` 35 -> 36.97 (its line goes straight up), `vcm` 40 -> 39.8 (its lane goes straight up). Order
as proposed.

**Metal3 and above inside the pad:** no wiring. Only Via2 taps with their Metal3 landing pads under the pad's own
rails: 8 under DVDD (the array's two vdd lines at y 265.5, 273.5, 281.5, 297.5), 1 under DVSS (`deg_r4_ab` body), and
`rtie_pair`'s dvdd / dvss taps as in `s2d_pad_in`.

**Cell names:** four cells of the `cdm_right` pad have the default pad's names but different content
(`gf180_cm_io__asig_in`, `gf180_cm_io__asig_in_base`, `comp018green_esd_cdm`, `comp018green_out_paddrv_4T_PMOS_GROUP`;
compared shape by shape). In this GDS they carry the suffix `_cdmr`, so that a chip GDS with both pad forms cannot mix
them up. The primitives are flattened into the top cell; one top cell.

**Room left in the pad [V, from the free-zone map]:** D1' below the block (x 39.75..72.5, y 209.75..264.5) except
`rtie_pair` (59.5..69.3 x 214..224.4), the PAD riser (56.1..58.1) and the `ana` riser (x 41.75); D2' above the block
(x 39.75..72.5, y 311.75..346.75) except the `ana` riser (57.075) and the core pins at 45 / 50 above y 339.

## 2. Checks [V]

| Check | Command | File | Result |
| --- | --- | --- | --- |
| KLayout DRC, PDK deck, all but density / antenna | `scripts/layout/run_checks.sh <gds> gf180mcu_IOPadSingle2Diff netlist/lvs/gf180mcu_IOPadSingle2Diff_pad75_lvs.spice <out>` | `gf180mcu_IOPadSingle2Diff.drc.lyrdb` | 743 rules, **0 items** |
| KLayout DRC, all decks | same | `gf180mcu_IOPadSingle2Diff.drc_all.lyrdb` | 3 items: `PL.8` 1 (poly density over the cell), `DCF.1a` 2 (dummy COMP in the free rooms D1' / D2'); die-level fill rules |
| Magic + netgen LVS against the pad-part LVS reference | same (`macros/gf180_cm_io/scripts/lvs_magic.sh`) | `magic_lvs/gf180mcu_IOPadSingle2Diff.lvs.out` | **match uniquely**, 48 devices, 22 nets, 12 ports |
| LVS reference = g2-input-pad's pad-part sheet netlist | `scripts/layout/lvs_equiv.py --rev origin/claude/g2-input-pad --ref netlist/lvs/gf180mcu_IOPadSingle2Diff_pad75_lvs.spice --out verification/gf180mcu_IOPadSingle2Diff/lvs_equiv_pad75` | `lvs_equiv_pad75/report.txt` | **EQUIV: MATCH** at `98cbd21c` (23 devices each side after the listed reductions; `Rsub` dropped as a simulation element) |
| negative test of the equivalence | same with `--ref lvs_equiv_pad75/negative/wrong_outp_outn_swapped.spice --out .../negative` (F1 / F2 gates swapped) | `lvs_equiv_pad75/negative/report.txt` | MISMATCH, as it must |
| Contacts of the kept ESD blocks | `scripts/layout/check_pad_contacts.py <cdm_right pad> gf180_cm_io__asig_in <gds> gf180mcu_IOPadSingle2Diff --internal ana` | `contacts.txt` | **PASS**: DVDD, DVSS, VDD, VSS, PAD, `ana` keep all contacts on one net each; ng0..7 on one net, pg0..7 on one net |
| Harness pad edge check | `pad_edge_check.py --pins` (fork branch `wide-custom-pads-cm` `ba94c12`, read only) | `pad_edge_check.txt` | `EDGE_SUMMARY ok`; the seven pins found; two warnings on the pad's own Metal2 VSS abutment strips (0.15 um shifted, from the base cell) |
| Latch-up, core rules | `lu_check.py --per-well <gds>` (`scripts/l2_slot/lu_check.py`, `claude/l2-slot` `eea9710f`) | `lu_check_per_well.md` | amplifier wells: LU.4 <= 9.53 um (ok); LU.7 15.5 % (eight tub wells) and **2.9 %** (the two tail wells, < 3 %: section 4). Pad's own clamps (Latchup_MK, I/O rules IO.1-IO.4; coordinator 02:23): LU.4 22.66 / LU.3 21.02 um, as in the bare pad |

Primitives (pinned): `pmos_unit_array4_g53` `616fa52a` (generated by `gen_prims.py` with l1-pmos-arrays'
`pmos_arrays.unit_array`), `deg_r4_ab` and `rtie_pair` `c80d8d2b` (l1-passives), pad `cdm_right` `0615202e`, pad
netlist `92bbe8d6`. No NMOS primitive is in the pad part.

## 3. Wiring capacitance inside the pad part [V]

`scripts/layout/pex_magic.sh <gds> gf180mcu_IOPadSingle2Diff verification/gf180mcu_IOPadSingle2Diff/pex "DVDD DVSS
VDD VSS pad outn outp vref vbp vcm x y"` (Magic, C and coupling C, no R; 313 capacitors), then
`scripts/sim_l2/net_caps.py pex/gf180mcu_IOPadSingle2Diff.pex.spc ...` -> `pex/net_caps.md`. Layout capacitance only
(device capacitances stay in the models).

| Net | C total (fF) | largest partners (fF) |
| --- | --- | --- |
| `outn` | 5.8 | VSS 1.5, a tub well 1.4, y 1.2, DVSS 1.0 |
| `outp` | 6.0 | a tub well 1.4, VSS 1.1, DVSS 0.9, x 0.9 |
| `x` | 38.6 | vcm 11.6, VSS 7.4, DVDD 6.0, y 2.5 |
| `y` | 39.0 | vcm 10.3, VSS 10.0, DVDD 4.7, ana 3.4 |
| `vref` | 32.8 | VSS 13.4, DVDD 4.5, DVSS 3.0, VDD 2.5 (no x, no y) |
| `vcm` | 34.6 | x 11.6, y 10.3, VSS 5.0, DVDD 2.6 |
| `vbp` | 137.0 | DVDD 90.8 (the array's vbp lines run beside its vdd lines), DVSS 12.3, VSS 11.9 |
| `ana` | 117.3 | DVDD 55.3, DVSS 35.1 (mostly the CDM block's own diodes and resistor), VSS 12.9, y 3.4 |

The first build put `x`, `y`, `vref`, `vcm` all in the right lane: `x` -> `vref` 17.3 fF and nothing from `y`,
`vcm` 11.8 / 16.3 fF, `y` -> `ana` 5.8 fF. A bias line that sees one fold node more than the other turns the
differential signal into a disturbance on that gate (`vref` drives A1 A2). Now `vref` has its own lane on the left
and sees neither, `vcm` sits between `x` and `y` (11.6 / 10.3 fF), and the empty south track and the `ana` riser
moved 0.75 um further out bring `y` -> `ana` to 3.4 fF. `outp` / `outn` carry only about 6 fF inside the pad; their
wiring to the slot part adds the rest.

The amplifier's bandwidth and phase margin need both parts' wiring (the 1 MHz need): after the slot part.

## 4. Open: LU.7 of the two tail wells (2.9 %)

The owner's rule of 02:35 (`l2_s16_core_REPARTITION_TASK.md`): "second contact row" where LU.7 stays below 3 %; the
cell's generator adds it. The tail row of `pmos_unit_array4_g53` (tails 8 x 20/4 and 4 dummies 4/4 per row, one n+
ring) is at 2.9 % [V]. Its generator is l1-pmos-arrays' `pmos_arrays.unit_array`, which has no ring-rows option
(`tap_ring(rows=2)` exists since `fddad169`; `unit_array` calls it with one row). A second row on the tail ring adds
0.5 um on each side: the array grows to about 37.4 x 125.8 um [I]. That still fits [I]: with the array's Metal1 then
ending at x 38.91, the right lane keeps its 3 tracks at x 39.4 / 40.3 / 41.2 and the `ana` riser at about 41.85
(Metal2 0.37 um from the block's at 42.41), with less room between `y` and `ana`; the north channel loses 2 um of its
9.8. Asked of the coordinator: l1-pmos-arrays adds `ring_rows` (or a tail-ring-only
option) to `unit_array`, or I add it in `scripts/primitives/pmos_arrays.py` with the default unchanged (other cells
XOR-identical), then regenerate `pmos_unit_array4_g53` and rebuild.

## 5. Next

- Slot part `s2d_slot` (new layout cell; sheet `s2d_slot.sch` of g2-input-pad): compact, Metal1 / Metal2; the sink
  cells with the merged S/D channels are now on `migration` (`6b5bf901`, l1-nmos-arrays `20604d0c`).
- Then the extraction of both parts with the wiring between them and the bandwidth / phase margin (`s2d_sys`).
