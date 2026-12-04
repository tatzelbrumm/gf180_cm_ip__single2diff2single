# SUMMARY g1-pad-devices

Branch `claude/g1-pad-devices` of `tatzelbrumm/gf180_cm_ip__single2diff2single`; all deliverables in
`macros/gf180_cm_io/` (start with its `README.md`). Run log and cited tool outputs: `sudelbuecher/logs/migration/g1-pad-devices/`
on branch `sudel_buecher`. Marks: [V] verified by the named output, [I] inferred, [U] unverified.

## Assumptions and departures (read first)

- **Replica legs:** NMOS leg 1 (fingers of `ng2`, `ng3`) and PMOS leg 2 (fingers of `pg3`), diode-connected, the default
  of the PCell README (`esd_outdrv` `n_replica=1`, `p_replica=2`, `diode` on). Chosen because both are middle legs and
  the PMOS replica sits on one wide stub in the middle of the pad. **Finding:** no gate stub is shared between legs
  (`pg0 pg3 pg4 pg7` are the two fingers of one leg each, `pg1+pg2` and `pg5+pg6` the two stubs of one leg each), so
  any leg can be a replica; the layout sessions may pick others with `make_pad_layouts.py <n> <p>` and
  `make_pad_views.py` (edit `CELLS`). Output stage 222 um NMOS / 600 um PMOS, replicas 74 / 120 um (3 : 1, 5 : 1).
- **Pad layouts delivered in this folder** (`layout/*.gds.gz`) differ from the gutted GDS of `layout/klayout/custom_pads/`
  by: stub labels moved from the base cell to the pad's top cell (else they are no pins after flattening), cells left
  over from gutting deleted, and in the output pad the replica block. Stored gzipped (the template keeps `.gds`).
- **LVS script:** `scripts/lvs_magic.sh` runs the `sak-lvs.sh` steps (`FLOW.md` section 4) with two changes, both
  needed for these cells: `extract unique notopports` (the DVDD/DVSS rail bands are separate pieces inside one pad,
  joined by the ring outside; by default Magic renames them `DVDD_uq0`...; the PDK pad netlist declares them `.GLOBAL`
  for the same reason), and netgen without parallel merging of `*_dss` devices (`scripts/netgen_setup_pads.tcl`: the
  library draws the two fingers of a leg mirrored, and the merged device keeps one finger's `s_sab`/`d_sab`, a false
  property error; both netlists have one line per finger, so per-finger comparison is the stricter check).
- **Reference netlists** carry the drawn drain/source areas per finger (drain on PAD 152 / 187 um2 for 24T N / P, 156 /
  124 um2 for 16T); the PDK pad netlist's formula values (0.18 um diffusion) are about 20 x smaller [V]
  (`scripts/kl_extract_pad.py --fingers`). Netgen ignores these parameters; they matter for simulation of the pad
  capacitance.
- **xschem sheets** are label drafts (every terminal on a stub with a label), not the hand-drawn style.
- **Harness views** need the uncompressed `gds/<cell>.gds` next to `mag/` (relative `GDS_FILE`); with a `.gds.gz` Magic
  writes our cells from the `.mag` geometry and loses `ESD_MK` [V] (XOR). 19 MB in the repository.
- **Container:** Magic, netgen and xschem could not start until `scripts/env/repair_setup.sh` (from `migration`) was run.
  The early results made without them (`check_sch.py`, `compare_kl_extraction.py`) are kept as cross-checks only.
- No Makefile was made for this macro (see open problems).

## Added on the coordinator's request: block moved to the right edge (variant, not the default)

`macros/gf180_cm_io/layout/variants/cdm_right/` (`scripts/move_cdm.py ... 19.6`): resistor-and-diode block moved 19.6 um
to the right (only a horizontal move keeps its taps on the right rails), its base-cell wiring and Via2 taps with it,
PAD strap rerouted on Metal2 (jog at y 210.1-212.1). Free device rectangle **37.25 x 137.0 um** (x 2.5-39.75, y
209.75-346.75, 2 um margins) in both pads [V]. Checks [V]: Magic/netgen LVS match (both pads), KLayout DRC only `PL.8`
and `DCF.1a`, `gut_pad.py` contact check identical for every named net. `pmos_unit_array4` (38.4 um) fits only with
about 1.5 um side spacing; `pmos_unit_array6` (52.3 um) cannot fit beside the block in any horizontal position.
Details: `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md` section 6.
2026-12-03: the variant's top and base cells (the only cells that differ from the default pad) renamed `<name>_cdmr`,
files `layout/variants/cdm_right/<cell>_cdmr.gds.gz`, so both pad forms can share one chip GDS (`scripts/rename_variant_cells.py`;
geometry identical, LVS and DRC rerun).
2026-12-03: the digital-pin 36/10 boxes that gutting left in the top cells (3 in the input pad, 8 in the output pad;
Magic reads them as floating Metal2) are deleted by `make_pad_layouts.py` step 3, in every form; XOR: only these boxes
differ; LVS unchanged (`docs/ROOM_AND_LAYERS.md` section 9).

## Added: rail straps (harness pad-frame LVS)

Inside the gutted pads DVDD was 4 nets, DVSS 3, VDD 2 (gutting removed what joined the bands); the harness's plain
extraction gave `DVDD_uq*` etc. Three Metal2 straps with Via2 now join each supply's bands, in the default layouts, the
`cdm_right` variant and the harness views (`docs/ROOM_AND_LAYERS.md` section 7). [V]: one net per supply in all four
layouts; Magic/netgen LVS match with and without `extract unique notopports` (plain extraction: one port per supply;
the old layout gives DVDD x4, DVSS x3, VDD x2); KLayout DRC `PL.8` + `DCF.1a` only; contact check identical. My LVS
script's `notopports` is therefore no longer needed for these pads (kept as the default, `NOTOPPORTS=0` for plain).

## Added: wide pads (COMMON_RULES "Wide pads", symmetric)

`make_pad_layouts.py --wide n`: n whole rails-only fill10 stripes on each side, the 75 um pad unchanged and centred;
n = 4: `macros/gf180_cm_io/layout/<pad>_w4_4.gds.gz`, 155 x 350 um, abutment -40 0 115 350 (the construction and names of
the harness patch's `make_wide_pad.py`). Two device strips of 35.75 x 282 um (10082 um2 each). [V]: rails XOR 0
against the PDK stripe; one net per supply; LVS match (both extraction modes); DRC only coverage rules; contact check
identical 75/155 um; harness views with the `_w4_4` cells, round trip identical; the patched harness checks pass. The
one-sided build of `d1c6569` (crossed with the owner's correction) is removed. Finding for the harness patch:
`make_wide_pad.py` drops `GDS_FILE` of the pad's top cell, which loses `ESD_MK` (`docs/ROOM_AND_LAYERS.md` section 8).

## Acceptance checks of the task file

| Check | Command | Output file (branch `claude/g1-pad-devices`) | Result |
| --- | --- | --- | --- |
| netgen reports a match for `gf180_cm_io__asig_in` against item 1 | `scripts/lvs_magic.sh layout/gf180_cm_io__asig_in.gds.gz gf180_cm_io__asig_in netlist/schematic/gf180_cm_io__asig_in.spice gf180_cm_io__asig_in verification/lvs/gf180_cm_io__asig_in.magic.lvs` | `macros/gf180_cm_io/verification/lvs/gf180_cm_io__asig_in.magic.lvs/gf180_cm_io__asig_in.lvs.out` | **pass**: "Circuits match uniquely", "Cell pin lists are equivalent", no property errors; 20 FET fingers, 4 resistors, 4 diodes, 22 pins [V] |
| the same for the output pad with replica legs | same, `asig_out` | `.../gf180_cm_io__asig_out.magic.lvs/gf180_cm_io__asig_out.lvs.out` | **pass** [V]; pins include `nrep`, `prep`; DVSS and VSS separate |
| the same for the plain gutted output pad | same, layout from `make_pad_layouts.py` without replica arguments, netlist `asig_out_norep` | `.../gf180_cm_io__asig_out_norep.magic.lvs/gf180_cm_io__asig_out.lvs.out` | **pass** [V] |
| LVS against the xschem netlists of the sheets (template path) | xschem batch netlist (`magic-lvs-netlist` recipe) -> `netlist/schematic/<cell>_magic.spice`, then `lvs_magic.sh` | `.../<cell>.sch.magic.lvs/*.lvs.out` | **pass**, all three [V] |
| negative test | replica layout against `asig_out_norep.spice` | run log 15:37 | mismatch, as required [V] |
| item 4 table agrees with the gut reports | `python3 -I scripts/free_zone.py <gutted gds.gz> <top> <gut_report.json> <base y> docs/free_zone_<cell>` | `macros/gf180_cm_io/docs/free_zone_asig_in.md`, `free_zone_asig_out_norep.md` | **pass**: 17 of 17 stubs per pad, extent and label position within 6 nm [V] |
| KLayout DRC of anything drawn: no rule beyond die coverage | `klayout -b -r $PDK_ROOT/gf180mcuD/libs.tech/klayout/tech/drc/gf180mcu.drc -rd input=<cell>.gds -rd topcell=<cell> -rd report=<cell>.klayout.lyrdb -rd variant=gf180mcuD -rd run_mode=deep` | `macros/gf180_cm_io/verification/drc/{,harness_}<cell>.klayout.lyrdb` | **pass**: `PL.8` 1 and `DCF.1a` 1 on all four (both delivered pads, both harness views); the unmodified gutted output pad shows the same two [V] |

Further checks: harness views round trip (Magic writes the GDS from the `.mag` views, flat XOR against `gds/`: identical),
LVS of the harness GDS against the harness spice view (match), the fork's `pad_edge_check.py` (ok) and
`pad_abutment_check_custom.tcl` (`CUSTOM_OK` for both pads), all in `macros/gf180_cm_io/harness/README.md` [V].

## The three first criteria (for these cells)

These cells hold only the pad library's devices; the circuits around them are the output and input pad sessions'.

1. **Headroom at 3.0 V:** the diode-connected replicas at 100 uA, typical, 27 C: V_GS(NMOS replica, 2 x 37/0.8)
   0.842 V, V_SG(PMOS replica, 2 x 60/0.7) 1.048 V [V] (`testbenches/spice/tb_op_gutted_pads.spice`, output
   `outputs/tb_op_gutted_pads.txt` in the run log folder). Together 1.89 V of a 3.0 V ring, leaving about 1.1 V for
   the class-AB control between the two gates [I]. Only the typical corner at 27 C was simulated.
2. **Voltages at 5.5 V:** output fingers between PAD and the ring: V_DS up to 5.5 V, V_GS up to 5.5 V when the gates
   are driven between DVSS and DVDD [I]. They are the foundry's pad devices at L 0.8 / 1.15 um (NMOS) and 0.7 um
   (PMOS), drawn for the 5 V ring [I]. With the pad inside the rails the pad current is leakage only (powered at
   5.5 V, outputs off, pad 0 to 5.5 V: below 6 nA, almost all of it the 1 GOhm test load on `ana`) [V]
   (`tb_pad_outside_rails.spice`).
3. **Pad outside the rails, ring unpowered** (output pad, outputs off, typical) [V]:
   - ring at 5.5 V, pad driven by an ideal source: 0.10 mA at -0.5 V, 114 mA at -1.0 V (`ana` -0.85 V); 4.8 uA at
     6.0 V, 163 mA at 6.5 V (`ana` 6.34 V) (`outputs/tb_pad_outside_rails.txt`);
   - ring tied to 0 V, pad driven through 1 kOhm: the pad is clamped at 0.70 / 0.74 / 0.76 V for 1.65 / 3.3 / 4.95 V
     drive, 0.95 / 2.56 / 4.19 mA (`outputs/tb_pad_unpowered.txt`);
   - ring floating (1 MOhm to ground): the pad back-powers DVDD to 1.19 / 2.81 / 4.45 V through the PMOS drain
     junctions (`outputs/tb_pad_unpowered_float.txt`).
   With the gates open (as in these cells alone) the output fingers are not controlled; the pad circuits must drive or
   tie every gate stub.

## Added: task V row 8, ESD of the delivered pads (representative subset, owner 4 Dec)

CACE decks `macros/<pad>/verification/cace/<pad>_esd.yaml` with xschem testbench schematics (`templates_esd/`), HBM
(+-2 kV, 100 pF / 1.5 kOhm) and CDM (+-500 V, field-induced, 60 Ohm / 6 nH) on the two delivered pads, the pad
library's protection devices and the PDK `dvss` pad clamp. **Representative subset, owner 4 Dec:** 24 cases per pad;
pad to DVSS, DVDD and VSS; typical corner on the schematic and the C-only extracted view (`pexc`), the clamp's worst
corner (ss / res_ff / 125 C) on the schematic. Pass = completed and within the PDK ratings, the 6 V DC oxide rating
(DRM 14.1.4.2) taken as the limit, since there is none for ns pulses. Report, ratings with sources and what the models
cannot show (snapback, thermal failure, oxide breakdown): `docs/migration/g1-pad-devices/ESD_V8.md`.

| Deck | Views | Cases | pass / fail / stopped | Worst completed case (conditions) | Results [V] |
| --- | --- | ---: | --- | --- | --- |
| `gf180mcu_IOPadSingle2Diff_esd` | schematic, pexc | 24 | 12 / 6 / 6 | CDM -500 V, schematic, ss / res_ff / 125 C: input pair `xa1.xma` oxide **11.78 V**, pad 14.96 V; HBM +2 kV pad-DVSS, same corner: **6.60 V** | `macros/gf180mcu_IOPadSingle2Diff/verification/cace/results/gf180mcu_IOPadSingle2Diff_esd/summary.md` |
| `gf180mcu_IOPadDiff2Single_esd` | schematic, pexc | 24 | 12 / 3 / 9 | HBM +2 kV pad-VSS, schematic, ss / res_ff / 125 C: `xnca` oxide **6.05 V**, Miller C 6.07 V, output fingers 6.68 V; CDM: no case completed | `macros/gf180mcu_IOPadDiff2Single/verification/cace/results/gf180mcu_IOPadDiff2Single_esd/summary.md` |

The passes are the 12 typical-corner HBM cases of each pad (circuit oxide <= 5.47 V). Failures are failures: no
design file, layout or hand-off file was changed. Stopped = ngspice did not reach the stop time (a diode internal node,
or the 300 s limit of the run script); the stopped CDM cases of the output pad already exceed the ratings in their
partial data. Open: CDM of the output pad is not shown by this deck; closing CDM needs a clamp / snapback model that
ngspice integrates, or another simulator [I].

## Open problems

- **No Makefile** for `macros/gf180_cm_io` (template targets `magic-lvs` etc.); the commands are in the README and
  below. The template's `magic-lvs` would need `lvs_magic.sh` instead of `sak-lvs.sh` for these cells (reasons above).
- The fork's `pad_abutment_check_custom.tcl` takes every `.mag` in the views folder for a pad and reports the three
  sub-cell views as `CUSTOM_BAD`; either it skips cells without a Verilog module or the sub-cells move to a second
  folder on the search path. The fork itself was not changed.
- The replica's Metal1 drain plate lies under the pad's Metal2 (capacitance from PAD to `nrep`/`prep`, about 8 x 37 um
  and 6 x 60 um of overlap per the PCell README); not extracted here.
- The free zone is outside both ISOSUB regions; its substrate is tied by the VSS tap ring (core ground). Pad circuits
  meant to sit on DVSS need their own DVSS taps; how the harness LVS treats the two substrate nodes was not checked.
- Only typical / 27 C for the simulations of the three first criteria. ESD (task V row 8): see its section above; the PDK
  has no snapback model, so the ESD decks compare node voltages and current densities with the DRM's TLP data.

## Rerun everything

```
cd tatzelbrumm/gf180_cm_ip__single2diff2single   # branch claude/g1-pad-devices
bash scripts/env/repair_setup.sh                 # only if magic/netgen/xschem do not start
export USER=root PDK_ROOT=/foss/pdks PDK=gf180mcuD
cd macros/gf180_cm_io
python3 -I scripts/make_pad_views.py                           # netlists, sheets, symbols (item 1)
python3 -I scripts/make_pad_layouts.py ../../layout/klayout/custom_pads/gf180_cm_io__asig_in.gds.gz gf180_cm_io__asig_in layout/gf180_cm_io__asig_in.gds.gz
python3 -I scripts/make_pad_layouts.py ../../layout/klayout/custom_pads/gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out layout/gf180_cm_io__asig_out.gds.gz 1 2
python3 -I scripts/make_pad_layouts.py ../../layout/klayout/custom_pads/gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out /tmp_dir/gf180_cm_io__asig_out_norep.gds.gz
for c in gf180_cm_io__asig_in gf180_cm_io__asig_out; do
  scripts/lvs_magic.sh layout/$c.gds.gz $c netlist/schematic/$c.spice $c verification/lvs/$c.magic.lvs; done
scripts/lvs_magic.sh /tmp_dir/gf180_cm_io__asig_out_norep.gds.gz gf180_cm_io__asig_out netlist/schematic/gf180_cm_io__asig_out_norep.spice gf180_cm_io__asig_out_norep verification/lvs/gf180_cm_io__asig_out_norep.magic.lvs
for c in gf180_cm_io__asig_in gf180_cm_io__asig_out_norep gf180_cm_io__asig_out; do
  xschem -s -r -x -q --rcfile schematic/xschem/xschemrc --command "set spiceprefix 1; set lvs_netlist 0; set top_is_subckt 1; set lvs_ignore 1; set netlist_dir $PWD/netlist/schematic; xschem set netlist_name ${c}_magic.spice; xschem netlist" $PWD/schematic/xschem/$c.sch; done
python3 -I scripts/free_zone.py ../../layout/klayout/custom_pads/gf180_cm_io__asig_in.gds.gz gf180_cm_io__asig_in ../../layout/klayout/custom_pads/gf180_cm_io__asig_in.gut_report.json 62.0 docs/free_zone_asig_in
python3 -I scripts/free_zone.py ../../layout/klayout/custom_pads/gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out ../../layout/klayout/custom_pads/gf180_cm_io__asig_out.gut_report.json 61.91 docs/free_zone_asig_out_norep
gunzip -c layout/<cell>.gds.gz > /tmp_dir/<cell>.gds    # then the KLayout DRC command of the table above
python3 -I scripts/drc_summary.py verification/drc/*.lyrdb
python3 -I scripts/make_harness_views.py harness/gf180_cm_io /tmp_dir/roundtrip
python3 -I scripts/xor_gds.py harness/gf180_cm_io/gds/<cell>.gds /tmp_dir/roundtrip/roundtrip_<cell>.gds <cell>
(cd testbenches/spice && for t in tb_op_gutted_pads tb_pad_outside_rails tb_pad_unpowered tb_pad_unpowered_float; do ngspice -b $t.spice; done)
cd ../..
scripts/esd/run_esd_deck.sh gf180mcu_IOPadSingle2Diff      # task V row 8: ESD decks (about 40 min each with the 300 s limit)
scripts/esd/run_esd_deck.sh gf180mcu_IOPadDiff2Single
```

`/tmp_dir` stands for any scratch directory.

Commits: item 1 `92bbe8d`, item 4 `17af2bc`, items 2 and 3 `260830a`, item 5 `70fe67a` (`migration` 160eb85 merged in
`ab3c1f2`).
