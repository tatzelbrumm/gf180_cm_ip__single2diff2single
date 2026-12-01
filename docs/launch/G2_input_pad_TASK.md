# Task G2-input-pad: schematic of the single-ended-to-differential input pad in 6 V devices

Session name `g2-input-pad`. Branch `claude/g2-input-pad`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** the input pad's circuit, `outp - outn = 2 (pad - vref)` with output common mode `vcm`, migrated from the
IHP pad and passing its checks at schematic level. This block does not exist for gf180mcuD yet.

**Start from (IHP repository, branch `claude/c4-replica-bias`):**
`macros/sg13cmos5l_IOPadSingle2Diff/README.md` and `netlist/source/` (`s2d_mpdda.spice`: the matched-pair
differential-difference amplifier from six `unit_r2` cells, folded cascode, common-mode feedback; `s2d_bias.spice`,
`s2d_pd.spice`), `macros/bias_tree_noab_pd/`, and the xschem sheets beside them.
In this repository: `macros/ClassABBias/` (October port of the bias trees in 3.3 V devices, to be redone in 6 V
devices), `macros/gf180mcu_IOPadSingle2Diff/` (front end only). Switches and enable logic: from the macro library
`macros/glue/` (common rules); until it exists, use ideal switches and note where each sits.

**Deliver** in `macros/gf180mcu_IOPadSingle2Diff/`: xschem schematics and symbols, the SPICE netlists, testbenches.
Pins: `DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b`.

- The amplifier's input connects to the protected node `ana` of the pad's resistor-and-diode block (about 110 Ohm
  and diodes to both rails), not to the pad itself. Model that block and the pad's clamp transistors from the PDK
  pad netlist until the session `g1-pad-devices` publishes its subcircuit; then switch to it.
- The clamp transistors' gates (`ng*`, `pg*`) must be tied so the transistors are off in operation and act as
  clamps; follow the IHP input pad (gate ties through resistors to the rails).
- `iref` is 5 uA sourced into the pad. `vcm` and `vref` are gate voltages from the slot. `en_3v3`, `en_3v3_b` are
  3.3 V logic; the pad runs on the ring. Power-down must hold with the ring up and the slot's supplies off.
- Load capacitors and any compensation: MOS capacitors.

**First milestone, within hours, not days:** the circuit works roughly at the typical corner and at 3.0 V and
5.5 V, and `docs/migration/g2-input-pad/DEVICES.md` is pushed (common rules). Layout starts from that file. Everything
below continues in parallel and feeds corrections back into the device table.

**Acceptance (schematic level):**

1. The three first criteria of the common rules, as a table.
2. The IHP limits at 3.3 V supply: gain 1.99 to 2.01, INL at most 2 mV over the input window, bandwidth at least
   1 MHz with 0.5 pF per output, phase margin at least 60 degrees (differential) and 55 degrees (common mode),
   integrated output noise at most 1 mV, off current at most 1 uA, enable time at most 3 us. State the input
   window you reach at 3.0, 3.3, 5.0 and 5.5 V and the `vref` and `vcm` it assumes.
3. All corners and temperatures of the common rules; a mismatch Monte Carlo of offset and gain.
4. The tracking comparison of the common rules: your key quantities over the joint corners with `iref`
   following the unit resistor (a fixed voltage across a resistor of the same corner) and with a constant 5 uA.
5. When the session `g1-test-decks` publishes its deck, run it and commit the summary.

**If the topology does not fit under 3.0 V with 6 V devices:** say so early, with the numbers, and propose the
smallest change (lower `vref` window, different pair polarity, fewer stacked devices). Keep the unit cell shared.

**Area:** estimate the layout area of your devices and compare with the free zone (about 7500 um2 including the
resistor-and-diode block). Report it; the output of `g1-pad-devices` item 4 is the reference once it exists.
