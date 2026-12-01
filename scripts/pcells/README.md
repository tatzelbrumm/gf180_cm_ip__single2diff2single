# scripts/pcells: KLayout PCell library `gf180_cm_esd`

Parametric versions of the ESD transistor blocks of the pad library `gf180mcu_ocd_io` (PDK `gf180mcuD`), written on
2026-11-29. These are the blocks that stay in the gutted pads of `scripts/pad_gut/`.

| PCell | Device | Fingers | Templates (PDK cells) |
| --- | --- | --- | --- |
| `esd_nmos` | `nfet_06v0_dss`, 2 fingers per leg around a shared drain, drain silicide block, guard ring, metal stacks | 8 | `4T` = `comp018green_out_paddrv_4T_NMOS_GROUP` (W 38, L 1.15), `6T` = `comp018green_out_paddrv_6T_NMOS_GROUP` (W 37, L 0.8) |
| `esd_pmos` | `pfet_06v0_dss` | 12 | `4T` = `comp018green_out_paddrv_4T_PMOS_GROUP` (W 40, L 0.7), `6T` = `comp018green_out_paddrv_6T_PMOS_GROUP` (W 60, L 0.7) |

| `esd_outdrv` | the whole output block of a pad: both groups and their wiring to the pad, **with replica legs** | 8 + 12 | `24T` = `comp018green_out_paddrv_24T`, `16T` = `comp018green_out_paddrv_16T` |

## Replica legs (`esd_outdrv`, added 2026-12-01)

For the class-AB output stage the owner decided on replica fingers inside the block, as in the IHP pad, and
called this layout-driven: what the layout allows decides, schematics and specifications follow, and **this cell
may change again**.

A leg is two fingers around a shared drain: 4 NMOS legs and 6 PMOS legs, numbered from the left. In the PDK cell
every drain reaches the pad through the Via1 array between its Metal1 plate and the Metal2 above it, and each of
the 20 gates is a net of its own inside the block. A **replica leg** is a leg whose Via1 array is left out, so its
drain is the Metal1 plate alone, off the pad. With `diode` on, the plate is also joined on Metal1 to the leg's two
gate strips: the leg is then a diode-connected replica, and its terminal leaves the block through the gate wiring
that is already there. Nothing else of the leg changes, so it matches its neighbours as drawn.

| Parameter | Meaning |
| --- | --- |
| `template` | `24T` (output pad: NMOS legs 2 x 37 um, L 0.8; PMOS legs 2 x 60 um, L 0.7) or `16T` (input pad: 2 x 38 um, L 1.15; 2 x 40 um, L 0.7) |
| `n_replica`, `p_replica` | which NMOS / PMOS legs are replicas, e.g. `1` or `0,3` |
| `diode` | join each replica drain to its own gates (default on); off leaves the drain plate open for other wiring |

What follows for the schematic: with one NMOS and one PMOS replica leg in the `24T` block the output stage is 3
NMOS legs (222 um) and 5 PMOS legs (600 um), and the replicas are 74 um and 120 um, ratios 3 : 1 and 5 : 1. A
replica is a whole leg; a single finger is not offered, because the two fingers of a leg share the drain.
Known side effect: the replica's Metal1 drain plate lies under the pad's Metal2, so the replica node sees the pad
through that capacitance (about 8 x 37 um resp. 6 x 60 um of overlap).

Checks (`verify_outdrv.py`, `verification/outdrv_variants.txt`): without replicas the XOR against the PDK cell is
empty for both templates. For five replica variants the extracted connectivity is as intended (each replica drain
off the pad net; with `diode` both gates on the drain's net; every other leg's drain on the pad net and its gates
on nets of their own), and the XOR touches only Via1 and Metal1. KLayout DRC of all seven variants: clean.
Not done: placing a variant into the gutted output pad, and layout-versus-schematic.

## Parameters

| Parameter | Meaning | Range |
| --- | --- | --- |
| `w` | finger width in um; total width = fingers x `w`, so `w` sets area and aspect ratio | `esd_nmos` 25 to 60, `esd_pmos` 25 to 60 (from the rules below) |
| `l` | gate length in um | from the smallest template's upward (`esd_nmos` 0.8, `esd_pmos` 0.7); a gate is never shrunk |
| `template` | which hand-drawn PDK cell is stretched; `auto` = the nearest in W among those whose gate is not longer than `l` | `auto`, `4T`, `6T` |
| `metal3` | keep the Metal3 straps and Via2 that tie the block to the supply rails of the pad frame | default on |
| `guideline` | refuse sizes outside the foundry manual's ESD transistor rules | default on |

The number of fingers is not a parameter yet.

## How it works: template stretch

The flattened geometry of each PDK cell is stored in `refdata/` (`extract_refdata.py`, with the sha256 of the source
GDS). A cell of another size is the template stretched along cut lines (`esd_stretch_engine.py`, pure Python):
vertices beyond a cut move, shapes across it get longer or shorter. Contacts and vias keep their size: those beyond
the cut move, and rows that the cut passes through are refilled at their own pitch. The cut for `w` lies inside the
fingers, the cuts for `l` inside each gate. Nothing else is touched, so everything the foundry drew for ESD stays as
drawn at every size:

- drain contact to gate distance 4.0 um (NMOS) and 3.0 um (PMOS), i.e. silicide block 3.78 / 2.78 um plus 0.22 um to
  the contact; silicide block 0.28 um over the source side;
- contact size 0.22 um and pitch 0.47 um, the metal stack on every source and drain, guard rings, `ESD_MK` and
  `Latchup_MK`.

At a template's own `w` and `l` the result is that PDK cell, shape for shape.

## Checks (2026-11-29; outputs in `verification/`)

| Check | Result |
| --- | --- |
| identity: each of the 4 templates at its own size, XOR against the PDK cell, all layers (`verify_esd_cells.py`) | empty for all 4 |
| the same through the PCell library (`create_cell` with library `gf180_cm_esd`) | empty for all 4 |
| sweep of `w` and `l` (`sweep_esd_cells.py`, `verification/sweep.tsv`): number of gates, every gate `w` x `l`, silicide-block widths beside the gates unchanged | 33 sizes made, 0 failures; 20 sizes refused (gate below the template's, or outside the rules below) |
| KLayout DRC, PDK deck, variant `gf180mcuD`, on all 33 (`verification/sweep_drc.txt`) | all 33 clean; only die coverage rules fire, on the sweep's top cell |
| cross: each template stretched to the other template's size, XOR against that cell (`verification/identity_and_cross.txt`) | not empty: the two hand-drawn cells of a family differ beyond W and L (guard ring distance, contact row phase). This is why the nearest template is used and not one template for all sizes |

Sizes that were DRC clean but are now refused: an earlier sweep included fingers of 20 and 80 um. The DRC deck
passed them, because it does not contain the manual's ESD transistor rules. They are checked in `esd_cells.py`:

| Rule (foundry design manual, `google/gf180mcu-pdk` `de3240d`, tables `58_HV_SAB_MOSFET_168.csv`, `59_HV2_SAB_MOSFET_170.csv`) | NMOS | PMOS |
| --- | --- | --- |
| channel length, recommended minimum (`G_HVNESD.3`, `G_HVPESD.3`) | 0.8 | 0.7 |
| finger width min / recommended / max (`.4`) | 20 / 25 / 60 | 20 / 25 / 60 |
| total width min / recommended / max (`.6`) | 200 / 300 / 720 | 300 / 450 / 720 |
| fingers per pick-up ring recommended / max (`.5`) | 12 / 18 | 18 / 24 |
| drain contact to gate, min / recommended / max (`.8`) | 1 / 4 / 4 | 1 / 3 / 4 |

## Sanity check against slot 15 and the manual

The slot 15 project (`gitea.osmocom.org/no2/gf180mcu_no2_chipalooza_3__usb_tests`, commit `bb56245`) draws its own
protection transistors by hand, in 3.3 V devices. Measured in its GDS and read from its schematic (its `LICENSE`
reserves rights against AI use; only dimensions are stated here):

| | Slot 15 clamp | `esd_nmos` (pad library) | `esd_pmos` (pad library) |
| --- | --- | --- | --- |
| device | `nfet_03v3_dss` | `nfet_06v0_dss` | `pfet_06v0_dss` |
| fingers x width, total | 12 x 25 um, 300 um | 8 x 37 or 38 um, 296 or 304 um | 12 x 40 or 60 um, 480 or 720 um |
| gate length | 0.3 um | 0.8 or 1.15 um | 0.7 um |
| silicide block beside the gate, drain side | 1.78 um | 3.78 um | 2.78 um |
| drain contact to gate (block + 0.22 um) | 2.0 um | 4.0 um | 3.0 um |
| the manual's recommended value for that device | 2 (`G.LVESD.8(a)`) | 4 (`G.HVNESD.8(a)`) | 3 (`G.HVPESD.8(a)`) |
| silicide block on the source side | none (drain only) | 0.28 um | 0.28 um |
| contact size, pitch | 0.22, 0.47 um | 0.22, 0.47 um | 0.22, 0.47 um |

All three follow the same recipe from the manual: the recommended drain-contact-to-gate distance of their device
class, 0.22 um from silicide block to contact, the same contact pitch. Slot 15 uses the recommended finger width
(25 um); the pad library uses wider fingers inside the allowed range, and the 24 mA pad's PMOS sits exactly at the
maximum total width (720 um). The schemes differ: slot 15 protects to ground only, with a 3.3 V snapback clamp whose
gates go to ground through poly resistors; these cells are 6 V devices between the pad and both 5 V rails.

## Not done

- LVS. The PDK's KLayout LVS deck does not recognise these transistors in the pad library (no `LVS_Source` layer in
  its GDS, `docs/PAD_STRUCTURES.md` section 14.2); the manual's rules `HVNESD.11/.12` ask for that layer.
- Number of fingers as a parameter; PCells for the resistor-and-diode block `comp018green_esd_cdm` and for the
  analog pad's diodes `comp018green_esd_hbm`.
- With `metal3` on, the Metal3 straps are stretched with the fingers. They were drawn for the rails of the pad frame
  at the template's size, so at another `w` their positions must be checked against the rails, or `metal3` set off.
- No ESD simulation or measurement: the PDK has no ESD models (`docs/PAD_STRUCTURES.md` section 7).

## Use

```
klayout -rm scripts/pcells/load_esd_pcells.py          # library gf180_cm_esd appears in the Libraries panel
python3 -I scripts/pcells/verify_esd_cells.py $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds
python3 -I scripts/pcells/sweep_esd_cells.py sweep.gds sweep.tsv
klayout -b -r $PDK_ROOT/gf180mcuD/libs.tech/klayout/tech/drc/gf180mcu.drc -rd input=sweep.gds -rd topcell=esd_sweep \
    -rd report=sweep.lyrdb -rd variant=gf180mcuD -rd run_mode=deep
python3 -I scripts/pcells/drc_by_variant.py sweep.lyrdb sweep.tsv
```

Python module `klayout` 0.30.12, PDK open_pdks `e7a6777`, `gf180mcu_ocd_io` `6e0e354`.
