# art/: layout art for slot 16 (GF180MCU, gf180mcuD)

Two separate pieces of floating metal art for slot 16 of the Chipalooza GF180 harness, plus the floorplan that keeps room for the slot's circuit.

| piece | what | layers | size (um) |
|---|---|---|---|
| `aloisius_art.gds` (cell `aloisius_art`) | the QSL card with a winged Aloisius: lettering "Luhja, sag i!", Aloisius redrawn in ligne claire with wings and the cap label "ALOISIUS", the bear with the "IOH 19:5" pack, the scroll with "O TEMPORA!  O MORES!" set along its curve, the call sign "DM 6 ET". Layers in the picture's own order: Metal1 bear / wings / scroll curls, Metal2 skin, Metal3 red, Metal4 gold, Metal5 all black line work | Metal1..Metal5 | 137.2 x 206.4 (half the slot height) |
| `papst_text.gds` (cell `papst_text`) | the text "WIR SIND PAPST" | Metal5 (the 1.1 um top metal) | 455.25 x 37.35 |
| `slot16_with_art.gds` | a copy of the harness' `slot16_wrapper.gds` with both pieces placed per `floorplan.json` | | 1274.27 x 412.71 |
| **`../gds/slot_16.gds`** (top cell `slot_16`) | **the file the harness reads for slot 16**: the harness fork's dummy slot (pin stubs for the `custom_padframe` wrapper) with both pieces placed; made and checked by `make_slot16.sh` (`slot_16_verify_report.md`). How to use it in a harness build: `ART_NOTES.md`, "Getting the art into a harness build" | | 1274.27 x 412.71 |

Both pieces are floating (no vias, no labels, no connection to anything). Each keeps the dummy fill out of its box by itself: a PMNDMY marker (152/5) for metal and poly fill; against the dummy COMP, `aloisius_art` has a regular active background (p+ squares on COMP 22/0 / Pplus 31/0, no NDMY), `papst_text` has two NDMY tiles (111/5) with the gap the rules require.
Reasons, numbers and every assumption: `ART_LAYERS.md`, `ART_NOTES.md` (repository root). Verification: `verify_report.md`, `fill_test` rows in it.

## Re-run

```sh
export PDK_DRC_DIR=/path/to/gf180mcuD/libs.tech/klayout/tech/drc      # wafer.space gf180mcu checkout, see gf180_rules.py
art/run_all.sh [out_dir]
```

Needs python3 with `klayout`, `numpy`, `opencv-python-headless`, `scikit-image`, `Pillow`, `cairosvg`, `docopt-ng`, `klayout` on the PATH, and the harness checkout named in `floorplan.json`.
The scripts, in order: `prepare_card.py` (composes the card; the figure comes from `aloisius_vector.py`, the ligne-claire redrawing of Aloisius), `segment_card.py` (colour classes
and contact analysis), `build_aloisius.py` (uses `semantic.py`: regions, depth order, contours, underlay), `build_papst.py`, `merge_slot16.py` (floorplan checks and the merged GDS),
`preview_aloisius.py` (previews read back from the GDS: `aloisius_preview.png`, `aloisius_side_by_side.png`, `aloisius_layers.png` = the five metals one by one), `preview_slot16.py`,
`klayout_screenshot.py` (KLayout's own rendering, headless: `aloisius_klayout.png`), `verify_slot16.py` (XOR, DRC, fill test).
`gf180_rules.py` reads layer numbers and rule values from the PDK's DRC deck; `artlib.py` holds the raster-to-polygon routines.

A KLayout picture of any part: `python3 art/klayout_screenshot.py art/aloisius_art.gds out.png [x0 y0 x1 y1 in um] [--width W] [--markers]`.

## Inputs (`source/`)

`QSL.svg` (the card; embeds the wing-less Aloisius PNG and the lettering PNG, the bear and scroll are vector paths, the other texts are live text) and
`aloisius_with_wings_luhja.jpg` (Aloisius with wings: the model for the redrawn figure; the registration onto the card and the curve of the cap's brim are measured in it).
`card_winged.png` (the composed card), `card_layers.npz`, `card_classes.png`, `card_semantic.png` and `card_argent_contours.png` are generated.
