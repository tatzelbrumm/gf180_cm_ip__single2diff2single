<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Input pad cell `gf180mcu_IOPadSingle2Diff` with all six DDA units (l2-slot, 13 Dec 2026)

Owner, 13 Dec (all via the coordinator):
- "the PAD CELL holds all 6 DDA input pairs (M1 / M2 / A1 / A2 / F1 / F2)";
- the slot side deals with the input pad cell: this session owns the pad cell (`macros/gf180mcu_IOPadSingle2Diff/pad75`)
  and the strip `s2d_slot` (`STRETTO_S2D.md`), both on claude/l2-slot ("keep at it");
- l1-passives' thin-dummy cells (claude/l1-passives b8244125: dummy stripes are floating 0.2 um poly, not devices);
- the sheets of record are l2-input-pad's split sheets at claude/l2-input-pad 5e599e47, read at that commit;
- l2-input-pad's review of the first build (733e1d4e), relayed by the coordinator:
  - ISOSUB over the degeneration resistors;
  - the free device zone D0' (x 2.5 .. 39.75) with the narrow cells;
  - rtie_pair's pins taken from the cell;
  - the pad checks.

Acceptance: the coordinator's clean rerun.

Built by:
- `scripts/l2_slot/stretto_pad.py`: cells, placement, post step, pad checks;
- `scripts/l2_slot/p3block.py`, block `gf180mcu_IOPadSingle2Diff`: references, routing, checks.

Output: `macros/gf180mcu_IOPadSingle2Diff/pad75/`.

History: the first build (733e1d4e, released wide cells) and the thin-dummy rebuild (db20c46f) are in the git history.
l2-input-pad's own pad cells (the 3 Dec pad part `.../layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz`, and 0a35f1bd)
are not used.

## 1. Result

| | previous pad part (l2-input-pad, 3 Dec) | **now** |
| --- | --- | --- |
| outline | 75 x 350 um | **75 x 350 um** (unchanged) |
| DDA units in the pad cell | 4 (A1 A2 F1 F2, `pmos_unit_array4_g53`, `deg_r4_ab`) | **6** (A1 A2 F1 F2 M1 M2: `pmos_dda_tails6_narrow`, `pmos_dda_pairs6_narrow`, `deg_r6_slim` with thin dummies) |
| devices in the free zone D0' (x 2.5 .. 39.75) | yes | **yes** (x 2.5 .. 39.5) |
| DVSS / VSS | separate (ISOSUB) | **separate** (ISOSUB over `deg_r6_slim`) |
| core-edge pins | 7 | **9** (xc, yc new) |
| wiring | Metal1 / Metal2 | **Metal1 / Metal2** (94.0 / 573.1 um2 routed), no Metal3 |

Checks (`macros/gf180mcu_IOPadSingle2Diff/pad75/verification/layout/RESULTS.json` and `.../verification/pad_checks/`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS: **match**, with the deck's port check on (VDD left out of the KLayout port list, section 4).
- Negative test: **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **"Circuits match uniquely"**. The whole pad is included, the pin lists are equal, and
  DVSS and VSS are separate nets.
- Pad contact check (`check_pad_contacts.py`, ana internal): **PASS**. The 21 named nets of the pad keep their
  contacts; ng0..7 sit on one net and pg0..7 on another.
- PDK cell names (`check_pdk_cells.py`): **SAME** (16 common cells).
- Harness fork's `pad_edge_check.py --pins` (tatzelbrumm/gf180mcu_ocd_chipalooza, wide-custom-pads-cm ba94c12):
  **EDGE_SUMMARY ok**. Its two EDGE_WARN lines are the pad's own Metal2 edge shapes, the same as on l2-input-pad's
  pad part.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well (3.0, 262.5; 35.7 x 43.4 um): the twelve tails | LU.4 | 9.53 um (ok) | 3.3 % (ok) |
| n-wells (4.6 x 12.1 um each): the twelve input tubs | LU.4 | 10.52 um (ok) | 3.9 % (ok) |
| n-well (44.6, 280.1): the pad's own | LU.4 | 0.84 um (ok) | - |
| substrate | LU.3 | 0.84 um (ok) | - |

The pad's clamps (Latchup_MK) are reported apart (IO.1 to IO.4, not checked), as in the previous pad part.

Renders: `macros/gf180mcu_IOPadSingle2Diff/pad75/layout/render/gf180mcu_IOPadSingle2Diff.png` and `_detail.png`
(y 205 .. 350).

## 2. Floorplan (pad-local um; core edge y 350)

```
 y 350 +--- core edge: vbp outn outp y x vref yc xc vcm (Metal2) -----------------------------------+
       |  fan-out channel (Metal1 / Metal2)                                                          |
 338.9 +-----------------------------------------+                                                  |
       |  pmos_dda_pairs6_narrow: 2 rows x 6 tubs |   free                                           |
       |  (u2 u3 u0 u1 u4 u5 = F2 F1 A1 A2 M1 M2) |                                       ana pin    |
 311.2 +-----------------------------------------+    pad: resistors, CDM diodes (x 41.9 .. 72)      |
       |  pmos_dda_tails6_narrow (vbp on the left)|                                                  |
 261.7 +-----------------------------------------+   DVDD tap                                       |
 256.7 +-----------------------------------------+                                                  |
       |  deg_r6_slim under ISOSUB (12 pins on top)|   DVSS tap      PAD riser    rtie_pair, taps    |
 213.0 +-----------------------------------------+                                                  |
       |  clamp gate ties ng / pg (Metal1 bars, Metal2 combs)                                       |
 205   +--- pad clamps -----------------------------------------------------------------------------+
       x 0  2.5                              39.5                                                  75
```

- **Free device zone D0'.** All three cells stand at x 2.5 inside g1-pad-devices' free device zone (x 2.5 .. 39.75).
  It keeps devices 2 um from the side edges for the abutting neighbour pads, which a cell-only DRC cannot see.
  - Device layers span x 2.5 .. 39.5: Dualgate 2.5 .. 39.5, n-wells 2.95 .. 39.05, COMP 2.7 .. 38.89.
  - The narrow cells' rule: a neighbouring n-well on another potential stays 1.25 (pairs) / 1.20 (tails) um outside
    their W / E outline sides. The pad's n-wells at x 41.93 are 2.4 / 2.7 um away.
- **Column, bottom to top: deg_r6_slim, tails6_narrow, pairs6_narrow.** deg_r6_slim has all twelve pins on its top
  edge and a fan of Metal2 bars under them, with resistor heads at 1.4 um pitch: no vertical track crosses it. With it
  at the bottom its pins face the tails, and each sa / sb net runs up through the tails' free Metal2 columns to the
  pairs. (In the first try, tails - deg - pairs, routing failed on every attempt.)
- **ISOSUB (23/5) over deg_r6_slim's outline.** Its p+ body tap is DVSS; without the box it sits on the VSS substrate
  and both extractions merge DVSS into VSS, so LVS could not see a DVSS - VSS metal short. With the box, KLayout and
  Magic both keep DVSS and VSS apart. The pad keeps its own DVSS devices in ISOSUB too: its clamp area up to y 207.7
  and its CDM block.
- **vbp** leaves the tails' vbp pin (left edge) and runs straight up the left side to the core edge at pad x 2.45.
  - That puts the strip's vbp pin at strip y 72.555, in what was the old strip's vdd rail band (y 72.4 .. 75).
  - Choice: keep it. The strip (`STRETTO_S2D.md`) has no supply rails: vdd and vss are routed nets to east pins (vdd
    at strip y 55.65), so nothing occupies that band.
- **ana** comes from the pad's ana pin (57.08, 309.6) to the A1 / A2 gates.
- **rtie_pair** (the clamp gate ties RN / RP, b8244125, 5.20 x 8.73) right of the PAD riser at (61, 214). Its pins
  come from the cell's own labels; nothing is hard-coded.
- **Clamp gate ties** as in l2-input-pad's pad75: Metal2 combs over the NMOS stub groups, one Metal1 bar ng, one
  Metal1 bar pg over the PMOS stub straps. Their labels are router pins, joined to rtie_pair's ng / pg.
- **Supplies.** The pad's rails (Metal3 to Metal5, full width, y 198 .. 348.4) are reached through Via2 taps under the
  rail of the net: DVDD (44.0, 263.6), (59.5, 225.0); DVSS (44.0, 240.0), (59.5, 231.0); VSS (59.5, 247.0). Each tap
  keeps >= 0.5 um from the pad's own Via2 and >= 0.35 um from its Metal2.
- **Bodies.** Tails DVDD; deg_r6_slim body DVSS (its own substrate region); rtie_pair body VSS; each input tub on its
  unit's source.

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

The pins are fixed in `stretto_pad.PINS`. Each port window (`CORE`) holds just that routing track, so every rebuild
keeps the list (first routed in 733e1d4e; unchanged since). The strip (`stretto_s2d.PAD_X`) takes these positions. The
pad cell's other ports are DVDD, DVSS, VDD, VSS and pad (the pad's own labels, copied to the top level).

## 4. Reference and LVS

`macros/gf180mcu_IOPadSingle2Diff/pad75/netlist/lvs/gf180mcu_IOPadSingle2Diff.{cdl,spice}`, written from:
- the sheets of record, read at claude/l2-input-pad 5e599e47 (`p3block` reads `<commit>:<path>`; the branch is not
  merged):
  - `gf180mcu_IOPadSingle2Diff.spice` (pad part: s2d_pad_in, A1 A2 F1 F2 M1 M2; ports DVDD DVSS VDD VSS pad outn outp
    vref vbp vcm x y xc yc);
  - `s2d_pad_in.spice`;
  - `s2d_units.spice` (unit_r2);
- `macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice` (the pad; the cdm_right variant moves the
  resistor-diode block, not its devices).

Device-by-device comparison with this session's earlier reference (db20c46f, built from the older sheets with M1 / M2
added by hand):
- every device and every net is the same;
- the one difference resolved: DVSS is now a net of its own (ISOSUB) instead of being joined into VSS. That is what
  the sheets say.

Against the sheets (`BACKANNOTATION.md` section 10):
- Rsub (DVSS - VSS through the substrate, `lvs_ignore` on the sheet) is left out.
- The drawn tails6_narrow end dummies are added (W 16 u L 4 u, gate vbp, on DVDD).
- deg_r6_slim's and rtie_pair's dummy stripes are floating poly, not devices.
- The pad's four CDM diodes (2 x n+/p-sub to DVSS, 2 x p+/n-well to DVDD, 20 x 1 um) are written as cards. The sheet
  reader skips D cards.

**KLayout.**
- The PDK deck does not extract the pad's ESD FETs (`nfet_06v0_dss`, `pfet_06v0_dss`) or its n+/p-sub diodes. Its
  reference leaves them out (`p3block` `kl_drop`); the `.cdl` header says so.
- The deck's port check (`flag_missing_ports`) runs. Only VDD is left out of the KLayout port list (`kl_ports=("VDD",)`):
  it is a port without devices, which KLayout purges.

**netgen** compares everything: the pad's ESD FETs with their d_sab / s_sab, and the full pin list including VDD.

## 5. Flow changes (all opt-in or proven neutral)

- **`p3block.py`:**
  - netlist entries `<commit>:<path>`: a sheet read at a pinned commit of another branch;
  - `card()`: a call to a sub-sheet drops the node of a port a join merged away (no block uses that join any more);
  - `kl_drop`;
  - `kl_ports`: True, False, or a tuple of exempted top ports;
  - d_sab / s_sab on `*_dss` cards, and m on FET cards;
  - `needed()` skips dropped instances.

  Every other block's reference is unchanged; each was regenerated and compared.
- **`s16_core.py` `outline()`:** a cell without a top-level outline takes its subcells' outline before its bounding
  box. The pad wrapper's metal must not count as a placement box. `oa_core_pd`, `bg_core_pd` and `pad_ref_rb` rebuild
  with XOR 0.
- **`stretto_pad.close_notches`:** a router wire ending on an off-grid pin stub of the tails can leave a 0.19 x 0.01 um
  Metal2 notch (M2.2a). The post step fills every gap below the space rule whose fill touches a single shape (never a
  bridge) and is at most 1 um. Two fills on Metal2.
- **`stretto_pad.py checks <fork>`:** the three pad checks, with reports in `pad75/verification/pad_checks/`.

## 6. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives claude/l2-input-pad
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch
git show HEAD:macros/gf180mcu_IOPadSingle2Diff/pad75/layout/gf180mcu_IOPadSingle2Diff.gds > /tmp/pad75_ref.gds
python3 scripts/l2_slot/p3block.py . gf180mcu_IOPadSingle2Diff all
python3 scripts/l2_slot/xor_gds.py /tmp/pad75_ref.gds macros/gf180mcu_IOPadSingle2Diff/pad75/layout/gf180mcu_IOPadSingle2Diff.gds gf180mcu_IOPadSingle2Diff
git clone --depth 1 --branch wide-custom-pads-cm https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza <fork>
python3 scripts/l2_slot/stretto_pad.py checks <fork>
```

The fetch needs 52fd4122 (l1-pmos-arrays), b8244125 (l1-passives) and 5e599e47 (l2-input-pad).

`p3block.py ... all` prints one line, then the latch-up table:

```
KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match; 75.0 x 350.0 um; Metal3 shapes 0
```

The XOR prints `XOR 0`. The checks print `CONTACT CHECK: PASS`, `PDK CELLS: SAME (16 common cells)` and
`EDGE_SUMMARY gf180mcu_IOPadSingle2Diff ok`. Placement alone: `python3 scripts/l2_slot/stretto_pad.py
<dir>/s2p_place.gds`.

## 7. Not done here / open

- PEX of ana against outp / outn / vcm (coordinator: later).
- The handoff package (`handoff/gf180_cm_slot16/pads/`) and slot_16 are not updated (no slot pass). The slot step
  needs xc / yc in the top netlist and in slot_16's XS2D (l2-input-pad's note in 5e599e47).
