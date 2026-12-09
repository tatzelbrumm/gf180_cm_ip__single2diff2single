# Interface DRC: slot 16 and its two pads as placed in harness run 11 (session h-harness)

A check of the slot / pad edges in about a minute instead of a full-chip `drc-final` (hours). It was made after run 11's
`drc-final` found M1.2a at the slot 16 / input-pad edge, which neither the slot's own DRC nor the pads' own DRC can see
(`RUN11_RESULTS_DRC.md` on the fork's `chipalooza_artifacts_run11` `8b3aabb`).

```
scripts/harness/interface_drc.sh <slot_16.gds> handoff/gf180_cm_slot16/pads <outdir> [<decks spec, default all>]
```

- **Assembly** (`scripts/harness/interface_drc_assemble.py`): the top cell `slot16_interface` holds `slot_16` and the two
  package pads at their run 11 positions, in chip coordinates. The positions were read from run 11's final chip GDS:
  - `slot_16`: r0 at (375.76, 1755.65);
  - pad frame: r0 at (26, 26);
  - `gf180mcu_IOPadSingle2Diff` (`s16_an[0]`): r270 at (0, 2062) in the frame, i.e. (26, 2088) in the chip;
  - `gf180mcu_IOPadDiff2Single` (`s16_an[1]`): r270 at (0, 1892) in the frame, i.e. (26, 1918) in the chip.

  Nothing else of the chip is included: no frame, no other slots, no fill.
- **Run:** the PDK deck `$PDK_ROOT/$PDK/libs.tech/klayout/tech/drc/gf180mcu.drc` with run 11's options: `run_mode=deep`,
  `thr=16`. The deck defaults, as logged, are `metal_level` 5LM, `metal_top` 11K and MIM option B. The same deck file
  ran run 11, whose overlay `libs.tech` is a link to the PDK.
- **Output:** `interface.gds`, `interface.lyrdb`, `drc.log`, `run.txt`, and `summary.txt`
  (`scripts/harness/drc_summary.py`: per rule, and the items inside slot 16's box and each pad box).
- **Reading the result:** the design rules are the result. The fill / density rules (DCF.1a/1b, PL.8, M1.4 to M5.4,
  MT.3) fire on the unfilled cut-out by construction (30 items here) and are listed apart.

## Negative test: today's slot, `e6867f65` (handoff package `3a78851c`), folder `e6867f65/`

56 s, rc 0. Design rules: **M1.2a, 6 items, nothing else**. These are exactly the 6 M1.2a items of run 11's full-chip
`drc-final`:

- 3 in `slot_16`: the slot's Metal1 at slot x 0.15..0.55, y 280.85..288.25;
- 3 in `3LM_METAL_RAIL` of the input pad: the core-edge rail, which ends at pad y 349.785, i.e. slot x 0.025.

The gap is 0.125 µm against the 0.23 µm minimum. The output pad has nothing.

A run with only the BEOL deck groups (`metal1..5,via1..4,metaltop,mslot,geom`) took 23 s and gave the same 6 items.

## Slot `05e0f3ab` (l2-slot `b9d36ede`, `migration` `8d6ae8eb`), folder `05e0f3ab/`

55 s, rc 0. **Design rules: 0 items.** Fill / density: the same 30 items in 9 rules as with the old slot; an unfilled
cut-out gives these by construction. The negative test was repeated in the same session with the old slot `e6867f65`
(`e6867f65_recheck/`): M1.2a, 6 items, unchanged.
