# ART_LAYERS: which colour goes on which layer (tughra calligraphy, GF180MCU gf180mcuD, slot 16)

Proposal, written before any geometry. Numbers: PDK rules from the wafer.space `gf180mcuD` KLayout DRC deck (`art/tughra_rules.py` reads them, nothing is hard-coded);
stroke widths from `art/tughra_segment.py` (`art/tughra_work/segment_stats.json`), converted at the scale of the free region (0.1496 um per source pixel, see `art/FREE_SPACE.md`).

## What the stack offers

gf180mcuD has **five metal levels** (Metal1-Metal5; Metal5 is the 1.1 um thick top metal) and one poly. Six colours therefore cannot each have their own metal: **two colours share one layer.**

| layer | GDS | min width | min space (space to wide metal) | 1.5 x min width | free area for the art |
|---|---|---|---|---|---|
| Metal1 | 34/0 | 0.23 | 0.23 (0.30) | 0.345 | same free rectangle on every metal (earlier art sits on all five, so nothing differs per layer) |
| Metal2 | 36/0 | 0.28 | 0.28 (0.30) | 0.42 | same |
| Metal3 | 42/0 | 0.28 | 0.28 (0.30) | 0.42 | same (the slot's pins are Metal3, but 5 um clear of them) |
| Metal4 | 46/0 | 0.28 | 0.28 (0.30) | 0.42 | same |
| Metal5 | 81/0 | 0.44 | 0.46 (0.60) | 0.66 | same (slot pads are Metal5, clear by more than 5 um) |

Free region used (all layers, `art/FREE_SPACE.md`): x 212.5 - 700.0 um, y 20.0 - 182.5 um (487.5 x 162.5 um). Source of the slot geometry: see the notes (slot16 and harness repos were not reachable in this run).

## Proposal

| colour | layer | GDS | why this layer |
|---|---|---|---|
| green | Metal1 | 34/0 | The thinnest strokes of the picture (the tapering bars: a quarter of its skeleton is only 0.30 um wide at this scale, median 1.26 um) need the **finest rule** (0.23 um). Zero contact with the colours it shares nothing with. Lowest metal is the least visible, but green is the largest solid mass and still reads where it is not crossed by upper layers. |
| orange | Metal2 | 36/0 | Small text, thin details (p25 0.30 um). It touches gold along most of its length (4,127 px within 3 px), so it must not share a layer with gold. Second-finest rule (0.28 um). |
| blue | Metal3 | 42/0 | Long hairlines and a text block, thinnest stroke 0.84 um (2.0x the Metal3 minimum), so a 0.28 um layer is plenty. Crosses red, green and gold in plan view only, which is fine on a separate layer. |
| gold | Metal4 | 46/0 | Thinnest stroke 0.60 um (p5), median 1.8 um. Touches orange and green, so it has its own layer between them in the stack. |
| red + purple | Metal5 | 81/0 | The **shared layer**. Red has the long thick swashes (median 2.1 um, thinnest 0.84 um) and purple the one heavy letter (median 2.4 um); both are wide enough for the coarse top-metal rule (0.44 / 0.46 um, floor 1.5x = 0.66 um), and the 1.1 um thick top metal is the most visible under a microscope, so the bold colours go there. |

Why red and purple share: of all colour pairs they are the cheapest merge. **No red pixel lies within 3 px (0.45 um) of a purple pixel** (`contact_px`: red-purple 0), so on one layer they never touch or merge and nothing is lost except that a layout viewer shows both in one colour. Other zero-contact pairs (green-orange, green-purple, blue-orange, red-gold) were rejected because the merged colours would then sit on a layer whose rule is wrong for their strokes (green and orange are the thinnest, so they want the finest layers).
Gold and purple, the next-closest pair, touch (54 px within 3 px) and are **not** merged.

## What is lost / not satisfied

- **Poly2 is not used** (the task asks for metal layers; it is below Metal1 and hidden by everything above it). Using it as a sixth layer would avoid the Metal5 merge; its visibility is not verified.
- **1.5 x minimum width cannot hold for everything**: calligraphy strokes taper to nothing, and green and orange are only 2 px wide in many places in the 1489 x 869 px source. At the chosen scale (0.1496 um/px, set by the 80 % box rule) 33 % (green) and 37 % (orange) of the skeleton is narrower than 1.5 x the layer minimum, 2 % - 9 % on Metal3-Metal5. Those places are **widened** to the floor (1.5 x minimum, rounded up to the kernel), never thinned, so they are slightly bolder than the picture. The exact floors and the colour-to-source overlap (IoU) are in the notes.
- Gaps between strokes of one layer narrower than the spacing rule (0.30 um, 0.60 um on Metal5) are closed (the picture's fine counters in orange / green text may fill in); counted in the build statistics.
- Colours that cross in plan view lie on different layers, with no via: they are electrically floating and never connected.
