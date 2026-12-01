# Placeholder pads of slot 16, as selected in the hand-off repository

Byte copies of `pads/` of `tatzelbrumm/gf180_cm_slot16`, `main` at `0033b25` (2026-11-30), brought into the design
repository on 2026-12-01 at the owner's request ("move this choice back into your design environment").
Checksums: `SHA256SUMS`. Provenance of the files themselves: that repository's `README.md`.

| Pad position | Cell | What it is |
| --- | --- | --- |
| `s16_an[0]` | `gf180_cm_io__asig_in` | copy of the PDK digital input pad `gf180mcu_ocd_io__in_c` |
| `s16_an[1]` | `gf180_cm_io__asig_out` | copy of the PDK digital bidirectional pad `gf180mcu_ocd_io__bi_24t` |

These are the **ungutted** placeholders: complete digital pads whose new core-side pins are stubs that connect to
nothing inside the pad. They are the pads of the fallback in `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` section 9: if
neither custom pad circuit is ready, the slot ships with these pads and carries bias test and characterisation
structures.

The cells in the folder above this one (`layout/klayout/custom_pads/*.gds.gz`) have the **same cell names** and are
the gutted versions (logic removed). Do not mix the two sets in one layout.

Open point for the fallback: in these placeholders the digital control inputs of the pads are no longer labelled
and are not tied off (`custom_pads/README.md` on branch `custom_padframe` of
`tatzelbrumm/gf180mcu_ocd_chipalooza`). A version that ships must tie them to defined levels; the owner has put
that step at the very end, when the options and test modes are decided.
