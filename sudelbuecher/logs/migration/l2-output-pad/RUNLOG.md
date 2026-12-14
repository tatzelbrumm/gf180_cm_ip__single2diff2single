# RUNLOG l2-output-pad (gf180mcuD migration)

Design branch `claude/l2-output-pad` of `tatzelbrumm/gf180_cm_ip__single2diff2single`.

## 2026-12-01

- 17:48 started; container had SRC_APT_FAILED / MAGIC_FAILED / NETGEN_FAILED: ran `scripts/env/repair_setup.sh` (KLayout 0.30.12,
  Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, `magic+PDK tech: ok`).
- 18:15 area budget (`scripts/l2_output_pad/area_budget.py`): 13910 um2 of primitives against 7960 um2 free in the 75 um gutted pad
  (1.75 x): does not fit. Assumption A1 (split at the fold nodes x / y, pad part about 4900 um2, slot-side `d2s_frontend`
  about 9000 um2, 10 core-side nets). Coordinator informed; A1 accepted as working assumption at 17:55.
- 18:40 split netlists `netlist/split/` simulated against the source netlist at typical, 3.0 / 3.3 / 5.0 / 5.5 V: identical gain
  0.5000, INL, I_Q, PM 76.2-77.1 deg, BW 2.00 MHz (`sim_split_vs_source_tt.txt` here, `scripts/l2_output_pad/sim_split.py --ref`).
- 19:00-20:00 extra cells from the l1 generators (`scripts/l2_output_pad/cells.py`), a two-layer grid router (`router.py`) and a
  placement/routing builder (`build_pad.py`) on the cdm_right pad. First runs: 18 of 21 nets routed; failures were congestion
  around the switch cells and the ports; not finished before the pause.
- (pause: session worker restarted; account usage limit)
- 22:32 coordinator's new plan: wide pads 155 x 350 um (`gf180_cm_io__asig_out_w4_4`), whole amplifier in the pad, split dropped,
  pins as in the task file. 22:50 new floorplan (FLOORPLAN.md): about 15100 um2 of cells in EL / D / EH, fits. Glue
  `level_shift_5v` uses Metal3 (rails): replaced by glue `std_inv_2` + own 4-transistor latch (to back-annotate).

## 2026-12-01 / 02 (night)

- 23:00-00:30 wide pad build `scripts/l2_output_pad/build_wide.py`: EL = units (`d2s_units4`: pmos_unit_array4 regenerated with a 54 um
  channel) + `deg_r4_ab` + fold sinks; D = class-AB, switches, Miller caps, 2 kOhm stages, fold cascodes (`d2s_ncasc2`, in D1); EH =
  mirror, bias tree, nmisc. Found: the pad's VSS tap ring (Metal1) and rail straps (Metal2) leave only two Metal1/Metal2 crossings,
  left y 325-348 (Metal2 over the ring) and right y 210-229.5 (Metal1 under the DVDD strap, Via1 at x 73.6-73.95, Metal2 over the
  ring); floorplan rearranged around them. Router: finer grid (0.29 um, separate wire / via clearances), multi-pass, rip-up and
  reroute: all 39 nets routed.
- DRC (PDK deck, deep): only coverage rules plus Metal2 spacing items (same-net slivers where a wire meets a pin line off-centre);
  connector boxes at terminal touches added (clearance-checked), then a same-net gap closing.
- Magic/netgen LVS against the structural reference (`lvs_ref.py`): first mismatch = the unit array's devices extracted as
  pfet_03v3 (subcell `*_half` without Dualgate: the coordinator's new rule); fixed by flattening every placed cell.
- Coordinator's conditions on the level shifter: same circuit as glue `level_shift_5v` (re-laid in 6 V devices, NMOS L 0.7 / PMOS
  L 0.55 instead of the 5 V cell's 0.6 / 0.5), two glue `std_inv_2` on VDD, LVS against that netlist, fail-safe rerun on the
  extracted pad (`sim_failsafe.py`). Placed at the top of EH; `en_3v3` reaches it along the core edge below a shortened `en_3v3_b`
  stub. Netlist in BACKANNOTATION.md.

## 2026-12-02 (morning)

- 03:16 coordinator: resume after the usage reset; finish routing, DRC, Magic/netgen LVS, push; then BACKANNOTATION.md;
  do not finalize the pad cell form yet. Merged `migration`.
- Metal3 crossings for eight bias / enable nets in the 1 um gaps between the rail bands (COMMON_RULES). check8: 3 nets
  still open (l1, y, b). Cause: `d2s_ncasc2`'s Metal2 buses (two stacks of four, full width) are reachable only at their
  ends, and the right end is a pocket closed by the pad's DVSS Metal2 strip (x 45.6-47.6, y 286-333) and the CDM block;
  two crossing taps sat in it. Fix: hand pre-wire of the escapes (x, y left into EL; b, l1 right on Metal1 under the
  DVSS strip; vbnc to a crossing at y 325.5), iref tap moved. check9: all nets routed.
- check9 LVS mismatch. New `conn_check.py` (KLayout connectivity vs the router's terminals): DVDD open: the unit array
  has no ring, its DVDD straps (Metal2) were never tapped -> Via2 from ring-less supply straps to the rails. Magic LVS
  then showed node `a` missing one load-cascode drain: the a-bus pre-wire dropped every Metal2 `a` terminal below
  y 209.7, which on the wide pad included the load cascodes in EH -> filter limited to the pad part. Magic joins DVSS and
  VSS through the substrate (pad README) -> Magic LVS against a reference with DVSS named VSS; metal separation by
  conn_check.
- check10: LVS netlists match, pin matching failed: the new net labels (Metal2 label purpose) became ports in Magic ->
  labels on the drawing layers. check11: DRC coverage rules only, conn clean, **LVS match**. Antenna deck 0 violations.
  `lvs_equiv.py`: ni (internal to bias_tree_pd in the schematic) exposed as a port in the LVS copy, top parameters
  substituted -> match uniquely; property difference TDN / SABN W 2 vs 1 um (nmisc_d2s_pad).
- PEX + decks on the extracted netlist (typical): gain 0.5000, INL = source, BW 1.88 vs 2.00 MHz, I(DVDD) +29..32 uA.
  Traced with the structural netlist: all of it is output-stage I_Q (+15 %), caused by BN (vbn diode in
  nmirror_tree_pad) drawn as 4 x 1.5 um against the fold sinks' 4.5 um fingers; BN as one 6 um finger restores the
  schematic's I_Q within 0.5 uA. BACKANNOTATION item 10. First criteria: headroom at 3.0 V = source (pad 0.038 ... 1.969
  V linear); max 5.50 V on any device at 5.5 V; disabled pad pulled 0.57 / 0.65 V past a rail puts 6.07 / 6.15 V on the
  pad's own output devices. ESD contact check pass (17100 contacts, XOR 0).
- Outputs cited in SUMMARY.md copied here: check_all.log, sim_extracted_tt.txt, sim_stress_tt.txt, sim_failsafe_tt.txt,
  esd_contacts.txt, iq_trace_tt.txt, pex_netcap.txt.

## 2026-12-02 (06:34 - 10:30): new schematic, new tree, finalized pad cell

- 06:34 usage limit stopped the session (fail-safe case C transient still running; never finished). 08:02 resumed with the
  coordinator's decisions: take l1-nmos-arrays' tree (BN one 6 um finger, 2fb5dac), finalize the pad cell as
  l2-input-pad did, merge `migration` (g2-output-pad's `en_delay`, XTDI, switch gates on en_hvd / en_bd).
- Pad: `make_pad_wr.py` (l2-input-pad's `make_pad_lohi.build()` on the output pad; rail copies `*_wro4_4`). Layout
  folders moved: module GDS and primitives to `layout/klayout/` (+ `prims/`), `layout/gds/` empty.
- New cells with the l1 generators: `d2s_psw2` (SA / SABP on en_hvd), `d2s_nmisc2` (SABN on en_bd, XTDI, TDN / SABN at
  1 um), `en_delay` as `d2s_edp`, `d2s_edn3`, `d2s_edc`.
- Routing did not converge at first (check12-15): (a) en_delay at first in the free corner right of the CDM block: its
  cells' bus ends faced the DVDD strap; (b) then under the loads in EH: en_hvd / en_bd had to cross into D through the
  already full door between the driver and the Miller cap; (c) back in D, the switch / PMOS cells turned 90 deg so that
  the bus ends face up and down, the cap XDC in a cell of its own; (d) the six nets on d2s_nmisc2's bus ends failed in
  every pass although each routes alone: their pin access was taken by the bias lines routed earlier -> those six first
  in ROUTE_ORDER: converged in pass 0. Rip-up now keeps its best state. Also: vbp's EH crossing tap fell inside the wider
  tree (moved), EH stack re-spaced.
- DRC after the move of the tap ring: DV.3 (unit array's Dualgate 0.235 um from the ring's COMP) -> units 0.1 um right;
  NW.2b_MV (level-shifter PMOS n-well 1.4 um from the inverters' VDD n-well) -> 1.8 um. Then only coverage rules.
- Finalized: primitives flattened into the top (only child: the pad), one 0/0 box; XOR against the hierarchical form
  empty. LVS then failed pin matching: the std cells' well labels VNW / VPW became top ports -> only the build's own
  texts are kept. Fork edge check (wide-custom-pads-cm ba94c12) EDGE_SUMMARY ok, 2 warnings; rails joined; bare pad LVS
  match.
- Results (typical, extracted): gain 0.5000, INL = source, BW 1.78 MHz, I(DVDD) 294 uA at 3.0 V (source 293); I_Q of
  the layout's devices 205.9 uA at 3.3 V (schematic 205.4); fail-safe A, B inactive, C active (C as an operating point);
  first criteria as before; ESD contacts pass against the widened pad; structural reference vs schematic: match, no
  property errors.

## 2026-12-02 10:44: accepted and merged; lvs_equiv against migration's source

- Coordinator: accepted by rerun, merged into `migration`; g2-output-pad took BACKANNOTATION items 1 (real level shifter)
  and 2 (2 kOhm bodies on DVSS). Merged `migration`, reran `lvs_equiv.py`: overlay applied 0 times, "Circuits match
  uniquely", 95 devices, 55 nets, no property errors (`equiv.lvs.out`). Design branch 5350401. Standing by.

## 2026-12-02 10:48: PDK cell with stripped labels (h-harness run 7)

- Coordinator: the GDS carried its own copy of `comp018green_esd_cdm` without 4 labels (DVDD, DVSS, IP_IN, PAD). Cause:
  `build_pad.stub_terms` read the pad's labels with `texts(self.pad)`, which clears 34/10 and 36/10 in the pad and all
  its subcells; meant were only the pad cell's own stub labels. Fixed (keep=True), rebuilt: geometry XOR empty on every
  drawn layer, DRC coverage only, connectivity clean, Magic/netgen LVS match, lvs_equiv match, ESD contacts pass, edge
  check ok. New `pdk_cells_check.py`: output pad SAME; input pad's two GDS files SAME (12 PDK-named cells each, also
  before the fix of the output pad: `pdk_cells_check_before_and_input_pad.txt`). Design branch b8f8357.

## 2026-12-02 10:55-11:15: DVSS and VSS separate (harness pad-frame LVS)

- Coordinator (h-harness's pad-frame LVS): Magic extracted DVSS and VSS as one node through the substrate, so the cell
  had no DVSS pin; my own LVS hid it with a DVSS->VSS reference. Input pad's way (its BACKANNOTATION item 9): each cell
  with DVSS substrate taps stands in an ISOSUB (23/5) region; outside, the substrate is the VSS tap ring.
- Done the same in build_pad.place (cells detected by p+ COMP outside n-well: all NMOS, resistor, capacitor, diode cells
  and the two std_inv_2; 17 regions; no overlap with the pad's 3 ISOSUB regions, no pad tap inside). The DVSS->VSS
  reference is removed; Magic LVS against the plain structural reference: match, extracted pins DVDD DVSS PAD VDD VSS
  once each. XOR vs the previous GDS: only 23/5. DRC coverage only, connectivity clean, lvs_equiv match, ESD contacts
  pass, edge check ok, PDK cells SAME. Design branch 8609e34.

## 2026-12-02 11:16-11:35: ISOSUB in a sub-cell

- h-harness: the harness's gds-final rewrites a custom pad's top cell from Magic's geometry and drops 23/5 drawn directly
  in it (10188 um2 here); ISOSUB in sub-cells survives (the input pad keeps all of it in sub-cells). finalize_hierarchy
  now moves the 17 regions into `gf180mcu_IOPadDiff2Single_isosub` at the origin. Rebuilt: flattened XOR against
  `migration` (8609e34) empty on all 35 layers, texts identical, no 23/5 in the top cell; DRC coverage only,
  connectivity clean, Magic/netgen LVS (DVSS separate) match, lvs_equiv match, ESD contacts pass, PDK cells SAME, edge
  check ok. Design branch 365d0c4.

## 2026-12-02 14:33-14:45: 75 um partition proposal (stopped)

- Coordinator, after the owner's change of course (COMMON_RULES section 2 on `migration` @ `03c82de`: standard 75 um pads,
  no harness changes): asked for a partition proposal. Wrote `docs/migration/l2-output-pad/PARTITION_75UM.md` (design
  branch `2e49c1f`).
- Findings:
  - The harness gives the output pad exactly 6 core-side pins: `vinp vinn vref iref en_3v3 en_3v3_b`. Source: harness
    fork `wide-custom-pads-cm` @ `ba94c12`, the pad's Verilog, LEF (Metal2 at x 20..45 um) and `slot16_wrapper.mag`
    (slot y 117..142 um).
  - The pad's core edge faces slot 16's left edge directly (frame x 350 / 349.76 um).
  - Blocks' drawn areas: 16354 um2 in total.
  - Only a cut at the output gates fits 6 nets: `a`, `b`, `dabp`, `dabn`, `vfb`, `en_hvd`. Kept in the pad: Miller
    capacitors with the 2 kOhm stages, plus clamps SA / SB with a local pull-down and inverter (about 2100 um2).
  - Risk: with the slot's 5 V gated off, SA holds `a` at DVDD and back-powers the slot through PCR's drain-well diode.
  - DC values of the crossing nets: operating point at typical.
- 14:41 coordinator: the plan changed again (circuits may move into the slot whole); proposal stopped. The
  line-parasitics stability run (`scripts/l2_output_pad/sim_partition_lines.py`) was killed before it gave results. The
  file is marked "stopped unfinished" (design branch `4ebc534`).

## 2026-12-03 02:10-06:05: rebuild with the single-ring NMOS primitives and the new level-shifter polarity

- 02:10 coordinator: NMOS primitives accepted (l1-nmos-arrays b38a9b66), rebuild open. Took them and `lu_check.py`
  (l2-slot bf1f9e2e). 04:12 coordinator: migration 6b5bf901 holds the accepted 20604d0c. Merged migration (9ab83cb0);
  NMOS primitives and generator taken exactly as on migration; derived cells regenerated (only `d2s_nmisc2` changed).
- `nab_d2s_pad` single row (32.54 x 12.44, bus pitch 0.66 um): the router could not reach its bus ends (pass 0
  failed l1 / l2 / a / vabn). Hand escapes at the east end under the PAD strap; Xtubs / Xpsw / Xnsb moved right
  by whole grid steps; b and dabn hand-wired to the gate / replica stubs.
- DRC on the first complete route: V1.2a (router vias on neighbouring grid points: redundant cuts removed), M2.1
  slivers (escape pads off the router grid: put on it), M2.2a (supply drop landing pad 0.38 next to the pad's Metal2:
  pad at wire width).
- migration also brought g2-output-pad ae7d3e20 (level shifter polarity: output en_b, en_hv by XIEP / XIEN 8 / 4 um
  nf 4). Implemented: shifter inputs swapped; XIEP as the third row of `d2s_lsp2`; XIEN as 4 x 1 um in `d2s_nmisc3`;
  `d2s_psw3` without IEP.
- Routing of the new polarity did not converge at first. The following did not help:
  - XIEP as its own cell (`d2s_iep`) in EH: it sat on the bus ends of nmisc / tree, then in the EH right lane;
  - a crossing for en_b at 293.5;
  - the separate-terminal bridge taps.
  Found and fixed on the way:
  - a crossing's two taps had been separate router terminals; they are now one terminal (no redundant M1/M2 path
    through the crossing windows);
  - vabn: Metal3 crossing at y 229.5 straight from its nab stub;
  - en_b: crossing at y 309.5 (317.5 is narrowed to 0.875 um by a base-cell Metal3 piece at x 74.6: M3.2a);
  - ed_x, vbpc, vabp routed before en_b.
  What made it converge: EH reordered, with nmisc3 above the tree, right under the shifter.
- Same-net Metal2 pocket at Xtubs' vabp pin (corner-to-corner 0.10 x 0.24 um): post-route fill of the free pocket on
  the 5 nm grid (a first version using the edge-pair box was off-grid and left slivers).
- Final (design branch dd26b72b): DRC only DCF.1a 5, PL.8, M1.4, M2.4; antenna 0; conn 49 nets / 333 terminals clean;
  Magic/netgen LVS match; lvs_equiv match (97 devices, 55 nets, no property errors); lu_block amplifier LU.3 12.78 /
  LU.4 9.53 um, LU.7 9.1 / 5.9 %; pad cell's own driver 20.55 / 28.09 um (unchanged PDK structure); ESD contacts pass;
  PDK cells same; edge check ok. Renders in macros/gf180mcu_IOPadDiff2Single/render/. PEX and the extracted decks
  not rerun.

## 2026-12-03 05:30-06:05: lu_check from migration, PEX decks on the rebuild

- Coordinator: merge blocker. `scripts/l2_slot/lu_check.py` here was l2-slot bf1f9e2e; migration has 1e76e21b
  (Latchup_MK diffusion falls under IO.1-IO.4).
  - Merged migration 59960f6f (b91ae85e) and took migration's copy, unedited.
  - lu_block.py leaves Latchup_MK out in its "where" list too and reports the area under it.
  - Block LU.3 12.78 / LU.4 9.53 um; 4851 um2 of COMP under Latchup_MK (ec2bfa47).
  - The coordinator merged into migration (6bc0bb6a); the layout dd26b72b was accepted.
- PEX of dd26b72b: 277 MOS devices, DVSS and VSS separate pins.
- First fail-safe run: case C I(DVDD) 462.8 uA against 534.6 on 2 Dec.
  - Cause: 8 FLOATING Metal2 nodes, from the pad cell's 36/10 pin boxes at the core edge, made the operating point
    singular; dynamic gmin, true gmin and source stepping all failed, and KCL at DVDD was off by 71.8 uA.
  - Ruled out: node voltages equal to the schematic within 6 mV; per-device currents identical to the 2 Dec
    extraction; DVSS / VSS are both grounded in the bench, so the split cannot change I(DVDD).
  - The 2 Dec extraction predated the ring-widened pad and the ISOSUB separation.
  - Fix: wrap_pex ties FLOATING nodes to ground through 1 TOhm (d709fde2). Case C: 534.63 uA, schematic 534.04.
  - g1-pad-devices has since removed the boxes (36276de7, migration 60643a0c): regenerate wr4_4 at the next build.
- Reruns with the fix:
  - fail-safe: A, B inactive, C active, values of 2 Dec (B en_3v3 0.478 V, was 0.377);
  - typical: as 2 Dec (BW 1.78 MHz at 5.5 V, was 1.88);
  - stress: identical;
  - I_Q: identical.
  Design branch 82d06f94.

## 2026-12-03 06:10-06:25: pad cell regenerated from the cleaned _w4_4

- Coordinator: 82d06f94 accepted (migration 529e2f98). Merged migration (fast-forward to f98ce6c5, includes
  g1-pad-devices 36276de7: the 8 orphan 36/10 boxes deleted from `_w4_4`).
- `make_pad_wr.py 4 4`: new `gf180_cm_io__asig_out_wr4_4`; XOR against the previous pad 36/10 only (8 boxes), texts
  identical (b7266033).
- `check_all.sh`:
  - rebuilt block XOR against dd26b72b over 35 layers: 36/10 only (8), texts identical, routing reproduced;
  - DRC coverage only, antenna 0, conn clean, Magic/netgen LVS match;
  - lvs_equiv match (97 devices, 55 nets); lu_block 12.78 / 9.53 um; ESD contacts pass; PDK cells same; edge ok.
- PEX: 0 FLOATING nodes. Fail-safe unchanged (534.63 uA in C), no ties used. Design branch cfefa3e2.

## 2026-12-03 11:18-11:52: output pad split proposal (owner: "for now, split the output pad")

- Coordinator: cfefa3e2 accepted (migration 5b46acea); then the owner's decision: pad part on the standard 75 um
  `gf180_cm_io__asig_out`, the rest a compact slot block; proposal first, no layout.
- Merged migration ffecbeec. Rewrote `docs/migration/l2-output-pad/PARTITION_75UM.md` in the form of l2-input-pad's
  SPLIT_PROPOSAL: pad part `gf180mcu_IOPadDiff2Single`, slot part `d2s_slot`, wrapper `d2s_sys`.
- New `scripts/l2_output_pad/sim_split_cut.py`: the source netlist regrouped into the cuts G (6 pins), G+AB (7), and
  G+AB with a pass switch XPS on the OP gates, the slot on its own gated supply nodes. Sections:
  - equivalence: identical;
  - pi lines 250 um / 1 mm / 2 mm: PM >= 74.0 deg;
  - dead slot (5 V gated off, ring up, dead domain as 10k / 1k): G's disabled pad drives, 0.72 mA / 5.1 mA at
    5.5 V, through XPCR's drain junction; G+AB 64 uA worst; G+AB + XPS 0, no back-power;
  - short circuit: 34-117 mA, unchanged by the split;
  - headroom: identical.
- Proposed: G+AB + XPS, 7 pins: en_hvd vfb vabp a vcn2 b vabn at pad x 20..50.
- Design branch 21abc351, reported to the coordinator. Results file copied here: `split_cut_tt.txt`.
- The headroom sweep (0.01 V steps) timed out at d2s_sim's 180 s; rerun at 0.05 V steps with the timeout raised.

## 2026-12-03 11:50-11:58: split proposal revision 2 (coordinator inputs read late)

- Three coordinator messages (11:20 l2-slot box; 11:20 rulings: up to 7 nets, prefer no added devices, en_bd crosses
  if needed, no keepers, risk 4 with options (a) rule / (b) weak pull-up; 11:41 Tim's Metal3 strip at the slot's west
  edge) were read only after 21abc351 had been reported.
- Added cut G7 to `sim_split_cut.py`: cut G with en_bd crossing, no added devices. Results:
  - normal case exact;
  - lines: PM 76.0 / 75.5 / 75.0 deg;
  - dead slot: the disabled pad passes 2.9 mA sunk at 3.0 V, and 0.72 mA sourced / 5.43 mA sunk at 5.5 V. `b`
    floats up with en_bd undriven, and `a` sags through XPCR's junction.
- PARTITION_75UM.md revision 2:
  - G7 proposed per the rulings, valid under (a);
  - options (b) and (c) (= revision 1's G+AB + XPS) listed for the owner;
  - d2s_slot 155 x 135 at (4.2, 2), else 155 x 145;
  - pins at slot y = 162.355 - pad x;
  - Metal3 strip rule; the output stage stays in the pad.
- Design branch f256b36f, reported to the coordinator.

## 2026-12-03 12:22-12:30: revision 2 reproduced; pins shifted

- Coordinator: revision 2 (f256b36f) reproduced, every table row identical (ACCEPTANCE, migration 8c413aff). The
  choice between G7 + rule and option (c) is with the owner; the coordinator recommended (c), because slot 16's 5 V is
  off whenever other slots are under test. No drawing before the go.
- Pins shifted 6 um to pad x 26 .. 56 (slot y 136.355 .. 106.355) to lie inside l2-slot's 155 x 135 box (ends at
  y 137); they stay inside Tim's strip range. sim_split_cut.py title names G7.
- Design branch 6596c001 (with a migration merge), reported.

## 2026-12-03 13:16-13:35: floorplans for option (c) (plan only)

- Coordinator 13:16: 6596c001 merged (migration 5633df2b). Option (c) G+AB + XPS is the working assumption (STATUS
  bb445f6a); the owner has not answered. g2-output-pad draws the sheets. Prepare floorplans and placement scripts; no
  final layout before the sheets are accepted.
- `plan_split_cells.py`: the divided cells re-made with the l1 generators (tub_row, switch_row, MosArray; parameters
  as the owners'), as plan stand-ins with true sizes. XPDH at L 50 is 55.5 um wide with Metal2 across its width and
  fits nowhere, so the plan uses L 30, as XPDE in the 155 um layout.
- `plan_split.py`:
  - pad part on the standard asig_out: about 2610 um2 in D0-D3, pins at x 26..56, lanes; checks pass;
  - d2s_slot in 155 x 135: columns W / M / E, deg in the units' channel, outlines 64.4 %, frame keep-out clean.
- Output in `plan_split_output.txt` here. FLOORPLAN_SPLIT.md, renders. Design branch 41578f29, reported.

## 2026-12-03 13:27-13:40: d2s_slot ports per l2-slot; p3d2s.py pre-check

- Coordinator relayed l2-slot's port requests (b4e1a753):
  - vdd / vss on the north edge at slot x about 140-158;
  - vdd3 on the east edge near y 10;
  - slot nets north or east; iref toward bias_dist_pd;
  - no Metal4 / Metal5;
  - outline exactly 155 x 135;
  - cell / subcircuit names identical in body to slot_16's or new.
- Added the ports to the plan. Top cell renamed to d2s_slot. Fixed stray duplicate cell loads, and removed the
  annotation layer from the d2s_slot plan.
- p3d2s.py (run in a detached worktree of b4e1a753): outline, west pins and strip pass. Three cell-name clashes
  (std_inv_2 and its std cells) are a false positive: the shapes and texts are identical, and LayoutDiff counts layers
  present only in one file's layer table. Reported. Output `p3d2s_plan.json` here. Design branch 31a75b82.

## 2026-12-03 13:45-14:25: option (c) layout proper, pad part; d2s_slot first routing

- Coordinator GO for the layout of option (c); the owner reversed to G7 and back to (c) at about 14:10. G7 stays a
  configuration only (`SPLIT_CUT=g7`), not built or pushed; no extra branch.
- `split_cells.py` makes the divided cells with the owners' generators (only device lists divided) into
  `layout/klayout/prims/`. `build_split_pad.py` configures build_pad.py for the 75 um asig_out.
- Pad part DRC: V2.4a (a supply Via2 at a Metal3 rail notch) fixed by a Metal3 cover check in `via_stack`; M2.1 (a
  neck where a wire met an offset via pad) fixed by `fix_same_net_necks`. Magic CO.4 in `d2s_dio` is the PDK diode
  PCell, the same boxes as in the 155 um layout: not changed, reported as pre-existing.
- d2s_slot: middle plan left 8 nets open (all crossing the unit array); east plan (units at the east edge) and a
  local-first net order brought it to 2-3 open nets. WIP commit bf21c346.

## 2026-12-03 14:32-15:15: XPS room; d2s_slot closes; all checks; 61ae4656

- Coordinator 14:32: XPS may get wider (16..32 um); leave room, say how wide without moving other cells.
  - XPS out of the switch row into its own cell `d2s_pps` (multi-finger PMOS, own n-well / ring on DVDD), in the
    largest free rectangle of D0 (x 58..72.5, y 222.4..236.8). `XPS_W` in split_cells.py.
  - Built and checked at 8 / 16 / 32 / 48 / 64 um, nothing else moved: DRC die-coverage only, antenna 0, Magic CO.4
    only, struct LVS match, LU ok (LU.4 2.10 -> 5.68 um). 32 um as 8 x 4 um left ag open; 4 x 8 um routes, so 8 um
    fingers from 16 um on. Answer sent: up to 64 um.
- d2s_slot: the open nets (x, y, vbn, vbnc) failed at the ends of the sink / tree Metal2 rails: another net's wire ran
  along the cell edge in front of them. Seeded orders did not help. Access lanes (0.9 um in front of each long rail
  end, foreign metal for every other net; `router.Router.reserve`) route all 41 nets in pass 0 (also at 0.6 um).
  155 x 135 closes; fill 64.4 % by outlines.
- check_split.sh first run: Magic DRC and LVS vs the design netlists had no result (relative paths: fixed); p3d2s
  FAIL because the en_hvd label (stub centre x 1.0, 0.645 um below the north edge) was filed as north: labels now
  0.25 um inside their edge; slot / sys LVS "match uniquely" with a property error on FNL (w={3*wab_n} unresolved by
  netgen): lvs_split.py now evaluates the expressions.
- Final (check_split.txt here as `split_check_c.txt`, p3d2s output `p3d2s_slot_c.json`): pad and slot DRC only
  die-coverage / fill; antenna 0; Magic CO.4 (d2s_dio) / CO.1 (pmos_d2s_loads corners, located at x 7.1-39.2,
  y 9.3-29.8) only, both pre-existing; LVS struct, vs sheets (pad, d2s_slot) and d2s_sys: match; LU ok; p3d2s PASS.
- Design branch 61ae4656 pushed, reported with the check commands. The divided cells need nothing from their owners.

## 2026-12-03 15:00-16:40: XPS 40u, hold, checks on the 40u sheet, byte-identical rebuilds

- g2-output-pad: XPS 40u nf 5 x 8u (the d2s_pps arrangement) fixes the d2s_sys Zout_1k fail; accepted on migration
  a315b53d. Merged it (8e5ebf3e); XPS_W default 40 (d2s_pps 9.62 x 13.61, nothing else moved). The 40 um variant
  checked: DRC die coverage only, antenna 0, Magic CO.4 only, struct LVS match, LU.4 3.68 um.
- Coordinator HOLD (owner at Chipalooza office hours): finished the running 40 um check, installed that GDS by copy,
  pushed 16c69ca0 with the 40u sheet LVS and d2s_sys marked "not yet rerun". Four earlier coordinator messages
  (14:40-14:59) arrived only after the hold; answered where they stood.
- GO 16:07 (design review in about 27 h). check_split.sh --no-build on 16c69ca0: all pass, LVS pad / slot / sys
  against the 40u sheet match uniquely (087b23cf). d2s_slot north / east ports sent to l2-slot.
- Byte identity (coordinator: rebuilt .gds/.gz differed from the committed ones): only the BGNLIB / BGNSTR dates and
  the gzip header differed; XOR + labels identical. gdsio.write_gds (no GDS timestamps, gzip mtime 0, no name) in
  build_pad / build_d2s_slot / cells; layouts and ten split cells rewritten once (geometry identical); a second clean
  rebuild reproduces every file byte for byte. 7d37b47f.

## 2026-12-03 16:15 - 2026-12-04 15:10: acceptance, stand-by, log export

- Coordinator: 087b23cf accepted and merged into migration (4d4a3708, record 5a268019); its clean check_split.sh
  run reproduced every line. Asked for the deterministic writer as a separate commit with per-file proof: sent the
  table for 7d37b47f against 087b23cf (12 GDS files: XOR 0 per layer, labels same, only the BGNLIB / BGNSTR date
  records and the gzip header differ).
- 4 Dec: 7d37b47f accepted and merged into migration (14768991, record c6f787c3); the coordinator's clean rebuild in
  a detached worktree left git status empty (all 12 files byte-identical). Nothing open; stand-by.
- 4 Dec 15:09, owner's request via the coordinator: chat log re-exported through now with export_chatlog.py (header
  names no model; model identifiers in the text redacted: 84 commit attribution lines, one export command, two
  search commands; no personal address in it; the reasoning trace is excluded by the exporter), README entry
  updated, this log appended.

## 2026-12-04 15:45-16:30: task V row 3 (output pad as delivered)

- Brief `docs/launch/V_gaps_TASK.md` (migration bbf79174). Merged migration (fast-forward).
- Extraction from the delivered package (gf180_cm_slot16 @ 914eea3, md5s checked; identical to handoff/ on
  migration): pad part and d2s_slot cut from slot_16.gds; sak-pex.sh -m 3 (full RC) and -m 2. The delivered bytes
  LVS-match the sheets (pad, d2s_slot, d2s_sys); geometry XOR-identical to 7d37b47f (pad view: pin labels differ).
  Committed f5b220c5, note to the coordinator (g1-test-decks, g1-pad-devices).
- Found: Magic's resistance mode merges DVSS and VSS (ignores ISOSUB; bisected); no deck measure affected; C-coupled
  variant added (30ef956f).
- Miller caps in transients: ngspice 47 stalls on the PDK's capacitance-expression cap_nmos_06v0_b; written as its
  charge (C element, Q=...) as cap_nmos_06v0_bq (a second .subckt of the same name is ignored by ngspice). Equivalence
  qcap_check: small-signal C identical, ramp within 0.083 %. Accepted by the coordinator; standalone model file.
- Full-grid deck (make_v_deck.py, 6600 cases per view) started, then stopped on the owner's instruction (16:10): a
  representative subset instead. 62 of 270 rcxq tran cases had finished (PARTIAL, committed). Subset: 62 cases per view,
  the same on both views (SUBSET.md); load stability first for the 19:00 design review.
- Results: 492 values, 1 outside: ac_load peaking 4.041 dB > 4 dB on rcx (300 pF open, ss / ff R / 125 C / 3.0 V;
  schematic 3.763 dB); the owner accepted it as a known deviation (limit unchanged, LIMIT_CHANGES.md migration
  5e742513). Transients all pass on both views. Owner's provenance question on LU.7 wells 50 / 58: our own tail wells of
  d2s_units4 (pmos_arrays.unit_array), no ESD copy. Final commit 3c8f6457, reported.

## 2026-12-08: task R step 2 (re-joined output pad, floorplan DRAFT)

- Brief `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration e269f33a): pad cell + slot part re-joined into one 75 um-wide
  rectangle continuing into slot_16 at x = 0 (band y 87.355 .. 162.355). Step 2 only: floorplan proposal; no layout
  commits before the coordinator confirms the l1 state (l1 reports due 9 Dec 10:00 UTC); final floorplan due 9 Dec
  20:00 UTC; no simulations this round.
- DRAFT from today's cells (delivered d2s_slot, 914eea3 = 7d37b47f): `scripts/l2_output_pad/plan_rejoin.py` (outlines
  and spacing checks only, no routing), `docs/migration/l2-output-pad/FLOORPLAN_REJOIN.md`, render
  `macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin.png`; commit d7e388ce.
- Variant A (proposed): pad cell unchanged; strip 75 x 239.4 um (17957 um2, outlines 13478 um2, fill 75.1 %; today's
  d2s_slot 20925 um2, 64 %). Order: section A at the pad edge (nabs, ptails2, lcasc, pabs: the crossing-net drivers),
  two lanes (south: ncasc, loads, d2s_units4 turned; north: tree, sink, nmisc + invs, bpc, edn), section B at the east
  end (ptails, lsp, lsn, edc, edp). The same 7 crossing nets at the same pad pins; slot-side ports at the east end.
- Variant B: section A into the pad cell's D1 zone; about 214 um, 10 crossing nets, pad cell re-routed and re-verified.
  Recommendation A. Estimate after the stretto and l1 changes: A 215 .. 225 um, B 190 .. 200 um. d2s_units4 (124 um)
  sets the lane length.
- Draft sent to the coordinator. Next: after the l1 reports, ask l1-pmos-arrays (and the other l1 sessions) for the
  current primitive state, redo the plan, final by 9 Dec 20:00 UTC.
- Evening: plan_rejoin.py rewritten as a row / column composition (re-plans from new outlines; --ref <l1 branch>,
  --sizes JSON), with an HPWL estimate from the d2s_slot connectivity (B.PLACE port maps) and a pure-packing reference
  (skyline under local search). Variant A2 (units alone in the south lane; loads, ncasc, bpc, tree in the north lane;
  sink and nmisc as full-width columns; best of 96 lane orders by HPWL): 229.8 um, HPWL 3197 vs 3853 um (draft A,
  239.3 um); pure packing 217.8 um; B2 204.4 um. FLOORPLAN_REJOIN.md updated (still DRAFT), ffc5b78e; addendum sent.
- 8 Dec ~17:10-17:30 (machine clock): the four l1 reports read (l1-pmos 1c453f38, l1-nmos a669b798, l1-passives
  4e570e0f, l1-logic b7d405f5); questions to l1-pmos (P5 on pmos_d2s_bias_tails: yes; P8 keeps the channel; P8b offered)
  and l1-nmos (finger-row dummies: no; offered its accepted ncasc_d2s_pad). Planner: free orientations (coordinate
  descent), templates T1..T9, size cases base / v / vi / round / round_p8b with sources. Owner's GO (17:20: pad cell
  unchanged + strip; A2 not B2; confirmed l1 list) and P8b (17:25, faster pace). Final floorplan c9e07ee0: T9, 226.0 um
  planned. l2-slot decided the interface (east-end pins at v 16..64, landings vss 0..8 / vdd3 10..13 / vdd 67..75 with
  Metal2 + Metal3, strip owns all layers, L <= 245): accepted, L = 235.0 sent with pin positions.
- Step 3 started: build_strip.py (T9 placement from the actual cells, units r270 so vinp / vinn face east, deg turned
  with them; Metal3 comb with explicit stripes, east-zone Metal4 spines, landings, Metal3 signal tracks in the comb
  gaps with Via2 pickups; edge margin 0.5 um since the delivered P8b units are 37.42 wide), check_strip.sh (KLayout +
  Magic DRC, struct / source / sys LVS, LU, negative test). l1 cells pulled: d2s_units4 P8b + d2s_ptails2 /
  pmos_d2s_bias_tails P5 (l1-pmos ce2ee98f / 0e6b5012), ncasc_d2s_pad narrow (e171c992), deg_r4_ab P1 (1387a28a).
- Strip layout, 8 Dec ~17:30-18:30 (machine clock). Routing at L 235 failed (l1, b, en_hvd, then l1 alone): west end
  too tight, and ncasc_d2s_pad's inner buses (l1, b) unreachable end-on (found by routing them alone). Fixes: west pin
  channel 3.5 um, two 7 um channels in section A, a 5 um channel after it, ncasc first in the north lane, Metal2 fan-out
  of l1 / b, en_hvd on a Metal3 track; L = 240.0 (l2-slot told; <= 245). Supply: connectivity check added; the turned
  units' vdd straps under vdd stripes with Via2 rows; supply route targets start at the stripes; supply nets not ripped
  up; via arrays deduplicated; same-polygon notches filled (grid-snapped).
- en_bd-vdd short traced (instrumented build): the ring-tap code (shared with build_d2s_slot) took the bbox of a
  U-shaped ring piece in a stripe window (a ring side touching the window by 0.02 um) and put a vdd stack onto en_bd's
  Metal1 inside d2s_edp. Fixed in the strip builder (no slivers, cut must lie on the ring). The split builder has the
  same latent flaw (its delivered output was LVS-clean).
- Final 0a6e1678: KLayout DRC die coverage only, antenna clean; Magic 11 x the known CO.1+2CO.6 class; LVS structural
  MATCH, design netlist and pad + strip vs d2s_sys match uniquely; LU ok; supply check 0; negative test (vinp / vinn
  short) MISMATCH (the first variant, a removed via, still matched by topology). STRIP.md, SUMMARY; reported to the
  coordinator and l2-slot.
- Coordinator accepted 0a6e1678 by rerun, merged into migration (record 5d34765f); asked for the ring-tap fix in the
  split builder too. e3e58f48: build_d2s_slot.supplies_direct fixed (no window slivers, cut on the ring), the strip
  builder inherits it (strip rebuild byte-identical, md5 28198c2f). On the split d2s_slot the old code had put 6 of
  117 tap Via2 off their rings (harmless there, LVS / DRC clean); not rebuilt (coordinator).

## 2026-12-08 18:20 - 2026-12-14: stand-by, planning data, handover

- 8 Dec 18:20, owner via the coordinator: global placement on hold, no r_gap trial; stand by. My own scheduled
  follow-up for 9 Dec 10:10 (finalize the floorplan after the l1 reports) deleted as obsolete.
- 8 Dec 23:35, owner via the coordinator: no proactive higher-level layout ("I can't afford it"); idle, no layout work
  unless the owner asks directly. Acknowledged.
- 9 Dec: the l1 sessions reworked their primitives after the owner's reviews and asked the l2 sessions not to act yet.
  Owner (relayed by l1-nmos-arrays and l1-pmos-arrays): "update their data but not to start their layout quite yet".
  Planning data only, `docs/migration/l2-output-pad/L1_STATE_9DEC.md`:
  - 6ba0d13a: NMOS (claude/l1-nmos-arrays ce250b0a: tree 23.38 x 19.32 without BN, sink 46.04 x 19.58, ncasc 39.34 x
    14.46, nmisc PDE1 / PDE2 only; BN, DC1-3, IEN, TGN, TDN, SABN, BNC to be placed at the l2 level) and passives
    (3843234e: deg_r4_ab 26.80 x 42.45, all pins on top);
  - 6f29f4c4: PMOS (claude/l1-pmos-arrays 2fb8efe9: d2s_units4 retired, pmos_dda_pairs4 27.76 x 28.52 and
    pmos_dda_tails4 29.32 x 42.58, loads 32.40 x 14.84, load cascodes 39.18 x 13.10, pmos_d2s_switches retired:
    XIEP / XSA / XSABP / XBPC as single transistors).
  - The l1 cells were not taken into the branch, so that the accepted strip's builder keeps reproducing the merged
    layout. Coordinator informed.
  - The owner's rule recorded: l1 pin positions are suggestions; full-width Metal2 buses are removed at the l2 level
    at the latest.
- 11 Dec: l1-passives data on hold (ecd95c71; owner: "should not act on it until I tell them to"): no action.
- 12 Dec: l1-logic-macros redrew std_inv_2.sym (a932541e; pin names and order unchanged). The d2s_slot / pad sheets'
  netlists were identical with the old and the new symbol (l1-logic-macros' check): no change; the optional wire tidy was
  not done (no electrical effect; owner's cost concern).
- 13 Dec: l1-passives thin poly dummies (b8244125: deg_r4_ab 24.80 x 42.45, rser_pair 10.80 x 9.40, my rpair calls:
  dummy_w = 0.2 when released), still on hold: no action.
- 14 Dec: handover to Tim; harness frozen (gf180_cm_slot16 d5da800). The coordinator froze this session's state as
  branch handover/slot16-d5da800/l2-output-pad at 6f29f4c4 (manifest
  sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md). This log brought up to date and the chat log
  re-exported (no subagent transcripts exist for this session).
- frozen at handover/slot16-d5da800/l2-output-pad
