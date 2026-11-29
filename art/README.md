# art/: layout art for slot 16 (GF180MCU, gf180mcuD)

Two separate pieces of floating metal art for slot 16 of the Chipalooza GF180 harness, plus the floorplan that keeps room for the slot's circuit.

| piece | what | layers | size (um) |
|---|---|---|---|
| `aloisius_art.gds` (cell `aloisius_art`) | the QSL card with a winged Aloisius: lettering "Luhja, sag i!", Aloisius with wings and the cap label "ALOISIUS", the bear with the "IOH 19:5" sign, the scroll with "O TEMPORA!  O MORES!" set along its curve, the call sign "DM 6 ET" | Metal1..Metal5 | 137.2 x 206.4 (half the slot height) |
| `papst_text.gds` (cell `papst_text`) | the text "WIR SIND PAPST" | Metal5 (the 1.1 um top metal) | 455.25 x 37.35 |
| `slot16_with_art.gds` | a copy of the harness' `slot16_wrapper.gds` with both pieces placed per `floorplan.json` | | 1274.27 x 412.71 |

Both pieces are floating (no vias, no labels, no connection to anything). Each carries its own dummy-fill exclusion markers (NDMY 111/5, PMNDMY 152/5).
Reasons, numbers and every assumption: `ART_LAYERS.md`, `ART_NOTES.md` (repository root). Verification: `verify_report.md`, `fill_test` rows in it.

## Re-run

```sh
export PDK_DRC_DIR=/path/to/gf180mcuD/libs.tech/klayout/tech/drc      # wafer.space gf180mcu checkout, see gf180_rules.py
art/run_all.sh [out_dir]
```

Needs python3 with `klayout`, `numpy`, `opencv-python-headless`, `scikit-image`, `Pillow`, `cairosvg`, `docopt-ng`, `klayout` on the PATH, and the harness checkout named in `floorplan.json`.
The scripts, in order: `prepare_card.py` (composes the card), `segment_card.py` (colour classes and contact analysis), `build_aloisius.py`, `build_papst.py`,
`merge_slot16.py` (floorplan checks and the merged GDS), `preview_aloisius.py`, `verify_slot16.py` (XOR, DRC, fill test).
`gf180_rules.py` reads layer numbers and rule values from the PDK's DRC deck; `artlib.py` holds the raster-to-polygon routines.

## Inputs (`source/`)

`QSL.svg` (the card; embeds the wing-less Aloisius PNG and the lettering PNG, the bear and scroll are vector paths, the other texts are live text) and
`aloisius_with_wings_luhja.jpg` (Aloisius with wings, from which the wings are cut). `card_winged.png`, `card_layers.npz` and `card_classes.png` are generated.
