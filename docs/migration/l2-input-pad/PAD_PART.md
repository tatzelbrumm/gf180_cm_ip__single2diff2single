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
| Pad | `cdm_right` variant of g1-pad-devices (`macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in_cdmr.gds.gz`, cell `gf180_cm_io__asig_in_cdmr`, `36276de7`: names `31a2a1c5`, three orphan 36/10 boxes removed): resistor-and-diode block moved 19.6 um right | stub labels ng*/pg* dropped, `ana` / `IP_IN` dropped (internal), `PAD` renamed `pad` |
| Gate ties `rtie_pair` | (59.5, 214.0), right of the PAD riser (Metal2 x 56.1-58.1) | ng / pg bars as in `s2d_pad_in`; the pg bar lengthened from x 63.485 to 65.29 to reach the pg pin |
| `pmos_unit_array4_g53` + `deg_r4_ab` | lower left (2.0, 215.5), 37.42 x 125.78 (l1-pmos-arrays `af5c76d1`: two contact rows on the tail-well rings); resistor centred in the array's channel (ISOSUB box), source jogs as in the 155 um layout | A1 A2 = u0 u1 (`ana` / `vref`), F2 = u2 (`outn` / `vcm`), F1 = u3 (`vcm` / `outp`) |
| South channel | Metal1 tracks y 213.3 + 0.66 k (k = 0..4), between the ng bar (top 212.8) and the array | k 0: `vref` west + `ana` east; k 1 empty (no fold node beside `ana`); k 2 `y`, 3 `vcm`, 4 `x` |
| Right lane | Metal1 x 38.9 (`x`), 39.8 (`vcm`), 40.7 (`y`), between the array's Metal1 (38.41) and the moved block's Metal1 (42.41); to Metal2 at y 335 | equal pitch, `vcm` in the middle |
| Left lane | Metal1 x 2.0 (`vref`), between the pad's VSS ring Metal1 (0.41) and the array's Metal1 (3.01) | |
| `ana` | south: Metal2 riser x 41.75 into the left end of the block's `ana` stub (y 292.1..294.6); north: track east to x 57.075, Metal2 down onto the stub top (y 309.8) | not a port; the block's stub joins both |
| North channel | Metal1 tracks y 340.75 + 0.66 k (k = 0..5): `ana`, `vref`, `x`, `y`, `outp`, `outn` | `outp` above `vref` and `x` (its riser at 25 passes their pin stubs at 24.61 / 25.37) |
| `vbp` | the array's east vbp line (Metal2 x 36.97, ends 15.1 um below the array top) extended straight up to the core edge | |

**Core-edge pins [V]** (Metal2 0.38 um wide reaching y = 350, labels 36/10; `pad_edge_check.py --pins`, file
`pad_edge_check.txt`): `outn` 20.0, `outp` 25.0, `vref` 30.0, `vbp` 36.97, `vcm` 39.8, `x` 45.0, `y` 50.0 (unchanged by the new array: its origin moved from x 2.5 to 2.0, so its vbp line and the lanes stay where they were). Changed
from the proposal: `vbp` 35 -> 36.97 (its line goes straight up), `vcm` 40 -> 39.8 (its lane goes straight up). Order
as proposed.

**Metal3 and above inside the pad:** no wiring. Only Via2 taps with their Metal3 landing pads under the pad's own
rails: 8 under DVDD (the array's two vdd lines at y 265.5, 273.5, 281.5, 297.5), 1 under DVSS (`deg_r4_ab` body), and
`rtie_pair`'s dvdd / dvss taps as in `s2d_pad_in`.

**Cell names:** the pad file is used as g1-pad-devices delivers it (`31a2a1c5`, cleaned in `36276de7`): its top and base cells, whose
content differs from the default pad's, are `gf180_cm_io__asig_in_cdmr` / `gf180_cm_io__asig_in_base_cdmr`; every
other cell keeps its PDK name and content. Check [V] (`scripts/layout/check_pdk_cells.py <gds>`, file `pdk_cells.txt`):
every cell of this GDS whose name is in `gf180mcu_ocd_io.gds` is flat-identical there (merged-region XOR per layer
empty, texts equal): **PDK CELLS: SAME (16 common cells)**. (Until 6cffbf50 this builder renamed four cells itself,
two of them on a wrong, shape-order-dependent comparison; geometry unchanged by the switch, flat XOR 0.) The
primitives are flattened into the top cell; one top cell.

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
| Contacts of the kept ESD blocks | `scripts/layout/check_pad_contacts.py <cdm_right pad _cdmr> gf180_cm_io__asig_in_cdmr <gds> gf180mcu_IOPadSingle2Diff --internal ana` | `contacts.txt` | **PASS**: DVDD, DVSS, VDD, VSS, PAD, `ana` keep all contacts on one net each; ng0..7 on one net, pg0..7 on one net |
| PDK-named cells = PDK library | `scripts/layout/check_pdk_cells.py <gds>` | `pdk_cells.txt` | **SAME**, 16 common cells (flat XOR 0, texts equal) |
| Harness pad edge check | `pad_edge_check.py --pins` (fork branch `wide-custom-pads-cm` `ba94c12`, read only) | `pad_edge_check.txt` | `EDGE_SUMMARY ok`; the seven pins found; two warnings on the pad's own Metal2 VSS abutment strips (0.15 um shifted, from the base cell) |
| Latch-up, core rules | `lu_check.py --per-well <gds>` (`scripts/l2_slot/lu_check.py` as on migration, `1e76e21b`: diffusion under Latchup_MK reported separately, I/O rules IO.1-IO.4) | `lu_check_per_well.md` | amplifier wells: LU.4 <= 9.53 um (ok); LU.7 15.5 % (eight tub wells) and 6.0 % (the two tail wells, two contact rows; 2.9 % with the one-row array, section 4); substrate LU.3 0.84 um. The pad's own clamps (Latchup_MK, 2136 um2 in n-wells, 1798 um2 in the substrate) are under IO.1-IO.4 (coordinator, 02:23) |

Primitives (pinned): `pmos_unit_array4_g53` `af5c76d1` (l1-pmos-arrays, `macros/l1_pmos_primitives/layout/`; the
earlier one-row copy in this macro's `layout/klayout/prims/` is no longer used by the pad part), `deg_r4_ab` and `rtie_pair` `c80d8d2b` (l1-passives), pad `cdm_right` `_cdmr` `36276de7`, pad
netlist `92bbe8d6`. No NMOS primitive is in the pad part.

## 3. Wiring capacitance inside the pad part [V]

`scripts/layout/pex_magic.sh <gds> gf180mcu_IOPadSingle2Diff verification/gf180mcu_IOPadSingle2Diff/pex "DVDD DVSS
VDD VSS pad outn outp vref vbp vcm x y"` (Magic, C and coupling C, no R; 313 capacitors), then
`scripts/sim_l2/net_caps.py pex/gf180mcu_IOPadSingle2Diff.pex.spc ...` -> `pex/net_caps.md`. Layout capacitance only
(device capacitances stay in the models). With the two-row array and the cleaned pad (301 capacitors, no floating node;
the three orphan 36/10 boxes were the floating nodes tied by 1 TOhm before):

| Net | C total (fF) | largest partners (fF) |
| --- | --- | --- |
| `outn` | 5.5 | a tub well 1.4, VSS 1.4, y 1.2, DVSS 1.0 |
| `outp` | 5.7 | a tub well 1.4, VSS 1.0, DVSS 0.9, x 0.9 |
| `x` | 41.0 | vcm 11.7, DVDD 8.6 (its lane is next to the array's tail ring), VSS 6.9, y 2.4 |
| `y` | 39.1 | vcm 10.4, VSS 9.9, DVDD 4.1, ana 3.4 |
| `vref` | 33.3 | VSS 13.2, DVDD 5.0, DVSS 3.2, VDD 2.5 (no x, no y) |
| `vcm` | 34.8 | x 11.7, y 10.4, VSS 5.0, DVDD 2.6 |
| `vbp` | 133.7 | DVDD 87.1 (the array's vbp lines run beside its vdd lines), VSS 12.5, DVSS 12.0 |
| `ana` | 117.5 | DVDD 55.5, DVSS 35.1 (mostly the CDM block's own diodes and resistor), VSS 12.9, y 3.4 |

The first build put `x`, `y`, `vref`, `vcm` all in the right lane: `x` -> `vref` 17.3 fF and nothing from `y`,
`vcm` 11.8 / 16.3 fF, `y` -> `ana` 5.8 fF. A bias line that sees one fold node more than the other turns the
differential signal into a disturbance on that gate (`vref` drives A1 A2). Now `vref` has its own lane on the left
and sees neither, `vcm` sits between `x` and `y` (11.7 / 10.4 fF), and the empty south track and the `ana` riser
moved 0.75 um further out bring `y` -> `ana` to 3.4 fF. `outp` / `outn` carry only about 5.6 fF inside the pad; their
wiring to the slot part adds the rest.

The amplifier's bandwidth and phase margin need both parts' wiring (the 1 MHz need): after the slot part.

## 4. LU.7 of the two tail wells: resolved

The one-row array had the two tail wells at 2.9 % [V] (`lu_check.py --per-well`), below the owner's 3 % guideline
(02:35: "second contact row"). l1-pmos-arrays added a ring-rows option to `unit_array` and rebuilt
`pmos_unit_array4_g53` with two contact rows on the tail rings (`af5c76d1`, accepted, migration `a96d742c`):
37.42 x 125.78 um. Placed at (2.0, 215.5) instead of (2.5, 215.5): the array's Metal1 then ends at x 38.41, so the
right lane (x 38.9 / 39.8 / 40.7), the `ana` riser (41.75) and the `vbp` pin (36.97) stay where they were; the north
tracks moved up 2 um (y 340.75 ..). Tail wells now 6.0 % [V]; all checks of section 2 rerun on this layout.

## 5. Rebuild on the cleaned pad (2026-12-03)

g1-pad-devices removed three orphan 36/10 boxes (in_c's PU / PD / Y pins) from the pads' top cells (`36276de7`, migration
`60643a0c`). The pad part rebuilt on it: flat XOR against `a3bb07f8` = those three 36/10 boxes, nothing else [V].
All checks of section 2 rerun on the rebuild with the same results; the extraction has no floating node any more.

## 6. Next

- Slot part `s2d_slot` (new layout cell; sheet `s2d_slot.sch` of g2-input-pad): compact, Metal1 / Metal2; the sink
  cells with the merged S/D channels are now on `migration` (`6b5bf901`, l1-nmos-arrays `20604d0c`).
- Then the extraction of both parts with the wiring between them and the bandwidth / phase margin (`s2d_sys`).
