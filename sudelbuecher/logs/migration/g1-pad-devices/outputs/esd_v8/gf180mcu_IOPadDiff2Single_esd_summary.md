# ESD results, gf180mcu_IOPadDiff2Single (task V row 8) - representative subset, owner 4 Dec

Collected by `scripts/esd/esd_collect.py` from the CACE runs of `gf180mcu_IOPadDiff2Single_esd.yaml` (`-s schematic`; the view is the deck condition `view`). Per case: `cases/<case>/` holds conditions.yaml, the CACE data line and the per-device table.

Columns: tend = simulated time reached (complete = the transient reached its stop time, HBM 300 ns, CDM 3 ns); Vpad = peak |V(pad) - V(DVSS)|; Ipk = peak stress current; Vrail = peak |V(DVDD) - V(DVSS)|; Vox core / ESD / cap = peak oxide voltage of the circuit MOSFETs, the salicide-blocked (_dss) MOSFETs and the MOS capacitors (rating 6 V DC, DRM 14.1.4.2); Vds ESD = peak |Vds| of the _dss MOSFETs (ggNMOS Vt1 ~10.7 V, ggPMOS ~9.7 V, DRM 14.5.5/14.5.6); J ESD = peak terminal current per um of the _dss MOSFETs (It2 ~7 / ~5.3 mA/um); J dio = peak diode current per um (It2 ~30 / ~31 mA/um, DRM 14.5.7/14.5.8). No limits: docs/SPEC.md has none.

| case | stress | pol. | view | corner | tend (ns) | complete | Vpad (V) | Ipk (A) | Vrail (V) | Vox core (V) | Vox ESD (V) | Vox cap (V) | Vds ESD (V) | J ESD (mA/um) | J dio (mA/um) |
| --- | --- | ---: | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| hbm_dvss_schematic_2000 | hbm_dvss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.75 | 1.22 | 4.59 | 4.71 | 5.41 | 4.95 | 5.75 | 2.02 | 0.44 |
| hbm_dvss_schematic_-2000 | hbm_dvss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.19 | 0.61 | 0.84 | 0.47 | 1.55 | 5.47 | 0.11 |
| hbm_dvss_pexc_2000 | hbm_dvss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.75 | 1.22 | 4.58 | 4.49 | 5.39 | 4.93 | 5.75 | 2.02 | 0.30 |
| hbm_dvss_pexc_-2000 | hbm_dvss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.17 | 0.58 | 0.85 | 0.50 | 1.53 | 5.47 | 0.11 |
| hbm_dvss_wc_schematic_2000 | hbm_dvss_wc | 2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 7.09 | 1.22 | 5.92 | 5.97 | 6.36 | 5.76 | 7.09 | 2.02 | 0.89 |
| hbm_dvss_wc_schematic_-2000 | hbm_dvss_wc | -2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| hbm_dvdd_schematic_2000 | hbm_dvdd | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.46 | 1.22 | 0.12 | 0.68 | 1.02 | 0.55 | 1.46 | 2.03 | 0.11 |
| hbm_dvdd_schematic_-2000 | hbm_dvdd | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 4.58 | 4.55 | 5.24 | 4.77 | 5.80 | 5.45 | 0.47 |
| hbm_dvdd_pexc_2000 | hbm_dvdd | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.45 | 1.22 | 0.11 | 0.65 | 1.04 | 0.57 | 1.45 | 2.03 | 0.11 |
| hbm_dvdd_pexc_-2000 | hbm_dvdd | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 4.56 | 4.44 | 5.14 | 4.67 | 5.78 | 5.44 | 0.32 |
| hbm_dvdd_wc_schematic_2000 | hbm_dvdd_wc | 2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| hbm_dvdd_wc_schematic_-2000 | hbm_dvdd_wc | -2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 1.41 | 1.22 | 5.88 | 5.84 | 6.04 | 5.41 | 7.17 | 5.42 | 0.84 |
| hbm_vss_schematic_2000 | hbm_vss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.85 | 1.22 | 4.69 | 4.80 | 5.73 | 5.26 | 5.85 | 2.02 | 0.41 |
| hbm_vss_schematic_-2000 | hbm_vss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.10 | 0.63 | 0.83 | 0.47 | 1.36 | 5.47 | 0.11 |
| hbm_vss_pexc_2000 | hbm_vss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.84 | 1.22 | 4.68 | 4.56 | 5.71 | 5.24 | 5.84 | 2.02 | 0.22 |
| hbm_vss_pexc_-2000 | hbm_vss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.10 | 0.61 | 0.84 | 0.51 | 1.36 | 5.47 | 0.11 |
| hbm_vss_wc_schematic_2000 | hbm_vss_wc | 2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 7.18 | 1.22 | 6.01 | 6.05 | 6.68 | 6.07 | 7.18 | 2.01 | 0.87 |
| hbm_vss_wc_schematic_-2000 | hbm_vss_wc | -2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| cdm_schematic_500 | cdm | 500 | schematic | typical/res_typical/27 C | 0.470 | **no** | 1.41 | 6.06 | 10.21 | 10.14 | 8.81 | 1.46 | 11.62 | 26.85 | 0.12 |
| cdm_schematic_-500 | cdm | -500 | schematic | typical/res_typical/27 C | - | **no** | - | - | - | - | - | - | - | - | - |
| cdm_pexc_500 | cdm | 500 | pexc | typical/res_typical/27 C | 2.098 | **no** | 1.41 | 6.07 | 10.08 | 13.81 | 8.37 | 1.79 | 11.49 | 26.81 | 1.04 |
| cdm_pexc_-500 | cdm | -500 | pexc | typical/res_typical/27 C | 1.142 | **no** | 13.87 | 6.02 | 12.48 | 12.26 | 12.32 | 1.86 | 13.87 | 9.70 | 0.86 |
| cdm_wc_schematic_500 | cdm_wc | 500 | schematic | ss/res_ff/125 C | 0.012 | **no** | 1.08 | 0.98 | 0.02 | 0.14 | 0.67 | 0.00 | 1.09 | 2.40 | 0.07 |
| cdm_wc_schematic_-500 | cdm_wc | -500 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |

Worst device per class (device path in the DUT netlist of that view):

| case | Vox core: device | Vox ESD: device | J ESD: device | J dio: device |
| --- | --- | --- | --- | --- |
| hbm_dvss_schematic_2000 | 4.71 xdut.xnca | 5.41 xdut.xpad.xmn0 | 2.02 xdut.xpad.xmp0 | 0.44 xdut.xspb.d0 |
| hbm_dvss_schematic_-2000 | 0.61 xdut.xsa | 0.84 xdut.xpad.xmp0 | 5.47 xdut.xpad.xmn0 | 0.11 xdut.xspb.d1 |
| hbm_dvss_pexc_2000 | 4.49 xdut.xpexc.x5 | 5.39 xdut.xpexc.x11 | 2.02 xdut.xpexc.x2 | 0.30 xdut.xpexc.d0 |
| hbm_dvss_pexc_-2000 | 0.58 xdut.xpexc.x34 | 0.85 xdut.xpexc.x2 | 5.47 xdut.xpexc.x11 | 0.11 xdut.xpexc.d3 |
| hbm_dvss_wc_schematic_2000 | 5.97 xdut.xnca | 6.36 xdut.xpad.xmn0 | 2.02 xdut.xpad.xmp0 | 0.89 xdut.xspb.d0 |
| hbm_dvss_wc_schematic_-2000 | - | - | - | - |
| hbm_dvdd_schematic_2000 | 0.68 xdut.xsa | 1.02 xdut.xpad.xmn0 | 2.03 xdut.xpad.xmp0 | 0.11 xdut.xspb.d0 |
| hbm_dvdd_schematic_-2000 | 4.55 xdut.xsabp | 5.24 xdut.xpad.xmp0 | 5.45 xdut.xpad.xmn0 | 0.47 xdut.xspa.d1 |
| hbm_dvdd_pexc_2000 | 0.65 xdut.xpexc.x34 | 1.04 xdut.xpexc.x11 | 2.03 xdut.xpexc.x2 | 0.11 xdut.xpexc.d0 |
| hbm_dvdd_pexc_-2000 | 4.44 xdut.xpexc.x34 | 5.14 xdut.xpexc.x2 | 5.44 xdut.xpexc.x11 | 0.32 xdut.xpexc.d7 |
| hbm_dvdd_wc_schematic_2000 | - | - | - | - |
| hbm_dvdd_wc_schematic_-2000 | 5.84 xdut.xsabp | 6.04 xdut.xpad.xmp0 | 5.42 xdut.xpad.xmn0 | 0.84 xdut.xspa.d1 |
| hbm_vss_schematic_2000 | 4.80 xdut.xnca | 5.73 xdut.xpad.xmn0 | 2.02 xdut.xpad.xmp0 | 0.41 xdut.xspb.d0 |
| hbm_vss_schematic_-2000 | 0.63 xdut.xsa | 0.83 xdut.xpad.xmp0 | 5.47 xdut.xpad.xmn0 | 0.11 xdut.xspb.d1 |
| hbm_vss_pexc_2000 | 4.56 xdut.xpexc.x5 | 5.71 xdut.xpexc.x11 | 2.02 xdut.xpexc.x2 | 0.22 xdut.xpexc.d0 |
| hbm_vss_pexc_-2000 | 0.61 xdut.xpexc.x34 | 0.84 xdut.xpexc.x2 | 5.47 xdut.xpexc.x11 | 0.11 xdut.xpexc.d3 |
| hbm_vss_wc_schematic_2000 | 6.05 xdut.xnca | 6.68 xdut.xpad.xmn0 | 2.01 xdut.xpad.xmp0 | 0.87 xdut.xspb.d0 |
| hbm_vss_wc_schematic_-2000 | - | - | - | - |
| cdm_schematic_500 | 10.14 xdut.xsabp | 8.81 xdut.xpad.xmp0 | 26.85 xdut.xpad.xmn0 | 0.12 xdut.xpad.dn1 |
| cdm_schematic_-500 | - | - | - | - |
| cdm_pexc_500 | 13.81 xdut.xpexc.x4 | 8.37 xdut.xpexc.x2 | 26.81 xdut.xpexc.x11 | 1.04 xdut.xpexc.d7 |
| cdm_pexc_-500 | 12.26 xdut.xpexc.x34 | 12.32 xdut.xpexc.x11 | 9.70 xdut.xpexc.x2 | 0.86 xdut.xpexc.d0 |
| cdm_wc_schematic_500 | 0.14 xdut.xsa | 0.67 xdut.xpad.xmp0 | 2.40 xdut.xpad.xmn0 | 0.07 xdut.xspa.d1 |
| cdm_wc_schematic_-500 | - | - | - | - |

Cases: 24, complete: 15, stopped early: 9.
