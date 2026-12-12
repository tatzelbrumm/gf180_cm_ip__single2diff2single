# l1-nmos-arrays rework of 9 Dec: what it means for l2-slot's blocks (data only, no layout)

Owner, 9 Dec, relayed by l1-nmos-arrays: "ok looks good enough. tell the l2 agents and the coordinator to update their
data but not to start their layout quite yet." This note is that data update. **No block has been rebuilt and the lock
table (`scripts/l2_slot/p3prims.py`) is unchanged.** Every delivered block still uses the cells it was checked with.

Released state: `claude/l1-nmos-arrays` @ `ce250b0a` (then eb731a63: `oa_nsmall_slot` and `nsw_rb_slot` retired). l1-nmos-arrays' cells for l2-slot are now `bg_npair_slot`, `oa_npair_slot`, `oa_triode_slot`, `nmirror_bd_slot`, `nfold_rb_slot`, and `nmirror_tree_rb` or `nmirror_rb_slot` (owner's call). Compared with the locked commits by reading both GDS files (outline:
PR boundary 0/0, else the bounding box; pins: Metal1 / Metal2 labels and the polygon under each) and both `_klayout.cdl`
netlists.

## 1. The cells my blocks use

| Cell | Block | Locked at | Outline locked → released (µm) | Devices (cdl) | Pins |
| --- | --- | --- | --- | --- | --- |
| `oa_npair_slot` | `oa_core_pd` | `163a80d9` | 56.92 x 16.10 → 56.92 x **15.44** | identical | **moved**: Metal2 buses end at the landings (d10 x 3.31..54.28, vnc 1.17..55.06, vres 3.31..55.84); rows shifted (d10 y 5.57 → 4.91 and 14.17 → 13.51; vnc 6.23 → 5.57 and 14.83 → 14.17; vres 10.53 → 9.87); the two Metal2 `vss` lines (y 4.91, 9.87) become one (y 9.21); subckt port order now `d10 vnc vres vss` (was `vss d10 vnc vres`) |
| `oa_triode_slot` | `oa_core_pd` | `89ed17e7` | 12.28 x 23.24, unchanged | identical | **moved**: vbr x 1.37..10.91, vres x 4.95..7.33 (were full width) |
| `bg_npair_slot` | `bg_core_pd` | `163a80d9` | 28.28 x 17.32, unchanged | identical | **moved**: ea 3.55..24.73, eb 8.95..19.33, g 1.37..26.91, vpc 8.95..19.33 |
| `nmirror_bd_slot` | `vcm_rb` | `163a80d9` | 21.88 x 11.74, unchanged | identical | **moved**: bd 1.37..20.51, vcm 7.35..14.53 |
| `nfold_rb_slot` | `vref_s2d_rb` | `163a80d9` | 43.88 x 6.84, unchanged | identical | **moved**: vbnc 1.17..42.71, vdd and vref 1.95..41.93 |
| `nmirror_tree_rb` | `bias_tree_rb` | `6a567e6a` | 20.28 x 10.53 → **17.56** x 10.53 | dummy W 4.4u → 2.4u (MDTN6 not drawn) | **moved**: ni 1.17..16.39, vbp 6.63..10.93 |

So none of the six is a drop-in replacement, although five keep their outline: every Metal2 pin bus now stops short of
the cell edge, and my blocks' routes land on the edge pins (`x ≈ 0.34` and `W - 0.34`). Adopting the cells means
re-routing each block's connections to the new landings (the owner allows pins anywhere, also inside a primitive), then
the full check set per block (KLayout DRC / LVS, negative test, Magic DRC, netgen, LU, PNG) and the parents
(`pad_ref_rb`, slot).

## 2. Sheet actions, to land together with the layout

| Sheet | Action | Why not now |
| --- | --- | --- |
| `macros/pad_ref_rb/netlist/source/pad_ref_rb.spice` (+ `.sch`) | delete `XMDTN6` (`W=2u L=6u nf=2`); `XMDTN7` (2.4u) stays | the current `bias_tree_rb` / `pad_ref_rb` layout still draws MDTN6; removing it from the sheet alone would break their LVS |
| all sheets with these cells | l1-nmos-arrays' rework note says a device of n fingers in a gate line becomes `m = n` islands on the sheet; the six cells' device lines are unchanged in the cdl, so check this at adoption | — |

## 3. Cells in the release that do not touch my blocks

My blocks already place these devices as my own single transistors (`l2s_n_*`, `l2s_tsn`), so the break-ups the owner
asked for are done on my side:

- `bg_nsmall_slot` (retired): MS2, SKS, MS3 are `l2s_n_w10l1`, `l2s_n_w1l1`, `l2s_n_w0p5l2` in `bg_core_pd`.
- `oa_nsmall_slot` (retired, owner 9 Dec; `claude/l1-nmos-arrays` eb731a63): `oa_core_pd` places MC10, MS2, SKS, MS3
  as singles.
- `nsw_rb_slot` (retired, owner 9 Dec; eb731a63): TGN, TDN (`bias_tree_rb`) and the two SPD (`vref_s2d_rb`, `vcm_rb`)
  are already single `l2s_n_w1l1`.
- `nmirror_tree_slot`: not used by l2-slot.

## 4. Open choice for the owner

`nmirror_rb_slot` is back (19.88 x 11.19; NI 6u, NBP 2.4u and SF (`vref`, 2 x 1.0 / 6, at the array ends), dummies 2 x 1.0, all L 6u). It
would merge `vref_s2d_rb`'s SF (now my `l2s_n_w2l6nf2`) into `bias_tree_rb`'s mirror. Whether the slot uses it or
`nmirror_tree_rb` + a separate SF is the owner's call (l1-nmos-arrays, 9 Dec).

## 5. Other l1 sessions (status only)

- l1-pmos-arrays: reworking at the owner's request, not released; no action.
- l1-passives: owner review pushed on `claude/l1-passives` @ `3843234e` (pnp8 25.28², bg_res 106.60 x 16.59 with one
  dummy per end, rvcm 44.80 x 14.49). Not compared here; it touches `bg_core_pd` (pnp8, bg_res; sheet: bg_res dummies
  4 → 2) and `vcm_rb` (rvcm).
- Owner, via both: pins on long Metal2 lines are only suggestions; l2 may move them anywhere and drop full-width buses.
