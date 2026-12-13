# pad_ref_rb

Replica bias of the custom pads' reference voltages (vcm, vref), g2-slot. Source netlist
`netlist/source/pad_ref_rb.spice` (its header lists every copied device and where it comes from); sheets in
`schematic/xschem/` (pad_ref_rb, bias_tree_rb, vcm_rb, vref_s2d_rb). The sub-folders `bias_tree_rb/`, `vcm_rb/`,
`vref_s2d_rb/`, `bypass_rb/` hold l2-slot's layouts.

- **13 Dec 2026, owner "Update the replica":** re-synced to the input pad floor redesign (DEVICES v6,
  claude/g2-input-pad 3510adf9, on migration as 54a0d32e): F = 4 x CX = 30u/3u nf 2 m 4 (was 40u/2u). The pad's new
  BNK / bnx has no counterpart (no BN, no fold sinks in the replica).
- **BNC deliberately differs from the pad's (owner 13 Dec, option (b)):** the replica keeps BNC 1u/15u, the pad has
  1u/6u. Copied, vref fell to 0.28 .. 0.61 V (below the 0.47 .. 0.81 V band); with 1u/15u it is 0.44 .. 0.99 V.
- **13 Dec 2026, owner "split off the bypass capacitors":** `bypass_rb` is no longer part of this cell (sheet, symbol,
  subckt removed). The caps are `macros/bypass_cap` instances in slot_16 (XCBM on vcm_rb 576 um2, XCBR on vref_rb
  1296 um2). l2-slot's `bypass_rb/` layout folder is left for l2-slot to retire. CB stays in vcm_rb.
- **13 Dec, owner:** resistor dummies DRV0..3 removed (l1-passives' thin-dummy cell: floating poly, no devices).
- **Testbench:** `testbenches/xschem/pad_ref_rb_tb.sch` = the rb_v6 bench drawn (`run_pad_ref_rb_tb.py`, results
  `testbenches/xschem/results/pad_ref_rb_tb_typ.md`, render `testbenches/xschem/render/`).
- **CACE deck:** `verification/cace/pad_ref_rb.yaml` (schematic): OA 180 / 180, bandgap 149 / 180 pass against the vref
  band 0.47 .. 0.81 V (0.85 V at 125 C); vcm, current, start-up pass. `verification/cace/results/README.md`,
  `verification/v6/README.md`.
