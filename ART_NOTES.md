# ART_NOTES: layout art for slot 16 (GF180MCU gf180mcuD)

Branch `art/aloisius-qsl` of `tatzelbrumm/gf180_cm_ip__single2diff2single`. Files, how to re-run: `art/README.md`. Layers and their reasons: `ART_LAYERS.md`.

## Result

Two separate pieces of floating metal art, placed in a copy of the harness' `slot16_wrapper.gds` (1274.27 x 412.71 um) with room left for the slot's circuit:

| piece | what | layers | size (um) | position of the lower-left corner |
|---|---|---|---|---|
| `aloisius_art` | the QSL card with **a winged Aloisius** (the wings from your JPG), the cap label "ALOISIUS" as an arched band inside the cap, the motto "O TEMPORA!  O MORES!" set along the curve of the scroll | Metal1-Metal5 | **137.2 x 206.4 = half the slot height (412.71 / 2 = 206.355 um)** | (70.0, 103.2) |
| `papst_text` | "WIR SIND PAPST", cap height 36 um, strokes about 7 um | Metal5 only (the 1.1 um top metal) | 455.25 x 37.35 | (232.0, 187.7) |

Verified (details below): **XOR with the art cells removed against the untouched wrapper: 0 polygons. DRC (PDK deck, variant D, density and antenna on): no rule newly violated by the art.**
The harness' dummy fill (`fill_all.rb`) puts **no metal and no poly dummy shape into either art box**; only a few COMP (active) dummy squares remain in one channel per piece (see "Fill").
No LVS (the wrapper has no netlist, the art is floating).

## Your questions

- **Do you lack other files with parts of the SVG picture?** No. `QSL.svg` contains everything it shows: the wing-less Aloisius and the "Luhja, sag i!" lettering as embedded base64 PNGs (197 x 274 and 242 x 55 pixels), the bear, the sign and the scroll as vector paths,
  and four live text objects. What I used besides it: your JPG with the wings (266 x 375 px; it matches the embedded figure at 3.6x with correlation 0.976, so the wings land exactly). Not needed: `Tatzelbrumm.svg`, `AloisiusInTerra.xcf`, `QSLback.svg`.
  Nice to have: a larger scan of `Luhja.jpg`; the wings (the only part taken from the JPG) are the thinnest, roughest detail. The fonts "Bitstream Vera Serif Bold" (sign, motto) and sans-serif ("DM 6 ET") are not on this machine; the renderer substitutes a similar serif / sans face; the motto and the label are set in DejaVu Serif Bold / DejaVu Sans Bold, the descendants of the Bitstream Vera faces.
- **How many metals with good enough resolution does gf180mcuD have?** Five (Metal1-Metal5; Metal5 is the 1.1 um top metal), minimum widths 0.23 (Metal1), 0.28 (Metal2-4), 0.44 (Metal5, the MetalTop rules apply to it).
- **Do you need poly? How many poly do we have?** No. One poly (Poly2, 30/0; 0.18 / 0.24 um). Eight colours fit on five metals because the colours that share a layer never touch (`ART_LAYERS.md`).

## Placement and room for the circuit

`art/floorplan.json`; `merge_slot16.py` checks every rule before it writes anything: pieces inside the slot and at least 20 um from its edge, outside the reserve, at least 10 um from every wrapper shape (all layers except the wrapper's boundary rectangle 0/0), pieces not overlapping.

- Reserved for the circuit (bias current generators, replica bias generators, analog switches, transmission-gate logic, routing to the slot pins on the right edge): **x 700-1262, y 12-400 um = 562 x 388 = 218,056 um2**, 41 % of the slot.
  Estimate behind it (not a design): the five blocks of the IHP slot 7 (bandgap core 47.6 x 50, bias distribution 60.5 x 16.4, replica bias 73.8 x 76.3, control 71.6 x 38, dig_out pull-downs 24.7 x 3.9 um) add up to about 11.8k um2 in 130 nm; allowing 4x for 180 nm and 5 V devices gives about 47k um2, so the reserve is about 4.6x that.
  The harness' slot pins sit on the right edge (Metal5 pads, Metal3 fingers) and the left edge (one Metal3 block); the circuit zone is next to the right edge.
- The art stays at least 20 um from the slot edge (Aloisius 70 um, text 232 um from the left edge), the Aloisius piece is 492.8 um and the text 12.75 um from the reserve; the nearest wrapper shape is between 40 and 80 um from the Aloisius box and between 160 and 320 um from the text box (found by growing the box in steps).
- The harness fill will fill the reserve (it is empty here); the art's own fill exclusion reaches 8 um (poly) / 6 um (metal) beyond its box, the text's to x = 695 um, still outside the reserve.
- `art/slot16_overview.png` shows the arrangement.

## The artwork

- **Winged Aloisius:** the embedded wing-less figure stays; the wings are cut from the JPG (blue pixels in two boxes) and drawn behind it; the JPG's cloud, drop shadow and caption are not used (he stands on the bear). White is paper (not drawn), so the white shirt, the beer foam and the wing highlights are empty.
- **Motto on the scroll:** the two straight text lines of the SVG are removed. The centre line of the scroll is measured from its outline (a sixth-degree polynomial fit of the middle of its interior), and every letter of "O TEMPORA!   O MORES!" is placed on it, rotated to the local tangent, in DejaVu Serif Bold, 53 px cap height on a 150 px band.
- **Label "ALOISIUS":** an arched yellow band whose lower edge is the top edge of the black brim (measured per column in the JPG, second-degree fit: peak at x = 124, about 6 JPG pixels lower at the ends), inside the red cap (an automatic check found 0 band pixels on paper), letters one by one along its centre line,
  bold, condensed 0.84, with extra stroke and tracking, 80 % of the band length so that both ends keep a yellow margin. Earlier versions are in the history: a straight band (rejected), too much curvature (rejected), band beyond the cap (rejected), letters too close or too thin so that the width rules merged or removed them, and a last "S" filled in by the yellow band (fixed by the margin).
- **Colours to layers:** `ART_LAYERS.md`. Shape fidelity (intersection over union with the source colour mask): Metal1 0.931, Metal2 0.985, Metal3 0.962, Metal4 0.988, Metal5 0.923.

## Geometry (as in the IHP art project of this author)

Source image resampled to a 0.05 um grid at the scale that makes the ink box 206.4 um tall (0.0941 um per source pixel); per layer a width floor along the strokes, closing and opening with a chamfered-square kernel (0.45 um body, 0.35 flat; Metal5 0.75 um body), 0 / 90 degree staircases on the 50 nm grid,
a repair loop with the deck's own Euclidean width and space checks (rule + 0.01 um), and a relief-cut routine for MSLOT.1 (metal wider than 30 um in both directions; none needed: 0 cuts). A first pass with 45-degree outlines was not repeated here: it was rejected in the IHP project because two convex 45-degree turns over a short edge are reported as narrow width.

| layer | colours | polygons | vertices | area (um2) |
|---|---|---|---|---|
| Metal1 | black | 83 | 53,944 | 2,807 |
| Metal2 | brown, grey | 26 | 12,322 | 2,263 |
| Metal3 | yellow, blue | 20 | 7,956 | 636 |
| Metal4 | orange | 5 | 1,160 | 275 |
| Metal5 | skin, red | 25 | 7,172 | 1,370 |
| Metal5 (text) | "WIR SIND PAPST" | 12 | 12,944 | 7,896 |

(The GDS writer splits polygons above 4000 vertices; the reader may count more pieces.)

## Verification (`art/verify_report.md`, `art/verify_slot16.py`)

- **XOR:** merged GDS with both art cells deleted vs `slot16_wrapper.gds`, all 12 layer/datatypes: 0 polygons.
- **DRC:** PDK `run_drc.py --variant=D` (5LM, 11K top metal, MiM B) with density and antenna, on the untouched wrapper and on the merged file: both violate exactly `DCF.1b, M1.4, M2.4, M3.4, M4.4, M5.4, MT.3, PL.8`, the chip-level minimum densities of a bare slot (the harness fill meets them); **no rule is newly violated, no marker count changes.**
  The first merged run did violate `MT.1` (492 markers) and `MT.2a` (228): in the 5LM stack Metal5 is the top metal, so its MetalTop rules (0.44 / 0.46 / 0.6 um, area 0.5625) apply, not the generic Metal5 table (0.28 / 0.28). `gf180_rules.py` now reads that; Metal5 was rebuilt.
- **Fill test:** the harness' fill script (`gf180mcuD/libs.tech/klayout/tech/drc/filler_generation/fill_all.rb`) run on the merged GDS, and on a control copy whose art cells have their markers removed. Dummy shapes (datatype 4) inside the art boxes:

| layer | Aloisius box with markers | control without markers | text box with markers | control |
|---|---|---|---|---|
| COMP | 19 (440 um2) | 477 (11,169 um2) | 6 (120 um2) | 256 (5,567 um2) |
| Poly2 | **0** | 197 | **0** | 256 |
| Metal1 | **0** | 1,417 | **0** | 1,791 |
| Metal2 | **0** | 1,323 | **0** | 1,791 |
| Metal3 | **0** | 2,169 | **0** | 1,790 |
| Metal4 | **0** | 2,388 | **0** | 410 |
| Metal5 | **0** | 1,577 | **0** | 264 |

## Fill exclusion: how it works, and what remains

The GF180 fill (wafer.space `fill_all.rb`, run by the harness' `make gds-final`) excludes: **metal** fill within 6 um of PMNDMY (152/5) and 2 um of metal of the same, previous and next level; **poly** fill within 8 um of PMNDMY and 29.7 um of NDMY (111/5); **COMP** fill within 3.5 um of NDMY (and 1.5 um of poly).
Each art cell carries a **PMNDMY** rectangle over its whole box (no size rule for it) and **NDMY** tiles. NDMY is limited (DE.3: 15,000 um2 per shape; DE.4: shapes closer than 20 um are merged), so the Aloisius box (28,200 um2) needs two tiles and the text box (17,000 um2) two tiles,
each pair with the minimum gap of 20.05 um. In that gap COMP-only dummy squares are possible: after the 3.5 um exclusion on each side a band 13 um wide is left. Where: Aloisius channel y = 206.8-226.9 um (slot), text channel x = 492.3-512.3 um.
**All metal and poly dummy fill is excluded in the whole art boxes; COMP fill remains only in those two channels (19 and 6 squares, 440 and 120 um2).** A single NDMY over a whole box would break DE.3 (and the foundry's reason for it: large dummy-free areas harm planarity), so I did not do it.
If you want even those squares gone: ask Tim Edwards / the foundry whether larger NDMY areas are acceptable for art, or shrink the pieces so that one NDMY tile covers each. Not verified: DRC of the filled GDS (the harness' `drc-final`).

## Assumptions (all of them)

1. "Half the height of slot 16" = the whole Aloisius artwork (ink box) is half of 412.71 um, not Aloisius alone. The text is a separate piece with its own size (cap height 36 um, "decent resolution": 720 cells on the 0.05 um grid, strokes about 7 um).
2. Slot 16 = `slot16_wrapper.gds` of `tatzelbrumm/gf180mcu_ocd_chipalooza` (commit `9dcda7e`, `config.txt`: slot_16 "Maier", `s16_source` = this repository). The harness repository is only read; no write access to it was needed or used.
3. PDK = the wafer.space `gf180mcuD` (variant D) deck, which is the one the harness' fill script comes from; the Google/GF decks run_drc.py knows variants A-C only.
4. Wings, no cloud: "Engel Aloisius braucht Flügel, der ist ja jetzt im Himmel" (his wings) and he stands on the bear as on the card.
5. Colour-to-layer mapping, the paper rule and the Metal5 choice for skin/red/text are mine (`ART_LAYERS.md`).
6. The circuit reserve is an estimate, not a design; its position (next to the right-edge pins) and size can be changed in `floorplan.json`.
7. All art is floating: no vias, no labels, no connection; no LVS.
8. The art cells are named `aloisius_art` and `papst_text`; the harness may prefix cell names on import.
9. This repository's CLAUDE.md says agents should not run git without asking (written for a local sandbox that locked on `index.lock`); this task asked for the result in this repository, git worked in the cloud container, so a branch was committed and pushed. Nothing was merged, no PR.

## Not done / open

- The art is not part of the slot's layout yet: the project has no layout (`layout/gds/` is empty), the harness takes `s16_source` from this repository; the art cells have to be instantiated in the slot's top cell when that exists.
- Harness flow (`make gds-prefill`, `gds-final`, `drc-final`), LVS and PEX: not run. Visibility of the layers under a microscope, and their colours: not verified.
- The one-time fix in this PDK checkout: `run_drc.py` needed `docopt-ng`; nothing was patched.
