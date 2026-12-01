<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Subagent 6 of the session "session_01XU3KH8TTLjkQNhWPaFJmRL": Inventory slot 7 repository (agent type Explore). The message shown as "User" is the brief written by the main session's assistant, not a message from Christoph; the subagent's final report went back through a hand-back call and is filed verbatim in sudelbuecher/logs/

Session `session_01XU3KH8TTLjkQNhWPaFJmRL, subagent 6`, Claude (configured model `claude-opus-5-5`; the serving model may differ).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-01 13:13; later turns are not in this file.

## Turn 1 — 13:10

**User:**

Read-only survey. Do not modify, commit or push anything; do not use the network. Thoroughness: very thorough.

Repository: a local clone of `tatzelbrumm/sg13cmos5l_cm_slot7` at `/home/user/tatzelbrumm/sg13cmos5l_cm_slot7` (IHP process sg13cmos5l, a project slot of the "Chipalooza 2" shared chip). Working tree is `main` (commit 158afc5, 2026-11-08). All remote branches are fetched as `origin/<branch>`: `chipalooza2-documentation`, `claude/c5-testplatform`, `claude/c6-pads-layout`, `claude/slot7-pads-v2`, `claude/slot7-stage-a`, `main`, `slot7-v2-tapeout`. Read other branches with `git show origin/<branch>:<path>` and `git ls-tree -r --name-only origin/<branch>`; do not check them out.

Background: the slot contains the parts of an analog design that sit outside its two custom I/O pads: an analog single-ended-to-differential input pad (gain 2) and a differential-to-single-ended output pad (gain 1/2) are custom pad cells; reference and replica bias circuits and test circuitry are in the slot. The owner wants to migrate the whole design to another process (GF180MCU) with a team of autonomous agents. I need the facts to plan that.

Report, with file path (and branch if not main) for every statement, and say plainly what you did not read:

1. What the repository contains: top-level folders, the top cell, which branch is the taped-out state, and how it relates to the design repository `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (which commits or branches of it are referenced).
2. The circuits in the slot, block by block: reference (what kind, what it generates), replica bias, enable/power-down control, level shifters, any test platform or test circuits; for each: function, supplies, key numbers recorded (currents, voltages, accuracy), and where its schematic and layout are.
3. The interface between slot and pads: the list of signals that run between the slot circuits and the two custom pads (names, direction, voltage domain), and between the slot and the harness (analog pins, digital pins, supplies).
4. Which process-specific things it relies on (1.2 V core devices, 3.3 V devices, resistor and capacitor types).
5. How the work was organised for agents: briefs, handover documents, CLAUDE.md, stage plans, check lists, documents for the harness owner. List them (path, branch, one line on content) and summarise the sequence of stages and what each delivered.
6. Verification and sign-off that was done (DRC, LVS, PEX, simulation at slot level), and open problems or known weaknesses the documents state (quote briefly).

Keep the report under about 800 words plus tables. Facts only.

**Assistant:**

*[Survey repo structure and branches (in the cloud container; 66 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git log --oneline -5 && git branch -a && ls -la && git ls-tree -r --name-only HEAD | grep -v '^\.' | head -300
```

</details>

*[Read README and FOR_TIM (in the cloud container; 257 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && cat README.md && cat docs/FOR_TIM.md
```

</details>

*[Read slot netlist and subckt list (in the cloud container; 147 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && wc -l netlist/* && cat netlist/slot_7.spice && grep -n '^\.subckt\|^\.SUBCKT' netlist/slot_7.cdl netlist/slot_7_netgen.spice
```

</details>

*[Inspect device types and subckts in CDL (in the cloud container; 173 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && sed -n 1,369p netlist/slot_7.cdl | grep -v '^+' | awk '{print $1, $NF}' | grep -iv '^\*' | awk '{print $2}' | sort | uniq -c | sort -rn | head -30; sed -n 1,14p netlist/slot_7.cdl; sed -n 93,110p netlist/slot_7.cdl; sed -n 180,243p netlist/slot_7.cdl; sed -n 297,345p netlist/slot_7.cdl
```

</details>

*[Device models and pad netlists (in the cloud container; 74 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && grep -ohE 'sg13_[a-z_]+|rhigh|rsil|rppd|pnpMPA|cap_cmim|npn13G2' netlist/*.cdl netlist/*.spice pads/*/*.spice macros/*/netlist/schematic/*.spice | sort | uniq -c; sed -n 15,40p netlist/slot_7.cdl; head -30 pads/sg13cmos5l_IOPadSingle2Diff/sg13cmos5l_IOPadSingle2Diff.spice; grep -n subckt pads/*/*.spice
```

</details>

*[Pad netlist details (in the cloud container; 65 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && grep -n 'rppd\|diode\|dantenna\|dpantenna\|cap_' -r pads netlist macros/*/netlist | head; sed -n 1,25p pads/sg13cmos5l_IOPadDiff2Single/sg13cmos5l_IOPadDiff2Single.spice; sed -n 76,92p pads/sg13cmos5l_IOPadSingle2Diff/sg13cmos5l_IOPadSingle2Diff.spice; sed -n 126,140p pads/sg13cmos5l_IOPadSingle2Diff/sg13cmos5l_IOPadSingle2Diff.spice
```

</details>

*[Compare branches against main (in the cloud container; 149 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && for b in chipalooza2-documentation claude/c5-testplatform claude/c6-pads-layout claude/slot7-pads-v2 claude/slot7-stage-a slot7-v2-tapeout; do echo "=== $b"; git log --oneline -8 origin/$b; git log -1 --format='%ci' origin/$b; git diff --stat origin/main origin/$b | tail -40; done
```

</details>

*[Survey documentation branch (in the cloud container; 121 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git merge-base origin/main origin/chipalooza2-documentation; git log --oneline origin/chipalooza2-documentation | wc -l; git log --oneline origin/main..origin/chipalooza2-documentation | cat; git diff --name-only origin/main origin/chipalooza2-documentation | awk -F/ '{print $1"/"$2"/"$3}' | sort | uniq -c
```

</details>

*[Read doc branch README diff and AI_ASSISTANCE (in the cloud container; 95 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && B=origin/chipalooza2-documentation; git diff origin/main $B -- README.md docs/FOR_TIM.md; git show $B:docs/AI_ASSISTANCE.md
```

</details>

*[List local repos and doc branch files (in the cloud container; 99 lines of output).]*

<details><summary>command</summary>

```sh
ls /home/user /home/user/tatzelbrumm; cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git ls-tree -r --name-only origin/chipalooza2-documentation | grep -v '^verification\|pix/\|signoff/taped_out_158afc5/reports'
```

</details>

*[Read as-taped-out description (in the cloud container; 33 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git show origin/chipalooza2-documentation:docs/chipalooza2_as_taped_out/README.md
```

</details>

*[Headings of description (in the cloud container; 24 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git show origin/chipalooza2-documentation:docs/chipalooza2_as_taped_out/README.md | grep -n '^#'
```

</details>

*[Read b69904abv.txt (in the cloud container; 335 lines of output).  
Read b69904abv.txt (in the cloud container; 32 lines of output).]*

*[Read glue_logic.md (in the cloud container; 140 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && B=origin/chipalooza2-documentation; git show $B:docs/chipalooza2_as_taped_out/glue_logic.md | head -150
```

</details>

*[Find agent organisation docs across branches (in the cloud container; 102 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && for b in $(git branch -r | grep -v HEAD); do git ls-tree -r --name-only $b | grep -iE 'claude|task|brief|plan|handover|hand-back|checklist|runlog|summary|progress|for_tim|log\.md|readme' | sed "s|^|$b: |"; done | grep -v 'verification/c2_gaps/.*/README\|pix/' | sort -u
```

</details>

*[Read test_platforms.md (in the cloud container).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && B=origin/chipalooza2-documentation; git show $B:docs/chipalooza2_as_taped_out/test_platforms.md | head -80
```

</details>

*[Read c5 and c6 branch READMEs (in the cloud container; 91 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git show origin/claude/c5-testplatform:README.md | sed -n 1,60p; echo ======; git show origin/claude/c6-pads-layout:README.md | sed -n 1,30p
```

</details>

*[Read harness port list and HOW_IT_WORKS headings (in the cloud container; 75 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && cat final/vh/slot_7.vh; head -c 600 final/lib/slot_7.lib; echo; B=origin/chipalooza2-documentation; git show $B:docs/chipalooza2_as_taped_out/HOW_IT_WORKS.md | grep -n '^#'
```

</details>

*[Read HOW_IT_WORKS replica, bandgap, gaps (in the cloud container; 159 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && B=origin/chipalooza2-documentation; git show $B:docs/chipalooza2_as_taped_out/HOW_IT_WORKS.md | sed -n '327,400p;419,483p;547,600p'
```

</details>

*[Read rules compliance doc (in the cloud container; 69 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && B=origin/chipalooza2-documentation; git show $B:docs/RULES_COMPLIANCE_chipalooza2.md | head -70
```

</details>

*[Summarise LEF pin layers (in the cloud container).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && awk '/PIN /{p=$2} /LAYER/{if(p!=""){print p, $2; p=""}}' final/lef/slot_7.lef | sort -u | awk '{print $2}' | sort | uniq -c; grep -c 'PIN ' final/lef/slot_7.lef; grep -A3 'SIZE\|CLASS' final/lef/slot_7.lef | head -8
```

</details>

*[Read signoff README, log, test plan headings (in the cloud container; 87 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && B=origin/chipalooza2-documentation; git show $B:signoff/README.md | head -40; echo =====; git show $B:docs/chipalooza2_as_taped_out/log.md | head -30; echo ====; git show $B:docs/chipalooza2_as_taped_out/TEST_PLAN.md | grep '^#'
```

</details>

*[Read c5 PROGRESS latest entries (in the cloud container; 25 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/tatzelbrumm/sg13cmos5l_cm_slot7 && git show origin/claude/c5-testplatform:docs/PROGRESS.md | sed -n 8,30p; git log --format='%h %ci %s' origin/claude/c6-pads-layout -3
```

</details>

*[Called SubagentHandback (1 lines of output).]*
