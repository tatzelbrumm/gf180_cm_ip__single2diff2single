# Task G1-devices: what the 6 V devices can do between 3.0 and 5.5 V

Session name `g1-devices`. Branch `claude/g1-devices`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** give the three schematic sessions (input pad, output pad, slot) the numbers they need, fast. Deliver the
first table within two hours and push it; refine afterwards.

**Deliver** in `docs/migration/g1-devices/` with the testbenches in `testbenches/devices/`:

1. `nfet_06v0` and `pfet_06v0`: threshold, gm/Id against current density, saturation voltage, intrinsic gain and
   output conductance for L = 0.7, 1, 2, 4 um, at -40 / 27 / 125 C and all MOS corners. One CSV per device and a
   one-page summary: what overdrive and stack height fit under 3.0 V, and what that means for a folded cascode with
   a PMOS input pair, a cascoded mirror load and a class-AB output stage.
2. The voltage limits of the 6 V devices as the PDK and the foundry manual state them (gate oxide, junction, drain
   to source at short L); the manual is public: `https://github.com/google/gf180mcu-pdk`, folder
   `docs/physical_verification/design_manual/`. `docs/PAD_STRUCTURES.md` section 7 has what was found before.
3. `nfet_06v0_dss` / `pfet_06v0_dss` against the plain devices at the sizes of the pad's output transistors (NMOS 8
   fingers of 37 or 38 um, L 0.8 or 1.15 um; PMOS 12 fingers of 40 or 60 um, L 0.7 um): Id-Vds, gm, on-resistance,
   and whether the models behave in saturation. Say whether the output pad session should simulate with the `_dss`
   models or with plain devices plus series resistors (about 230 Ohm um on the drain side).
4. MOS capacitors `cap_nmos_06v0`, `cap_pmos_06v0` and `_b`: capacitance against voltage from -5.5 to 5.5 V, and
   the variation of two of them back to back over a +-2 V swing (the IHP Miller pair achieved +-3 %).
5. `ppolyf_u_1k`: sheet resistance over corners and temperature, voltage coefficient if modelled, the mismatch
   parameters, and the dimensions of a 150 kOhm resistor in four segments.
6. The mismatch conventions in practice: a five-line recipe that makes a Monte Carlo run see mismatch on a pair.

**Acceptance:** every table is produced by a script in the repository from a testbench in the repository; rerunning
the script reproduces the CSV. The summary answers the questions of items 1, 3 and 4 in plain sentences.

**Out of scope:** designing any circuit.
