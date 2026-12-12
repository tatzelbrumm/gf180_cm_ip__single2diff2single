# ESD results, gf180mcu_IOPadSingle2Diff (task V row 8) - representative subset, owner 4 Dec

Collected by `scripts/esd/esd_collect.py` from the CACE runs of `gf180mcu_IOPadSingle2Diff_esd.yaml` (`-s schematic`; the view is the deck condition `view`). Per case: `cases/<case>/` holds conditions.yaml, the CACE data line and the per-device table.

Columns: tend = simulated time reached (complete = the transient reached its stop time, HBM 300 ns, CDM 3 ns); Vpad = peak |V(pad) - V(DVSS)|; Ipk = peak stress current; Vrail = peak |V(DVDD) - V(DVSS)|; Vox core / ESD / cap = peak oxide voltage of the circuit MOSFETs, the salicide-blocked (_dss) MOSFETs and the MOS capacitors (rating 6 V DC, DRM 14.1.4.2); Vds ESD = peak |Vds| of the _dss MOSFETs (ggNMOS Vt1 ~10.7 V, ggPMOS ~9.7 V, DRM 14.5.5/14.5.6); J ESD = peak terminal current per um of the _dss MOSFETs (It2 ~7 / ~5.3 mA/um); J dio = peak diode current per um (It2 ~30 / ~31 mA/um, DRM 14.5.7/14.5.8). No limits: docs/SPEC.md has none.

| case | stress | pol. | view | corner | tend (ns) | complete | Vpad (V) | Ipk (A) | Vrail (V) | Vox core (V) | Vox ESD (V) | Vox cap (V) | Vds ESD (V) | J ESD (mA/um) | J dio (mA/um) |
| --- | --- | ---: | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| hbm_dvss_schematic_2000 | hbm_dvss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.86 | 1.22 | 4.62 | 5.37 | 5.48 | 0.00 | 5.86 | 2.53 | 0.10 |
| hbm_dvss_schematic_-2000 | hbm_dvss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.22 | 0.86 | 1.56 | 0.00 | 1.56 | 4.00 | 0.10 |
| hbm_dvss_pexc_2000 | hbm_dvss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.85 | 1.22 | 4.61 | 5.32 | 5.47 | 0.00 | 5.85 | 2.53 | 0.10 |
| hbm_dvss_pexc_-2000 | hbm_dvss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.20 | 0.87 | 1.54 | 0.00 | 1.54 | 4.00 | 0.10 |
| hbm_dvss_wc_schematic_2000 | hbm_dvss_wc | 2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 7.27 | 1.22 | 6.00 | 6.60 | 6.55 | 0.00 | 7.27 | 2.52 | 0.17 |
| hbm_dvss_wc_schematic_-2000 | hbm_dvss_wc | -2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| hbm_dvdd_schematic_2000 | hbm_dvdd | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.49 | 1.22 | 0.14 | 1.01 | 1.49 | 0.00 | 1.49 | 2.53 | 0.10 |
| hbm_dvdd_schematic_-2000 | hbm_dvdd | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 4.68 | 5.01 | 5.58 | 0.00 | 5.84 | 3.99 | 0.10 |
| hbm_dvdd_pexc_2000 | hbm_dvdd | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.47 | 1.22 | 0.12 | 0.98 | 1.47 | 0.00 | 1.47 | 2.53 | 0.10 |
| hbm_dvdd_pexc_-2000 | hbm_dvdd | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 4.64 | 4.93 | 5.56 | 0.00 | 5.81 | 3.99 | 0.10 |
| hbm_dvdd_wc_schematic_2000 | hbm_dvdd_wc | 2000 | schematic | ss/res_ff/125 C | 11.510 | **no** | 1.52 | 1.17 | 0.12 | 0.89 | 1.52 | 0.00 | 1.52 | 2.42 | 0.17 |
| hbm_dvdd_wc_schematic_-2000 | hbm_dvdd_wc | -2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 1.40 | 1.22 | 6.01 | 5.86 | 6.64 | 0.00 | 7.20 | 3.98 | 0.17 |
| hbm_vss_schematic_2000 | hbm_vss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.96 | 1.22 | 4.72 | 5.47 | 5.80 | 0.00 | 5.96 | 2.53 | 0.10 |
| hbm_vss_schematic_-2000 | hbm_vss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.08 | 0.86 | 1.27 | 0.00 | 1.35 | 4.00 | 0.10 |
| hbm_vss_pexc_2000 | hbm_vss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.89 | 1.22 | 4.67 | 5.38 | 5.78 | 0.00 | 5.89 | 2.53 | 0.10 |
| hbm_vss_pexc_-2000 | hbm_vss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.07 | 0.91 | 1.28 | 0.00 | 1.35 | 4.00 | 0.10 |
| hbm_vss_wc_schematic_2000 | hbm_vss_wc | 2000 | schematic | ss/res_ff/125 C | 0.103 | **no** | 0.24 | 0.03 | 0.03 | 0.19 | 0.19 | 0.00 | 0.24 | 0.04 | 0.01 |
| hbm_vss_wc_schematic_-2000 | hbm_vss_wc | -2000 | schematic | ss/res_ff/125 C | 9.609 | **no** | 1.39 | 1.12 | 0.09 | 0.76 | 1.30 | 0.00 | 1.39 | 3.65 | 0.17 |
| cdm_schematic_500 | cdm | 500 | schematic | typical/res_typical/27 C | 3.000 | yes | 1.40 | 6.06 | 10.37 | 5.30 | 10.21 | 0.00 | 11.77 | 19.71 | 0.12 |
| cdm_schematic_-500 | cdm | -500 | schematic | typical/res_typical/27 C | 0.288 | **no** | 13.91 | 6.01 | 12.52 | 11.76 | 12.27 | 0.00 | 13.91 | 12.17 | 0.45 |
| cdm_pexc_500 | cdm | 500 | pexc | typical/res_typical/27 C | 3.000 | yes | 1.40 | 6.07 | 10.19 | 4.44 | 9.11 | 0.00 | 11.58 | 19.67 | 0.14 |
| cdm_pexc_-500 | cdm | -500 | pexc | typical/res_typical/27 C | 0.279 | **no** | 13.60 | 6.02 | 12.20 | 11.70 | 10.53 | 0.00 | 13.60 | 11.71 | 0.37 |
| cdm_wc_schematic_500 | cdm_wc | 500 | schematic | ss/res_ff/125 C | 3.000 | yes | 1.47 | 6.06 | 11.28 | 5.89 | 11.09 | 0.00 | 12.74 | 19.70 | 0.37 |
| cdm_wc_schematic_-500 | cdm_wc | -500 | schematic | ss/res_ff/125 C | 3.000 | yes | 14.96 | 6.01 | 13.50 | 11.78 | 13.17 | 0.00 | 14.96 | 12.14 | 0.83 |

Worst device per class (device path in the DUT netlist of that view):

| case | Vox core: device | Vox ESD: device | J ESD: device | J dio: device |
| --- | --- | --- | --- | --- |
| hbm_dvss_schematic_2000 | 5.37 xdut.xa1.xma | 5.48 xdut.xp.xpad.xmn0 | 2.53 xdut.xp.xpad.xmp0 | 0.10 xdut.xp.xpad.dp1 |
| hbm_dvss_schematic_-2000 | 0.86 xdut.xa1.xma | 1.56 xdut.xp.xpad.xmp0 | 4.00 xdut.xp.xpad.xmn0 | 0.10 xdut.xp.xpad.dn1 |
| hbm_dvss_pexc_2000 | 5.32 xdut.xpex.x14 | 5.47 xdut.xpex.x4 | 2.53 xdut.xpex.x8 | 0.10 xdut.xpex.d0 |
| hbm_dvss_pexc_-2000 | 0.87 xdut.xpex.x42 | 1.54 xdut.xpex.x8 | 4.00 xdut.xpex.x4 | 0.10 xdut.xpex.d1 |
| hbm_dvss_wc_schematic_2000 | 6.60 xdut.xa1.xma | 6.55 xdut.xp.xpad.xmn0 | 2.52 xdut.xp.xpad.xmp0 | 0.17 xdut.xp.xpad.dp1 |
| hbm_dvss_wc_schematic_-2000 | - | - | - | - |
| hbm_dvdd_schematic_2000 | 1.01 xdut.xa1.xma | 1.49 xdut.xp.xpad.xmn0 | 2.53 xdut.xp.xpad.xmp0 | 0.10 xdut.xp.xpad.dp1 |
| hbm_dvdd_schematic_-2000 | 5.01 xdut.xa1.xma | 5.58 xdut.xp.xpad.xmp0 | 3.99 xdut.xp.xpad.xmn0 | 0.10 xdut.xp.xpad.dn1 |
| hbm_dvdd_pexc_2000 | 0.98 xdut.xpex.x14 | 1.47 xdut.xpex.x4 | 2.53 xdut.xpex.x8 | 0.10 xdut.xpex.d0 |
| hbm_dvdd_pexc_-2000 | 4.93 xdut.xpex.x42 | 5.56 xdut.xpex.x8 | 3.99 xdut.xpex.x4 | 0.10 xdut.xpex.d1 |
| hbm_dvdd_wc_schematic_2000 | 0.89 xdut.xa1.xma | 1.52 xdut.xp.xpad.xmn0 | 2.42 xdut.xp.xpad.xmp0 | 0.17 xdut.xp.xpad.dp1 |
| hbm_dvdd_wc_schematic_-2000 | 5.86 xdut.xa1.xma | 6.64 xdut.xp.xpad.xmp0 | 3.98 xdut.xp.xpad.xmn0 | 0.17 xdut.xp.xpad.dn1 |
| hbm_vss_schematic_2000 | 5.47 xdut.xa1.xma | 5.80 xdut.xp.xpad.xmn0 | 2.53 xdut.xp.xpad.xmp0 | 0.10 xdut.xp.xpad.dp1 |
| hbm_vss_schematic_-2000 | 0.86 xdut.xa1.xma | 1.27 xdut.xp.xpad.xmp0 | 4.00 xdut.xp.xpad.xmn0 | 0.10 xdut.xp.xpad.dn1 |
| hbm_vss_pexc_2000 | 5.38 xdut.xpex.x14 | 5.78 xdut.xpex.x4 | 2.53 xdut.xpex.x8 | 0.10 xdut.xpex.d0 |
| hbm_vss_pexc_-2000 | 0.91 xdut.xpex.x42 | 1.28 xdut.xpex.x8 | 4.00 xdut.xpex.x4 | 0.10 xdut.xpex.d1 |
| hbm_vss_wc_schematic_2000 | 0.19 xdut.xa1.xma | 0.19 xdut.xp.xpad.xmn0 | 0.04 xdut.xp.xpad.xmn0 | 0.01 xdut.xp.xpad.dp1 |
| hbm_vss_wc_schematic_-2000 | 0.76 xdut.xa1.xma | 1.30 xdut.xp.xpad.xmp0 | 3.65 xdut.xp.xpad.xmn0 | 0.17 xdut.xp.xpad.dn1 |
| cdm_schematic_500 | 5.30 xdut.xa1.xta | 10.21 xdut.xp.xpad.xmp0 | 19.71 xdut.xp.xpad.xmn0 | 0.12 xdut.xp.xpad.dn1 |
| cdm_schematic_-500 | 11.76 xdut.xa1.xma | 12.27 xdut.xp.xpad.xmn0 | 12.17 xdut.xp.xpad.xmp0 | 0.45 xdut.xp.xpad.dn1 |
| cdm_pexc_500 | 4.44 xdut.xpex.x2 | 9.11 xdut.xpex.x8 | 19.67 xdut.xpex.x4 | 0.14 xdut.xpex.d1 |
| cdm_pexc_-500 | 11.70 xdut.xpex.x14 | 10.53 xdut.xpex.x4 | 11.71 xdut.xpex.x8 | 0.37 xdut.xpex.d1 |
| cdm_wc_schematic_500 | 5.89 xdut.xa1.xta | 11.09 xdut.xp.xpad.xmp0 | 19.70 xdut.xp.xpad.xmn0 | 0.37 xdut.xp.xpad.dp1 |
| cdm_wc_schematic_-500 | 11.78 xdut.xa1.xma | 13.17 xdut.xp.xpad.xmn0 | 12.14 xdut.xp.xpad.xmp0 | 0.83 xdut.xp.xpad.dn1 |

Cases: 24, complete: 18, stopped early: 6.
