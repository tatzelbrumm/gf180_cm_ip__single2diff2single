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

No device size had to change for the floorplan on the wide pad.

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
