<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session d-docs, subagent 1: Input pad numbers with sources

Session `session_01XU3KH9R2HKMeLLXTpMAPqo (subagent agent-aae21a26b3c37bbf1)`, Claude (configured model `(not named)`; the serving model may differ).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-04 16:10; later turns are not in this file.

## Turn 1 — 16:07

**User:**

Read-only research in the git repository /home/user/gf180_cm_ip__single2diff2single (branch claude/d-docs = origin/migration @ ae4ace7). Do NOT modify any file, do not commit.

Goal: I am writing a conventional data sheet (min/typ/max with conditions) for the INPUT pad `gf180mcu_IOPadSingle2Diff` of slot 16 (gf180mcuD, single-ended to differential, gain 2) AS DELIVERED: a 75 x 350 um pad part plus the amplifier block `s2d_slot` placed inside the slot. The final, accepted characterization is the deck on the extracted pad + s2d_slot ("76 / 7 / 0" pass/fail/error, known failures: INL, input range, offset MC). Every number must have a source.

Read: docs/migration/l2-input-pad/SPLIT_DECK.md (primary), docs/migration/l2-input-pad/SUMMARY.md, docs/migration/g1-test-decks/S2D_SYS_DECK.md, docs/migration/g2-input-pad/SUMMARY.md, docs/migration/coordinator/ACCEPTANCE.md entries about the input pad (search "l2-input-pad", "s2d"), docs/SPEC.md section "Input pad", and the result files those docs cite (look under macros/gf180mcu_IOPadSingle2Diff/verification/ and wherever SPLIT_DECK points). Also docs/migration/g1-test-decks/TRACKING_ideal.md / MATCHED_VARIATION.md for the "iref tracking vs ideal 5 uA" comparison for the input pad.

Return (as compact markdown, no prose padding):
1. A table: parameter | conditions (corners, temps, supplies, loads) | min | typ | max | unit | SPEC limit | pass/fail | view (schematic / extracted / both) | source file path (repo-relative) and the commit/branch if the doc names it. Cover: gain, systematic offset, INL over u=+-0.35 V, output CM error, ring (DVDD) current, input range low/high ends, bandwidth, phase margins, PSRR, CMRR, settling, overshoot, noise (1 kHz, 100 kHz, integrated), power-down currents/leakage, enable time, mismatch offset/gain/CM error (mean, sigma, extremes, number of samples). Separate 3.0/3.3 V and 5.0/5.5 V where the sources do.
2. The exact list of the 7 failing rows and their values.
3. The core-side pins of the pad part and what the slot drives (outn outp vref vbp vcm x y), pad size, devices used.
4. Any disagreement between sources (e.g. different numbers for the same quantity in different files), with both paths.
Quote numbers exactly as written in the files; if you computed or inferred anything, mark it "inferred". Keep the result under ~150 lines.

**Assistant:**

*[Ran a command (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
git --no-optional-locks log -1 --oneline && wc -l docs/migration/l2-input-pad/*.md docs/migration/g1-test-decks/S2D_SYS_DECK.md docs/migration/g2-input-pad/SUMMARY.md docs/migration/g1-test-decks/TRACKING_ideal.md docs/migration/g1-test-decks/MATCHED_VARIATION.md docs/migration/coordinator/ACCEPTANCE.md
```

</details>

*[Ran a command (in the cloud container; 182 lines of output).]*

<details><summary>command</summary>

```sh
cat docs/migration/l2-input-pad/SPLIT_DECK.md docs/migration/l2-input-pad/split_deck_full_vs_sysbodytie.md docs/migration/l2-input-pad/split_deck_mc_vs_sysbodytie.md
```

</details>

*[Ran a command (in the cloud container; 40 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification && ls; ls acceptance acceptance/results; ls acceptance/results/pexsplit; cat acceptance/results/pexsplit/COMMAND.txt
```

</details>

*[Ran a command (in the cloud container; 98 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance && cat results/pexsplit/summary.md
```

</details>

*[Ran a command (in the cloud container).]*

<details><summary>command</summary>

```sh
cat docs/migration/g1-test-decks/S2D_SYS_DECK.md
```

</details>

*[Ran a command (in the cloud container; 258 lines of output).]*

<details><summary>command</summary>

```sh
cat docs/migration/l2-input-pad/SUMMARY.md
```

</details>

*[Ran a command (in the cloud container; error).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results && for d in *; do echo "== $d"; cat $d/COMMAND.txt 2>/dev/null | head -3; grep -c "Pass" $d/summary.md; grep -cE "Fail|Error" $d/summary.md; head -3 $d/summary.md | grep source; done
```

</details>

*[Ran a command (in the cloud container; 21 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results && grep -E "Fail|Error|Skip|Rise|Settl|Oversh|Vcm_dev|Enable|glitch|Vd_end|Iio_on|Systematic|systematic|offset" design/summary.md | cut -c1-60,130-; echo; cat design/COMMAND.txt | tail -3; grep -E "Pass|Fail|Error|Skip" -o design/summary.md | sort | uniq -c
```

</details>

*[Ran a command (in the cloud container; 98 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results && cut -c1-45,63-90,100- design/summary.md | sed -n 1,100p
```

</details>

*[Ran a command (in the cloud container; 83 lines of output).]*

<details><summary>command</summary>

```sh
grep -n -iE "l2-input-pad|s2d|76 ?/ ?7|input pad|INL|0\.35" docs/migration/coordinator/ACCEPTANCE.md | head -80; ls docs/migration/coordinator/
```

</details>

*[Ran a command (in the cloud container; 151 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 620,660p docs/migration/coordinator/ACCEPTANCE.md; sed -n 734,830p docs/migration/coordinator/ACCEPTANCE.md; grep -n -iE "input pad|s2d|INL|0\.35|vref ?- ?0|offset" docs/migration/coordinator/ACCEPTANCE.md | awk -F: '$1>880'
```

</details>

*[Ran a command (in the cloud container; 78 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 930,1000p docs/migration/coordinator/ACCEPTANCE.md; grep -n -iE "input|s2d|IOPadSingle" docs/migration/coordinator/ACCEPTANCE.md | awk -F: '$1>1000'
```

</details>

*[Ran a command (in the cloud container; 54 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1040,1080p docs/migration/coordinator/ACCEPTANCE.md; grep -n -iE "input|s2d|INL|offset|0\.35" docs/migration/coordinator/LIMIT_CHANGES.md | head -40
```

</details>

*[Ran a command (in the cloud container; 147 lines of output).]*

<details><summary>command</summary>

```sh
Y=macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml; git --no-optional-locks log --oneline -8 -- $Y; wc -l $Y; git --no-optional-locks diff 4e2b7315 HEAD -- $Y | head -150
```

</details>

*[Ran a command (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
git --no-optional-locks show 4e2b7315:macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml > /var/tmp/claude-0/s/276464741172/scratchpad/old.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('/var/tmp/claude-0/s/276464741172/scratchpad/old.yaml'))
print({k:v.get('typical',v) for k,v in d['default_conditions'].items()})
for g,p in d['parameters'].items():
    c=p.get('conditions',{})
    s={k:(v.get('enumerate') or v.get('typical') or (v.get('minimum'),v.get('maximum'),v.get('step'))) for k,v in c.items()}
    print(g, s)
E
```

</details>

*[Ran a command (in the cloud container).]*

<details><summary>command</summary>

```sh
cat docs/migration/g1-test-decks/TRACKING_ideal.md docs/migration/g1-test-decks/MATCHED_VARIATION.md | grep -v "^$" | head -130
```

</details>

*[Ran a command (in the cloud container; 120 lines of output).]*

<details><summary>command</summary>

```sh
awk '/^#+ .*[Ii]nput pad/{f=1} f&&/^## /&&!/[Ii]nput pad/{if(c++)exit} f' docs/SPEC.md | head -120
```

</details>

*[Ran a command (in the cloud container; 58 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance && for d in pexlincap lincap pexlin_en_full; do echo "== $d"; grep -vE "Skip" results/$d/summary.md | sed -n '3p;6,$p' | awk -F'|' '{print $2"|"$5"|"$6"|"$7"|"$8"|"$9"|"$10"|"$11"|"$12}'; done; ls models; grep -rn "pexlincap\|lincap" ../../../../docs/migration --include=*.md | head
```

</details>

*[Ran a command (in the cloud container; 41 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/models && head -12 gf180mcu_IOPadSingle2Diff_pexlincap.spice; echo ----; head -30 gf180mcu_IOPadSingle2Diff_pexsplit.spice | cut -c1-200; grep -n "^\.subckt" gf180mcu_IOPadSingle2Diff_pexsplit.spice
```

</details>

*[Ran a command (in the cloud container).]*

<details><summary>command</summary>

```sh
cat docs/migration/l2-input-pad/PAD_PART.md | head -115
```

</details>

*[Ran a command (in the cloud container; 112 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1,112p docs/migration/l2-input-pad/SLOT_PART.md
```

</details>

*[Ran a command (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && f=verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice; for r in "27,450" "451,99999"; do sed -n "${r}p" $f | grep -E "^X" | awk '{for(i=2;i<=NF;i++) if($i ~ /^(pfet|nfet|ppolyf|diode|cap|np_|pn_|nplus|pplus)/){print $i; break}}' | sort | uniq -c; echo --; done; ls netlist/lvs/ netlist/source 2>/dev/null | head -30
```

</details>

*[Ran a command (in the cloud container; 60 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1,60p docs/migration/g2-input-pad/SUMMARY.md | cut -c1-400
```

</details>

*[Ran a command (in the cloud container; 110 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 60,200p docs/migration/g2-input-pad/SUMMARY.md | cut -c1-500 | grep -v "^$" | head -110
```

</details>

*[Ran a command (in the cloud container; 22 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/parameters && ls; head -5 dc_3v3_params.md | cut -c1-400
```

</details>

*[Ran a command (in the cloud container; error).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/parameters && python3 - <<'E'
import re
def load(f):
    L=[l for l in open(f) if l.startswith('| run_')]
    H=[h.strip() for h in [l for l in open(f) if l.startswith('| run ')][0].strip('|\n').split('|')]
    return H,[[c.strip() for c in l.strip('|\n').split('|')] for l in L]
for f,col,lim,sense in [('dc_3v3_params.md','INL',2e-3,'gt'),('dc_5v0_params.md','INL',2e-3,'gt'),('window_3v3_params.md','Vin_min',0.1,'gt'),('window_3v3_params.md','Vin_max',1.0,'lt'),('window_5v0_params.md','Vin_min',0.152,'gt'),('window_5v0_params.md','Vin_max',1.515,'lt'),('mm_params.md','Vos_in',20e-3,'abs')]:
    H,R=load(f); i=H.index(col); n=len(R)
    bad=[r for r in R if (sense=='gt' and float(r[i])>lim) or (sense=='lt' and float(r[i])<lim) or (sense=='abs' and abs(float(r[i]))>lim)]
    print(f,col,'n=',n,'fail=',len(bad))
    for r in sorted(bad,key=lambda r:-abs(float(r[i])) if sense!='lt' else float(r[i]))[:4]: print('   ',[(h,v) for h,v in zip(H,r) if h in('run','corner_mos','corner_r','vdd','temp','iterations',col)])
E
```

</details>

*[Called SubagentHandback (1 lines of output).]*
