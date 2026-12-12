# Enable level shifter: power sequencing (g2-output-pad, 2026-12-02)

**Owner decision (3 Dec, 11:35 UTC, via the coordinator): no keeper.** The operating limit is the power sequencing
rule: with enable 0, the slot's vdd_3v3 comes up before vdd_5v0; with enable 0, vdd_5v0 goes off before vdd_3v3. That
rule covers the case of the shifter's 3.3 V inputs being unpowered while its 5 V side is up (the cases below). The
keeper results stay here as the record of the alternative.

## Now: polarity swapped (coordinator decision `swap`, keeper held)

The design has the shifter's inputs swapped (XM8 gate ls_inn, XM1 gate ls_inp): its output is en_b, and XIEP / XIEN
(8 / 4 um nf 4, the size of the shifter's own output stage) make en_hv. level_shift_5v itself is unchanged.
`powerup_ls.csv` (MOS tt 27 C, ss / ff at -40 / 125 C; DVDD 3.0 / 5.5 V; ramps 1 / 100 us):

| case | runs | pad enabled | en_hv at the end | pad | ring current |
|---|---|---|---|---|---|
| DVDD ramp, VDD off, en_3v3 = 0 | 20 | **0** | <= 37 nV | <= 1.2 uV; pad current peak 28 uA during the ramp | <= 6.3 nA at the end (peak 59 uA during the ramp) |
| VDD (and en_3v3) off at 20 us while enabled | 10 | **10** (latched; the keeper would fix it, held) | = DVDD | 1.11 .. 1.12 V, 1.12 mA | 1.23 .. 1.33 mA |
| normal disabled (VDD on, en_3v3 = 0) | 10 | 0 | <= 37 nV | <= 0.94 uV | <= 6.2 nA |

**VDD comes back** (`vddback0` / `vddback1` in `powerup_ls.csv`, all corners, DVDD 3.0 / 5.5 V): enabled, VDD and
en_3v3 off at 20 us, VDD back at 60 us. With en_3v3 = 0 the pad is disabled again in 10 / 10 (en_hv <= 1e-8 x DVDD,
ring 10 .. 23 nA at 100 us, peak after the return 0.67 uA); with en_3v3 = 1 it is enabled in 10 / 10 (pad 1.12 V,
ring 1.23 .. 1.33 mA). The shifter follows the command once VDD is back.

**On the extracted layout** (`powerup_ls_pex.csv`; l2-output-pad's `verification/pex/gf180mcu_IOPadDiff2Single.pex.spice`
from migration at 3b7568e, Magic, DVSS = VSS; Miller caps linear; 2 ms per run). The layout predates the swap, but with
VDD off both shifter inputs are dead, so the latch powers up the same in both wirings; the table reads its output as
the swapped design would. The latch nodes carry more parasitic capacitance on ls_s1n than on ls_net1 (26.4 against
15.0 fF in total; to VSS 6.44 against 2.62 fF), more than the 2 .. 5 fF flip point above. Result: the pair resolves with
ls_net1 HIGH, and ls_s1n is left undriven (XM1 is off with VDD down), its level set by leakage:

| corner | ls_s1n after 2 ms (DVDD 3.0 / 5.5 V) | pad after the swap |
|---|---|---|
| tt 27 C, ss -40 C, ff -40 C | 1.39 .. 1.53 / 2.59 .. 2.79 V (mid-supply, still drifting) | disabled (the next inverter still reads it high) |
| ss 125 C | 1.31 .. 1.34 / 2.45 .. 2.52 V | **ENABLED** (4 / 4) |
| ff 125 C, 1 us ramp | 0 V within 200 us | **ENABLED** (2 / 2) |
| ff 125 C, 100 us ramp | = DVDD | disabled |

6 / 20 runs come up enabled. Where it comes up disabled, ls_s1n sits at mid-supply and the next inverter (XM4 / XM3)
conducts through: 51 uA from DVDD at tt 27 C, 3.0 V (device currents at 99 us). So on the layout as drawn, the swap
alone does not make the power-up state safe.

**The keeper on the extracted layout** (`powerup_ls_pex_keep.csv`, trial: pfet 0.5 / 50 um from DVDD to ls_s1n, gate
VSS, added to the extracted netlist): ls_s1n = DVDD and the pad disabled in 20 / 20, no mid-supply node.

**Margin of the power-up state.** A capacitor from ls_s1n to DVSS holds s1n back and pushes the latch towards the
state that now means enabled (case `ramp_kick`): 0.5 / 1 / 2 fF: off in 20 / 20; 5 fF: ON in 20 / 20 (`powerup_ls_kick.csv`); 10 fF: ON in
20 / 20 (`powerup_ls.csv`). So the power-up state rests on a capacitive asymmetry of a few fF between ls_s1n and ls_net1,
the same at every corner. l1-logic-macros found the cell coming up with s1n high in 30 / 30 runs; whether the laid-out
pad keeps that sign needs the extracted netlist of the pad's shifter (l2-output-pad). The keeper (`LS_VARIANT=keep`)
would make the state independent of it.

## Before the swap

Question from the coordinator after l1-logic-macros e67fee0 (`macros/glue/README.md` section 3): glue `level_shift_5v`
comes up HIGH when the ring rises with its 3.3 V inputs unpowered, and holds HIGH if VDD goes off while high. Script:
`scripts/powerup_ls.py` (cases, bench and variants in its docstring). tt, 27 C, Miller caps linear (transient), the slot's
OA reference on DVDD feeding iref, vref = vinp = vinn = 1.12 V held, load 1 kOhm || 100 pF to 0 V. Not run over corners
or mismatch.

### The design as it was (`powerup_ls_before_swap.csv`)

| case | en_hv at the end | class-AB stage | pad | pad current | ring current |
|---|---|---|---|---|---|
| DVDD ramp 0 -> 3.3 / 5.0 V in 1 us or 100 us, VDD off, en_3v3 = 0 | = DVDD (high) | **ON** | 1.12 V (driven to vref) | 1.12 mA | 1.27 / 1.28 mA (peak 1.9 / 2.4 mA in the 1 us ramp) |
| same with a kick towards HIGH | = DVDD | **ON** | 1.12 V | 1.12 mA | as above |
| enabled, then VDD (and en_3v3) off at 20 us | stays = DVDD | **ON** (latched) | 1.12 V | 1.12 mA | 1.27 / 1.29 mA |
| VDD on, en_3v3 = 0 (normal disabled state) | 0 | off | 0 V | 0.1 nA | 0.2 / 0.4 nA |

So in this netlist the shifter comes up HIGH on every ramp (as l1 found, 30 / 30), and the pad comes up **enabled** and
drives the pad, with the slot's 3.3 V logic off. A VDD loss while enabled leaves the pad enabled.

### Trial variants (temporary netlist copies; files `powerup_ls_before_swap_trial_*.csv`)

| variant | ring ramps (8 runs) | VDD off while enabled | normal disabled | file |
|---|---|---|---|---|
| `swap`: shifter inputs swapped (XM8 gate ls_inn, XM1 gate ls_inp), its output is en_b, XIEP / XIEN make en_hv | off (ring 0.4 .. 0.6 nA) | still **ON** | off | `..._trial_swap.csv` |
| `swapkeep`: swap + weak pull-up on ls_s1n (pfet_06v0 0.5 / 50 um, gate DVSS) | off | **off**: en_hv falls at 20.9 us (VDD edge 20 .. 21 us); ring 13 nA at 60 us | off | `..._trial_swapkeep.csv` |
| `keepn`: original polarity + weak pull-down on ls_s1n (nfet 0.5 / 50 um, gate DVDD) | 1 us ramps still ON, 100 us off | still ON | off | `..._trial_keepn.csv` |

`swapkeep`: the keeper carries 0.34 / 0.44 / 1.17 / 1.44 uA at DVDD 3.0 / 3.3 / 5.0 / 5.5 V while the pad is enabled
(against about 0.3 mA of the pad) and nothing while it is disabled (s1n high). Why it works: after the swap the enabled
state's low node is ls_s1n, held low only by XM1 (gate ls_inp, from VDD); with VDD gone nothing holds it and the keeper
pulls it to the disabled state; at power-up the keeper sets the same state. In the original polarity the enabled state
is held by the cross-coupled PMOS XM9, which a weak pull-down cannot overcome (`keepn`).
