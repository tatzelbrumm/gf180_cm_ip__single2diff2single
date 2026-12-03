# check_slot16.py / check_chip.py: absent art and shield (coordinator's go-ahead, 2026-12-03 02:36 UTC)

Art present (current slot_16 = migration 457c21d, package claude/h-harness 9a3581e), old (02378b9) vs new script:
  python3 -I scripts/harness/check_slot16.py macros/slot_16/layout/klayout/slot_16.gds handoff/gf180_cm_slot16/final/gds/slot_16.gds handoff/slot_blocks.json
  python3 -I scripts/harness/check_chip.py /var/tmp/run8/gf180mcu_ocd_chipalooza/gds/gf180mcu_ocd_chipalooza_final.gds.gz handoff/gf180_cm_slot16 final
slot16_old.txt / slot16_new.txt: identical except the new line "CHECK shield PASS Metal4 of slot_16 in the papst_text box: 16730.44 um2".
chip_old.txt / chip_new.txt: identical.
absent_tests.txt: synthetic slots (art cells pruned and/or Metal4 + Via3 cleared), slot = source: noart, nopapst,
noalois, noshield all CHECK_SLOT16 ok with SKIP "absent, not checked"; art in the source but not in the slot: art FAIL;
check_chip with a package slot without art: "absent ... fill in its box not checked".
