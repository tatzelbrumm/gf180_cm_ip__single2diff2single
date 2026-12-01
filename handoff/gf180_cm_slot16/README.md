# gf180_cm_slot16: Chipalooza #3 delivery package for slot 16 (PRELIMINARY: no slot circuit yet)

Built in `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/h-harness`, folder `handoff/gf180_cm_slot16/`,
by `scripts/harness/build_handoff.py` (session `h-harness` of the gf180mcuD migration). It has the layout of the
delivery repository `tatzelbrumm/gf180_cm_slot16` and replaces its content when the owner copies it there. Nothing
here has been pushed to that repository or to the harness.

**State (2026-12-01):** the two custom pads are the **gutted** GF180 pads (protection, output devices, replica legs
in the output pad); their core-side pins do not connect to anything inside the pads yet, and the output transistor
gates are open. The slot layout is still the art slot (63 pins, two art cells) without a circuit: the slot circuits
are laid out by the integration session `l2-slot`, which had not started. Not for tapeout as it is.

## What the harness reads

- `final/gds/slot_16.gds`: the slot layout, top cell `slot_16`, 1274.27 x 412.71 um. `scripts/get_project_gds.sh`
  looks in `final/gds/`, then `gds/`, then anywhere; more than one `slot_16.gds` / `.gds.gz` is an error.
- `pads/<pad>/<pad>.gds.gz` (required), `.lef`, `.spice`: the custom pad views, where `scripts/setup_custom.sh` looks
  for them (`final/<view>/`, `<view>/`, `pads/<pad name>/`). `pads/pads.txt`: per pad, the `config.txt` position it
  takes and its core-side pins in order.
- **Also needed in the harness, not in this package:** the folder `custom_pads/gf180_cm_io/` of the harness fork
  (`gds/ mag/ lef/ spice/ verilog/`) must be replaced by `macros/gf180_cm_io/harness/gf180_cm_io/` of the design
  repository (branch `claude/h-harness` or later `migration`): `scripts/parse_config.py` takes the pin lists from its
  `verilog/`, `make padframe` places the pads from its `mag/`. The views there and the files here are made from the
  same GDS (XOR 0, below). Those `.mag` views carry the core-side pins as rectangle labels; with point labels
  `make padframe` drops all 13 slot 16 pins from `slot16_wrapper` (found and fixed in this session, commit `aeab8ef`).

`config.txt` lines for slot 16 (unchanged):

```
s16_source:  https://github.com/tatzelbrumm/gf180_cm_slot16
s16_an[0]:   gf180_cm_io__asig_in   s16_an_0
s16_an[1]:   gf180_cm_io__asig_out  s16_an_1
```

## Files and provenance

`PROVENANCE.json` has the same in full (git blob of each source, the checks below as run at build time). The table is
written by `scripts/harness/make_readme_table.py`.

<!-- PROVENANCE BEGIN -->
| file here | sha256 (of the file here) | made from (repository @ commit, path) | how |
|---|---|---|---|
| `final/gds/slot_16.gds` | `fd2faa82e1756649dea371d83730ab52364ce8569015558f4a7af319d3bbc334` | `tatzelbrumm/gf180_cm_slot16` @ `0033b25`, `final/gds/slot_16.gds` | byte copy |
| `pads/gf180_cm_io__asig_in/gf180_cm_io__asig_in.gds.gz` | `91855ae4b9bee0f25a92281040238390db50dcd14828aa2fcb8663e3b4343019` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/gds/gf180_cm_io__asig_in.gds` | gzip -9, mtime 0, no name |
| `pads/gf180_cm_io__asig_in/gf180_cm_io__asig_in.lef` | `a2468dda6a5ab6b5e960c38f60eed32114d38de4ea9753b8f4c033ffbe14e316` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/lef/gf180_cm_io__asig_in.lef` | byte copy |
| `pads/gf180_cm_io__asig_in/gf180_cm_io__asig_in.spice` | `a3873ea5dc307cb0e1d2ac9b374398708af55b5133a078afc751181bf7ee324a` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/spice/gf180_cm_io.spice` | header comment lines + .subckt gf180_cm_io__asig_in block |
| `pads/gf180_cm_io__asig_out/gf180_cm_io__asig_out.gds.gz` | `b61290f3a6f147311db601bca827e82f96aaf9b7c0c8a7218e70e0f4fda00d19` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/gds/gf180_cm_io__asig_out.gds` | gzip -9, mtime 0, no name |
| `pads/gf180_cm_io__asig_out/gf180_cm_io__asig_out.lef` | `4c837d861e359aae742791210d1b42cca1531491dc48ea429338a9bf53cd8c1a` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/lef/gf180_cm_io__asig_out.lef` | byte copy |
| `pads/gf180_cm_io__asig_out/gf180_cm_io__asig_out.spice` | `edc795c3fda8494ae1f780981412d2ac7202345dece33ef7dc4e205f9d14032e` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/spice/gf180_cm_io.spice` | header comment lines + .subckt gf180_cm_io__asig_out block |
| `pads/pads.txt` | `0246fd940f228c558d4a30d8ee56ff71072e09ea0a5a33840dde3cc57568b327` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `b288e39`, `macros/gf180_cm_io/harness/gf180_cm_io/verilog/gf180_cm_io.v` | port order of the verilog modules, checked against .spice and .lef |
<!-- PROVENANCE END -->

`LICENSE` is not made here; the delivery repository keeps its own (identical to `LICENSE` of the design repository,
`cmp`, 2026-12-01).

## What is verified (2026-12-01; command and output named in `docs/migration/h-harness/SUMMARY.md`)

| Check | Result |
| --- | --- |
| `check_slot16.py` on `final/gds/slot_16.gds` against the art slot of `tatzelbrumm/gf180_cm_slot16` @ `0033b25` | top cell `slot_16`, outline 1274.27 x 412.71 um, 63 labels identical, both art cells unchanged (XOR 0, same position), whole file XOR 0 against the source |
| `check_slot16.py` negative tests (synthetic blocks) | Metal5 under `papst_text`, circuit Metal4 under `papst_text`, a shape in the `aloisius_art` box, a block outside the outline: each FAIL; Metal4 of role `shield` under `papst_text`: PASS; circuit Metal3 under the art and circuit Metal4 outside it: WARN |
| pads: core-side pin order | `.spice` port order = verilog module = LEF pins along the core edge, both pads |
| harness `make padframe wrappers` with these pad views (fork `custom_padframe` @ `c66d733`, scratch clone) | `slot16_wrapper` has 63 labels, identical (name, layer, position) to those of `final/gds/slot_16.gds` |
| harness `make projects SLOTS=16` + `make setup-custom` with this package as `s16_source` | `setup-custom` finds GDS, LEF and SPICE of both pads under `pads/<pad>/`; its only error is the known one for the PDK pad `gf180mcu_ocd_io__asig_5p0` |
| `make projects-gds SLOTS=16`, `make gds-prefill`, `make gds-final` | `slot_16` found at `final/gds/slot_16.gds`, placed once at (375.76, 1755.65) um; in the pre-fill and the final chip GDS the cell `slot_16` and both pad cells are identical to the files here (flat XOR 0); no fill inside the `aloisius_art` box; 5 COMP dummy squares inside the `papst_text` box, all in the 20 um gap between its two NDMY tiles |
| fork's `pad_edge_check.py --pins` on `pads/*/*.gds.gz` | `EDGE_SUMMARY ok`, both pads (the Metal2 VSS rail warnings are those of the PDK pads) |
| fork's `pad_abutment_check_custom.tcl` | `CUSTOM_OK` both pads; `custom_bad 3`: the script also takes the three sub-cell views (base cells, replica block) for pads |
| pad-frame extraction and LVS (`make extract-padframe lvs-padframe`) | top level as with the placeholder pads ("Netlists do not match", the same `vdd3v3` / `vss3v3` nets, not at slot 16); **the two gutted pad cells do not match at cell level**: their DVDD / DVSS / VDD rail bands are separate pieces inside the pad (`DVDD_uq*` ...), joined only through the neighbouring pads; netgen flattens them and the top level is unchanged |
| Magic/netgen LVS of the pad GDS against the pad `.spice` | match, both pads (session `g1-pad-devices`, rerun by the coordinator, `docs/migration/coordinator/ACCEPTANCE.md`) |
| KLayout PDK DRC of the pad GDS | only `PL.8` and `DCF.1a` (die coverage), both pads (same source) |

## What is not verified

- Any slot circuit: there is none yet. Full-chip DRC (`make drc-final`, about 5 hours) and the chip LVS were not run.
- The pads as circuits: the pad amplifiers are not in the pads; the pins are open. Fill and DRC of the whole slot
  with circuits under the art.
- `make setup-custom` as a whole: it still exits 1 for every `config.txt` (it counts the PDK pad
  `gf180mcu_ocd_io__asig_5p0` as custom; fork `handoff/CHANGES_FOR_TIM.md` section 6, item 7).

## Operating limits for the harness owner

See `docs/OPERATING_LIMITS.md` of the design repository (same branch); the summary:

- Pad ring `DVDD`/`DVSS`: 3.0 to 5.5 V (nominal 5.0 V, may be run at 3.3 V). Pad `VDD`/`VSS`: 3.3 V. Slot: `vdd_5v0`
  (the ring behind the slot's power gate) for all analog, `vdd_3v3` for logic; digital levels 3.3 V.
- Pad pins `s16_an[0]`, `s16_an[1]`: keep them within the ring (DVSS - 0.3 V to DVDD + 0.3 V). Driven 0.5 V outside,
  the output pad draws 0.10 mA (below DVSS) and 4.8 uA (above a 5.5 V ring); 1.0 V outside, 114 mA / 163 mA (typical,
  27 C, devices of the gutted pad only). With the ring unpowered, a driven pad back-powers `DVDD` through the
  output PMOS drain diodes.
- Slot 16 pins: `en_3v3` / `en_3v3_b` 3.3 V logic; the analog bias nets carry gate voltages and 5 uA currents and
  must not be driven from outside except through `analog_bus2/3` in the external-bias mode.
