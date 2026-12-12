# Room and layers in the gutted pads (item 4 of task G1-pad-devices)

Pad coordinates in um: origin at the chip-side lower left corner of the 75 x 350 um cell, y = 0 at the chip edge,
bond pad at y 2-62, **core edge at y = 350**. Base cell offset in the pad: (-0.16, 62.00) in `asig_in`,
(-0.16, 61.91) in `asig_out` (gut report coordinates + offset = pad coordinates).

Made by `macros/gf180_cm_io/scripts/free_zone.py` from `layout/klayout/custom_pads/*.gds.gz` (PDK open_pdks `e7a6777`);
full tables in `free_zone_asig_in.md` and `free_zone_asig_out_norep.md`, numbers in the `.json`, drawings in the
`.png` of this folder. Both pads differ by at most 0.25 um in every number below; the table gives `asig_in`, and
`asig_out` where it differs. **[V]** = read from the GDS by that script.

Rules used for "free" (stated margins, not a DRC run): devices 2.0 um from every existing COMP, Poly2, Nwell,
implant, SAB, ISOSUB and ESD/latch-up/diode/resistor marker; Metal1 and Metal2 0.3 um from existing Metal1 resp.
Metal2. Rectangles on a 0.25 um raster, conservative. Run the PDK DRC deck on anything placed there.

## 1. Device zone (COMP / Poly2) [V]

The zone is the frame above the output transistors around the resistor-and-diode block:

| Name | x0 | y0 | x1 | y1 | Size | Note |
| --- | --- | --- | --- | --- | --- | --- |
| D0 | 2.5 | 209.75 | 72.5 | 264.5 (`out`: 264.25) | 70 x 54.75 | between the stub tops and the resistor block; crossed on Metal2 by the PAD strap x 36.5-38.5 (Metal2 only) |
| D1 | 2.5 | 311.75 | 72.5 | 346.75 | 70 x 35 | between the resistor block and the core edge |
| D2 | 2.5 | 264.5 | 20.25 | 311.75 | 17.75 x 47.25 | left of the resistor block |
| D3 | 54.75 | 264.5 | 72.5 | 311.75 | 17.75 x 47.25 | right of the resistor block |
| total | | | | | about 7960 um2 | gut report: largest free region 7520 um2 with the block standing in it |

The resistor-and-diode block `comp018green_esd_cdm` occupies x 22.3-52.7, y 266.6-309.7 (its ISOSUB marker); with
the 2 um margin, x 20.25-54.75, y 264.5-311.75 are taken.

What borders the zone:

- **Below:** the stub tops at y 209.72 (`asig_out` 209.62) and, under them, the PMOS of the output block (ISOSUB to
  y 207.7).
- **Top and sides:** a P+ substrate tap ring on COMP and Metal1 along the core edge (y 348.8-349.8) and both side
  edges, on net **VSS** (the 3.3 V core ground; Metal1 traced to the VSS label). It is the substrate tie of the free
  zone: the zone lies outside both ISOSUB regions, so a device placed there sits in the plain substrate, which the
  pad ties to VSS. NMOS bulks of pad circuits that are meant to be on DVSS need their own DVSS taps; the substrate
  joins VSS and DVSS resistively anyway (no deep n-well).
- **Above:** Metal3 to Metal5 everywhere (the rails, section 3).

## 2. Metal1 and Metal2 [V]

| Layer | Free | Taken inside the zone |
| --- | --- | --- |
| Metal1 | the device zone D0-D3 entirely (Metal1 free rectangles: x 0.75-74.25, y 209.75-266.5 and y 309.75-348.5; x 0.75-22.5 and x 55-74.25 beside the block) | the resistor-and-diode block's own Metal1 (x 22.8-54.7, y 266.9-309.2); the VSS ring |
| Metal2 | x 2.25-19.25 and x 52.5-74.25 over the full height y 210-350; x 19.25-36 and 39-52.5 for y 210-266.5; x 19.25-45.25 for y 312-350; **every x for y 333.3-350** | the **PAD strap x 36.5-38.5, y 209.75 to the block** (bond pad to the resistors); the `ana` stub and the block's Metal2 (x 19.7-49.5, y 266.5-333.0) |

So Metal2 lanes from the zone to the core edge exist on both sides (x 2.25-19.25 and 52.5-74.25) at all heights,
and across the whole width above y 333.3.

## 3. Supply rails on Metal3, and where they can be tapped [V]

Rails run across the full width of the pad (Metal3, with Metal4/5 above). A tap is a Via2 from Metal2 to the rail,
so it needs free Metal2 under the rail; the last column gives those x intervals within the zone x 2.5-72.5.

| Net | y0 | y1 | Metal2 free under the rail (Via2 tap windows, x) |
| --- | --- | --- | --- |
| DVSS | 198.0 | 205.0 | 10.93-36.2, 38.8-63.98 (`out`: 8.43-36.2, 38.8-66.61), 70.44-71.44 (over the output PMOS, beside the stubs) |
| DVDD | 206.0 | 229.0 | 2.5-36.2, 38.8-72.5 |
| DVSS | 230.0 | 245.0 | 2.5-36.2, 38.8-72.5 |
| **VSS** | 246.0 | 253.0 | 2.5-36.2, 38.8-72.5 |
| **VDD** | 254.0 | 261.0 | 2.5-36.2, 38.8-72.5 |
| DVDD | 262.0 | 285.0 | 2.5-72.5 |
| DVSS | 286.0 | 293.0 | 2.5-22.51, 52.49-72.5 |
| DVDD | 294.0 | 301.0 | 2.5-22.51, 52.49-72.5 |
| DVSS | 302.0 | 309.0 | 2.5-22.51, 25.11-36.68, 47.88-72.5 |
| **VDD** | 310.0 | 317.0 | 2.5-45.29, 47.88-72.5 |
| **VSS** | 318.0 | 325.0 | 2.5-45.29, 47.27-72.5 |
| DVSS | 326.0 | 333.0 | 2.5-45.29, 47.88-72.5 |
| DVDD | 334.0 | 341.0 | 2.5-72.5 |
| DVSS | 342.0 | 348.39 | 2.5-72.5 |

The 5 V ring (DVDD/DVSS) can be tapped in every band of the zone. The 3.3 V core rails VDD/VSS only at
y 246-261 (over D0) and y 310-325 (over D1). The Metal2 VSS abutment strips at the side edges (x 0-0.45 and
74.55-75, y 245.85-252.85 and 317.85-324.85) are part of the pad frame; leave them.

## 4. Core-side pins

The harness (`custom_pads/README.md`, branch `custom_padframe` of `tatzelbrumm/gf180mcu_ocd_chipalooza`) takes each
core-side pin as a **Metal2 label on a shape that reaches the core edge y = 350**, direction from the Verilog module.
The placeholders put them at y 348.4-350, 0.38 um wide, at x = 20, 25, 30, ... um. The core edge is free on Metal2
over the whole width (x 0-75) [V], and Metal2 is free over the whole width from y 333.3 up, so these positions work
as they are and can be routed down either side lane. Pin lists (plan section 3): input pad `outp outn vcm vref iref
en_3v3 en_3v3_b`, output pad `vinp vinn vref iref en_3v3 en_3v3_b`.

## 5. The 17 open stubs [V]

Metal2 stubs (labelled in the base cell); extent = the base cell's own Metal1 + Metal2 shapes of the stub net, label
at the top. All 17 agree with the gut reports in extent and label position within 6 nm, in both pads.

| Stub | x0 | x1 | y0 | y1 (top, `in` / `out`) | Gate group |
| --- | --- | --- | --- | --- | --- |
| `ng0` | 4.875 | 5.375 | 204.005 / 203.915 | 209.715 / 209.615 | NMOS finger 0 |
| `ng1` | 5.775 | 6.275 | 204.005 / 203.915 | 209.715 / 209.615 | NMOS finger 1 |
| `ng2` | 6.675 | 7.175 | 204.005 / 203.915 | 209.715 / 209.615 | NMOS finger 2 (`nrep` in `asig_out`) |
| `ng3` | 7.575 | 8.115 | 204.005 / 203.915 | 209.715 / 209.615 | NMOS finger 3 (`nrep` in `asig_out`) |
| `ng4` | 66.895 | 67.435 | 204.005 / 203.915 | 209.715 / 209.615 | NMOS finger 4 |
| `ng5` | 67.835 | 68.335 | " | " | NMOS finger 5 |
| `ng6` | 68.735 | 69.235 | " | " | NMOS finger 6 |
| `ng7` | 69.635 | 70.135 | " | " | NMOS finger 7 |
| `pg0` | 11.54 | 19.28 | 186.4 / 194.07 | 209.715 / 209.615 | PMOS fingers 0, 1 (leg P0) |
| `pg1` | 20.4 | 21.21 | " | " | PMOS finger 2 |
| `pg2` | 24.58 | 28.08 | " | " | PMOS finger 3 |
| `pg3` | 29.225 | 36.94 | " | " | PMOS fingers 4, 5 (leg P2; `prep` in `asig_out`) |
| `pg4` | 38.07 | 45.79 | " | " | PMOS fingers 6, 7 (leg P3) |
| `pg5` | 46.915 | 50.42 | " | " | PMOS finger 8 |
| `pg6` | 53.81 | 54.62 | " | " | PMOS finger 9 |
| `pg7` | 55.745 | 63.485 | " | " | PMOS fingers 10, 11 (leg P5) |
| `ana` | 19.73 | 37.975 | 292.1 / 292.01 | 309.805 / 309.715 | protected node of the resistor block; label at x 37.475 |

Exact values per pad, including the label points, are in the `.md` / `.json` files next to this one. The NMOS stubs
are 0.5 um wide at 0.9 um pitch in two groups at the side edges; the PMOS stubs are the wide Metal1/Metal2 straps over
the PMOS row, all ending at the same height. Everything above the stub tops is free (section 1).

## 6. Variant: resistor-and-diode block moved to the right edge (2026-12-01, not the default)

Asked for by the coordinator because the first pad-circuit arrays (`pmos_unit_array6` 52.3 x 116.8 um,
`pmos_unit_array4` 38.4 x 132.8 um) do not fit D0-D3. Layouts `layout/variants/cdm_right/<cell>_cdmr.gds.gz`, made by
`scripts/move_cdm.py layout/<cell>.gds.gz <cell> <scratch>/<cell>.gds.gz 19.6`, then
`scripts/rename_variant_cells.py layout/<cell>.gds.gz <scratch>/<cell>.gds.gz layout/variants/cdm_right` (below).

- **Only a horizontal move keeps the block on its rails.** Its five supply parts reach the Metal3 rails through its
  own Via2/Metal3 and through base-cell Via2 (one DVSS part rises on Metal2 to the DVSS rail 326-333). The rails run
  across the full width, so a move in x keeps every tap under the same rail; a move in y does not (section 16.3 of
  `docs/PAD_STRUCTURES.md`).
- Moved by +19.6 um: the block, the base cell's own Metal1/Via1/Metal2/Via2 of its nets (`ana` stub, the clipped
  wiring of its supply parts, the 30 Via2 of the DVSS tap at 326-333), the `ana` label (now at x 57.075). The limit
  is the moved Metal1 0.27 um from the right-edge VSS ring and the block's n-well 2.2 um from the edge.
- **PAD strap rerouted on Metal2:** the old strap (x 36.5-38.5) is kept up to y 212.1; a 2 um jog at y 210.1-212.1
  runs to x 56.1-58.1 and a new riser goes up into the moved block. Width 2 um as before.

| Name | x0 | y0 | x1 | y1 | Size (um) |
| --- | --- | --- | --- | --- | --- |
| D0' (device zone, one rectangle) | 2.5 | 209.75 | 39.75 | 346.75 | 37.25 x 137.0 = 5103 um2 (both pads) |
| D1' (below the block) | 39.75 | 209.75 | 72.5 | 264.5 | 32.75 x 54.75 |
| D2' (above the block) | 39.75 | 311.75 | 72.5 | 346.75 | 32.75 x 35.0 |
| Metal2 free, left strip | 2.25 | 212.5 | 39.0 | 350.0 | 36.75 x 137.5 (the jog takes y 210.1-212.1) |

All with the 2 um device margin of section 1. The hard edges of the strip are the left-edge VSS tap ring (COMP at x
about 0.5) and the moved block's n-well (x 41.9): 41.4 um. `pmos_unit_array4` (38.4 um) fits there only with about
1.5 um on each side, e.g. by sharing the block's n-well (DVDD) or with the DRC deck's actual spacings, not with the 2
um margins. **`pmos_unit_array6` (52.3 um) cannot fit beside the block in any horizontal position** (70 - 52.3 = 17.7
< 30.3 um of block), nor above or below it (137 - 116.8 = 20 < 43.2 um). For it, the block would have to be re-laid
as a narrow strip (about 15 um wide) or dropped.

Checks [V] (`verification/variants/cdm_right/`): Magic/netgen LVS against the unchanged reference netlists: match,
both pads (`<cell>.magic.lvs/<cell>.lvs.out`); KLayout DRC, PDK deck: `PL.8` 1 and `DCF.1a` 1 only
(`<cell>.klayout.lyrdb`); contact check of `scripts/pad_gut/gut_pad.py` (`named_contacts`: every contact of every named
net before and after, the moved ones shifted back): identical for DVDD, DVSS, PAD, VSS, `ana` and all stubs
(`<cell>.move_cdm.txt`). A first run without the base-cell Via2 left 30 Via2 uncovered (`V2.3b`); LVS had still
matched because that DVSS tap is redundant. Free zone: `docs/variants/cdm_right/free_zone_<pad>.{md,png}`.

**Cell names (2026-12-03, coordinator's request).** A chip GDS that holds both pad forms merges cells of the same
name. `scripts/rename_variant_cells.py` compares every cell of the variant with the default pad's cell of that name
(shapes and texts per layer, instances by child name, transformation and array), bottom-up, and gives each cell that
differs the suffix `_cdmr`; the file is named after the new top cell. Renamed, in both pads: the top cell
(`gf180_cm_io__asig_in` / `_out` -> `..._cdmr`; it carries the moved `ana` label) and the base cell
(`gf180_cm_io__asig_in_base` / `gf180_cm_io__asig_out_base` -> `..._cdmr`; moved Metal1/Via1/Metal2/Via2, PAD strap).
Every other cell, `comp018green_esd_cdm` and `comp018green_out_paddrv_4T_PMOS_GROUP` included, is identical to the
default pad's and to the PDK library's (`gf180mcu_ocd_io.gds`) and keeps its name. Checks [V]: flat XOR of the renamed
against the previous variant identical (30 layers, texts); the four pads read into one layout and written out, each top
cell XOR-identical to its own file (with the previous names the default `asig_in` picked up the variant's `ana` label);
LVS and DRC of the renamed files as above (`verification/variants/cdm_right/<cell>_cdmr.*`).

## 7. Rail straps (2026-12-01, in the default layouts and the variant)

The harness's pad-frame LVS found that inside the gutted pads the supply bands of one net were no longer joined
(gutting removed the logic that joined them): DVDD in 4 groups (bands up to 229 | 262-285 | 294-301 | 334-341), DVSS in
3 (up to 245 | 286-293, 302-309, 326-333 | 342-348.39), VDD in 2 (254-261 | 310-317); VSS was whole. A plain Magic
extraction then gives `DVDD_uq0..2`, `DVSS_uq0..1`, `VDD_uq0` [V] (`scripts/rail_groups.py`; plain extraction of the old
layout). `scripts/make_pad_layouts.py` step 4 adds three vertical Metal2 straps in the pad's top cell, each with Via2
under the Metal3 bands of its own net only (and only where the band's Metal3 covers the via by 0.06 um; the DVDD bands
have notches near x 72.5):

| Net | Metal2 strap x | y | Via2 |
| --- | --- | --- | --- |
| VDD | 0.75 - 1.95 | 254.0 - 317.0 | 36, under 254-261 and 310-317 |
| DVDD | 72.1 - 72.9 | 210.1 - 341.0 | 70, under 206-229, 262-285, 294-301, 334-341 |
| DVSS | 73.3 - 74.1 | 230.0 - 348.39 | 55, under 230-245, 286-293, 302-309, 326-333, 342-348.39 |

They lie outside the device zone and outside the free Metal2 lanes of sections 2 and 6, except that Metal2 at the
right edge is now taken from x 71.8 (default layouts: the Metal2 lane x 52.5-74.25 of section 2 ends at 71.8). [V]:
every supply one net (`rail_groups.py`: RAILS_JOINED, all four layouts); Magic/netgen LVS match with and without
`extract unique notopports`, one port per supply; KLayout DRC `PL.8` + `DCF.1a` only; `gut_pad.py` contact check
identical before and after (default layouts) and for the moved variant.

## 8. Wide pads (`gf180_cm_io__asig_in_w4_4`, `gf180_cm_io__asig_out_w4_4`; 2026-12-01, COMMON_RULES "Wide pads")

Symmetric, as decided by the owner (22:25): `scripts/make_pad_layouts.py ... --wide n` adds **n whole fill10 stripes on
each side**: rails-only copies of `gf180mcu_ocd_io__fill10` (`gf180_cm_io__fill10_rails`: Metal3, Via3, Metal4, Via4,
Metal5; XOR 0 against the PDK on those layers) at pad-local x -10(k+1) and 75+10k. The 75 um pad is unchanged in its own
coordinates (bond pad centred, at its chip position; stubs, replica legs, resistor-and-diode block, rail straps,
core-side pins); abutment box (-10n, 0, 75+10n, 350), cell `<pad>_w<n>_<n>`: the construction and names of
`custom_pads/tools/make_wide_pad.py` in the harness patch (`docs/migration/padframe-fillers/fork_patches/0001`). The
rails continue by abutment into the remaining fillers. **n = 4 for both slot 16 pads: 155 x 350 um**
(`layout/<pad>_w4_4.gds.gz`); n stays a parameter (`--wide lo,hi` for different counts per side). The one-sided build
of commit `d1c6569` (stripes at x > 75 only, cell `<pad>_w`) stays available as `--wide-onesided n10[,n5]` (owner's
request); it reproduces that commit's layouts exactly [V, flat XOR], but the pads in use are the symmetric ones.

Free rectangles of the 155 um pads, pad-local coordinates (`docs/wide/free_zone_<pad>_w4_4.{md,png}`; rules of section 1
plus 2 um for devices and 0.5 um for metal from the cell's side edges, the neighbouring fillers not being in the layout):

| Zone | x0 | y0 | x1 | y1 | Size | Note |
| --- | --- | --- | --- | --- | --- | --- |
| EL (low-x strip, devices) | -38.0 | 66.0 | -2.25 | 348.0 | 35.75 x 282 = 10082 um2 | 2 um from the cell edge and from the pad's VSS tap ring (x 0-0.5) |
| EH (high-x strip, devices) | 77.25 | 66.0 | 113.0 | 348.0 | 35.75 x 282 = 10082 um2 | 2 um from the pad's VSS tap ring (x 74.5-75) and the cell edge |
| EL, EH (Metal1, Metal2) | -39.5 / 75.5 | 66.0 | -0.5 / 114.5 | 350.0 | 39 x 284 each | nothing on Metal1/Metal2 there yet |
| D0-D3 (pad part) | | | | | as section 1 | unchanged |

Devices about 20160 um2 in the two strips plus 7960 um2 in the pad part. The rail bands continue through both strips
at the same y (section 3); Via2 taps are possible anywhere in the strips. The pad's VSS tap ring separates the strips
from the pad part (it stays, with the rail straps of section 7).

Checks [V] (`verification/wide/`, `verification/lvs/harness_<pad>_w4_4.magic.lvs/`,
`verification/drc/harness_<pad>_w4_4.klayout.lyrdb`): one net per supply (`rail_groups.py`); Magic/netgen LVS against the
pads' subcircuits: match with and without `extract unique notopports` (plain extraction: one port per supply); KLayout
DRC, PDK deck: only coverage rules (`PL.8`, `DCF.1a` 3, `DCF.1b`, `M1.4`, `M2.4`: die densities, the empty strips);
`gut_pad.py` contact check identical, 75 against 155 um. Harness views carry the `_w4_4` cells (LEF `ORIGIN 40 0`,
`SIZE 155 BY 350`, `FIXED_BBOX -8000 0 23000 70000`); Magic round trip identical; with the harness patch 0001 applied to
a scratch copy of the fork: `pad_edge_check.py --pins --absorb 4,4` `EDGE_SUMMARY ok`, `pad_abutment_check_custom.tcl`
`WIDE ... absorbs 4 + 4 fill10`, `CUSTOM_OK`, both pads.

**Note for the harness patch:** `make_wide_pad.py` copies the pad's `.mag` text and removes its `GDS_*` properties, so
Magic writes the pad's top cell from the `.mag` geometry. Built that way from the 75 um views, the wide cell differs
from this folder's `_w4_4` GDS [V, flat XOR]: `ESD_MK` (24/5, 2754 um2 over the output transistors) is lost, and three
36/10 label boxes at the core edge (x 5.97, 10.33, 70.86) become Metal2 (36/0). The `_w4_4` views here keep `GDS_FILE`
and are copied verbatim; use them, or let `make_wide_pad.py` instance the 75 um pad instead of copying its text.

## 9. Orphaned pin boxes removed (2026-12-03)

l2-output-pad found 8 Metal2 islands that Magic marks FLOATING in `gf180_cm_io__asig_out_wr4_4`. They are the 36/10 boxes
of the stock pad's digital pins in the pad's top cell (`gf180mcu_ocd_io__bi_24t`: CS PU PD IE SL A OE Y;
`gf180mcu_ocd_io__in_c`: PU PD Y). Gutting removed the Metal2 (36/0) stubs under them and their texts, not the boxes.
They are the same three boxes as in the note above. `scripts/make_pad_layouts.py` step 3 now deletes every top-cell
36/10 box or polygon with no 36/0 under it. Texts and every other shape stay.

| Pad forms | Boxes deleted (0.38 um wide each), x0 in um |
| --- | --- |
| `gf180_cm_io__asig_in`, `_w4_4`, `_cdmr` (and l2-input-pad's `_wr4_4`, built from `_w4_4`) | 3, y 348.705-349.850: 5.965, 10.330, 70.860 |
| `gf180_cm_io__asig_out`, `_w4_4`, `_cdmr` (and l2-output-pad's `_wr4_4`) | 8, y 348.795-349.760: 3.360, 5.965, 10.330, 11.385, 68.670, 69.400, 70.130, 70.860 |

Checks [V]: before the change, the script rebuilt every committed form XOR-identical, and l2-input-pad's and
l2-output-pad's `make_pad_lohi.py` / `make_pad_wr.py` (run unchanged in a scratch copy of the tree) rebuilt the archived
`_wr4_4` files XOR-identical. After it, a flat XOR old against new, per layer, for all eight forms: only 36/10 differs,
by exactly the boxes in the table, all of them removed; the other 29 layers and all texts are unchanged. Magic/netgen
LVS of the pads: unchanged (match). The harness views (`harness/gf180_cm_io/`, now h-harness's) still carry the boxes
until they are regenerated.
