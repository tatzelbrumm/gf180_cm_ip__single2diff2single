<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Bypass capacitor macros (l2-slot, 13 Dec 2026)

Owner, 13 Dec (via the coordinator): "pad_ref_rb should have the huge bypass capacitors split off as separate macros.
The slot router should have the freedom to place them where they fit, and vary aspect ratio." Coordinator: "a separate
macro (cap_nmos_06v0_b), generated for a given capacitance with the aspect ratio (and split into parallel units) as a
parameter, so that the slot placement can choose the shape where it fits. Start the generator now; the values are those
of bypass_rb today unless g2-slot changes them."

The generator is `scripts/l2_slot/bypass_cap.py`. It follows g2-slot's macro `macros/bypass_cap` (claude/g2-slot
88f27345: sheet, symbol, `.subckt bypass_cap c vss area=576`; slot_16 instances XCBM on vcm_rb, area 576 um2, and
XCBR on vref_rb, area 1296 um2). Layout cells are `macros/bypass_cap/layout/bypass_cap_<area>.gds`, one per area and
shape. Slot placement of the macros belongs to the slot pass (not started).

## 1. The macro

One macro is one capacitor of the sheet: port `c` (the gate) to `vss` (the plate), device `cap_nmos_06v0_b`.

- **Geometry:** `units` parallel gates of W x L in **one n-well** (the plate), with shared n+ strips. A p+ tap strip
  runs along the bottom edge, and the plate (the substrate net) is tied to it. One Metal2 bar over the gate heads
  joins the gates.
- **Source:** l1-passives' generator `scripts/primitives/passives/moscap.py` at ecd95c71, kind "n" (one COMP strip,
  neighbours share their S/D strip), strip mode. LVPWELL is then replaced by an n-well 0.60 um beyond the capacitor
  COMP (its kind "nb" enclosure). The released `capb_vref` / `capb_vcm` / `capb_cb` are its single-unit kind "nb"
  form: one well per capacitor, 2.0 um apart.
- **Pins:** `c` on Metal2 at the top edge (one stub per unit, all joined); `vss` on Metal1 on the bottom tap
  strip. The n-well is 0.26 um inside the top edge (as the released caps), 1.6 um above the bottom edge and 0.30 um
  inside the sides. A neighbouring well of another potential keeps 1.4 um beyond the outline (NW.2b_MV); its n+
  diffusion keeps 0.3 um (DF.16_MV).
- **Model** (`sm141064.ngspice`, `cap_nmos_06v0_b`): area only, C = W L (1.293 + 0.863 tanh(1.053 V + 0.737))
  fF/um2. That is 1.83 fF/um2 at 0 V and 2.16 at large V, so any split of the sheet's gate area gives the same C.
  W is rounded to 0.01 um (the drawn area is reported).
- **LVS:** the KLayout deck extracts one device per gate (gate over COMP and n-well with MOS_CAP_MK). The reference is
  `units` parallel `cap_nmos_06v0_b` cards with the unit's c_width / c_length. On the sheet that is `m = units`
  (back-annotation once a shape is chosen).

## 2. Built and checked

| Layout cell | Instance | Units x W x L (um) | Gate area (um2) | C (pF, 0 V .. large V) | Outline (um) | KLayout DRC | LVS | negative | Magic DRC | netgen |
| --- | --- | --- | ---: | --- | --- | ---: | --- | --- | ---: | --- |
| `bypass_cap_1296` | XCBR (on vref_rb), area 1296 | 2 x 36.00 x 18.0 | 1296.0 | 2.38 .. 2.79 | 39.76 x 39.06 | 0 | match | fails | 0 | match |
| `bypass_cap_576` | XCBM (on vcm_rb), area 576 | 2 x 24.00 x 12.0 | 576.0 | 1.06 .. 1.24 | 27.76 x 27.06 | 0 | match | fails | 0 | match |
| range test (not kept) | | 4 x 10.80 x 30.0 | 1296.0 | | 124.80 x 13.86 | 0 | match | fails | 0 | match |
| range test (not kept) | | 1 x 96.00 x 6.0 | 576.0 | | 9.24 x 99.06 | 0 | match | fails | 0 | match |

There is no p+ diffusion in the n-well, so LU.4 / DF.13 do not apply. Renders:
`macros/bypass_cap/layout/render/<cell>.png`. Check results: `macros/bypass_cap/verification/layout/<cell>/RESULTS.json`.

The shapes of `bypass_cap_1296` / `bypass_cap_576` are placeholders. The slot pass rebuilds each with the shape it chooses
(one command, below).

## 3. Shape range for the slot pass

`bypass_cap.py shapes <gate area> [--hmax H] [--wmax W]` lists every shape (units 1, 2, 3, 4, 6, 8; L 6 to 48 um;
W 3 to 120 um), sorted by outline area. One per aspect-ratio step:

| aspect (w / h) | 1296 um2 (vref): units x W x L -> outline (um) | 576 um2 (vcm): units x W x L -> outline (um) |
| --- | --- | --- |
| tall | 1 x 108.0 x 12 -> 15.24 x 111.06 | 1 x 96.0 x 6 -> 9.24 x 99.06 |
| 0.3 | 1 x 72.0 x 18 -> 21.24 x 75.06 | 1 x 48.0 x 12 -> 15.24 x 51.06 |
| 0.5 / 0.4 | 1 x 54.0 x 24 -> 27.24 x 57.06 | 1 x 38.4 x 15 -> 18.24 x 41.46 |
| 0.7 | 1 x 43.2 x 30 -> 33.24 x 46.26 | 1 x 28.8 x 20 -> 23.24 x 31.86 |
| 1.0 | 1 x 36.0 x 36 -> 39.24 x 39.06 (1532.7 um2) | 1 x 24.0 x 24 -> 27.24 x 27.06 (737.1 um2) |
| 1.7 / 2.1 | 1 x 27.0 x 48 -> 51.24 x 30.06 | 1 x 16.0 x 36 -> 39.24 x 19.06 |
| 2.6 / 3.4 | 2 x 21.6 x 30 -> 63.76 x 24.66 | 1 x 12.0 x 48 -> 51.24 x 15.06 |
| 3.6 / 5.0 | 2 x 18.0 x 36 -> 75.76 x 21.06 | 2 x 9.6 x 30 -> 63.76 x 12.66 |
| 5.4 / 6.9 | 2 x 14.4 x 45 -> 93.76 x 17.46 | 2 x 8.0 x 36 -> 75.76 x 11.06 |
| wide | 3 x 12.0 x 36 -> 112.28 x 15.06 | 6 x 5.33 x 18 -> 113.84 x 8.39 |

A square single unit is the smallest outline. Elongated shapes cost up to 10 % (vref) or 24 % (vcm) more outline,
because the end caps, the head and the tap strip are fixed per row. A second unit costs only 0.52 um of width, the
shared n+ strip. Against the released cells: `capb_vref` 40.44 x 39.06 = 1579.6 um2 -> 39.24 x 39.06 = 1532.7 um2;
`capb_vcm` 28.44 x 27.06 = 769.6 -> 27.24 x 27.06 = 737.1.

## 4. Commands

```
python3 scripts/l2_slot/bypass_cap.py shapes 1296 --hmax 30           # shapes of the vref cap at most 30 um high
python3 scripts/l2_slot/bypass_cap.py build 1296 2 18          # area units L (W = area / units / L) -> bypass_cap_1296
python3 scripts/l2_slot/bypass_cap.py check bypass_cap_1296     # KLayout DRC / LVS / negative, Magic DRC, netgen
```

`check` prints one line, for example:
`bypass_cap_1296: 2 x 36.0 x 18.0 um, 39.76 x 39.06 um; KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match`.

## 5. Open

- Values (g2-slot 88f27345): XCBR 1296 um2 on vref_rb, XCBM 576 um2 on vcm_rb, both to vss_5v0 in slot_16. CB
  (12 x 12 um, vcm_rb's buffer compensation) stays in `pad_ref_rb`.
- Slot-level LVS: the sheet's `bypass_cap` takes `area` as a subcircuit parameter; the slot reference will write each
  instance as the chosen layout cell's unit cards (slot pass).
- The sheet's m / c_width / c_length follow the shape the slot pass chooses (back-annotation then).
