# Task G2-output-pad: schematic of the differential-to-single-ended output pad in 6 V devices

Session name `g2-output-pad`. Branch `claude/g2-output-pad`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** the output pad's circuit, `pad - vref = (vinp - vinn) / 2`, with the pad's own ESD transistors as the
class-AB output stage, migrated from the IHP pad and passing its checks at schematic level.

**Start from:**
- IHP repository, branch `claude/c4-replica-bias`: `macros/sg13cmos5l_IOPadDiff2Single/README.md` and
  `netlist/source/` (`d2s_mpdda_pd.spice`, `d2s_out.spice`, `units.spice`, `ccomp.spice`), `macros/bias_tree_pd/`.
- This repository: `macros/ClassABDriver/`, `macros/ClassABBias/`, `macros/gf180mcu_IOPadDiff2Single/` (October port in 3.3 V devices: gain and quiescent current pass; INL fails at
  slow / 3.0 V / -40 C; phase margin 24.9 degrees at 1 nF).

**Deliver** in `macros/gf180mcu_IOPadDiff2Single/` (and the shared cells it needs): schematics, symbols, netlists,
testbenches. Pins: `DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b`.

- **Output stage = the pad's output transistors** of `gf180mcu_ocd_io__bi_24t`: PMOS `pfet_06v0_dss`, 12 fingers of
  60 um, L 0.7 um, in gate groups `pg0`..`pg7`; NMOS `nfet_06v0_dss`, 8 fingers of 37 um, L 0.8 um, gates
  `ng0`..`ng7`. Take them from the PDK pad netlist (`io_out_24`) until the session `g1-pad-devices` publishes its
  subcircuit. **The class-AB replicas are legs of this block** (owner's decision; PCell `esd_outdrv`,
  `scripts/pcells/README.md` section "Replica legs"): by default one NMOS leg (2 x 37 um) and one PMOS leg
  (2 x 60 um), diode-connected, leaving 3 NMOS legs (222 um) and 5 PMOS legs (600 um) as the output stage, replica
  ratios 3 : 1 and 5 : 1. Design the class-AB control for these ratios; the layout decides the final choice and
  the schematic is back-annotated from it; the session `g1-devices` reports whether the `_dss`
  models can be trusted in saturation. You may drive all groups together or leave some tied off as pure clamps;
  say which and why.
- **Disabled, the gates go to the rails** so the transistors act as clamps again, as in the IHP pad.
- Miller capacitors: MOS capacitors behind series resistors that also protect them (IHP: 2 kOhm stages); state the
  capacitance variation over the output swing.
- The same unit cell and bias tree as the input pad (common rules). Switches and enable logic: from the macro
  library `macros/glue/`; until it exists, use ideal switches and note where each sits.

**First milestone, within hours, not days:** the circuit works roughly at the typical corner and at 3.0 V and
5.5 V, and `docs/migration/g2-output-pad/DEVICES.md` is pushed (common rules). Layout starts from that file. Everything
below continues in parallel and feeds corrections back into the device table.

**Acceptance (schematic level):**

1. The three first criteria of the common rules, as a table. Include the pad driven to 0 V and to the supply by an
   external source, and the short-circuit current.
2. The IHP limits at 3.3 V supply: gain 0.49 to 0.51, INL at most 10 mV over +-1 V differential input, bandwidth at
   least 1 MHz, phase margin at least 60 degrees at 100 pF and stated at 10 pF, 300 pF and 1 nF, quiescent current
   of the output stage 150 to 300 uA, ring current at most 400 uA, short-circuit current at least 20 mA, off
   leakage reported. Default load 1 kOhm parallel 100 pF. State the output range you reach at 3.0, 3.3, 5.0 and
   5.5 V.
3. All corners and temperatures of the common rules; a mismatch Monte Carlo of gain, offset and quiescent current.
4. The tracking comparison of the common rules: your key quantities over the joint corners with `iref`
   following the unit resistor (a fixed voltage across a resistor of the same corner) and with a constant 5 uA.
5. When the session `g1-test-decks` publishes its deck, run it and commit the summary.

**Known weak points to address or document with numbers:** linear range at 3.0 V (the IHP pad reaches +-0.6 V
instead of +-1 V), stability at 1 nF, supply rejection at 100 kHz.

**Area:** as in the input pad task; the output transistors and the resistor-and-diode block are already there.
