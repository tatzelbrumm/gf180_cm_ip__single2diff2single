<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Subagent 5 of the session "session_01XU3KH8TTLjkQNhWPaFJmRL": Inventory IHP pad design (agent type Explore). The message shown as "User" is the brief written by the main session's assistant, not a message from Christoph; the subagent's final report went back through a hand-back call and is filed verbatim in sudelbuecher/logs/

Session `session_01XU3KH8TTLjkQNhWPaFJmRL, subagent 5`, Claude (configured model `claude-opus-5-5`; the serving model may differ).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-01 13:14; later turns are not in this file.

## Turn 1 — 13:10

**User:**

Read-only survey. Do not modify, commit or push anything; do not use the network. Thoroughness: very thorough.

Repository: a local clone of `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` at `/home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (IHP process sg13cmos5l). All remote branches are fetched as `origin/<branch>`; the working tree is a detached checkout of `origin/main`, which is OLD (2026-09-30). The finished design is on later branches. Known pointers: `origin/claude/c3-s2d-pad-layout` (commit c913388, 2026-11-05) holds `macros/sg13cmos5l_IOPadSingle2Diff/README.md` and `macros/sg13cmos5l_IOPadDiff2Single/README.md`; `origin/claude/c4-replica-bias` is named elsewhere as the design delivered for tapeout; there are also `origin/claude/c5-*` and `*-sudel` (notes) branches. Read files of other branches with `git show origin/<branch>:<path>` and `git ls-tree -r --name-only origin/<branch>`; do not check branches out.

The design: an analog single-ended-to-differential input pad (gain 2) and a differential-to-single-ended output pad (gain 1/2), built into custom I/O pad cells, with reference and replica bias circuits outside the pads. The owner wants to migrate it to another process (GF180MCU, 3.3 V and 6 V devices only, no 1.2 V devices, MIM capacitors, 1 kOhm/sq poly resistor). I need the facts to plan that migration.

Report, with file path and branch for every statement, and say plainly what you did not read:

1. Which branch and commit hold the final state of each part (input pad, output pad, bias, enable control). List the macros (folder names under `macros/`) on that branch with one line each on function.
2. For the input pad (`sg13cmos5l_IOPadSingle2Diff`) and the output pad (`sg13cmos5l_IOPadDiff2Single`): the circuit architecture block by block (amplifier topology, feedback/gain-setting principle, bias, power-down, ESD protection), the pin list with directions, the supplies and their voltages.
3. The achieved performance numbers and their specification limits as recorded (gain accuracy, linear input/output range, bandwidth, noise, supply current, load capability, leakage), with the file they come from (README tables, CACE result summaries under `verification/cace/results/`).
4. Every dependence on IHP-specific devices or voltages: which transistor types (1.2 V core `sg13_lv_*`, 3.3 V `sg13_hv_*`), resistor types (`rppd`, `rhigh`, `rsil`), capacitor types (MIM `cap_cmim`, MOS capacitors, "PMOS in accumulation"), diodes, and where 1.2 V logic or level shifters are used. For each, where it is used and why (if the documents say why).
5. The layout constraints of the pad: how much area inside the pad cell the analog circuit occupies, which metal layers it may use, how the ESD clamp transistors of the standard IHP pad are reused as the output stage.
6. How the work was organised for cloud agents: are there agent briefs, handover files, CLAUDE.md rules, a sequence of sessions (the branch names c0..c5 suggest stages)? List those documents (path, branch, one line on content) and summarise the stage sequence.
7. The verification method: which CACE decks and testbenches exist per macro, which corners, what post-layout (PEX) verification was done.

Keep the report under about 900 words plus tables. Facts only; where a document states an open problem or known weakness, quote it briefly.

**Assistant:**

*[List remote branches with dates (in the cloud container; 35 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && git branch -r --format='%(refname:short) %(objectname:short) %(committerdate:short)' | sort -k3 && git log --oneline -1 HEAD
```

</details>

*[Inspect c4 branch log and docs (in the cloud container; 235 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; git log --oneline -25 $B; echo; git ls-tree -r --name-only $B | grep -vE '\.(gds|oas|png|svg|raw|lef|def)$' | grep -E 'README|\.md$|CLAUDE|cace|\.yaml$' | head -200; echo; git ls-tree -d --name-only $B:macros
```

</details>

*[List non-bias doc files on c4 branch (in the cloud container; 300 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; git ls-tree -r --name-only $B | grep -vE '\.(gds|oas|png|svg|raw|lef|def|csv|sch|sym|spice|mag|ext|sim|nodes)$' | grep -vE '^macros/(bias_|OgueyA)' | sed -n '1,400p' | grep -vE 'results/.*summary' | head -300
```

</details>

*[Read S2D README on c4 (in the cloud container).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; git show $B:macros/sg13cmos5l_IOPadSingle2Diff/README.md
```

</details>

*[Compare pad README blobs across branches (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; for f in macros/sg13cmos5l_IOPadSingle2Diff/README.md macros/sg13cmos5l_IOPadDiff2Single/README.md; do for b in claude/c3-s2d-pad-layout claude/c4-replica-bias claude/c5-tree-layout claude/c5-slot7-schematics toplevel art/tughra-metal; do echo "$b $f $(git rev-parse origin/$b:$f 2>/dev/null)"; done; done; git diff --stat origin/claude/c3-s2d-pad-layout $B -- macros/sg13cmos5l_IOPadSingle2Diff macros/sg13cmos5l_IOPadDiff2Single | tail -5
```

</details>

*[Read D2S README on c4 (in the cloud container; 326 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; git show $B:macros/sg13cmos5l_IOPadDiff2Single/README.md
```

</details>

*[Read macros README and top README (in the cloud container; 220 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; git show $B:macros/README.md; echo ======; git show $B:README.md | head -150
```

</details>

*[Read HANDOVER and state docs (in the cloud container; 188 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/claude/c4-replica-bias; git show $B:HANDOVER.md; echo =====; git show $B:docs/state-and-next-task.md
```

</details>

*[Branch ancestry relative to c4 (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && for b in claude/c0-oa-core-pd-pex claude/c1-core-pex-verif claude/c2-pad-layout claude/c3-s2d-pad-layout claude/c5-slot7-testplatform claude/slot7-stage-a claude/c5-slot7-schematics claude/c5-tree-layout toplevel claude/c4-replica-bias harness-test art/tughra-metal claude/cloud-claudemd oguey pcells; do echo "== $b: ancestor-of-c4? $(git merge-base --is-ancestor origin/$b origin/claude/c4-replica-bias && echo yes || echo no); ahead/behind vs c4: $(git rev-list --left-right --count origin/$b...origin/claude/c4-replica-bias)"; git log -1 --format='%h %ci %s' origin/$b; done
```

</details>

*[Check shallow history (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && git rev-list --count origin/claude/c4-replica-bias; cat .git/shallow 2>/dev/null | wc -l; git log --format='%h %s' origin/claude/c4-replica-bias | head
```

</details>

*[Compare macro sets across late branches (in the cloud container; 25 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && for b in claude/c4-replica-bias toplevel harness-test art/tughra-metal claude/c5-tree-layout claude/c5-slot7-schematics claude/c5-slot7-testplatform claude/slot7-stage-a; do echo "== $b: $(git ls-tree -d --name-only origin/$b:macros 2>/dev/null | tr '\n' ' ')"; done; echo; for b in toplevel harness-test art/tughra-metal claude/c5-tree-layout; do echo "== diff c4 vs $b (macros, stat summary)"; git diff --stat=200 origin/claude/c4-replica-bias origin/$b -- macros | tail -3; done
```

</details>

*[Diff c4 vs toplevel and art branch outside testplatform (in the cloud container; 60 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && git diff --stat=150 origin/claude/c4-replica-bias origin/toplevel -- . ':!macros/slot7_testplatform' | tail -40; echo; git diff --stat=150 origin/toplevel origin/art/tughra-metal -- . ':!macros/slot7_testplatform' | tail -30
```

</details>

*[Read CLAUDE.md and roadmap (in the cloud container; 116 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:CLAUDE.md; echo ======; git show $B:docs/ROADMAP_next_run.md
```

</details>

*[Read slot_7 README and replica bias summary (in the cloud container; 147 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/slot_7/README.md; echo =====; git show $B:docs/replica_bias/SUMMARY.md
```

</details>

*[List pad macro files (in the cloud container; 118 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git ls-tree -r --name-only $B macros/sg13cmos5l_IOPadDiff2Single macros/sg13cmos5l_IOPadSingle2Diff | grep -vE 'results/' ;
```

</details>

*[Read D2S source netlists (in the cloud container; 224 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; D=macros/sg13cmos5l_IOPadDiff2Single/netlist/source; for f in sg13cmos5l_IOPadDiff2Single.spice d2s_out.spice d2s_mpdda_pd.spice units.spice ccomp.spice; do echo "##### $f"; git show $B:$D/$f | grep -v '^\s*$' | head -120; done
```

</details>

*[Read S2D source netlists (in the cloud container; 206 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; D=macros/sg13cmos5l_IOPadSingle2Diff/netlist/source; for f in sg13cmos5l_IOPadSingle2Diff.spice s2d_mpdda.spice s2d_pd.spice; do echo "##### $f"; git show $B:$D/$f | grep -v '^\s*$' | head -110; done
```

</details>

*[Map device types to macros (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; for d in sg13_lv_nmos sg13_lv_pmos sg13_hv_nmos sg13_hv_pmos rppd rhigh rsil cap_cmim cap_cmomi pnpMPA npn13G2 dantenna dpantenna 'sg13cmos5l_.*Diode' 'Clamp_'; do echo "== $d: $(git grep -l -E "$d" $B -- 'macros/*.spice' 'macros/*.sch' ':!macros/inverter' ':!macros/counter' ':!macros/OgueyAebischerBias' ':!*/results/*' ':!*testbenches*' ':!*/cace/templates/*' ':!*.ext.spc' ':!*pex*' 2>/dev/null | sed "s|$B:macros/||" | cut -d/ -f1 | sort -u | tr '\n' ' ')"; done
```

</details>

*[Read en_ctrl_3v3 README (in the cloud container; 87 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/en_ctrl_3v3/README.md | head -120
```

</details>

*[Read bias macro READMEs (in the cloud container; 230 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; for m in bias_gen_pd oa_core_pd bg_core_pd bias_tree_pd bias_tree_noab_pd; do echo "######## $m"; git show $B:macros/$m/README.md | head -60; done
```

</details>

*[Read pad_ref_rb, bias_dist_pd READMEs and FILL_IN (in the cloud container; 194 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; for m in pad_ref_rb bias_dist_pd; do echo "######## $m"; git show $B:macros/$m/README.md | head -70; done; echo "####### FILL_IN"; git show $B:macros/sg13cmos5l_IOPadSingle2Diff/FILL_IN.md
```

</details>

*[Read pad template and mockup READMEs (in the cloud container; 119 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/sg13cmos5l_IOPadSingle2Diff/layout/klayout/template/README.md; echo ######; git show $B:macros/sg13cmos5l_IOPadDiff2Single/layout/klayout/replica_mockup/README.md | head -80
```

</details>

*[Find layout reports and briefs on notes branches (in the cloud container; 244 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && for b in claude/c2-pad-layout-sudel claude/c3-s2d-pad-layout-sudel claude/c4-replica-bias-sudel sudel_buecher; do echo "== $b"; git ls-tree -r --name-only origin/$b | grep -E '\.md$' | grep -iE 'pad_cell|pad_buffer_layout/[^/]*\.md|report|BRIEF|brief|TASK|HANDOVER|handover|agents_c[0-9]/[^/]*\.md$|cloud|session' | head -60; done
```

</details>

*[List session briefs on notes branches (in the cloud container; 120 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && for b in sudel_buecher art/tughra-metal-sudelbuecher claude/c4-replica-bias-sudel claude/c5-slot7-testplatform-sudel claude/slot7-stage-a-notes; do echo "== $b"; git ls-tree -r --name-only origin/$b | grep -E 'cloud_sessions/|description/|pad_cell_s2d/[^/]*\.md$|pad_cell_2026-10-31/[^/]*\.md$|launch|TASK|BRIEF' ; done 2>&1 | head -120
```

</details>

*[Read pad cell internals note (in the cloud container; 117 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; git show $B:sudelbuecher/description/sg13cmos5l_pad_cell_internals.md | head -200
```

</details>

Now the D2S pad layout report.

*[Read D2S pad cell layout report (in the cloud container; 170 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; git show $B:sudelbuecher/design_considerations/pad_buffer_layout/pad_cell_2026-10-31/report.md | head -170
```

</details>

*[Read rest of D2S layout report (in the cloud container; 102 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; git show $B:sudelbuecher/design_considerations/pad_buffer_layout/pad_cell_2026-10-31/report.md | sed -n '170,400p' | grep -v '^\s*$' | head -170
```

</details>

*[Read S2D pad layout report (in the cloud container; 120 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; git show $B:sudelbuecher/design_considerations/pad_buffer_layout/pad_cell_s2d/report.md | grep -v '^\s*$' | head -120
```

</details>

*[Extract layout-relevant lines from S2D report (in the cloud container; 80 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; git show $B:sudelbuecher/design_considerations/pad_buffer_layout/pad_cell_s2d/report.md | grep -v '^\s*$' | sed -n '120,400p' | grep -iE 'lever|µm²|area|Metal|M1|M2|M3|fit|density|cload|decision|phase [2-5]|^#' | head -80
```

</details>

*[Read heads of cloud session briefs (in the cloud container; 119 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; for f in C0_oa_core_pd_pex.md C1_core_pex_bias_verification.md C2_pad_cram_draft.md C3_s2d_pad_draft.md C2_launch_prompt C3_launch_prompt setup_script; do echo "####### $f"; git show $B:sudelbuecher/cloud_sessions/$f | grep -v '^\s*$' | head -22; done
```

</details>

*[Read heads of task/handover docs (in the cloud container; 219 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; for f in HANDOVER_toplevel.md TOP_LEVEL_MODULE.md docs/launch/replica_bias_TASK.md docs/launch/slot7_testplatform_TASK.md docs/launch/custom_pad_harness_test_TASK.md docs/launch/custom_pad_harness_test.md docs/launch/slot7_delivery_repo_TASK.md docs/slot7_hookup/HANDOVER_BRIEF.md docs/slot7_hookup/HARNESS_TEST_BRIEF.md docs/slot7_hookup/FOR_TIM.md docs/slot7_hookup/CONCEPT.md docs/harness_test.md docs/record-keeping.md docs/slot7_testplatform/SUMMARY.md docs/delivery_repo/SUMMARY.md; do echo "####### $f"; git show $B:$f | grep -v '^\s*$' | grep -v SPDX | grep -v '^<!--\|^-->' | head -14; done
```

</details>

*[List docs on c5 and harness-test branches (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && for b in claude/c5-tree-layout claude/c5-slot7-schematics claude/c5-slot7-testplatform harness-test; do echo "== $b"; git ls-tree -r --name-only origin/$b | grep -E '^docs/.*\.md$|^[A-Z_]+\.md$' | tr '\n' ' '; echo; git log -1 --format=%s origin/$b; done; git show origin/claude/c5-tree-layout:docs/slot7_testplatform/SUMMARY.md 2>/dev/null | sed -n '1,8p' | tail -3
```

</details>

*[List CACE results folders and S2D corners (in the cloud container; 60 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git ls-tree -r --name-only $B macros | grep 'verification/cace/results/' | sed -E 's|/[^/]+$||' | sort | uniq -c; echo; git show $B:macros/sg13cmos5l_IOPadSingle2Diff/verification/cace/sg13cmos5l_IOPadSingle2Diff.yaml | grep -nE 'corner|temperature|vdd|^\s*-?\s*(name|display)' | head -40
```

</details>

*[Read S2D CACE yaml header and conditions (in the cloud container; 146 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/sg13cmos5l_IOPadSingle2Diff/verification/cace/sg13cmos5l_IOPadSingle2Diff.yaml | sed -n '1,30p;100,165p'; git show $B:macros/sg13cmos5l_IOPadSingle2Diff/verification/cace/sg13cmos5l_IOPadSingle2Diff.yaml | grep -nE "corner_mos:|temperature:|vdd:|minimum|maximum|enumerate|typical" | sed -n '1,60p' | head -50
```

</details>

*[Inspect D2S CACE groups and defaults (in the cloud container; 45 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; Y=macros/sg13cmos5l_IOPadDiff2Single/verification/cace/sg13cmos5l_IOPadDiff2Single.yaml; git show $B:$Y | grep -nE '^  [a-z_0-9]+_params:|vref:|vicm:|cload|rload' | head -40; git show $B:$Y | sed -n '/^default_conditions/,/^parameters/p' | grep -E 'typical|^  [a-z]' | paste - - | head -20
```

</details>

*[Search notes for MIM and accumulation cap rationale (in the cloud container; 26 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/sudel_buecher; git grep -n -i -E 'cmim|MIM ' $B -- 'sudelbuecher/*.md' | head -15; echo; git grep -n -i -E 'accumulation' $B -- 'sudelbuecher/sg13cmos5l_IOPadDiff2Single_build/agents_c2/K/*.md' 'sudelbuecher/sg13cmos5l_IOPadDiff2Single_build/agents/A5_cap_options/*.md' | head -10
```

</details>

*[Search for GF180 port material (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && for b in sudel_buecher art/tughra-metal-sudelbuecher; do git ls-tree -r --name-only origin/$b | grep -i gf180 | head -30; echo ---; done; git grep -l -i gf180 origin/toplevel -- '*.md' | head
```

</details>

*[Read GF180 port kickoff note (in the cloud container; 110 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && git show origin/sudel_buecher:sudelbuecher/design_considerations/class_ab_pad_driver/port_gf180/kickoff_port_gf180.md; git log -1 --format='%h %ci' origin/sudel_buecher
```

</details>

*[Inspect slot_7 netlist instances (in the cloud container; 81 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/slot_7/netlist/source/slot_7.spice | grep -v '^\*' | grep -vE '^\s*$' | awk '{print $1, $NF}' | head -80; git show $B:macros/slot_7/netlist/source/slot_7.spice | grep -c lv_
```

</details>

*[Check bias_sel_pd PEX notes and slot tier1 results (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/bias_sel_pd/README.md | grep -n -iE 'pex|extract|post-layout' | head -15; git show $B:docs/slot7_hookup/tier1/results.txt | head -30
```

</details>

*[Read C1 report head (in the cloud container; 40 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && git show origin/sudel_buecher:sudelbuecher/cloud_sessions/C1_core_pex_bias_verification_report.md | grep -v '^\s*$' | sed -n '1,40p' | cut -c1-300
```

</details>

*[Check s7_doutpd device and vcm_rb cap (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single && B=origin/toplevel; git show $B:macros/slot_7/netlist/source/slot_7.spice | grep -E '^XM0|^XDO|s7_doutpd' | head; git show $B:macros/vcm_rb/README.md | grep -iE 'capacitor|CB ' | head -5
```

</details>

*[Called SubagentHandback (1 lines of output).]*
