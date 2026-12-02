# Output pad: schematic changes the layout must take over (g2-output-pad -> l2-output-pad)

Source of truth: `macros/gf180mcu_IOPadDiff2Single/netlist/source/` and the xschem sheets drawn from it
(`schematic/xschem/`, checked device by device with `scripts/check_sheets.py`, MISMATCHES 0). Sizes and operating
points of every device: `DEVICES.md`. Changes listed newest first.

## 2026-12-02: subcircuit renamed unit_r2 -> d2s_unit_r2 (no device change)

Both pads had a `.subckt unit_r2` with different contents; in the project top only one survives (the input pad's comes
first on the path). This pad's unit is now `d2s_unit_r2` (`netlist/source/units.spice`, the four instances XA / XB /
XC1 / XC2 in `d2s_mpdda_pd`, sheet and symbol `schematic/xschem/d2s_unit_r2.*`). LVS references that name the subckt
take the new name; no layout cell of this pad is called unit_r2 (the layout uses d2s_units4). The pad cell's symbol is
now the owner's (`macros/gf180_cm_io`), the local copy is gone.

## 2026-12-02: enable level shifter polarity (coordinator decision `swap`) — for the layout after acceptance

Why: glue level_shift_5v comes up with ls_s1n high when the ring rises with VDD off (l1-logic-macros); in the old
polarity that was ENABLED (the pad drove 1.12 mA with the slot's logic off). Now that state means disabled
(`verification/sim/results/POWERUP_LS.md`). level_shift_5v itself is unchanged; only its input and output wiring and
the pad's own enable inverter change:

| instance | before | now |
|---|---|---|
| XM8 (nfet 8 / 0.7 nf 2) gate | ls_inp | **ls_inn** |
| XM1 (nfet 8 / 0.7 nf 2) gate | ls_inn | **ls_inp** |
| XM2 / XM5 (shifter output stage) drain | en_hv | **en_b** |
| XIEP (pfet) | D en_b, G en_hv, 2 / 0.7 nf 1 | **D en_hv, G en_b, 8 / 0.55 nf 4** |
| XIEN (nfet) | D en_b, G en_hv, 1 / 0.7 nf 1 | **D en_hv, G en_b, 4 / 0.7 nf 4** |

XIEP / XIEN take the size of the shifter's output stage so that en_hv keeps its drive. m1.py identical; enable set
(linc_dly) 36 / 36 pass, unchanged within 2 ns; check_sheets MISMATCHES 0. Not fixed by this: a VDD loss while enabled
still leaves the pad enabled (a keeper on ls_s1n would fix it; held, it goes to the owner of level_shift_5v).

## 2026-12-02: taken from the layout (l2-output-pad BACKANNOTATION.md, items 1 .. 3)

Source: `docs/migration/l2-output-pad/BACKANNOTATION.md` on `claude/l2-output-pad`. The remaining items there (4 .. 13)
ask for no schematic change.

| item | change in `netlist/source/` and the sheets | check |
|---|---|---|
| 1 + 3 | `XLS ... ls_ideal` removed (subcircuit and `ls_ideal.sch / .sym` deleted). In the top cell: `XI1`, `XI2` = glue `std_inv_2` on VDD, ground DVSS (`ls_inn = not en_3v3`, `ls_inp = not ls_inn`); `XM8 XM1 XM10 XM9 XM4 XM3 XM2 XM5` = glue `level_shift_5v` in 6 V devices (NMOS L 0.7 um, PMOS L 0.55 um), sizes and fingers as the layout's netlist; output `en_hv`. Symbol `std_inv_2.sym` includes the glue netlist `macros/glue/std_inv_2/netlist/schematic/std_inv_2_magic.spice` | op, tt 27 C: enabled en_hv = DVDD (3.0 / 5.5 V), disabled 0 V; VDD current 15 pA; ring off 0.14 / 0.28 nA |
| 2 | `d2s_sp2k`: `XR0 pad core vss ...` (body on vss = DVSS, was vdd = DVDD) | `d2s_sp2k.sch` |

`scripts/m1.py` (3.0 / 3.3 / 5.0 / 5.5 V, tt 27 C) prints the same numbers before and after (gain 0.5000, I_Q 198 /
205 / 231 / 236 uA, PM 76.2 .. 77.1 deg). `scripts/check_sheets.py`: MISMATCHES 0 (the top sheet 22 devices). Deck rerun
of the affected groups: `verification/acceptance/results/README.md`.

## 2026-12-02: enable sequencing (coordinator decision, option (a)) — commit after f3cb84d

Why: on enable, the bias tree settles about 0.3 us after the class-AB control's PMOS side. The output gates released
at once let `b` rise before `a` fell, and the pad dipped by up to 450 mV (deck enable tests, limit 400 mV;
`verification/acceptance/results/linc/summary.md`). Now the output-gate clamps SA / SB **and** the class-AB clamps
SABP / SABN are released by a delayed copy of the enable. Releasing only SA / SB is not enough: with SABP / SABN
already open, ABN bridges `a` to the still-clamped `b` and pulls `a` low through SA, so the pad jumps up by 1.8 V
(simulated, ss -40 C 3.0 V).

New block `en_delay` (instance `XED` in the top cell, sheet `schematic/xschem/en_delay.sch`), all on the ring
DVDD / DVSS, 6 V devices:

| instance | device | D G S B | W / L (um) | role |
|---|---|---|---|---|
| XED.XDLP | pfet_06v0 | xs vbp DVDD DVDD | 2 / 4 | starved pull-up: 1/10 of BP on `vbp`, about 0.5 uA once the tree runs |
| XED.XDIP | pfet_06v0 | x en_b xs DVDD | 1 / 0.7 | inverter pull-up, gated by en_b |
| XED.XDIN | nfet_06v0 | x en_b DVSS DVSS | 1 / 0.7 | inverter pull-down: disable acts at once |
| XED.XDC | nfet_06v0 | DVSS x DVSS DVSS | 10 / 10 | gate capacitor on `x`, about 0.3 pF (a transistor, not cap_nmos: see below) |
| XED.XD2P / XD2N | pfet / nfet_06v0 | en_bd x DVDD / DVSS | 1 / 0.7, 1 / 0.7 | squares the ramp: en_bd |
| XED.XD3P / XD3N | pfet / nfet_06v0 | en_hvd en_bd DVDD / DVSS | 2 / 0.7, 1 / 0.7 | en_hvd = not en_bd |

Rewired gates in `d2s_mpdda_pd` (two new ports `en_hvd en_bd`, after `en_hv en_b`):

| instance | gate before | gate now |
|---|---|---|
| Xd.XSA (pfet 2 / 0.7, a -> DVDD) | en_hv | **en_hvd** |
| Xd.XSB (nfet 2 / 0.7, b -> DVSS) | en_b | **en_bd** |
| Xd.XSABP (pfet 1 / 0.7, vabp -> DVDD) | en_hv | **en_hvd** |
| Xd.XSABN (nfet 1 / 0.7, vabn -> DVSS) | en_b | **en_bd** |

New nets: `x`, `xs` (inside XED), `en_hvd`, `en_bd` (XED -> Xd). `vbp` gets one more gate (XED.XDLP), placed near the
tree. Area [I]: about 100 um2 for XDC plus about 60 um2 for the seven small devices, with spacing about 250 um2.
Static current: none (x settles at DVDD; pA leakage, DEVICES.md).

The gate capacitor is an nfet_06v0 on purpose: the PDK's cap_nmos_06v0_b makes ngspice stall in quiet transients
(`verification/acceptance/make_model_linc.py`); a MOSFET gate uses the BSIM charge model and simulates cleanly.

## 2026-12-02: iref pull-down when disabled — commit f3cb84d

| instance | device | D G S B | W / L (um) | role |
|---|---|---|---|---|
| Xt.XTDI | nfet_06v0 | iref en_b DVSS DVSS | 1 / 0.7 | disabled: the slot's iref leg, if still on, goes to DVSS (XTGN is open); off when enabled |

Placed next to XTGN / XTDN at the iref input of the bias tree.
