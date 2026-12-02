# Back-annotation from the output pad layout (session l2-output-pad, for g2-output-pad)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-output-pad`. Layout:
`macros/gf180mcu_IOPadDiff2Single/layout/gds/gf180mcu_IOPadDiff2Single.gds` (wide pad `gf180_cm_io__asig_out_w4_4`, 155 x 350
um), built by `scripts/l2_output_pad/build_wide.py`. Common rules: "Layout decides"; the schematic follows these points.
Source netlists referred to: `macros/gf180mcu_IOPadDiff2Single/netlist/source/*.spice` (g2-output-pad, as merged on `migration`).

| # | What the layout does | Source netlist today | Change asked for in the schematic | Electrical effect |
|---|---|---|---|---|
| 1 | Level shifter `en_3v3 -> en_hv`: the circuit of glue `level_shift_5v` (`macros/glue/level_shift_5v/netlist/schematic/level_shift_5v_magic.spice`), same topology, widths and finger counts, re-laid on Metal1 / Metal2 in 6 V devices at their minimum lengths (NMOS L 0.7, PMOS L 0.55 instead of the glue cell's `*_05v0` at 0.6 / 0.5 um); inputs from two glue `std_inv_2` on the pad's always-on `VDD` (ground `DVSS`): `ls_inn = not en_3v3`, `ls_inp = not ls_inn` (the pad scheme of `macros/glue/level_shift_5v/testbenches/spice/results/level_shift_5v_failsafe_padscheme.md`). Cells `d2s_lsn` (77.6, 329), `d2s_lsp` (95.6, 331), 2 x `std_inv_2` (107.6, 318.8 / 311.6) at the top of strip EH (pad-local um); `en_3v3` comes from its pin (x 40.19) along the core edge | `XLS ... ls_ideal` (behavioural) | replace `XLS` by the netlist below | static current 0 in both states; disabled when `en_3v3` is low or floating (PDE1 / PDE2 pull it down) while `VDD` is up. Coordinator's conditions (2026-12-01 22:35): same circuit as the glue cell, LVS against this netlist, fail-safe rerun on the extracted pad (`scripts/l2_output_pad/sim_failsafe.py`). The glue cell itself cannot be placed: its pins are on Metal3, the supply rail layer over the whole pad |
| 2 | 2 kOhm resistors of the two `d2s_sp2k` stages on the p-substrate (cells `d2s_rsa`, `d2s_rsb`, made like `rser_pair`) | `XR0 pad core vdd ppolyf_u_1k_6p0 ...` (body terminal `vdd`) | body terminal `DVSS` | parasitic resistor-to-body capacitance now to ground instead of the ring: a few fF |
| 3 | `std_inv_2`'s ground on `DVSS` | (new) | | `vss5v0` and `vss3v3` are one net in this harness (`docs/migration/g2-slot/INTERFACE.md` section 1); the inverter's substrate tap is the pad substrate anyway |
| 4 | Units: XA = u0, XB = u1, XC1 = u2, XC2 = u3 of `d2s_units4` (= `pmos_unit_array4` regenerated with a 54 um resistor channel instead of 46.5, for the routing between the array and `deg_r4_ab`); tails as 4 fingers of 5 um | unit_r2 tails nf 2 | tails nf 4 (W, L unchanged) | none (same W, L) |
| 5 | NCL, NCA as 4 fingers of 2 um (`nab_d2s_pad`) | nf 1 | nf 4 | none |
| 6 | Fold cascodes CX / CY in two rows (`d2s_ncasc2`, 4 fingers of 7.5 um each) | nf 4 | none | none |
| 7 | Dummies added by the primitives (end strips on `DVSS`, tail dummies on `DVDD`, resistor dummies on `DVSS`) | not in the schematic | none (listed in the structural reference `netlist/layout/gf180mcu_IOPadDiff2Single_struct.spice`) | none |
| 8 | Eight nets cross between the strips and the pad part on Metal3, in the 1 um gaps between the pad's Metal3 rail bands (COMMON_RULES "Metal3 crossings in wide pads"): bias lines and the enable only, table below | (wiring) | none; the added capacitance is stated below for the schematic's parasitic estimate | each track is 0.38 um wide, 0.31 um from the rail band on either side: about 0.22 fF per um to those two bands (Magic coefficients), 11 to 24 fF per net. All eight nets are low-impedance nodes (diode-connected bias gates, the reference current input, a logic output), and the rail bands they couple to are the supplies their devices are referred to, or a quiet one |
| 9 | `nmisc_d2s_pad` (l1 primitive, `l1-nmos-arrays`) draws TDN (ni pull-down, gate `en_b`) and SABN (`vabn` pull-down, gate `en_b`) at W 2 um / L 0.7 um | `XTDN ... w=1u l=0.7u`, `XSABN ... w=1u l=0.7u` | either the schematic takes W 2 um, or `l1-nmos-arrays` redraws them at 1 um (its PRIMITIVES.md table says 1 um; its netlist and layout have 2 um) | power-down switches, off in operation: leakage doubles (pA); on-resistance halves when disabled. Found by `scripts/l2_output_pad/lvs_equiv.py` (netgen property check) |

No device size had to change for the floorplan on the wide pad.

## Item 8: the Metal3 crossings

Gap y (pad-local um), span, the two rail bands it runs between, and its capacitance to them: sidewall coupling 54.507 aF/um / (0.31 + 0.188) um per side, from `$PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD-extract.tech` (`defaultsidewall allm3`), over the drawn length. The net's whole wiring capacitance from the extraction is in the last column.

| Net | Gap y | Span x (um) | Length (um) | Bands below / above | Crossing C (fF) | Net wiring C, PEX (fF) |
|---|---|---|---|---|---|---|
| `vbn` | 197.5 | -1.69 ... 105.59 | 107.3 | DVDD / DVSS | 23.5 | PEX_vbn |
| `en_hv` | 229.5 | 58.31 ... 108.39 | 50.1 | DVDD / DVSS | 11.0 | PEX_en_hv |
| `vabp` | 245.5 | 39.81 ... 108.39 | 68.6 | DVSS / VSS | 15.0 | PEX_vabp |
| `vabn` | 253.5 | 1.11 ... 108.39 | 107.3 | VSS / VDD | 23.5 | PEX_vabn |
| `vcn2` | 261.5 | 29.81 ... 108.39 | 78.6 | VDD / DVDD | 17.2 | PEX_vcn2 |
| `vbp` | 285.5 | -1.69 ... 106.79 | 108.5 | DVDD / DVSS | 23.7 | PEX_vbp |
| `vbnc` | 325.5 | 44.41 ... 112.09 | 67.7 | VSS / DVSS | 14.8 | PEX_vbnc |
| `iref` | 333.5 | 52.81 ... 112.09 | 59.3 | DVSS / DVDD | 13.0 | PEX_iref |

`vbnc`'s crossing is drawn by `prewire_ncasc` in `build_wide.py` (it leaves the fold cascodes' bus ends through the pocket right of `d2s_ncasc2`); the others by `build_pad.bridges` from `build_wide.BRIDGES`.

## Netlist of item 1 (replaces `XLS en_3v3 en_hv VDD VSS DVDD DVSS ls_ideal` in `gf180mcu_IOPadDiff2Single`)

```spice
* input inverters: glue std_inv_2 (Avalon gf180mcu_as_sc_mcu7t3v3__inv_2) on the pad's VDD, ground DVSS
XI1 VDD DVSS en_3v3 ls_inn std_inv_2
XI2 VDD DVSS ls_inn ls_inp std_inv_2
* level_shift_5v (glue) on the ring, 6 V devices: cross-coupled pair and two-stage buffer; out = en_hv
XM8  ls_net1 ls_inp DVSS DVSS nfet_06v0 W=8u L=0.7u nf=2
XM1  ls_s1n  ls_inn DVSS DVSS nfet_06v0 W=8u L=0.7u nf=2
XM10 ls_net1 ls_s1n DVDD DVDD pfet_06v0 W=2u L=0.55u nf=2
XM9  ls_s1n  ls_net1 DVDD DVDD pfet_06v0 W=2u L=0.55u nf=2
XM4  ls_s2n  ls_s1n DVDD DVDD pfet_06v0 W=4u L=0.55u nf=2
XM3  ls_s2n  ls_s1n DVSS DVSS nfet_06v0 W=2u L=0.7u nf=2
XM2  en_hv   ls_s2n DVDD DVDD pfet_06v0 W=8u L=0.55u nf=4
XM5  en_hv   ls_s2n DVSS DVSS nfet_06v0 W=4u L=0.7u nf=4
```
