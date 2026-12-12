<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `pad_ref_rb` as a real stretto (l2-slot, 12 Dec 2026)

Owner, 12 Dec, directly: "start pad_ref_rb". The block is done in the style settled for `oa_core_pd`
(`STRETTO_OA.md`) and `bg_core_pd` (`STRETTO_BG.md`):
- small transistors as ringless gate lines;
- one ring per well type where latch-up allows;
- shared ring sides and wells;
- no free columns.

The cells come from the revised l1 libraries: nmos eb731a63, pmos 2fb8efe9, passives ecd95c71. No circuit change;
dummy / nf / m changes are back-annotated in `BACKANNOTATION.md` section 8.

`bias_dist_pd` and `slot_16` are not part of this step.

## 1. Result

| | phase 3 / task R stretto (`claude/l2-slot` before this) | **now** |
| --- | ---: | ---: |
| structure | parent with four sub-blocks (`bias_tree_rb`, `vcm_rb`, `vref_s2d_rb`, `bypass_rb`) around a routing channel | **one flat block** (one routing pass; the sub-sheets are groups in it) |
| outline (um) | 126.06 x 93.98 | **86.70 x 61.58** |
| area (um2) | 11847.1 | **5339.0** (-54.9 %) |
| cells / block | | **91.3 %** (4872 um2 of cells) |
| gate area incl. MOS caps (um2) | 2584.8 | **2572.8** (MDTN6, 12 um2, not drawn: section 3) |
| guard rings | NMOS 9 (tree, nfold, bd, and each single device: BNC, TGN, TDN, SF, two SPD); PMOS 3 (tree mirror + tail, tubs, TGP) | **NMOS 1 (nfold + bd + tree); PMOS 1 (tree mirror + tail) + the tubs' own ring on bt; single devices without any ring** |
| n-wells | 6 | **5**: tree mirror + tail + TGP; tubs (bt); three caps (their vss plate) |
| Metal2 / Metal3, all levels (um2) | 568.4 / 72.9 (87 pieces) | **569.2 / 19.9** (20 pieces, section 4) |

Checks (`macros/pad_ref_rb/verification/layout/RESULTS.json`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS against the sheet: **match**. The reference (`macros/pad_ref_rb/netlist/lvs/pad_ref_rb.cdl`) keeps the
  four sub-sheets, which the deck's `align` flattens. It leaves out the undrawn dummy `bias_tree_rb.XMDTN6`.
- Negative test (the first MOS W doubled in the reference): **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **match**.
- Rebuild: **XOR 0**. `oa_core_pd` and `bg_core_pd` also rebuild with XOR 0 after the shared `join()` change.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (27.8, 0.8; 8.3 x 13.0 um): tubs (bt) | LU.4 | 3.36 um (ok) | 9.4 % (ok) |
| n-well 2 (0.8, 1.4; 29.5 x 20.3 um): tree mirror, tail, TGP | LU.4 | 9.53 um (ok) | 3.2 % (ok) |
| substrate | LU.3 | 6.61 um (ok) | 13.9 % (ok) |

The caps' n-wells hold no p+ diffusion, so LU.4 does not apply to them. Renders:
`macros/pad_ref_rb/layout/render/pad_ref_rb.png` and `pad_ref_rb_detail.png`.

## 2. Floorplan

```
 y 61.58 +-------------------------------+---------------------------+----------------+
         |                               |                           | CB  capb_cb    |
         |                               |                           |  (12 x 12)     |
         |  CBR  capb_vref (36 x 36)     |  CBM  capb_vcm (24 x 24)  +----------------+ 45.76
         |                               |                           | TDN SPD SPD    |
         |                               |                           | TGN (no ring)  |
         |                               |                           +----------------+ 36.00
         |                               +----+----------------------+ BNC (no ring)  | 32.68
         |                               | SF |  BD BM + MDM         | NI NBP + MDTN7 |
 y 22.52 +--------+---------+------+-----+----+======================+================+
         | tree   | tail    | tubs | TGP (no ring)   nfold: F, one 40 um island (vbnc) |
         | mirror | BT +    | BA   +----------+-------------------------------------- + 15.68
         | BP     | MDT0/1  | BB   |   l2s_rvcm: RVCM 26 stripes + 4 end stripes  |     |
         | PBNC   | (P2)    | (bt) |                                              |     |
 y 0     +--------+---------+------+----------------------------------------------+-----+
         x 0     11.96     26.92  36.90  42.82  47.00            68.88               86.70
```

- **NMOS: one ring.**
  - nfold keeps its closed ring. Its north side is the south side of BD and of the tree: their south sides are off,
    and the tree's west side is BD's east side. The post step closes the 0.56 um gaps between the bars.
  - The single devices are gate lines with every ring side off, as in `oa_core_pd` / `bg_core_pd`:
    - SF (ni, L 6, two 1 um islands) beside BD;
    - BNC (vbnc, 1 / 15 um, turned by 90 degrees), on the tree's north side;
    - TDN, SPD (vcm), SPD (vref) on one en_b line and TGN on an en line above it.

    Their bulk is the substrate, tapped by the ring and by the caps' and the resistor's tap strips (LU.3 6.61 um).
    The caps have a tap strip only at their bottom edge; with the switches at the top of column 3, the first
    placement had four DF.14_MV markers (19 um from a tap).
- **PMOS: one ring, plus the tubs.**
  - `pmos_tree_mirror` (east side open) and `pmos_vcm_tail` (west side open) abut: this is the P2 joint, now inside
    the block (one gate line vbp, one n-well, one ring).
  - `pmos_rb_tubs` keeps its own n-well on bt, 1.70 um from the tail's. The join step's n-well closing would bridge
    that 1.70 um gap, so the new `nwell_keep` keep-out stops it.
  - TGP is a ringless line made PMOS. It sits above the tubs (its n-well 1.71 um above theirs) and is merged into the
    tail's n-well (LU.4 9.53 um).
- **Caps** are unturned. Their n-well (the vss plate) starts 1.6 um above their outline, so the PMOS wells below stay
  2.45 um away. Their top-plate pins are on their top edges and are reached over the caps in Metal2.
- The router routes over the caps and the resistor: their Metal2 is 1 % and 0 % of their area.
- **Implant seams:** where a cap (p+ 0.10 inside its outline) or BD / the tree (p+ to the outline) abut, the post
  step closes the 0.10 um p+ gaps (PP.2 0.40), never inside the caps (`implant_seam`).

**What sets the outline:**
- The width is capb_vref + capb_vcm + column 3 (40.44 + 28.44 + 17.82). The bottom row (PMOS 36.90 + resistor 46.20)
  fits under it.
- The height is the bottom row (the PMOS cells' 22.52) plus capb_vref (39.06). capb_vcm with BD under it (27.06 +
  11.44) and column 3 (38.24) fit within it.
- Cells fill 91.3 % of the block; what is left are pockets of 3 to 9 um that the router uses for vias.
- Smaller only by reshaping the caps. Their model is area only, and the owner named `capb_cb` "possibly change aspect
  ratio" on 3 Dec. That would be a sheet change (c_width / c_length), so it is not done here.

**Ports and slot:**
- The ports (`vdd vss iref ivcm vcm vref en en_b`) are on the bottom edge, on Metal2, x 11 to 61.
- `slot_16` still places the old 126.06 x 93.98 parent at (8.4, 338.8). The new outline is 61.58 um high, which fits
  the gap above the input pad band (73.9 um at that position); the old 2 x 2 form did not.
- The P2 joint is now inside the block. No joint with another block remains.

## 3. Cells

| Cell | From | Size (um) | Devices (sheet) |
| --- | --- | --- | --- |
| `prs_tmir` | l1-pmos-arrays 2fb8efe9 `pmos_tree_mirror.gds` | 11.96 x 22.52 | XBP, XPBNC, XMDPBN (`bias_tree_rb`) |
| `prs_tail` | 2fb8efe9 `pmos_vcm_tail.gds` | 14.96 x 22.52 | XBT, XMDT0, XMDT1 (`vcm_rb`) |
| `prs_tubs` | 2fb8efe9 `pmos_rb_tubs.gds` | 9.98 x 14.74 | XBA, XBB (`vcm_rb`) |
| `prs_tgp` | l1-nmos-arrays eb731a63 `LineArray`, one line, no ring, made PMOS | 3.32 x 4.48 | XTGP |
| `prs_fold` | eb731a63 `nfold_rb_slot_line()` | 43.88 x 6.84 | XF (`vref_s2d_rb`) |
| `prs_bd` | eb731a63 `nmirror_bd_slot_line(ring S off)` | 21.88 x 11.44 | XBD, XBM, XMDM (`vcm_rb`) |
| `prs_tree` | eb731a63 `nmirror_tree_rb` (second review of 9 Dec), ring S, W off | 16.78 x 10.16 | XNI, XNBP, XMDTN7 (`bias_tree_rb`); XMDTN6 not drawn (owner, 9 Dec: one end dummy per side, the one with the matching width) |
| `prs_sf` | eb731a63 `LineArray`, no ring | 4.68 x 9.48 | XSF (`vref_s2d_rb`) |
| `prs_sw` | eb731a63 `LineArray`, two lines, no ring | 7.02 x 9.76 | XTDN, XTGN (`bias_tree_rb`), XSPD (`vcm_rb`), XSPD (`vref_s2d_rb`) |
| `prs_bnc` | eb731a63 `LineArray`, no ring, turned by 90 degrees | 17.82 x 3.32 | XBNC (`bias_tree_rb`) |
| `prs_cvref`, `prs_cvcm`, `prs_ccb` | l1-passives ecd95c71 `capb_vref` / `capb_vcm` / `capb_cb` | 40.44 x 39.06, 28.44 x 27.06, 16.44 x 15.06 | XCBR, XCBM (`bypass_rb`), XCB (`vcm_rb`) |
| `prs_rvcm` | l2-slot b7ad4fa8 `l2s_rvcm` | 46.20 x 13.30 | XRVCM_0..25, XDRV0..3 (`vcm_rb`). l1-passives' `rvcm` at ecd95c71 has 27 stripes (the sheet has 26), so it is not used |

Generator changes:
- `stretto_oa.join()` gained an `nwell_keep` keep-out (no n-well fill within NW.2b_MV of a well of another potential)
  and the `implant_seam` option. Both are off unless a block asks for them.
- `p3block` `drop` entries may name a sub-sheet instance (`bias_tree_rb.XMDTN6`).

The four sub-block definitions in `p3block.py` and their layouts in `macros/pad_ref_rb/<sub-block>/layout/` stay as they
were: `pad_ref_rb` no longer instantiates them. They can be removed once the flat form is accepted.

## 4. Metal3

The router weighs Metal3 at 300 times Metal2 and offers Metal3 pin accesses only to pins with no Metal1 / Metal2
access. What remains is 20 short pieces, 19.9 um2 drawn (router per-net total 19.5 um2; Metal2 routed 369.6 um2).

| Where | Nets | Metal3 (um2) | Why |
| --- | --- | ---: | --- |
| two-line switch cell `prs_sw` | en, en_b, ni, iref (2), vref, vcm | 8.6 (7 pieces) | pins between the cell's own buses with no Metal1 / Metal2 access (router `m3_access`: SW.en, SW.iref, SW.vcm, SW.vref), and their exits |
| `prs_tgp` | ni, en_b | 1.7 (2) | the same (TG.ni, TG.en_b) |
| `prs_fold` | vdd, vbnc | 2.1 (2) | the cell's end pins on its Metal2 bus stack (FO.vdd, FO.vbnc) |
| tree, BD, tail | vbp (4), vbnc (2), bd, vref (2) | 7.5 (9) | the tree's vbp pin (TR.vbp) and SF's vref pin (SF.vref); crossings of BD's buses on its west and north sides, and one at the tail's vbp pin, where Metal1 and Metal2 are both taken |

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch               # pinned cells -> scripts/l2_slot/.cache/p3 (+ check library)
git show HEAD:macros/pad_ref_rb/layout/pad_ref_rb.gds > /tmp/pad_ref_rb_ref.gds
python3 scripts/l2_slot/p3block.py . pad_ref_rb all    # generate (stretto_rb), place, route, join; then every check
python3 scripts/l2_slot/xor_gds.py /tmp/pad_ref_rb_ref.gds macros/pad_ref_rb/layout/pad_ref_rb.gds pad_ref_rb
```

`p3block.py . pad_ref_rb all` prints one line, then the latch-up table:
`KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match; 86.7 x 61.58 um; Metal3 shapes 20`.
The XOR prints `XOR 0`. Placement alone (no routing): `python3 scripts/l2_slot/stretto_rb.py <out.gds>`. Tools:
KLayout, Magic, netgen and `sak-drc.sh` with `gf180mcuD` (IIC-OSIC-TOOLS).

## 6. Not done here / open

- `slot_16` still places the old `pad_ref_rb`. The slot pass places the new outline (on hold until the coordinator
  or the owner says so).
- Back-annotation: `BACKANNOTATION.md` section 8. The schematics are not edited.
- Owner decisions that would make it smaller:
  - reshape the caps (sheet change);
  - remove the four unused sub-block layouts (no area effect, only tidiness).
