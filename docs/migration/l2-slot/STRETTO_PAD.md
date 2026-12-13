<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Input pad cell `gf180mcu_IOPadSingle2Diff` with all six DDA units (l2-slot, 13 Dec 2026)

Owner, 13 Dec (via the coordinator): "the PAD CELL holds all 6 DDA input pairs (M1 / M2 / A1 / A2 / F1 / F2)". The
pad cell and its pad75 LVS netlist are this session's to redesign; the strip `s2d_slot` loses M1 / M2
(`STRETTO_S2D.md`), and the west pin interface changes accordingly. Acceptance: the coordinator's clean rerun.

Owner, 13 Dec (via the coordinator): this pad cell is kept ("keep at it"); rebuilt with l1-passives' thin-dummy cells
(claude/l1-passives b8244125: deg_r6_ab 36.00 x 43.65, rtie_pair 5.20 x 8.73, dummy stripes floating 0.2 um poly, not
devices), the dummy resistor devices dropped from the reference, the core-edge pin list unchanged. The first build
(733e1d4e, ecd95c71 cells) is in the git history. l2-input-pad edits the split sheets; the coordinator compares them
with this reference.

Built by `scripts/l2_slot/stretto_pad.py` (cells, placement, post step) and `scripts/l2_slot/p3block.py` (block
`gf180mcu_IOPadSingle2Diff`: references, routing, checks). Output: `macros/gf180mcu_IOPadSingle2Diff/pad75/`. The
previous pad part (l2-input-pad, `macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz`,
four units) is that session's file and is not touched.

## 1. Result

| | previous pad part (l2-input-pad, 3 Dec) | **now** |
| --- | --- | --- |
| outline | 75 x 350 um | **75 x 350 um** (unchanged) |
| DDA units in the pad cell | 4 (A1 A2 F1 F2, `pmos_unit_array4_g53`, `deg_r4_ab`) | **6** (A1 A2 F1 F2 M1 M2: `pmos_dda_tails6`, `pmos_dda_pairs6`, `deg_r6_ab` with thin dummies) |
| core-edge pins | 7 | **9** (xc, yc new) |
| wiring | Metal1 / Metal2 | **Metal1 / Metal2** (91.4 / 552.5 um2 routed), no Metal3 |

Checks (`macros/gf180mcu_IOPadSingle2Diff/pad75/verification/layout/RESULTS.json`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS: **match**, with the deck's port check off (section 4).
- Negative test: **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **"Circuits match uniquely"**, whole pad included, pin lists equal.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well (1.7, 263.1; 38.4 x 40.9 um): the twelve tails | LU.4 | 9.53 um (ok) | 3.2 % (ok) |
| n-wells (5.2 x 12.6 um each): the twelve input tubs | LU.4 | 1.84 um (ok) | 15.5 % (ok) |
| n-well (44.6, 280.1): the pad's own | LU.4 | 0.84 um (ok) | - |
| substrate | LU.3 | 0.84 um (ok) | - |

The pad's clamps (Latchup_MK) are reported apart (IO.1 to IO.4, not checked), as in the previous pad part.

Renders: `macros/gf180mcu_IOPadSingle2Diff/pad75/layout/render/gf180mcu_IOPadSingle2Diff.png` and `_detail.png`
(y 205 .. 350).

## 2. Floorplan (pad-local um; core edge y 350)

```
 y 350 +--- core edge: vbp outn outp y x vref yc xc vcm (Metal2) -----------------------------------+
       |  fan-out channel (Metal1 / Metal2)                                                          |
 339.1 +-------------------------------------------+                                                |
       |  pmos_dda_pairs6: 2 rows x 6 tubs          |   free                                         |
       |  (u2 u3 u0 u1 u4 u5 = F2 F1 A1 A2 M1 M2)   |                                     ana pin    |
 310.6 +-------------------------------------------+-------- pad: resistors, CDM diodes (x 41.9 .. 72) |
       |  pmos_dda_tails6 (vbp bus on the left)     |                                                |
 262.3 +-------------------------------------------+   DVDD tap                                     |
 256.7 +-------------------------------------------+                                                |
       |  deg_r6_ab (12 pins on its top edge, 36 um)|   DVSS tap      PAD riser    rtie_pair, taps   |
 213.0 +-------------------------------------------+                                                |
       |  clamp gate ties ng / pg (Metal1 bars, Metal2 combs)                                       |
 205   +--- pad clamps -----------------------------------------------------------------------------+
       x 0                                       42.6                                           75
```

- **Column, bottom to top: deg_r6_ab, tails6, pairs6.** deg_r6_ab has all twelve pins on its top edge and a fan of
  Metal2 bars under them, with resistor heads at 1.4 um pitch: no vertical track crosses it. In the first floorplan
  (tails, deg, pairs) every sa / sb net had to pass it, and routing failed on every attempt. With deg_r6_ab at the
  bottom its pins face the tails, and each sa / sb net runs up through the tails' free Metal2 columns to the pairs.
- **Widths set the order.** The pairs (rings 39.9 um wide) do not fit between the pad's edge ring and its
  resistor-diode block (x 2.5 .. 41.8) and stand above it (y >= 310.6). The tails fit there only shifted left:
  - x 0.80: Dualgate 0.33 um from the pad's edge guard ring (COMP x 0 .. 0.47; DV.3 0.24);
  - n-well 1.85 um from the pad's n-wells at x 41.93 (y 266.6 .. 309.7).
- **The pairs** keep their tubs 1.7 um above the pad's n-well top (309.73) and their Metal2 0.55 um above the pad's
  Metal2 (311.73).
- **vbp** leaves the tails' vbp bus on the left and runs straight up the left edge to the core edge.
- **ana** comes from the pad's ana pin (57.08, 309.6) to the A1 / A2 gates.
- **rtie_pair** (the clamp gate ties RN / RP) right of the PAD riser at (61, 214).
- **Clamp gate ties** as in l2-input-pad's pad75: Metal2 combs over the NMOS stub groups, one Metal1 bar ng, one
  Metal1 bar pg over the PMOS stub straps, both to rtie_pair.
- **Supplies.** The pad's rails (Metal3 to Metal5, full width, y 198 .. 348.4) are reached through Via2 taps under the
  rail of the net: DVDD (44.0, 263.6), (59.5, 225.0); DVSS (44.0, 240.0), (59.5, 231.0); VSS (59.5, 247.0). Each tap
  keeps >= 0.5 um from the pad's own Via2 and >= 0.35 um from its Metal2.
- **Bodies.** Tails DVDD; deg_r6_ab body DVSS; rtie_pair body VSS; each input tub on its unit's source.

## 3. Core-edge pins (Metal2, 0.40 um wide, at y 350) and the strip

| net | pad x (um) | strip y = 75.005 - pad x | pad cell devices |
| --- | ---: | ---: | --- |
| vbp | 2.45 | 72.555 | the twelve tails' gates |
| outn | 6.65 | 68.355 | F2 gp, M2 gp |
| outp | 13.65 | 61.355 | F1 gn, M1 gp |
| y | 15.75 | 59.255 | A1 A2 F1 F2 drains (MMa) |
| x | 21.35 | 53.655 | A1 A2 F1 F2 drains (MMb) |
| vref | 26.95 | 48.055 | A1 gn, A2 gn |
| yc | 34.65 | 40.355 | M1 M2 drains (MMa) |
| xc | 37.45 | 37.555 | M1 M2 drains (MMb) |
| vcm | 41.65 | 33.355 | F1 gp, F2 gn, M1 gn, M2 gn |

The pins are fixed in `stretto_pad.PINS`: each port window (`CORE`) holds just that routing track, so a rebuild keeps
the list (first routed in 733e1d4e from wider windows). The strip (`stretto_s2d.PAD_X`) takes these
positions. The pad cell's other ports: DVDD, DVSS, VDD, VSS, pad (the pad's own labels, copied to the top level).

## 4. Reference and LVS

`macros/gf180mcu_IOPadSingle2Diff/pad75/netlist/lvs/gf180mcu_IOPadSingle2Diff.{cdl,spice}`, written from:
- `gf180mcu_IOPadSingle2Diff.spice` (the pad-part sheet: s2d_pad_in, A1 A2 F1 F2);
- `s2d_pad_in.spice`, `s2d_units.spice` (unit_r2);
- `macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice` (the pad; the cdm_right variant moves the
  resistor-diode block, not its devices).

Changes against the sheets (`BACKANNOTATION.md` section 10):
- M1 / M2 of `s2d_slot.spice` moved in: `XM1 xc yc outp vcm ...`, `XM2 xc yc outn vcm ...`; xc / yc become ports.
- The drawn dummies: tails6 end dummies. deg_r6_ab's and rtie_pair's dummy stripes are floating thin poly lines
  (l1-passives b8244125), not devices, so the reference has no dummy resistors.
- Rsub (DVSS - VSS through the substrate, a simulation element) left out.
- DVSS and VSS are one net. The substrate joins them in both extractions, Magic names the net VSS, and so does the
  reference.
- The pad's four CDM diodes (2 x n+/p-sub, 2 x p+/n-well, 20 x 1 um) are written as cards. The sheet reader skips D
  cards.

**KLayout.** The PDK deck does not extract the pad's ESD FETs (`nfet_06v0_dss`, `pfet_06v0_dss`) or its n+/p-sub
diodes. Its reference leaves them out (`p3block` `kl_drop`); the header of the `.cdl` says so. The deck's port check
(`flag_missing_ports`) cannot pass on this cell:
- the substrate-joined DVSS / VSS net carries two names;
- VDD is a port without devices (KLayout purges it).

So the port check is off for this block (`kl_ports=False`). Devices, nets and pins match.

**netgen** compares everything, the pad's ESD FETs with their d_sab / s_sab included, and its pin lists match.

## 5. Flow changes (all opt-in or proven neutral)

- **`p3block.py`:**
  - `card()`: a call to a sub-sheet drops the node of a port the join merged away. Before, `Xp DVDD DVSS VDD DVSS
    pad ana s2d_pad_in` against the five-port `s2d_pad_in` shifted pad and ana. No other block's reference changes
    (regenerated and compared, all eight).
  - `kl_drop`, `kl_ports` (above).
  - d_sab / s_sab on `*_dss` cards.
  - `needed()` skips dropped instances: s2d_slot no longer writes the unused unit_r2. Only s2d_slot's reference changes.
- **`s16_core.py` `outline()`:** a cell without a top-level outline takes its subcells' outline before its bounding
  box. The pad wrapper's metal must not count as a placement box. `oa_core_pd`, `bg_core_pd` and `pad_ref_rb`
  rebuild with XOR 0.
- **`stretto_pad.close_notches`:** a router wire ending on an off-grid pin stub of the tails left a 0.19 x 0.01 um
  Metal2 notch (M2.2a, two places). The post step fills every gap below the space rule whose fill touches a single
  shape (never a bridge) and is at most 1 um. Two fills on Metal2, none on Metal1.

## 6. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch
git show HEAD:macros/gf180mcu_IOPadSingle2Diff/pad75/layout/gf180mcu_IOPadSingle2Diff.gds > /tmp/pad75_ref.gds
python3 scripts/l2_slot/p3block.py . gf180mcu_IOPadSingle2Diff all
python3 scripts/l2_slot/xor_gds.py /tmp/pad75_ref.gds macros/gf180mcu_IOPadSingle2Diff/pad75/layout/gf180mcu_IOPadSingle2Diff.gds gf180mcu_IOPadSingle2Diff
```

(fetch also `claude/l1-passives` so that b8244125 is present.)

`p3block.py ... all` prints one line, then the latch-up table:

```
KLayout DRC 0 ; LVS match (port check off); negative fails as expected; Magic DRC 0; netgen match; 75.0 x 350.0 um; Metal3 shapes 0
```

The XOR prints `XOR 0`. Placement alone: `python3 scripts/l2_slot/stretto_pad.py <dir>/s2p_place.gds`.

## 7. Not done here / open

- The harness fork's `pad_edge_check.py`, the pad contact check and PEX, which l2-input-pad ran on its pad part.
  This repository's checks are above.
- The handoff package (`handoff/gf180_cm_slot16/pads/`) and slot_16 are not updated (no slot pass).
- Dummy and finger back-annotation for the sheets: `BACKANNOTATION.md` section 10. The sheets are not edited.
