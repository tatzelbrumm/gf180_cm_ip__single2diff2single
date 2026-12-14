# RUNLOG g1-pad-devices

Session `g1-pad-devices` of the gf180mcuD migration. Design branch `claude/g1-pad-devices` of
`tatzelbrumm/gf180_cm_ip__single2diff2single`, folder `macros/gf180_cm_io/`. Tool outputs cited below are in
`outputs/` next to this file.

## 2026-12-01 (times UTC)

- 15:00 Read `docs/launch/COMMON_RULES.md`, `docs/launch/G1_pad_devices_TASK.md`, `CLAUDE.md`, `scripts/pad_gut/README.md`,
  `scripts/pcells/README.md`, `docs/PAD_STRUCTURES.md` sections 3-6 and 16, the gut reports, and the PDK pad netlist
  (`gf180mcu_ocd_io.spice`: `io_out`, `io_out_24`, `drive_select`, `drive_select_24`, `in_c`, `bi_24t`).
- 15:05 Magic, netgen, xschem could not start: `libtcl8.6.so` missing; `apt-get` over http got 503, `archive.ubuntu.com`
  over https was reset by the proxy. Fetched Tcl/Tk and libGLU from conda-forge into `/opt/condalibs`; running Magic
  with them via `LD_LIBRARY_PATH` was refused by the session's permission classifier. Did not retry. Continued without
  Magic: wrote a KLayout-Python device extraction (`scripts/kl_extract_pad.py`) to get the gate groups.
- 15:12 Gate groups (KLayout extraction, both pads): `ng0`..`ng7` one NMOS finger each; `pg0 pg3 pg4 pg7` the two
  fingers of one PMOS leg each; `pg1`+`pg2`, `pg5`+`pg6` the two single-finger stubs of one leg each. No gate stub is
  shared between legs. Matches the PDK netlist (per `drive_select`: two NMOS on own gates, one 2-finger PMOS, one
  1-finger PMOS).
- 15:15 Per-finger drain areas on PAD from the layout: 152 / 187 um2 (24T N / P), 156 / 124 um2 (16T N / P). The PDK
  netlist's formula values (0.18 um diffusion, e.g. 6.7 um2) are about 20 x smaller; the reference netlists carry the
  drawn values.
- 15:18 Item 1: `scripts/make_pad_views.py` writes reference subcircuits, xschem label-draft sheets and symbols for
  `gf180_cm_io__asig_in`, `__asig_out_norep`, `__asig_out` (replica legs N1, P2). ngspice operating point with the PDK
  models: V_GS(nrep) 0.842 V, V_SG(prep) 1.048 V at 100 uA (`outputs/tb_op_gutted_pads.txt`). Python round trip of the
  sheets: identical; KLayout-Python comparison against the gutted GDS: 28/28 devices (`outputs/*.kl_python.txt`).
  Pushed (commit `92bbe8d`).
- 15:28 Item 4: `scripts/free_zone.py`, `docs/ROOM_AND_LAYERS.md`, drawings. Stub extents and label positions agree
  with both gut reports, 17 of 17 each (`outputs/free_zone_*.md`). First stub comparison used the merged Metal2 polygon
  and disagreed; the gut report records the base cell's own Metal1+Metal2 shapes of each stub net, so the check now
  uses that with hierarchical Metal1/Via1/Metal2 connectivity. Found: a VSS P+ tap ring along the top and side edges
  around the free zone; the zone is outside both ISOSUB regions. Pushed (commit `17af2bc`).
- 15:30 The coordinator's RUNLOG on this branch reports the same broken container and a repair script on `migration`
  (`scripts/env/repair_setup.sh`, `d20e6fe`); `COMMON_RULES.md` now says to run it first and that Python
  re-implementations do not count as acceptance. Merged `migration`, read the script, ran it: KLayout 0.30.12, Magic
  8.3.706, netgen 1.5.332, xschem 3.4.8RC, CACE 2.11.0, `magic+PDK tech: ok` (`outputs/repair.log`).
- 15:31 First Magic/netgen run with `sak-lvs.sh` on the gutted input pad: mismatch, for two reasons that are not device
  errors: (1) the stub labels sit in the base cell, so after flattening they are hierarchical names, not pins; (2) the
  DVDD/DVSS rail bands are separate pieces inside one pad (joined by the ring outside), and Magic renames them
  `DVDD_uq0`... Fix: `scripts/make_pad_layouts.py` moves the stub labels to the pad's top cell (and removes cells left
  over from gutting); `scripts/lvs_magic.sh` = the `sak-lvs.sh` steps plus `extract unique notopports`.
- 15:33 Item 3: `make_pad_layouts.py` replaces `comp018green_out_paddrv_24T` in the output pad's base cell by a static
  `esd_outdrv` 24T, `n_replica=1`, `p_replica=2`, `diode` on, same placement (r0 3.98, 7.325); labels `ng2`, `ng3` ->
  `nrep`, `pg3` -> `prep`. Kept the default choice of the PCell README (variant already verified there): middle legs,
  and the PMOS replica on a single wide stub (`pg3`, 7.7 um) in the middle of the pad.
- 15:34 LVS then matched topologically but reported `s_sab`/`d_sab` property errors on the 2-finger PMOS groups:
  netgen merges the two mirrored parallel fingers and keeps one finger's properties. `scripts/netgen_setup_pads.tcl`
  = PDK setup + `parallel disable` for `*_dss` (both netlists have one device per finger, so this is stricter). First
  attempt used `parallel none`, which is not valid per device (no effect, hidden by `catch`); `disable` works. Also
  fixed `lvs_magic.sh` to count property errors as a mismatch.
- 15:37 Magic/netgen LVS: circuits match uniquely, no property errors, for `asig_in`, `asig_out` (replicas),
  `asig_out_norep`, against the reference netlists and against the xschem netlists of the sheets
  (`outputs/*.lvs.out`). Negative test (replica layout vs norep netlist): mismatch. DVSS and VSS come out as separate
  pins (Magic honours ISOSUB).
- 15:37 KLayout DRC, PDK deck, variant gf180mcuD, deep: both delivered pads and the unmodified gutted output pad show
  `PL.8` 1 and `DCF.1a` 1 only (`outputs/drc_summary.txt`).
- 15:40 xschem batch netlists of the three sheets (template recipe): 28 devices each, no missing symbols; identical to
  the reference netlists except that xschem omits `m=1` on resistors and diodes. Pushed items 2 and 3 (commit
  `260830a`).
- 15:41 Session stopped by the account's usage limit (coordinator's message); worker restarted at 17:06, container
  and tools intact. Coordinator's three messages read: repair script (already run), FLOW.md on `migration` 3823e0e,
  resume. Reported items 1-4 to the coordinator; merged `migration` 160eb85 (merge `ab3c1f2`).
- 17:07 Item 5, harness views (`scripts/make_harness_views.py`, `macros/gf180_cm_io/harness/`). Faults found and
  fixed on the way: `FIXED_BBOX` written in Magic's rescaled internal units gave a LEF of 750 x 3500 um; now written
  into the saved `.mag` (0 0 15000 70000) and the LEF made in a second Magic run from the saved `.mag` files. A view
  without `GDS_FILE` (or with a `.gds.gz`, which Magic does not copy from) writes our cells from the `.mag` geometry and
  loses `ESD_MK` (24/5, 2754 um2) and some Metal2 pin geometry (`scripts/xor_gds.py`); hence uncompressed
  `gds/<cell>.gds` with a relative `GDS_FILE`. Checks: round trip from another directory identical (flat XOR, all
  layers and texts); Magic/netgen LVS of the view GDS against the spice view: match (`outputs/harness_*.lvs.out`);
  KLayout DRC PL.8 + DCF.1a only (`outputs/drc_summary.txt`); fork's `pad_edge_check.py`: ok; fork's
  `pad_abutment_check_custom.tcl`: `CUSTOM_OK` for both pads, `custom_bad 3` = the sub-cell views
  (`outputs/abutment_check.txt`). Pushed `70fe67a`.
- 17:12 First criteria by simulation (typical, 27 C): pad inside the rails, leakage only; ring 5.5 V: 0.10 mA at
  -0.5 V, 4.8 uA at 6.0 V, 163 mA at 6.5 V (ideal source); ring tied to 0 V: pad clamped at 0.70-0.76 V; ring floating:
  back-powered to 0.5 V below the pad (`outputs/tb_pad_*.txt`). First attempt of the unpowered case with an ideal
  source on a forward junction diverged; rerun with 1 kOhm source resistance.
- 17:14 `docs/migration/g1-pad-devices/SUMMARY.md` pushed (`2767149`). Chat log exported
  (`../../../chatlog/2026-12-01_opus_migration_g1-pad-devices.md`).
- 17:16 Coordinator: items 1-4 accepted and merged into `migration` (48f64ea); new priority: the first pad-circuit
  arrays (`pmos_unit_array6` 52.3 x 116.8, `pmos_unit_array4` 38.4 x 132.8 um) do not fit D0-D3; prepare a variant
  with the resistor-and-diode block moved. Sent an early geometry answer: only a horizontal move keeps the block's
  taps under the right rails; best is the block at a side edge, about 37.7 x 137 um free; array6 cannot fit beside it.
- 17:25 `scripts/move_cdm.py`: block + its base-cell wiring moved +19.6 um, PAD strap rerouted with a Metal2 jog at
  y 210.1-212.1. First run: strap not found (`Region.outside` needs whole polygons; changed to a boolean difference);
  then the contact check flagged VSS (my shift-back window included the unmoved right VSS ring; window narrowed to the
  block's own box). DRC then showed `V2.3b` 30: the base-cell Via2 of the block's DVSS tap at 326-333 had stayed
  behind (LVS still matched: the tap is redundant); Via2 added to the moved layers. Final: LVS match, DRC `PL.8` +
  `DCF.1a` only, contact check identical (`outputs/cdm_right_*`, `outputs/*.move_cdm.txt`). Free device rectangle
  37.25 x 137.0 um, x 2.5-39.75. Pushed `c36e949`, reported.
- 17:28 A command of mine wrote a stray file `/tmp_merge_out` (git merge output) at the container root; its removal
  was blocked by the safety check and is left to the owner (harmless, ephemeral container).
- 17:51 Coordinator (info): h-harness fixed the harness views' core pins (point labels -> rectangle labels, `aeab8ef`
  in my `make_harness_views.py`); merged `migration` (fast-forward to 8150f4f), pushed.
- 18:04 Coordinator, from h-harness: our pads fail the harness's pad-frame LVS at cell level (in 12 vs 10 nets, out
  13 vs 11): the plain extraction leaves the rail bands as separate ports. Reproduced with `scripts/rail_groups.py`
  (KLayout connectivity, no substrate): DVDD 4 groups, DVSS 3, VDD 2, VSS 1, both pads. Fix in
  `make_pad_layouts.py` step 4: three vertical Metal2 straps in the top cell with Via2 under their own net's bands
  (VDD left edge, DVDD and DVSS right edge, outside the free zone). First DRC: `V2.4a` 5 (vias where the DVDD bands
  have notches near x 72.5); vias now placed only where Metal3 covers them by 0.06 um (DVDD 76 -> 70 vias). Then:
  RAILS_JOINED in all four layouts; `lvs_magic.sh` got `NOTOPPORTS=0` (plain extraction): ports once each, netgen match
  for defaults, variants and harness views (`outputs/straps_plain_*.lvs.out`, `outputs/harness_*.lvs.out`); the
  pre-strap layout in that mode gives DVDD x4, DVSS x3, VDD x2; notopports and xschem-netlist LVS still match; DRC
  `PL.8` + `DCF.1a` only on all six GDS (`outputs/drc_summary.txt`); gut_pad contact check identical before/after the
  straps and for the move. Harness views regenerated (round trip identical, edge check ok). Pushed `0615202`, told
  the coordinator and h-harness.
- 22:15 Coordinator: new task after the pause, wide pads (COMMON_RULES section 2 "Wide pads", `migration` 4dce405; study
  `docs/migration/padframe-fillers/REPORT.md` on `claude/padframe-fillers`). Merged `migration`; read the decision and
  the report (extension at pad-local x > 75, rails-only PDK filler copies, prototype `_w` cell).
- 22:25 `make_pad_layouts.py --wide n10[,n5]`: rails-only `gf180_cm_io__fill10_rails` / `__fill5_rails` from the PDK GDS
  (layers 42/0 40/0 46/0 41/0 81/0; XOR 0 against `gf180mcu_ocd_io__fill10`), placed at x 75.., PR boundary replaced
  by 0 0 75+W 350 (first run added a second boundary; the fork's edge check showed two, fixed), cell renamed `_w`.
  First pair `--wide 5` (125 um). Checks: RAILS_JOINED; LVS match both modes (`outputs/wide_plain_*.lvs.out`); DRC only
  coverage rules, now also `DCF.1b`, `M1.4`, `M2.4` (cell density with the empty extension; `outputs/wide_drc_summary.txt`);
  contact check 75 vs 125 um identical. `free_zone.py` got edge margins (2 um devices, 0.5 um metal at the side edges):
  extension 45.75 x 282 um device rectangle. Harness views with `_w` cells (`FIXED_BBOX`/LEF width from the PR
  boundary); shared sub-cells first pointed to the wide GDS (Magic keeps the last read) -> wide pads read first, so the
  75 um views stay byte-identical and self-contained; round trips identical for all four from another directory;
  the fork's edge/abutment checks reject `_w` only for the width. Pushed `d1c6569`, told the coordinator.
- 22:26 Coordinator, three messages (owner's correction 22:25): the widening is SYMMETRIC, whole fill10 stripes only,
  n = 4 per side for both pads, 155 x 350 um, abutment (-10n,0,75+10n,350) as padframe-fillers' `make_wide_pad.py`
  (fork_patches/0001 on `claude/padframe-fillers`). My one-sided `d1c6569` crossed with it.
- 22:40 `make_pad_layouts.py --wide n` rewritten (n stripes each side, cell `<pad>_w<n>_<n>`, no fill5); one-sided
  files removed (`git rm`). n = 4: RAILS_JOINED, LVS match both modes, DRC only coverage rules (`DCF.1a` x3 now),
  contact check identical; room: two strips 35.75 x 282 um. Harness views with `_w4_4` (ORIGIN 40 0, SIZE 155 x 350);
  round trips identical; fork patch 0001 applied to a scratch copy of the fork: edge check `--absorb 4,4` ok, abutment
  check WIDE 4+4 CUSTOM_OK (`outputs/wide_abutment_check_patched.txt`). Ran the patch's `make_wide_pad.py` on my 75 um
  views and XORed against my `_w4_4`: its build loses ESD_MK (24/5, 2754 um2) and turns three 36/10 boxes into Metal2,
  because it strips GDS_* of the top cell; reported. Pushed `f007ef2`.
- 22:31 Coordinator, owner: keep the one-sided commits (d1c6569 stays; nothing was reverted or rewritten) and keep the
  one-sided option in `make_pad_layouts.py`; the symmetric pair is the default. Restored the d1c6569 code as
  `--wide-onesided n10[,n5]` (cell `<pad>_w`); `--wide` takes `n` or `lo,hi`. Flat XOR: `--wide 4` = committed
  `_w4_4`, `--wide-onesided 5` = d1c6569's `_w`, both pads, identical. Pushed `8484f13`, reported.
- 2 Dec 14:41 Coordinator, owner request: short analysis of the stock `gf180mcu_ocd_io__asig_5p0` as the slot 16 pads
  (no custom/wide pads; amplifiers move into the slot). PDK netlist (`gf180mcu_ocd_io.spice:2-10`): D1 DVSS-DVDD,
  D2 DVSS-pin, D3 pin-DVDD (4 x 3x50 um each), XC1 36 x 15x15 um MOS cap; no series R, no CDM cell, no clamp.
  The cap model does not load alone in ngspice (`unknown parameter (e9)`), so the deck (`tb_asig5p0_pin.spice`)
  keeps the three diodes: leakage at 125 C, DVDD 5.5 V: -41 / +53 / +93 pA at 0 / 2.75 / 5.5 V; C 0.79 / 0.81 pF at
  27 / 125 C (`outputs/tb_asig5p0_pin.txt`). With `docs/PAD_STRUCTURES.md` (wiring C, range, harness rules) and
  OCD `analog.rst` (CDM R > 50 Ohm poly, diode perimeter > 25 um): input needs series poly R + CDM diodes at the
  pair (comp018green_esd_cdm meets it), output relies on _dss drains. Written as
  `docs/migration/g1-pad-devices/ASIG5P0_ANALYSIS.md`, pushed `37c03f6`, sent to the coordinator.
- 3 Dec 02:17 Coordinator: which latch-up rules apply to the pad devices (l2-input-pad got LU.3 21.02 / LU.4 22.66 um
  on the gutted pad with l2-slot's `lu_check.py`), does stock `asig_5p0` meet them, does the gutted pad. Sparse clone of
  `google/gf180mcu-pdk` `de3240d` design manual (scratchpad): DRM 14.3 / 14.3.2 assign forward-biasable, pad-connected
  diffusions (Latchup_MK) to the I/O rules IO.1-IO.4. `lu_check.py` on stock cells: `in_c` 21.02 / 22.66 and `bi_24t`
  20.55 / 28.09, identical to the gutted pads; `asig_5p0` 9.64 / 1.02 (`outputs/latchup/lu_core.md`); worst points
  mid-finger in the Latchup_MK output arrays (`lu_where_and_rings.txt`). New `io_check.py` (pad net by L2N from the
  bond pad, per-piece ring enclosure, bbox spacing, width checks): `asig_5p0` meets IO.1-IO.4 (no Latchup_MK);
  gutted pads meet IO.1/IO.3 and IO.2/IO.4 for the output blocks; CDM block diode rings 1.95 um (IO.2/IO.4 recommend
  2 um). First version required one ring around all pieces and missed the per-stripe holes of asig_5p0; fixed.
  Note `docs/migration/g1-pad-devices/LATCHUP_PADS.md`, pushed `2dcde13`, reported.
- 3 Dec 04:13 Coordinator: rename every cdm_right cell whose content differs from the default pad to `<name>_cdmr`
  (l2-input-pad had listed four: top, base, comp018green_esd_cdm, comp018green_out_paddrv_4T_PMOS_GROUP). New
  `scripts/rename_variant_cells.py` (bottom-up, own shapes/texts per layer + instances). First run flagged eight cells
  because `str(CellInstArray)` carries the cell index ("#n"), which differs between files; compared transformation and
  array instead. Then only top and base cell differ per pad; all PDK-named cells equal the default's and the PDK
  library's. l2-input-pad's GDS: its `_cdmr` copies of the two PDK cells equal the PDK cells; its
  `comp018green_out_paddrv_16T` keeps the PDK name but places `PMOS_GROUP_cdmr` (a collision). Renamed files
  `layout/variants/cdm_right/<cell>_cdmr.gds.gz` (`outputs/cdmr_rename_*.txt`); flat XOR vs previous identical; four pads
  in one layout each XOR-identical to their file, old names corrupt the default (`outputs/cdmr_combined_check.txt`); LVS
  MATCH both modes, DRC PL.8 + DCF.1a (`outputs/cdmr_lvs_drc.txt`). A DRC temp-file `rm` with unguarded variables was
  blocked by the safety check; temp GDS went to the scratchpad instead. Pushed `31a2a1c5`, reported.
- 3 Dec 04:24 Coordinator: `31a2a1c5` accepted (migration `8e6ad16d`; its rerun: flat XOR 0 vs `0615202e`, combined-layout round trip XOR 0); l2-input-pad finding passed on. Standing by.
- 3 Dec 05:45 Coordinator (information request, answer only): l2-output-pad's 8 floating Metal2 islands in
  `gf180_cm_io__asig_out_wr4_4` (36/10 boxes, y 348.795-349.76). They are the digital-pin boxes of the stock source
  pads (bi_24t: CS PU PD IE SL A OE Y; in_c: PU PD Y), in the top cell; gut_pad.py removed the 36/0 stubs and the pin
  texts but left the boxes (0 % 36/0 under them, no text; 100 % with text in the stock cells). Present in every form of
  both pads (default, w4_4, cdmr, wr4_4, harness views). Not from asig_5p0 (its own 8 boxes are elsewhere).
  `outputs/orphan_m2pin_boxes.txt`. Replied with cell names and coordinates; offered a prune step, no change made.
- 3 Dec 05:47 Coordinator: prepare the fix. `make_pad_layouts.py` step 3 `drop_orphan_pin_boxes()` (top-cell 36/10
  boxes with no 36/0 under them). Baseline first: unchanged script rebuilt all six committed forms XOR-identical
  (`outputs/orphan_fix/build_all.sh`); l2's `make_pad_lohi.py` / `make_pad_wr.py` (archive branch, unchanged, in a
  scratch mirror of the tree) rebuilt the archived `_wr4_4` XOR-identical. After the change: per-layer XOR old vs new for
  all eight forms, only 36/10, 3 boxes per input form and 8 per output form, all removed (`xor_table.txt`); 16 LVS runs
  MATCH, tracked reports byte-identical (`lvs_all.txt`). Harness views (h-harness) and l2's `_wr4_4` not touched.
  Pushed `36276de7`, reported.
- 3 Dec 05:51 Coordinator: `36276de7` accepted and merged (migration `60643a0c`); its rerun XOR 0 against the commit, only the 3 / 8 boxes against migration. No further action.
- 3 Dec 09:49 Coordinator: harness views (`harness/gf180_cm_io`, my `make_harness_views.py`) still carried the orphan
  boxes (h-harness's finding). Fast-forwarded my branch to migration `a1e5727e`, regenerated. XOR old vs new per cell:
  only 36/10, 3 boxes (1.305 um2) per input pad, 8 (2.934 um2) per output pad, removed; labels identical; LEF Metal2 OBS
  strips at the core edge now end at 348.39; mag: box rects gone, core-pin port indices shifted (count unchanged);
  base cells, replica block, spice, verilog byte-identical; round trip identical; harness LVS (plain) MATCH, reports
  unchanged (`outputs/harness_regen/`). Pushed `aaab30c9`, reported.
- 3 Dec 09:53 Coordinator: `aaab30c9` accepted and merged (migration `4fab7e04`, record `7d6f4632`); its rerun: lef/mag/spice/verilog identical, gds XOR 0 against the commit. Standing by.
- 3 Dec 10:53 Coordinator (owner decision): label the body pins of R1..R4 in `gf180_cm_io__asig_in.sch` DVDD (the owner's
  hand edit `e218eb73` had dropped labels l83 l86 l89 l92). Fast-forwarded locally to migration `d6938eca`, located the
  resistors (2600, -540..-360, rot 3 flip 1) and the symbol's body pin B (-20, 0). Then the coordinator CANCELLED the task
  (the owner fixes the sheet himself). Nothing edited, committed or pushed; remote branch stays `aaab30c9`. Standing by.
- 4 Dec 16:09 Coordinator, owner's request: export the running log and the chat log through now. Chat log
  `sudelbuecher/chatlog/2026-12-01_opus_migration_g1-pad-devices.md` exported with `export_chatlog.py` (reasoning trace
  excluded by the script), then redacted with a scratch filter: the header no longer names a model; model names and
  identifiers in the body (commit attribution lines and the export command quoted in shell blocks) replaced by `[model]` /
  `[model id]`; e-mail addresses other than the generic noreply address replaced by `[address]`; the log's own file
  name, which follows the agreed naming, kept. README entry updated. This entry closes the running log through now.
- 4 Dec 16:12 Coordinator, owner's correction: leave the owner's e-mail address in the chat log; model identifiers stay
  redacted. The address filter had matched only two fragments inside one of my own quoted check commands (no full
  address was in the export). Address rules dropped from the filter; chat log re-exported through now with model
  redaction only; README entry corrected.
- 4 Dec 16:43 Coordinator: task V row 8 (`docs/launch/V_gaps_TASK.md`, migration `bbf79174`), ESD of the two delivered
  pads, HBM and CDM transient as CACE decks with xschem testbench schematics, schematic and extracted views; peak gate
  voltages against the PDK ratings with document and section; state what the models cannot show. Ratings from the
  foundry DRM (14.1.2, 14.1.4.2, 14.4, 14.5.5-14.5.8) and the OCD library targets. Deck infrastructure
  (`scripts/esd/`: probes, PDK dvss clamp with folded `m`, linear MOS-cap stand-ins, pexc preparation, collector;
  `templates_esd/` sheets; `<pad>_esd.yaml` for both pads) pushed `b846ceee`. Extracted views: the C-only netlists of
  l2-input-pad `7eb2bd88` and l2-output-pad `f77f6191` (the full-RC extraction joins DVSS and VSS).
- 4 Dec 17:06 Coordinator, owner: hold the full deck, a representative subset (a few dozen cases), case list first, then
  run in the background and report once. Case list sent: per pad HBM +-2 kV pad to DVSS / DVDD / VSS and CDM +-500 V;
  typical on schematic and pexc, ss / res_ff / 125 C on schematic; 24 cases per pad.
- 4 Dec 17:52-18:19 Both decks run parameter by parameter with a 300 s ngspice limit (`outputs/esd_v8/run_summary.txt`,
  `watchdog.txt`: six transients stopped by the limit). Input pad 24 cases, 18 complete (`c64949e0`); output pad 24
  cases, 15 complete. Against the ratings (6 V DC oxide rating as the limit, none exists for ns pulses): input 12 pass,
  6 fail, 6 stopped; output 12 pass, 3 fail, 9 stopped (`outputs/esd_v8/*_esd_summary.md`). Worst: input pad CDM -500 V
  at ss / res_ff / 125 C, input pair oxide 11.78 V; output pad HBM +2 kV pad-VSS at that corner, 6.05 V circuit oxide,
  6.68 V output fingers; no output pad CDM case completed.
- 4 Dec 18:24 The run script with the limit committed (`scripts/esd/run_esd_deck.sh`); the collector keeps the latest
  run per parameter. Check: a rerun of `hbm_dvss` on the input pad reproduced its data lines and device tables
  identically (only `simpath` in `conditions.yaml` changed). Output pad results, report `ESD_V8.md` and the SUMMARY row
  pushed `a92a9cc5`; reported to the coordinator once (commit, rerun command, table, open items, "representative
  subset, owner 4 Dec"). Chat log re-exported through now (model redaction only).
- 4 Dec 18:24 Coordinator: rerunning both decks with `run_esd_deck.sh` in a clean worktree at `a92a9cc5`; asked me not
  to push to the branch until it confirms. Nothing pushed to `claude/g1-pad-devices` since.
- 4 Dec 18:50 Coordinator: row 8 accepted; its clean rerun reproduced every `.data`, `_devices.csv` and `summary.md`
  byte for byte; merged into migration `8ea78513` (record `607a3a24`). CDM closure (a snapback-capable clamp model) stays
  an open proposal, not to be started unless asked. Chat log re-exported through now (model redaction only).
- 4 Dec 18:52 Replied to the coordinator: chat log at `90acb8f4`, nothing pushed to `claude/g1-pad-devices` after
  `a92a9cc5`, standing by. No further requests reached this session until 14 Dec; no work done in between.
- 14 Dec 18:42 Coordinator, owner's request: the slot 16 hand-over to Tim has happened (`tatzelbrumm/gf180_cm_slot16`
  main `d5da800`, built from `migration` `60a0245f`); freeze every agent's state and log and chat-log its activities.
  Manifest: `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md` (`sudel_buecher` `bf075245`). Checked
  read-only: `handover/slot16-d5da800/g1-pad-devices` and `claude/g1-pad-devices` both point at `a92a9cc5`
  (committed 2026-12-04 17:23:15 UTC); `a92a9cc5` is an ancestor of `migration` `60a0245f` (merged as `8ea78513`).
  No design work, no new runs. This RUNLOG brought up to date; chat log re-exported in full with `export_chatlog.py`
  (reasoning trace excluded by the exporter), then redacted with `tools/redact_chatlog.py` (the same filter as the
  4 Dec exports: no model named in the header, model names and identifiers in the body replaced by `[model]` /
  `[model id]`, the log's own file name kept, e-mail addresses left as they are, owner's decision of 4 Dec). This
  session ran no subagents, so there are no subagent transcripts. `chatlog/README.md` not edited (coordinator's index).
- Frozen at handover/slot16-d5da800/g1-pad-devices.

