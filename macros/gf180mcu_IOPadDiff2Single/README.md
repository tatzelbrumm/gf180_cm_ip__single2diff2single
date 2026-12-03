<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# gf180mcu_IOPadDiff2Single

Differential-in, single-ended-out class-AB pad of the gf180mcuD port: `pad - vref = (vinp - vinn) / 2`.
Port of IHP `sg13cmos5l_IOPadDiff2Single` (repository `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch
`claude/c4-replica-bias`) into the gutted pad `gf180_cm_io__asig_out` (`layout/klayout/custom_pads/`,
`scripts/pad_gut/README.md`), in 6 V devices (migration session `g2-output-pad`, December 2026). Schematic level;
no layout of this cell yet. The October 2026 port in 3.3 V devices (ClassABDriver + ClassABBias + PadEnable) is in
the git history; its CACE suite under `verification/cace/` places the old symbol and is superseded.

Results and the acceptance table: `docs/migration/g2-output-pad/SUMMARY.md`. Device table for layout:
`docs/migration/g2-output-pad/DEVICES.md` (regenerate with `scripts/gen_devices_md.py`).

## Pins

`DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b`

| pin | |
|---|---|
| DVDD, DVSS | pad ring, 3.0 ... 5.5 V; the whole circuit runs on it |
| VDD, VSS | core ring; VDD supplies the level shifter's two input inverters (glue std_inv_2) |
| pad | bond pad: drains of the output legs; the feedback is taken at `ana`, behind the pad's resistor block |
| vinp, vinn, vref | from the slot; vref = input common mode (nominal 1.0 V, see SUMMARY for the window per supply) |
| iref | 5 uA sourced into the pin |
| en_3v3, en_3v3_b | 3.3 V enable and its complement; disabled, the output gates go to the rails (clamps) |

## Structure (`netlist/source/`, the source of truth; sheets in `schematic/xschem/` are drawn from it)

| instance | cell (file) | content |
|---|---|---|
| Xt | `bias_tree_pd` (`bias_tree_pd.spice`) | iref -> NI -> vbp vbn vbpc vbnc, 10 uA class-AB stack currents into vabp / vabn, vcn2 (cascode gate line) |
| Xd | `d2s_mpdda_pd` (`d2s_mpdda_pd.spice`) | 4 x `d2s_unit_r2` (`units.spice`; the IHP / common-rules unit_r2, renamed so that it does not clash with the input pad's), fold sinks / cascodes, cascoded PMOS mirror, class-AB control ABP / ABN with NMOS cascodes NCA / NCL, RP2 / RN2, power-down switches |
| Xfp, Xfn | `d2s_out_p`, `d2s_out_n` (`d2s_out.spice`) | the pad's output block: OP = 5 PMOS legs (600 um, L 0.7), ON = 3 NMOS legs (222 um, L 0.8), replica legs RP1 (120 um) / RN1 (74 um), diode-connected |
| XCMA, XCMB | `cap_nmos_06v0_b` 20 x 20 um | Miller capacitors a - pa, pb - b; pa / pb behind 2 kOhm stages `d2s_sp2k` |
| Xcdm | `pad_cdm_block` | the pad's resistor-and-diode block (4 x ppolyf_u, two diodes); `ana` = vfb |
| XI1, XI2, XM1 .. XM10 | glue `std_inv_2`, 6 V devices | level shifter en_3v3 -> en_hv (ring level): the circuit of glue `level_shift_5v`, as laid out (l2-output-pad back-annotation item 1) |

## Split (cut G7, owner 2026-12-03 13:42 UTC; `docs/migration/l2-output-pad/PARTITION_75UM.md` rev 2)

The pins and structure above are those of the UNSPLIT pad: `netlist/source/unsplit/gf180mcu_IOPadDiff2Single.spice`,
sheet `schematic/xschem_unsplit/` (the deck DUT until it switches to `d2s_sys`; `d2s_sim.py` and the scripts on it read
that file). Since the split:

| cell (file) | sheet | content |
|---|---|---|
| `gf180mcu_IOPadDiff2Single` (`gf180mcu_IOPadDiff2Single.spice`) | `schematic/xschem/` | PAD PART, in the 75 x 350 um pad frame: pad cell, CMA / CMB with XSPA / XSPB, the output-gate clamps SA / SB. No device added. Pins `DVDD DVSS VDD VSS pad en_hvd en_bd vfb dabp a dabn b` (core-edge pins in the pad-edge order, x 26 .. 56 um) |
| `d2s_slot` (`d2s_slot.spice`) | `schematic/xschem/` | SLOT PART: enable path, level shifter, bias tree, en_delay, `d2s_amp_slot` (d2s_mpdda_pd without SA / SB: class-AB control, replica halves RP2 / RN2, clamps SABP / SABN stay here). Pins `vdd vss vdd3 vinp vinn vref iref en_3v3 en_3v3_b en_hvd en_bd vfb dabp a dabn b` (the port order for XD2S in slot_16) |
| `d2s_sys` (`d2s_sys.spice`) | `schematic/xschem/` | wrapper Xslot + Xpad with the 11 pins of the unsplit pad (same symbol geometry; testbenches place `d2s_sys.sym`) |

Checks: `python3 scripts/check_sheets.py` (all sheets) and `--unsplit`; `python3 -I scripts/check_split.py --sheet`
(flattened d2s_sys = the unsplit pad, strictly 1:1); `python3 scripts/sim_split.py` (l2-output-pad's G7 rows on this
netlist, `verification/sim/results/split_gabs.md`). Owner's rule, under which G7 is fail-safe: the slot's vdd_5v0 is on
whenever DVDD is up (with the slot dead, en_hvd / en_bd are undriven and the pad is not clamped). No keepers: enable 0
while the supplies change; vdd_3v3 on before vdd_5v0, vdd_5v0 off before vdd_3v3. Option (c) (pad part with the
class-AB control and five added devices) was drawn first and is in the git history only (3a9bd7de, d1f5c540).

## Scripts

| script | |
|---|---|
| `scripts/d2s_sim.py` | ngspice harness (dc, loop, closed loop) on the source netlists |
| `scripts/accept.py <group>` | acceptance runs; CSV in `verification/sim/results/` |
| `scripts/summarize.py` | tables of SUMMARY.md from the CSVs |
| `scripts/m1.py`, `scripts/cmiller.py`, `scripts/dump_op.py` | first-milestone check, Miller capacitance over the swing, operating points |
| `scripts/draw_sheets.py`, `scripts/check_sheets.py`, `scripts/render_sheets.py` | the analog-style sheets (after the IHP sheets) in `schematic/xschem/`; netlist them back with xschem and compare device by device; PNGs in `schematic/png/` |
| `scripts/gen_sheets.py`, `scripts/gen_tb.py` | label-only draft sheets (`schematic/xschem_draft/`) and testbenches |
| `scripts/gen_devices_md.py` | DEVICES.md |

```sh
export PDK_ROOT=/foss/pdks PDK=gf180mcuD      # gf180mcuD must be at $PDK_ROOT/gf180mcuD
cd macros/gf180mcu_IOPadDiff2Single/scripts
python3 m1.py
for g in corners loads drive off stress mc track; do python3 accept.py $g -j 4; done
python3 summarize.py
python3 draw_sheets.py && python3 check_sheets.py && python3 render_sheets.py
python3 gen_sheets.py && python3 gen_tb.py
```
