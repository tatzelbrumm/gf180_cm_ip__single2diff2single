# slot_modes with the split input pad (for g2-slot to apply)

Requested by the coordinator (2026-12-03 05:17 / 05:20 UTC). The files are g2-slot's (rule 0): this folder only holds the
patch and the numbers; g2-slot applies it on `claude/g2-slot`.

- Patch: `g2slot_s2d_split.patch`, `git diff 0c4561a9` of five g2-slot files; `git apply --check` passes on 0c4561a9.
- Before: `before_lsv_3.3_0c4561a9.txt` (= `docs/migration/g2-slot/results/ctrl_compare/lsv_3.3.txt` at 0c4561a9, pre-split
  top, current level_shift_5v control, 14 cases).
- After: `slot_modes_3v3_split.txt` / `.json`, run on 0c4561a9 + the patch:
  `cd scripts/g2slot; G2_TIMEOUT=3000 G2_JOBS=1 python3 slot_modes.py 3.3 typical <json>` (typical, 27 C, ring 3.3 V).

## What the patch changes

| File | Change |
| --- | --- |
| `macros/slot_16/netlist/standins/pads_behavioural.spice` | `s2d_beh` = the PAD PART, pins of `gf180mcu_IOPadSingle2Diff.sym` (`DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y`): the four real `unit_r2` (A1 A2 F1 F2 as in the pad part), pad cell `s2d_pad_in` replaced by a wire (1 mOhm), Rsub 1 Ohm. The ideal amplifier, its iref diode and the 10 MOhm en_3v3 pull-down are gone (all in `s2d_slot` now). `d2s_beh` unchanged. |
| `scripts/g2slot/slot_modes.py` | includes `s2d_units`, `s2d_pd` and `s2d_slot` (its two `cap_nmos_06v0` as linear 2.1 fF/um2, the stand-in of `tb_sheets.py`); slot_16 pins `ir0 en0 en0b` -> `vbp0 x0 y0`; `XP0 ring 0 vddd 0 padin outn outp vref_s vbp0 vcm_s x0 y0 s2d_beh`; en3 / en3b read as `v(xs.en_3v3)` / `v(xs.en_3v3_b)`; `iref S2D` no longer reported (slot-internal `s2d_iref`). |
| `crit3.py`, `ramp_glitch.py`, `devv.py` | same net renames (crit3 forces `vbp0 x0 y0` instead of `ir0 en0 en0b`; ramp_glitch reads en0 / en0b inside the slot; devv flattens `s2d_slot` too). **Edited, not run.** |

## Counts

Before the patch, 0c4561a9 as committed: `slot_modes.py 3.3` -> **14 / 14 cases FAILED** (`unknown subckt ... s2d_slot`: the
deck neither includes `s2d_slot` nor matches slot_16's new pins). After: **14 / 14 cases run**.

## Before / after, 3.3 V typical (only the quantities that differ; all others identical to the printed digit)

| Case | Before (pre-split) -> after (split) |
| --- | --- |
| default, key_only, bad_key, swap, feed | I5 43.74 -> 98.17 uA; I3 0.66 -> 0.33 uA |
| mon | outp-outn +0.200 -> +0.199; vinp-vinn +0.200 -> +0.199; bus0 1.203 -> 1.205; bus1 1.004 -> 1.006; I5 43.74 -> 98.19; I3 0.66 -> 0.33 |
| ext | I5 43.74 -> 98.20; I3 0.66 -> 0.33 |
| bg_select | I5 42.08 -> 99.16; I3 0.66 -> 0.33 |
| disabled, v3_off_en1 | I5 0.00 -> 0.01 uA |
| v5_off_en1, both_off | identical |
| v3_drop_def | I5 33.99 -> 34.00 |
| v3_drop_mon | vcm 1.104 -> 1.103; pad_out-vcm -1.104 -> -1.103; bus0 / bus1 1.103 -> 1.102; I5 33.99 -> 34.00 |

Reading:
- Signal numbers (gain, swap, feed, ext, bg_select, enable states) are unchanged; `mon` moves 1 to 2 mV because the real
  folded-cascode outputs now drive the monitor path instead of the 1 kOhm ideal source.
- I5 rises by 54.4 uA (57.1 in bg_select): the S2D core now draws from the slot's 5 V, which is the 43.75 -> 98.2 uA that
  g2-slot reports for its testbenches.
- I3 falls by 0.33 uA: the old behavioural pad's 10 MOhm pull-down on en_3v3 is gone.
- The behavioural pad no longer has an ideal amplifier. The test therefore runs the real loop: pad-part units plus
  `s2d_slot`.
- Runtime is about 10 minutes per case on 4 shared cores, against seconds before.
