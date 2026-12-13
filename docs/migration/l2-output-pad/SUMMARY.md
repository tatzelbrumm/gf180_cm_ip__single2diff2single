# l2-output-pad: summary (output pad `gf180mcu_IOPadDiff2Single`: wide pad, then the split of option (c))

Session `l2-output-pad`, branch `claude/l2-output-pad`, 2026-12-02. Task: `docs/launch/L2_integration_TASK.md` (branch
`migration`), common rules `docs/launch/COMMON_RULES.md`. Layout:
`macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz` (one top cell
`gf180mcu_IOPadDiff2Single`, pad-local um, abutment box x -40 ... 115, y 0 ... 350), built by
`scripts/l2_output_pad/build_wide.py`; integration primitives in `layout/klayout/prims/`; `layout/gds/` is empty.
**Status (2026-12-03): rebuilt with the accepted single-ring NMOS primitives and the level-shifter polarity of
g2-output-pad ae7d3e20; routed; KLayout DRC clean except the die coverage rules; Magic/netgen LVS match; structural
reference vs `migration`'s schematic match; latch-up of the amplifier part within LU.3 / LU.4; renders in
`macros/gf180mcu_IOPadDiff2Single/render/`.** Extraction and the decks on the extracted netlist rerun on the rebuild
(dd26b72b, 2026-12-03): fail-safe, typical, stress and I_Q give the 2026-12-02 values (section "three first criteria"
and the PEX rows below hold for both builds; differences listed in the rebuild section).

**Split layout, option (c) (2026-12-03, about 15:10 UTC): `FLOORPLAN_SPLIT.md`.** The owner chose option (c)
(G+AB + XPS, about 14:10). Both parts are laid out, routed and checked; the 155 um layout described below is replaced
in `layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz` and stays in the history (`cfefa3e2`, `migration` 5b46acea).
- Pad part `gf180mcu_IOPadDiff2Single` on the standard 75 um `gf180_cm_io__asig_out`
  (`build_split_pad.py`); `d2s_slot`, 155 x 135 um (`build_d2s_slot.py`, `layout/klayout/d2s_slot.gds.gz`): 155 x 135
  closes, fill 64.4 % by outlines.
- Checks (`check_split.sh`, `verification/split/check_split.txt`): KLayout DRC only the die-coverage / fill rules,
  antenna 0; Magic DRC only the pre-existing CO.4 (PDK diode PCell) / CO.1 (`pmos_d2s_loads`); LVS against the
  structural references and against g2-output-pad's netlists for the pad part, `d2s_slot` and `d2s_sys`: match; LU
  ok; l2-slot's `p3d2s.py` (28626503): PASS.
- XPS is its own cell `d2s_pps`, with room for up to 64 um without moving other cells (checked at 8-64 um); it is
  40u nf 5 per the sheet (`migration` a315b53d), and all checks above are rerun on that build.
- Pins `en_hvd vfb vabp a vcn2 b vabn` at pad x 26..56 (Metal2, core edge).

**Split proposal (2026-12-03, owner: "for now, split the output pad"):** `PARTITION_75UM.md`, revision 2.
- Proposed per the coordinator's rulings: cut G7. The pad part is the output stage, the Miller capacitors with their
  2 kOhm stages, and SA / SB, on the standard 75 um `gf180_cm_io__asig_out`. No added devices.
- 7 crossing nets: `en_hvd en_bd vfb dabp a dabn b`.
- `d2s_slot` (about 15260 um2 of cells) in a 155 x 135 um box at slot (4.2, 2).
- Fail-safe with the slot's 5 V off holds only under the rule "slot 5 V on whenever the ring is up". Simulated without
  it, the disabled pad passes up to 5.4 mA. Option (c), G+AB with 5 added devices, holds without the rule.
- Simulated by `scripts/l2_output_pad/sim_split_cut.py` → `results/split_cut_tt.txt`.
- No layout yet: it waits for the coordinator's go.

## Rebuild 2026-12-03: single-ring NMOS primitives, level-shifter polarity

Primitives pinned: **l1-nmos-arrays `20604d0c`** (accepted, merged on `migration` 6b5bf901; files in
`macros/nmos_primitives/` and the generator `scripts/primitives/nmos/` exactly as on `migration`), PMOS / passive
cells unchanged; `scripts/l2_slot/lu_check.py` as on `migration` (l2-slot `1e76e21b`; first run with `bf1f9e2e`). Schematic: `migration` 6b5bf901 and
later (g2-output-pad ae7d3e20: level shifter inputs swapped, output `en_b`, `en_hv` by XIEP / XIEN 8 / 4 um nf 4;
09d36700: `unit_r2` renamed `d2s_unit_r2`).

What changed in the layout (`BACKANNOTATION.md` items 1, 8, 12, 15, 16):
- `nab_d2s_pad` is now one row, 32.54 x 12.44 um, its Metal2 buses at 0.66 um pitch, finer than the router's grid, and
  it fills the room between the pad's Metal2 strap and the PAD strap. Hand escapes at its east end
  (`build_wide.prewire_nab`): Via1 in the bus ends, Metal1 under the PAD strap into a channel at x 38.8 ... 46,
  opened by moving `Xtubs`, `Xpsw`, `Xnsb` right by whole router grid steps. In that channel:
  - `a` drops onto the a bus;
  - `b` and `dabn` run back under the cell to the gate stubs ng0 / ng1 and the replica leg ng2 / ng3;
  - `vabn` goes straight to a Metal3 crossing at y 229.5;
  - `vcn2`, `l2`, `l1` and `b` end in pads on the router grid.
- Other single-ring cells re-placed as they are (`nsink_d2s_pad` 58.46 x 24.91, `nmirror_tree_pad` 59.24 x 27.16).
  The derived cells were regenerated; all are XOR 0 except `d2s_nmisc2`, which is now `d2s_nmisc3`.
- Level shifter in the new polarity:
  - `d2s_lsn` with its inputs swapped;
  - `d2s_lsp2` = `d2s_lsp` plus XIEP as a third row;
  - XIEN as 4 x 1 um in `d2s_nmisc3`;
  - `d2s_psw3` without IEP.
- Crossings: `en_b` at y 309.5, into `d2s_edp` from above; `en_hv` no longer crosses.
- Strip EH reordered: `d2s_nmisc3` above the mirror tree, under the shifter.
- Router inputs:
  - a Metal3 crossing's taps are one terminal (before, the router also joined them on Metal1 / Metal2 through the
    crossing windows);
  - supply drops land on wire-width pads;
  - redundant same-net cuts closer than the via spacing are removed;
  - same-net gaps below the spacing rule are filled on the 5 nm grid.

| Check (rebuild 2026-12-03) | Command | Output file | Result |
|---|---|---|---|
| Size | the GDS | `layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz` | unchanged: top cell `gf180mcu_IOPadDiff2Single`, bbox (-40.16, 0; 115.16, 350), abutment box (-40, 0; 115, 350), 155 x 350 um |
| Routing | `bash scripts/l2_output_pad/check_all.sh` (build) | `build.log` | all 49 nets, 333 terminals (pass 0 after rip-up); 1 same-net gap filled |
| DRC, PDK deck (all but antenna, deep) | `check_all.sh` | `drc/gf180mcu_IOPadDiff2Single.klayout.lyrdb` | **pass**: only DCF.1a (5), PL.8, M1.4, M2.4 (die coverage / fill) |
| DRC, antenna deck | `klayout -b -r .../gf180mcu.drc ... -rd decks=antenna` | `drc/gf180mcu_IOPadDiff2Single.antenna.lyrdb`, `.antenna.log` | **pass**: 0 violations |
| Connectivity (KLayout, whole stack) | `conn_check.py` (in `check_all.sh`) | `check_all.log` (on `sudel_buecher`, `logs/migration/l2-output-pad/`) | **pass**: 49 nets, 333 terminals, no open, no short |
| LVS, Magic + netgen, layout vs structural reference | `lvs_magic.sh` (in `check_all.sh`) | `lvs/gf180mcu_IOPadDiff2Single.magic.lvs/gf180mcu_IOPadDiff2Single.lvs.out` | **pass**: "Circuits match uniquely" |
| Structural reference vs `migration`'s schematic | `python3 scripts/l2_output_pad/lvs_equiv.py` | `lvs/equiv/equiv.lvs.out` | **pass**: "Circuits match uniquely", 97 devices, 55 nets, no property errors, no overlay (the source carries the level shifter itself) |
| Latch-up (GF180MCU 14.3.1; `scripts/l2_slot/lu_check.py` as on `migration`, l2-slot 1e76e21b: diffusion under Latchup_MK 137/5 falls under IO.1-IO.4 and is left out) | `python3 scripts/l2_output_pad/lu_block.py <gds> gf180mcu_IOPadDiff2Single` | `lu_block.txt` | **pass**: whole block LU.3 12.78 um, LU.4 9.53 um (<= 15), LU.7 40.6 % / 23.3 %; amplifier part 12.78 / 9.53 um, 9.1 % / 5.9 % (>= 3 %); 4851 um2 of COMP under Latchup_MK (the pad's output driver and ESD diodes: I/O rules IO.1-IO.4, not checked here). With l2-slot's earlier bf1f9e2e (Latchup_MK counted) the block maxima were 20.55 / 28.09 um, all in the pad's driver |
| Contacts of the kept ESD blocks | `python3 scripts/l2_output_pad/esd_contacts.py` | `results/esd_contacts.txt` | **pass**: 16500, XOR 0 |
| PDK cells unchanged | `pdk_cells_check.py <gds>` | `pdk_cells_check.txt` | **PDK_CELLS SAME** |
| Edge / abutment (fork `wide-custom-pads-cm` ba94c12) | `python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 4,4 <gds> gf180mcu_IOPadDiff2Single` | `pad_edge_check.txt` | **EDGE_SUMMARY ok**, 2 warnings (as before) |
| Renders for the owner | `python3 scripts/l2_output_pad/render_zone.py <gds> <png> x0 y0 x1 y1 <width> 22/0,21/0,30/0,34/0,35/0,36/0,31/0,32/0` | `macros/gf180mcu_IOPadDiff2Single/render/*.png` | whole block; amplifier y 140 ... 350; D0 with the nab escapes; strip EH |
| Extraction (Magic, C only) | `bash scripts/l2_output_pad/pex_magic.sh` | `pex/gf180mcu_IOPadDiff2Single.pex.spice` | done; 277 MOS devices; DVSS and VSS separate pins (the 2026-12-02 extraction predated the separation); 0 floating nodes since the pad cell was regenerated from the cleaned `_w4_4` (dd26b72b had 8: the pad cell's 36/10 pin boxes, removed in g1-pad-devices 36276de7) |
| Pad cell regenerated (2026-12-03, migration 60643a0c) | `python3 scripts/l2_output_pad/make_pad_wr.py 4 4`, then `check_all.sh` | `layout/klayout/gf180_cm_io__asig_out_wr4_4.gds.gz` | XOR against the previous pad: 36/10 only, the 8 orphan boxes, texts identical; rebuilt block XOR against dd26b72b over 35 layers: 36/10 only (8), texts identical (routing reproduced); DRC coverage only, antenna 0, conn clean, Magic/netgen LVS match, lvs_equiv match (97 / 55), lu_block 12.78 / 9.53 um, ESD contacts pass, PDK cells same, edge ok; fail-safe unchanged without ties |
| Wiring C per net | `python3 scripts/l2_output_pad/pex_netcap.py` | `results/pex_netcap.txt` | vabn 204 -> 71 fF (crossing straight from its stub); a 302 -> 373 fF (nab escape, against about 1-2 pF of gate); b 314 -> 330 fF; bias lines equal or lower |
| Fail-safe on the extracted pad | `python3 scripts/l2_output_pad/sim_failsafe.py` | `results/sim_failsafe_tt.txt` | **pass**: A, B inactive (B: en_3v3 0.478 V, was 0.377; I(DVDD) 0.00 uA, was 0.01), C active, pad - vref 0.2999 V, I(DVDD) 534.63 uA (= 2 Dec; schematic 534.04). A first run without the floating-node tie (bd14eb6c) gave 462.8 uA from a singular operating point (gmin and source stepping failed; KCL at DVDD off by 71.8 uA); `sim_extracted.wrap_pex` now ties FLOATING nodes to ground through 1 TOhm (d709fde2) |
| Typical deck on the extracted pad | `python3 scripts/l2_output_pad/sim_extracted.py` | `results/sim_extracted_tt.txt` | gain 0.5000; offset <= 0.04 mV; INL 0.29 / 0.18 / 0.13 / 0.11 mV; I(DVDD) 294 / 302 / 333 / 339 uA; peaking 0.00 dB: all as 2 Dec; BW 1.78 MHz at every supply (2 Dec: 1.78, and 1.88 at 5.5 V) |
| Three first criteria on the extracted pad | `python3 scripts/l2_output_pad/sim_stress.py` | `results/sim_stress_tt.txt` | identical to 2 Dec in every value (only the extracted device names of the worst cases differ) |
| Output-stage I_Q | `python3 scripts/l2_output_pad/iq_trace.py` | `results/iq_trace_tt.txt` | identical to 2 Dec: layout's devices 198.9 / 205.9 / 237.0 uA, schematic 198.4 / 205.4 / 236.5 uA |

## Assumptions (read first)

1. **Wide pad, ring widened:** `gf180_cm_io__asig_out_wr4_4` (155 x 350 um, absorb 4,4), made from g1-pad-devices'
   `gf180_cm_io__asig_out_w4_4` by `scripts/l2_output_pad/make_pad_wr.py` (l2-input-pad's `make_pad_lohi.build()`): the
   VSS tap ring of the pad's rail cell moved out to the cell edges (x -40 / 115), widths kept, Metal3-5 bands
   untouched; the copied rail cells are named `*_wro4_4` ("o": output pad) so that they cannot clash with the input
   pad's `*_wr4_4` when the harness merges the GDS.
2. **Stripes per side: 4 and 4.** No stretto / compaction towards 75 um was possible: strip EL holds the unit array
   (35.72 um wide incl. its resistor channel, 0.335 um from the ring) and EH holds the loads (34.28 um) and the bias
   tree (29.18 um, turned); a 3-stripe side (30 um) takes neither. The primitives keep their own rings; no merge made,
   no area saved.
3. **Schematic:** `migration` as merged on 2026-12-02 (g2-output-pad f3cb84d / 2533d14): `en_delay` (XED), XTDI, switch
   gates SA / SABP on `en_hvd`, SB / SABN on `en_bd`. The level shifter is the glue `level_shift_5v` circuit re-laid in
   6 V devices with two glue `std_inv_2` on the pad's `VDD` (coordinator's conditions, 2026-12-01 22:35), netlist in
   `BACKANNOTATION.md` item 1 (taken into the source netlist by g2-output-pad).
4. **LVS in two steps.** (a) Layout against a *structural reference* (`scripts/l2_output_pad/lvs_ref.py`: the placed
   cells' own reference netlists wired as placed, plus the pad's device netlist), Magic + netgen. (b) That reference
   against the design schematic plus the back-annotation, netgen (`scripts/l2_output_pad/lvs_equiv.py`; the
   primitives' dummies are appended to the schematic side, `bias_tree_pd`'s internal node `ni` is made a port in the LVS
   copy because a dummy of the mirror tree has its gate on it).
5. **DVSS and VSS are separate nodes, also in Magic's extraction** (coordinator, 2026-12-02 10:55, for the harness's
   pad-frame LVS): every placed cell with p+ substrate taps (its ring on DVSS: all NMOS cells, the resistor, capacitor
   and diode cells, the two `std_inv_2`) stands in an ISOSUB (23/5) region over its outline (all of them in the sub-cell
   `gf180mcu_IOPadDiff2Single_isosub`), as the pad's own DVSS devices and l2-input-pad's cells do (its BACKANNOTATION item 9); outside them the substrate belongs to the pad's VSS
   tap ring. The Magic LVS compares against the structural reference with DVSS and VSS as separate pins (the earlier
   reference with DVSS named VSS is gone).
6. **Typical** = MOS, resistor, capacitor and diode models typical, 27 C; the g2 bench of
   `macros/gf180mcu_IOPadDiff2Single/scripts/d2s_sim.py`: VDD 3.3 V, vref 1.0 V, vinp / vinn = vref +- vd / 2,
   iref 5 uA from the slot's 3.3 V, load 1 kOhm // 100 pF to vref. DVDD 3.0, 3.3, 5.0, 5.5 V.
7. `en_3v3_b` is not used by the circuit (pin kept for the pin list, short stub).

## The three first criteria (extracted netlist, typical)

| Criterion | Result | Command / output |
|---|---|---|
| **1. Headroom at 3.0 V** | Extracted = source: gain 0.5000, linear output range (error <= 10 mV against the fit over vd +-1 V) **pad 0.039 ... 1.969 V** at vref 1.0 V (vd -1.94 ... +1.92 V). INL over +-1 V 0.29 mV, offset 0.03 mV, BW 1.78 MHz, peaking 0.00 dB at 100 pF. (g2-output-pad reports pad 0.31 ... 1.69 V over all corners with its own sweep.) | `sim_stress.py` -> `results/sim_stress_tt.txt` (1); `sim_extracted.py` -> `results/sim_extracted_tt.txt` |
| **2. Device voltages at 5.5 V** | No device sees more than **5.50 V** between any two of its terminals (Vgs, Vgd, Vds), 6 V devices; the two 3.3 V inverters (on VDD) at most 3.30 V. Enabled at vd = -1, 0, +1 V and disabled, from the extracted netlist's node voltages (271 MOS devices) | `sim_stress.py` -> `results/sim_stress_tt.txt` (2) |
| **3. Pad pin outside the rails / ring unpowered** | Forced through 1 kOhm (the bench's load). **Enabled** (DVDD 5.5 V): the amplifier holds the pad at 1.000 V against a source of -1 ... +6.5 V (1.5 ... 5.5 mA), no device above 5.50 V. **Disabled:** the pad's ESD clamps hold it at -0.567 V (source -1 V, 0.43 mA) and +6.153 V (source +6.5 V, 0.35 mA); then the pad's own output devices see **6.07 / 6.15 V**, 1 ... 2.5 % above the 6.0 V rating (recorded by the coordinator for the owner); at -0.5 / +6.0 V source: 5.96 / 6.00 V. **Ring unpowered** (DVDD = VDD = 0, slot still up): the pad clamps at 0.65 ... 0.76 V for a source of 1 ... 5.5 V (0.35 ... 4.7 mA into the ring through the ESD diodes); no device above 3.30 V | `sim_stress.py` -> `results/sim_stress_tt.txt` (3) |

## Acceptance checks

Output files below are relative to `macros/gf180mcu_IOPadDiff2Single/verification/` unless they start with `results/`
(= `docs/migration/l2-output-pad/results/`).

| Check | Command | Output file | Result |
|---|---|---|---|
| Routing | `bash scripts/l2_output_pad/check_all.sh` (build) | `build.log` | all 49 nets, 357 terminals (pass 0 after rip-up) |
| DRC, PDK deck (`gf180mcu.drc`, all decks but antenna, deep) | `check_all.sh` | `drc/gf180mcu_IOPadDiff2Single.klayout.lyrdb`, `check_all.log` | **pass**: only DCF.1a (5, dummy COMP fill), PL.8 (poly density), M1.4, M2.4 (metal coverage), all die coverage / fill rules |
| DRC, antenna deck | `klayout -b -r .../gf180mcu.drc ... -rd decks=antenna` | `drc/gf180mcu_IOPadDiff2Single.antenna.lyrdb`, `.antenna.log` | **pass**: 0 violations |
| Connectivity against the router's terminals (KLayout, whole stack) | `python3 scripts/l2_output_pad/conn_check.py` (in `check_all.sh`) | `check_all.log` | **pass**: no open, no short |
| LVS, Magic + netgen, layout vs structural reference (DVSS, VSS separate pins) | `macros/gf180_cm_io/scripts/lvs_magic.sh` (in `check_all.sh`) | `lvs/gf180mcu_IOPadDiff2Single.magic.lvs/gf180mcu_IOPadDiff2Single.lvs.out` | **pass**: "Circuits match uniquely"; the extracted cell has DVDD, DVSS, VDD, VSS as separate pins, once each (2026-12-02 11:10, ISOSUB regions added; geometry XOR vs the previous GDS: only 23/5 differs) |
| Structural reference vs design schematic (+ back-annotation) | `python3 scripts/l2_output_pad/lvs_equiv.py` | `lvs/equiv/equiv.lvs.out` | **pass**: "Circuits match uniquely", 95 devices, 55 nets, no property errors |
| Contacts of the kept ESD blocks | `python3 scripts/l2_output_pad/esd_contacts.py` | `results/esd_contacts.txt` | **pass**: 16500 contacts in the window (kept blocks + 2 um), XOR 0 against the ring-widened pad; DVDD 7461, DVSS 6335, VSS 1174, PAD 889, each on the same net |
| Extraction (Magic, C only) | `bash scripts/l2_output_pad/pex_magic.sh` | `pex/gf180mcu_IOPadDiff2Single.pex.spice` | done |
| Test deck on the extracted netlist, typical | `python3 scripts/l2_output_pad/sim_extracted.py` | `results/sim_extracted_tt.txt` | gain 0.5000 at 3.0 / 3.3 / 5.0 / 5.5 V; offset <= 0.04 mV; INL 0.29 / 0.18 / 0.13 / 0.11 mV (= source); BW 1.78 / 1.78 / 1.78 / 1.88 MHz (source 2.00); peaking 0.00 dB; I(DVDD) 294 / 302 / 333 / 339 uA (source 293 / 301 / 332 / 339) |
| Output-stage I_Q (BN redrawn by l1, 2fb5dac) | `python3 scripts/l2_output_pad/iq_trace.py` | `results/iq_trace_tt.txt` | layout's devices 198.9 / 205.9 / 237.0 uA at 3.0 / 3.3 / 5.5 V, schematic 198.4 / 205.4 / 236.5 uA |
| Fail-safe of the enable path on the extracted pad (coordinator's condition for the level shifter) | `python3 scripts/l2_output_pad/sim_failsafe.py` | `results/sim_failsafe_tt.txt` | **pass**: A (slot's 3.3 V drops) and B (ring ramps up, slot off) inactive at 60 us (pad - vref 0.0000 V, I(DVDD) 0.02 / 0.01 uA; B: `en_3v3` floats at 0.38 V); C (control) active, pad - vref 0.2999 V (operating point: DC sources only; its 60 us transient does not finish within an hour on the flat netlist) |
| Pad cell: edge / abutment (fork `tatzelbrumm/gf180mcu_ocd_chipalooza`, `wide-custom-pads-cm` ba94c12) | `python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 4,4 <gds> gf180mcu_IOPadDiff2Single` | `pad_edge_check.txt` | **EDGE_SUMMARY ok**, 2 warnings (Metal2 tap straps absent at the wide edges, as in the frame's rails-only stripe; the input pad has the same) |
| Pad cell: rails one net per supply | `python3 -I macros/gf180_cm_io/scripts/rail_groups.py <gds> <cell>` (bare pad and layout) | `pad_wr4_4/rail_groups.txt` | **RAILS_JOINED** for both |
| Pad cell: bare widened pad vs the pad netlist (plain extraction, the harness's way) | `NOTOPPORTS=0 bash macros/gf180_cm_io/scripts/lvs_magic.sh <wr4_4 gds> gf180_cm_io__asig_out_wr4_4 macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice gf180_cm_io__asig_out <dir>` | `pad_wr4_4/magic_lvs_plain/` | **MATCH** |
| PDK cells unchanged (h-harness run 7: a same-name cell with other content must not ship) | `python3 scripts/l2_output_pad/pdk_cells_check.py <gds>` | `pdk_cells_check.txt` | **PDK_CELLS SAME**: `Bondpad_5LM`, `comp018green_esd_cdm` equal to `gf180mcu_ocd_io` (geometry per layer, texts, instances); the build had stripped the CDM cell's four labels (fixed 2026-12-02 10:50, `stub_terms` keeps the pad's subcell labels; geometry XOR vs the previous GDS empty on every drawn layer) |
| One top cell, one PR boundary | `build_pad.finalize_hierarchy` (in the build) | the GDS | top cell `gf180mcu_IOPadDiff2Single` only; its children are the pad cell and `gf180mcu_IOPadDiff2Single_isosub` (the 17 ISOSUB regions, at the origin: the harness's gds-final rewrites a custom pad's top cell from Magic's geometry and would drop 23/5 drawn in it; flattened XOR against `migration` 8609e34 empty on all 35 layers); the primitives are flattened into the top, as in the input pad; 0/0 in the top cell: (-40,0;115,350) only (the pad cell and its two rail cells keep their own, as in the input pad) |

Against g2-output-pad's own limits (its SUMMARY, typical): gain 0.49 ... 0.51 pass; INL <= 10 mV pass; BW >= 1 MHz
pass; ring current <= 400 uA at 3.3 V: 302 uA pass; output-stage I_Q 150 ... 300 uA at 3.3 V: 206 uA pass. Phase
margin is not measured on the extracted netlist (flat; the loop cannot be broken at `vfb` inside the cell); the
closed-loop response at 100 pF shows no peaking.

## Core-side pins (for the coordinator and h-harness)

Metal2 stubs 0.5 um wide reaching y = 350 (pad-local um, abutment box (-40,0;115,350)), labels on 36/10 at y 349.6:
`vinp` x 20.19, `vinn` 25.19, `vref` 30.19, `iref` 35.19, `en_3v3` 40.19, `en_3v3_b` 45.19 (stub y 349.6 ... 350;
not used by the circuit). Supplies DVDD, DVSS, VDD, VSS: the pad's Metal3-5 bands, labelled.

## The layout

- **Floor plan** (`FLOORPLAN.md` for the first wide form): EL (x -39.5 ... -0.5): units `d2s_units4` with `deg_r4_ab` in
  their channel, fold sinks below; D (the pad part): class-AB control `nab_d2s_pad`, tubs, switches `d2s_psw2` / `d2s_nsb`,
  Miller caps, 2 kOhm stages, diodes, fold cascodes `d2s_ncasc2`, and `en_delay` (`d2s_edc`, `d2s_edn3`, `d2s_edp`)
  right of the CDM block; EH (x 75 ... 114.5): loads, load cascodes, bias tails, `d2s_ptails2`, `d2s_nmisc2`, the mirror
  tree, the level shifter and its inverters at the top.
- **Routing:** own grid router on Metal1 / Metal2 (`scripts/l2_output_pad/router.py`, 0.29 um grid, rip-up and reroute
  keeping the best state), 49 nets; the nets on `d2s_nmisc2`'s bus ends are routed first. Hand pre-wire: the a-bus over
  the PMOS gate stubs; the escapes of `d2s_ncasc2`'s buses. Eight bias / enable nets cross on Metal3 in the gaps between
  the rail bands (`BACKANNOTATION.md` item 8, with their capacitance).
- **Supplies:** the cell rings tapped to the rails by Via1 + Via2 stacks in place or routed to a rail window, the unit
  array's ring-less DVDD straps by Via2.
- **Net names:** every routed net carries a label on the drawing layer (named nodes in LVS and PEX; not ports).

## Done since the 06:04 milestone

- `migration` merged (g2-output-pad's `en_delay`, XTDI, rewired switch gates); laid out with new cells made with the
  l1 generators (`scripts/l2_output_pad/cells.py en_delay_cells`): `d2s_edp`, `d2s_edn3`, `d2s_edc`, `d2s_psw2`,
  `d2s_nmisc2` (TDN / SABN now at the schematic's 1 um: the former property difference is gone).
- `nmirror_tree_pad` with BN as one 6 um finger (l1-nmos-arrays 2fb5dac): I_Q back to the schematic's (above).
- Pad cell finalized as l2-input-pad's: ring widened, `layout/klayout/`, one top cell, one PR boundary, edge check ok.

## Open problems

1. **Pin driven past the rails with the pad disabled at DVDD 5.5 V:** the pad library's own output devices see up to
   6.15 V when the pin is pulled 0.65 V beyond a rail through 1 kOhm (criterion 3); with the owner (coordinator).
2. **Bandwidth on the extracted netlist** 1.78 MHz against 2.00 MHz in the schematic (wiring capacitance on `a` / `b`,
   300 fF each, `results/pex_netcap.txt`); above the 1 MHz limit.
3. Die coverage / fill (DCF.1a, PL.8, M1.4, M2.4) belongs to the chip-level fill.
4. Phase margin not measured on the extracted netlist; corners not run on it (typical only, as the task asks).
5. ~~Source netlist still has `ls_ideal` and the 2 kOhm bodies on `vdd`~~: taken by g2-output-pad (on `migration`, 2026-12-02); `lvs_equiv.py` against `migration`'s source applies no overlay and matches uniquely (95 devices, 55 nets, no property errors).

## Rerun everything

```bash
cd /foss/designs/gf180_cm_ip__single2diff2single     # or the checkout
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
python3 scripts/l2_output_pad/make_pad_wr.py 4 4         # the ring-widened pad -> layout/klayout/gf180_cm_io__asig_out_wr4_4.gds.gz
python3 -I scripts/primitives/pmos_arrays.py unit_array --units 4 --l_tail 4 --r_gap 54 --no_sub_ring \
        --cell d2s_units4 --outdir macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims
python3 scripts/l2_output_pad/cells.py                   # the other generated cells -> layout/klayout/prims
bash scripts/l2_output_pad/check_all.sh                  # build + DRC + connectivity + Magic/netgen LVS
klayout -b -r $PDKPATH/libs.tech/klayout/tech/drc/gf180mcu.drc -rd variant=gf180mcuD -rd run_mode=deep -rd decks=antenna \
        -rd input=$PWD/macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz \
        -rd topcell=gf180mcu_IOPadDiff2Single \
        -rd report=$PWD/macros/gf180mcu_IOPadDiff2Single/verification/drc/gf180mcu_IOPadDiff2Single.antenna.lyrdb
python3 scripts/l2_output_pad/lvs_equiv.py               # structural reference vs schematic
bash scripts/l2_output_pad/pex_magic.sh                  # extraction
python3 scripts/l2_output_pad/pex_netcap.py              # wiring C per net (BACKANNOTATION item 8)
python3 scripts/l2_output_pad/sim_extracted.py           # test deck, source and extracted
python3 scripts/l2_output_pad/sim_stress.py              # first criteria
python3 scripts/l2_output_pad/sim_failsafe.py            # enable path fail-safe on the extracted pad
python3 scripts/l2_output_pad/esd_contacts.py            # contacts of the kept ESD blocks
python3 scripts/l2_output_pad/iq_trace.py                # output-stage I_Q, layout's devices vs schematic
python3 scripts/l2_output_pad/pdk_cells_check.py macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz
# pad cell checks
(cd <gf180mcu_ocd_chipalooza, branch wide-custom-pads-cm> && python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 4,4 \
        $OLDPWD/macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz gf180mcu_IOPadDiff2Single)
python3 -I macros/gf180_cm_io/scripts/rail_groups.py macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz gf180mcu_IOPadDiff2Single
```

## Task V: verification gaps of the output pad as delivered (4 Dec)

Brief: `docs/launch/V_gaps_TASK.md` on `migration` @ bbf79174, row 3. Layout = the delivered package
`tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3` (the same bytes as `handoff/gf180_cm_slot16/` on `migration`): pad
part `pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.gds.gz` (md5 `220df963…`), `d2s_slot` cut from
`final/gds/slot_16.gds` (md5 `05e0f3ab…`). Deck: `macros/gf180mcu_IOPadDiff2Single/verification/cace/` (README).

**Representative subset, owner 4 Dec** ("Hold off on the full deck, choose representative subsets (a few dozen, not
6000+)"): 62 cases per view, the same on schematic and rcx, each with its reason in `verification/cace/SUBSET.md`.
The full-grid deck (6600 cases per view) is defined but was not run; of it only 62 of 270 rcxq tran cases exist
(`results/rcxq_tran_partial/`, PARTIAL, all within the limits).

**The transient numbers (tran, thd, enable) rest on the views `schq` / `rcxq`**: the Miller caps CMA / CMB as
`cap_nmos_06v0_bq`, the PDK's `cap_nmos_06v0_b` written as its charge (same C(V), constants, corner factor). ngspice 47
stalls on the PDK's capacitance-expression form in transients. Evidence: `results/qcap_check/` (small-signal C
identical at -3 .. +6 V, moscap typical / ss / ff; a driven ramp within 0.083 %). Model for other decks:
`verification/cace/models/cap_nmos_06v0_bq.spice`.

| row | gap | view | cases | result | worst case (conditions) | where |
| --- | --- | --- | ---: | --- | --- | --- |
| 3 | extracted netlist of the delivered pad part + `d2s_slot` | rcx | - | done: full RC (sak-pex.sh -m 3) and C-coupled; joined as `d2s_sys`; the delivered bytes LVS-match the sheets; op point matches the schematic (pad 1.7502 / 1.7500 V). DVSS and VSS are one net in the full-RC netlist (Magic's resistance mode ignores ISOSUB; no deck measure affected) | - | `netlist/rcx/` (MANIFEST, CHECKS); `scripts/l2_output_pad/rcx_delivered.py` |
| 3 | load stability (ac_load 10 / 50 / 100 / 300 pF, ac_1nF 1 nF; 1 kOhm and open) | schematic | 30 | pass | 300 pF open: peaking 3.76 dB, PM 37.8 deg (ss / ff R / 125 C / 3.0 V); 1 nF open: PM 21.5 deg, peaking 8.54 dB (no SPEC limit) | `results/design_sub_ac/LOAD_TABLE.md` |
| 3 | load stability | rcx | 30 | **1 FAIL (known deviation, owner 4 Dec)** | ac_load Peak_dB 4.041 dB > 4 dB at 300 pF open, ss / ff R / 125 C / 3.0 V (PM 36.6 deg); limit unchanged, `LIMIT_CHANGES.md` (migration 5e742513). 1 nF open: PM 20.8 deg, 8.84 dB | `results/rcx_sub_ac/LOAD_TABLE.md` |
| 3 | ac_params (PM, PSRR, CMRR, Zout) | schematic / rcx | 4 / 4 | pass / pass | Zout_1k 9.51 / 9.71 Ohm (limit 10) at ff / ss R / 125 C / 5.5 V; PM_eq 70.4 / 70.3 deg at ss / ff R / 125 C / 3.0 V | `results/{design,rcx}_sub_ac/` |
| 3 | transient: slew, overshoot, settling (real Miller caps) | schematic / rcx | 5 / 5 | pass / pass | SR 1.739 / 1.575 V/us (ss / tt R / -40 C / 3.0 V, 10 pF); ts_rise 0.800 / 0.877 us (ss / 125 C / 3.0 V, 300 pF); overshoot 0.14 % | `results/{schq,rcxq}_sub_tr/` |
| 3 | THD (1.5 V, 10 kHz, 1 kOhm and 100 pF) | schematic / rcx | 3 / 3 | pass / pass | -56.3 / -56.2 dB (ff / ss R / 125 C / 5.0 V; limit -35 dB) | same |
| 3 | enable (real Miller caps) | schematic / rcx | 3 / 3 | pass / pass | t_on 1.35 / 1.66 us (ff / 125 C / 5.5 V); glitch_min -181 / -205 mV (ss / -40 C / 3.0 V, the case that stalled with the PDK caps) | same |
| 3 | rest of the pad deck: dc, iref, noise, drive, pd, range | schematic / rcx | 17 / 17 | pass / pass | drive_5v0 Vout_min 1.350 / 1.353 V (limit 1.364) at ff / 125 C; IqP 135.7 .. 251.3 uA; pad leakage 19.5 nA (ff / 125 C / 5.5 V) | `results/{design,rcx}_sub_static/` |

Not in the subset: `mm_params`, `fault_params`, `track_*` (schematic results on the acceptance deck). Every case,
schematic vs rcx: `verification/cace/results/SUBSET_RESULTS.md` (492 measure values, 1 outside the limits).
Rerun: `bash scripts/l2_output_pad/run_v_subset.sh` then `python3 scripts/l2_output_pad/v_subset_summary.py`.

## Task R: re-joined output pad (8 Dec)

Brief `docs/launch/L2_REJOIN_STRETTO_TASK.md`. The owner chose (8 Dec 17:20) the unchanged pad cell plus a 75 um-wide strip
cell in the slot.

- **Step 2, floorplan:** `FLOORPLAN_REJOIN.md`.
  - Script `scripts/l2_output_pad/plan_rejoin.py`: a template search with free orientations, size cases in
    `rejoin_sizes/`.
  - Final c9e07ee0: 226 um planned from this round's l1 cells.
- **Step 3, strip layout:** `STRIP.md`.
  - `d2s_slot`, **240.0 x 75 um**, at slot (0, 87.355); the router needed channels at the west end.
  - DRC: die coverage only (Magic: the known CO class).
  - LVS: match (structural, design netlist, pad + strip against d2s_sys).
  - LU ok; the negative test mismatches.
  - Builder `scripts/l2_output_pad/build_strip.py`, checks `scripts/l2_output_pad/check_strip.sh`.
- **Interface:** as l2-slot decided. East-edge pins and Metal2 + Metal3 landings; the 7 pad nets at the unchanged west
  pins.
- **Back-annotation:** fold-cascode dummies (`ncasc_d2s_pad` replaces `d2s_ncasc2`).
