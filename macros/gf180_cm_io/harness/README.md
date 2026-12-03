# Harness views of the gutted pads (item 5 of task G1-pad-devices)

`gf180_cm_io/` here has the form of `custom_pads/gf180_cm_io` on branch `custom_padframe` of
`tatzelbrumm/gf180mcu_ocd_chipalooza` (its `custom_pads/README.md`): `gds/ mag/ lef/ spice/ verilog/`. Nothing was pushed
to the fork; to use these views there, replace that folder's contents with this folder's.

| View | What | Made by |
| --- | --- | --- |
| `gds/<cell>.gds` | the delivered pad layout (`macros/gf180_cm_io/layout/<cell>.gds.gz`) with the bond pad label `PAD` renamed `pad`, the core-side pins added as Metal2 stubs at the core edge (0.38 um wide, y 348.4-350, x = 20, 25, 30 ... um, as the fork's placeholders) with Metal2 labels, and the internal stub labels (`ng*`, `pg*`, `nrep`, `prep`, `ana`) removed. Uncompressed, because the `.mag` views point to it | `scripts/make_harness_views.py` |
| `mag/<cell>.mag` | the two pads, their base cells and the replica block, read from that GDS by Magic with `gds readonly true`; `GDS_FILE ../gds/<cell>.gds`, so Magic copies these cells verbatim; the PDK cells by `$PDKPATH/libs.ref/gf180mcu_ocd_io/mag`. Top cells carry `LEFclass PAD INOUT`, `LEFsite GF_IO_Site`, `LEFsymmetry X Y R90`, `FIXED_BBOX 0 0 15000 70000` | same |
| `lef/<cell>.lef` | Magic `lef write -hide`, from the saved `.mag` files | same |
| `spice/gf180_cm_io.spice` | `.subckt <cell> DVDD DVSS VDD VSS pad <core pins>` with the pad's devices inline (from `netlist/schematic/<cell>.spice`), the core pins unconnected | same |
| `verilog/gf180_cm_io.v` | one module per pad, port directions as seen from the pad (read by the fork's `scripts/parse_config.py`) | same |

Pin lists (`docs/MIGRATION_ASSESSMENT_AND_PLAN.md` section 3): `gf180_cm_io__asig_in`: `outp outn` out, `vcm vref` in,
`iref` inout, `en_3v3 en_3v3_b` in. `gf180_cm_io__asig_out`: `vinp vinn vref` in, `iref` inout, `en_3v3 en_3v3_b` in.

**State:** the pads contain only the protection and output devices and, in the output pad, the replica legs. The
core-side pins connect to nothing inside the pads yet, and the output transistor gates are open: as the fork's
placeholders, these views are not for tapeout as they are. They are regenerated when the pad circuits are placed
(`python3 -I scripts/make_harness_views.py harness/gf180_cm_io <scratch dir>` from `macros/gf180_cm_io`, needs Magic
8.3.706 and the PDK).

Wide pads `gf180_cm_io__asig_in_w4_4` / `__asig_out_w4_4` (4 fill10 stripes on each side, 155 x 350 um, abutment
-40 0 115 350, `docs/ROOM_AND_LAYERS.md` section 8) are in the library next to the 75 um cells, which stay as the
fallback; the shared sub-cells copy from the 75 um GDS files. With the harness patch 0001 of
`docs/migration/padframe-fillers/fork_patches/` (branch `claude/padframe-fillers`): edge check `--absorb 4,4` ok,
abutment check `WIDE ... absorbs 4 + 4`, `CUSTOM_OK`; without it the fork's checks reject them for the width only.
These views keep `GDS_FILE`; the patch's `make_wide_pad.py` would drop it for the top cell (section 8 there).

Regenerated after the rail straps (`docs/ROOM_AND_LAYERS.md` section 7), with the rectangle-label fix of h-harness
(`aeab8ef`) in `scripts/make_harness_views.py`.

Regenerated 2026-12-03 from `migration` `a1e5727e`, after the orphaned digital-pin 36/10 boxes were removed from the
pad layouts (`36276de7`, `docs/ROOM_AND_LAYERS.md` section 9). Flat XOR against the previous views: only 36/10 differs,
3 boxes (1.305 um2) per input pad and 8 (2.934 um2) per output pad, all removed; labels identical. The top cells' `.mag`
files lose those Metal2 rectangles, and the core-pin port indices shift down by 3 or 8; the number of ports is unchanged.
The LEF Metal2 obstructions at the core edge now end at y 348.39 (before: 349.85 / 349.76). Base cells, replica block,
spice and verilog are unchanged. Magic round trip identical; LVS (plain extraction) match, reports unchanged.

## Checks (2026-12-01)

| Check | Result |
| --- | --- |
| Magic writes the GDS from the `.mag` views, from another working directory (`addpath .../mag`, `load`, `gds write`), flat XOR against `gds/<cell>.gds`, all layers and texts (`scripts/xor_gds.py`) | identical, both pads; all five own cells copied verbatim from `GDS_FILE` |
| the same with a `.gds.gz` in `GDS_FILE`, or without `GDS_FILE` | **not** identical: Magic then writes the cells from the `.mag` geometry and loses `ESD_MK` (24/5) and some Metal2 pin geometry. Hence the uncompressed GDS |
| Magic + netgen LVS of `gds/<cell>.gds` against `spice/gf180_cm_io.spice` (`scripts/lvs_magic.sh`, since the rail straps with `NOTOPPORTS=0`, the harness's plain extraction) | match, both pads, one port each for DVDD DVSS VDD VSS (`verification/lvs/harness_<cell>.magic.lvs/`) |
| KLayout DRC, PDK deck, gf180mcuD, deep | `PL.8` 1, `DCF.1a` 1 (die coverage), both pads (`verification/drc/harness_<cell>.klayout.lyrdb`) |
| fork's `custom_pads/tools/pad_edge_check.py --pins` | `EDGE_SUMMARY ok` for both; the Metal2 VSS rail warnings are those its README attributes to the PDK pads |
| fork's `custom_pads/tools/pad_abutment_check_custom.tcl` with `CUSTOM_PAD_DIRS=.../mag` | `CUSTOM_OK` for both pads (75 x 350 um, ports `DVDD DVSS VDD VSS pad` and the core pins with their directions); `custom_bad 3` are the three sub-cell views (base cells, replica block), which the script also takes for pads. Either the script skips `.mag` files without a Verilog module, or the sub-cells move to a second directory on the search path |
