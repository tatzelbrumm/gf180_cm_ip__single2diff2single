# l2-slot: summary

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-slot`. Task
`docs/launch/L2_integration_TASK.md` (branch `migration`), session `l2-slot`. State 2026-12-02 04:35 UTC, control row rebuilt 19:10 to 19:35 UTC (row 18). Every number
names the command (section 6) and the output file it comes from. [V] verified here, [I] inferred, [U] unverified.

## 0. Assumptions and departures (read first)

1. **Fit:** the slot cells meant for the art box sum to 17232 um2 of outlines against 17004 um2 of box [V]
   (`FLOORPLAN.md`). Split as the coordinator accepted (2026-12-01 18:08): under the art `s16_core` (OA core with its
   legs, all distribution switches, replica bias, CB, OA start-up), 10473 um2 = 61.6 %; the bandgap group (`s16_bg`)
   outside, directly below the box (not at x 0..70 um as g2-slot proposed: 7 bandgap-to-core nets would need about
   500 um of wire around `aloisius_art`).
2. **Metal3** carries all wiring between primitives under the art (the primitives occupy Metal1 / Metal2, no
   channels); the coordinator accepted it (2026-12-02 04:03). No Metal4 / Metal5 of the circuits; Metal4 is the shield.
3. **Shield ground: `vss` = `vss_5v0`**, because every device under the box is on the slot's 5 V domain
   (`vdd_5v0` / `vss_5v0`, g2-slot INTERFACE.md); its substrate rings are `vss_5v0`. The shield is two strips
   (0..18.375 and 18.975..37.35 um of the box height, full width): the deck's MSLOT4.1 forbids unslotted metal wider
   than 30 um [V]; no slot-mark layer used (its handling in the Magic / harness flow is unknown). 47 Via1-Via2-Via3
   stacks on the NMOS substrate rings, 23 / 24 per strip; no Via4 (the art's Metal5 stays floating) [V].
4. **Sources:** schematics g2-slot DEVICES.md v4 (`claude/g2-slot` @ `cd9e1fb`); primitives pinned in
   `scripts/l2_slot/prims.py` (PMOS `ff6264e`, NMOS `2686c53`, passives `a242703`); five cells made here with the L1
   generators (`scripts/l2_slot/extra_prims.py`: `l2s_su_oa`, `l2s_su_bg` (MS1 2 x 0.36/30, v4), `l2s_tgp`,
   `l2s_tsn`, `l2s_rvcm` (RVCM 26 stripes; l1-passives' `rvcm` has 27)). Art: `tatzelbrumm/gf180_cm_slot16` @
   `0033b25` `final/gds/slot_16.gds`, read only.
5. **Layout forced changes** (drawn dummies, three finger splits) are in `BACKANNOTATION.md` for g2-slot's block
   sheets; the LVS references here already carry them.
6. **Built since (2026-12-02 04:30 to 04:45, coordinator's order):** supply straps from the wrapper's Metal5 pins and
   the metal tie of `s16_bg`'s `vss` to the shield; `iout1` / `iout2` to the pads' `iref` pins; bus resistors RB0..RB3;
   bypass capacitors. **Input pad pins re-pinned** to the real input pad (`s16_an_0_*` at y 251.385..256.665, `vref`
   335.315 since 2026-12-02 10:50; from claude/h-harness's harness LEF of `gf180mcu_IOPadSingle2Diff`, slot y = 332.355 - pad x,
   corrected from 332.37 by h-harness's run 7 (wrapper labels in claude/h-harness c35f07d)); the output
   pad's pins stay at the dummy positions (one table `PAD_PINS` in `scripts/l2_slot/slot16_top.py`).
7. **Control row (2026-12-02 05:10 to 08:40):** g2-slot's final `s16_ctrl`, on `migration` @ `be8e28c`
   (`macros/s16_ctrl/netlist/source/s16_ctrl.spice`, pin list `docs/migration/g2-slot/CONTROL_PINLIST.md`): the
   decoder's 22 gates (`std_inv_2` 7, `std_nand2_2` 8, `std_nor2_2` 7), 8 x `s16_ls5` = `std_inv_2` + fail-safe
   `ls_up_fs` (in / in_b, 108.41 x 29.32 um), 10 transmission gates `xgate`, 2 `hv_inv_1`: 50 cells; glue cells of
   `migration` @ `be8e28c` (the merge of l1-logic-macros), unchanged. First built 06:30 from `claude/g2-slot` @
   `d3d0896` with the earlier `ls_up_fs`, rebuilt from the final netlist (08:00 to 09:01). Builder fix on the way: a
   router node of a net placed next to its own off-grid access pad without a solid overlap left a 0.08 um neck after
   the closing (M2.1); such nodes / edges are now blocked for the net itself (`guard()` in `s16_core.py`, glue mode).
   **Rebuilt 2026-12-02 19:10 to 19:35 (schematic is master, owner 19:25; coordinator 19:09):** from `migration` @
   `2475ada6`: 8 x `s16_ls5` = `std_inv_2` + `level_shift_5v` (wired inverted, 9.75 x 16.30 um) + `hv_inv_1`, so 15
   `std_inv_2`, 10 `hv_inv_1`, 8 `level_shift_5v`, 10 `xgate`, 8 nand2, 7 nor2: 58 cells; glue cells of `migration` @
   `2475ada6` (identical to `be8e28c`). No keeper (open owner decision): each shifter has a strip of 58 x 8 um east of
   its output inverter kept free of the router's Metal1 / Metal2 (`KEEP` in `s16_ctrl.py`) for a 0.5 / 50 um x 4 PMOS
   stack (about 2 x 52 um). The previous description below is that of the `be8e28c` build. One block `s16_ctrl` (1180 x 88 um) in the free band
   along the slot's bottom edge at (8.7, 11.3): switches and `en_3v3` drivers at the west end (pad side), shifters in
   the middle (two rows of four, 14.7 um between the rows), decoder at the east end (next to
   `dig_in` / `enable`). The netlist's two 0 V joins are one net each (`bg5` = `en5`, `bg5_b` = `en5_b`). Supplies:
   `vdd3` = `vdd_3v3` (Metal5 pin, east edge), `vdd5` = `vdd_5v0` (Metal5 drop at x 700.5..707.8 extended down),
   `vss` = `vss_5v0` (Metal4 from the block up to the shield's spine; g2-slot's table: `vss` -> `vss_5v0`; `vss_3v3`
   is not connected in the slot, one net in the harness).
8. **Joined pins (g2-slot's `slot_16.spice`, accepted by the coordinator 08:01):** both pads' `en_3v3`, both pads'
   `en_3v3_b` (Vse0/1, Vseb0/1), and `vcm` = `s16_an_0_vcm` + `s16_an_1_vref` (Vsv1; `vref` goes to `s16_an_0_vref`
   only). The deck merges two pin labels on one net into one pin (`a,b`) and its port check (`check_ports`) then
   fails, so its overall verdict on `slot_16` reads "Netlists don't match" although every circuit, net, device and
   pin matches; `lvs_compare.py` is the verdict (row 15). `vss_3v3` and `vss_5v0` are one net in the extraction as
   well (the p-substrate under every NMOS; one net in the harness): the fourth merged pin.
9. **Slot-level devices of `slot_16.spice`** (missing until 09:10, found against the netlist): XPDV / XPDR (vcm / vref
   pull-downs, gate en5_b, 1 / 1 um; cell `l2s_pd` at (696, 140), ring tied to the control row's Metal4 vss strip)
   and XDO0..11 (hold `dig_out0..11` low, gate `vdd_3v3`, 1 / 0.7 um as the netlist; cell `l2s_do` at (1225, 120),
   ring and sources tied to the `vss_3v3` Metal5 pin, gate from the `vdd_3v3` strap); both cells from the
   l1-nmos-arrays generator (`extra_prims.py`), DRC 0, LVS match.

## 1. The three first criteria

(1) **Headroom at 3.0 V** [V], extracted `s16_core` with the schematic bandgap group around it, typical, 27 C
(`macros/s16_core/verification/sim/tb_extracted.txt`): pad currents iout1 = iout2 = 4.876 uA at 3.0 V vs 4.898 uA at
5.5 V (OA selected, -0.45 %), 5.095 vs 5.281 uA (bandgap selected, -3.5 %); vcm_rb 1.099 V at 3.0 V (1.139 V at
5.5 V); vref_rb 0.589 V at 3.0 V. Equal to the reference netlist at DC within 0.001 uA / 0.1 mV
(`tb_reference.txt`).
**Joint corners, both blocks extracted** [V] (`python3 scripts/l2_slot/tb_corners.py`, 120 runs per netlist set:
5 MOS corners with their resistor / MOS-capacitor corners x -40 / 27 / 125 C x 3.0 / 3.3 / 5.0 / 5.5 V x 2 modes;
`macros/slot_16/verification/sim/corners_extracted.txt`, `corners_reference.txt`): at 3.0 V, OA selected iout1 =
iout2 = 4.099 .. 5.996 uA (at 5.5 V 4.144 .. 6.037), bandgap selected 3.893 .. 6.905 uA (5.5 V: 4.036 .. 7.167);
vcm_rb 1.0882 .. 1.1072 V at 3.0 V, 1.0882 .. 1.1495 V over all (window 1.08 .. 1.15 V); vref_rb 0.461 .. 0.852 V;
I(vdd) 31.9 .. 60.1 uA. Extracted against reference, largest difference over all 120 runs: 0.002 uA, 0.02 mV (vcm),
0.21 mV (vref), 0.15 uA (I(vdd)).

**Supply current by block** [V] (`python3 scripts/l2_slot/idd_split.py`, `macros/s16_core/verification/sim/idd_split.txt`;
reference netlist, equal to the extracted one at DC), uA from `vdd_5v0`, typical, 27 C, OA selected (bandgap selected
in brackets) at 3.0 / 5.5 V: OA core 2.85 / 3.43 (0); distribution, three 5 uA legs incl. iout0 into the replica tree
and the two pad currents, 14.63 / 14.69 (15.28 / 15.84); `pad_ref_rb` without its 5 uA input 10.50 / 11.14 (10.97 /
11.98); vcm leg into RVCM 5.10 / 5.28; bandgap core 10.40 / 11.50; total 43.48 / 46.04 (41.75 / 44.61). The replica
bias function (its own 10.5..12.0 + iout0 about 4.9..5.3 + vcm leg 5.1..5.3 + bandgap core 10.4..11.5) takes about
31 to 34 uA, against the proposed 35 uA (`docs/migration/coordinator/LIMIT_CHANGES.md`).

(2) **Device voltages at 5.5 V** [I]: the layout adds only dummies (BACKANNOTATION.md). The worst new one is the
`nfold_rb_slot` end dummy (`nfet_06v0` 10/2, D = S = `vdd`, G = `vbnc`, B = `vss`): 5.5 V drain-bulk reverse, about
4 V gate-drain, within the 6 V device. All other dummies have D = S = their bulk or rail. Everything else as g2-slot's
`devv_5v5_*.txt`.

(3) **Pad pin outside the rails / ring unpowered** [I]: the layout puts no device on a pad net beyond the schematic
(LVS match of `s16_core`, `s16_bg` and `s16_analog`); g2-slot's `crit3.txt` applies unchanged. The pad nets themselves
are not wired yet.

## 2. Acceptance checks of the task

| # | Check | Command (section 6) | Output file (branch `claude/l2-slot`) | Result |
| --- | --- | --- | --- | --- |
| 1 | DRC, PDK deck, nothing beyond die coverage: `s16_core` | `drc.sh` | `macros/s16_core/verification/drc/s16_core.drc.lyrdb` | PASS: 743 rules, 0 [V] |
| 2 | the same, `s16_bg` | `drc.sh` | `macros/s16_bg/verification/drc/s16_bg.drc.lyrdb` | PASS: 743 rules, 0 [V] |
| 3 | DRC with the art merged in (`slot_16`) | `drc.sh`, and `DECKS=all` | `macros/slot_16/verification/drc/`, `drc_all/`; the art file alone: `drc_base/`, `drc_base_all/` | PASS: 743 rules, 0 (art alone: 0); full deck (777 rules) only die coverage: DCF.1a 15 with the control row (art alone 1), DCF.1b, PL.8, M1.4 to M5.4, MT.3 1 each; no antenna item [V] |
| 4 | Nothing of the circuits on Metal4 / Metal5 in the box; shield over the circuits, tied to ground, no via to the art | `check_box.py` | `macros/slot_16/verification/check_box.txt` | PASS: Metal5 in the box = the art's (XOR 0), Via4 0, Metal4 in the box 16730 um2 = the shield only, 47 Via3 all under it [V] |
| 5 | LVS `s16_core` (KLayout, `combine`, `check_ports`) | `lvs.sh` | `macros/s16_core/verification/lvs/s16_core.lvs.log` | PASS: "Congratulations! Netlists match." Negative test (d0 / d1 labels swapped): fails as it should (`lvs_negative/`) [V] |
| 6 | LVS `s16_core`, Magic + netgen on the hierarchy (common rules: Dualgate per cell) | `sak-drc.sh -m`, `sak-lvs.sh` | `macros/s16_core/verification/magic/` | PASS: Magic DRC COUNT 0; "Circuits match uniquely"; all 203 MOS extracted as 6 V devices [V] |
| 7 | LVS `s16_bg`, KLayout and Magic + netgen | `lvs.sh`, `sak-*` | `macros/s16_bg/verification/lvs/`, `magic/` | PASS: "Netlists match"; Magic DRC 0; "Circuits match uniquely" [V] |
| 8 | LVS of both blocks with the channel wiring (`s16_analog`) | `lvs.sh` | `macros/slot_16/verification/lvs_s16_analog/s16_analog.lvsdb` | PASS: "Netlists match" (`s16_bg`'s ground tied to the shield in metal: channel Metal3, Via3, Metal4 bar) [V] |
| 9 | Extraction and the block's deck on the extracted netlist, typical | `kpex`, `tb_s16_core.py` | `macros/s16_core/verification/pex/s16_core_kpex25d_CC.spice`, `verification/sim/tb_*.txt` | PASS: 204 MOS, 383 coupling capacitors; DC = reference; start-up after a 1 us supply ramp, t90 of iout1 1.48 us extracted vs 1.10 us reference (OA, 3.0 V), 0.89 / 0.89 us (bandgap) [V]. kpex's internal LVS runs without `combine` and reports a mismatch; irrelevant to the extracted netlist [V] |
| 10 | Supplies, ground tie, pad nets `iout1` / `iout2`, bus resistors, bypass capacitors in `slot_16` (items 1, 2, 4) | `slot16_top.py`, `drc.sh`, `check_box.py`, `lvs.sh` on `slot_16` (flat reference with the 63 wrapper pins) | `macros/slot_16/verification/drc/`, `drc_all/`, `check_box.txt`, `lvs_slot_16/slot_16.lvs.log` | PASS: DRC 743 rules 0; full deck only die coverage (DCF.1a 7, art alone 1); box check PASS; "Netlists match" [V] |
| 11 | Extraction of `s16_bg`; joint corners on both blocks extracted | `kpex`, `tb_corners.py` | `macros/s16_bg/verification/pex/s16_bg_kpex25d_CC.spice`, `macros/slot_16/verification/sim/corners_*.txt` | section 1 |
| 12 | Mismatch Monte Carlo on both blocks, extracted and reference (typical, 27 C, 3.3 V, 200 seeds per mode, g2-slot's method) | `tb_mc.py` | `macros/slot_16/verification/sim/mc_extracted.txt`, `mc_reference.txt` (+ `.json`) | extracted / reference: OA iout1 4.889 / 4.890 uA, sigma 9.48 / 9.51 %; bandgap 5.116 / 5.120 uA, sigma 1.77 / 1.82 %; iout1 vs iout2 sigma 0.64 / 0.66 % (OA), 0.67 / 0.70 % (bandgap); vcm_rb sigma 19.35 / 20.14 mV; vref_rb sigma 26.94 / 27.71 mV (OA), 7.29 / 8.66 mV (bandgap). g2-slot's schematic run (n = 60, `docs/migration/g2-slot/results/mc_*.txt`): 9.87 %, 1.67 %, 0.74 / 0.78 %, 19.37 mV, 29.41 mV. The layout adds nothing measurable [V] |
| 13 | Supply of the replica-bias function over the 120 joint corners (coordinator's request; proposal 35 uA) | `idd_split.py corners` | `macros/slot_16/verification/sim/idd_split_corners.txt` / `.json` | pad_ref_rb + dist/3 + vcm leg + bandgap core: OA 24.8..42.1 uA, bandgap 24.1..45.7 uA (typical 27 C 30.9..34.1); above 35 uA at all ff corners and fs / sf / typical at 125 C. Split on the reference netlists; their I(vdd) = the extracted corner runs within 0.145 uA [V] |
| 14 | Control row `s16_ctrl` (`migration` be8e28c, 50 glue cells) | `s16_ctrl.py`, `drc.sh`, `lvs.sh`, `sak-drc.sh -m` | `macros/s16_ctrl/verification/drc/`, `lvs/`, `magic/` | PASS: KLayout 743 rules 0; Magic DRC COUNT 0; "Netlists match" (flat reference from g2-slot's netlist and the cells' CDL) [V] |
| 18 | Control row rebuilt from `migration` @ `2475ada6` (`level_shift_5v` shifters, 58 glue cells, keeper room) and `slot_16` with it | `s16_ctrl.py`, `drc.sh`, `lvs.sh`, `sak-drc.sh -m`, `lvs_equiv_slot.py ctrl`; `slot16_top.py` (`SLOT_FIRST` below), `drc.sh` (+ `DECKS=all`), `check_box.py`, `lvs.sh`, `lvs_compare.py`, `lvs_equiv_all.sh`, `check_pad_pins.py` | as rows 14 to 17 | PASS: `s16_ctrl` KLayout 743 rules 0, Magic DRC COUNT 0, "Netlists match"; reference = migration's `s16_ctrl.spice` + glue CDL: "EQUIV: MATCH" (284 devices, 194 after reduction). `slot_16`: 743 rules 0; full deck only fill / density (DCF.1a 36 dummy-COMP fill tiles, was 18: the smaller shifters split the empty area into more tiles; DCF.1b, PL.8, M1..M5.4, MT.3 1 each); box check PASS; LVS comparison MATCH with the same four merged pin pairs; `s16_analog` "Netlists match"; `lvs_equiv_all.sh`: slot (501 / 479 devices, 288 after reduction) and ctrl MATCH, N1..N5 MISMATCH; pad pins PASS 13 / 13 [V]. g2-slot's moved symbol pins do not matter here: every reference is generated from netlists [V] |
| 15 | `slot_16` with the control row: all slot-level nets (pads, `dig_in[0..6]`, `enable`, RB0..RB3 slot sides, the core / bandgap enables, replica outputs to the row), supply straps | `slot16_top.py`, `drc.sh` (+ `DECKS=all`), `check_box.py`, `lvs.sh`, `lvs_compare.py` | `macros/slot_16/verification/drc/`, `drc_all/`, `check_box.txt`, `lvs_slot_16/` (`compare.txt`) | PASS: 743 rules 0; full deck only die coverage (DCF.1a 18, DCF.1b, PL.8, M1..M5.4, MT.3 1 each); box check PASS (Metal5 XOR 0, Via4 0, Metal4 in the box = the shield); LVS comparison "circuit slot_16: Match"; the only merged pins are the four joins of section 0 item 8; the deck's overall verdict fails on its port check for exactly those. `s16_analog` "Netlists match" [V] |

Stretto (task method 2): the primitives are placed with their own rings (no ring merged); the only sharing is the
ground through the shield stacks. Not done: merging rings / dummies between neighbours; under the art it buys nothing
the box needs (38 % is free), so it was left for after the supply and control wiring.
| 16 | The LVS references are the design: `slot_16.cdl` and `s16_ctrl.cdl` (written by `slot16_top.py` / `s16_ctrl.py`) against migration's `macros/slot_16/netlist/source/slot_16.spice` with g2-slot's block netlists (`oa_core_pd`, `bg_core_pd`, `bias_dist_pd`, `pad_ref_rb`, `s16_ctrl`) and the glue cells' CDL, both flattened to devices with the same listed reductions (0 V joins as shorts, substrate join vss_3v3 = vss_5v0, dummies D = S, off devices G = B = one diffusion, series resistor segments, parallel fingers), netgen; plus the pins joined to one net: source's 0 V joins = the reference's `JOINED` table = the layout's merged pins | `lvs_equiv_all.sh` (`lvs_equiv_slot.py`) | `macros/slot_16/verification/lvs_equiv/RESULTS.txt`, `slot/report.txt`, `ctrl/report.txt`, `negative/` | PASS: slot and ctrl "EQUIV: MATCH" (netgen "Circuits match uniquely", 360 / 266 devices after reduction, joined pins SAME); five negative tests MISMATCH as they must (the old JOINED table; the earlier layout b6599cd with its reference; one XDO dropped; XPDV W 1 -> 2 um (property); one control device dropped). Evidence chain: layout = `slot_16.cdl` (row 15, KLayout LVS) and `slot_16.cdl` = g2-slot's netlist (this row). `s16_core` / `s16_bg` are cut differently from g2-slot's blocks (one OA / BG / replica split per the art box): their union is inside the slot case; the one reduction that is not a plain dummy is the drawn off device DOAP0 (BACKANNOTATION 1) [V] |
| 17 | Pad pins of `slot_16` against the harness wrapper (h-harness `c35f07d`, `handoff/gf180_cm_slot16/final/gds/slot_16.gds`): label name / layer / position equal, each slot pin rectangle inside the wrapper's (input pad rule y = 332.355 - x since 2026-12-02 10:50) | `check_pad_pins.py` | `macros/slot_16/verification/pad_pins/check_pad_pins.txt` | PASS: 13 of 13 pins (7 `s16_an_0`, 6 `s16_an_1`); rebuilt slot: DRC 0, box PASS, LVS comparison Match, `lvs_equiv_all` unchanged [V] |
| 19 | Primitive re-layout to the owner's remarks: `l2s_su_oa`, `nsw_rb_slot`, `l2s_tgp`, `l2s_tsn`, `bg_nsmall_slot` drawn again (-42 .. -70 % area); `oa_nsmall_slot` / `pmos_slot_switches` broken up into five generic simple transistors (+ group previews); `capb_cb` aspect variants (proposal, sheet unchanged). Blocks not rebuilt yet | `relayout_prims.py`, `passives.moscap`, `passives.checks` | `macros/l2_slot_primitives/`, [PRIMITIVE_RELAYOUT.md](PRIMITIVE_RELAYOUT.md) | KLayout DRC 0, KLayout LVS match, negative test fails, Magic DRC 0, netgen match, per cell |

## 3. Layout facts

- `s16_core` (`macros/s16_core/layout/klayout/s16_core.gds`): frame = the art box, 455.25 x 37.35 um; 16 instances;
  wiring Metal3 992 um2 in 132 shapes, Metal2 only as via pads, no Metal1 routing; ports Metal3 stubs on the bottom
  edge (positions in `s16_core_route.json`).
- `s16_bg` (`macros/s16_bg/layout/klayout/s16_bg.gds`): 238 x 52 um, 9 instances, ports on its top edge.
- `slot_16` (`macros/slot_16/layout/klayout/slot_16.gds`): the art file + `s16_analog` (`s16_core` at (232.0, 187.7),
  `s16_bg` at (449.0, 127.3), channel 8.4 um high between them, Metal1..Metal3).
- Outside the box in `slot_16` (top cell): Metal4 spine x 687.25..698 joined to both shield strips, Metal4 bar along
  the channel to `s16_bg`'s `vss`; Metal5 `vss_5v0` strap y 372..380 down at x 689..697 (12 Via4 on the spine), `vdd_5v0`
  strap y 255..262 down at x 700.5..707.8 to a Via4 / Via3 landing in the channel; `iout1` / `iout2` on Metal1..3
  around `aloisius_art` (slot-level grid); RB0..RB3 (`l2s_rbus`) at (1199.6, 207.4) rotated, joined to the
  `analog_bus` pins on Metal3, its substrate ring tied to `vss_5v0` in metal (two Via1..Via3 stacks on the ring's
  west bar at y 206.6, Metal4 x 1229.5..1230.5 up to the `vss_5v0` strap, one Via4 at y 378; it crosses the `vdd_5v0`
  strap on Metal4 without a via); `capb_vref` at (269.93, 136.23), `capb_vcm` at (315.13, 148.23), rings strapped to
  the shield's bottom edge with Metal4.
- `s16_ctrl` (`macros/s16_ctrl/layout/klayout/s16_ctrl.gds`, 1180 x 88 um at slot (8.7, 11.3), below
  `aloisius_art` and `s16_bg`; no Metal4 / Metal5): 10 `xgate` at 18 um pitch and the two `hv_inv_1` at the west end,
  8 shifters at x 218..700 in two rows (since row 18: `level_shift_5v` at x 225 + 125 k, its input inverter 7 um
  west, its output `hv_inv_1` 12.75 um east, then the keeper strip x + 18..76, y + 1..9; before: `ls_up_fs`), the 22 gates at x 1060..1180 in two rows (2.1 um apart, each with its own
  supply access). Routed by the block builder in glue mode (Metal1..Metal3, Metal2 preferred horizontal, Metal3
  vertical). Slot level (`slot_route.py`, one grid over the slot's west strip, the area around the caps and
  `s16_bg`, the channel and the east region): 30 nets incl. `iout1` / `iout2` (rerouted), 10 min per attempt,
  routed in the 7th attempt; staggered stub columns for neighbouring wrapper pins (0.577 um pitch at the east edge,
  0.66 um at the west).
- The final export to `layout/gds/` is not done (reserved for the tapeout files; owner's rule 2026-12-02).

## 4. Open problems

1. Control row: not extracted and not simulated at layout level (DC / logic only at g2-slot's schematic level).
   A keeper per shifter (owner's open decision) goes into its kept strip: add the cell to the netlist on `migration`,
   place it in `s16_ctrl.py` at the strip, rerun `s16_ctrl.py` and `slot16_top.py`.
2. The output pad's pin positions are the dummy ones; when they are final, change `PAD_PINS` and rerun
   `slot16_top.py`.
3. Replica-bias supply above the 35 uA proposal at fast / hot corners (row 13, up to 42.1 uA OA / 45.7 uA bandgap);
   a design question for g2-slot / the owner, not a layout effect.
4. The deck's port check on the joined pad pins (section 0 item 8): needs the owner's / harness maintainer's word
   whether two pads sharing a net is acceptable at the harness level, or one driver per pad.

## 5. Files

| What | Where |
| --- | --- |
| block layouts | `macros/s16_core/layout/klayout/`, `macros/s16_bg/layout/klayout/`, `macros/s16_ctrl/layout/klayout/`, `macros/slot_16/layout/klayout/` |
| LVS references | `macros/s16_core/netlist/source/s16_core.cdl` / `.spice`, `macros/s16_bg/netlist/source/`, `macros/slot_16/netlist/lvs/s16_analog.*`, `slot_16.*`, `macros/s16_ctrl/netlist/lvs/` |
| scripts | `scripts/l2_slot/` (`prims.py`, `extra_prims.py`, `router.py`, `s16_core.py`, `s16_core_ref.py`, `s16_bg.py`, `slot16_top.py`, `drc.sh`, `lvs.sh`, `lvs_diff.py`, `check_box.py`, `tb_s16_core.py`, `idd_split.py`, `tb_corners.py`, `tb_mc.py`, `s16_ctrl.py`, `slot_route.py`, `lvs_compare.py`) |
| documents | `docs/migration/l2-slot/FLOORPLAN.md`, `BACKANNOTATION.md`, this file |
| run log, tool logs | branch `sudel_buecher`, `sudelbuecher/logs/migration/l2-slot/` |

## 6. Rerun everything

```
cd <repository root>; source .designinit; export USER=root; pip install --break-system-packages docopt-ng
git clone https://github.com/tatzelbrumm/gf180_cm_slot16 /tmp/s16 && git -C /tmp/s16 checkout 0033b25
# prims.py and the decks read pinned commits of other branches with `git show`: fetch them into the clone first
git fetch origin claude/l1-pmos-arrays claude/l1-nmos-arrays claude/l1-passives claude/l1-logic-macros claude/g2-slot
python3 scripts/l2_slot/prims.py fetch                 # primitives at their pinned commits -> scripts/l2_slot/.cache,
                                                       # and the L1 generator sources at the same commits (.cache/src_pmos,
                                                       # src_nmos, src_pass; extra_prims.py needs them)
python3 scripts/l2_slot/extra_prims.py                 # extra cells + their DRC / LVS
python3 scripts/l2_slot/s16_core_ref.py                # LVS reference of s16_core
python3 scripts/l2_slot/s16_core.py                    # s16_core layout ("failed": [])
python3 scripts/l2_slot/s16_bg.py                      # s16_bg layout + reference
SLOT16_GDS=/tmp/s16/final/gds/slot_16.gds python3 scripts/l2_slot/slot16_top.py   # slot_16, s16_analog + reference
for b in s16_core s16_bg; do
  bash scripts/l2_slot/drc.sh macros/$b/layout/klayout/$b.gds $b macros/$b/verification/drc
  bash scripts/l2_slot/lvs.sh macros/$b/layout/klayout/$b.gds $b macros/$b/netlist/source/$b.cdl macros/$b/verification/lvs
  sak-drc.sh -m -f "*" -w $PWD/macros/$b/verification/magic $PWD/macros/$b/layout/klayout/$b.gds
  sak-lvs.sh -w $PWD/macros/$b/verification/magic -s $PWD/macros/$b/netlist/source/$b.spice -l $PWD/macros/$b/layout/klayout/$b.gds -c $b
done
bash scripts/l2_slot/drc.sh macros/slot_16/layout/klayout/slot_16.gds slot_16 macros/slot_16/verification/drc
DECKS=all bash scripts/l2_slot/drc.sh macros/slot_16/layout/klayout/slot_16.gds slot_16 macros/slot_16/verification/drc_all
python3 scripts/l2_slot/check_box.py macros/slot_16/layout/klayout/slot_16.gds /tmp/s16/final/gds/slot_16.gds
bash scripts/l2_slot/lvs.sh macros/slot_16/layout/klayout/s16_analog.gds s16_analog macros/slot_16/netlist/lvs/s16_analog.cdl macros/slot_16/verification/lvs_s16_analog
P=$PWD/macros/s16_core/verification/pex; kpex extract --pdk gf180mcuD --cell s16_core \
  --gds $PWD/macros/s16_core/layout/klayout/s16_core.gds --schematic $PWD/macros/s16_core/netlist/source/s16_core.cdl \
  --2.5D --mode CC --out_dir $P/kpex --out_spice $P/s16_core_kpex25d_CC.spice
python3 scripts/l2_slot/tb_s16_core.py macros/s16_core/netlist/source/s16_core.spice reference
python3 scripts/l2_slot/tb_s16_core.py macros/s16_core/verification/pex/s16_core_kpex25d_CC.spice extracted
python3 scripts/l2_slot/idd_split.py                   # supply current by block
P=$PWD/macros/s16_bg/verification/pex; kpex extract --pdk gf180mcuD --cell s16_bg \
  --gds $PWD/macros/s16_bg/layout/klayout/s16_bg.gds --schematic $PWD/macros/s16_bg/netlist/source/s16_bg.cdl \
  --2.5D --mode CC --out_dir $P/kpex --out_spice $P/s16_bg_kpex25d_CC.spice
python3 scripts/l2_slot/tb_corners.py macros/s16_core/verification/pex/s16_core_kpex25d_CC.spice \
  macros/s16_bg/verification/pex/s16_bg_kpex25d_CC.spice macros/slot_16/verification/sim/corners_extracted.json extracted
python3 scripts/l2_slot/tb_corners.py macros/s16_core/netlist/source/s16_core.spice \
  macros/s16_bg/netlist/source/s16_bg.spice macros/slot_16/verification/sim/corners_reference.json reference
python3 scripts/l2_slot/tb_mc.py macros/s16_core/verification/pex/s16_core_kpex25d_CC.spice \
  macros/s16_bg/verification/pex/s16_bg_kpex25d_CC.spice macros/slot_16/verification/sim/mc_extracted.json extracted 200
python3 scripts/l2_slot/tb_mc.py macros/s16_core/netlist/source/s16_core.spice \
  macros/s16_bg/netlist/source/s16_bg.spice macros/slot_16/verification/sim/mc_reference.json reference 200
python3 scripts/l2_slot/idd_split.py corners macros/slot_16/verification/sim/idd_split_corners.json \
  macros/slot_16/verification/sim/corners_extracted.json
# Retired 3 Dec (coordinator): the flat control row scripts/l2_slot/s16_ctrl.py and its build
# macros/s16_ctrl/layout/klayout/s16_ctrl.gds / s16_ctrl_route.json were removed (git history keeps them); the next three
# lines and slot16_top.py no longer run. The phase 3 s16_ctrl and slot_16: BLOCKS.md, SLOT_16.md.
python3 scripts/l2_slot/s16_ctrl.py                    # control row (git show of migration 2475ada6; glue cells: prims.py fetch)
bash scripts/l2_slot/drc.sh macros/s16_ctrl/layout/klayout/s16_ctrl.gds s16_ctrl macros/s16_ctrl/verification/drc
bash scripts/l2_slot/lvs.sh macros/s16_ctrl/layout/klayout/s16_ctrl.gds s16_ctrl macros/s16_ctrl/netlist/lvs/s16_ctrl.cdl macros/s16_ctrl/verification/lvs
python3 scripts/l2_slot/lvs_equiv_slot.py ctrl         # the reference against migration's s16_ctrl.spice + glue CDL
# then slot16_top.py again (it places s16_ctrl and routes the slot-level nets; the last good routing order saves the
# retries: SLOT_FIRST=outp,outn,en_3v3,en_3v3_b,vinn,vinp,vcm_pad python3 scripts/l2_slot/slot16_top.py), and for slot_16:
bash scripts/l2_slot/lvs.sh macros/slot_16/layout/klayout/slot_16.gds slot_16 macros/slot_16/netlist/lvs/slot_16.cdl macros/slot_16/verification/lvs_slot_16
python3 scripts/l2_slot/lvs_compare.py macros/slot_16/verification/lvs_slot_16/slot_16.lvsdb
bash scripts/l2_slot/lvs_equiv_all.sh                  # references = migration's netlists; 5 negative tests
git show c35f07d:handoff/gf180_cm_slot16/final/gds/slot_16.gds > /tmp/hh_slot_16.gds   # (git fetch origin claude/h-harness)
python3 scripts/l2_slot/check_pad_pins.py macros/slot_16/layout/klayout/slot_16.gds /tmp/hh_slot_16.gds
```

## 7. Task V: verification gaps of slot 16 as delivered (4 Dec)

Brief: `docs/launch/V_gaps_TASK.md` on `migration` @ bbf79174. Layout = the delivered `slot_16.gds`
(`tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3`, md5 `05e0f3ab…`, the same bytes as `handoff/gf180_cm_slot16/final/gds/`).

| row | gap | view | result | where |
| --- | --- | --- | --- | --- |
| 5 | extracted netlist of the delivered slot_16, for rows 6-8 | rcx, pex | done: rcx full RC (1227 devices, 4809 R, 4491 C), pex C with coupling (1227 devices, 2395 C); wrapper with the sheet's pins; ngspice operating point converges in both (I(vdd_5v0) 29.05 / 29.06 uA disabled) | `macros/slot_16/netlist/rcx/` (README), `netlist/pex/`; `scripts/l2_slot/rcx_slot16.py` |
| 4 | LU.7: 2.9 % in n-wells 50 and 58 against "LU ok" | layout | DM 14.3.1 LU.7* is a guideline ("This is a guideline only"), not a rule, so not a rule violation. Per well, n-wells 50 / 58 (inside d2s_slot) show 2.94 % (5 contacts short of 3 %); d2s_slot 5.2 %, slot 7.1 %. It falls short of the project's own practice (second contact rows where LU.7 < 3 %, owner 3 Dec). Earlier "LU ok" summaries were wrong for LU.7. Fix only as a proposal | `macros/slot_16/verification/lu7/` (README, per-well table) |
