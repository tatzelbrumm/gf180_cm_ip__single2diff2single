# bypass_cap

A bypass capacitor of slot 16 (g2-slot, 13 Dec 2026), split off `pad_ref_rb`'s former `bypass_rb` on the owner's
decision of 13 Dec: "pad_ref_rb should have the huge bypass capacitors split off as separate macros. The slot router
should have the freedom to place them where they fit, and vary aspect ratio."

- **Cell:** `.subckt bypass_cap c vss area=576`: one `cap_nmos_06v0_b`, gate on `c`, body (n-tap, source/drain) on
  `vss`. Files: `schematic/xschem/bypass_cap.sch` / `.sym`, `netlist/source/bypass_cap.spice`.
- **Given by its gate area** (`area`, um2; about 1.8 .. 2.1 fF/um2 between 0 and 1.5 V). The sheet draws one square
  device (`c_width = c_length = sqrt(area)` um). The layout chooses shape, aspect ratio and the split into parallel
  units, and back-annotates W / L / m.
- **Instances** (`macros/slot_16`, sheet and source netlist), both to `vss_5v0`:

| Instance | Net | area (um2) | was |
| --- | --- | ---: | --- |
| XCBM | vcm_rb | 576 | CBM 24 x 24 um in bypass_rb |
| XCBR | vref_rb | 1296 | CBR 36 x 36 um in bypass_rb |

- The vcm buffer's compensation capacitor CB (12 x 12 um) stays in `vcm_rb`: it belongs to the OTA's loop, not to the
  bypassing.
- Check: `python3 scripts/g2slot/check_sheets.py` (sheet vs source netlist, also slot_16).
