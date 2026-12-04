# Extracted netlists of the delivered output pad (task V, row 3)

Made by `python3 scripts/l2_output_pad/rcx_delivered.py <package>`; see its header.

| input | file in gf180_cm_slot16 @ 914eea3 | md5 |
| --- | --- | --- |
| slot | `final/gds/slot_16.gds` | `05e0f3abe5aaf78d2e55e12c875e044e` |
| d2s_slot (cut from it, no timestamps) | cell `d2s_slot` | `1e902447e0e8d9956b53829728b49002` |
| pad part | `pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.gds.gz` | `220df963cc2a4f4bbe109421f22c3f6a` (gunzipped `68652fc23698b1c4d97e57b8bf59307a`) |

Extraction: `sak-pex.sh -m 3 -t 10000 -r 1000 -y 1` (Magic full RC, flat): `*.pex.spice`, `d2s_sys_rcx.spice`. Also `sak-pex.sh -m 2` (C-coupled, no wire resistance, flat): `*.pexc.spice`, `d2s_sys_pexc.spice`.

**DVSS and VSS of the pad part are one net in the full-RC netlist.** Magic's `extract do resistance` ignores the ISOSUB marker (23/5) that keeps the substrate under the pad part's DVSS devices apart from the VSS substrate (bisected: `extract do unique` alone keeps the ON sources on DVSS, `extract do resistance` with or without extresist puts them on VSS). Silicon has one p-substrate under both; the marker is an LVS device. Effect on the acceptance deck: none. Every bench holds DVSS at 0 V (VDVSS) and VSS on node 0, and no measure reads the DVSS current. Use the C-coupled `*.pexc.spice` (DVSS and VSS apart, all devices as in LVS, coupling C but no wire R) where the two grounds must be distinct (e.g. ESD between DVSS and VSS).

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
