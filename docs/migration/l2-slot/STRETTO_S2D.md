<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s2d_slot` (input pad, slot part) as a real stretto (l2-slot, 13 Dec 2026)

Owner, 13 Dec (via the coordinator):
- the input pad floor redesign is approved (claude/g2-input-pad 3510adf9, merged into migration as 54a0d32e);
- "Re-lay s2d_slot and pad_ref_rb (with separate bypass capacitors) together";
- answers to the four assumptions of the first build (59ec78bc): keep the task-R strip shape; all six DDA input units
  in one block, no 4 + 2 split; `s16_core_ref.py` marked retired (done in 59ec78bc); the pad75 LVS netlist and the pad
  cell are this session's;
- then: "the PAD CELL holds all 6 DDA input pairs (M1 / M2 / A1 / A2 / F1 / F2)".

So this strip has **no DDA unit**: M1 / M2 (tails, pairs, degeneration resistors) are drawn in the pad cell
(`STRETTO_PAD.md`). The 4 + 2 version (59ec78bc, 135.925 x 75 um) is superseded. Sheets of record (coordinator, owner
13 Dec): l2-input-pad's split sheets at claude/l2-input-pad 5e599e47, read at that commit (`s2d_slot.spice` without
XM1 / XM2, ports vref / xc / yc); the reference matches them device by device, and the layout is the one of 733e1d4e
(XOR 0).

The style is the one of `oa_core_pd` / `bg_core_pd` / `pad_ref_rb` (`STRETTO_OA.md`, `STRETTO_BG.md`,
`STRETTO_RB.md`):
- small transistors as ringless gate lines;
- one ring per well type where latch-up allows;
- shared ring sides and wells;
- Metal1 / Metal2, Metal3 only where justified, listed.

Built on claude/l2-slot with origin/migration merged in, as the coordinator asked.

## 1. Result

| | previous strip (l2-input-pad 87e73f13, sizes v5) | 4 + 2 strip (59ec78bc, superseded) | **now** (no DDA unit) |
| --- | ---: | ---: | ---: |
| outline (um) | 195.00 x 75.00 | 135.925 x 75.00 | **119.585 x 75.00** |
| area (um2) | 14625.0 | 10194.4 | **8968.9** (-38.7 % against the previous strip) |
| cells / block | | 87.1 % | **79.2 %** (7100.6 um2 of cells; the free part is the substrate tap strip's column, section 2) |
| drawn gate area (um2, incl. CLP / CLN) | 2578.4 | 3303.1 | **2839.1** (M1 / M2 left) |
| n-wells | 11 | 6 | **2**: one vdd well (IP, loads, load cascodes, PMOS singles), the bias tails' well |
| NMOS rings | | 2 | **2**: sink; cascodes + tree (the tree on the cascodes' north side); single devices without any ring |
| Metal3 (um2, all levels) | 991.2 (rails) | 85.6 (87 pieces) | **67.2** (66 pieces, section 4) |

Checks (`macros/gf180mcu_IOPadSingle2Diff/s2d_slot/verification/layout/RESULTS.json`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS against the sheets: **match**. The reference is
  `macros/gf180mcu_IOPadSingle2Diff/s2d_slot/netlist/lvs/s2d_slot.cdl`, written from the sheets of record
  (5e599e47: `s2d_slot.spice`, `s2d_units.spice`, `s2d_pd.spice`) with the drawn dummies (section 3).
- Negative test: **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **match**.
- Rebuild: **XOR 0**.
- No shape outside the outline.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (96.7, 1.4; 21.0 x 20.3 um): bias tails | LU.4 | 9.36 um (ok) | 3.4 % (ok) |
| n-well 2 (70.3, 0.0; 48.5 x 74.2 um): IP, loads, load cascodes, PMOS singles | LU.4 | 14.02 um (ok) | 5.7 % (ok) |
| substrate | LU.3 | 11.30 um (ok) | 3.3 % (ok) |

Renders: `macros/gf180mcu_IOPadSingle2Diff/s2d_slot/layout/render/s2d_slot.png` and `s2d_slot_detail.png`.

## 2. Floorplan

```
 y 75 +-------------------------------------------------+----+-------------------------------------------+
      | tree (NI NBP NBPC) | TDN TPN TNN | KP1 KP2      |    | pmos_s2d_loads (LP LN D)                  |
      | (cascodes' N side) | TGN IN      | BNC          |    +-------------------------------------------+ 59.50
      +-------------------------------------------------+    | load cascodes (LPC LNC DC)                |
      | cascodes: * CX CY CY CX * / * CXC CYC CYC CXC * |    +---------------------+---------------------+ 49.52
      | / * BNK BNK *  (vbnc, L 3, 15 um islands)       | IP | substrate           | TPP TNP / BPC       |
 y 40 +-------------------------------------------------+    | tap strip           +---------------------+ 35.58
      | sink: SX 10, SY 10, SXC 6, SYC 6 fingers        |1/50| (vss, 2 x 44 um)    | capl_pair (CLP CLN) |
      | 6 / 6 um, BN 2 x 6.075 um (one column, its      |    |                     +---------------------+ 22.52
      | dummies 6.075 too), 4 vbn lines, common         |n-  |                     | pmos_s2d_bias_tails |
      | centroid (cc_grid), closed ring                 |tap |                     | (PBN PBNC BP)       |
 y 0  +-------------------------------------------------+----+---------------------+---------------------+
      x 0  1.40                                    69.97 74.47              95.83               119.585
```

- **West edge:** the pad cell's core-edge pins, on Metal2, at strip y = 75.005 - pad x (`STRETTO_PAD.md` section 3):
  vcm 33.355, xc 37.555, yc 40.355, vref 48.055, x 53.655, y 59.255, outp 61.355, outn 68.355, vbp 72.555.
  - Each pin is a pin cell (`s2s_pin`, 1.00 x 0.38 um) at its exact height. The router routes to it and keeps every
    other net off it.
  - A 1.40 um west margin keeps the cells' bus ends (the cascodes' vss Metal2 reaches their outline) away from the
    pins.
  - vcm and vref are feed-throughs to the east edge (no device in the strip); xc / yc reach the sink and cascodes.
- **East edge (positions for the slot pass):** vss 14.35, en_3v3_b 18.0 (unused port, a pin cell), vref 20.65,
  outn 40.25, en_3v3 41.65, outp 42.35, iref 44.45, vcm 49.35, vdd 55.65.
- **NMOS** (unchanged from 59ec78bc):
  - The sink keeps its closed ring. The cascodes stand on its north side with their own south bar (LU.7).
  - The tree stands on the cascodes' north side (shared bar).
  - Switches, keeper and BNC are ringless, on the cascodes' ring.
  - The sink's end dummies are 1.115 um, so that it is as wide as the cascodes.
- **PMOS:**
  - IP (1 / 50 um) stands upright 0.4 um from the NMOS column (its n-well 0.7 um from the column's ring COMP). It
    has its own n-tap bar on the east side: its well no longer joins the DDA tails' well (LU.4 was 49.6 um without).
  - Loads, load cascodes and the bias tails come from the l1 cells unchanged. IP, the loads and the load cascodes
    share one vdd well (the post step's n-well closing).
  - TPP / TNP / BPC are ringless.
  - The bias tails, capl_pair and the PMOS switches stand at the east edge: capl_pair's n+ plates keep away from IP's
    n-well.
- **Substrate tap strip** (`s2s_ptap`, 2 x 44 um, 3 x 87 contacts, vss) next to IP. The removed deg_r2 carried a
  substrate tap strip; without it the substrate's LU.7 ratio was 2.7 %. With the strip it is 3.3 %.

**What sets the outline:**
- The height is the interface (75 um).
- The length is the NMOS column (68.56 um) + IP with its tap bar (4.10) + the load column (45.12) + the west margin
  (1.40) + IP's gap (0.40).
- The input band leaves the length free.

## 3. Cells

| Cell | From | Size (um) | Devices (sheet) |
| --- | --- | --- | --- |
| `s2s_sink` | l1-nmos-arrays eb731a63 `cc_grid` + `LineArray`, 4 x 9 | 68.57 x 40.31 | XSX, XSY, XSXC, XSYC, XBN; dummies (section 3 of BACKANNOTATION) |
| `s2s_casc` | eb731a63 `LineArray`, 3 vbnc lines | 68.56 x 22.40 | XCX, XCY, XCXC, XCYC, XBNK; end dummies |
| `s2s_tree` | eb731a63 `nmirror_tree_s2d_pad` (r2), ring S off | 24.64 x 10.96 | XNI, XNBP, XNBPC; end dummies |
| `s2s_nsw` | eb731a63 `LineArray`, two lines, no ring | 7.66 x 11.08 | XTDN, XTPN, XTNN (en_b); XTGN, XIN (en_3v3) |
| `s2s_nen` | eb731a63 `nen_s2d_pad` | 28.83 x 4.68 | XKP1, XKP2 |
| `s2s_bnc` | eb731a63 `LineArray`, no ring, turned | 8.82 x 3.32 | XBNC (1 / 6 um) |
| `s2s_psw` | eb731a63 `LineArray`, two lines, no ring, made PMOS | 4.68 x 13.44 | XTPP, XTNP (en_3v3); XBPC |
| `s2s_ip` | eb731a63 `LineArray`, n-tap bar on the east side, made PMOS | 4.10 x 53.48 | XIP (1 / 50 um) |
| `s2s_loads` | 2fb8efe9 `pmos_s2d_loads.gds` | 45.12 x 15.50 | XLP, XLN, XD |
| `s2s_lcas` | 2fb8efe9 `pmos_s2d_load_cascodes.gds` | 39.12 x 9.98 | XLPC, XLNC, XDC |
| `s2s_btail` | 2fb8efe9 `pmos_s2d_bias_tails.gds` | 22.72 x 22.52 | XPBN, XPBNC, XBP |
| `s2s_capl` | ecd95c71 `capl_pair.gds` | 23.76 x 13.06 | XCLP, XCLN |
| `s2s_ptap` | `stretto_s2d.ptap_cell` | 2.00 x 44.00 | substrate tap (no device) |

Generator and flow changes:
- **Router** (`s16_core.py`): a port may have several windows (feed-throughs; nets with ports on two edges), and an
  empty port window is reported instead of crashing (59ec78bc). `outline()` takes a cell's subcell outline before its
  bounding box (for the pad cell, `STRETTO_PAD.md` section 5). `oa_core_pd`, `bg_core_pd` and `pad_ref_rb` rebuild
  with XOR 0 after both.
- **`p3block.py`:**
  - a sheet in several files;
  - `add` (drawn devices that are not on the sheet, written into both references);
  - `extra_ports` (vref, xc, yc);
  - `drop` now also keeps a dropped instance's subcircuit out of the reference (unit_r2 here).

## 4. Metal3

66 pieces, 67.2 um2 drawn (router per-net total 66.6 um2; Metal2 routed 1189.4 um2), the largest on y, yc, bnx, iref,
xc (3.8 to 5.9 um2 each).
- 27 are forced pin accesses (router `m3_access`): pins with no Metal1 / Metal2 access in the l1 arrays (sink,
  cascodes, loads, load cascodes: their bus pins are boxed in by their own Metal2) and in the ringless cells.
- The rest are crossings over the NMOS column. Nine pad pins enter its west side at fixed heights and run into it or
  across it to the PMOS column and the east edge, over 68 um of arrays whose Metal2 buses fill the channels.

The previous strip used 991 um2 of Metal3, for its supply rails.

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives claude/l2-input-pad
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch
git show HEAD:macros/gf180mcu_IOPadSingle2Diff/s2d_slot/layout/s2d_slot.gds > /tmp/s2d_slot_ref.gds
python3 scripts/l2_slot/p3block.py . s2d_slot all
python3 scripts/l2_slot/xor_gds.py /tmp/s2d_slot_ref.gds macros/gf180mcu_IOPadSingle2Diff/s2d_slot/layout/s2d_slot.gds s2d_slot
```

`p3block.py . s2d_slot all` prints one line, then the latch-up table:
`KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match; 119.585 x 75.0 um; Metal3 shapes 66`.
The XOR prints `XOR 0`. Placement alone: `python3 scripts/l2_slot/stretto_s2d.py <dir>/s2s_place.gds`.

## 6. Not done here / open

- **Supply rails.** The previous strip had vdd / vss rails along its north / south edges (Metal1 + Metal2 + Metal3,
  2.6 um) and a vdd wiring of 0.05 to 0.45 Ohm from the port to every PMOS terminal (l2-input-pad's target). This strip
  has vdd / vss as routed nets to east pins, and its supply resistance is not evaluated. To decide with the slot pass.
- `slot_16` still places the previous strip (no slot pass). The new strip's west pins follow the new pad cell; its
  east pins and length are new (section 2).
- Back-annotation: `BACKANNOTATION.md` section 9. The sheets are not edited (they are g2-input-pad's).
