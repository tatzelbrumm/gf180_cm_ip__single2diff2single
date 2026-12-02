# l2-output-pad: summary (output pad `gf180mcu_IOPadDiff2Single` on the wide pad)

Session `l2-output-pad`, branch `claude/l2-output-pad`, 2026-12-02. Task: `docs/launch/L2_integration_TASK.md` (branch
`migration`), common rules `docs/launch/COMMON_RULES.md`. Layout:
`macros/gf180mcu_IOPadDiff2Single/layout/gds/gf180mcu_IOPadDiff2Single.gds` (top cell `gf180mcu_IOPadDiff2Single`,
pad-local um, x -40 ... 115, y 0 ... 350), built by `scripts/l2_output_pad/build_wide.py`.
**Status: routed, DRC clean except the die coverage rules, LVS match (Magic + netgen), extracted and simulated at
typical. The pad cell form is not finalized** (coordinator 03:16: next round; see open problems).

## Assumptions (read first)

1. **Wide pad:** `gf180_cm_io__asig_out_w4_4` (155 x 350 um), the whole amplifier inside, the split into slot and pad
   dropped (coordinator, 2026-12-01 22:32). Floorplan in `FLOORPLAN.md`.
2. **Level shifter** `en_3v3 -> en_hv`: the circuit of glue `level_shift_5v` re-laid on Metal1 / Metal2 in 6 V devices,
   inputs from two glue `std_inv_2` on the pad's `VDD` (coordinator's conditions, 2026-12-01 22:35). Netlist in
   `BACKANNOTATION.md` item 1; it is part of the LVS and of the extracted simulations.
3. **LVS in two steps.** (a) Layout against a *structural reference* (`scripts/l2_output_pad/lvs_ref.py`: the placed
   cells' own reference netlists wired as placed, plus the pad's device netlist), Magic + netgen. (b) That reference
   against the design schematic (g2-output-pad source netlists with the back-annotation), netgen
   (`scripts/l2_output_pad/lvs_equiv.py`). The primitives' dummies are appended to the schematic side in (b).
4. **DVSS and VSS in Magic's LVS:** Magic's extraction makes them one node through the p-substrate (both carry substrate
   taps; `macros/gf180_cm_io/README.md`: "any extraction joins VSS to DVSS through the substrate"). Step (a) uses a
   reference with DVSS named VSS (`..._struct_sub.spice`); that the two are separate in metal is checked by
   `conn_check.py` (KLayout connectivity of the whole metal stack: the pad's VSS ring and the DVSS net are different
   clusters).
5. **Typical** = MOS, resistor, capacitor and diode models typical, 27 C; the g2 bench of
   `macros/gf180mcu_IOPadDiff2Single/scripts/d2s_sim.py`: VDD 3.3 V, vref 1.0 V, vinp / vinn = vref +- vd / 2,
   iref 5 uA from the slot's 3.3 V, load 1 kOhm // 100 pF to vref. DVDD 3.0, 3.3, 5.0, 5.5 V.
6. **No stretto merges in this round:** the owner's section "Finalizing the layouts" (task file, 01:58) moves the
   compaction / stretto pass, the `layout/klayout` vs `layout/gds` split and the widening of `5LM_METAL_RAIL` to the
   next round. The primitives sit side by side with their own rings.
7. `en_3v3_b` is not used by the circuit (pin kept for the pin list, short stub).

## The three first criteria (extracted netlist, typical)

| Criterion | Result | Command / output |
|---|---|---|
| **1. Headroom at 3.0 V** | Extracted = source: gain 0.5000, linear output range (error <= 10 mV against the fit over vd +-1 V) **pad 0.038 ... 1.969 V** at vref 1.0 V (vd -1.94 ... +1.92 V). INL over +-1 V 0.29 mV, offset 0.02 mV, BW 1.88 MHz, peaking 0.00 dB at 100 pF. (g2-output-pad reports pad 0.31 ... 1.69 V over all corners with its own sweep.) | `sim_stress.py` -> `results/sim_stress_tt.txt` (1); `sim_extracted.py` -> `results/sim_extracted_tt.txt` |
| **2. Device voltages at 5.5 V** | No device sees more than **5.50 V** between any two of its terminals (Vgs, Vgd, Vds), 6 V devices; the two 3.3 V inverters (on VDD) at most 3.30 V. Enabled at vd = -1, 0, +1 V and disabled, from the extracted netlist's node voltages (267 MOS devices) | `sim_stress.py` -> `results/sim_stress_tt.txt` (2) |
| **3. Pad pin outside the rails / ring unpowered** | Forced through 1 kOhm (the bench's load). **Enabled** (DVDD 5.5 V): the amplifier holds the pad at 1.000 V against a source of -1 ... +6.5 V (1.5 ... 5.5 mA), no device above 5.50 V. **Disabled:** the pad's ESD clamps hold it at -0.567 V (source -1 V, 0.43 mA) and +6.153 V (source +6.5 V, 0.35 mA); then the pad's own output devices see **6.07 / 6.15 V**, 1 ... 2.5 % above the 6.0 V rating; at -0.5 / +6.0 V source: 5.96 / 6.00 V. **Ring unpowered** (DVDD = VDD = 0, slot still up): the pad clamps at 0.65 ... 0.76 V for a source of 1 ... 5.5 V (0.35 ... 4.7 mA into the ring through the ESD diodes); no device above 3.30 V | `sim_stress.py` -> `results/sim_stress_tt.txt` (3) |

## Acceptance checks of the task

| Check | Command | Output file | Result |
|---|---|---|---|
| DRC, PDK deck (`gf180mcu.drc`, all decks but antenna, deep) | `bash scripts/l2_output_pad/check_all.sh` | `macros/gf180mcu_IOPadDiff2Single/verification/drc/gf180mcu_IOPadDiff2Single.klayout.lyrdb`, `verification/check_all.log` | **pass**: only DCF.1a (4, dummy COMP fill), PL.8 (poly density), M1.4, M2.4 (metal coverage), all die coverage / fill rules |
| DRC, antenna deck | `klayout -b -r .../gf180mcu.drc ... -rd decks=antenna` (rerun commands) | `verification/drc/gf180mcu_IOPadDiff2Single.antenna.lyrdb`, `.antenna.log` | **pass**: 0 violations |
| Connectivity against the router's terminals (KLayout, whole stack) | `python3 scripts/l2_output_pad/conn_check.py` (in `check_all.sh`) | `verification/check_all.log` | **pass**: 46 nets, 314 terminals, no open, no short |
| LVS, Magic + netgen, layout vs structural reference | `macros/gf180_cm_io/scripts/lvs_magic.sh` (in `check_all.sh`) | `verification/lvs/gf180mcu_IOPadDiff2Single.magic.lvs/gf180mcu_IOPadDiff2Single.lvs.out` | **pass**: "Circuits match uniquely", 110 devices, 50 nets (after parallel / series merging) |
| Structural reference vs design schematic (+ back-annotation) | `python3 scripts/l2_output_pad/lvs_equiv.py` | `verification/lvs/equiv/equiv.lvs.out` | **pass (topology)**: "Circuits match uniquely"; property difference W 2 vs 1 um of TDN, SABN (`BACKANNOTATION.md` item 9) |
| Extraction (Magic, C only) | `bash scripts/l2_output_pad/pex_magic.sh` | `verification/pex/gf180mcu_IOPadDiff2Single.pex.spice` | done: 295 devices, 509 capacitors (>= 0.01 fF) |
| Test deck on the extracted netlist, typical | `python3 scripts/l2_output_pad/sim_extracted.py` | `docs/migration/l2-output-pad/results/sim_extracted_tt.txt` | gain 0.5000 at 3.0 / 3.3 / 5.0 / 5.5 V; offset <= 0.03 mV; INL 0.29 / 0.18 / 0.13 / 0.11 mV (= source); BW 1.88 MHz (source 2.00); peaking 0.00 dB; **I(DVDD) 322 / 330 / 364 / 371 uA (source 293 / 301 / 332 / 339 uA)**: see the finding below |
| Contacts of the kept ESD blocks | `python3 scripts/l2_output_pad/esd_contacts.py` | `results/esd_contacts.txt` | **pass**: 17100 contacts in the window (kept blocks + 2 um), XOR 0; DVDD 7461, DVSS 6335, VSS 1774, PAD 889, each on the same net as in the gutted pad |
| Fail-safe of the re-laid level shifter on the extracted pad (coordinator's condition) | `python3 scripts/l2_output_pad/sim_failsafe.py` | `results/sim_failsafe_tt.txt` | **A, B pass**: pad inactive at 60 us (pad - vref 0.0000 V, I(DVDD) 0.02 / 0.00 uA; B: `en_3v3` floats at 0.41 V, below the inverters' threshold); C (control, pad active) still running on the flat extracted netlist |

Against g2-output-pad's own limits (its SUMMARY, typical): gain 0.49 ... 0.51 pass; INL <= 10 mV pass; BW >= 1 MHz
pass; ring current <= 400 uA at 3.3 V: 330 uA pass; output-stage I_Q 150 ... 300 uA at 3.3 V: 237 uA pass at typical,
but 15 % above the schematic (next section). Phase margin is not measured on the extracted netlist (it is flat; the
loop cannot be broken at `vfb` inside the cell); the closed-loop response at 100 pF shows no peaking.

## Finding: I_Q +15 % from the fingering of the `vbn` diode (BACKANNOTATION item 10)

The extracted pad draws 29 ... 32 uA more from DVDD than the schematic. The structural reference (no parasitics)
draws the same, so it is the devices, not the wiring; all of it is output-stage quiescent current. Traced to BN, the
`vbn` diode in `nmirror_tree_pad`, drawn as 4 fingers of 1.5 um while the fold sinks it biases have 4.5 um fingers:

| Netlist | I_Q at 3.0 / 3.3 / 5.5 V (uA) | I(DVDD) at 3.0 / 3.3 / 5.5 V (uA) |
|---|---|---|
| source (schematic) | 198.4 / 205.4 / 236.5 | 293.4 / 301.4 / 338.8 |
| structural reference (layout's devices) | 228.8 / 236.5 / 270.6 | 321.7 / 330.4 / 370.7 |
| structural reference, BN as one 6 um finger | 198.9 / 205.9 / 237.0 | 293.9 / 301.9 / 339.3 |

Command `python3 scripts/l2_output_pad/iq_trace.py`, output `results/iq_trace_tt.txt`. Ruled out on the way (I_Q
unchanged within 0.3 uA): NCL / NCA as one finger, NI / NABP / NBP with the schematic's finger counts, PCN2 as one
finger, BP as two fingers, PABN in 5 um fingers. Proposal: `l1-nmos-arrays` redraws BN as one 6 um finger (then the
layout is the schematic again), or the schematic gives BN the sinks' finger width. Not changed here: the tree is an l1
primitive, and the corners decide whether +15 % matters (g2's corner spread of I_Q already reaches the 300 uA limit).

## The layout

- **Floor plan** (`FLOORPLAN.md`): EL (x -39.5 ... -0.5): units `d2s_units4` with `deg_r4_ab` in their channel, fold
  sinks below; D (the pad part): class-AB control `nab_d2s_pad`, tubs, switches, Miller caps, 2 kOhm stages, diodes,
  fold cascodes `d2s_ncasc2`; EH (x 75.5 ... 114.5): mirror tree, bias tails, loads, load cascodes, `nmisc_d2s_pad`,
  level shifter and its inverters at the top.
- **Routing:** own grid router on Metal1 / Metal2 (`scripts/l2_output_pad/router.py`, 0.29 um grid, rip-up and
  reroute), 46 nets. Hand pre-wire: the a-bus over the PMOS gate stubs; the escapes of `d2s_ncasc2`'s buses (its
  right end is a pocket closed by the pad's DVSS Metal2 strip and the CDM block). Between the strips and the pad part
  only two Metal1 / Metal2 windows exist (left y 325 ... 348, right y 210 ... 229.5); eight bias / enable nets cross on
  Metal3 in the gaps between the rail bands (`BACKANNOTATION.md` item 8, with their capacitance).
- **Supplies:** 15 cell rings tapped to the rails by Via1 + Via2 stacks in place, 11 routed to a rail window, the
  unit array's ring-less DVDD straps by 24 Via2.
- **Net names:** every routed net carries a label on the drawing layer (named nodes in LVS and PEX; not ports).

## Open problems

1. **I_Q +15 %** from BN's fingering (above; BACKANNOTATION item 10): decision for `l1-nmos-arrays` / the schematic.
2. **TDN / SABN** at W 2 um in `nmisc_d2s_pad` against 1 um in the schematic (item 9): power-down switches, no effect
   in operation; one of the two sides should change so that the property check is clean.
3. **Pin driven past the rails with the pad disabled at DVDD 5.5 V:** the pad library's own output devices see up to
   6.15 V when the pin is pulled 0.65 V beyond a rail through 1 kOhm (criterion 3). Inherent to a 5.5 V ring with 6 V
   devices and diode clamps; for the owner.
4. **Pad cell form not final** (coordinator 03:16): `layout/klayout` vs `layout/gds`, the 155 um `5LM_METAL_RAIL`, the
   stretto / compaction pass with the list of merges: next round.
5. Die coverage / fill (DCF.1a, PL.8, M1.4, M2.4) belongs to the chip-level fill.
6. Phase margin not measured on the extracted netlist; corners not run on it (typical only, as the task asks).

## Rerun everything

```bash
cd /foss/designs/gf180_cm_ip__single2diff2single     # or the checkout
export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
python3 -I scripts/primitives/pmos_arrays.py unit_array --units 4 --l_tail 4 --r_gap 54 --no_sub_ring \
        --cell d2s_units4 --outdir macros/gf180mcu_IOPadDiff2Single/layout/cells
python3 scripts/l2_output_pad/cells.py                 # the other generated cells
bash scripts/l2_output_pad/check_all.sh                # build + DRC + connectivity + Magic/netgen LVS (about 15 min)
klayout -b -r $PDKPATH/libs.tech/klayout/tech/drc/gf180mcu.drc -rd variant=gf180mcuD -rd run_mode=deep -rd decks=antenna \
        -rd input=$PWD/macros/gf180mcu_IOPadDiff2Single/layout/gds/gf180mcu_IOPadDiff2Single.gds -rd topcell=gf180mcu_IOPadDiff2Single \
        -rd report=$PWD/macros/gf180mcu_IOPadDiff2Single/verification/drc/gf180mcu_IOPadDiff2Single.antenna.lyrdb
python3 scripts/l2_output_pad/lvs_equiv.py             # structural reference vs schematic
bash scripts/l2_output_pad/pex_magic.sh                # extraction
python3 scripts/l2_output_pad/pex_netcap.py            # wiring C per net (BACKANNOTATION item 8)
python3 scripts/l2_output_pad/sim_extracted.py         # test deck, source and extracted
python3 scripts/l2_output_pad/sim_stress.py            # first criteria
python3 scripts/l2_output_pad/sim_failsafe.py          # level shifter fail-safe on the extracted pad
python3 scripts/l2_output_pad/esd_contacts.py          # contacts of the kept ESD blocks
python3 scripts/l2_output_pad/iq_trace.py              # the I_Q finding
```
