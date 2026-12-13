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
| Metal4 | 46/0 | 0.28 | 0.28 (0.30) | 0.42 | lettering and small charges |
| Metal5 | 81/0 | 0.44 | 0.46 (0.60) | 0.66 | not used: too coarse for the fine details (the text strokes are 0.8 - 1.6 um wide at this scale) |

Scale: the box is 130 um tall (80 % of the 162.5 um free height), i.e. 0.823 um per source pixel, so even a one-pixel line is 0.82 um: above 1.5 x the minimum width on Metal1-Metal4.

## Proposal

| layer | what it carries | why this level |
|---|---|---|
| Metal1 | **one plate**: everything of the square except the bare white cloth: the blue field, plus the steel and navy areas and the lettering, which all lie on it | Rearmost thing in the picture: the blue field. It runs through under the shadows and under the lettering (contiguous backgrounds). Finest rule (0.23 / 0.30). Needs MSLOT.1 slits (metal wider than 30 um). |
| Metal2 | **one plate**: the steel-blue shadows of the cloth, running through under the navy | Lies on the field, under the darkest shapes. |
| Metal3 | the navy: face shadows, headband | Darkest shapes, in front of the plates they lie on. |
| Metal4 | the small white charges on the field: the lettering "PSU.1998" (with its full stop), the bar under it, specks | **Lettering sits one level above its background** (Aloisius rule): letters on Metal4 over the Metal1 plate. Strokes are about 1.6 um, far above the 0.28 um minimum; Metal4 is not the coarse top metal. |
| none (bare) | the large white areas: the cloth (headdress and face highlights) | **White is bare**, as in the Aloisius art (argent): an opening in the Metal1 plate, not a layer. |
| Metal5 | unused | Too coarse for this picture (user remark); nothing needs a fifth level. |

Rule for "cloth versus charge": a white area that touches the picture edge or is at least 700 px large is cloth (bare); smaller white shapes inside the picture are charges (Metal4).

## What is lost

- The cloth is bare oxide; the hatching of the cheek patches (one-pixel stripes in the source) is not resolved and shows as bare cloth.
- One plate per layer: a layout viewer shows one colour per layer; the real colours are not those of the logo (all aluminium).
- The blue field is wider than 30 um in both directions, so MSLOT.1 requires slits: a few vertical slits (0.6 um) cut through the plates (counted in the notes).
- The plates are closed areas with holes: the shorted-turn caveat of the earlier art applies; no inductor is planned in the slot.
- The picture is a 158 px raster. It is vectorised (smoothed and upsampled, anti-aliasing resolved to the nearest tone), not redrawn by hand as Aloisius was; edges follow the source's resolution.
- No vias; the art is floating. Fill exclusion as in the Aloisius art: PMNDMY over the box and a regular active (COMP + Pplus) background.
