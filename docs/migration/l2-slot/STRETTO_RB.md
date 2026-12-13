<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `pad_ref_rb` as a real stretto, without the bypass capacitors (l2-slot, 13 Dec 2026)

Owner, 13 Dec (via the coordinator):
- "pad_ref_rb should have the huge bypass capacitors split off as separate macros. The slot router should have the
  freedom to place them where they fit, and vary aspect ratio."
- "Re-lay s2d_slot and pad_ref_rb (with separate bypass capacitors) together."

Sheets: claude/g2-slot 88f27345, merged into claude/l2-slot. It re-syncs the replica to the input pad's floor redesign:
- `bypass_rb` removed; CBR / CBM become slot-level `bypass_cap` macros (`BYPASS_CAPS.md`);
- XF = 4 x CX = 120 / 3 um nf 8 (was 40 / 2 um nf 1);
- XBNC 1 / 6 um (was 1 / 15 um);
- CB (12 x 12 um, the vcm buffer's compensation) stays in `vcm_rb`.

The style is the one settled for `oa_core_pd` / `bg_core_pd` (`STRETTO_OA.md`, `STRETTO_BG.md`):
- small transistors as ringless gate lines;
- one ring per well type where latch-up allows;
- shared ring sides and wells;
- no free columns.

The cells come from the revised l1 libraries: nmos eb731a63, pmos 2fb8efe9, passives ecd95c71. The first stretto form
with the two caps inside (86.70 x 61.58 um, 8c9205cc) is in the git history.

## 1. Result

| | phase 3 / task R | first stretto (8c9205cc), caps inside | **now** (caps outside) |
| --- | ---: | ---: | ---: |
| structure | parent + four sub-blocks | one flat block | **one flat block** |
| outline (um) | 126.06 x 93.98 | 86.70 x 61.58 | **71.32 x 46.41** |
| area (um2) | 11847.1 | 5339.0 | **3310.0** |
| cells / block | | 91.3 % | **90.8 %** (3005 um2 of cells) |
| gate area incl. CB (um2) | 2584.8 (incl. CBR, CBM) | 2572.8 (incl. CBR, CBM) | **971.8** (F now 360 um2) |
| guard rings | NMOS 9, PMOS 3 | NMOS 1, PMOS 1 + tubs | **NMOS 1 (F + BD + tree); PMOS 1 (tree mirror + tail) + the tubs' own ring on bt; single devices without any ring** |
| n-wells | 6 | 5 | **3**: tree mirror + tail + TGP; tubs (bt); capb_cb |
| Metal2 / Metal3, all levels (um2) | 568.4 / 72.9 (87) | 569.2 / 19.9 (20) | **530.6 / 20.1** (22 pieces, section 4) |

The two bypass macros at their square shapes add 1532.7 + 737.1 um2 (`bypass_cap_1296`, `bypass_cap_576`) wherever the
slot places them.

Checks (`macros/pad_ref_rb/verification/layout/RESULTS.json`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS against the sheet (`macros/pad_ref_rb/netlist/lvs/pad_ref_rb.cdl`, sub-sheets flattened by `align`;
  the undrawn dummy `bias_tree_rb.XMDTN6` left out): **match**.
- Negative test (the first MOS W doubled in the reference): **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **match**.
- Rebuild: **XOR 0**.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (41.1, 0.8; 8.3 x 13.0 um): tubs (bt) | LU.4 | 3.36 um (ok) | 9.4 % (ok) |
| n-well 3 (14.2, 1.4; 29.5 x 20.3 um): tree mirror, tail, TGP | LU.4 | 9.53 um (ok) | 3.2 % (ok) |
| substrate | LU.3 | 10.09 um (ok) | 6.1 % (ok) |

capb_cb's n-well holds no p+ diffusion, so LU.4 does not apply to it. Renders:
`macros/pad_ref_rb/layout/render/pad_ref_rb.png` and `pad_ref_rb_detail.png`.

## 2. Floorplan

```
 y 46.41 +--------+---------------------------------------+-----------------------+
         |        |                                       | BD BM + MDM           |
         |        |  F (vbnc, L 3): 4 lines of 2 x 15 um  |  (W side = F's E)     |
         | l2s_   |  closed ring; its east side serves    +-----------------------+ 34.67
         | rvcm   |  BD and the tree                      | NI NBP + MDTN7        |
         | turned | ===================================== |  (W, N sides open)    |
 y 23.99 | (RVCM  +-------------------------------+-------+------+----+-----------+ 24.82
         |  26 +  | tree mirror | tail      | tubs | TGP  | TDN SPD    |BNC |      |
         |  4 end | BP PBNC     | BT        | BA BB+------+ SPD / TGN  |    |      |
         |  stri- | MDPBN       | MDT0/1    | (bt) |      +------------+----+-+----+ 15.06
         |  pes)  | (P2 joint)  |           |      |      | capb_cb (CB)       | SF |
 y 0     +--------+-------------+-----------+------+------+--------------------+----+
         x 0    13.30         25.26       40.22  50.20                       66.64  71.32
```

- **NMOS: one ring.**
  - F keeps its closed ring. Its east side is the west side of BD (top) and of the tree under it. The tree's north
    side is BD's south side.
  - The post step closes the gaps between the bars (0.56 um at most).
  - F is drawn as 8 islands of 15 um (CX's fingers) on 4 gate lines `vbnc`, 36.68 x 22.42 um. That is the PMOS row's
    footprint (36.90 x 22.52), so the middle column is F over the PMOS row.
- **Single devices** are gate lines with every ring side off:
  - TDN, SPD (vcm), SPD (vref) on one en_b line, TGN on an en line above it;
  - BNC (vbnc, 1 / 6 um);
  - SF (ni, L 6, two 1 um islands).

  They sit on the tree's south side and beside capb_cb's tap strip (LU.3 10.09 um).
- **PMOS: one ring, plus the tubs.**
  - `pmos_tree_mirror` (east side open) and `pmos_vcm_tail` (west side open) abut: this is the P2 joint, one gate line
    vbp, one n-well, one ring.
  - `pmos_rb_tubs` keeps its own n-well on bt, 1.70 um from the tail's. The join step's `nwell_keep` keeps the n-well
    closing off that gap.
  - TGP (ringless, made PMOS) sits above the tubs, its n-well 1.71 um above theirs, merged into the tail's (LU.4 9.53 um).
- **The resistor** `l2s_rvcm` is turned by 90 degrees (stripes horizontal), so it runs the full height on the west
  edge. Its Metal2 is free, and the router reaches its pins over it.
- **capb_cb:** its n-well is 1.95 um from the tubs' n-well (NW.2b_MV 1.7). The join step keeps out of it, and
  `implant_seam` closes the p+ gaps where it abuts.

**What sets the outline:**
- The height is l2s_rvcm turned (46.20 um). The middle column (22.52 + 22.42 = 44.94) and the east column (15.06 +
  9.76 + 9.85 + 11.74 = 46.41) fit within it, the east column exactly.
- The width is l2s_rvcm + the PMOS row + capb_cb with SF beside it (13.30 + 36.90 + 21.12).
- Cells fill 90.8 % of the block.

**Ports and slot:**
- The ports (`vdd vss iref ivcm vcm vref en en_b`) are on the bottom edge, on Metal2, x 4.6 to 64.8.
- No joint with another block remains (the P2 joint is inside).
- `slot_16` still places the old parent; the slot pass places this block and the two `bypass_cap` macros.

## 3. Cells

| Cell | From | Size (um) | Devices (sheet) |
| --- | --- | --- | --- |
| `prs_tmir` | l1-pmos-arrays 2fb8efe9 `pmos_tree_mirror.gds` | 11.96 x 22.52 | XBP, XPBNC, XMDPBN (`bias_tree_rb`) |
| `prs_tail` | 2fb8efe9 `pmos_vcm_tail.gds` | 14.96 x 22.52 | XBT, XMDT0, XMDT1 (`vcm_rb`) |
| `prs_tubs` | 2fb8efe9 `pmos_rb_tubs.gds` | 9.98 x 14.74 | XBA, XBB (`vcm_rb`) |
| `prs_tgp` | l1-nmos-arrays eb731a63 `LineArray`, one line, no ring, made PMOS | 3.32 x 4.48 | XTGP |
| `prs_fold` | eb731a63 `LineArray`: 4 lines `vbnc`, L 3, of 2 x 15 um, closed ring | 36.68 x 22.42 | XF (`vref_s2d_rb`) |
| `prs_bd` | eb731a63 `nmirror_bd_slot_line(ring W off)` | 20.90 x 11.74 | XBD, XBM, XMDM (`vcm_rb`) |
| `prs_tree` | eb731a63 `nmirror_tree_rb` (second review of 9 Dec), ring W, N off | 16.78 x 9.85 | XNI, XNBP, XMDTN7 (`bias_tree_rb`); XMDTN6 not drawn (owner, 9 Dec: one end dummy per side, the one with the matching width) |
| `prs_sf` | eb731a63 `LineArray`, no ring | 4.68 x 9.48 | XSF (`vref_s2d_rb`) |
| `prs_sw` | eb731a63 `LineArray`, two lines, no ring | 7.02 x 9.76 | XTDN, XTGN (`bias_tree_rb`), XSPD (`vcm_rb`), XSPD (`vref_s2d_rb`) |
| `prs_bnc` | eb731a63 `LineArray`, no ring | 3.32 x 8.82 | XBNC (`bias_tree_rb`) |
| `prs_ccb` | l1-passives ecd95c71 `capb_cb` | 16.44 x 15.06 | XCB (`vcm_rb`) |
| `prs_rvcm` | l2-slot b7ad4fa8 `l2s_rvcm`, turned by 90 degrees | 13.30 x 46.20 | XRVCM_0..25, XDRV0..3 (`vcm_rb`). l1-passives' `rvcm` at ecd95c71 has 27 stripes (the sheet has 26), so it is not used |

The four sub-block definitions in `p3block.py` and their old layouts in `macros/pad_ref_rb/<sub-block>/layout/` are
unused. `bypass_rb`'s layout there belongs to a sheet that no longer exists. They can be removed once the owner accepts
this form.

## 4. Metal3

The router weighs Metal3 at 300 times Metal2 and offers Metal3 pin accesses only to pins with no Metal1 / Metal2
access. What remains is 22 short pieces, 20.1 um2 drawn (router per-net total 19.9 um2; Metal2 routed 327.1 um2).

| Where | Nets (router um2) | Why |
| --- | --- | --- |
| two-line switch cell `prs_sw` | en 2.72, iref 1.60, vcm 1.52, and part of vref / en_b / ni | pins between the cell's own buses with no Metal1 / Metal2 access (router `m3_access`: SW.en, SW.iref, SW.vcm, SW.vref), and their exits |
| `prs_tgp`, `prs_sf` | en_b, ni, vref (part) | the same (TG.en_b, TG.ni, SF.ni, SF.vref) |
| `prs_fold` | vdd 1.72, vbnc 2.11 | the cell's end pins on its Metal2 bus stacks (FO.vdd, FO.vbnc) |
| tree, BD, tubs | vbp 1.29, bd 1.24, bt 0.62 | the tree's vbp pin (TR.vbp); crossings of BD's and the tubs' buses where Metal1 and Metal2 are both taken |

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch               # pinned cells -> scripts/l2_slot/.cache/p3 (+ check library)
git show HEAD:macros/pad_ref_rb/layout/pad_ref_rb.gds > /tmp/pad_ref_rb_ref.gds
python3 scripts/l2_slot/p3block.py . pad_ref_rb all    # generate (stretto_rb), place, route, join; then every check
python3 scripts/l2_slot/xor_gds.py /tmp/pad_ref_rb_ref.gds macros/pad_ref_rb/layout/pad_ref_rb.gds pad_ref_rb
python3 scripts/l2_slot/bypass_cap.py check bypass_cap_1296   # the two bypass macros (BYPASS_CAPS.md)
python3 scripts/l2_slot/bypass_cap.py check bypass_cap_576
```

`p3block.py . pad_ref_rb all` prints one line, then the latch-up table:
`KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match; 71.32 x 46.41 um; Metal3 shapes 22`.
The XOR prints `XOR 0`. Placement alone (no routing): `python3 scripts/l2_slot/stretto_rb.py <dir>/prs_place.gds`
(`sak-drc.sh` takes the top cell from the file name). Tools: KLayout, Magic, netgen and `sak-drc.sh` with `gf180mcuD`
(IIC-OSIC-TOOLS).

## 6. Not done here / open

- `slot_16` still places the old `pad_ref_rb`. The slot pass places this block and the `bypass_cap` macros (shape
  chosen there; on hold until the coordinator or the owner says so).
- Back-annotation: `BACKANNOTATION.md` section 8. The schematics are not edited.
- `s2d_slot` (the other half of "re-lay together") is in progress.
