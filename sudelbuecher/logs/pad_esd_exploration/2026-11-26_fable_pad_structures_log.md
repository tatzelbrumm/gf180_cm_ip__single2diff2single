<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Work journal: exploration of the GF180 pad structures and their ESD protection

Claude Code cloud session `session_01XU3KH8TTLjkQNhWPaFJmRL` (environment `gf180mcuD`; configured model
`claude-fable-5-2`, last served model the same per the session record; the serving model may differ). 2026-11-26, times UTC
(Europe/Berlin is one hour ahead). Brief: branch `pad_esd_exploration`, `docs/AGENT_BRIEF_PAD_STRUCTURES.md`.
Written by the assistant; not a chat log. The chat log is `sudelbuecher/chatlog/2026-11-26_fable_pad_structures_and_esd_exploration.md`.

Deliverables: branch `pad_esd_exploration`, `docs/PAD_STRUCTURES.md` (the report) and
`docs/PROPOSALS_FOR_CLAUDE_CLOUD_CONFIG.md`. This journal, the scripts (`tools/`) and their outputs (`*.out`) are here
because Christoph said during the session that the logs go on `sudel_buecher`; the brief had asked for the journal
"next to the report".

Entries are numbered because the report cites them. Each: what I did, what I found, what I could not check.

## 1. Brief and project documents

Read `docs/AGENT_BRIEF_PAD_STRUCTURES.md`, `CLAUDE.md`, `docs/IHP_TO_GF180_PORT_MAP.md`, `HANDOVER_gf180_migration.md`,
`docs/OPERATING_LIMITS.md`, `docs/GF180_PROCESS_OPTIONS.md`, and the READMEs of the two pad macros.
The session started on `pad_esd_exploration` at `f7974eb`, working tree clean.

## 2. Repositories

| Repository | How | Commit |
| --- | --- | --- |
| A, this one | the session's checkout; `sudel_buecher` added as a worktree `../gf180_cm_ip__single2diff2single_sudelbuecher` | `pad_esd_exploration` `f7974eb`, `sudel_buecher` `7b4c6f9` |
| B `tatzelbrumm/gf180mcu_ocd_chipalooza` | `add_repo` answered that read access to a public repository needs no attachment; shallow clone of all branches | `main` `2f18cd4` |
| C `tatzelbrumm/claude-cloud-config` | anonymous shallow clone | `main` `39d01fc` |
| D `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` | anonymous shallow clone, all branches | `main` `60f270a`, `claude/c3-s2d-pad-layout` `c913388`, `claude/c2-pad-layout` `c503b87`, `pcells` `4e0fdb7`, `claude/c3-s2d-pad-layout-sudel` `0e98d06` |
| `google/gf180mcu-pdk` | anonymous shallow clone; **not in the brief's list** (entry 16) | `de3240d` |
| `RTimothyEdwards/gf180mcu_ocd_io` | anonymous shallow clone; **not in the brief's list** (entry 16) | `6e0e354` |

Nothing was pushed to B, C, D or the two upstream repositories.

## 3. Two subagents

- **evampire page.** A web-fetch subagent read `https://evampire.readthedocs.io/en/latest/esd/io-cells.html` and five
  sibling pages (`index`, `simulation`, `references`, `layout`, `cells` under `/esd/`) and returned 43 numbered claims
  with the page's own source keys. Not fetched by it: `events`, `discharges`, `results-hbm`, `results-iec`,
  `higher-levels`, `standards`, `glossary`. It found: the page is about `gf180mcu_fd_io` only; no author is named; the
  page links to `github.com/mithro/evampire` (`docs/esd/io-cells.rst`), which I did not read; three different values
  for the NMOS holding voltage on the page (about 6 V, 6.2 V, 6.8 V).
  I treated its report as a list of claims to check, not as facts (report section 8).
- **IHP parametric cells.** A general-purpose subagent surveyed D for the parametric clamp, diode and pad-wiring
  generators. It made three detached worktrees under the session scratchpad. Its report gave `branch:path:line` for
  each statement; I checked a sample myself (entry 15).
- Both reports are filed verbatim next to this journal (`2026-11-26_fable_subagent_report_1_extract_evampire_esd_page_claims.md`,
  `..._report_2_ihp_parametric_cells_survey.md`), extracted from the transcript by `tools/extract_handbacks.py`; only the
  session-internal agent id in their first line is removed. They are subagent output, not checked text.

## 4. Chat log convention

Christoph asked during the session to follow the chat log conventions of his repositories and to pick the most
complete and verbatim one that does not conflict with what may be shared. I compared every chat log tool on every
branch of A, B, C and D:

| Tool | Where | User and assistant text | Tool calls | Check |
| --- | --- | --- | --- | --- |
| `export_chatlog.py` (11417 bytes) | A `sudel_buecher`, `sudelbuecher/chatlog/` | verbatim, mid-turn user messages placed where they arrived, attached text files verbatim, question cards | one-line summary, **shell commands verbatim** in collapsed blocks, outputs omitted | none |
| `build_chatlog.py` + `verify_chatlog.py` + `session_chatlog.sh` | B and C `sudel_buecher` (identical), `sudelbuecher/chatlog_tools/` | verbatim, mid-turn messages, hand-backs and notifications labelled | one-line summary only | script: every text present, no 40-character window of the reasoning |
| older `build_chatlog.py`, `verify_chatlog.py` | D, `sudelbuecher/design_considerations/*/chatlog_tools/` | as B, earlier versions | summary only | as B, earlier |
| `export_chatlog.py` (1.4 to 2.2 kB) | D, `docs/*/tools/` | text only | none | none |

Choice: **A's `export_chatlog.py`** for the content (the only one that keeps the commands; it is also the tool of
the branch the log is filed on), **plus B's `verify_chatlog.py`** as the check the brief asked for through
`session_chatlog.sh`. The reasoning is left out by both. `session_chatlog.sh` itself was not used, because it calls
B's builder; its two checks are what `verify_chatlog.py` does. Result of the final run: entry 17.

## 5. The pad library in the PDK

- `/foss/pdks/gf180mcuD` links to `ciel/gf180mcu/versions/e7a6777d157a9d94c7ac757457b9e4309e9e9000/gf180mcuD`.
  `.config/nodeinfo.json`: open_pdks `e7a6777`, `gf180mcu_ocd_io` `6e0e354`, `gf180mcu_fd_io` `40cdef6`,
  `gf180mcu_fd_pr` `5e4be87`; options `MIM_2P0`, `METAL5`.
- `libs.ref/gf180mcu_ocd_io/`: `gds` (one file, 57.8 MB), `lef` (one file), `lib` (12 corners), `mag` (107 files),
  `spice` (one file, 945 lines), `verilog` (3 files), `xschem` (17 symbols).
- Read the spice file completely, the LEF macro of `asig_5p0` completely, the liberty entry and the Verilog module
  of `asig_5p0`.
- Documents inside `$PDK_ROOT/gf180mcuD`: a search for `*.pdf`, `*.rst`, `*.md`, `README*` finds only
  `libs.tech/klayout/tech/lvs/README.md` and `libs.tech/klayout/tech/drc/README.md`. No design manual.

## 6. Models

- `grep -n -i 'esd\|snapback\|tlp\|hbm\|cdm' libs.tech/ngspice/sm141064.ngspice libs.tech/ngspice/design.ngspice`: no hit.
- Diode models read: `diode_nd2ps_06v0` (line 38379, `bv=11`, `rs='2e-010*rsa'`, `ik=229000`), `diode_pd2nw_06v0`
  (line 38405, `bv=10.5`). `nfet_06v0_dss` (37039, defaults `s_sab=0.28u d_sab=3.78u`), `pfet_06v0_dss` (38075,
  `d_sab=2.78u`). `rsh_ppolyf_u` 350 / 420 / 280 (lines 413, 441, 469). `cap_nmos_06v0` (39037-39042).
- The 6 V FET sections in every corner are `nfet_06v0_t`, `pfet_06v0_t`, with corner parameters set before them
  (lines 137-167); I first took that for a mistake and then saw the parameters.

## 7. Layout hierarchy

`tools/magtree.py` over the 17 pad cells: `2026-11-26_fable_mag_hierarchy.out`. `asig_5p0` → `GF_NI_ASIG_5P0_BASE` →
`comp018green_esd_hbm`, nothing else with devices. `comp018green_esd_cdm` is in the five digital pads, the clamp
cells in `dvdd`, `dvss`, `vdd`, `vss`, `cor`.

## 8. Geometry of `asig_5p0` from the GDS

`tools/gds_layers.py`, `gds_shapes.py`, `gds_rings.py` with `klayout.db` 0.30.12:
`2026-11-26_fable_asig_gds_layers.out`, `..._asig_gds_shapes.out`, `..._asig_gds_rings.out`.
A first version of `gds_layers.py` parsed the `.lyp` wrongly (names came out as `?`); the version filed here reads
`tools/layers.tsv`. Contact arrays (6 x 100 at pitch 0.5; 2 x 85 at 0.47 x 0.64) came from an inline script that is
not filed; the numbers are in the report, section 4.2.

`DIODE_MK` total 1360 µm² = 4 x 150 + 4 x 150 + 4 x 40, which matches the netlist. `PR_bndry` 0/0 is one
75 x 350 rectangle.

## 9. Layers across the library

Inline script (not filed). Layers present in `gf180mcu_ocd_io.gds`: 0/0, 21/0, 22/0, 23/5, 24/5, 30/0, 31/0, 32/0,
33/0, 34/0, 34/10, 35/0, 36/0, 36/10, 37/0, 38/0, 40/0, 41/0, 42/0, 42/10, 46/0, 46/10, 49/0, 55/0, 81/0, 81/10,
110/5, 112/1, 115/5, 137/5, 166/5, 204/0. Absent: DNWELL 12/0, ESD 24/0, LVS_IO 119/5, LVS_Source 100/8.

| Cell | SAB 49/0 | DIODE_MK | RES_MK | MOS_CAP_MK | ESD_MK 24/5 | Latchup_MK 137/5 |
| --- | --- | --- | --- | --- | --- | --- |
| `asig_5p0` | 0 | 12 (1360 µm²) | 0 | 36 (8100 µm²) | 0 | 0 |
| `bi_t`, `bi_a` | 22 (3842 µm²) | 16 (87 µm²) | 12 | 14 | 2 (6743 µm², `bi_t`) | 2 (3934 µm², `bi_t`) |
| `bi_24t` | 23 (4602 µm²) | 16 | 14 | 12 | not looked at | not looked at |
| `in_c`, `in_s` | 23 (3853 µm²) | 16 | 14 | 12 | not looked at | not looked at |
| `dvdd`, `dvss`, `vdd`, `vss` | 1 (1070 µm²) | 4 (160 µm²) | 12 | 12 (2900 µm²) | 0 (`dvdd`) | 0 (`dvdd`) |
| `cor` | 2 (2140 µm²) | 0 | 24 | 86 (21500 µm²) | 0 | 0 |
| `fill5` / `fill10` | 0 | 0 | 0 | 70 (158 µm²) / 32 (1344 µm²) | - | - |
| `brk2`, `brk5`, `fill1`, `fillnc` | 0 | 0 | 0 | 0 | - | - |

## 10. Harness: padframe

- `B:config.txt`: pad types (lines 51-56), `s16_source` (88), `slot_16: Maier` (132), `s16_an[0]`, `s16_an[1]` both
  `asig_5p0` (169-170).
- Supply nets per pad type in `B:verilog/gl/gf180mcu_padframe.v` (pin names as written in that file):

  | Count | Cell | iovdd | iovss | vdd | vss | Instances (first) |
  | --- | --- | --- | --- | --- | --- | --- |
  | 40 | `asig_5p0` | vdd5v0 | vss5v0 | vdd3v3 | vss3v3 | `pad_s1_an_0` ... |
  | 4 | `bi_24t` | vdd5v0 | vss5v0 | vdd3v3 | vss3v3 | `pad_gpio_8` ... `pad_gpio_11` |
  | 9 | `bi_24t` | vdd5v0 | vss5v0 | vddd | vss3v3 | `pad_SDO`, `pad_gpio_0` ... |
  | 4 | `in_c` | vdd5v0 | vss5v0 | vddd | vss3v3 | `pad_SDI`, `pad_CSB`, `pad_SCK`, `pad_clk` |
  | 2 / 1 | `dvdd` | vdd5v0 | vss5v0 | vdd3v3 / vddd | vss3v3 | `pad_vdd5v0_1`, `_2` / `pad_vdd5v0_0` |
  | 6 | `dvss` | vdd5v0 | vss5v0 | vdd3v3 | vss3v3 | `pad_vss5v0_0` ... `_5` |
  | 5 / 2 | `vdd` | vdd5v0 | vss5v0 | vdd3v3 / vddd | vss3v3 | `pad_vdd3v3_0` ... `_4` / `pad_vddd_0`, `_1` |
  | 6 / 1 | `vss` | vdd5v0 | vss5v0 | vdd3v3 / vddd | vss3v3 | `pad_vss3v3_0` ... `_5` / `pad_vss3v3_6` |
  | 2 / 2 | `cor` | vdd5v0 | vss5v0 | vdd3v3 / vddd | vss3v3 | `corner_nw`, `corner_ne` / `corner_sw`, `corner_se` |

- Positions from `B:magic/gf180mcu_padframe.mag` (transform lines, 5 nm units). West side, south to north, y of the
  instance origin in µm: `vss3v3_6` 532, [`brk5` 627], `vdd3v3_4` 702, `vdd3v3_3` 872, `s18_an_1` 1042, `s18_an_0` 1212,
  `s17_an_1` 1382, `s17_an_0` 1552, `vss3v3_5` 1722, **`s16_an_1` 1892, `s16_an_0` 2062**, `s15_an_1` 2232,
  `s15_an_0` 2402, `vss5v0_5` 2572, `s14_an_1` 2742, ... `vss5v0_4` 3422, ... corner NW 5070.
  `dvdd` pads: `vdd5v0_0` east side y 457; `vdd5v0_1`, `_2` top side x 1169, 967. `dvss` pads: east 1647, 4027; top
  x 2381, 1371; west 3422, 2572. `brk5`: east y 622 (line 2449), west y 627 (line 5469).
- `B:scripts/gen_padframe.tcl`: placement procedures (lines 62-96), `place_spacers_left` (346-363: nine `fill10`, then
  `fill5` or `brk5`, then `fill1` extras), the west-side sequence (528-551).
- Earlier analysis of the pin names: B `sudel_buecher`, `sudelbuecher/harness_tools/fixes/pad_pins/ANALYSIS.md` (read
  the first 80 lines). `main` at `2f18cd4` still has `.iovdd/.iovss/.vdd/.vss`.

## 11. Harness: slot 16 wrapper and supplies

- `B:magic/slot16_wrapper.mag`: label count by layer: `metal3`: `analog_bus0..3`, `clk`, 24 `dig_in[N]`, 12
  `dig_out[N]`, `enable`, `ibias0`, `ibias1`, `reset`, 2 `s16_an[N]`, `vbias`; `metal5`: `vdd_3v3`, `vdd_5v0`, `vss_3v3`,
  `vss_5v0`. `FIXED_BBOX 0 0 254854 82542` (line 189).
- `B:verilog/rtl/chipalooza_frame.v`: `power_stage switch5v0` and `power_stage3v3 switch3v3` per slot (895-913),
  `avdd_rail = vdd5v0`, `dvdd_rail = vdd3v3` (265-266), slot 16 instance (1379-1399).
- Not traced: the `power_stage` cells themselves, the `s16_an_*_esd` wires in the top-level netlist, the routing from
  pad to wrapper pin.

## 12. Model evaluation of the pad diodes

`tools/asig_diodes_dc.spice`, output `2026-11-26_fable_asig_diodes_dc_ngspice.out`. ngspice-47.

- The first deck included the PDK pad netlist and stopped with
  `Error on line 1412 or its substitute: g.x1.xc1.gc_moscap x1.xc1.c_moscap_int1 0 dvss dvdd 3.600000000000000e+01 e9`
  `unknown parameter (e9)`. The line comes from `XC1 ... cap_nmos_06v0 ... m=36` (behavioural capacitor with a
  multiplier). The filed deck uses a copy of the three diode lines without `XC1`.
- Typical corner, DVDD = 5 V, DVSS = 0. Pad current: 27 °C: -0.6 V 2.8 µA, -0.5 V 77 nA, -0.3 V 56 pA; 5.5 V 59 nA,
  5.6 V 2.6 µA, 5.7 V 94 µA. 125 °C: -0.3 V 0.37 µA, 5.3 V 0.24 µA. -40 °C: -0.7 V 0.38 µA, 5.7 V 0.32 µA.
  Between the rails the current equals `gmin` times the voltage (5 pA at 5 V), so the models give no leakage figure.
- Small-signal capacitance of the pad node at 1 MHz: 0.96 pF (0 V), 0.81 pF (1.65 V), 0.80 pF (2.5 V), 0.96 pF (5 V).
- `ppolyf_u` 2.5 x 2.8 µm: 449 Ω.
- DVDD = 0 V: pad 0.5 V 59 nA, 0.6 V 2.6 µA, 0.7 V 94 µA, 0.8 V 2.7 mA into DVDD.

## 13. The pad net through the metal stack

Inline script (not filed) with `klayout.db`: starting from the Metal5 polygon under the pad centre, following Via4 to
Via1. Result: Metal5 one polygon 4442 µm², Metal4 and Metal3 3001 µm² each, all within x 3.5-71.5, y 0-65.33; Metal2
one polygon x 3.5-71.5, y 0-350; Metal1 eight polygons within x 12.5-62.5, y 73.41-134.5; COMP on the net: eight
shapes of 50 x 3 µm. Cross-sections of the Metal2 polygon: `2026-11-26_fable_asig_pad_net_metal2.out` (68 µm wide
at y 63; eight strips, 20.32 µm in total, from y 66 to 349).

## 14. Rules

- KLayout deck: `libs.tech/klayout/tech/drc/gf180mcu.drc` (202 lines) and 41 files in `rule_decks/`. Listed the rule
  names of `esd`, `sab`, `guard_ring`, `comp`, `nwell`, `dualgate`, `lvpwell`, `dnwell`, `nplus`, `contact`, `pres`,
  `hres` with their lines; read `esd.rb` completely.
- `grep -rn "HVNESD\|HVPESD\|LVESD\|'IO\.[0-9]\|LU\.[0-9]\|14\.4\.5"` over the drc folder: no hit. `latchup_mk` and
  `esd_mk` occur in `generic_layers.rb:67, 78` (layer definition), `geom.rb:87, 98` (grid and angle check) and
  `sab.rb:113-176` (`ESD_MK` as a condition of SB.12 and SB.16).
- Magic tech file `libs.tech/magic/gf180mcuD.tech`: searched for `hvnesd`, `latch`, `IO.1`: no hit. Its DRC section
  was not read.
- Break cells: Metal3, Metal4, Metal5 of `brk5` and `brk2` each have two full-width polygons, y 246-253 and 318-325;
  `fill5` has 26 per layer.

## 15. Spot check of the IHP survey

Read myself on `claude/c3-s2d-pad-layout`: `scripts/pcells/clamp_base_code.py` lines 20-22, 38-54, 105-114, 194-198;
`clamp_engine.py` lines 19-21, 33-49, 93-97, 116-124, 385-389; `scripts/pcells/README.md` lines 9-11, 22, 273-292,
318-327; on `claude/c3-s2d-pad-layout-sudel`: `Claude/skills/ihp-flat-cell-to-pcell/SKILL.md` lines 18-47. All agree
with the subagent's quotations. Not checked by me: its statements on `build_template.py`, the notes-branch reports
and the recorded DRC and LVS results of the IHP pad macros.

## 16. Foundry documents and the network

- `curl` to `https://gf180mcu-pdk.readthedocs.io/...` returned code 000 (refused by the network policy);
  `evampire.readthedocs.io` and `en.wikipedia.org` returned 200.
- I cloned `google/gf180mcu-pdk` and read `docs/physical_verification/design_manual/`: `drm_14.rst`, `drm_14_3*.rst`,
  `drm_14_4*.rst`, `drm_14_5.rst`, `drm_14_5_5.rst` to `drm_14_5_8.rst`, `drm_14_6.rst`, `drm_14_6_3.rst`; tables
  `20_ESD_Implant_54.csv`, `56_IO_Latch-up1_156.csv`, `56_IO_Latch-up2_158.csv`, `58_HV_SAB_MOSFET_168.csv`,
  `59_HV2_SAB_MOSFET_170.csv`, `64` to `67_ESD*_Performance_*.csv`; figures `HV_SAB3.png`,
  `ESD_Characterization7.png` (looked at). Not read: `drm_14_1`, `drm_14_2`, the 3.3 V tables 57, 60-63, the
  electrical-parameter documents.
- Christoph wrote that he would unblock the manual site if told how. I named the host and proposed the change with
  the environment tool; he approved it. `gf180mcu-pdk.readthedocs.io` is now in the allowed hosts of the personal
  environment `gf180mcuD`. Fetched afterwards (HTTP 200): `drm_14_5_7.html`, `drm_14_4_5.html`, and under
  `IPs/IO/gf180mcu_fd_io/`: `index`, `functional`, `features`, `analog`, `conditions`, `esd`, `latchup`, `power`, `specs`
  (two guessed names returned 404). The rendered text agrees with the repository files where I compared
  (`analog`, `esd`, `conditions`, `power`).
- I cloned `RTimothyEdwards/gf180mcu_ocd_io` and read `README.rst`, `TODO`, `docs/analog.rst`,
  `docs/specs/16_ESD_Protection.csv`, `docs/specs/15_Operating_Conditions.csv`, `docs/power.rst`, and looked at
  `docs/specs/Analogue_Signal_Cells1.png` and `..._Cells2.png`.
- `en.wikipedia.org/wiki/Snapback_(electrical)` was fetched once for availability (HTTP 200) and not read.

## 17. Writing, commits, chat log

- Report and proposals written on `pad_esd_exploration`; after writing, I re-checked the line citations I had not
  read off a tool output directly and corrected eight places in the report and three in the proposals.
- Chat log: `sudelbuecher/chatlog/2026-11-26_fable_pad_structures_and_esd_exploration.md`, built with this branch's `export_chatlog.py` (unchanged) from a copy of the
  raw transcript, then checked with B's `verify_chatlog.py`. Output of both, and which records the verifier misses:
  `2026-11-26_fable_chatlog_verify.out`:

      verify_chatlog.py (tatzelbrumm/gf180mcu_ocd_chipalooza, branch sudel_buecher, sudelbuecher/chatlog_tools/) on sudelbuecher/chatlog/2026-11-26_fable_pad_structures_and_esd_exploration.md
      turns 1 bytes 98732
      live path : texts 14 missing 2
      off the live path : texts 0 missing 0
      thinking blocks 98 with text 9 40-char windows checked 1402 found in the log 0
      queued 'prompt' records of the transcript, by origin (the verifier counts all of them as wanted text):
        origin human | characters 234 | in the log: True
        origin human | characters 34 | in the log: True
        origin peer | characters 16103 | in the log: False
        origin peer | characters 21311 | in the log: False
        origin human | characters 66 | in the log: True

  The verifier counts every queued record of mode `prompt` as wanted text. Those of origin `human` (Christoph's messages sent
  while I was working) are in the log; those of origin `peer` are the two subagent hand-back reports, which this branch's
  exporter leaves out by design and which are filed verbatim in this folder. By the rule of `session_chatlog.sh` (any
  "missing" count above 0 fails) the check does not pass; no reasoning text was found in the log.
  The log ends with the record that was last in the transcript when the export ran; the final reply of the session and
  the commit of the log itself are not in it. External sources are indexed in `sudelbuecher/chatlog/ref/2026-11-26_fable_pad_structures_and_esd_exploration.md`.

## 18. KLayout support of the PDK and of the pads (second request of the session)

Christoph asked for a KLayout version of the pads homologous to the IHP library if the pads exist only in Magic, but
no special case if the whole PDK supports KLayout weakly; in that case I should ask. So I measured first. KLayout 0.30.12,
the PDK's decks unmodified. Scripts: `tools/klayout_split_pads.py`, `klayout_drc_pads.sh`, `klayout_lvs_pad.sh`,
`klayout_pcell_load_test.py` (filed copies with the scratch paths replaced by arguments; the filed copies themselves
were not rerun).

- `libs.tech/klayout/tech/`: `gf180mcu.lyt`, `.lyp`, `.map`; `drc/` (loader + 41 rule decks); `lvs/` (deck + 26 rule
  decks, `run_lvs.py`, `gf180_xschem_klayout_spice_convert.py`); `pymacros/` (`cells` gdsfactory-based,
  `klayout_api_cells`, `sealring_cells`); `scripts/` (fill, slots); `macros/`; `d25/`.
- DRC on all 17 pad cells, each in its own GDS: `2026-11-26_fable_klayout_drc_pads.out`. 777 rules per run, 5 to 34 s
  per cell, 127 s for the corner. Clean: `asig_5p0`, `dvdd`, `dvss`, `vdd`, `vss`, `fill10`. All other violations are
  die-coverage rules of `density.rb`, plus minimum-width rules on the 0.1 um `fillnc`.
  My first batch script called `/usr/bin/time`, which the container does not have; the second run is the one filed.
- LVS: `run_lvs.py` stops at `from docopt import docopt`; `pip install --break-system-packages docopt` ended with
  "Could not build wheels for docopt". I called the deck directly with the switches `run_lvs.py` sets for variant D.
  Results: `2026-11-26_fable_klayout_lvs_pads.out`. No pad cell matches.
  - Unconverted netlist: `XC1` is read as a subcircuit. After the PDK's converter the schematic side is read.
  - `diode_nd2ps_06v0` is never extracted: the deck's P terminal is `lvpwell_con = lvpwell.not(res_mk)`
    (`general_derivations.lvs:42`), and the pads' N+ diodes have no LVPWELL. Scratch copy of `asig_5p0` with LVPWELL
    drawn over the two N+ diode blocks: "Congratulations! Netlists match." The foundry `gf180mcu_fd_io__asig_5p0`
    with its own CDL fails the same way.
  - `*_dss` FETs: the deck wants `esd_mk`, `sab` and `lvs_source` (`mos_sab_derivations.lvs:45, 74`). The foundry GDS
    has LVS_Source 100/8 and LVS_IO 119/5 and its `bi_t` extracts 8 + 8 `*_dss`; the `gf180mcu_ocd_io` GDS has neither
    layer and extracts none.
  - `fill5`, `fill10`: a `cap_nmos_06v0` in the layout, none in the netlist.
- PCells: `2026-11-26_fable_klayout_pcell_load.out`. gdsfactory library: `No module named 'gdsfactory'`. KLayout-API
  library: `KeyError 'USER'` without the variable, 31 PCells with `USER=root`. Seal ring: loads.
- Parasitics: `kpex --pdk gf180mcuD ... --2.5D` on `asig_5p0`, exit 0: `2026-11-26_fable_kpex_asig.out`. Pad net:
  541.8 fF to DVDD, 380.7 fF to DVSS, 174.4 fF to VSUBS, 22.6 fF to VDD, 31.1 fF to VSS. The tool reported its own
  LVS step as "Netlists don't match" (the same deck) and listed layers it left out.
- IHP comparison from D `sudel_buecher`, `sudelbuecher/IHP_pcell_structure_visualization/ihp_sg13cmos5l_klayout_tree.txt`
  (lines 80-118 of 495 read): registered PCells include `esd`, `bondpad`, `ptap1`, `ntap1`, `guard_ring`, `via_stack`,
  `sealring`, `NoFillerStack`.
- Decision: nothing built. The gaps are in the PDK's LVS deck and in the pad library's GDS, so a pads-only KLayout
  version would be a special case. Question 9 in the report asks Christoph.
- Not done: no change to any deck or GDS outside the scratch folder; no comparison of the KLayout extraction with
  Magic's; the `fill_*.rb` and `slots.drc` scripts were not tried.

## 19. ESD information from other public sources (third request of the session)

Christoph asked to search other available sources that are not trade secrets where ESD information is missing.

- A general-purpose subagent searched (42 web queries, GitHub issue and code searches) and read public repositories.
  Its report is filed verbatim: `2026-11-26_fable_subagent_report_3_public_gf180_esd_sources_search.md`. Its own
  limitation: the network policy let it fetch only `github.com`, `en.wikipedia.org` and `gf180mcu-pdk.readthedocs.io`,
  so standards and papers are known from search summaries only.
- Checked by me afterwards, in files I opened: `google/gf180mcu-pdk` `docs/analog/spice/elec_specs/tables_clear/5_General_Specification{3,4,5}.csv`,
  `docs/physical_verification/design_manual/tables_clear/54_Electro-migration{1_150,2_151}.csv`, `33_ANALOG_DEVICE1_80.csv:9`,
  `16_Poly2_42.csv:29`, `drm_14_1.rst:14, 51`, `drm_04_1.rst:14`, `docs/analog/layout/inter_specs/inter_specs.rst:10`;
  `RTimothyEdwards/gf180mcu_ocd_io` `docs/specs/02_Cell_List.csv` and its history after `git fetch --depth 120`
  (commits `a2c433c`, `2fa4cdc`, `634ba38`, `0e241e3`, `b6dcaab`); model file lines 894, 37309, 38255 (`toxe`);
  `raw.githubusercontent.com/wafer-space/gf180mcu-project-template/main/README.md` (HTTP 200);
  `raw.githubusercontent.com/google/skywater-pdk-libs-sky130_fd_io/main/docs/user_guide.rst` (HTTP 200);
  `en.wikipedia.org/wiki/GlobalFoundries` (Fab 3E passages).
- Could not check: the upstream issue `fossi-foundation/globalfoundries-pdk-libs-gf180mcu_fd_pv` #33 (`curl` to the
  github.com issue page: 403; `gh api search/issues` restricted to that repository: 0 results, my search access does
  not reach it); the IHP statements; every standards or literature number.
- Result in the report: section 15 (no measured ESD result is public; DC and breakdown limits from the public PDK
  documentation; the analog pad's 10 mA DC rating; the foundry's second stage as worked example; leads).
- A wrong assumption of mine went into the search prompt ("descends from Chartered's 0.18 um process"); the search
  did not confirm it, and section 15.6 corrects it.

## 20. Chat log rebuilt

The chat log was rebuilt from the grown transcript with the same tools after the second and third requests
(the file is replaced by a longer version of itself; `2026-11-26_fable_chatlog_verify.out` holds this run):

    verify_chatlog.py (tatzelbrumm/gf180mcu_ocd_chipalooza, branch sudel_buecher, sudelbuecher/chatlog_tools/) on sudelbuecher/chatlog/2026-11-26_fable_pad_structures_and_esd_exploration.md (rebuilt; second run of the session)
    turns 2 bytes 207186
    live path : texts 25 missing 2
    off the live path : texts 0 missing 0
    thinking blocks 151 with text 11 40-char windows checked 1656 found in the log 2
    records that carry text from outside the assistant, by origin:
      user record, origin task-notification | meta False | characters 1233 | counted by the verifier: yes | in the log: True
      queued, origin human | characters 234 | counted by the verifier: yes | in the log: True
      queued, origin human | characters 34 | counted by the verifier: yes | in the log: True
      queued, origin peer | characters 16103 | counted by the verifier: yes | in the log: False
      queued, origin peer | characters 21311 | counted by the verifier: yes | in the log: False
      queued, origin human | characters 66 | counted by the verifier: yes | in the log: True
      user record, origin human | meta False | characters 534 | counted by the verifier: yes | in the log: True
      user record, origin peer | meta True | characters 32308 | counted by the verifier: no | in the log: False

- The two texts the verifier calls missing are again the two subagent reports that arrived as queued records; the third
  report arrived as a meta record, which neither tool counts. All three are filed in this folder by
  `tools/extract_handbacks.py` (extended for the third record form).
- The first message of the log, labelled "User" by the exporter, has origin `task-notification` in the transcript: it is
  the seed prompt with which another session created this one, not a message typed by Christoph in this session.
- **The reasoning check reports 2 windows "found in the log".** I located them without printing reasoning text: one
  shared stretch of 41 characters, the folder path `sudelbuecher/logs/pad_esd_exploration/` in backticks plus one
  neighbouring character, in my visible reply at the end of turn 1 (log line 1764). The same path was also written in a
  reasoning block (record of 14:02:25 UTC, 206 characters long). The exporter never reads reasoning blocks; the
  overlap is a path that occurs in both places. I did not alter the log, because the reply is verbatim.
- By the rule of `session_chatlog.sh` the check does not pass on both counts (2 missing, 2 windows found). What the
  counts stand for is stated above; Christoph decides whether that is acceptable.

## 21. Chat logs of the subagents

Christoph asked whether I may export the logs of the agents I spawned, and then asked for them, "as well as of
subsequent ones". Standing instruction for this work: every subagent's log is exported too.

- The subagent transcripts are in `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl` (three files, 0.33 to
  1.5 MB). `tools/export_subagent_logs.py` copies each aside, runs this branch's `export_chatlog.py` on it unchanged and
  checks the result with B's `verify_chatlog.py`. Files are named by task and numbered in the order the subagents
  started; the internal agent ids are not in the names, headers or bodies (checked by the script).
- Result (`2026-11-26_fable_subagent_chatlogs_verify.out`): all three logs have 0 texts missing and 0 reasoning windows.

      2026-11-26_fable_pad_structures_subagent_1_ihp_parametric_cells_survey.md | started 2026-11-26T14:01:53Z | turns 1 bytes 27594 | live path : texts 1 missing 0 | off the live path : texts 0 missing 0 | thinking blocks 30 with text 
      2026-11-26_fable_pad_structures_subagent_2_extract_evampire_esd_page_claims.md | started 2026-11-26T14:01:54Z | turns 1 bytes 19718 | live path : texts 2 missing 0 | off the live path : texts 0 missing 0 | thinking blocks 3 with t
      2026-11-26_fable_pad_structures_subagent_3_public_gf180_esd_sources_search.md | started 2026-11-26T14:46:48Z | turns 1 bytes 42695 | live path : texts 1 missing 0 | off the live path : texts 0 missing 0 | thinking blocks 64 with t

- What the logs hold: the brief I wrote (shown as "User" by the exporter; the title and the index say whose it is), the
  subagent's visible text, a one-line summary per tool call, shell commands verbatim. Tool outputs are omitted, so no
  fetched page text is copied. The final reports went back through a hand-back call and are the `subagent_report_*`
  files of this folder. The numbers differ: reports are numbered by arrival (1 evampire, 2 IHP, 3 public sources),
  chat logs by start (1 IHP, 2 evampire, 3 public sources); the index lines pair them.
- The rule is not yet written into the `CLAUDE.md` of this branch; I did not edit that file.

## 22. Four more hosts, the rule in CLAUDE.md, and the standards documents

- Christoph allowed `www.esda.org`, `esdindustrycouncil.org`, `www.jedec.org`, `ieeexplore.ieee.org` (approved on the
  environment card; before: all four refused, code 000) and told me to add the subagent-log rule to this branch's
  `CLAUDE.md`. Done: one bullet under the `chatlog/` conventions (commit `0189474`).
- After the change: `www.esda.org` 200, `esdindustrycouncil.org` 200, `www.jedec.org` 403, `ieeexplore.ieee.org` 200 for the
  home page.
- Downloaded and converted with `pdftotext -layout`: Industry Council White Paper 1 rev 4.0 (63 pages) and White
  Paper 2 rev 3.0 (173 pages); fetched the ESD Association's "ESD Fundamentals, Part 5". The link to JEP172 on the
  council's site returned 404. Quotations with their pages: `2026-11-26_fable_esd_whitepaper_quotes.out`. The PDFs
  are not filed.
- IEEE Xplore: my first attempt used the site's search interface with browser-like headers; the session's permission
  check refused that call, and I did not repeat it. A web-fetch subagent (number 4) then could not resolve the host
  at all. A plain `curl` of four abstract pages returned HTTP 202 with an empty body. No IEEE content was read.
- Report section 15.4 rewritten from the opened documents; summary item 9 and proposal P6 updated.
- Subagent 4's chat log and report are exported like the others (`2026-11-26_fable_subagent_chatlogs_verify.out`: all
  four logs 0 missing, 0 reasoning windows). Main chat log rebuilt (fourth run).

## 23. Chat log completed to the end of 2026-11-26; later part of the session not logged (2026-11-29)

- Main chat log rebuilt (fifth run) from the transcript cut after the last record of 2026-11-26. Against the fourth
  run: Christoph's question about IEEE Xplore and my answer are added at the end, and one tool line gained its output
  line count; nothing else differs (`diff` of the two files). Check: 3 texts missing (the subagent reports, as
  before), the one folder-path overlap as before (`2026-11-26_fable_chatlog_verify.out`).
- The session continued on 2026-11-29. Christoph told me not to log it from his first message of that day on. So the
  chat log ends with 2026-11-26, and this journal has no entries for that work either. (The second half is my
  reading of his instruction; he may want journal entries after all.)
- This branch had moved on the remote in the meantime (other sessions' files); fast-forwarded before committing,
  nothing of theirs touched.

## 24. Proposal P9 added; chat log and journal resumed (2026-11-29, afternoon)

- Christoph told me to add the writing rule against implicit assumptions as a proposal. Done: "P9" in
  `docs/PROPOSALS_FOR_CLAUDE_CLOUD_CONFIG.md` on the branch `pad_esd_exploration` of
  `tatzelbrumm/gf180_cm_ip__single2diff2single`, commit `efb0490`. Addition only (48 lines added, none removed). The
  wording of the draft rule is mine and is not reviewed.
- Before that I had started to act on a message of his that was a criticism, not an instruction. He stopped me; I
  listed nine assumptions; he then gave the instruction. Nothing had been written at that point.
- Christoph told me to restore the full chat log and the log procedures from, and including, his message
  "Implicit assumptions. Don't." (2026-11-29 16:46 Europe/Berlin). Done with a new tool, `tools/resume_chatlog.py`:
  it copies the transcript records from that message on into a slice, runs `chatlog/export_chatlog.py` on the slice
  (`CHATLOG_BODY_ONLY=1`, `CHATLOG_TURN_OFFSET=5`, `CHATLOG_COMPACT_INLINE=1`) and writes the turns below a marker
  line in the chat log, with a note that says what is not logged. The part of the file above the marker is kept
  byte for byte (first run: 271613 bytes kept, `git diff` shows additions only).
- Check of the resumed part against the slice with `verify_chatlog.py`: appended to
  `2026-11-26_fable_chatlog_verify.out` on every run.
- The stretch of 2026-11-29 from 08:56 up to that message stays unlogged, here and in the chat log. One reply in
  the resumed part (turn 10) names two of his instructions from that stretch by two or three quoted words each; it
  is in the log because the log is verbatim.
- The log always lacks the final reply of the turn in which it was built; the script is rerun in the next turn.

## 25. Gutted placeholder pads, PCell library, rail map, sanity check (2026-11-29, evening)

- Christoph asked (without naming repository or branch) for the pad choices used as placeholders in the modified pad
  frame of "mine sweeping run #3". Found by searching this branch, then the harness fork
  `tatzelbrumm/gf180mcu_ocd_chipalooza`: branch `custom_padframe`, `config.txt` and `custom_pads/README.md`
  (`s16_an[0]` = `gf180_cm_io__asig_in`, copy of `gf180mcu_ocd_io__in_c`; `s16_an[1]` = `gf180_cm_io__asig_out`, copy
  of `gf180mcu_ocd_io__bi_24t`); run 3 on branch `chipalooza_artifacts_run3` (`results/RUN3_RESULTS.md`, read in part).
- He then told me to gut the placeholder pads, keeping the transistors and diodes that double as ESD protection, and
  to make KLayout PCells of the protection structures. He confirmed: the brief's "you design and change nothing" is
  lifted; designs go on `pad_esd_exploration` and/or `custom_pads_exploration` of
  `tatzelbrumm/gf180_cm_ip__single2diff2single`; verification by XOR, sweep and DRC is accepted.
- Gutting: `scripts/pad_gut/gut_pad.py` on `pad_esd_exploration` (commit `6123bfb`), results in
  `layout/klayout/custom_pads/`. Rule by extracted nets of the base cell (`2026-11-29_fable_bi_24t_base_nets.out`:
  87 nets, 19 of them touch both kept and removed sub-cells). Three refinements after looking at renderings: metal 1
  and below of kept nets clipped to the keep window (a MOS capacitor block had stayed without its gates), diffusion
  shapes kept only if at least half is on a kept net (a tap block at the window edge had stayed), own contacts only
  where diffusion or poly remains. Checks: contacts of the kept blocks per supply net identical before and after;
  KLayout DRC `2026-11-29_fable_gutted_pads_drc.out` (PL.8 as before, plus DCF.1a).
- PCells: `scripts/pcells/` (commits `1872090`, `cdca83c`). Method: stretch the flattened PDK cell along cut lines;
  identity at the template's own size. First DRC of the sweep: 18 of 46 clean. Causes found and fixed: (1) two
  contacts 39 um apart were taken for a row and "refilled" with a contact on a gate; (2) shrinking left 5 nm slivers
  and vias reaching into the removed band; (3) gates shrunk below the template. After the fixes 39 of 39 clean.
- Sanity check against the slot 15 repository (Christoph's instruction) and the foundry manual's tables for 6 V ESD
  transistors: the sweep's 20 um and 80 um fingers are outside the manual's rules (not in the DRC deck). The cells
  now refuse them; 33 sizes remain, all DRC clean.
- Christoph asked for the protection to move toward the bond pad if the rails allow. Rail map and the block's taps:
  `2026-11-29_fable_rail_map_asig_out.out`. A rigid move of `comp018green_esd_cdm` does not fit the rails; left in
  place and reported (report section 16.3).
- Not done: number of fingers as a parameter, PCells for `comp018green_esd_cdm` and `comp018green_esd_hbm`, LVS,
  Magic and harness views of the gutted pads, anything in the harness fork.
- Tools filed in `tools/`: `gds_hier.py`, `gds_cell_dump.py`, `pad_base_nets.py`, `pad_rail_map.py`,
  `klayout_render.py`, `lyrdb_counts.py`.

## 26. Process questions; assessment of a full migration requested (2026-11-29 to 2026-12-01)

- Christoph asked about deep n-well, poly-poly capacitors and salicide. Answered from the installed PDK: layer
  `DNWELL` and rule decks `dnwell.rb`, `lvpwell.rb`; capacitor models are MIM and MOS only; sheet resistances from
  `libs.tech/ngspice/sm141064.ngspice` (`.lib res_typical`): N+ 6.3 / 60, P+ 7 / 185, poly 6.8 and 7.3 / 310 and 350
  ohm per square, salicided / unsalicided.
- 2026-12-01: he asked whether the IHP design (`tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, with the slot
  circuits in `tatzelbrumm/sg13cmos5l_cm_slot7`) can be migrated to gf180mcuD by a group of cloud agents, and
  confirmed: assessment and plan first, the design task only after his go. He also told me to keep the journal and
  the chat logs current.
- Cloned `tatzelbrumm/sg13cmos5l_cm_slot7` read-only (`main` at `158afc5`); fetched all branches of the IHP project
  clone; made read-only checkouts of `main` and `custom_pads_exploration` of this project in the scratch folder.
- Started three read-only survey subagents (5, 6, 7): the IHP design, the slot 7 repository, and the state of the
  GF180 port together with `tatzelbrumm/claude-cloud-config`. Their logs and reports are exported when they finish.

## 27. Migration assessment and plan written (2026-12-01)

- The three survey subagents finished (about 2, 2.5 and 4 minutes). Their chat logs are exported as subagent 5, 6, 7
  (`tools/export_subagent_logs.py`; the files of subagents 1 to 4 came out unchanged), their reports as report 5,
  6, 7 (`tools/extract_handbacks.py`). All seven logs: 0 texts missing.
- Checked myself before writing: the models `nfet_06v0_dss`, `pfet_06v0_dss` and the MIM variants (metal pairs
  m2m3 to m5m6, 1.0 / 1.5 / 2.0 fF) are in `libs.tech/ngspice/sm141064.ngspice`; the MIM option B section is in the
  DRC deck `mim_b.rb`.
- Wrote `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` on `pad_esd_exploration` (commit `1eabea0`, wording corrected in the
  following commit): answer, starting point, state of the GF180 port, process differences with consequences, staged
  plan G0 to G6 for about 15 working sessions, risks, eight decisions for Christoph. Statements taken from the
  survey reports are marked as such and were not rechecked.
- Nothing of the plan has been started. No design session was created.

## 28. Christoph's decisions on the migration plan (2026-12-01)

- He answered D1 to D7 of `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` and asked for my opinion on D8 (model and effort
  of the coordinating and working sessions). Recorded with their consequences as section 7 of that file.
- For the opinion I loaded the skill `claude-api` (its model and price table is dated 2026-11-03) and looked up
  which models did the earlier work of this project (`sudelbuecher/logs/main/README.md`).
- Checked: `tatzelbrumm/gf180_cm_slot16` exists (`main` at `0033b25`).
- Still no design session started: D8 is open, and "the go" has not been given.

## 29. Opinion on models given; two more answers; review date unclear (2026-12-01)

- Gave my opinion on D8: Opus 5.5 at high effort for the coordinating session and most working sessions, Fable 5.2
  at high effort for the four concept and integration sessions, Sonnet 5.5 at medium for harness build and
  documentation. Stated that I have no speed measurement and that prices are from the skill's table of 2026-11-03.
- Christoph corrected the review date to "4 November 2026", which lies before today. Told him so and asked for
  the date and for what the review judges. Not answered yet.
- He confirmed that headroom and voltage / ESD stability are the main design problem, and allowed the high-ohmic
  poly resistor. Recorded as section 7.1 of `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` on `pad_esd_exploration`.
- Open before any design session starts: the date, his choice on D8, and the go.

## 30. Deadline 4 December 2026; briefs for six working sessions prepared (2026-12-01)

- Christoph: "I need a layout on 4 December 2026. With the design flow established for IHP, this is possible."
  He also asked where the long reports are; answered with the file list of `pad_esd_exploration` and
  `sudel_buecher`.
- Wrote on `pad_esd_exploration` (commit `cdeb032`): `docs/launch/COMMON_RULES.md` and the task files
  `G1_devices`, `G1_pad_devices`, `G1_test_decks`, `G2_input_pad`, `G2_output_pad`, `G2_slot` (310 lines together),
  and section 8 of `docs/MIGRATION_ASSESSMENT_AND_PLAN.md`: compressed schedule, reduced scope of a first version,
  two fallbacks. My stated assessment there: the reduced version might fit into three days; I would not promise it.
- Not started: no session created, no branch `migration` yet. Christoph had said he would review the plan and
  then give the go; he is looking at the reports now. His choice of models is also still open.

## 31. Two corrections from Christoph to the plan (2026-12-01)

- Process options: he asked whether `docs/GF180_PROCESS_OPTIONS.md` and `docs/OPERATING_LIMITS.md` already answer
  the questions I had listed for the harness owner. Read both in full: the first does, for everything the design
  still needs after his decision against extra process features; the second is the operating-limits form with the
  October numbers. Withdrew the item; plan section 8.1. Found 46 uses of `ppolyf_u_3k` in the October schematics;
  the task files tell the sessions to use the 1 kOhm/sq resistor.
- Design principle: he corrected my view of the references. They are not to be trimmed or made accurate; their
  variation is to match that of the pad circuits, and showing that this works is a main goal of the design. I had
  listed the bandgap's dependence on the resistor as a weakness and proposed trim bits. Corrected in plan sections
  2 and 4, written up as section 7.2, and put into the common rules and five task files (commit `2829c41` and the
  one after it on `pad_esd_exploration`): joint corners, limits on the pads' behaviour instead of on the reference
  current, and a comparison against a constant 5 uA as the proof of concept.

## 32. Replica legs as a PCell; task file for the cloud configuration update (2026-12-01)

- Christoph decided: replica fingers as a variant of the PCell, layout-driven; "PCells may change again."
- Findings in the PDK output blocks (`scripts/pcells/outdrv_nets.py` on a flattened copy; a first run on the
  hierarchical cell gave wrong gate groups, because net numbers of different sub-cells collide): 4 NMOS and 6 PMOS
  legs of two fingers around a shared drain; inside the block all 20 gates are nets of their own; all drains are
  one net, joined above Metal1 (cutting the Via1 to Metal2 separates each drain, cutting Via2 does not).
- Built `esd_outdrv` (`scripts/pcells/esd_cells.py`, `esd_pcells.py`): replica leg = Via1 array of the leg's drain
  left out, optional Metal1 bridges from the drain plate to both gate strips. `verify_outdrv.py`: 7 variants,
  connectivity as intended, XOR only on Via1 and Metal1; KLayout DRC clean. Output in
  `scripts/pcells/verification/outdrv_variants.txt` on `pad_esd_exploration`.
- Not done: the variant is not yet placed into the gutted output pad; which PMOS legs have gate stubs of their own
  at pad level is not determined (the base cell ties 12 PMOS gates into 8 groups).
- Christoph asked how to start the update of `tatzelbrumm/claude-cloud-config` with the collected proposals. Wrote
  the prompt for such a session as `docs/launch/CLOUD_CONFIG_UPDATE_TASK.md` on `pad_esd_exploration`; found while
  reading that repository's README that its tool table and one variable name are out of date against its own
  `parts/` (reported by survey 7, not rechecked by me). I do not push to that repository.

## 33. Plan revised to the owner's method (2026-12-01)

- Christoph corrected the plan: bottom-up layout-driven design in two layout stages (specialists for matching
  primitives with guard structures; an integration agent that combines and simplifies them, which he calls
  stretto); KLayout primary and Magic secondary if feasible in time; Oguey-Aebischer reference primary, bandgap
  fallback, with selection logic; layout primitives as early as possible; and a different fallback: the slot ships
  with the non-analog pads selected in the hand-off repository, with bias test and characterisation structures in
  the slot. He added that he is convinced early primitive layout saves time.
- Read `tatzelbrumm/gf180_cm_slot16` (`main` at `0033b25`, made on 2026-11-30 by another cloud session): a dummy
  slot with 63 pins and two art cells, and the two placeholder pads (copies of the digital pads `in_c` and
  `bi_24t`). Took "the hand-off repository" to be this one. Copied its `pads/` files byte for byte into
  `layout/klayout/custom_pads/placeholders_from_gf180_cm_slot16/` on `pad_esd_exploration`, with checksums and a
  README that warns that the gutted cells in the folder above carry the same cell names.
- Plan section 9 written (stages S, F, L1, L2, H; tools; references; fallback; timetable). Common rules and the
  three schematic task files updated (rough schematics first, device tables, Oguey-Aebischer primary). New task
  files: `G1_klayout_flow`, `L1_primitives` (three sessions), `L2_integration` (one per block). Commit `e075322`.
- Ten sessions would now start together. Not started: Christoph has commented on the plan section by section but
  has not said "go"; the effort level is also open.

## 34. Template and harness libraries found; primitive sessions recut; macro library task (2026-12-01)

- Christoph: tie-offs and the choice of test modes come last; the IHP run had agents for NMOS and PMOS matched
  arrays with shared skills; glue and test logic from a macro library built from harness cells, following the
  project templates; could I find the GF180 template.
- GitHub repository search (`gh api search/repositories`, four queries) found
  `Belal-Elshinnawey/gf180mcu_chipalooza_analog_project` and `simi1505/sg13cmos5l_chipalooza_analog_project`, and in
  the harness owner's account `gf180mcu_ocd_ip__analog_switches` and `gf180mcu_ocd_ip__biasgen`. Cloned all four
  read-only (`7b6e5c6`, `c72f665`, `c21d8c0`, `96a93f8`); read licences, cell lists, the GF180 template's README head,
  its `.top_cell` (`slot_1`) and its `klayout-lvs` recipe. The harness fork's `.gitmodules` lists the two libraries
  as submodules. A lookup of fork status through the GitHub interface was refused for this session.
- Plan section 9.6 and task files: primitive sessions `l1-nmos-arrays`, `l1-pmos-arrays`, `l1-passives`; new
  `L1_logic_macros_TASK.md`; the template as convention in the common rules and as starting point of the flow
  session. Eleven sessions would start together. Still not started.

## 35. Two checks prompted by Christoph (2026-12-01)

- Origin of the templates: he asked how to allow the lookup that had been refused. Not needed: the repository
  search with forks included gives the fork flag and creation date, and unshallowing the two clones gives the
  histories. GF180 template: not a fork, created 2026-11-17, four commits. IHP template: Simon Dorrer, 2026-08-25,
  20 commits. Recorded in plan section 9.6.
- Makefiles: he asked why editing them is forbidden. It is not. I had put "do not edit Makefiles (project rule)"
  into the common rules from a survey report's wording without reading the source. `HANDOVER_gf180_migration.md`
  lines 117 and 172 and the message of commit `2f0800d` say that the file bridge to his computer refused Makefiles
  in October; that is a limitation of that tool, not a rule, and does not apply to cloud sessions with git.
  Corrected in `docs/launch/COMMON_RULES.md`: Makefiles may be edited, unchanged copy committed first.

## 36. Does the design run need a cloud-configuration update first? (2026-12-01)

- Christoph asked whether a preparatory update of `tatzelbrumm/claude-cloud-config` is needed, and thought a
  session for it already exists and sleeps.
- Checked in this container: `sak-drc.sh`, `sak-lvs.sh`, `sak-pex.sh`, `kpex`, `klayout`, `magic`, `netgen`, `xschem`,
  `ngspice`, `cace` present; `gdsfill` and `iverilog` missing; Python module `docopt` missing; `USER` unset.
  `pip install --break-system-packages docopt-ng` installed, and `run_lvs.py --help` of the PDK then prints its
  usage. (The plain `docopt` package had failed to build on 2026-11-26.)
- So the run does not depend on the update: two commands per session, now in `docs/launch/COMMON_RULES.md`.
- Session list read: "gf180mcuD claude-code-config setup.log file review" (idle since 2026-11-23, repository
  `tatzelbrumm/claude-cloud-config` on branch `multi-pdk`, the same environment as this session, Sonnet 5.5 at
  medium effort) and "SG13G2 environment derivation" (idle since 2026-11-28, Opus 5.5, another environment, two
  repositories). Reported both; sent nothing to either.

## 37. Task files reviewed; coordinator task file; branch `migration` created (2026-12-01)

- Christoph: start the cloud-configuration update in a fresh session; get the run going away from the Fable model;
  he asked for the master task file's location, a review of the task files for contradictions and redundancy, and
  a list of models and efforts per task.
- Review, on `pad_esd_exploration` (commit `e5416ff` and the one after it):
  - `docs/launch/COMMON_RULES.md` rewritten as one text in four sections. Removed: the pointer to plan sections as
    binding, the history notes, the instruction to call the KLayout deck through my earlier scripts (the template's
    recipes and `docopt-ng` replace it).
  - Contradictions removed: the three schematic task files still named `macros/PadEnable/` and IHP `hv_logic` as
    starting points for logic, against the later rule that logic comes from the macro library; the slot task file
    numbered its items 1, 1b, 2 and said "glue logic" without naming the library; the primitives task file allowed
    Metal3 for "slot primitives" although primitives are now cut by device kind and shared; the flow task file
    still said the runner cannot start without `docopt`.
  - `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` got a note at the top: history; sections 5, 6 and 8 superseded.
- New: `docs/launch/COORDINATOR_TASK.md` (sessions with task file, branch, model, effort and start condition; how
  to start them; acceptance by rerunning; merging; decision points with fallbacks; what is reserved for the owner)
  and `docs/launch/H_harness_TASK.md`.
- Created the branch `migration` on the remote from the tip of `pad_esd_exploration` (my reading of his answer
  "work in gf180_cm_ip__single2diff2single branches for development"). No session started.

## 38. Hand-over: coordinator and cloud-configuration sessions started by Christoph (2026-12-01)

- Christoph asked which tasks were on Sonnet and said layout tasks need extra effort. Changed
  `docs/launch/COORDINATOR_TASK.md`: every session that produces or changes layout on Opus 5.5 at effort `xhigh`
  (my reading of "extra effort"), the harness session on Opus 5.5 at high; Sonnet 5.5 remains only for device
  characterisation and the cloud-configuration update.
- He found the schedule too conservative ("should be just worst case") and my six-column table unreadable. The
  coordinator file's timetable is now headed as latest dates, with every step starting as soon as its inputs
  exist; the session list was given again as a plain list. `migration` and `pad_esd_exploration` at `fa86b72`.
- He asked for step-by-step instructions to start the two sessions himself, to get off the Fable model. Given
  (environment name `gf180mcuD` read with the environment lookup).
- He started both. Checked at about 14:57 UTC:
  - "Coordinator task migration": repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `migration`,
    environment `gf180mcuD`, Opus 5.5, effort high. State pending (container starting), connected, no turn yet.
  - "Cloud config update task": repository `tatzelbrumm/claude-cloud-config`, environment `gf180mcuD`, Sonnet 5.5,
    effort medium. Its push branch was named by the app (`claude/magical-goldberg-l7wk54`), not
    `claude/proposals-2026-12`; the task file allows for that. State pending, connected, no turn yet.
  Neither had produced a message when I looked, so I could confirm the settings but not yet that they are working.
- This session stops here on his word. What it leaves: on `pad_esd_exploration` (and `migration`) the report
  `docs/PAD_STRUCTURES.md`, the gutted pads, the PCell library with replica legs, the plan and `docs/launch/`; on
  `sudel_buecher` this journal, the evidence files, the chat log and seven subagent logs with their reports.
- Open with Christoph, not with this session: the KLayout question 9 of the pad report is answered in practice by
  the plan (KLayout primary); questions 1 to 8 of that report's section 11 were never answered; the top-cell name
  (`slot_16` against section 1 of `CLAUDE.md`) is his to settle.

## Not checked (summary)

No extraction or LVS of a pad cell. No ESD or clamp simulation. No layout dimensions of `comp018green_esd_cdm`, the
output drivers or the clamp. No metal sheet resistance, current limit or rail resistance. Not the routing from pad
to slot. Not the upstream harness repository. Not the evampire source repository. Whether the fork's `main` moved
during the session.
