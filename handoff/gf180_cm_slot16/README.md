# gf180_cm_slot16: Chipalooza #3 delivery package for slot 16

Built in `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/h-harness`, folder `handoff/gf180_cm_slot16/`,
by `scripts/harness/build_handoff.py` (session `h-harness` of the gf180mcuD migration). It has the layout of the
delivery repository `tatzelbrumm/gf180_cm_slot16` and replaces its content there (the owner pushes).

**State (2026-12-03, `migration` @ `ec6bbe15`):** the rebuilt slot 16:
`final/gds/slot_16.gds` is `macros/slot_16/layout/slot_16.gds` of the design repository (l2-slot `775ceee1`, merged
`a519931d`: re-routed on the compacted `s2d_slot`, Metal3 / Via2 kept off the frame's analog-pin strips, hierarchy after the sheets; no `papst_text` / `aloisius_art` art and no
Metal4 shield, owner 2026-12-03), byte for byte. Pads: `gf180mcu_IOPadSingle2Diff` (input, `s16_an[0]`) is the 75 x 350 um
pad part of the split (l2-input-pad `76aaa1ec`, `absorb=0`), seven core-edge pins `outn outp vref vbp vcm x y`; the slot
labels them on Metal2 at slot x 0.12 um, inside the 0.24 um overlap with the pad (Tim's pad frame does not strap custom
pad pins, harness run 8; the connection in a chip GDS is not checked yet);
`gf180mcu_IOPadDiff2Single` (output, `s16_an[1]`) is still the 155 x 350 um wide pad (`absorb=4`) on `migration`
(l2-output-pad `cfefa3e2`).

## What the harness reads

- `final/gds/slot_16.gds`: the slot layout, top cell `slot_16`, 1274.27 x 412.71 um (`scripts/get_project_gds.sh`).
- `pads/<pad>/<pad>.gds.gz` (required), `.lef`, `.spice`: the custom pad views where `scripts/setup_custom.sh` looks.
  `pads/pads.txt`: per pad the `config.txt` position, the `absorb` field and the core-side pins.
- **Needed in the harness, not in this package (the owner pushes):** the wide-pad support of the fork branch
  `wide-custom-pads-cm` (tested at `ba94c12`); its `custom_pads/gf180_cm_io/` with the views of both real pads
  (`macros/gf180mcu_IOPad*/harness/gf180_cm_io/` of the design repository: gds, mag, lef, verilog copied, the spice
  APPENDED to `spice/gf180_cm_io.spice`, the one file the harness LVS reads); the `config.txt` lines below; and, for
  `make extract-top`, `locking disable` in the Magic extraction scripts (fork branch `magic-extract-locking`).

`config.txt` lines for slot 16:

```
s16_source:  https://github.com/tatzelbrumm/gf180_cm_slot16
s16_an[0]:   gf180mcu_IOPadSingle2Diff   s16_an_0   absorb=4,4
s16_an[1]:   gf180mcu_IOPadDiff2Single   s16_an_1   absorb=4,4
```

## Files and provenance

`PROVENANCE.json` has the same in full (git blob of each source, the checks below as run at build time). The table is
written by `scripts/harness/make_readme_table.py`.

<!-- PROVENANCE BEGIN -->
| file here | sha256 (of the file here) | made from (repository @ commit, path) | how |
|---|---|---|---|
| `final/gds/slot_16.gds` | `61886f87a6a01705762d2a4ac928b52822eb2ab4597d11ddcd920d403c8123ce` | `tatzelbrumm/gf180_cm_ip__single2diff2single` @ `bf99ede`, `macros/slot_16/layout/slot_16.gds` | byte copy |
| `pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.gds.gz` | `08e398f21c7dcb3f585c0db3f8d155d492bf23b4497a8ef09b7c7b451473b141` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/gds/gf180mcu_IOPadDiff2Single.gds` | gzip -9, mtime 0, no name |
| `pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.lef` | `089b4dc042aaf8b98bfd417da3684458d5bb6fb34ed30e19c8cc9cfe8a7d61e3` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/lef/gf180mcu_IOPadDiff2Single.lef` | byte copy |
| `pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.spice` | `4c3952fe5e5dbbd47de615a8e4ae797211afbf54493289d91d4b2f4a81e6e5ca` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/spice/gf180mcu_IOPadDiff2Single.spice` | header comment lines + .subckt gf180mcu_IOPadDiff2Single block |
| `pads/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.gds.gz` | `4459e38d22cb1d689e034fa62183c34e104056ac08b25462449bbf3778c34c3e` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/gds/gf180mcu_IOPadSingle2Diff.gds` | gzip -9, mtime 0, no name |
| `pads/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.lef` | `325b7f5dcf2f3c2ea5c727848fd8402dd59b780a2a62b385dc67ca6cc5c9a8f5` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/lef/gf180mcu_IOPadSingle2Diff.lef` | byte copy |
| `pads/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.spice` | `50e179c7596fad9e0db6fbbe13dd939961ffbd0533b3dc5a7a3a4b497c010ff4` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/spice/gf180mcu_IOPadSingle2Diff.spice` | header comment lines + .subckt gf180mcu_IOPadSingle2Diff block |
| `pads/pads.txt` | `cc014f47cdab477b92d3a282b3f302ad153b21024be19b7158d4b40307d298d7` | `(no git)` @ ``, `/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/9375162e-822e-5066-9d01-e88999f3cd03/scratchpad/views9/views_both/verilog/gf180mcu_IOPadDiff2Single.v` | port order of the verilog modules, checked against .spice and .lef |
<!-- PROVENANCE END -->

`LICENSE` is not made here; the delivery repository keeps its own (identical to `LICENSE` of the design repository,
`cmp`, 2026-12-01).

## What is verified for this package (2026-12-03, no harness run yet)

| Check | Result |
| --- | --- |
| slot (`check_slot16.py`, run by `build_handoff.py`) | top cell `slot_16`, 1274.27 x 412.71 um; 63 labels = source; XOR 0 against the source slot; art and shield "absent, not checked" |
| pad views | Magic round trip XOR 0; no 36/10 boxes; Magic/netgen LVS of each view against its spice: Circuits match uniquely (output pad with the PDK standard-cell netlist) |
| pin names | all 7 input-pad pins and 6 output-pad pins have their `s16_an_<k>_<pin>` label in the slot; the 50 frame pins shared with Tim's 1 Dec wrapper have slot metal under the wrapper's label |

Quick harness test build (2026-12-03, Tim's 1 Dec harness, up to `gds-prefill`; `outputs/testbuild_912d235b/` on
`sudel_buecher`): pads placed without overlap, slot and pads XOR 0 in the chip, the input pad's 7 pins reach slot metal.
**But the frame's Metal3 strips for the analog pins** (slot x 0.24 to 4.24 um, y 272.695 to 317.015 for `s16_an[0]` and
102.695 to 147.015 for `s16_an[1]`) **touch the slot's Metal3 on every pad net and short them together** (7 and 6 nets);
the slot must keep its Metal3 out of those strips. Extraction, LVS and DRC of the chip not run.

## What was verified with the earlier wide-pad package (harness run 7, 2026-12-02; logs on the fork's `chipalooza_logs`, folder `run-20261202T1054Z`)

| Check | Result |
| --- | --- |
| slot against the wrapper the harness makes with these pads (`check_slot16.py`) | 63/63 labels identical; slot metal at every label inside the wrapper's pin rectangle; art cells XOR 0 against the delivered art slot |
| pads: pin sets | `.spice` = verilog = LEF, both pads; LEF width 155 um = 75 + 20 x 4 |
| fork's custom pad checks (`wide-custom-pads-cm`) | abutment WIDE 4 + 4, CUSTOM_OK, both; edge check `--pins --absorb 4,4` ok, both |
| harness flow config to gds-final with this package as `s16_source` | slot_16 placed once at (375.76, 1755.65) um; in the pre-fill and final chip GDS the slot and both pads are flattened XOR 0 against these files on all layers; no fill in the art boxes |
| pad-frame LVS and chip LVS (`lvs-padframe`, `lvs-top`) | both pads match at cell level (7 symmetries each); top level as in the earlier runs with dummy pads (not slot 16) |
| pad views | Magic round trip identical; Magic/netgen LVS of each pad view against its spice: Circuits match uniquely |
| full-chip DRC (`drc-final`, KLayout, with fill) | see the run 7 results (`results/RUN7_RESULTS.md` on `chipalooza_artifacts_run7`) |

## What is not verified

- Slot 16 against its schematic inside the chip LVS (the harness treats the slot wrapper as abstract); the slot's own LVS
  and DRC are those of the session `l2-slot`.
- `make setup-custom` as a whole (it exits 1 for every `config.txt`, counting the PDK pad `gf180mcu_ocd_io__asig_5p0`).

## Operating limits for the harness owner

See `docs/OPERATING_LIMITS.md` of the design repository (same branch); the summary:

- **Power sequencing, a hard limit** (owner 2026-12-03: no keepers on the slot's 5 V level shifters): switch on with
  `enable` = 0, slot `vdd_3v3` before `vdd_5v0`; switch off with `enable` = 0 first, then `vdd_5v0` before `vdd_3v3`.
  `vdd_3v3` off with `vdd_5v0` on can draw up to 4.1 mA (-40 C), and the slot may come up on
  (decided text: g2-slot `2ef727b4`, `docs/migration/g2-slot/SUMMARY.md` section 8 and `INTERFACE.md` section 3).
- Pad ring `DVDD`/`DVSS`: 3.0 to 5.5 V (nominal 5.0 V, may be run at 3.3 V). Pad `VDD`/`VSS`: 3.3 V. Slot: `vdd_5v0`
  (the ring behind the slot's power gate) for all analog, `vdd_3v3` for logic; digital levels 3.3 V.
- Pad pins `s16_an[0]`, `s16_an[1]`: keep them within the ring (DVSS - 0.3 V to DVDD + 0.3 V). Driven 0.5 V outside,
  the output pad draws 0.10 mA (below DVSS) and 4.8 uA (above a 5.5 V ring); 1.0 V outside, 114 mA / 163 mA (typical,
  27 C, devices of the gutted pad only). With the ring unpowered, a driven pad back-powers `DVDD` through the
  output PMOS drain diodes.
- Slot 16 pins: `en_3v3` / `en_3v3_b` 3.3 V logic; the analog bias nets carry gate voltages and 5 uA currents and
  must not be driven from outside except through `analog_bus2/3` in the external-bias mode.
