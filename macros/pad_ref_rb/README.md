# pad_ref_rb

Replica bias of the custom pads' reference voltages (vcm, vref), g2-slot. Source netlist
`netlist/source/pad_ref_rb.spice` (its header lists every copied device and where it comes from); sheets in
`schematic/xschem/` (pad_ref_rb, bias_tree_rb, vcm_rb, vref_s2d_rb). The sub-folders `bias_tree_rb/`, `vcm_rb/`,
`vref_s2d_rb/`, `bypass_rb/` hold l2-slot's layouts.

- **13 Dec 2026, owner "Update the replica":** re-synced to the input pad floor redesign (DEVICES v6,
  claude/g2-input-pad 3510adf9): F = 4 x CX = 30u/3u nf 2 m 4 (was 40u/2u), BNC 1u/6u (was 1u/15u). The pad's new BNK /
  bnx has no counterpart (no BN, no fold sinks in the replica).
- **13 Dec 2026, owner "split off the bypass capacitors":** `bypass_rb` is no longer part of this cell (sheet, symbol,
  subckt removed). The caps are `macros/bypass_cap` instances in slot_16 (XCBM on vcm_rb 576 um2, XCBR on vref_rb
  1296 um2). l2-slot's `bypass_rb/` layout folder is left for l2-slot to retire. CB stays in vcm_rb.
- **Verification:** `verification/v6/README.md` (vref now 0.28 .. 0.61 V: below the 0.47 .. 0.81 V band at -40 / 27 C;
  vcm, current and start-up pass).
