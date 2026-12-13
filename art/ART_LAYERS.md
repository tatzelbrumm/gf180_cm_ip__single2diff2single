# ART_LAYERS: which tone goes on which layer (PSU.1998 logo, GF180MCU gf180mcuD, slot 16)

Proposal in the style of the earlier art on `origin/art/aloisius-qsl` (Aloisius): **the layers of the chip are the layers of the picture, back to front**; what lies on
something leaves that solid underneath (contiguous backgrounds); white is bare. This replaces the first proposal in this file (one metal per colour for the
calligraphy picture, which was dropped: wrong picture, wrong style).

Picture: `art/source/psu_logo.png` (318 x 158 px; the user's own logo, supplied in the chat and used on their statement that it is theirs). Only the blue square
(158 x 158 px) is art; the white canvas on both sides is not drawn. There is no legend row in this picture, so nothing is cut off.
Rules from the wafer.space `gf180mcuD` KLayout DRC deck (`art/tughra_rules.py` reads them); free region and scale: `art/FREE_SPACE.md`, `art/tughra_placement.json`.

## What the stack offers

Five metals (Metal1-Metal5; Metal5 is the 1.1 um thick top metal), one poly. The logo has **four tones** (sky blue, steel blue, navy, cream), so no layer has to be shared.

| layer | GDS | min width | min space (space to wide metal) | 1.5 x min width | used for |
|---|---|---|---|---|---|
| Metal1 | 34/0 | 0.23 | 0.23 (0.30) | 0.345 | back plate |
| Metal2 | 36/0 | 0.28 | 0.28 (0.30) | 0.42 | middle plate |
| Metal3 | 42/0 | 0.28 | 0.28 (0.30) | 0.42 | front shapes |
| Metal4 | 46/0 | 0.28 | 0.28 (0.30) | 0.42 | not used |
| Metal5 | 81/0 | 0.44 | 0.46 (0.60) | 0.66 | not used: too coarse for the fine details (the text and the hatching are 0.8 - 1.6 um wide at this scale) |

Scale: the box is 130 um tall (80 % of the 162.5 um free height), i.e. 0.823 um per source pixel, so even a one-pixel line is 0.82 um: above 1.5 x the minimum width on Metal1-Metal3.

## Proposal

| layer | what it carries | why this level |
|---|---|---|
| Metal1 | **one plate**: everything of the square that is not white (blue field, plus the steel and navy areas, which lie on it) | Rearmost thing in the picture: the blue field. It runs through under the headdress and the face (backgrounds are contiguous). Finest rule (0.23 / 0.30), so the bare lines of the hatching (cream stripes, 0.8 um) and the bare letters of "PSU.1998" survive as slits and holes in the plate. Needs MSLOT.1 slits (wider than 30 um). |
| Metal2 | **one plate**: the steel-blue headdress cloth, running through under the navy shadows | The cloth lies on the field and under the face shadows. |
| Metal3 | the navy: face shadows, headband | In front of everything else: the darkest shapes, drawn on top of the cloth. |
| none (bare) | cream: the headdress highlights, the bar, the text "PSU.1998", the hatching | White is bare, as in the Aloisius art (argent): an opening in the plates, not a layer. The letters are holes in the Metal1 plate. |
| Metal4, Metal5 | unused | Nothing in the picture needs a fourth level; Metal5 is too coarse (user remark). |

## What is lost

- The text is **negative** (holes in the plate); the cream areas show bare oxide. Six tones would not have fitted anyway; the picture has four.
- One plate per layer means each layer shows one colour in a viewer; the real colours are not those of the logo (all aluminium).
- The blue field is wider than 30 um in both directions, so MSLOT.1 requires slits: a few vertical slits (0.6 um) cut through the plates (counted in the notes).
- Plates are closed areas with holes (the cream shapes inside them): the shorted-turn caveat of the earlier art applies; no inductor is planned in the slot.
- Anti-aliasing between tones is resolved to the nearest tone (one-pixel mixed lines become part of a neighbour).
- No vias; the art is floating.
