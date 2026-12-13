# 2026-12-13 Sonnet: GDS metal art for slot 16 (GF180MCU gf180mcuD): PSU.1998 logo, Aloisius method

Scheduled cloud run (trigger `trig_01Qf13TaURaqDa2fhYLVHYTg`), work branch `art/tughra-metal-gf180` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, notes branch `sudel_buecher_art_tughra_gf180`
(this file). Model configured: `claude-sonnet-5-5`. Nothing was written to the slot16 repo (the user said: not yet).

## What changed during the run (read this first)

1. The scheduled task named `art/source/calligraphy.png` (tughra calligraphy, six colours). I analysed it (free space, colour segmentation, a first layer proposal, one metal per colour,
   red + purple sharing Metal5) and built a first GDS.
2. The user then said "No!" and "Stop working on that one!" and supplied a **different picture**: the "PSU.1998" logo (`art/source/psu_logo.png`, 318 x 158 px). I first declined it as an
   organisation's logo; the user said "Treat it as my own", and I proceeded on that statement (not verified by me).
3. The user then asked for **Aloisius style, not tughra style**, and confirmed the Aloisius art on `origin/art/aloisius-qsl` as the model ("Use the method used to produce this"). Metal5 was
   called "maybe too coarse". The final art follows that method, with Metal5 unused.
4. The calligraphy work is **not used**. What of it is still in the branch history: commit `fa5ea7f` (`tughra_segment.py`, `art/tughra_work/classes.*`, `segment_stats.json`, the rule reader, the free-space script;
   the free-space script and the rule reader ARE used) and `60c251e` (the first ART_LAYERS.md, replaced since). The calligraphy GDS and build script were never committed (moved to the session scratchpad, now gone).
   The source picture `art/source/calligraphy.png` (from origin) is untouched.

## Access and sources of slot geometry (assumptions, all of them)

- `tatzelbrumm/gf180_cm_slot16`, `tatzelbrumm/gf180mcu_ocd_chipalooza` (the fork) and `tatzelbrumm/claude-cloud-config` were **not reachable**: a scheduled run cannot add repositories (`gh api` answered 403 "GitHub access ... not enabled"); the
  `add_repo` tool did not exist in the session. I did not try to get round that. So **the slot16 handover repository was never read.**
- Slot geometry therefore comes from, in this order:
  1. `origin/art/aloisius-qsl` of the work repo (commit `1389944`): `gds/slot_16.gds` (top cell `slot_16`: the harness fork's dummy slot with pin stubs + the earlier art `aloisius_art` + `papst_text`),
     `art/source/harness_custom_padframe/slot_16_dummy.gds` (dummy, no art) and `slot16_wrapper.gds`, `art/floorplan.json` (circuit reserve). Copied unchanged to `art/source/slot16_base/` on the work branch.
  2. The public upstream harness `RTimothyEdwards/gf180mcu_ocd_chipalooza` (read at commit `cce0874`, 2026-12-09), `gds/slot16_wrapper.gds`: 1274.27 x 412.71 um, same size as in (1) (its Metal3 pin shapes differ: 59 vs 70, the fork has the custom pads).
     Its README has no slot keep-out or density rule beyond "the top-level GDS must pass the wafer.space precheck"; nothing else was found. The fork's current state (custom_padframe branch, later commits) was not read.
- **Slot size 1274.27 x 412.71 um** (both sources). The work repo's README still says IHP sizes were carried over; not used.
- **Circuit reserve x 700-1262, y 12-400 um** is the earlier floorplan's assumption (its own estimate, not a handover fact). I kept it as a keep-out.
- **"Leftover empty space" = slot minus: all shapes of every layer (pins, pads, earlier art, markers) grown by the margin, the 20 um slot-edge band, and the circuit reserve.** The earlier art counts as occupied.
- PDK: wafer.space `gf180mcuD` (variant D; `wafer-space/gf180mcu` at `ac7d869`, 2026-06-01), layer numbers and rules read from its DRC deck (`art/tughra_rules.py`, copy of the earlier project's reader).
- Margin: max(3 x min space, 5 um) = 5 um on every metal (Metal5: 3 x 0.46 = 1.38). Edge margin 20 um (as in the earlier art).
- Earlier art found: branch `origin/art/aloisius-qsl` (`art/aloisius_art.gds`, `papst_text.gds`, `slot16_with_art.gds`, `gds/slot_16.gds`, scripts `artlib.py`, `gf180_rules.py`, `merge_slot16.py`, `verify_slot16.py`, `ART_LAYERS.md`, `ART_NOTES.md`),
  and its notes branch `origin/art/aloisius-qsl-sudelbuecher`. None of these files was modified; I copied `artlib.py` -> `art/tughra_artlib.py` and `gf180_rules.py` -> `art/tughra_rules.py` (PDK path made an env variable) and re-wrote `merge` / `verify` after them.

## Free space (`art/FREE_SPACE.md`, `art/free_space.json`, script `art/tughra_freespace.py`)

Bitmap 0.5 um, every reported rectangle exactly free. Because the earlier art occupies all five metals, **every metal layer has the same free rectangles** (literal per-layer and all-layer variants agree):
largest **x 212.5-700.0, y 20.0-182.5 um (487.5 x 162.5 um)**, the band below the "WIR SIND PAPST" text; a second band of the same height lies above the text. Used: the first.

## Layers (`art/ART_LAYERS.md`, committed on its own before the geometry, last update `11ea62c`)

| layer | GDS | carries |
|---|---|---|
| Metal1 | 34/0 | plate: blue field + steel + navy + lettering (everything except the bare white cloth) |
| Metal2 | 36/0 | plate: steel-blue shadows + navy |
| Metal3 | 42/0 | navy (face shadows, headband) |
| Metal4 | 46/0 | lettering "PSU.1998" (with full stop), the bar, specks: white charges on the field, one level above it |
| Metal5 | 81/0 | unused (too coarse) |
| none | | large white areas (cloth): bare |

Four tones (sky, steel, navy, cream), so no layers are shared. The "legend row" of the task does not exist in this picture; the white canvas at both sides is not drawn (crop = the 158 x 158 px blue square minus its 1 px anti-aliased rim).

## Geometry

- Scale **0.8228 um per source pixel** (130 um / 158 px). Art box **130.0 x 130.0 um**: 80 % of the free height, 26.7 % of its width. The 80 % rule is height-limited; the aspect of the art is 1:1 (the logo is square, not 3:2).
- **Placement: lower-left corner (391.25, 36.25) um, box x 391.25-521.25, y 36.25-166.25.** Centred in the free rectangle (margins 178.75 um left and right, 16.25 um top and bottom). Nearest base shape within 40 um; circuit reserve 178.75 um away; the art box top (y 166.25) is 21.45 um below the "WIR SIND PAPST" box (its y starts at 187.7).
- Method: four-tone nearest-centre classification in Lab (centres refined on the picture), anti-aliasing mixtures resolved to the nearest tone among confident neighbours, one white component test (>= 700 px or touching the edge = cloth, else charge), full stop of the lettering enlarged from one to 2 x 2 source pixels,
  one-hot maps blurred (sigma 0.6 px), cubic upsampled to the 0.05 um grid, argmax = smooth partition; width floor (>= 1.5 x min width: 0.35 um on Metal1, 0.45 um on Metal2-4), spacing at the wide-metal value (0.30 um) without welding (`conform_lines`), Euclidean width/space repair, MSLOT.1 slits.
  Edges 0 / 90 degrees on the 50 nm grid, all vertices on the 5 nm grid.
- Thinnest features: at this scale a one-pixel line is 0.82 um: the width floor added at most 5.3 um2 per layer against the source masks (Metal1 0.7, Metal2 5.3, Metal3 0.7, Metal4 0.8 um2), i.e. practically nothing was widened; what the layers lost against the masks is the slits (Metal1 246 um2, Metal2 69 um2) and 0.5 - 0.6 um2 on Metal3/4. **The picture is vectorised, not redrawn by hand** (unlike Aloisius): edges carry the 158 px source's resolution.
- Statistics (`art/tughra_stats.json`): Metal1 7 polygons, 8,788 vertices, 14,492 um2, 3 MSLOT slits (0.6 um); Metal2 11 / 10,056 / 6,315 um2, 1 slit; Metal3 6 / 7,928 / 2,689 um2; Metal4 11 / 3,072 / 480 um2. IoU with the source masks 0.98 - 1.00.
  Closed loops (holes): Metal1 0, Metal2 8, Metal3 3, Metal4 5 (counters of letters, holes in the plates). Left closed; same caveat as the Aloisius art (matters only next to an inductor).
- Lost: the cheek hatching (one-pixel stripes) shows as bare cloth; anti-aliasing mixtures; colours (all aluminium).
- Fill exclusion as in the Aloisius art: PMNDMY (152/5) over the box and a regular active background (COMP 22/0, 1.1 um squares on a 2.0 um grid, 64 x 64 = 4,096 squares, with one Pplus 31/0 rectangle).
- Cell `tughra_art`, files `art/tughra_art.gds` and the merged slot `art/slot_with_sultan.gds` (named `slot16_with_art.gds` in the task; renamed on the user's request, top cell still `slot_16`); "tughra" is historical (the calligraphy), the content is the logo. Renaming is trivial.
- No vias, no labels: electrically floating, touches no net.

## Verification (`art/tughra_verify_report.md`, `.json`; work dir was the session scratchpad)

- **XOR**: `slot_with_sultan.gds` with the cell `tughra_art` deleted against `source/slot16_base/slot_16_with_aloisius_papst.gds`, 12 layer/datatypes, flattened: **0 polygons**.
- **DRC** (PDK `run_drc.py --variant=D --density --antenna`, KLayout 0.28.16 from apt): base and merged both violate exactly `DCF.1b, M1.4, M2.4, M3.4, M4.4, M5.4, MT.3, PL.8`
  (chip-level minimum densities of a bare slot, the harness fill meets them); **no rule newly violated, no marker count changed.** The art itself: independent Euclidean width and space check (width, 0.30 um spacing, minimum area, 5 nm grid): 0 violations on Metal1-Metal4.
  Min-density rules are chip-level and are not judged on the art alone; max-density, MSLOT.1 and the width/space rules show no marker.
- **Fill test**: the harness' `fill_all.rb` (wafer.space PDK) on the merged file: **0 dummy shapes of COMP, Poly2, Metal1-5 inside the art box**; control copy without the markers and the active background: 294 COMP, 1 Poly2, 30 + 30 + 781 + 1,148 + 1,002 dummy metal shapes in the box.
  Deviation: KLayout 0.28.16 cannot parse `mode=2` in `fill_comp.rb` / `fill_poly2.rb` (two lines); I ran a scratch copy with it written positionally (`, 2)`), PDK untouched; the build was not repeated with KLayout >= 0.30.
- **LVS**: none run: the slot has no netlist, the art is floating, and the work repo has no layout yet (CLAUDE.md: DRC/LVS/PEX targets have not been run). Not verified: the filled chip's DRC (`drc-final`), the wafer.space precheck, how Magic extracts the unconnected p+ squares.
- Previews: `art/tughra_side_by_side.png` (logo next to the GDS read back), `art/tughra_preview.png`, `art/tughra_layers.png`, `art/tughra_klayout.png` (KLayout's own rendering).

## Git actions taken (as permitted by the prompt, no others)

- Work branch `art/tughra-metal-gf180`: checkout from origin, commits (analysis scripts, `ART_LAYERS.md` x3 versions, `psu_logo.png`, geometry + scripts, verification), pushed. `main` untouched, no merge, no PR. No index.lock appeared.
- Notes branch `sudel_buecher_art_tughra_gf180`: created with `git worktree add` from `origin/sudel_buecher` (never switched the main checkout), this file, committed and pushed.
- Extra, read-only: `git fetch origin` of four branches, `git archive` of `origin/art/aloisius-qsl` into the scratchpad. The stop hook asked for untracked files to be committed twice; I did not commit the rejected calligraphy build files because the user had said to stop working on that.

## Open items

1. Read the real slot16 handover repo (it was not reachable): check that its layout, keep-outs and pins agree with the base used here (the fork's custom_padframe dummy + earlier art) and that the circuit reserve x 700-1262 is what the slot really needs. Then, on the user's word, put the art there (not done, as asked).
2. The fork's state after `222528f` was not read; if its slot wrapper changed, replace `art/source/slot16_base/*` and re-run `merge_tughra.py` / `verify_tughra.py`.
3. Run the verification with KLayout >= 0.30 (fill scripts unpatched) and the wafer.space precheck on a full harness build.
4. Optional: redraw the logo by hand in vector form (ligne claire style) to get rid of the 158 px staircase; resolve the cheek hatching; decide whether the white cloth should get an outline on Metal5 (Aloisius draws closed outlines around bare areas).
5. The logo was used on the user's statement that it is their own; keep the statement with the design records.
6. The calligraphy commits stay in history of the work branch; squash or drop them before any merge to `main` if unwanted. The merged file no longer collides by name with `art/slot16_with_art.gds` on `art/aloisius-qsl` after the rename; `art/artlib`-style helper names were prefixed `tughra_` for the same reason.
7. The session's chat log was not exported to `chatlog/` (the exporter needs the session transcript, which this scheduled run does not expose here).
