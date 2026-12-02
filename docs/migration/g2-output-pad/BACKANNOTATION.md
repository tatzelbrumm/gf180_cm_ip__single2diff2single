# Output pad: schematic changes the layout must take over (g2-output-pad -> l2-output-pad)

Source of truth: `macros/gf180mcu_IOPadDiff2Single/netlist/source/` and the xschem sheets drawn from it
(`schematic/xschem/`, checked device by device with `scripts/check_sheets.py`, MISMATCHES 0). Sizes and operating
points of every device: `DEVICES.md`. Changes listed newest first.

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
