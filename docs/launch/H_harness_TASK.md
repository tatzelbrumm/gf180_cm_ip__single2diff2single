# Task H: harness views, slot layout, test build, hand-off package

Session name `h-harness`. Branch `claude/h-harness`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** what the harness reads for slot 16, built from the block layouts on `migration`, tried in a scratch copy
of the harness, and laid out as a package the owner can hand off.

**Inputs:** the pad and slot layouts and netlists on `migration`; the pad views of the session `g1-pad-devices`;
the hand-off repository as it is (`https://github.com/tatzelbrumm/gf180_cm_slot16`, read only: its `README.md` says
exactly which files the harness looks for and where); the harness fork
`https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza` (read only), branch `custom_padframe`, with
`custom_pads/README.md` and `handoff/MINESWEEPING_NOTES.md`; the GF180 project template's targets `top-schem` and
`top-layout SLOT=16`, which sync a top cell to the slot wrapper's pins.

**Deliver** in this repository under `handoff/gf180_cm_slot16/`, mirroring the hand-off repository's layout:

1. `final/gds/slot_16.gds`, top cell `slot_16`, the slot wrapper's size and its 63 pins, containing the slot
   circuits. Start from the hand-off repository's `final/gds/slot_16.gds`: its two art cells (`aloisius_art`,
   `papst_text`) stay unchanged at their positions, and the references and replica bias sit under `papst_text` on low
   metals, below the Metal4 shield of the session `l2-slot` (common rules, section 2, "Slot layout under the art").
2. `pads/<pad>/<pad>.gds.gz`, `.lef`, `.spice` for `gf180_cm_io__asig_in` and `gf180_cm_io__asig_out`, and `pads/pads.txt`.
3. A test build in a scratch clone of the harness fork with these files: the quick steps (configuration,
   pad frame, wrappers, project GDS, the pad-frame checks), not the hours-long full-chip DRC unless the
   coordinator asks. Report by reading the logs, step by step.
4. `README.md` of the package: provenance of every file (source path, commit, sha256), what is verified and what is
   not, and the operating limits for the harness owner (`docs/OPERATING_LIMITS.md`, rewritten from the migrated
   design's results).

**Left to the very end, on the owner's word:** which options and test modes ship, and with them the tie-offs of
unused inputs. Prepare them as a small, separate step.

**Never push to the harness fork or to the hand-off repository.** The owner pushes, or tells the coordinator to
ask him.

**If the fallback is called** (coordinator's decision): the pads are the placeholders in
`layout/klayout/custom_pads/placeholders_from_gf180_cm_slot16/`, with their digital control inputs tied off, and
the slot carries the references, bias trees and replica bias on the analog buses.
