# Input pad split: pad part and slot part (session l2-input-pad, 2026-12-03, proposal)

Owner, 2026-12-03 (via the coordinator; `docs/launch/l2_s16_core_REPARTITION_TASK.md`, last section): "input pair in
the 75um pad for now" = option B of `PAD75_PROPOSAL.md`. The gate ties `rtie_pair` and the 4-unit array (A1 A2 F1 F2
with `deg_r4_ab`) go into the gutted pad, `cdm_right` variant (resistor-and-diode block moved 19.6 um right,
accepted). The rest becomes a compact slot block. "For now": the split stays reversible.

## Cells and sheets

| Part | Cell = sheet (layout follows sheets) | Content (sheet instances of today's `s2d_*` sheets) | Ports |
| --- | --- | --- | --- |
| pad part | `gf180mcu_IOPadSingle2Diff` (unchanged name: the pad the frame places; harness views keep it) | `Xp s2d_pad_in` (gutted pad `cdm_right` + RN RP) and the four units `XA1 XA2 XF1 XF2` (`unit_r2`), taken out of `s2d_mpdda` | `DVDD DVSS VDD VSS pad` + core edge `outn outp vref vbp vcm x y` (12) |
| slot part | `s2d_slot` (new sheet, new layout cell in `macros/gf180mcu_IOPadSingle2Diff/`) | the rest of `s2d_mpdda` (XM1 XM2, sinks SX SY SXC SYC BN + dummies, cascodes CX CY CXC CYC, loads LP LN D, load cascodes LPC LNC DC, CLP CLN), the pd devices of `s2d_mpdda_pd` (TPP TPN TNP TNN, BPC), `s2d_en`, `s2d_bias_tree` | `vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn` (11) |
| system wrapper (simulation, decks) | `s2d_sys` (sheet only, no layout cell) | `Xpad gf180mcu_IOPadSingle2Diff` + `Xslot s2d_slot`, `vdd = DVDD`, `vss = DVSS` | the deck's 12 pins today: `DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b` |

The decks switch their DUT from `gf180mcu_IOPadSingle2Diff` to `s2d_sys` (g1-test-decks), with the same pins. Reverting
the split = `s2d_slot`'s instances back into the pad sheet; the wrapper and the pins stay.

## The 7 signals across the pad's core edge (pad -> slot)

| Pin | Net | Driven by | Impedance / swing | Goes to in the slot |
| --- | --- | --- | --- | --- |
| `outn` | voutn | slot part (load cascodes / cascodes) | high (dominant pole), rail to rail | F1 gate in the pad; `s2d_slot`; the slot's consumers |
| `outp` | voutp | slot part | high, rail to rail | F2 gate; `s2d_slot`; consumers |
| `vref` | vref | slot replica bias (`pad_ref_rb` / `vref_s2d_rb`) | low (driven) | A1 A2 gates (gn) |
| `vbp` | vbp | `s2d_slot` (bias tails BP, tree NBP) | low | the four tails in the pad |
| `vcm` | vcm | slot replica bias (`vcm_rb`) | low | F1 F2 gates; `s2d_slot` (M1 M2, pd switches) |
| `x` | x | the pad (A / F drains) | low (cascode source, ~1/gm) | sinks SX, cascode CX in `s2d_slot` |
| `y` | y | the pad | low | sinks SY, cascode CY |

**Pin order on the core edge (pad-local x, y = 350, Metal2 labels 36/10 on Metal2 reaching y = 350):**
`outn` 20, `outp` 25, `vref` 30, `vbp` 35, `vcm` 40, `x` 45, `y` 50 um (5 um pitch inside the PDK pad's core-edge
strip 15.34 .. 59.66; clear of the rail straps from x 71.8). The rail-to-rail outputs sit at one end and the fold
nodes at the other, with the three driven bias pins between them as shields. The differential pairs are adjacent and
in the same order on both sides. Positions are proposed; they are fixed when the pad part is drawn and then sent to
h-harness and the coordinator.

Not across the edge: `ana` (pad -> A1 A2 gates, inside the pad), `ng*` / `pg*` (gate ties), `xc` `yc` `vcmfb`
`vbpc` `vbn` `vbnc` `ni` `en_b` (inside `s2d_slot`), `iref` `en_3v3` `en_3v3_b` (slot nets, no longer pad pins).
Supplies of the pad part: DVDD (tails, n-wells) and DVSS (resistor bodies) through the pad's rails.

## What l2-slot needs (room behind the pad)

Slot part outlines about 11000 um2; with routing about 20000 um2 at the density of the 155 um layout [I]. It should
sit right behind the input pad, so that `outp` / `outn` (dominant pole) and `x` / `y` stay short. Their wiring
capacitance is what the 1 MHz bandwidth need is checked against.

## Next (after the coordinator's go)

1. Pad part: `cdm_right` pad, `rtie_pair` at the stub bars, array in D0'. To prove: the south-channel lane beside
   the moved block (`x y vref vcm`, 4 tracks) and the route of `ana` to the moved block's stub. Metal3+ use inside
   the pad is stated.
2. Slot part: compact, Metal1 / Metal2 (Metal3 only with where / why); sink cells placed only after the
   merged-channel version is accepted.
3. Per part: DRC, LVS against its sheet, lu_check, renders; extraction and the amplifier's bandwidth / phase margin
   with the wiring of both parts.
