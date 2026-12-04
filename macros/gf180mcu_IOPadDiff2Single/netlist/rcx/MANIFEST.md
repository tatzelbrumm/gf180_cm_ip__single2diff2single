# Extracted netlists of the delivered output pad (task V, row 3)

Made by `python3 scripts/l2_output_pad/rcx_delivered.py <package>`; see its header.

| input | file in gf180_cm_slot16 @ 914eea3 | md5 |
| --- | --- | --- |
| slot | `final/gds/slot_16.gds` | `05e0f3abe5aaf78d2e55e12c875e044e` |
| d2s_slot (cut from it, no timestamps) | cell `d2s_slot` | `1e902447e0e8d9956b53829728b49002` |
| pad part | `pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.gds.gz` | `220df963cc2a4f4bbe109421f22c3f6a` (gunzipped `68652fc23698b1c4d97e57b8bf59307a`) |

Extraction: `sak-pex.sh -m 3 -t 10000 -r 1000 -y 1` (Magic full RC, flat).

Ports: `gf180mcu_IOPadDiff2Single pad en_hvd vfb vabp a vcn2 b vabn DVDD DVSS VDD VSS`; `d2s_slot vdd vss en_hvd vfb vabp a vcn2 b vabn vinp vinn vref en_3v3 en_3v3_b iref vdd3`; `d2s_sys DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b`.

| element | pad part | d2s_slot |
| --- | --- | --- |
| C (parasitic) | 391 | 847 |
| R (parasitic) | 992 | 1021 |
| cap_nmos_06v0_b | 2 | 0 |
| diode_nd2ps_06v0 | 4 | 0 |
| diode_pd2nw_06v0 | 4 | 0 |
| nfet_03v3 | 0 | 4 |
| nfet_06v0 | 15 | 101 |
| nfet_06v0_dss | 8 | 0 |
| pfet_03v3 | 0 | 4 |
| pfet_06v0 | 10 | 136 |
| pfet_06v0_dss | 12 | 0 |
| ppolyf_u | 4 | 0 |
| ppolyf_u_1k_6p0 | 2 | 20 |

## Checks of the delivered bytes (4 Dec)

- Geometry: the cut `d2s_slot` is XOR-identical to `layout/klayout/d2s_slot.gds.gz` (7d37b47f); the delivered pad view
  is XOR-identical in every shape to `layout/klayout/gf180mcu_IOPadDiff2Single.gds.gz`, only labels on 36/0, 36/10
  and 81/10 differ (the harness pad view relabels the pins: `PAD` -> `pad`).
- LVS of the delivered bytes (Magic extraction without parasitics, `lvs_split.py`) against g2-output-pad's sheets on
  `migration` (XPS 40u nf 5): pad part, `d2s_slot` and both joined as `d2s_sys`: "Circuits match uniquely"
  (`lvs/*_vs_sheet.lvs.out`).
- Operating point, tt, 27 C, DVDD = VDD = 3.3 V, vinp / vinn 1.75 / 1.55 V, vref 1.65 V, 1 kOhm to vref, iref 5 uA:
  pad 1.75021 V (rcx) vs 1.74998 V (schematic d2s_sys); DVDD current 372.4 uA vs 370.4 uA.
