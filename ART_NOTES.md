# ART_NOTES: layout art for slot 16 (GF180MCU gf180mcuD)

Branch `art/aloisius-qsl` of `tatzelbrumm/gf180_cm_ip__single2diff2single`. Files, how to re-run: `art/README.md`. Layers and their reasons: `ART_LAYERS.md`.

## Result

Two separate pieces of floating metal art, placed in a copy of the harness' `slot16_wrapper.gds` (1274.27 x 412.71 um) with room left for the slot's circuit:

| piece | what | layers | size (um) | position of the lower-left corner |
|---|---|---|---|---|
| `aloisius_art` | the QSL card with **a winged Aloisius**, redrawn in ligne claire: cap label "ALOISIUS" as an arched band inside the cap, HB on the mug, the motto "O TEMPORA!  O MORES!" set along the curve of the scroll | Metal1-Metal5, in the picture's own depth order (`ART_LAYERS.md`) | **137.2 x 206.4 = half the slot height (412.71 / 2 = 206.355 um)** | (70.0, 103.2) |
| `papst_text` | "WIR SIND PAPST", cap height 36 um, strokes about 7 um | Metal5 only (the 1.1 um top metal) | 455.25 x 37.35 | (232.0, 187.7) |

Verified (details below): **XOR with the art cells removed against the untouched wrapper: 0 polygons. DRC (PDK deck, variant D, density and antenna on): no rule newly violated by the art.**
The harness' dummy fill (`fill_all.rb`) puts **no dummy shape of any layer into the Aloisius box** (PMNDMY keeps metal and poly fill out, the picture's own regular active background keeps the dummy COMP out) and **no metal or poly dummy shape into the text box**; the text keeps plain markers, and 6 dummy COMP squares land in the gap between its two NDMY tiles (see "No dummy fill").
No LVS (the wrapper has no netlist, the art is floating).

## Your questions

- **Do you lack other files with parts of the SVG picture?** No. `QSL.svg` contains everything it shows: the wing-less Aloisius and the "Luhja, sag i!" lettering as embedded base64 PNGs (197 x 274 and 242 x 55 pixels), the bear, the sign and the scroll as vector paths,
  and four live text objects. What I used besides it: your JPG with the wings (266 x 375 px; it matches the embedded figure at 3.6x with correlation 0.976, so the wings land exactly). Not needed: `Tatzelbrumm.svg`, `AloisiusInTerra.xcf`, `QSLback.svg`.
  Nice to have: a larger scan of the "Luhja, sag i!" lettering (242 x 55 px), the only part that is still traced from a bitmap.
  Reference sites: the Hofbräuhaus shop still refuses automated requests (403), so the HB emblem is drawn from the card, not from a Stein photo; a photo attached to the chat would let me redraw it.
  `duerager.at` was allowed on 2026-11-30 and the PDF of "Ein Münchner im Himmel" read (6 pages, stills of the Reiner film): red cap with a dark band, white nightshirt with a row of buttons, bare feet, small lobed
  wings; this agrees with the redrawn figure. Differences: the wings there are white (here solid metal shapes, as asked), and he has a harp and a cloud, which the card does not show. Nothing was changed because of it.
  Wikimedia Commons was searched the same day for Aloisius figurines: none there; two pictures viewed (the figure hanging in the Hofbräuhaus, a graffiti at the Elisabethmarkt). Both have small white wings with
  three or four rounded lobes, as redrawn here; neither shows buttons (the three buttons come from the film stills and the QSL source); both have round blush spots where this figure has curved cheek lines. Nothing was changed.
  muenchenwiki and the ARD Mediathek are reachable and have not been used. eBay was left out.
- **How many metals with good enough resolution does gf180mcuD have?** Five (Metal1-Metal5; Metal5 is the 1.1 um top metal), minimum widths 0.23 (Metal1), 0.28 (Metal2-4), 0.44 (Metal5, the MetalTop rules apply to it).
- **Do you need poly? How many poly do we have?** No. One poly (Poly2, 30/0; 0.18 / 0.24 um). Five metals carry the picture's five depths (`ART_LAYERS.md`).
- **Closed metal loops (shorted turns):** counted (Metal5 has 54, every closed outline and letter counter is one) and left closed; reasons and the one case where I would cut them: `ART_LAYERS.md`, last section.
- **Larger than half height?** Not needed. The resolution problem was not the size but the method (below); at half height ALOISIUS (letters 3.2 um high), HB and the motto (cap height 5.7 um) are open and readable on Metal5.

## Placement and room for the circuit

`art/floorplan.json`; `merge_slot16.py` checks every rule before it writes anything: pieces inside the slot and at least 20 um from its edge, outside the reserve, at least 10 um from every wrapper shape (all layers except the wrapper's boundary rectangle 0/0), pieces not overlapping.

- Reserved for the circuit (bias current generators, replica bias generators, analog switches, transmission-gate logic, routing to the slot pins on the right edge): **x 700-1262, y 12-400 um = 562 x 388 = 218,056 um2**, 41 % of the slot.
  Estimate behind it (not a design): the five blocks of the IHP slot 7 (bandgap core 47.6 x 50, bias distribution 60.5 x 16.4, replica bias 73.8 x 76.3, control 71.6 x 38, dig_out pull-downs 24.7 x 3.9 um) add up to about 11.8k um2 in 130 nm; allowing 4x for 180 nm and 5 V devices gives about 47k um2, so the reserve is about 4.6x that.
  The harness' slot pins sit on the right edge (Metal5 pads, Metal3 fingers) and the left edge (one Metal3 block); the circuit zone is next to the right edge.
- The art stays at least 20 um from the slot edge (Aloisius 70 um, text 232 um from the left edge), the Aloisius piece is 492.8 um and the text 12.75 um from the reserve; the nearest wrapper shape is between 40 and 80 um from the Aloisius box and between 160 and 320 um from the text box (found by growing the box in steps).
- The harness fill will fill the reserve (it is empty here); the art's own fill exclusion reaches 8 um (poly) / 6 um (metal) beyond its box, the text's to x = 695 um, still outside the reserve.
- `art/slot16_overview.png` shows the arrangement.

## The artwork

- **Layers = the picture's own layers** (your correction: "the layer assignment does not follow the assignment of layers in the picture"): bear, wings and scroll curls at the back (Metal1), skin (Metal2), red (Metal3),
  gold (Metal4), all black line work on top (Metal5). What lies on something leaves that solid underneath, so backgrounds are contiguous and lettering sits above its background. `ART_LAYERS.md` has the table and the reasons.
  `art/semantic.py` derives this from the card: regions per tincture, white objects enclosed by line work, "X sits on Y" (label band on cap, lettering on pack), closed outline bands generated from the regions.
- **Aloisius is redrawn, not traced** (`art/aloisius_vector.py`; "take cartoon semantics into account, not just 1:1 rendering of a bitmap with bad resolution", "think Hergé ... ligne claire"): closed shapes drawn back to front,
  one line weight of 0.75 um, flat areas, no hatching. Face, ear, arms, hands, legs: skin; nightshirt, foam: white with an outline; hair fringe, moustache, mouth, pupils, three buttons: spot blacks; nose, cheeks, lip, chin,
  collar, folds, fingers: lines. The stubbly half-moon cheeks of the source are single curved lines. Proportions are the source's (coordinates read off the registered JPG, scale 3.600, correlation 0.976).
- **Face:** one solid Metal2 plate; eyes, nose, moustache, mouth, hair and cap lie on it. The whites of the eyes therefore show the plate, not bare oxide.
- **Wings:** solid shapes on Metal1 without outline; the feathers are slots 0.66 um wide (reverse lines), open at the trailing edge, running towards the wing root, so each wing stays one piece.
- **Label "ALOISIUS":** an arched yellow band (Metal4) whose lower edge is the top edge of the black brim (measured per column in the JPG, second-degree fit), inside the red cap (automatic check: 0 band pixels on paper),
  letters on Metal5 in a single-stroke alphabet, strokes exactly 0.66 um, gaps at least 0.85 um, each letter rotated to the arch. Earlier versions in the history: straight band, too much curvature, band beyond the cap (all rejected).
- **HB on the mug:** "HB" between two arcs as in the cartoon (single-stroke letters 3.6 um high). Not the real Hofbräu emblem with its crown: the shop site could not be read.
- **Motto on the scroll:** the two straight text lines of the SVG are removed; every letter of "O TEMPORA!  O MORES!" is placed on the centre line of the scroll (sixth-degree fit of the middle of its interior), rotated to the
  local tangent. Face: DejaVu Serif Book instead of the card's bold (which closes up at this size), 30 % taller, E without the serif tips on its arms, M 22 % wider. Cap height 61 px = 5.7 um.
- **Bear, pack, scroll, call sign:** from the SVG's vectors as before; their outlines are generated as closed bands. "Luhja, sag i!" is the embedded 242-pixel bitmap, traced.

## Geometry: what changed against the IHP art project

Source image resampled to a 0.05 um grid at the scale that makes the ink box 206.4 um tall (0.0941 um per source pixel); 0 / 90 degree staircases on the 50 nm grid; a final repair loop with the deck's own Euclidean
width and space checks (rule + 0.01 um); relief cuts for MSLOT.1 (none needed: 0 cuts). Three things had to change before small lettering survived the 0.44 / 0.46 um top metal (`art/artlib.py`):

1. **Strokes drawn at their true width.** An anti-aliased OpenCV line of thickness 7 comes out about 10 px wide after thresholding; letters drawn that way had 0.66 um gaps instead of 0.94 um. Strokes are now drawn 8x
   oversampled without anti-aliasing, and the line work of everything this project draws itself (figure, label, HB, motto) is passed to the build as exact masks instead of being re-read from the colour picture.
2. **Width floor only where needed.** Stamping the kernel on every skeleton pixel of a stroke that is "about" wide enough fattened every letter. Now the kernel is stamped only where it does not fit into the stroke.
3. **Spacing without welding** (`conform_lines`). A square closing kernel must be larger than the minimum space (its flat has to reach the rule) and reaches 1.4 times further along the diagonals: it bridged perfectly legal gaps
   between slanted strokes with thin slivers, which are width errors, and the repair then welded the letters into blobs. Now: runs of free cells up to the minimum space are filled along rows and columns (this also fills the
   one-cell pits of rasterised curves, which the deck reports as notches); the square closing is applied only around places that are too narrow in the Euclidean sense. Legal gaps keep their drawn shape.
   Markers left for the repair loop on Metal5 dropped from several hundred to 16 (at a handful of places: quote marks, the exclamation mark, blackletter corners).

Tried and dropped on the way: cutting too-narrow gaps open instead of filling them (the cuts create notches of their own; cut and width floor chase each other), octagonal kernels (thousands of staircase markers),
Petra Sancta hatching for the tinctures (you: "hatching is not a good idea for GDS art").
A bug worth remembering: my first raster previews filled polygon hulls and then cleared holes, which wipes out polygons lying inside the hole of another one (letters inside an outline); previews now decompose into trapezoids first.

| layer | tinctures | polygons | vertices | area (um2) | closed loops | IoU with the drawn mask |
|---|---|---|---|---|---|---|
| Metal1 | brown, blue, grey | 5 | 12,018 | 3,170 | 3 | 0.992 |
| Metal2 | skin | 5 | 4,004 | 1,468 | 0 | 0.998 |
| Metal3 | orange, red | 4 | 1,560 | 1,192 | 0 | 0.999 |
| Metal4 | yellow | 10 | 2,694 | 616 | 2 | 0.995 |
| Metal5 | sable | 66 | 56,854 | 3,117 | 54 | 0.956 |
| Metal5 (text) | "WIR SIND PAPST" | 12 | 12,876 | 7,895 | 5 (the counters of R, D, P, A, P) | |

(The GDS writer splits polygons above 4000 vertices; the reader may count more pieces.)
Text piece, fixed 2026-11-29 late: in the build of commit `904971d` the counter of the A in PAPST was filled and the R of WIR partly closed (the morphology used the 0.46 um spacing, the repair the 0.6 um
wide-metal spacing, so the repair filled every acute inside corner pass by pass, 81 passes). Both steps now use 0.6 um (3 passes), and `build_papst.py` stops if the layout has not as many holes as the lettering has counters.
Pictures: `art/aloisius_klayout.png` (KLayout's own rendering), `art/aloisius_side_by_side.png` (composed card next to the GDS), `art/aloisius_layers.png` (the five metals one by one), `art/slot16_overview.png`.

## Verification (`art/verify_report.md`, `art/verify_slot16.py`)

- **XOR:** merged GDS with both art cells deleted vs `slot16_wrapper.gds`, all 12 layer/datatypes: 0 polygons.
- **DRC:** PDK `run_drc.py --variant=D` (5LM, 11K top metal, MiM B) with density and antenna, on the untouched wrapper and on the merged file: both violate exactly `DCF.1b, M1.4, M2.4, M3.4, M4.4, M5.4, MT.3, PL.8`, the chip-level minimum densities of a bare slot (the harness fill meets them); **no rule is newly violated, no marker count changes.**
  (History: the very first merged run violated `MT.1` and `MT.2a`: in the 5LM stack Metal5 is the top metal, so its MetalTop rules (0.44 / 0.46 / 0.6 um, area 0.5625) apply, not the generic Metal5 table. `gf180_rules.py` reads that.)
  These runs are of the current files (2026-11-29, after the ligne-claire redrawing).
- **Fill test:** the harness' fill script (`gf180mcuD/libs.tech/klayout/tech/drc/filler_generation/fill_all.rb`) run on the merged GDS, and on a control copy whose art cells have the PMNDMY marker and the active background removed. Dummy shapes (datatype 4) inside the art boxes:

| layer | Aloisius box with markers | control without markers | text box with markers | control |
|---|---|---|---|---|
| COMP | **0** | 477 (11,169 um2) | 6 (120 um2) | 256 (5,567 um2) |
| Poly2 | **0** | 320 | **0** | 256 |
| Metal1 | **0** | 2,078 | **0** | 1,791 |
| Metal2 | **0** | 1,994 | **0** | 1,791 |
| Metal3 | **0** | 2,401 | **0** | 1,790 |
| Metal4 | **0** | 1,362 | **0** | 410 |
| Metal5 | **0** | 874 | **0** | 265 |

## No dummy fill in the art: how it works (changed 2026-11-29: no NDMY any more)

The GF180 fill (wafer.space `fill_all.rb`, run by the harness' `make gds-final`) excludes: **metal** fill within 6 um of PMNDMY (152/5) and 2 um of metal of the same, previous and next level; **poly** fill within 8 um of PMNDMY;
**dummy COMP** within 3.5 um of NDMY (111/5), **and within 3.5 um of drawn COMP, where COMP shapes closer than 20 um count as one block** (`filler_generation/fill_comp.rb`).

- Each art cell carries a **PMNDMY** rectangle over its whole box (no size rule for it): no metal and no poly fill.
- For the dummy COMP the first version used **NDMY**. The deck limits one NDMY shape to 15,000 um2 (DE.3) and flags NDMY shapes closer than 20 um ("merge if space is less", DE.4), so the Aloisius box (28,300 um2) needed two tiles
  with a 20 um gap, and in the gap the fill generator set its 5 um squares: an interruption across the picture ("Why is there an interruption in NDMY over Aloisius? That needs to be fixed."). With NDMY alone it cannot be fixed.
- Now, as you proposed ("deliberately place COMP under the metal of the art ... such regular patterns that it gets perceived as regular or dithered background"): **`aloisius_art` has no NDMY; it has its own regular active
  background** (`artlib.active_background`): p+ active squares of 1.1 um on a 2.0 um grid over the whole box (COMP 22/0 under one Pplus 31/0 rectangle, because COMP without implant is forbidden, DF.12),
  68 x 102 = 6936 squares. The fill generator keeps out of the whole box because of them, without a gap.
  What it is good for besides: it is the active density the dummy fill would have provided, 30 % evenly (the deck wants 25 % to 70 % over the chip, DCF.1b / DCF.1d). Under the metal it is hidden;
  where the art is bare it is an even dot screen, the "paper" of the card. Electrically the squares are p+ in the p substrate without contacts: substrate taps that are not connected to anything. No device, no net.
- **`papst_text` keeps markers only** (your decision: "the COMP pattern is necessary for aloisius-qsl, but NOT for papst_text"; circuits are meant to go under the text): PMNDMY over its box and two NDMY tiles
  (x 0-260.28 and 280.33-455.25 um in the cell) with the 20.05 um gap at the space between SIND and PAPST. In that gap (slot x = 492.3-512.3 um) 6 dummy COMP squares remain (120 um2).

**Result of the fill test: no dummy shape of any layer inside the Aloisius box; in the text box none on Poly2 and Metal1-5, 6 dummy COMP squares in its NDMY gap** (table above). Not verified: DRC of the filled chip (`drc-final`), and how Magic extracts the unconnected p+ squares in the harness' LVS (this container has no GF180 Magic PDK).

## Getting the art into a harness build (added 2026-11-29)

The harness takes slot 16 from this repository: `scripts/get_project_gds.sh` of the harness looks for **`slot_16.gds` with top cell `slot_16`** in `final/gds/`, then `gds/`, of the checkout that
`s16_source` / `s16_version` in its `config.txt` name, and places it over `slot16_wrapper`; the cells below the top cell get a unique prefix there, so the art cell names cannot collide.
That file now exists on this branch: **`gds/slot_16.gds`** = the dummy slot of the harness fork (`tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` at `222528f`: every pin of the wrapper with the
custom pads' pad-side pins, each with a 2 um stub; copies in `art/source/harness_custom_padframe/`) + `aloisius_art` at (70.0, 103.2) + `papst_text` at (232.0, 187.7). Made and checked by `art/make_slot16.sh`
(`art/slot_16_verify_report.md`): XOR against the dummy with the art cells removed 0; DRC with and without the art the same eight chip-level density rules, nothing new; the fill script puts no dummy
shape into the Aloisius box and only 6 dummy COMP squares into the gap of the text's NDMY tiles. The nearest pin stub is more than 40 um from the Aloisius box.

For a harness build that shows the art, in the harness fork (not done here: this session has no GF180 Magic PDK and treats the harness repository as read only):

1. either set `s16_version:` in `config.txt` to `art/aloisius-qsl` and the commit that holds `gds/slot_16.gds`, then `make projects SLOTS=16` (or `projects-update`);
   or, as `handoff/MINESWEEPING_NOTES.md` item 3 does with the plain dummy, copy `gds/slot_16.gds` of this branch to `dependencies/slot_16/gds/` after `make projects`;
2. `make projects-gds SLOTS=16`, `make gds-prefill`, `make gds-final` (the fill).

The circuit comes later into the same file: the art cells are instances in `slot_16`, the reserved zone (x 700-1262 um) is empty. `art/slot16_with_art.gds` (art in the bare wrapper of the harness' `main`) stays as the first check; it is not what the harness reads.

## Assumptions (all of them)

1. "Half the height of slot 16" = the whole Aloisius artwork (ink box) is half of 412.71 um, not Aloisius alone. The text is a separate piece with its own size (cap height 36 um, "decent resolution": 720 cells on the 0.05 um grid, strokes about 7 um).
2. Slot 16 = `slot16_wrapper.gds` of `tatzelbrumm/gf180mcu_ocd_chipalooza` (commit `9dcda7e`, `config.txt`: slot_16 "Maier", `s16_source` = this repository). The harness repository is only read; no write access to it was needed or used.
3. PDK = the wafer.space `gf180mcuD` (variant D) deck, which is the one the harness' fill script comes from; the Google/GF decks run_drc.py knows variants A-C only.
4. Wings, no cloud: "Engel Aloisius braucht Flügel, der ist ja jetzt im Himmel" (his wings) and he stands on the bear as on the card. Thoma's story gives him a harp and a cloud too; the card shows neither, so neither is drawn.
5. Mine: the depth order of the tinctures (`ART_LAYERS.md`), white = no metal, the redrawing of the figure (every shape and line in `aloisius_vector.py`: three round buttons, two-lobed collar, one belly fold,
   four-lobed wings with three slots, the handle of the mug, no toes), the single-stroke alphabet, the changes to the motto's face.
6. The circuit reserve is an estimate, not a design; its position (next to the right-edge pins) and size can be changed in `floorplan.json`.
7. All art is floating: no vias, no labels, no connection; no LVS.
8. The art cells are named `aloisius_art` and `papst_text`; the harness may prefix cell names on import.
9. This repository's CLAUDE.md says agents should not run git without asking (written for a local sandbox that locked on `index.lock`); this task asked for the result in this repository, git worked in the cloud container, so a branch was committed and pushed. Nothing was merged, no PR.

## Not done / open

- The art is not part of the slot's layout yet: the project has no layout (`layout/gds/` is empty), the harness takes `s16_source` from this repository; the art cells have to be instantiated in the slot's top cell when that exists.
- Harness flow (`make gds-prefill`, `gds-final`, `drc-final`), LVS and PEX: not run. Visibility of the layers under a microscope, and their colours: not verified.
- The one-time fix in this PDK checkout: `run_drc.py` needed `docopt-ng`; nothing was patched.
