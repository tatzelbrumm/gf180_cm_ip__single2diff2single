<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `oa_core_pd` as a real stretto (l2-slot, 12 Dec 2026)

Owner, 12 Dec (via the coordinator): "leave the start-up circuits as they are for this tapeout, propagate up the
revised l1 primitives and have the l2 agents redesign the block layouts of oa_core_pd and bg_core_pd. No particular
geometric constraints except compactness. ... Try not to get above metal2, metal3 is acceptable if the layout would get
substantially larger otherwise. backannotate in due time." On the 8 Dec blocks: "The current layouts are not stretto
at all. Hardly modified primitives wired together with much space in between."

This is `oa_core_pd` only. `bg_core_pd` waits for the coordinator's go; `pad_ref_rb`, `bias_dist_pd` and `slot_16` are
not part of this step.

## 1. Result

| | 8 Dec (stretto R) | now |
| --- | ---: | ---: |
| outline | 61.60 x 56.46 um | **56.92 x 48.10 um** |
| area | 3477.9 um2 | **2737.9 um2 (-21.3 %)** |
| gate area (21 devices incl. dummies, sum of W x L) | 679.0 um2 | 679.0 um2 |
| gate area / block area | 19.5 % | **24.8 %** |
| guard rings | one per primitive and per single transistor (12) | **NMOS: one ring; PMOS: one ring for mirror + singles, the start-up row's own ring in the same n-well** |
| n-wells | 7 | **1** |
| routed Metal2 / Metal3 | | 221.3 um2 / 9.0 um2 (section 4) |

Checks (`macros/oa_core_pd/verification/layout/RESULTS.json`): KLayout DRC (PDK deck) **0**; KLayout LVS **match**
(against the back-annotated sheet, `macros/oa_core_pd/netlist/lvs/oa_core_pd.cdl`); negative test (MP0's W doubled in
the reference) **fails as it must**; Magic DRC **0**; Magic extraction + netgen **match**; latch-up: n-well LU.4
9.80 um (<= 15), LU.7 9.9 %; substrate LU.3 6.27 um, LU.7 5.7 %: **0 findings**. A rebuild from the script gives
**XOR 0** against the committed GDS (`scripts/l2_slot/xor_gds.py`). Renders: `macros/oa_core_pd/layout/render/`.

## 2. Floorplan

```
 y 48.1 +------------------------------------------------------------------+
        |      l2s_su_oa: MS1A / MS1B under one 50 um gate (start-up,       |  PMOS, n-well
        |      unchanged)                                                   |
 y 40.9 +-----------------------+-----+----------+--------------------------+
        | oas_triode | oas_nvbr | ch. | oas_psing|  oas_mirror              |  PMOS: one n-well,
        | MCS MCL    | MC10 MS2 |     | P8C P2C  |  (pmos_oa_core_mirror,   |  one ring (singles
        | (vbr line, | (vbr     |     | P0C SVPG |   P0 P2 P8, dummies)     |  lean on the mirror)
        |  L 17.5)   |  line,L1)|     | (vpc     |  east side open: P1      |
        |            | SKS MS3  |     |  line)   |  joint, block edge       |
 y 15.4 +------------+----------+-----+----------+--------------------------+  NMOS: one substrate
        |      oas_npair: M10 / M11, three vnc gate lines (l1 cell)         |  region, one ring
 y 0    +------------------------------------------------------------------+
        x 0                                                           x 56.92
```

- NMOS (`vss` bulk): the l1 pair `oa_npair_slot` at the bottom with its closed ring; its north side is the tap strip
  of the band above. The triode pair (l1 `oa_triode_slot`, ring S and E sides off) and the `vbr` gate line
  `oas_nvbr` (MC10 and MS2 as 10 um islands on one L 1 um line, SKS and MS3 lying beside it; turned by 90 degrees,
  ring S side off) stand on that strip and on each other.
- PMOS (`vdd` bulk): `oas_psing` (P8C 2 x 4 um, P2C, P0C on one `vpc` line, SVPG lying beside it; ring E side off)
  leans on the mirror's west ring side. The mirror is l1's `pmos_oa_core_mirror` (2fb8efe9) unchanged; its east side
  stays open on the block's east edge, so the P1 joint with `bias_dist_pd` (one `vpg` gate line across both blocks)
  still works. The start-up row `l2s_su_oa` is the released cell ("leave the start-up circuits as they are"); its
  n-well merges with the mirror's. Its own ring stays: lowering it onto the mirror's north ring side would bring its
  n-well over the NMOS band's tap.
- The well gap between `oas_nvbr` and `oas_psing` (2.0 um) is the vertical routing channel.
- Rings of abutted cells: a generator cell with a side left off runs its other ring bars to 0.16 um inside its outline;
  the neighbour's closed side lies 0.40 um (NMOS) or 1.01 um (PMOS) inside its own. The post step
  `stretto_oa.join()` closes these short gaps (tap COMP, implant, Metal1: 4 NMOS and 2 PMOS bridges), merges the
  n-wells and draws one Dualgate over the block. The router gets the bridges as Metal1 keep-outs, so that no route
  passes through a gap the post step closes (a first build without them shorted `en` to `vdd` there; LVS caught it).

## 3. Cells

All from the revised l1 libraries, unchanged generators, pinned by commit (`scripts/l2_slot/stretto_oa.py`):

| Cell | From | Size (um) | Notes |
| --- | --- | --- | --- |
| `oas_npair` | l1-nmos-arrays eb731a63 `oa_npair_slot_line()` | 56.92 x 15.44 | identical to the released `oa_npair_slot` |
| `oas_triode` | eb731a63 `oa_triode_slot_line(ring S, E off)` | 11.30 x 22.94 | |
| `oas_nvbr` | eb731a63 `LineArray`, one `vbr` line + 2 lying devices, rotate 90 | 11.29 x 25.12 | single devices, no dummies |
| `oas_psing` | eb731a63 `LineArray`, one `vpc` line + 1 lying device, rotate 90, made PMOS | 10.61 x 16.84 | the NMOS gate-line generator has no PMOS option (it ignores `polarity`); `to_pmos()` swaps the implants and puts an n-well over the outline, the ring becoming the n+ well tap on `vdd`. The PMOS library's `gate_lines()` always adds end dummies, which singles do not have |
| `oas_mirror` | l1-pmos-arrays 2fb8efe9 `pmos_oa_core_mirror.gds` | 22.11 x 25.46 | unchanged, plus one Metal2 label `vpg_oa` on the gate strap beside the gate head (the Metal1 head label has no via room; owner: pins are suggestions) |
| `l2s_su_oa` | l2-slot b7ad4fa8 | 54.42 x 7.20 | unchanged |

## 4. Metal3

Ports end on Metal2 at the west edge (`vdd vss vpg vpc en en_b`). The router weighs Metal3 at 300 times Metal2 and
offers Metal3 pin accesses only to pins that have no Metal1 / Metal2 access, so what remains is forced: 12 short
pieces, 9.0 um2 in all (Metal2: 221.3 um2).

| Net | Metal3 (um2) | Why |
| --- | ---: | --- |
| `d10`, `vnc`, `vres` | 0.68, 0.83, 1.45 | leaving `oas_npair` northwards across its full-width Metal2 bus stack (the cell's Metal1 stubs fill the gaps); `d10`'s pin has no Metal1 / Metal2 access at all |
| `vbr` | 0.47 | `oas_psing`'s pin is boxed in by the cell's own Metal2 (Metal3 access) |
| `vss` | 2.50 | along the east end of `oas_npair` and across its buses to the port |
| `c2`, `en`, `ks`, `vpc` | 0.62, 0.62, 1.24, 0.62 | crossings in the band where Metal1 and Metal2 are both taken |

Staying on Metal2 would need channels across the pair's bus stack, i.e. a taller block.

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch               # pinned cells -> scripts/l2_slot/.cache/p3 (+ check library)
git show HEAD:macros/oa_core_pd/layout/oa_core_pd.gds > /tmp/oa_core_pd_ref.gds
python3 scripts/l2_slot/p3block.py . oa_core_pd all    # generate (stretto_oa), place, route, join; then every check
python3 scripts/l2_slot/xor_gds.py /tmp/oa_core_pd_ref.gds macros/oa_core_pd/layout/oa_core_pd.gds oa_core_pd
```

`p3block.py . oa_core_pd all` prints one line (`KLayout DRC 0; LVS match; negative fails as expected; Magic DRC 0;
netgen match; 56.92 x 48.1 um`) and the latch-up table; the XOR prints `XOR 0`. Tools: KLayout, Magic, netgen and
`sak-drc.sh` with `gf180mcuD` (IIC-OSIC-TOOLS).

## 6. Not done here / open

- `slot_16` still places the 8 Dec `oa_core_pd` outline (on hold). The P1 offset changes: the mirror now sits 15.44 um
  above the block's bottom (was 28.9), so `bias_dist_pd` goes to `oa y + 15.44 - 2.3 = oa y + 13.14` (not on the
  0.7 um grid; the slot pass decides).
- Back-annotation: `BACKANNOTATION.md` section 6 (finger islands; no device change). The schematics are not edited.
- Router changes, default off for every other block: `s16_core.PORT_LAYER` (ports on Metal2) and
  `s16_core.ACCESS_M3` (Metal3 pin access only as a fallback).
