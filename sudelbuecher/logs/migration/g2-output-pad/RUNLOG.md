# RUNLOG g2-output-pad

Session `g2-output-pad` of the gf180mcuD migration. Design branch `claude/g2-output-pad`
(tatzelbrumm/gf180_cm_ip__single2diff2single). Task: `docs/launch/G2_output_pad_TASK.md` on `migration`.

## 2026-12-01

- Read COMMON_RULES and the task file; cloned the IHP repository (branch `claude/c4-replica-bias`) read-only.
- Environment: PDK not at `/foss/pdks/gf180mcuD`; ciel has it at
  `/foss/pdks/ciel/gf180mcu/versions/e7a6777d.../gf180mcuD`. Made a symlink `/foss/pdks/gf180mcuD` to it (container
  only). No KLayout binary in the container (not needed for this schematic session).
- Wrote the 6 V netlists in `macros/gf180mcu_IOPadDiff2Single/netlist/source/`: `units.spice` (unit_r2),
  `bias_tree_pd.spice`, `d2s_mpdda_pd.spice`, `d2s_out.spice` (output legs from the PDK pad netlist io_out_24 /
  drive_select_24, one replica leg per polarity), `gf180mcu_IOPadDiff2Single.spice` (top: Miller caps behind 2 kOhm,
  the pad's resistor-and-diode block with vfb at `ana`, ideal level shifter for the ring-level enable).
- Harness `scripts/d2s_sim.py` (dc: gain / offset / INL / I_Q / ring current; loop: loop broken between `ana` and
  `vfb`, gate input; acl: closed-loop BW and peaking).
- Tuning: replica stack 10 uA; RP2 / RN2 narrower than ABP / ABN set I_Q (wrp2 8 -> 6.5 um, wrn2 4 -> 3.25 um).
  Miller caps 25 -> 20 um square (25: BW 1.19 MHz at 100 pF; 20: 1.88 MHz, PM 77 deg).
- **Found:** above DVDD = 4.8 V the DC loop gain changed sign (phase -180 deg at 1 Hz, gain 0.5004 > 0.5). Cause
  confirmed by a diagnostic model copy with `alpha0 = alpha1 = 0`: NMOS impact ionization (ABN at Vds 3.7 V) is a
  negative conductance on the high-impedance node a / b, larger than the cascodes' output conductance. Shorter
  cascodes did not help; L of ABP / ABN does not help (alpha1 term independent of L). **Fix:** ABP / FPL / RP2 in
  n-wells on their sources, NMOS cascodes NCA / NCL on the drains of ABN / FNL with gate `vcn2` (2 uA into three
  stacked NMOS diodes, about 3.3 V; near DVDD at a low ring, where the cascodes are transparent). Loop sign correct
  over 14 corner / supply cases afterwards (T0 53..79 dB, PM 75..81 deg).
- Fold sinks SX / SY were at Vds 0.32 V vs Vdsat 0.28 V: BNC L 8 -> 12 um (vbnc +0.14 V), FNL 3x wider. T0 74 -> 82 dB.
- First milestone (tt, 27 C, vref 1.0 V, `scripts/m1.py`, `m1_tt.json`): gain 0.5000, INL 0.12..0.31 mV over
  +-1 V, I_Q 203..241 uA, ring 302..348 uA, loop 82 dB / 1.45..1.50 MHz / PM 76.5..77.4 deg, BW 2.0 MHz at DVDD
  3.0 / 3.3 / 5.0 / 5.5 V. Pushed with `docs/migration/g2-output-pad/DEVICES.md`.
- vref window at tt (INL <= 2 mV over +-1 V), before the fold fix: 0.6..1.3 V at 3.0 V, 0.6..1.6 V at 3.3 V,
  1.0..3.25 V at 5.0 V, 1.0..3.75 V at 5.5 V. vref = 1.0 V chosen as nominal for all supplies.
