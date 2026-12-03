# Update for tatzelbrumm/gf180_cm_slot16 (owner pushes)

One commit `3c0aabb` on top of `main` `0033b25`, branch `slot16-75um-pads` in the bundle. Content =
`handoff/gf180_cm_slot16/` of the design repository, branch `migration` @ `4a8d07b9` (h-harness 3a78851c, accepted,
record 90c87aea): `final/gds/slot_16.gds` (md5 e6867f65), `pads/gf180mcu_IOPadSingle2Diff/`, `pads/gf180mcu_IOPadDiff2Single/`
(gds.gz, lef, spice; 75 x 350 um), `pads/pads.txt`, `README.md`, `PROVENANCE.json`. Removed: the placeholder pads
`pads/gf180_cm_io__asig_in/`, `pads/gf180_cm_io__asig_out/`. `LICENSE` unchanged.

In a clone of gf180_cm_slot16 at 0033b25:

    git fetch <path>/gf180_cm_slot16_75um_pads.bundle slot16-75um-pads:slot16-75um-pads
    git merge --ff-only slot16-75um-pads
    git push origin main

Tim's config.txt then needs (lines 169 / 170): `s16_an[0]: gf180mcu_IOPadSingle2Diff s16_an_0`,
`s16_an[1]: gf180mcu_IOPadDiff2Single s16_an_1`.
