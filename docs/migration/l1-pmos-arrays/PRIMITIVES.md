# PMOS primitives (session l1-pmos-arrays)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l1-pmos-arrays`. Generators in
`scripts/primitives/` (`pmos_draw.py` drawing core of this session, `pmos_arrays.py` PMOS cells, `pmos_build.py` build and checks).
Generated cells, reference netlists, check reports and pictures in `macros/l1_pmos_primitives/`.

Build and check everything with one command (repository root, about 35 s):

```
export USER=root
python3 -I scripts/primitives/pmos_build.py            # or: ... pmos_build.py pmos_unit_array6
```

It prints one line per cell and rewrites `macros/l1_pmos_primitives/verification/RESULTS.md`. A single cell with
other sizes: `python3 -I scripts/primitives/pmos_arrays.py unit_array --units 6 --l_tail 4 --r_gap 44 --outdir <dir>`.

All primitives: `pfet_06v0` drawn directly (COMP, Poly2, Pplus, Nplus, Nwell, Dualgate, Contact), **Metal1 and
Metal2 only** (no Via2 and above), everything inside one Dualgate box, no deep n-well. Coordinates in um.

## 1. `pmos_unit_array6` / `pmos_unit_array4`: the PMOS devices of the units `unit_r2`

What it holds, per unit `u<i>` (netlists `s2d_units.spice` of `claude/g2-input-pad`, `units.spice` of
`claude/g2-output-pad`): input pair `Ma` (gate `gp`, drain `y`, source = bulk = `sa`) and `Mb` (`gn`, `x`, `sb`),
`pfet_06v0` W 20 L 1, 2 fingers, **each in an n-well of its own on its source** (tub, with an n+ ring that is the
source contact); the split tails `Ta` (drain `sa`) and `Tb` (drain `sb`), gate `vbp`, source = bulk = `vdd`, W 20,
L 4 in both pads (coordinator's decision, 2026-12-01 17:12; until then the output pad had L 6). The degeneration resistors are **not** in this cell: a
channel is left free for the resistor array of `l1-passives` between the two halves, with the `sa` / `sb` pins of
every unit on its edges.

![pmos_unit_array6](../../../macros/l1_pmos_primitives/render/img/pmos_unit_array6.png)

Close-up, lower left of the upper half (tubs with gate strap and drain on top, the tail row below with its
horizontal gate bars, the `s` lines in Metal2 running down through the gaps between the tails to the channel):

![detail](../../../macros/l1_pmos_primitives/render/img/pmos_unit_array6_detail.png)

**Open with `l1-passives` (2026-12-01 17:35):** their `deg_r6` / `deg_r4` (branch `claude/l1-passives`) fit the
channel (43.40 x 45.29 / 32.20 x 44.09 um), but have both ends of every resistor on their top edge, while this
array has the upper sources on the channel's top edge and the lower sources on its bottom edge. Asked them for a
variant with the `b` ends on the bottom edge; otherwise this array gets a one-sided variant.

### Floorplan

One column per unit, pitch **6.94 um** (tub n-well 5.24 + n-well space 1.70), all columns drawn identically; the
upper half is mirrored to make the lower half. From top to bottom:

| Band | Content | Height, 6 units (L tail 4) | Height, 4 units (L tail 6) |
| --- | --- | --- | --- |
| (substrate ring) | off since 17:40 (`sub_ring=False`): the pad's guard structures and the integration's rings take its place; on: p+ ring, Metal1, pin `vss`, 1.0 um from the wells | 0 | 0 |
| tub row | 6 (4) tubs: 2 fingers 10 x 1 um, S D S, gate strap on the outer side, n+ ring = source | 12.56 | 12.56 |
| well space | | 1.70 | 1.70 |
| tail row | 6 (4) tails in one n-well (`vdd`), 4 horizontal fingers of 5 x L, continuous gate bars = `vbp`, a dummy (1 um wide, same L, all terminals `vdd`, gate `vbp`) at each end, n+ ring = `vdd` | 20.28 | 20.28 |
| **channel** | free, `r_gap` = 46.5 um (parameter; fits `deg_r6` / `deg_r4` of `l1-passives`, 45.29 / 44.09 um high, with 0.6 um to the n-wells) | 46.5 | 46.5 |
| mirror image of the above | | | |

Outline (cell origin at the channel centre, left edge of the outline arbitrary):

| Cell | Outline x1, y1, x2, y2 | Size | Area |
| --- | --- | --- | --- |
| `pmos_unit_array6` | -5.17, -58.29, 44.43, 58.29 | 49.60 x 116.58 | 5782 um2 (of which channel 45.5 x 46.5 = 2114) |
| `pmos_unit_array4` | -5.17, -58.29, 30.55, 58.29 | 35.72 x 116.58 | 4164 um2 (of which channel 31.6 x 46.5 = 1468) |

Free channel for the resistors (inside the `vbp` lines, Metal2 spacing kept): x -3.10 to 42.36 (6 units) /
-3.10 to 28.48 (4 units), y -23.25 to 23.25. Only Metal2 lines cross its left and right edges (`vdd`, `vbp`); nothing
else of this cell is inside it. The substrate ring surrounds the channel too.

### Pins (Metal2 unless stated; labels on 36/10, `vss` on 34/10)

| Pin | Where | x (6 units) |
| --- | --- | --- |
| gate of the upper / lower tub of column k | top / bottom edge, line 0.38 wide | 2.71 + 6.94 k |
| drain of the upper / lower tub of column k | top / bottom edge | 3.47 + 6.94 k |
| source `sa` / `sb` of column k (tub ring = tail drain) | channel edge y = +23.25 (upper) / -23.25 (lower), line end | 5.75 + 6.94 k |
| `vdd` | vertical lines over the tail rings, crossing the channel | -4.33 and 43.59 (4 units: 29.71) |
| `vbp` | vertical lines over the gate heads, crossing the channel | -3.57 and 42.83 (4 units: 28.95) |
| `vss` | substrate ring, Metal1 (only with `sub_ring=True`) | whole ring |

Which unit sits in which column and which half (`<cell>.json`, key `order`, as `[unit, flip]` per column; flip 0 =
device a (`Ma`, `Ta`) in the upper half): 6 units `u4 u2 u0 | u1 u3 u5`, 4 units `u2 u0 | u1 u3`, the left half
of the row flip 0, the right half flip 1. The full pin list with coordinates is in
`macros/l1_pmos_primitives/layout/<cell>.json` (`pins`).

### Matching

- **Unit to unit:** all columns and both halves are the same drawing (mirror in y between halves); tubs, ring
  distances, n-well edges and the Metal1 / Metal2 over every device are identical.
- **a against b inside a unit:** both in the same column, so an x gradient gives no a/b mismatch.
- **Common centroid:** units are taken in pairs `(u0, u1)`, `(u2, u3)`, `(u4, u5)` on mirror columns with opposite
  halves, so a linear y gradient cancels in the sum of each pair and every pair has its centroid at the array
  centre. Pair `(u0, u1)` is innermost. Suggested assignment, input pad: `A1, A2` = `u0, u1`, `F1, F2` = `u2, u3`,
  `M1, M2` (CMFB) = `u4, u5`; output pad: `XA, XB` = `u0, u1`, `XC1, XC2` = `u2, u3`. The DDA balances on the sum
  of all unit offsets (2u = 2(vin - vref) + sum of the four signal units' offsets), so pairwise cancellation is
  what matters.
- **Tails:** same orientation and current direction everywhere (translation within a row, the 4 fingers are
  symmetric S D S D S), continuous poly gate bars (no gate contacts between tails), a narrow dummy at both row ends
  at the regular tail-to-tail distance.
- **No routing over channels:** the `s` lines run in the gaps between tails; the `g` / `d` lines leave each tub
  over its own gate strap and drain end, not over a gate. Metal1 over the tails is the source buses only, the
  same over every tail.
- **Dummies:** tubs have none of their own (each tub is surrounded by its own ring at the same distance; no
  dummy columns, they would cost 25 % of the width). Tail rows have a 1 um wide dummy at each end.

### Guard structures

Each tub: closed n+ ring in its own n-well, contacted at 0.5 um pitch, Metal1 over it, which is the source net.
Tail row: closed n+ ring (`vdd`), same. Whole cell: closed p+ substrate ring (`vss`), 1.0 um outside all n-wells.
Rings can be shared by the integration session by abutting: the outer ring is drawn in the top cell only, the
halves (`<cell>_half`) carry the tubs and tail rows with their own rings.

### Differences from the device tables (layout decides, schematics to follow)

- Tails drawn as **4 fingers of 5 um** (W 20 total), not 2 fingers of 10 um: a 10 um finger does not fit the
  column pitch. Same W and L; the netlist written here says `nf=4`.
- No `BP`, `PBN`, `PBNC` (match group T of `g2-input-pad`): they belong to the bias tree, are not in this cell, and
  can take the place of the end dummies of a tail row if the integration wants them matched to the tails (not done).

### Checks (`macros/l1_pmos_primitives/verification/RESULTS.md`, run 2026-12-01)

| Check | Command (inside `pmos_build.py`) | Result |
| --- | --- | --- |
| KLayout DRC, PDK deck, level `macro` (all rules but density and antenna) | `sak-drc.sh -d -k -l macro -w <dir> <cell>.gds` | 0 violations, both cells (743 rules executed, `verification/drc/<cell>.klayout.drc/*.lyrdb` and `.drc.log`) |
| KLayout LVS against the generated `netlist/schematic/<cell>.cdl` | PDK `gf180mcu.lvs`, switches as `sak-lvs.sh` but `check_ports=true combine=true` | match, both cells (`verification/lvs/<cell>/<cell>.lvs.log`); extracted 24 (16) devices + the combined end dummies |
| negative LVS: two pin labels swapped (`u0_gp` with `u0_gn`, `u1_x` with `u1_y`) | same | fails as expected (`verification/lvs/<cell>_negative/`) |

Why `check_ports=true`: with `false` (as `sak-lvs.sh` runs it) the comparison is by topology only, and the swapped
labels above still "match" (tried: `Congratulations! Netlists match.`). Why `combine=true`: the extracted fingers
are separate devices, the reference has one device per `nf`.

## 1b. `pmos_unit_stack6` / `pmos_unit_stack4` / `pmos_unit_stack2`: the compact unit arrays

Generator `pmos_arrays.py` `unit_stack` (asked for by the coordinator, 2026-12-01 17:12-17:29: the unit arrays with
the channel do not fit the pads' free zone). Same devices as section 1 (tubs W 20 L 1 nf 2 in own n-wells; tails
W 20 L 4 as 4 horizontal fingers of 5 um), **no resistor channel inside**:

- per column (pitch 6.94 um): an upper tub, a **tail stack** of 8 horizontal fingers (lower tail = fingers 1 to 4,
  upper tail = 5 to 8, sharing the middle source strip) in one n-well for the whole row with continuous `vbp` gate
  bars and 1 um end dummies, and a mirrored lower tub;
- every tub's **gate, drain and source pins are on its outer edge** (upper tubs: top edge, lower tubs: bottom
  edge; the source line runs over the tub's own ring, which is the source); `vdd` / `vbp` lines at both row ends
  reach both edges;
- **a unit's a and b are in the same half**, on mirror columns, and its pair partner has its a and b in the other
  half, swapped (cross-coupled quad): pair (u0, u1) innermost, then (u2, u3), (u4, u5). Each pair's centroid is the
  array centre; a unit's own a/b see an x gradient (6.94 um per column step), which cancels in the pair's sum, not
  per unit (in section 1 it cancelled per unit). **This is the matching given up.** In exchange each unit's `sa`
  and `sb` are on the same edge: the one-sided resistor arrays of `l1-passives` fit, one above (units u0, u2, u4)
  and one below (u1, u3, u5).

| Cell | Outline x1, y1, x2, y2 | Size um | Area um2 |
| --- | --- | --- | --- |
| `pmos_unit_stack6` | -5.17, -14.86, 44.43, 53.22 | 49.60 x 68.08 | 3377 |
| `pmos_unit_stack4` | -5.17, -14.86, 30.55, 53.22 | 35.72 x 68.08 | 2432 |
| `pmos_unit_stack2` | -5.17, -14.86, 16.67, 53.22 | 21.84 x 68.08 | 1487 |

Pins (Metal2, top edge y 53.02, bottom edge y -14.66): column k (x of its centre 3.47 + 6.94 k) has the gate at
x 2.71 + 6.94 k, the drain at 3.47 + 6.94 k, the source at 5.75 + 6.94 k, on both edges; `vdd` -4.33, `vbp` -3.57
(top edge; both lines also reach the bottom edge, and the same pair exists at the right end). Order (`layout/<cell>.json`, `order`,
upper and lower half per column): stack6 `u4a u2a u0a u0b u2b u4b` over `u5b u3b u1b u1a u3a u5a`; stack4 `u2a u0a u0b
u2b` over `u3b u1b u1a u3a`; stack2 `u0a u0b` over `u1b u1a` (a = Ma/Ta with pins `_gp`, `_y`, `_sa`; b = Mb/Tb with
`_gn`, `_x`, `_sb`).

For the input pad in the pad's strip (37.25 x 137 um): `pmos_unit_stack4` (A1, A2, F1, F2) and `pmos_unit_stack2`
(M1, M2) are 35.72 and 21.84 um wide, 68.08 um high each; stacked they need 136.2 um plus whatever routing the
facing pin edges need between them, so the 2-unit part likely goes elsewhere. `pmos_unit_stack6` is one block of
49.60 x 68.08 for a 70 um wide band.

Checks: all three DRC 0 violations, LVS match, negative tests (`u0_gp` / `u0_gn`, `u1_x` / `u1_y`) fail.

![pmos_unit_stack4](../../../macros/l1_pmos_primitives/render/img/pmos_unit_stack4.png)

## 2. `pmos_oa_mirror`: Oguey-Aebischer PMOS mirror with the distribution legs (slot, under `papst_text`)

Generator `scripts/primitives/pmos_slot.py` (`mirror_array`, any set of devices sharing one gate and one source
net; `oa_mirror` = the set below). Sizes from `docs/migration/g2-slot/DEVICES.md` v1 (`claude/g2-slot`), netlists
`macros/oa_core_pd/netlist/source/oa_core_pd.spice` and `macros/bias_dist_pd/netlist/source/bias_dist_pd.spice`:
unit `pfet_06v0` W 4 um, L 4 um, 1 finger; gate `vpg`, source = bulk = `vdd`.

| Device | Units | Drain net |
| --- | --- | --- |
| P0 (diode) | 1 (+ 1 dummy finger, gate `vdd`, in the same slot) | `vpg` |
| P2 | 2 | `c2` |
| P8 | 8 | `c8` |
| PO0, PO1, PO2 (distribution legs) | 20 each | `co0`, `co1`, `co2` |

![pmos_oa_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_oa_mirror.png)

![detail](../../../macros/l1_pmos_primitives/render/img/pmos_oa_mirror_detail.png)

**Outline:** x -2.70 to 123.38, y -1.42 to 27.32 (Dualgate box): **126.08 x 28.74 um** (3624 um2), fits the 33 um
strip with 4.3 um left for rails. Metal1 / Metal2 only.

**Structure:** 3 rows of 12 finger-pair slots (S G D G S, the drain column shared by the two fingers of one device),
one dummy finger (gate `vdd`) at each row end. Row 0 and row 2 have their drain-track channel below, row 1 above;
rows 0 and 1 share the source bus, rows 1 and 2 the track channel (one Metal1 track per drain net, 0.38 wide,
pitch 0.62). Drains go to their track on Metal2 with a 0.35 um jog in the gate-strap zone (rows on the two sides
of a shared channel have drain columns at the same x); gates are joined per slot by a poly strap and per row by a
Metal1 strap on the track side. One n-well (`vdd`) with a closed n+ ring around the whole array.

**Placement (common centroid), row 2 on top, as written by the generator (`layout/pmos_oa_mirror.json`,
`placement`):**

```
 PO2  PO2   P8  PO0  PO0  PO2  PO1   P8  PO2  PO2  PO1  PO1
 PO0  PO0  PO1  PO1  PO0   P0   P2  PO0  PO1  PO1  PO0  PO0
 PO1  PO1  PO2  PO2   P8  PO1  PO2  PO0  PO0   P8  PO2  PO2
```

Every slot of a device has its point-symmetric partner (about the array centre) in the same device, so P8 and
the three legs have their centroid at the centre; P0 and P2 (one slot each) share the central symmetric pair.

**Pins:** Metal2 lines ending on the top edge (y 26.62): `vpg` at x -1.00 (left end; joins the three gate straps and
the `vpg` tracks, i.e. P0's drain), `c2` 118.88, `c8` 119.58, `co0` 120.28, `co1` 120.98, `co2` 121.68 (right end,
each joining its tracks of both channels). `vdd`: the n+ ring (Metal1).

**Checks** (`pmos_build.py pmos_oa_mirror`): KLayout DRC 0 violations; KLayout LVS match (9 extracted devices after
combining: P0, its dummy, P2, P8, PO0..PO2, the end dummies); negative test: labels `c2` and `c8` swapped fails. A
swap of two identical legs (`co1`, `co2`) would still match, correctly, since PO1 and PO2 are interchangeable.

**Not in it:** the cascodes P0C, P2C, P8C, POC0..2 (next primitive), the BG legs PB / PBC, the series switches PS.

## 3. `pmos_oa_cascodes`: the cascodes of the OA mirror (slot, under `papst_text`)

Generator `scripts/primitives/pmos_slot.py` (`device_row`: separate devices sharing only the gate net and the
n-well; `oa_cascodes` = the set below). Sizes from `g2-slot` DEVICES.md v1: cascode unit W 1 um, L 1 um, gate `vpc`,
bulk `vdd`, the same current density in all.

| Device | Fingers x width | Source | Drain |
| --- | --- | --- | --- |
| POC0, POC1, POC2 | 5 x 4 um | `co0`, `co1`, `co2` | `d0`, `d1`, `d2` |
| P8C | 2 x 4 um | `c8` | `vnc` |
| P0C (diode) | 1 x 1 um | `vpg` | `vpc` (= gate) |
| P2C | 1 x 2 um | `c2` | `vbr` |

![pmos_oa_cascodes](../../../macros/l1_pmos_primitives/render/img/pmos_oa_cascodes.png)

**Outline:** x -1.82 to 38.86, y -2.56 to 7.24: **40.68 x 9.80 um** (399 um2). Metal1 / Metal2 only. One row, COMP
tops aligned, gate straps on top joined by one Metal1 strap (`vpc`), one n-well with a closed n+ ring (`vdd`).
Order left to right: POC0, POC1, P8C, P0C, P2C, POC2.

**Pins** (Metal2 lines to the edges; x): top edge y 6.54: `vpc` 0.74, `d0` 4.74, `d1` 13.90, `vnc` 20.02, `vbr`
27.70, `d2` 33.82; bottom edge y -1.86: `co0` 3.22, `co1` 12.38, `c8` 18.50, `vpg` 23.10, `c2` 26.18, `co2` 32.30.
`vdd`: the ring (Metal1). The source pins face the mirror's drain nets (`pmos_oa_mirror` has them on its top edge
at its right end); the integration routes between the two.

**Checks** (`pmos_build.py pmos_oa_cascodes`): KLayout DRC 0 violations; KLayout LVS match (6 devices); negative
test `d0` / `vnc` swapped fails. No dummies (the table asks for equal current density, not for matched cascodes).

## 4. Pad loads and their cascodes (same generators as sections 2 and 3)

| Cell | Devices (from the pad tables) | Layout | Outline x1, y1, x2, y2 | Size um |
| --- | --- | --- | --- | --- |
| `pmos_s2d_loads` | input pad LP, LN (loads), D (CMFB diode, a replica of a load): `pfet_06v0` W 24 L 4, gate `vcmfb`, source = bulk `vdd`, drains `lp`, `ln`, `dd` | `mirror_array`, 4 fingers of 6 um each, 2 rows x 3 slots: `LN D LP` over `LP D LN` (D in the middle pair, LP / LN on the diagonals, common centroid), end dummies | -2.70, -1.42, 40.62, 22.44 | 43.32 x 23.86 |
| `pmos_s2d_load_cascodes` | LPC, DC, LNC: W 10 L 2, 1 finger, gate `vbpc`; sources `lp`, `dd`, `ln`; drains `voutp`, `vcmfb`, `voutn` | `device_row` | -1.82, -2.56, 12.86, 13.24 | 14.68 x 15.80 |
| `pmos_d2s_loads` | output pad PL, PR: W 24 L 4, gate `l2`, drains `pl`, `pr` | `mirror_array`, 4 fingers of 6 um, 2 x 2 slots, cross-coupled (`PR PL` over `PL PR`) | -2.70, -1.42, 30.88, 21.20 | 33.58 x 22.62 |
| `pmos_d2s_load_cascodes` | PCL (drain `l2`), PCR (drain `a`): W 30 L 3, 2 fingers of 15 um, gate `vbpc`, sources `pl`, `pr` | `device_row` | -1.82, -2.56, 17.82, 18.24 | 19.64 x 20.80 |

Pins (all Metal2 on the top / bottom edge, `vdd` on the ring; exact coordinates in `layout/<cell>.json`): mirrors
have the gate net at the top left (x -1.00) and the drain nets at the top right; device rows have the gate net and
the drains on the top edge, the sources on the bottom edge, each over its own device.

Differences from the tables (layout decides): the input pad's loads are drawn as 4 fingers of 6 um (table: 2 of
12 um), so that both pads use the same load fingers; same W and L.

Checks (`pmos_build.py`, results in `verification/RESULTS.md`): all four DRC 0 violations and LVS match. Negative
tests: `lp` / `vcmfb`, `voutp` / `vbpc`, `pl` / `l2`, `l2` / `a` swapped, each fails. (A swap of `lp` and `dd`
still matches, correctly: LP and D are the same device on the same gate.)

![pmos_s2d_loads](../../../macros/l1_pmos_primitives/render/img/pmos_s2d_loads.png)

## 5. Tail rows: the pads' bias trees and the slot's replica tails (`pmos_slot.py`, `tail_row`)

A row of PMOS current sources drawn **exactly like the tails of the unit array**: horizontal gates, 4 fingers
stacked in y, continuous poly gate bars (`vbp`) across the row, source strips as Metal1 buses to the n+ ring
(`vdd` = bulk), a 1 um dummy at each end at the regular 1.94 um distance, every drain on a Metal2 line in the gap to
its right, down to the bottom edge. So `BP` and `PBN` match the 12 unit tails in finger width, length,
orientation and current direction (match group T of the pad tables). A device's positions and a diode's drain
are joined to the gate line by Metal2 below the ring.

| Cell | Positions (finger width, drain) | L | Outline x1, y1, x2, y2 | Size um |
| --- | --- | --- | --- | --- |
| `pmos_s2d_bias_tails` | BP (5, `vbp`, diode), PBN (5, `vbn`), PBNC (2, `vbnc`) | 4 | -4.95, -1.89, 20.83, 21.38 | 25.78 x 23.27 |
| `pmos_d2s_bias_tails` | the same (L 4 since the tails of both pads are L 4) | 4 | -4.95, -1.89, 20.83, 21.38 | 25.78 x 23.27 |
| `pmos_rb_tails` (slot, provisional sizes of `pad_ref_rb.spice`) | BP (2, `vbp`, diode), TR (5, `ts`), BT (5, `bt`), PBNC (2, `vbnc`) | 4 | -4.95, -1.89, 24.77, 21.38 | 29.72 x 23.27 |

W = 4 x finger width: BP, PBN, TR, BT 20 um; PBNC (and the slot's BP) 8 um. Pins: `vbp` on the top edge at the left
end (x -3.35), drains on the bottom edge (y -0.40) at x 12.91 (`vbn` / `ts`: 9.91), 16.85 (`vbnc` / `bt`), 20.79
(`vbnc` of `pmos_rb_tails`); `vdd` on the ring. `pmos_rb_tails` is 23.27 um high: fits the slot strip.

Differences from the tables: the slot's BP and PBNC are W 8 as 4 fingers of 2 um, TR / BT as 4 fingers of 5 um (as
the pad tails), L 4 um as in `pad_ref_rb.spice` (DEVICES.md v1 says "L 6 um row"; the replica copies the input pad,
whose tails are L 4). Not drawn: `BPC` (W 1 to 2, L 4 to 6, diode on its own gate `vbpc`), the dummies `MDPBN`,
`MDT0/1` of the slot netlist (the end dummies of the row take their place).

Checks: all three DRC 0 violations, LVS match; negative tests `vbn` / `vbnc` and `ts` / `vbnc` swapped fail.

![pmos_rb_tails](../../../macros/l1_pmos_primitives/render/img/pmos_rb_tails.png)

## 6. `pmos_rb_tubs`: the slot replica's devices in their own n-wells (`pmos_slot.py`, `tub_row`)

Devices with bulk = source, each in an n-well of its own with an n+ ring that is its source, drawn like the input
tubs of the unit array (same 2-finger tub for the followers). Sizes from `pad_ref_rb.spice` (`vcm_rb`,
`claude/g2-slot`, provisional): followers MR, BA, BB = the unit's input device (W 20 L 1, 2 fingers); averaging
diodes SU, SL1, SL2 (W 1 L 4, 1 finger). MR, BB, SU, SL1, SL2 are diodes (gate joined to drain in the cell).

**Outline:** x -0.50 to 44.88, y -2.14 to 12.62: **45.38 x 14.76 um**. Tub pitch 6.94 um (followers), 8.42 um
(diodes), n-well space 1.70 um.

**Pins** (Metal2): top edge y 11.92: `MR_d` 2.62, `BA_g` 8.80, `BA_d` 9.56, `BB_d` 16.50, `SU_d` 26.44, `SL1_d`
34.86, `SL2_d` 43.28; bottom edge y -1.44: `MR_s` 4.90, `BA_s` 11.84, `BB_s` 18.78, `SU_s` 27.20, `SL1_s` 35.62,
`SL2_s` 44.04. Pins are per device terminal; the nets of `vcm_rb` (`gh` = MR_d = SU_s, `m` = BA_g = SU_d = SL1_s =
SL2_s, `xp` = SL1_d = SL2_d, `bt` = BA_s = BB_s, `ts` = MR_s, `bd` = BA_d, `vcm` = BB_d) are joined by the
integration (as the netlist of this cell says, with one net per pin).

Checks: DRC 0 violations, LVS match, negative test `BA_g` / `SU_d` swapped fails.

![pmos_rb_tubs](../../../macros/l1_pmos_primitives/render/img/pmos_rb_tubs.png)

## 7. Bandgap PMOS (slot, under `papst_text`): `pmos_bg_mirror`, `pmos_bg_cascodes`

Sizes from `claude/g2-slot` `macros/bg_core_pd/netlist/source/bg_core_pd.spice` (core mirror PA, PB: W 24 L 4 nf 4;
cascodes PAC, PBC: W 12 L 1 nf 2; PBC closes the diode, drain = `vpg`) and `bias_dist_pd.spice` (BG legs PB0..2 and
PBC0..2, the same sizes, to match the core). Net names here: `vpg_bg`, `vpc_bg` (the core's `vpg`, `vpc`), `ca`,
`cb`, `cb0..2`, `g`, `d0..2` (the drains shared with the OA legs' cascodes).

| Cell | Content | Outline x1, y1, x2, y2 | Size um |
| --- | --- | --- | --- |
| `pmos_bg_mirror` | PA, PB, PB0, PB1, PB2 on `vpg_bg`, 4 fingers of 6 um each, 2 rows x 5 slots (`mirror_array`); placement `PB2 PB0 PA PB PB1` over `PB1 PB PA PB0 PB2`: PA in the centre column, PB next to it, every device point-symmetric | -2.70, -1.42, 60.10, 24.92 | 62.80 x 26.34 |
| `pmos_bg_cascodes` | PBC0, PAC, PBC, PBC1, PBC2 on `vpc_bg`, 2 fingers of 6 um, L 1 (`device_row`) | -1.82, -2.56, 23.62, 9.24 | 25.44 x 11.80 |

Pins: `pmos_bg_mirror` top edge y 24.22: `vpg_bg` x -1.00, `ca` 55.60, `cb` 56.30, `cb0` 57.00, `cb1` 57.70, `cb2`
58.40. `pmos_bg_cascodes` top edge y 8.54: `vpc_bg` 0.74, `d0` 1.70, `g` 6.30, `vpg_bg` 10.90, `d1` 15.50, `d2`
20.10; bottom edge y -1.86: `cb0` 0.18, `ca` 4.78, `cb` 9.38, `cb1` 13.98, `cb2` 18.58. `vdd` on the rings.

Checks: both DRC 0 violations, LVS match; negative tests `ca` / `vpg_bg` and `g` / `vpc_bg` swapped fail (all five
mirror devices are identical, so swapping two drains would still match, correctly).

![pmos_bg_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_bg_mirror.png)

## 8. Switches (`pmos_slot.py`, `switch_row`): `pmos_s2d_pd_switches`, `pmos_slot_switches`

Single-finger PMOS switches in one n-well (`vdd`) with a closed n+ ring, each with its own gate. Gates and drains
on Metal2 to the top edge, sources to the bottom edge; a source on `vdd` is tied to the ring; pins of one net on one
edge are joined beyond the edge (Metal1 bar).

| Cell | Devices | Outline x1, y1, x2, y2 | Size um | Pins (x; top y / bottom y) |
| --- | --- | --- | --- | --- |
| `pmos_s2d_pd_switches` | input pad TPP, TNP (W 1 L 1; gate `en_3v3`; source `vcm`; drains `voutp`, `voutn`) | -1.82, -3.35, 6.78, 4.35 | 8.60 x 7.70 | top 2.86: `en_3v3` 0.94 (both gates joined), `voutp` 1.70, `voutn` 4.78; bottom -1.86: `vcm` 0.18 (both joined) |
| `pmos_slot_switches` | PS0..2 (W 4 L 1, gate `en<j>_b`, source `d<j>`, drain `iout<j>`), SVPG (W 1 L 1, `en`, drain `vpg`), SPG (W 1 L 1, `en_bg`, drain `vpg_bg`) | -1.82, -2.56, 16.02, 6.56 | 17.84 x 9.12 | top 5.86: `en0_b` 0.94, `iout0` 1.70, `en1_b` 4.02, `iout1` 4.78, `en2_b` 7.10, `iout2` 7.86, `en` 10.18, `vpg` 10.94, `en_bg` 13.26, `vpg_bg` 14.02; bottom -1.86: `d0` 0.18, `d1` 3.26, `d2` 6.34 |

L 1 um for all (the slot's switches moved to L 1 um in `g2-slot` DEVICES.md v2.1; the table's SVPG L 0.6 is older).
`en_bg` is this cell's name for the bandgap core's enable (`bg_core_pd` port `en`). Checks: DRC 0 violations, LVS
match; negative tests `voutp` / `en_3v3` and `iout0` / `vpg` swapped fail.

Not drawn: the output pad's switches XSA, XSABP, XIEP (bulks `vddo`, `vdd`, `DVDD`: one well each, wait for the
pad's own power plan), the start-up devices MS1A/B, MS1 (W 0.3 to 0.5, L 50), `BPC`, `TGP`.
