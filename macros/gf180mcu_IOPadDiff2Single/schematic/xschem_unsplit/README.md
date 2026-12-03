# Unsplit output pad (before 2026-12-03)

`gf180mcu_IOPadDiff2Single.sch` / `.sym` here: the whole output pad as one cell (enable path, bias tree, amplifier
`d2s_mpdda_pd`, the pad cell with CMA / CMB). Netlist: `../../netlist/source/unsplit/gf180mcu_IOPadDiff2Single.spice`.
Its sub-sheets (`d2s_mpdda_pd`, `bias_tree_pd`, `en_delay`, `d2s_sp2k`, `d2s_unit_r2`, `std_inv_2`) stay in `../xschem`.

Since the split (option (c), coordinator GO 2026-12-03; `docs/migration/l2-output-pad/PARTITION_75UM.md`), the cell
`gf180mcu_IOPadDiff2Single` in `../xschem` is the pad part; `d2s_slot` is the slot part and `d2s_sys` joins them (the
same 11 pins as this sheet). `python3 -I scripts/check_split.py --sheet` shows that flattened `d2s_sys` equals this pad
plus the five devices the split adds. Check this sheet: `python3 scripts/check_sheets.py --unsplit`.
Drawn by `scripts/draw_sheets.py unsplit`. Reverting the split: these two files back to `../xschem`, the netlist back to
`netlist/source/`, and the pad part's five ADDED devices out.
