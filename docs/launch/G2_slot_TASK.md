# Task G2-slot: schematics of the slot circuits (reference, distribution, replica bias, control)

Session name `g2-slot`. Branch `claude/g2-slot`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** everything that sits in the slot and serves the two pads, migrated from the IHP slot 7 and passing its
checks at schematic level.

**Start from:**
- IHP repository, branch `claude/c4-replica-bias`: `macros/slot_7/` (README, `netlist/source/slot_7.spice`),
  `macros/bg_core_pd/`, `macros/bias_dist_pd/`, `macros/pad_ref_rb/` with `macros/vcm_rb/` and `macros/vref_s2d_rb/`,
  `macros/en_ctrl_3v3/` (for the function, not the cells), `macros/oa_core_pd/`, `docs/replica_bias/SUMMARY.md`,
  `docs/slot7_hookup/`.
- `https://github.com/tatzelbrumm/sg13cmos5l_cm_slot7`: `README.md`, `docs/FOR_TIM.md`, `docs/slot_7.md` (modes, pin
  use, expected values).
- This repository: `macros/ClassABBias/ClassABBiasBG` (bandgap redesigned for GF180 in 3.3 V devices, 5.08 uA,
  corners +-1.7 %, resistor spread -19 / +36 %), `macros/OgueyAebischerBias/` (03v3 and 06v0 variants; it missed
  the limits that were set on the reference alone, which no longer decide: common rules, design principle).
- The harness's slot interface: `CLAUDE.md` section 5 (slot 16: analog pins `s16_an[0]`, `s16_an[1]`; supplies
  `vdd_3v3 vss_3v3 vdd_5v0 vss_5v0`, switched per slot; `analog_bus0..3`, `vbias`, `ibias0`, `ibias1`; `dig_in`,
  `dig_out`, `enable`, `clk`, `reset`; all digital levels 3.3 V). The pad ring is not switched.

**Deliver** as macros in this repository, with a top-level sheet `macros/slot_16/`:

1. **Oguey-Aebischer current reference, the primary bias generator,** in the pads' 6 V devices, about 5 uA
   nominal, no trim, no resistor. Start from `macros/OgueyAebischerBias/` (its 6 V variant) and the IHP
   `macros/oa_core_pd/`. Its current follows the transistors (design principle in the common rules). Report its
   spread over corners, temperature and supply 3.0 to 5.5 V, its start-up, and its supply rejection; none of these
   is limited by itself, the pads' behaviour with it is.
2. **Bandgap current reference, the fallback,** in 6 V devices, about 5 uA, no trim, built on the same poly
   resistor as the pads' unit cells so that its current follows that resistor. Same report.
3. **Current distribution with reference selection**: logic from `macros/glue/` selects the Oguey-Aebischer reference (default)
   or the bandgap; outputs for the replica bias and the `iref` of each pad (5 uA sourced into a diode in the pad),
   switchable off. The reference that is not selected is powered down.
4. **Replica bias**: `vcm` for both pads and the input pad's `vref`, made from replicas of pad devices (the shared
   unit cell and bias tree of the common rules). The replicas run from the same supply as the pads; say which slot
   supply that is and what happens when it differs from the ring.
5. **Enable and mode control**, composed from the macros of `macros/glue/` (do not design logic cells; until the
   library exists, use ideal switches and behavioural gates). Which options and test modes ship is decided by the
   owner at short notice near the end, so keep the mode decoding in one small block whose inputs can be
   reassigned or tied off late: 3.3 V logic from `enable` and a few `dig_in` bits as in slot 7 (key, modes), the
   switches to the analog buses for monitoring and feeding, `dig_out` held low. `en_3v3` / `en_3v3_b` to the pads
   must be safe when the slot's supplies are off and the ring is up.
6. **Order under time pressure:** Oguey-Aebischer reference, distribution with selection, replica bias and
   control first; the bandgap next. If only one reference is ready in time, it is the Oguey-Aebischer one, and the
   selection input stays in place.

**Acceptance (schematic level):**

1. The three first criteria of the common rules for every block that touches a pad signal or the ring.
2. **Tracking, not accuracy:** over the joint corners, the product of reference current and unit resistor (the
   voltage the reference puts across a pad resistor) and the replica bias voltages `vcm`, `vref` relative to what
   the pads need, with their spread and a mismatch Monte Carlo. Then the comparison of the common rules at slot
   level with the pads (behavioural until their netlists exist, real afterwards): on-slot reference against a
   constant ideal 5 uA. Total slot current stated.
3. Modes and power-down simulated at the level of `macros/slot_16/` with behavioural pads (controlled sources with
   the pads' pin lists) until the pad sessions publish their netlists.
4. When the session `g1-test-decks` publishes decks for the replica bias, the control and the round trip, run them
   and commit the summaries.

**Layout budget (owner, 2026-12-01):** the references, the distribution, the replica bias, and the control where it
fits, are laid out without Metal4 and Metal5 (if possible without Metal3) under the `papst_text` art of the slot, a strip of 455.25 x 37.35 um (about 17000 um2; common rules,
section 2, "Slot layout under the art"). Choose sizes with that in mind, estimate the layout area of these blocks with
the device table, and if they will not fit, say so early with the numbers and propose what shrinks (the bandgap first).

**Device table:** push `docs/migration/g2-slot/DEVICES.md` as soon as sizes are plausible (common rules); the
primitive layout sessions wait for it.

**Interface file:** write `docs/migration/g2-slot/INTERFACE.md` first and push it within two hours: every net
between slot and pads with direction, level and source, so the pad sessions can check their assumptions.

**Building-block schematics (owner, 2026-12-02 03:25):** every slot building block gets an xschem sheet and symbol in
`macros/<block>/schematic/xschem/` (oa_core_pd, bias_dist_pd, pad_ref_rb and its parts, bg_core_pd, the control),
matching its netlist, and is back-annotated from l2-slot's BACKANNOTATION.md like the pads.
