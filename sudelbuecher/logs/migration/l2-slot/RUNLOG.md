# RUNLOG l2-slot

Session `l2-slot` of the gf180mcuD migration (`docs/launch/L2_integration_TASK.md`, branch `migration`), design branch
`claude/l2-slot` of `tatzelbrumm/gf180_cm_ip__single2diff2single`. Times UTC.

## 2026-12-01 18:01 start

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/L2_integration_TASK.md`, `CLAUDE.md`. Branch `claude/l2-slot` = `migration` @ `e77327e`.
- Container: `/foss/setup.log` showed `SRC_APT_FAILED`, `MAGIC_FAILED`, `NETGEN_FAILED`; ran `bash scripts/env/repair_setup.sh`
  (76 s): KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, `magic+PDK tech: ok` (`repair_setup_2026-12-01.log`).
- Read `tatzelbrumm/gf180_cm_slot16` @ `0033b25` (`final/gds/slot_16.gds`, read only): top `slot_16` 1274.27 x 412.71 um;
  `papst_text` at (232.0, 187.7), box to (687.25, 225.05), Metal5 (81/0) 12 shapes, `PMNDMY` 152/5, two `NDMY` 111/5;
  `aloisius_art` at (70.0, 103.2) to (207.3, 310.0), Metal1 to Metal5, COMP 6936 squares. Pad-side pins on Metal3 at
  x = 0 (output pad nets y 282..312, input pad nets y 117..142), harness pins on Metal3 at x = 1274 (y 150..206), supply
  pins on Metal5 at x = 1274 (`vdd_3v3` y 8.9..96.2, `vss_3v3` 113.4..143.4, `vdd_5v0` 251.1..353.0, `vss_5v0` 369.0..399.0).
- PDK DRC deck: Metal4 has width 0.28, space 0.28, space 0.30 to wide metal (> 10 um), area 0.1444, and only the
  whole-die coverage rule M4.4 (> 30 %); no maximum width and no local density rule (`rule_decks/metal.rb`,
  `density.rb`). A solid Metal4 shield is legal for the deck.
- Primitives pinned by commit (`scripts/l2_slot/prims.py`): PMOS `b801e2d` (l1-pmos-arrays), NMOS `2686c53`
  (l1-nmos-arrays), passives `a242703` (l1-passives). Outlines and labelled pins of all 24 slot primitives:
  `primitive_pins_2026-12-01.txt`.
- **Fit (measured from the outlines):** all slot cells meant for the box (OA core 6372, bandgap with bg_res and pnp8 6591,
  switches + start-ups 1475, replica cores 2794 um2) sum to 17232 um2 against 17003 um2 of the box: they do not fit
  even before routing.
- Extra cells made with the L1 generators (`scripts/l2_slot/extra_prims.py`): `l2s_su_oa` (MS1A/MS1B, 107.30 x 6.72),
  `l2s_su_bg` (MS1, 65.22 x 5.30), `l2s_tsn` (TSN, 5.64 x 7.53): KLayout DRC 0, KLayout LVS match each
  (`macros/s16_core/verification/prims/RESULTS.txt` on `claude/l2-slot`).
- Started a grid router (`scripts/l2_slot/router.py`).

## 2026-12-01 18:15 to 23:03 stopped

Usage limit; the worker restarted at 23:03. Coordinator's messages read at 23:03 (sent 18:01 to 18:09): floorplan split
accepted by the coordinator (under the art: OA core with its legs, replica tree / OTA / vref follower, replica switches;
outside: the whole bandgap with rvcm and the bypass capacitors, the control row, the long start-up cell); chat log
and RUNLOG to be pushed; every subcell with 6 V devices needs its own Dualgate (Magic). `migration` meanwhile
dropped the slot-side pad blocks (wide pads, 22:20), so no room is reserved for them.

## 2026-12-01 23:10 resumed

- This RUNLOG and the chat log export pushed (owner's request).
