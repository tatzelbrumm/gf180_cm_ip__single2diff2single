# Delivered input pad, extracted with R and C (session l2-input-pad, task V rows 1 and 2)

What was delivered (`docs/launch/V_gaps_TASK.md`): `tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3`. The same bytes are
in `handoff/gf180_cm_slot16/` on `migration`; every command below reads that copy (md5 checked against a clone of the
package at `914eea3`: identical). Numbers [V], from the files named.

| Part | Delivered file | md5 (file / uncompressed) | Cell |
| --- | --- | --- | --- |
| pad part | `pads/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.gds.gz` | `b9f5a964e84519038fed16c5bd52a5a2` / `fb252b74e87792bf1dbeb4dd9e2d64f9` | `gf180mcu_IOPadSingle2Diff` (top) |
| slot part | `final/gds/slot_16.gds` | `05e0f3abe5aaf78d2e55e12c875e044e` | `s2d_slot`, inside `slot_16` |

## Extracted netlists

| Netlist | Command (from the repository root) | Result |
| --- | --- | --- |
| `rcx_pad/gf180mcu_IOPadSingle2Diff_rcx.spice`, subckt `gf180mcu_IOPadSingle2Diff`, pins `DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y` (the delivered `.spice` order) | `bash macros/gf180mcu_IOPadSingle2Diff/scripts/layout/rcx_magic.sh handoff/gf180_cm_slot16/pads/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff macros/gf180mcu_IOPadSingle2Diff/verification/delivered/rcx_pad "DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y"` | 2256 R, 781 C, 12 ports, no floating node |
| `rcx_s2d_slot/s2d_slot_rcx.spice`, subckt `s2d_slot`, pins `vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn` | `bash macros/gf180mcu_IOPadSingle2Diff/scripts/layout/rcx_magic.sh handoff/gf180_cm_slot16/final/gds/slot_16.gds s2d_slot macros/gf180mcu_IOPadSingle2Diff/verification/delivered/rcx_s2d_slot "vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn"` | 717 R, 546 C, 11 ports, no floating node |
| `../cace/models/gf180mcu_IOPadSingle2Diff_rcx.spice`: the deck's 12-pin DUT, both parts joined as `s2d_sys` | `python3 macros/gf180mcu_IOPadSingle2Diff/scripts/sim_l2/split_rcx_model.py` | wiring between the parts (slot_16 top level) estimated [I]: 20 fF per output, 1 fF on x y vbp vcm |

`rcx_magic.sh` runs CACE 2.11's own rcx steps in Magic (flatten, `extract all`, `ext2sim labels on`, `extresist
tolerance 10`, `extresist`, `ext2spice lvs`, `cthresh 0.01`, `extresist on`), plus `extract unique notopports` as in LVS.
CACE cannot run them itself here: the deck's DUT is the split circuit, two layouts. `s2d_slot` has a parent in
`slot_16.gds`, and Magic cannot rename a cell that has one, so `cut_cell.py` first writes its subtree, unchanged, as
the only top cell. The md5 lines are in each netlist's header and in `*.rcx.md5`. Magic reports 22 extraction
warnings for the pad part, the same as in its LVS extraction, which matches.

## DVSS and VSS are joined in the R+C pad netlist; use the C-only variant where they must stay apart [V]

Found by l2-output-pad for its pad (`claude/l2-output-pad` `30ef956f`, `netlist/rcx/CHECKS.md`): Magic's resistance
extraction does not keep the pad part's two grounds apart. In `rcx_pad/` the ports DVSS and VSS are one
resistor-connected net: 65 resistors join `VSS.n<k>` nodes to `DVSS`, 0.014 .. 0.16 Ohm (e.g. `VSS.n3`-`DVSS` 0.0140
Ohm). The device terminals keep their LVS nets by name (DVSS 47, VSS 8, DVDD 143 in all three extractions). The LVS
extraction and the C-only extraction have no such path. `rcx_s2d_slot/` has one ground (`vss`) and no join.

| Netlist | Command | Result |
| --- | --- | --- |
| `pexc_pad/gf180mcu_IOPadSingle2Diff_pex.spice`, subckt `gf180mcu_IOPadSingle2Diff`, same pins: devices on their LVS nets, coupling C, no wire R | `bash macros/gf180mcu_IOPadSingle2Diff/scripts/layout/pex_magic.sh handoff/gf180_cm_slot16/pads/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff macros/gf180mcu_IOPadSingle2Diff/verification/delivered/pexc_pad "DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y"` | 301 C, no R; DVSS and VSS separate |
| `../cace/models/gf180mcu_IOPadSingle2Diff_rcxpadc.spice`: deck DUT with this pad part and the R+C `s2d_slot` | `python3 macros/gf180mcu_IOPadSingle2Diff/scripts/sim_l2/split_rcx_model.py --pad macros/gf180mcu_IOPadSingle2Diff/verification/delivered/pexc_pad/gf180mcu_IOPadSingle2Diff_pex.spice --out macros/gf180mcu_IOPadSingle2Diff/verification/cace/models/gf180mcu_IOPadSingle2Diff_rcxpadc.spice` | for the deck rows that drive DVSS alone |

Use `pexc_pad/` for ESD and anything else that drives DVSS and VSS apart. In the deck, every bench ties DVSS (a 0 V
source) and VSS (node 0) to ground, and none reads the DVSS current. Only `ac_params` puts an AC signal on DVSS alone
("PSRR DVSS" rows). Those rows of the rcx view are compared with `rcxpadc` (`../cace/SUMMARY.md`).

## These files are the migration schematic (LVS) [V]

| Layout | Schematic (LVS reference) | Command | Result |
| --- | --- | --- | --- |
| delivered pad part | `netlist/lvs/gf180mcu_IOPadSingle2Diff_pad75_lvs.spice` (the pad part of the split `s2d_sys`) | `bash macros/gf180_cm_io/scripts/lvs_magic.sh <pad gds.gz> gf180mcu_IOPadSingle2Diff <ref> gf180mcu_IOPadSingle2Diff <out>`; also with `NOTOPPORTS=0` (the harness's way) | `lvs_pad/`, `lvs_pad_plain/`: **match uniquely**, 48 devices, 22 nets |
| delivered `s2d_slot` (cut out of `slot_16.gds` by `cut_cell.py`) | `netlist/lvs/s2d_slot_lvs.spice` | same script | `lvs_s2d_slot/`: **match uniquely**, 51 devices, 26 nets |
| delivered `s2d_slot` vs `layout/klayout/s2d_slot.gds.gz` (`e28c3c62`) | - | flat XOR, all layers | 0 of 33 layers differ; the 11 labels are identical |

Smoke run of the joined model at typical (`run_deck.py` on the typical copy of the acceptance deck, `dc_3v3_params
ac_params`; not kept): gain 1.99995, INL 0.300 mV over u = +-0.35 V, closed-loop bandwidth 2.066 MHz, phase margin
89.0 / 74.9 deg. The deck runs are in `../cace/`.
