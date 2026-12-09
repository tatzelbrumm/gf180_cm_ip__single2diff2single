# Back-annotation from the output pad layout (session l2-output-pad, for g2-output-pad)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-output-pad`. Layout:
`macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz` (wide pad, ring widened:
`gf180_cm_io__asig_out_wr4_4`, 155 x 350 um), built by `scripts/l2_output_pad/build_wide.py`. Common rules: "Layout
decides"; the schematic follows these points. Source netlists referred to:
`macros/gf180mcu_IOPadDiff2Single/netlist/source/*.spice` (g2-output-pad, as merged on `migration`: `en_delay`
f3cb84d / 2533d14; level-shifter polarity ae7d3e20; `d2s_unit_r2` 09d36700; checked 2026-12-03 against `migration` 6b5bf901 and later). The layout's LVS references: `netlist/layout/gf180mcu_IOPadDiff2Single_struct.spice`
(the cells as drawn; Magic + netgen match the layout to it) and, compared with the source + this file by
`scripts/l2_output_pad/lvs_equiv.py`, `verification/lvs/equiv/gf180mcu_IOPadDiff2Single_sch_lvs.spice`.
Sheets: `macros/gf180mcu_IOPadDiff2Single/schematic/xschem/`.

| # | What the layout does | Source netlist today | Change asked for in the schematic | Electrical effect | xschem sheet |
|---|---|---|---|---|---|
| 1 | Level shifter `en_3v3 -> en_b` (polarity of g2-output-pad ae7d3e20: XM8 gate `ls_inn`, XM1 gate `ls_inp`, output `en_b`; `en_hv` = not `en_b` by XIEP 8 / 0.55 um nf 4, the third row of `d2s_lsp2`, and XIEN 4 / 0.7 um nf 4 in `d2s_nmisc3`; 2026-12-03): the circuit of glue `level_shift_5v` (`macros/glue/level_shift_5v/netlist/schematic/level_shift_5v_magic.spice`), same topology, widths and finger counts, re-laid on Metal1 / Metal2 in 6 V devices at their minimum lengths (NMOS L 0.7, PMOS L 0.55 instead of the glue cell's `*_05v0` at 0.6 / 0.5 um); inputs from two glue `std_inv_2` on the pad's always-on `VDD` (ground `DVSS`): `ls_inn = not en_3v3`, `ls_inp = not ls_inn`. Cells `d2s_lsn`, `d2s_lsp2`, 2 x `std_inv_2` at the top of strip EH | was `XLS ... ls_ideal` (behavioural); **taken** (source on `migration`, 2026-12-02) | done | static current 0 in both states; disabled when `en_3v3` is low or floating (PDE1 / PDE2 pull it down) while `VDD` is up. Fail-safe rerun on the extracted pad: `scripts/l2_output_pad/sim_failsafe.py` | `gf180mcu_IOPadDiff2Single.sch` (instance XLS; `ls_ideal.sch` no longer used) |
| 2 | 2 kOhm resistors of the two `d2s_sp2k` stages on the p-substrate (cells `d2s_rsa`, `d2s_rsb`, made like `rser_pair`) | was body terminal `vdd`; **taken** (`XR0 pad core vss`, source on `migration`, 2026-12-02) | done | parasitic resistor-to-body capacitance to ground instead of the ring: a few fF | `d2s_sp2k.sch` |
| 3 | `std_inv_2`'s ground on `DVSS` | (new, with item 1) | as item 1 | `vss5v0` and `vss3v3` are one net in this harness (`docs/migration/g2-slot/INTERFACE.md` section 1) | `gf180mcu_IOPadDiff2Single.sch` |
| 4 | Units: XA = u0, XB = u1, XC1 = u2, XC2 = u3 of `d2s_units4` (`pmos_unit_array4` regenerated with a 54 um resistor channel); tails as 4 fingers of 5 um | unit_r2 tails nf 2 | tails nf 4 (W, L unchanged) | none (same W, L) | `unit_r2.sch` |
| 5 | NCL, NCA as 4 fingers of 2 um (`nab_d2s_pad`) | nf 1 | nf 4 | none (checked: one finger instead of four changes I_Q by < 0.1 uA) | `d2s_mpdda_pd.sch` |
| 6 | Fold cascodes CX / CY in two rows (`d2s_ncasc2`, 4 fingers of 7.5 um each) | nf 4 | none | none | `d2s_mpdda_pd.sch` |
| 7 | Dummies added by the primitives (end strips on `DVSS`, tail dummies on `DVDD`, resistor dummies on `DVSS`) | not in the schematic | none (listed in the structural reference) | none | none |
| 8 | Nets cross between the strips and the pad part on Metal3 (2026-12-03: `en_hv` no longer crosses; `en_b` crosses at y 309.5, taps x 55.3 / 110.0; `vabn` at y 229.5 straight from its nab escape stub, taps x 43.73 / 108.2; table below from the 2026-12-02 build, not re-extracted), in the 1 um gaps between the pad's Metal3 rail bands (COMMON_RULES "Metal3 crossings in wide pads"): bias lines and the enable only, table below | (wiring) | none; the added capacitance is stated below for the schematic's parasitic estimate | about 0.22 fF per um to the two neighbouring bands, 11 to 25 fF per net; all eight are low-impedance nodes | none |
| 9 | TDN and SABN at the schematic's W 1 um: drawn in `d2s_nmisc2` (a variant of `nmisc_d2s_pad`, made here with the l1 generator; the l1 cell has them at 2 um) | `w=1u` | none (resolved in the layout) | none | none |
| 10 | BN (the `vbn` diode) as one finger of 6 um: `nmirror_tree_pad` redrawn by `l1-nmos-arrays` (2fb5dac) after this item showed the 4 x 1.5 um form raising the output stage's I_Q by 15 % | `XBN ... w=6u l=6u nf=1` | none (resolved in the layout) | I_Q at typical as the schematic (SUMMARY) | none |
| 11 | `en_delay` (XED) drawn as three cells: `d2s_edp` (XDLP, XDIP, XD2P, XD3P), `d2s_edn3` (XDIN, XD2N, XD3N) and `d2s_edc` (XDC, one finger 10 / 10 um), all at the schematic's sizes, nf 1, in the pad part right of the CDM block | `XED en_b vbp en_hvd en_bd DVDD DVSS en_delay` | none | none | `en_delay.sch` (unchanged) |
| 12 | Switch gates as the schematic: `d2s_psw3` (variant of `pmos_d2s_switches`: SA, SABP on `en_hvd`, BPC; no IEP since ae7d3e20), `d2s_nsb` (SB on `en_bd`), `d2s_nmisc3` (SABN on `en_bd`, XTDI added, iref to DVSS, gate `en_b`; XIEN as 4 x 1 um, drain `en_hv`, gate `en_b`) | as drawn | none | none | none |
| 13 | Pad cell: `gf180_cm_io__asig_out_wr4_4`, the VSS tap ring of the pad's rail cell moved out to the wide cell's edges (x -40 / 115), rail cells renamed `*_wro4_4` (`scripts/l2_output_pad/make_pad_wr.py`, the procedure of l2-input-pad) | pad symbol `gf180_cm_io__asig_out` | none (same pins, same devices) | none | none |
| 14 | NMOS bulks (and the bodies of the resistors, capacitors and diodes) on DVSS through the cells' own p+ rings; each such cell stands in an ISOSUB (23/5) region over its outline, as the pad's own DVSS devices do; outside them the substrate is VSS (the pad's tap ring) | DVSS | as drawn | substrate under the amplifier tied to DVSS locally; DVSS and VSS separate nodes in the extraction too (the harness's pad-frame LVS) | none | every sheet with NMOS |
| 15 | NMOS primitives with a single contact-row ring (owner "DOUBLE GUARD RING MAY BE EXCESSIVE"; l1-nmos-arrays 20604d0c, accepted, via `migration`): `nab_d2s_pad` one row (32.54 x 12.44 um, buses at 0.66 um pitch, reached by hand escapes at its east end under the PAD strap, `build_wide.prewire_nab`), `nsink_d2s_pad` with its tap strip (58.46 x 24.91), `nmirror_tree_pad` (59.24 x 27.16); the derived cells (`d2s_ncasc2`, `d2s_nmisc3`, `d2s_nsb`, `d2s_lsn`, `d2s_lsp2`, en_delay cells) regenerated with the accepted generator | as drawn | none | none (same devices) | none |
| 16 | Strip EH reordered: `d2s_nmisc3` above the mirror tree, right under the shifter (it takes `en_b` / `en_hv` / `en_3v3`), the tree next to the PMOS legs it feeds | (placement) | none | none | none |

No device size had to change for the floorplan on the wide pad.

## Item 8: the Metal3 crossings

Gap y (pad-local um), span, the two rail bands it runs between, and its capacitance to them: sidewall coupling 54.507 aF/um / (0.31 + 0.188) um per side, from `$PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD-extract.tech` (`defaultsidewall allm3`), over the drawn length. The last column is the net's whole wiring capacitance in the extraction (`scripts/l2_output_pad/pex_netcap.py`, output `results/pex_netcap.txt`: every capacitor on the net, cell-internal metal included; largest partners in brackets; Magic's extraction names DVSS `VSS`, the two are one node through the substrate). Device capacitances are in the models, not here.

| Net | Gap y | Span x (um) | Length (um) | Bands below / above | Crossing C (fF) | Net wiring C, PEX (fF), largest partners |
|---|---|---|---|---|---|---|
| `vbn` | 197.5 | -1.69 ... 109.69 | 111.4 | DVDD / DVSS | 24.4 | 251.5 (VSS 117.0, DVDD 61.4) |
| `en_hv` | 229.5 | 58.31 ... 108.39 | 50.1 | DVDD / DVSS | 11.0 | 79.3 (VSS 32.8, DVDD 15.7) |
| `vabp` | 245.5 | 39.81 ... 108.39 | 68.6 | DVSS / VSS | 15.0 | 123.8 (VSS 57.5, DVDD 24.1) |
| `vabn` | 253.5 | 1.11 ... 108.39 | 107.3 | VSS / VDD | 23.5 | 204.3 (VSS 94.4, DVDD 36.0) |
| `vcn2` | 261.5 | 29.81 ... 108.39 | 78.6 | VDD / DVDD | 17.2 | 110.3 (VSS 28.9, DVDD 24.1) |
| `vbp` | 285.5 | -1.69 ... 111.19 | 112.9 | DVDD / DVSS | 24.7 | 376.8 (DVDD 199.9, VSS 76.7) |
| `vbnc` | 325.5 | 44.41 ... 112.09 | 67.7 | VSS / DVSS | 14.8 | 122.8 (VSS 64.7, DVDD 15.1) |
| `iref` | 333.5 | 52.81 ... 112.09 | 59.3 | DVSS / DVDD | 13.0 | 65.3 (VSS 33.0, DVDD 13.5) |

`vbnc`'s crossing is drawn by `prewire_ncasc` in `build_wide.py` (it leaves the fold cascodes' bus ends through the pocket right of `d2s_ncasc2`); the others by `build_pad.bridges` from `build_wide.BRIDGES`.

## Netlist of item 1 (as in the source netlist on `migration`, polarity of g2-output-pad ae7d3e20)

```spice
* input inverters: glue std_inv_2 (Avalon gf180mcu_as_sc_mcu7t3v3__inv_2) on the pad's VDD, ground DVSS
XI1 VDD DVSS en_3v3 ls_inn std_inv_2
XI2 VDD DVSS ls_inn ls_inp std_inv_2
* level_shift_5v (glue) on the ring, 6 V devices, inputs swapped: cross-coupled pair and two-stage buffer; out = en_b
XM8  ls_net1 ls_inn DVSS DVSS nfet_06v0 W=8u L=0.7u nf=2
XM1  ls_s1n  ls_inp DVSS DVSS nfet_06v0 W=8u L=0.7u nf=2
XM10 ls_net1 ls_s1n DVDD DVDD pfet_06v0 W=2u L=0.55u nf=2
XM9  ls_s1n  ls_net1 DVDD DVDD pfet_06v0 W=2u L=0.55u nf=2
XM4  ls_s2n  ls_s1n DVDD DVDD pfet_06v0 W=4u L=0.55u nf=2
XM3  ls_s2n  ls_s1n DVSS DVSS nfet_06v0 W=2u L=0.7u nf=2
XM2  en_b    ls_s2n DVDD DVDD pfet_06v0 W=8u L=0.55u nf=4
XM5  en_b    ls_s2n DVSS DVSS nfet_06v0 W=4u L=0.7u nf=4
* en_hv = not en_b (layout: XIEP third row of d2s_lsp2, XIEN in d2s_nmisc3)
XIEP en_hv   en_b   DVDD DVDD pfet_06v0 W=8u L=0.55u nf=4
XIEN en_hv   en_b   DVSS DVSS nfet_06v0 W=4u L=0.7u nf=4
```

## Task R strip cell (8 Dec): layout-forced changes against the split d2s_slot

Strip `d2s_slot` (`scripts/l2_output_pad/build_strip.py`, floorplan `FLOORPLAN_REJOIN.md`). Devices of the sheet are
unchanged; only dummies change:

| block | before (split d2s_slot) | strip | sheet change |
| --- | --- | --- | --- |
| fold cascodes CX / CY | `d2s_ncasc2` (finger rows): dummies `X2 vss vss vss vss nfet_06v0 L=3u W=30u nf=4` (gate on vss) | l1-nmos-arrays' `ncasc_d2s_pad` with 1 um end dummies (e171c992): dummies `XM2 vss vbnc vss vss nfet_06v0 L=3u W=4u nf=4` (gate on vbnc) | dummies only, if the sheet carries them (owner: dummy gate "whatever is more compact"); LVS takes the dummies from the structural reference |
| units | `d2s_units4` 35.72 x 124.08 | P8b `d2s_units4` 37.42 x 124.78 (l1-pmos-arrays ce2ee98f): a second tap contact row on the tail rings' left / right sides | none |
| tails | `d2s_ptails2`, `pmos_d2s_bias_tails` | P5, 1.0 um column gap (l1-pmos-arrays 0e6b5012) | none |
| degeneration | `deg_r4_ab` with its ring | P1, bottom tap strip only (l1-passives 1387a28a); dummies unchanged | none |
| inverters | XI1 / XI2 apart | abutted, pitch 3.36 um (l1-logic-macros P4) | none |
