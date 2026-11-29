<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `logs/aloisius-qsl/`: run log and index of the GF180 layout-art work (design branch `art/aloisius-qsl`, cloud session, 2026-11-29)

What was run, in order, and what came out. Times are UTC (Europe/Berlin is one hour ahead); they are the modification times of the files named, or commit times.
The chat log is `../../chatlog/2026-11-29_aloisius_qsl_layout_art_gf180.md`; the design branch holds the scripts, the GDS files, `ART_LAYERS.md`, `ART_NOTES.md` and
`art/verify_report.md`. Run output that was only printed into the session, or written to scratch files that no longer exist, is not reconstructed here: such rows say "session only".

## Runs

| # | time | what | command / script | result | file here |
|---|---|---|---|---|---|
| 1 | 17:11-17:16 | PDK and harness in the container | ciel (blocked by the network policy); sparse git clones of the wafer.space `gf180mcuD` PDK and of `tatzelbrumm/gf180mcu_ocd_chipalooza` (`9dcda7e`); `docopt-ng` for `run_drc.py` | deck at `gf180mcuD/libs.tech/klayout/tech/drc`, `gds/slot16_wrapper.gds` 1274.27 x 412.71 um | session only |
| 2 | 17:18 | DRC of the untouched slot wrapper | PDK `run_drc.py --variant=D` with density and antenna | violates only DCF.1b, M1.4, M2.4, M3.4, M4.4, M5.4, MT.3, PL.8 (chip-level minimum densities) | `2026-11-29_drc_base_wrapper_tail120.out` (last 120 of the log's lines) |
| 3 | 17:50 | first complete run, colours handed to layers by convenience (black on Metal1 ... skin on Metal5) | `art/run_all.sh` | merged DRC newly violated MT.1 (492) and MT.2a (228): Metal5 is the top metal, the MetalTop rules apply | `2026-11-29_run_all.out` |
| 4 | 17:55, 18:01 | same after reading the MetalTop values for Metal5, label letters kept apart | `art/run_all.sh` | XOR 0, no rule newly violated, no metal or poly dummy fill in the art boxes; committed as `c212268` | `2026-11-29_run_all2.out`, `2026-11-29_run_all3.out` |
| 5 | 18:30-18:39 | layers in the picture's depth order (`semantic.py`), builds 4 to 9 | `art/build_aloisius.py` | build 4: the repair loop on Metal5 does not reach 0 in 25 passes (assertion); build 5: Metal5 does not sit on its mask (IoU 0.515: the even kernel (12,1) shifts the image); builds 6 and 7 with (13,1): IoU 0.925, 0.928; build 9: Metal5 50 polygons, 72 loops, IoU 0.931 | `2026-11-29_build4.out`, `_build5.out`, `_build6.out`, `_build7.out`, `_build9.out` (build 8 left an empty file, not copied) |
| 6 | 18:42-19:10 | lettering merges on Metal5: where from | diagnostic scripts in scratch (kernel pairs, marker positions) | strokes drawn 10 px wide instead of 7; width floor fattening; closing kernel pairs open/close: (11,1)/(13,1) 52 width + 4 space markers, (11,2)/(11,2) 935 + 892, (11,3)/(11,3) 2836 + 2030, (11,3)/(13,4) 2971 + 2103, (13,4)/(11,3) 3051 + 2103; the 56 markers of the first pair are thin bridges the closing builds across legal gaps | session only |
| 7 | 19:10-19:55 | Aloisius redrawn (`aloisius_vector.py`), `artlib.conform_lines` in four versions | `art/prepare_card.py`, `art/build_aloisius.py`, scratch diagnostics | cutting narrow gaps open: 1300 to 2200 notch markers; local closing only: 194; plus row / column fill: 18 to 42 notch markers at 5 or 6 places, repair converges in 8 to 13 passes | session only |
| 8 | 19:54-19:57 | final files | `art/build_aloisius.py` (19:54), `art/merge_slot16.py` (19:55), `art/verify_slot16.py` (19:57) | Metal1 5 polygons, Metal2 5, Metal3 4, Metal4 10, Metal5 66 (54 loops, IoU 0.956); placement unchanged; **XOR 0; DRC: no rule newly violated, no marker count changed; dummy fill in the art boxes: 0 on Poly2 and Metal1-5, COMP 19 + 6** | `2026-11-29_merge.out`, `2026-11-29_verify.out` (= `art/verify_report.md` of `904971d`) |
| 9 | 20:02-20:03 | re-run into an empty directory | `art/prepare_card.py`, `art/build_aloisius.py --out`, XOR against the committed `aloisius_art.gds` | **XOR 0** on all layers | `2026-11-29_rerun_prepare_card.out`, `2026-11-29_rerun_build.out` |
| 10 | 20:01-20:04 | commits `904971d`, `d4e653d`, `8fad0df` pushed to `art/aloisius-qsl` | git | remote head `8fad0df` | |
| 11 | 20:41 on | chat logs | `tools/make_chatlogs.py` | main log and two subagent logs, checks passed (counts in each `.check.json`) | `../../chatlog/2026-11-29_aloisius_qsl_layout_art_gf180*.md` |
| 12 | 20:57-21:04 | text piece: the counter of the A in PAPST was filled (seen in a KLayout picture of `papst_text.gds`; cause: 0.46 um spacing in the morphology, 0.6 um in the repair, 81 repair passes) | `art/build_papst.py` with one spacing and a counter check; `art/merge_slot16.py`, `art/verify_slot16.py` | 5 counters kept, 3 repair passes; XOR 0, no rule newly violated, fill unchanged; commit `d552c9a` | `2026-11-29_merge_after_text_fix.out`, `2026-11-29_verify_after_text_fix.out` |
| 13 | 21:01-21:05 | where the modified slot 16 pad-side connections are | `git ls-remote`, `git fetch` and `git show` on the harness fork (read only) | `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` at `222528f`: `gds/slot16_wrapper.gds` (70 Metal3 shapes instead of 59, 13 of them on the left edge), `dummies/slot_16/gds/slot_16.gds`; the harness reads `slot_16.gds` (top cell `slot_16`) from `final/gds/` or `gds/` of the slot repository | session only |
| 14 | 21:06-21:09 | the slot file the harness reads, with the art | `art/make_slot16.sh` (`merge_slot16.py --base` the fork's dummy slot, `verify_slot16.py`) | `gds/slot_16.gds`: XOR 0 against the dummy, DRC the same eight density rules with and without the art, no metal or poly dummy fill in the art boxes (COMP 19 + 6); commit `66716ff` | `2026-11-29_slot_16_verify_report.md` (= `art/slot_16_verify_report.md`) |
| 15 | 21:2x | rules for a Metal4 plate or a MiM capacitor under the text (the user's idea; nothing built) | read `rule_decks/mslot.drc` and `rule_decks/mim_b.drc` of the PDK deck | MSLOT.1: metal wider than 30 um needs slot markers (2 um wide, 10-250 um long, 10 um apart and from the edge), Metal4 under a MiM top plate + 5 um is exempt; MiM B: single capacitor 25 to 10,000 um2, also as the total on a shared bottom plate; top plates 0.6 um apart; no via from below on the bottom plate | session only |

Decision of the user, 2026-11-29: the fragment of a private address that two earlier commits of this branch hold inside quoted shell commands (`66b346a`, `df5502b`) stays in the history; the export tool keeps it out of every later export.

Not run: the harness flow (`make projects-gds`, `gds-prefill`, `gds-final`, `drc-final`), LVS, PEX: the container of this session has no GF180 Magic PDK, and the harness repository was only read. The fill test ran the harness' `fill_all.rb` on the merged files only.

## Other files

- `2026-11-29_subagent_report_1_describe_hb_emblem_on_stein.md`, `2026-11-29_subagent_report_2_read_thoma_story_pdf.md`: what the two web-fetch subagents handed back, verbatim
  (the shop page answered 403, the PDF's host was not reachable). Their transcripts: `../../chatlog/2026-11-29_aloisius_qsl_layout_art_gf180_subagent_*.md`.
- `tools/slice_transcript.py`, `tools/verify_export.py`, `tools/make_chatlogs.py`: how the chat logs were cut out of the session transcript, exported with this branch's
  `chatlog/export_chatlog.py`, and checked.
