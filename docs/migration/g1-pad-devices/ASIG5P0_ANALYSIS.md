# The stock analog pad `gf180mcu_ocd_io__asig_5p0` as the slot 16 pads: protection and what the slot must add

Session `g1-pad-devices`, 2026-12-02, on the coordinator's request (no custom or wide pads; amplifiers in the slot).
Marks: [V] read from the file named, [I] inferred or simulated with the typical models, [U] unverified.
`P` = `$PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io` (open_pdks `e7a6777`); `B:` = harness fork
`tatzelbrumm/gf180mcu_ocd_chipalooza` (as cited in `docs/PAD_STRUCTURES.md`).

## 1. What `asig_5p0` contains, and what the gutted pads had

| | `asig_5p0` (stock) | gutted `gf180_cm_io__asig_in` / `_out` (this session) |
| --- | --- | --- |
| pin to DVDD | D3 `diode_pd2nw_06v0`, 4 x (3 x 50 um) = 600 um2, P 424 um [V] `P/spice/gf180mcu_ocd_io.spice:5` | PMOS output fingers' drains (`pfet_06v0_dss`, 12 x 40 resp. 60 um, L 0.7, d_sab 2.78 um) [V] |
| pin to DVSS | D2 `diode_nd2ps_06v0`, 4 x (3 x 50 um) = 600 um2 [V] `:4` | NMOS output fingers' drains (`nfet_06v0_dss`, 8 x 38/1.15 resp. 37/0.8, d_sab 3.78 um) [V] |
| DVSS to DVDD | D1 `diode_nd2ps_06v0`, 4 x (1 x 40 um) [V] `:3` | (removed with the base cell's antenna diodes) |
| decoupling | XC1 `cap_nmos_06v0` 36 x 15 x 15 um, about 17.6 pF DVDD-DVSS [V] `:6`, [I] value | the base cell's 12 MOS caps removed [V] `scripts/pad_gut/README.md` |
| series resistor | **none**: the pin is one Metal2 net from bond pad to core edge, 8 strips, 20.32 um total [V] `docs/PAD_STRUCTURES.md` 4.3 | 4 x `ppolyf_u` 2.5 x 2.8 um in parallel, about 110 Ohm (449 Ohm each) [V]/[I] |
| secondary (CDM) diodes | **none** [V] | 2 x `diode_nd2ps_06v0` 20 x 1 um to DVSS, 2 x `diode_pd2nw_06v0` 20 x 1 um to DVDD, on `ana` (`comp018green_esd_cdm`) [V] |
| rail clamp | **none in the pad**; DVDD-DVSS clamps (4000 um NMOS, RC timer) only in `dvdd`/`dvss`/corner cells, nearest `pad_vss5v0_5` 510 um away [V] `docs/PAD_STRUCTURES.md` 5.1, 6.2 | same |
| VDD, VSS | pins, not connected inside [V] `:7-8` | VSS taps the substrate (tap ring) |
| removed by gutting | | pre-drivers, level shifters, input receiver, pull-up/down, gates, tie cells, MOS caps, antenna diodes [V] `scripts/pad_gut/README.md` |

## 2. The pin: leakage, capacitance, voltage range

| Quantity | Value | Mark, source |
| --- | --- | --- |
| DC leakage, DVDD 5.5 V, 27 C | below 1 fA (model floor) | [I] `macros/gf180_cm_io/testbenches/spice/tb_asig5p0_pin.spice`, typical |
| DC leakage, DVDD 5.5 V, **125 C** | -41 pA at 0 V, +53 pA at 2.75 V, +93 pA at 5.5 V (diode models only; silicon may be higher) | [I] same deck |
| junction capacitance D2 + D3 | 0.79 pF (27 C), 0.81 pF (125 C) at 2.5 V; 0.80-0.96 pF over 0-5 V | [I] same deck; `docs/PAD_STRUCTURES.md` 9.2 |
| wiring capacitance inside the cell | about 1.15 pF (0.54 to DVDD, 0.38 to DVSS, 0.17 to substrate) | [I] `docs/PAD_STRUCTURES.md` 9.2 (KLayout 2.5D, unverified) |
| total at the pin, cell only | about 2 pF (+ slot routing, bond wire, package) | [I] |
| range without diode conduction | DVSS - 0.3 V to DVDD + 0.3 V (1 uA at -0.57 V / DVDD + 0.57 V, 27 C; 0.37 / 0.24 uA at -0.3 / +0.3 V, 125 C) | [I] `docs/PAD_STRUCTURES.md` 9.2 |
| ring supply | DVDD 4.5 / 5 / 5.5 V (the 5 V ring, always on; not the slot's switched `vdd_5v0`) | [V] `OCD:docs/specs/15_Operating_Conditions.csv`, `docs/PAD_STRUCTURES.md` 6.1, 6.3 |
| DC current | 10 mA rated | [V] `OCD:docs/specs/02_Cell_List.csv:18-20` |
| ESD targets | HBM 2 kV, MM 200 V, CDM 500 V ("Target") | [V] `OCD:docs/specs/16_ESD_Protection.csv` |
| unpowered ring (DVDD 0 V) | pin clamped near 0.7 V; 94 uA into DVDD at 0.7 V | [I] `docs/PAD_STRUCTURES.md` 9.2 |

## 3. What the slot must add at each pin

The library's own rule: "The analogue signal pads contain only HBM protection diodes. If they are connected to input
gates, the designer needs to include CDM protection network near to these gates"; "The perimeter of the CDM diode should
be larger than 25 um. The CDM resistor should be larger than 50 [Ohm] and should be realized using appropriate poly
resistor"; drawn as series resistor, then one diode to DVDD and one to DVSS [V] `OCD:docs/analog.rst:15,25`,
`OCD:docs/specs/Analogue_Signal_Cells2.png` (`docs/PAD_STRUCTURES.md` 4.4).

| Pin | Needed [I] | Values (proposal) |
| --- | --- | --- |
| **input** (gates of the 6 V pair) | series poly resistor + diode to each rail, at the input pair, inside its guard ring | the gutted input pad's block meets the rule: 4 x `ppolyf_u` 2.5 x 2.8 um in parallel, about 110 Ohm; 2 x 20 x 1 um diodes each way (P 42 um each, 84 um per direction > 25 um). Either instance the PDK cell `comp018green_esd_cdm` (30.9 x 43.2 um, its own supply taps reach Metal3) in the slot, or draw the same: R >= 50 Ohm (100-200 Ohm keeps the pole above 100 MHz for a few pF of gate) and `diode_nd2ps_06v0` / `diode_pd2nw_06v0` with perimeter >= 25 um each. The 6 V gate oxide (6.5 V / 6 V max DC, `drm_14_1.rst:14`) then sees at most the clamped node. |
| **output** (class-AB drains on the pin) | no series resistor in the signal path (10 mA, swing); the drains are the second stage | draw the output devices as the PDK's output pads do: salicide-blocked drains (`nfet_06v0_dss`, `pfet_06v0_dss`, d_sab 3.78 / 2.78 um), L >= 0.8 / 0.7 um, fingers 25-60 um (manual `HVNESD`/`HVPESD`, `scripts/pcells/README.md`), guard rings, drains on the shortest path to the pin; their gates must never float (pre-driver or tie). If plain 6 V devices are used, a small ballast (`ppolyf_u`, 10-20 Ohm) per finger is the alternative [U]. |
| **rails of the added diodes** | the pad's own diodes go to the 5 V ring; the slot has only `vdd_5v0` / `vss_5v0` (and 3.3 V) | `vdd_5v0` of the slot is **switched** (`power_stage`, `user_avdd[15]`): with the slot off, a signal on the pin back-powers it through an up-diode. Grounds are direct. Decision: up-diode to `vdd_5v0` (accept back-powering, current limited by the series R) or down-diode only [V] `docs/PAD_STRUCTURES.md` 6.3. |

## 4. Harness rules for a slot pin on `s16_an[k]`

| Rule | Source |
| --- | --- |
| "a dedicated pad runs straight to the bond pad with nothing in between": the slot pin is the pad's `ASIG5V` net, no resistor or switch in the frame | [V] `B:verilog/rtl/slot16_wrapper.v:62-71` |
| the pins arrive as Metal3, 2 x 44.32 um, on the wrapper's west edge: `s16_an[0]` y 272.70-317.02, `s16_an[1]` y 102.70-147.02 um | [V] `B:magic/slot16_wrapper.mag:184,186` |
| the README's "non-ESD"/"_esd" second pin pair was written for another process; on this chip the pad has one core terminal | [V] `B:README:276-290` against `P/spice/...:2` |
| pad type changes only in coordination with the slot's designer (`config.txt`) | [V] `B:config.txt:36-58` |
| the slot's `vdd_5v0` / `vdd_3v3` are switched, `vss_5v0` / `vss_3v3` direct; ground-domain separation is an open LVS item | [V] `B:verilog/rtl/chipalooza_frame.v:895-913`, `B:README:456-460` |

No rule found that forbids or requires anything else between the pin and the slot's circuits [V for the files read].

Rerun: `cd macros/gf180_cm_io/testbenches/spice && ngspice -b tb_asig5p0_pin.spice`.
