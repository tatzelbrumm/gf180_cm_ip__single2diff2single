<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# slot_16, extracted netlists of the delivered layout (task V row 5)

| file | view | content |
| --- | --- | --- |
| `macros/slot_16/netlist/rcx/slot_16.spice` | rcx | full RC: Magic `sak-pex.sh -m 3` (`extract do resistance`, `extresist` threshold 10 Ohm, minres 1 Ohm, mindelay 1 ps; coupling C). 1227 devices, 4809 R, 4491 C |
| `macros/slot_16/netlist/pex/slot_16.spice` | pex | C with coupling, no resistance: `sak-pex.sh -m 2`. 1227 devices, 2395 C |

- **Layout:** the delivered `slot_16.gds`: `tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3`, `final/gds/slot_16.gds`,
  md5 `05e0f3abe5aaf78d2e55e12c875e044e`. The same bytes are in `handoff/gf180_cm_slot16/final/gds/` on `migration` (the
  script checks the md5 before it extracts).
- **Device count:** 1227 in both, equal to the Magic extraction behind the accepted netgen LVS match of this layout.
- **Pins:** `.subckt slot_16` has the pins of the slot_16 sheet (`macros/slot_16/netlist/source/slot_16.spice`), in
  its order, so a testbench swaps the schematic netlist for this file one to one. Inside it calls the extracted
  subcircuit (`slot_16_rcx` / `slot_16_pex`, the layout's 64 labelled pins).
  - Sheet `dig_in<k>` / `dig_out<k>` = layout `dig_in[k]` / `dig_out[k]`.
  - Layout pins the sheet does not use (`dig_in[7..23]`, `clk`, `reset`, `vbias`, `ibias0`, `ibias1`) stay inside the
    wrapper, each tied to ground by 1 TOhm.
  - `pex`: `vss_3v3` and `vss_5v0` are one node there (they meet in the substrate). The wrapper joins the sheet pin
    `vss_3v3` to it by 1 mOhm, not by 0 V, so a testbench that drives both pins gets no loop of voltage sources.
  - `rcx`: the two are one net with resistance between the labels.
- **Floating metal:** each group of nodes that no device terminal and no used pin reaches is tied to ground by 1 TOhm
  (`Rfloat*`, 22 groups). No effect on AC or transient results; it keeps the DC operating point regular.
- **Models:** besides `typical` / `res_typical` / `bjt_typical` / `diode_typical` of `sm141064.ngspice`, the netlist
  needs **`moscap_typical`**, for `cap_nmos_06v0` and `cap_nmos_06v0_b`. Use the matching corner sections for the
  other corners. Device mix: nfet_06v0 258, pfet_06v0 422, nfet_05v0 100, pfet_05v0 100, nfet_03v3 94, pfet_03v3 94,
  ppolyf_u_1k_6p0 145, pnp_05p00x05p00 9, cap_nmos_06v0_b 3, cap_nmos_06v0 2.

## Check: DC operating point (ngspice, typical, 27 C)

The supplies are vdd_3v3 3.3 V and vdd_5v0 5.0 V. All other sheet pins go to ground through 1 MOhm, so `enable` is
low and the slot is disabled. Both views converge without a singular matrix:

| view | I(vdd_3v3) | I(vdd_5v0) | I(vss_5v0) | I(vss_3v3) |
| --- | --- | --- | --- | --- |
| rcx | 0.30 nA | 29.05 uA | 25.03 uA | 0.16 uA |
| pex | 0.30 nA | 29.06 uA | 25.21 uA | 0 |

These are sanity values only, not a characterization; the whole-slot supply currents are row 6 (g2-slot). The rest of
the 29 uA returns through the 1 MOhm ties.

## Rerun

    python3 scripts/l2_slot/rcx_slot16.py [<slot_16.gds>]    # default handoff/gf180_cm_slot16/final/gds/slot_16.gds

The script also writes Magic's log of each run, `slot_16.extract.log`, next to each netlist. Git ignores it (`*.log`).
