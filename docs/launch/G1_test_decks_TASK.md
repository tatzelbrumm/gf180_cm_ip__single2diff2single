# Task G1-test-decks: the acceptance decks for both pads and the slot

Session name `g1-test-decks`. Branch `claude/g1-test-decks`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** the CACE suites that decide whether a migrated block is accepted, ported from the IHP design, so that the
design sessions are judged by the same checks.

**Inputs (IHP repository, branch `claude/c4-replica-bias`):**
`macros/sg13cmos5l_IOPadSingle2Diff/verification/cace/` (deck, templates `tb_dc tb_range tb_ac tb_tran tb_noise tb_pd
tb_enable`, loop fixture), `macros/sg13cmos5l_IOPadDiff2Single/verification/cace/` (templates `tb_dc tb_ac tb_tran
tb_thd tb_noise tb_drive tb_pd tb_enable`, loop fixture), `macros/pad_ref_rb/verification/cace/`,
`macros/en_ctrl_3v3/verification/cace/`, and `docs/slot7_hookup/tier1/` for the slot-level round trip.
In this repository: the October decks under `macros/*/verification/cace/` and the traps listed in
`HANDOVER_gf180_migration.md` section 8 (CACE condition naming, gmin, the PDK guard).

**Deliver:**

1. `docs/SPEC.md`: one table per block with every limit, taken from the IHP decks. Gain, bandwidth (at least
   1 MHz), linearity, noise, settling, phase margin, loads and leakage keep their IHP limits. Voltage ranges and
   supply currents are given per supply (3.3 V and 5.0 V): at 3.3 V the IHP numbers, at 5.0 V scaled with the
   supply and marked "proposed".
2. CACE decks and templates for `macros/gf180mcu_IOPadSingle2Diff`, `macros/gf180mcu_IOPadDiff2Single`, the replica
   bias, the enable control, and a slot-level round trip (input pad into output pad), using the pin lists of
   `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` section 3, the corners of the common rules, and supplies 3.0 / 3.3 / 5.0 /
   5.5 V.
3. A **tracking comparison** for each pad deck and for the round trip: the same checks run over the joint corners
   once with the slot's reference (a netlist parameter selects it; until the slot session delivers, a current
   equal to a fixed voltage across the unit resistor of the same corner) and once with a constant ideal 5 uA, and a
   table of the spread of gain, bandwidth, usable swing, phase margin and quiescent current for both. The spread
   of the reference current alone is reported, never limited.
4. For each deck an ideal behavioural model of the block (controlled sources) and a deliberately wrong one (gain
   off by 2 %).

**Acceptance:** each deck passes on its ideal model and fails on the wrong one; the CACE summary files of both runs
are committed. Push the two pad decks first, within four hours.

**Out of scope:** designing the blocks.
