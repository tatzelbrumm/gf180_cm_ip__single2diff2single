# ART_LAYERS: which layer carries what (GF180MCU gf180mcuD, slot 16)

## What the process offers (read from the PDK's DRC deck, `art/gf180_rules.py`)

gf180mcuD = variant D of the GF180MCU PDK: **five metal levels with a 1.1 um (11K) thick top metal**, one poly (Poly2), MiM B. The harness' slot wrapper
uses Metal3 (42/0) pins on the left edge and Metal5 (81/0) pads on the right edge, so the stack is the 5LM one. Layer numbers and minimum rules (um):

| layer | GDS | min width | min space | space to wide metal (> 10 um) | min area (um2) | note |
|---|---|---|---|---|---|---|
| Poly2 | 30/0 | 0.18 | 0.24 | | | the only poly; not used |
| Metal1 | 34/0 | 0.23 | 0.23 | 0.30 | 0.1444 | finest metal |
| Metal2 | 36/0 | 0.28 | 0.28 | 0.30 | 0.1444 | |
| Metal3 | 42/0 | 0.28 | 0.28 | 0.30 | 0.1444 | |
| Metal4 | 46/0 | 0.28 | 0.28 | 0.30 | 0.1444 | |
| Metal5 | 81/0 | **0.44** | **0.46** | **0.60** | **0.5625** | top metal: the MetalTop table (MT.1, MT.2a, MT.2b, MT.4 for 9K / 11K) applies, coarser than the generic Metal5 table (0.28 / 0.28) |

Also: all edges 0 / 45 / 90 degrees, grid 5 nm; metal wider than 30 um in both directions needs slots (MSLOT.1; no art polygon contains a 30 x 30 um square, no slot was needed);
density rules are chip-level minima (the harness fill meets them); dummy fill is kept out by PMNDMY (152/5), and the dummy COMP by the Aloisius picture's own regular active background on COMP (22/0) with Pplus (31/0); the text piece uses NDMY (111/5) for that (`ART_NOTES.md`).

## The principle: the layers of the chip are the layers of the picture

The card is a coat of arms and a cartoon at once, and both are built in layers: flat areas of one tincture, objects in front of other objects, black line work on top of
everything. The metal stack follows that order, back to front, instead of handing colours to whatever layer is free:

| layer | tincture | what it carries | why this level |
|---|---|---|---|
| Metal1 | the rearmost things: bear *proper* (brown), the wings, the shadowed undersides of the scroll | the bear on which everything stands; the two wings (behind the figure) as solid shapes with feather slots; two grey curls of the scroll | furthest back in the picture; they never touch each other |
| Metal2 | carnation (skin) | Aloisius' face as **one solid plate** (it runs through under eyes, nose, moustache, mouth, hair and cap), ear, arms, hands, legs | the figure stands in front of the wings and on the bear |
| Metal3 | gules (red) | his porter's cap as one solid area (it runs through under the label), the pack on the bear, the bear's tongue, Aloisius' tongue | cap and pack lie on skin / bear |
| Metal4 | or (gold) | the label band on the cap, the beer in the mug, the lettering "IOH 19:5" on the pack | gold lies on gules: band on cap, lettering on pack |
| Metal5 | sable (black) | **all line work**: every outline, hair, moustache, mouth, pupils, buttons, and every black lettering: "Luhja, sag i!", ALOISIUS, HB, the motto, DM 6 ET | line work is in front of everything it outlines; the thick top metal is the most visible layer |
| (none) | argent (white) | nightshirt, beer foam, the scroll, the bear's eye | white is bare: an outline around no metal |
| COMP + Pplus | the paper | a regular screen of 1.1 um p+ active squares on a 2 um grid over the whole Aloisius box, below everything (not under the text) | keeps the fill generator out without an NDMY gap and is the box's active density (30 %); hidden under metal, an even dot pattern where the art is bare |

Consequences of that order, all wanted:

- **Backgrounds are contiguous.** What lies on something leaves that solid underneath: the cap is one piece under the label band, the band one piece under the letters
  ALOISIUS, the pack under "IOH 19:5", the mug under HB, the face under all its features. No letter-shaped holes anywhere. (Metal2 face: 1 polygon, no hole; Metal3: 4 polygons, no hole.)
- **Outlines are contiguous.** Every object has a closed outline of one line weight on Metal5. For the figure they are drawn (see below); for the rest of the card they are
  generated from the object regions, so they are closed where the source line is broken or missing.
- **Lettering sits one or more levels above its background** (ALOISIUS on Metal5 over the band on Metal4 over the cap on Metal3), as on an enamelled badge.
- Colours that share a layer never touch: bear / wings / scroll curls on Metal1, cap / pack / tongues on Metal3.

Poly is not needed and not used. How visible Poly2 would be under a microscope is not verified.

## Heraldry

The lower half of the card is the bear of St Corbinian from the arms of Benedict XVI ("a bear trippant proper, carrying a pack gules belted sable"); the pack here bears "IOH 19:5"
in gold. Tinctures are flat areas with nothing inside them, and a blazon orders charges by what lies on what; that is the rule the layers follow. Hatching (Petra Sancta) is the
engraver's way to show tinctures without colour; it is deliberately not used here: on a chip a hatched area is a comb of minimum-width lines, the opposite of a solid, contiguous shape.

## The figure is redrawn, not traced (ligne claire)

The source of Aloisius is a 270-pixel JPG. Tracing it pixel by pixel reproduces its blur: stubble becomes blobs, eyes lose their shape, lettering merges. The figure is therefore
described the way a cartoonist inks it (`art/aloisius_vector.py`): each object a closed shape with a tincture and an outline, drawn back to front, **one line weight (0.75 um), flat
areas, no hatching, no shading** (Hergé's ligne claire). Spot blacks: hair fringe, moustache, open mouth, pupils, three buttons. The cheeks, hatched crescents in the source, are single
curved lines. The wings are solid shapes; their feathers are slots (reverse lines, 0.66 um) from the notches of the trailing edge towards the wing root.
Proportions and positions are those of the source (coordinates read off the registered JPG); the cap's brim curve is measured in the JPG.

## Small lettering

Drawn for the layer it lands on (Metal5: 0.44 um lines, 0.46 um gaps): ALOISIUS and HB in a single-stroke alphabet with strokes of exactly 0.66 um and gaps of at least 0.85 um;
the motto in DejaVu Serif Book (the card's bold face closes up at 4.4 um), set letter by letter along the scroll, 30 % taller than the font draws it, the E without the serif tips
on its arms (they meet on the chip and turn E into B) and the M 22 % wider (its inner slits close otherwise); "IOH 19:5" is large enough as it is.

## What is lost

- White is not a layer: shirt, foam and scroll are bare; the whites of Aloisius' eyes show the face plate (the face is one solid plate, as asked).
- Brown / wing blue / scroll grey share Metal1; cap orange / pack red share Metal3. A layout viewer shows one colour per layer.
- All outlines are 50 nm staircases. The blackletter "Luhja, sag i!" is still a traced 242-pixel bitmap: its hairlines are raised to the 0.55 um width floor, its quote marks merge.
- The colours of a chip under a microscope will not be the colours of the card: all five metals are aluminium; what differs is height and the dielectric stack above each layer.

## Closed metal loops (shorted turns)

Counted per layer in `art/aloisius_stats.json` (`closed_loops` = holes in polygons): Metal1 3, Metal2 0, Metal3 0, Metal4 2, Metal5 54 (every closed outline and every letter with a counter is one).
I did not break them, and recommend leaving them: (1) a closed outline is the point of the exercise; (2) the solid plates below them (bear, face, cap) carry eddy currents anyway, so
opening the outlines would change little; (3) seal rings, guard rings and power rings are closed loops of far larger area on every chip; (4) the loops matter only for a magnetic field
through them: an on-chip inductor or transformer next to the art. This slot has none planned (bias generators, replica bias, switches). **If an inductor is ever placed in the slot, keep
it several coil diameters from the art, or cut the outlines then** (a 0.5 um gap per loop is enough; `artlib.relief_cuts` shows how).
