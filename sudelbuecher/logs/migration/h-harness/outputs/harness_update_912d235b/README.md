# Harness update on migration 912d235b (coordinator's go, 2026-12-03 09:35 UTC); claude/h-harness d20c6d6

view_checks.txt: Magic round trip (flattened XOR, all layers) and 36/10 non-text shapes of both pad views.
view_lvs.txt, lvs_view_*.out, lvs_source_*.out: Magic/netgen LVS of the view GDS against the view spice (output pad with
the PDK gf180mcu_as_sc_mcu7t3v3.spice, which the view spice leaves to the harness), and of the source output pad GDS.
build_handoff.txt: package build with check_slot16.py (art SKIP).
pin_names.txt, pin_positions.txt, wrapper_cover.txt: slot labels vs the pads' pins, vs gf180_cm_slot16 0033b25, and the
slot metal under each label of the run 8 slot16_wrapper (Tim's 1 Dec frame).
