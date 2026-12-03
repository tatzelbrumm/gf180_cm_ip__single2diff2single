# Unsplit input pad (before 2026-12-03)

`gf180mcu_IOPadSingle2Diff.sch` / `.sym` here: the whole amplifier as one pad cell (pad, enable, bias tree,
`s2d_mpdda_pd`), as hand-edited by the owner (e218eb73). Netlist: `../../netlist/source/unsplit/gf180mcu_IOPadSingle2Diff.spice`.
Its sub-sheets (`s2d_mpdda_pd`, `s2d_mpdda`, `s2d_en`, `s2d_bias_tree`, `s2d_pad_in`, `unit_r2`) stay in `../xschem`.
Since the split (owner, option B: input pair in the 75 um pad; l2-input-pad SPLIT_PROPOSAL.md) the cell
`gf180mcu_IOPadSingle2Diff` in `../xschem` is the pad part; `s2d_slot` is the slot part and `s2d_sys` joins them
(same 12 pins as this sheet). `scripts/check_split.py --sheet` shows that flattened `s2d_sys` equals this amplifier.
Reverting the split: these two files back to `../xschem` and the netlist back to `netlist/source/`.
