# Enable level shifter: power sequencing (g2-output-pad, 2026-12-02)

Question from the coordinator after l1-logic-macros e67fee0 (`macros/glue/README.md` section 3): glue `level_shift_5v`
comes up HIGH when the ring rises with its 3.3 V inputs unpowered, and holds HIGH if VDD goes off while high. Script:
`scripts/powerup_ls.py` (cases, bench and variants in its docstring). tt, 27 C, Miller caps linear (transient), the slot's
OA reference on DVDD feeding iref, vref = vinp = vinn = 1.12 V held, load 1 kOhm || 100 pF to 0 V. Not run over corners
or mismatch.

## The design as it is (`powerup_ls.csv`)

| case | en_hv at the end | class-AB stage | pad | pad current | ring current |
|---|---|---|---|---|---|
| DVDD ramp 0 -> 3.3 / 5.0 V in 1 us or 100 us, VDD off, en_3v3 = 0 | = DVDD (high) | **ON** | 1.12 V (driven to vref) | 1.12 mA | 1.27 / 1.28 mA (peak 1.9 / 2.4 mA in the 1 us ramp) |
| same with a kick towards HIGH | = DVDD | **ON** | 1.12 V | 1.12 mA | as above |
| enabled, then VDD (and en_3v3) off at 20 us | stays = DVDD | **ON** (latched) | 1.12 V | 1.12 mA | 1.27 / 1.29 mA |
| VDD on, en_3v3 = 0 (normal disabled state) | 0 | off | 0 V | 0.1 nA | 0.2 / 0.4 nA |

So in this netlist the shifter comes up HIGH on every ramp (as l1 found, 30 / 30), and the pad comes up **enabled** and
drives the pad, with the slot's 3.3 V logic off. A VDD loss while enabled leaves the pad enabled.

## Trial variants (temporary netlist copies, no change to the design)

| variant | ring ramps (8 runs) | VDD off while enabled | normal disabled | file |
|---|---|---|---|---|
| `swap`: shifter inputs swapped (XM8 gate ls_inn, XM1 gate ls_inp), its output is en_b, XIEP / XIEN make en_hv | off (ring 0.4 .. 0.6 nA) | still **ON** | off | `powerup_ls_swap.csv` |
| `swapkeep`: swap + weak pull-up on ls_s1n (pfet_06v0 0.5 / 50 um, gate DVSS) | off | **off**: en_hv falls at 20.9 us (VDD edge 20 .. 21 us); ring 13 nA at 60 us | off | `powerup_ls_swapkeep.csv` |
| `keepn`: original polarity + weak pull-down on ls_s1n (nfet 0.5 / 50 um, gate DVDD) | 1 us ramps still ON, 100 us off | still ON | off | `powerup_ls_keepn.csv` |

`swapkeep`: the keeper carries 0.34 / 0.44 / 1.17 / 1.44 uA at DVDD 3.0 / 3.3 / 5.0 / 5.5 V while the pad is enabled
(against about 0.3 mA of the pad) and nothing while it is disabled (s1n high). Why it works: after the swap the enabled
state's low node is ls_s1n, held low only by XM1 (gate ls_inp, from VDD); with VDD gone nothing holds it and the keeper
pulls it to the disabled state; at power-up the keeper sets the same state. In the original polarity the enabled state
is held by the cross-coupled PMOS XM9, which a weak pull-down cannot overcome (`keepn`).
