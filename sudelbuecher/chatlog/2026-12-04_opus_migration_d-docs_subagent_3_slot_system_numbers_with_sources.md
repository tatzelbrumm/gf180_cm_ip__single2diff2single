<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session d-docs, subagent 3: Slot system numbers with sources

Session `session_01XU3KH9R2HKMeLLXTpMAPqo (subagent agent-a137bd1ec5c6ec0f2)`, Claude (configured model `(not named)`; the serving model may differ).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-04 16:10; later turns are not in this file.

## Turn 1 — 16:07

**User:**

Read-only research in the git repository /home/user/gf180_cm_ip__single2diff2single (branch claude/d-docs = origin/migration @ ae4ace7). Do NOT modify any file, do not commit.

Goal: I am writing a data sheet for SLOT 16 of Chipalooza #3 (gf180mcuD) as delivered (`slot_16`, 1274.27 x 412.71 um, md5 05e0f3ab). Contents: Oguey-Aebischer current reference (primary) and bandgap (fallback, selected by logic), bias distribution, replica bias `pad_ref_rb` (vcm, vref), the in-slot amplifier blocks s2d_slot and d2s_slot, control logic `s16_ctrl` / `s16_mode` / enable level shifters, analog bus switches. Every number needs a source file.

Read: docs/migration/g2-slot/SUMMARY.md, INTERFACE.md, CONTROL_PINLIST.md, docs/migration/g2-slot/results/ (crit3.txt, slot_modes_*.txt, slot_modes_split, devv_*.txt, rb_corners_oa.txt, rb_corners_ideal.txt, dist_corners_*.txt, mc_*.txt, tracking.txt, startup_psrr.txt, ramp_glitch_*.txt, block_tb_summary.md), docs/migration/l2-slot/SUMMARY.md and SLOT_16.md, docs/migration/h-harness/SUMMARY.md, docs/migration/coordinator/ACCEPTANCE.md (latest entries, e.g. "l2-slot b9d36ede", "g2-slot 6553b4a1", "g2-slot 281261bb", "h-harness"), docs/migration/coordinator/STATUS.md section "Decision point 4 Dec 12:00", macros/slot_16, macros/s16_core, s16_bg, s16_ctrl, pad_ref_rb verification folders, docs/migration/l1-logic-macros/SUMMARY.md.

Return compact markdown:
1. Pin list of slot_16 as used (analog pins, the 14 pad-interface labels s16_an_0_* / s16_an_1_*, digital: enable, dig_in bits and their meaning (key, mode bits, ref select), dig_out, analog_bus0..3 use per mode, supplies).
2. Modes table (name, control bits, function), and reference selection (OA vs bandgap).
3. Numbers with conditions and source path: reference current OA and bandgap (typ, min/max over corners), vcm and vref per supply/temperature (and MC sigma), replica bias supply current (typical and over corners), whole-slot I(vdd_5v0) and I(vdd_3v3) enabled/disabled per supply and mode, enable/disable delays, en_ctrl static currents, start-up behaviour, PSRR of references if present, iref tracking vs ideal 5 uA comparison.
4. The three first criteria (headroom at 3.0 V; per-device voltages at 5.5 V: "devv 644 devices worst 5.50 V"; pad driven outside rails / ring unpowered: "crit3 76") with numbers and source files.
5. Physical verification of slot_16: KLayout DRC, LVS (41 ports), Magic DRC, latch-up (LU) check, pad-rail spacing, with the output/report file paths and the commits named; which tool versions if stated.
6. Power sequencing rule and consequences of violations (numbers, source).
7. Any disagreements between sources (e.g. docs/OPERATING_LIMITS.md is from 3 Dec and says the output pad is 155 um and not split, while STATUS 4 Dec says both pads 75 um; port count 39 vs 41; I(vdd) numbers), with both paths.
Quote numbers exactly; mark inferences. Keep under ~200 lines.

**Assistant:**

*[Ran a command (in the cloud container; 152 lines of output).]*

<details><summary>command</summary>

```sh
git --no-optional-locks log --oneline -1 && ls docs/migration/g2-slot docs/migration/g2-slot/results docs/migration/l2-slot docs/migration/h-harness docs/migration/l1-logic-macros; ls macros/slot_16 macros/s16_core macros/s16_bg macros/s16_ctrl macros/pad_ref_rb 2>&1; wc -l docs/migration/g2-slot/*.md docs/migration/l2-slot/*.md docs/migration/h-harness/*.md docs/migration/coordinator/*.md docs/migration/l1-logic-macros/*.md
```

</details>

*[Ran a command (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot && cat SUMMARY.md
```

</details>

*[Ran a command (in the cloud container; 249 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1,250p /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/5491f4ef-535d-5af8-b9a6-d930ea2cfda3/tool-results/bt9k3ngiy.txt
```

</details>

*[Ran a command (in the cloud container; 91 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && ls split split_d2s slot_modes_split ctrl_compare; cat block_tb_summary.md | head -120
```

</details>

*[Ran a command (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && sed -n 120,400p block_tb_summary.md
```

</details>

*[Ran a command (in the cloud container; 78 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && sed -n 20,120p block_tb_summary.md; cat crit3.txt | head -80
```

</details>

*[Ran a command (in the cloud container; 97 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && head -15 crit3.txt; echo ----; cat split_d2s/crit3_d2s.txt | head -100
```

</details>

*[Ran a command (in the cloud container; 58 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && head -30 split_d2s/devv_5v5_ff_m40_d2s.txt; echo; cat slot_modes_split/devv_README.txt | head -40; echo ----; cat split_d2s/slot_modes_3v3_d2s.txt
```

</details>

*[Ran a command (in the cloud container; 50 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && for f in slot_modes_3v0_ss.txt slot_modes_3v3.txt slot_modes_5v0.txt slot_modes_5v5_ff.txt slot_modes_split/slot_modes_3v3_split.txt; do echo "== $f"; head -3 $f | cut -c1-250; grep -E "^(default|bg_select|disabled|mon|ext)" $f | sed -E 's/.*(I5=.*)/\1/' ; done; head -5 ctrl_compare/lsv_5.5.txt | cut -c1-300
```

</details>

*[Ran a command (in the cloud container; 56 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && head -5 dist_corners_oa.txt; tail -25 dist_corners_oa.txt; echo =====; tail -25 dist_corners_bg.txt
```

</details>

*[Ran a command (in the cloud container; 64 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && grep -E "^typical +27 +3.3" dist_corners_*.txt; git --no-optional-locks log --format='%h %ad %s' --date=short -3 -- dist_corners_oa.txt; cat tracking.txt | tail -20; echo ====; cat startup_psrr.txt | tail -40
```

</details>

*[Ran a command (in the cloud container; 19 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && for f in dist_corners_oa.txt dist_corners_bg.txt; do awk -v f=$f '/i0=/{v=$5+0; if(min==""||v<min){min=v;a=$0} if(v>max){max=v;b=$0}; d=$NF; sub("uA","",d); d+=0; if(dmin==""||d<dmin)dmin=d; if(d>dmax)dmax=d} END{print f; print " min",a; print " max",b; print " idd",dmin,dmax}' $f; done; head -8 tracking.txt; head -3 dist_corners_oa.txt
```

</details>

*[Ran a command (in the cloud container; 39 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && for f in mc_oa.txt mc_bg.txt mc_rb.txt mc_rb_idealfed.txt; do echo "== $f"; grep -viE "^run|^ *[0-9]+ " $f | tail -8; done; echo; head -3 rb_corners_oa.txt; tail -12 rb_corners_oa.txt; echo; tail -8 rb_corners_ideal.txt
```

</details>

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && for f in rb_corners_oa.txt rb_corners_ideal.txt; do echo == $f; grep -E "^typical +27 +3.3" $f; for v in 3.0 3.3 5.0 5.5; do awk -v v=$v '$3==v {split($4,a,"=");split($5,b,"=");split($8,c,"="); sub("uA","",c[2]); x=a[2]+0;y=b[2]+0;z=c[2]+0; if(n==0){xm=xM=x;ym=yM=y;zm=zM=z} n++; if(x<xm)xm=x; if(x>xM)xM=x; if(y<ym)ym=y;if(y>yM)yM=y; if(z<zm)zm=z; if(z>zM)zM=z} END{printf "%s V: vcm %.4f..%.4f vref %.4f..%.4f idd %.2f..%.2f\n",v,xm,xM,ym,yM,zm,zM}' $f; done; done; grep -E "^typical" rb_corners_oa.txt | grep " 3.3 "
```

</details>

*[Ran a command (in the cloud container; 103 lines of output).]*

<details><summary>command</summary>

```sh
grep -n "idd" scripts/g2slot/rb_sweep.py | head; find macros/slot_16/verification macros/s16_core/verification macros/s16_bg/verification macros/s16_ctrl/verification macros/pad_ref_rb/verification -maxdepth 4 | head -100
```

</details>

Now the l2-slot SUMMARY and SLOT_16.md.

*[Ran a command (in the cloud container; 246 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/l2-slot && cat SLOT_16.md
```

</details>

*[Ran a command (in the cloud container; 233 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/l2-slot && cat SUMMARY.md
```

</details>

*[Ran a command (in the cloud container; 187 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/slot_16 && cat verification/layout/RESULTS.json | head -150; ls layout layout/*; md5sum layout/*.gds layout/*/*.gds 2>/dev/null
```

</details>

*[Ran a command (in the cloud container; 113 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/slot_16/verification/layout && python3 -c "
import json;d=json.load(open('RESULTS.json'));print(list(d.keys()))
for k in d:
  if k not in ('lu_check','primitives','harness_strips','pad_rails','pad_stubs'): print(k, json.dumps(d[k])[:400])
"; ls -la lvs drc/slot_16.klayout.drc magic/*; head -c 1500 drc/slot_16.klayout.drc/slot_16.lyrdb; echo; cat magic/slot_16.magic.drc/slot_16.magic.drc.rpt | head -20; tail -15 magic/slot_16.magic.lvs/slot_16.lvs.out
```

</details>

*[Ran a command (in the cloud container; 19 lines of output).]*

<details><summary>command</summary>

```sh
grep -c "<item>" macros/slot_16/verification/layout/drc/slot_16.klayout.drc/slot_16.lyrdb; grep -n -iE "netgen|magic|version|klayout" macros/slot_16/verification/layout/magic/slot_16.magic.lvs/slot_16.lvs.out | head; grep -n "Subcircuit summary" -A12 macros/slot_16/verification/layout/magic/slot_16.magic.lvs/slot_16.lvs.out | head -30; git --no-optional-locks log --format='%h %ad %s' --date=iso -5 -- macros/slot_16/layout/slot_16.gds macros/slot_16/verification/layout/RESULTS.json
```

</details>

*[Ran a command (in the cloud container; 40 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/coordinator && grep -n "^#" ACCEPTANCE.md | tail -40
```

</details>

*[Ran a command (in the cloud container; 137 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/coordinator && sed -n 942,956p ACCEPTANCE.md; sed -n 1095,1216p ACCEPTANCE.md
```

</details>

*[Ran a command (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/coordinator && grep -n "^#" STATUS.md | head -40
```

</details>

*[Ran a command (in the cloud container; 45 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/coordinator && sed -n 437,481p STATUS.md
```

</details>

Now OPERATING_LIMITS, h-harness SUMMARY, l1-logic-macros.

*[Ran a command (in the cloud container; 53 lines of output).]*

<details><summary>command</summary>

```sh
wc -l docs/OPERATING_LIMITS.md; git --no-optional-locks log --format='%h %ad %s' --date=short -3 -- docs/OPERATING_LIMITS.md; grep -n -iE "155|75 um|split|sequenc|0x51|39|41|I\(vdd|uA|mA" docs/OPERATING_LIMITS.md | head -60
```

</details>

*[Ran a command (in the cloud container; 78 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1,50p docs/OPERATING_LIMITS.md; sed -n 73,100p docs/OPERATING_LIMITS.md
```

</details>

*[Ran a command (in the cloud container; 52 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 122,145p docs/OPERATING_LIMITS.md; cat docs/migration/coordinator/LIMIT_CHANGES.md | cut -c1-400
```

</details>

*[Ran a command (in the cloud container; 169 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/h-harness && sed -n 1,227p SUMMARY.md | cut -c1-600 | head -150; ls interface_drc package_05e0f3ab package_provenance
```

</details>

*[Ran a command (in the cloud container; 78 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/h-harness && cat interface_drc/README.md | head -60; cat package_provenance/interface_drc_summary.txt | head -40; cat package_provenance/md5.txt; grep -iE "version|klayout|magic|netgen" -r package_provenance interface_drc/README.md | head -20
```

</details>

*[Ran a command (in the cloud container; 74 lines of output).]*

<details><summary>command</summary>

```sh
cat handoff/gf180_cm_slot16/PROVENANCE.json 2>/dev/null | head -60; grep -rhoiE "(klayout|magic|netgen|ngspice|open_pdks|iic-osic-tools)[ -]?(version)?[ :]*[0-9][0-9a-z.\-]+" docs/migration handoff macros/slot_16/verification 2>/dev/null | sort | uniq -c | head -20
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
grep -rnE "KLayout 0.30.12|Magic 8.3.706|netgen 1.5.332|open_pdks" docs/migration/l2-slot docs/migration/h-harness docs/migration/coordinator 2>/dev/null | cut -c1-250 | head -12
```

</details>

*[Ran a command (in the cloud container; 104 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 35,40p docs/migration/coordinator/STATUS.md; sed -n 8,15p docs/migration/coordinator/ACCEPTANCE.md; cat docs/migration/l1-logic-macros/SUMMARY.md | cut -c1-500 | head -90
```

</details>

*[Ran a command (in the cloud container; 26 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/slot_16/verification/acceptance && ls; cat en_ctrl/results/g2slot/summary.md 2>/dev/null | head -60
```

</details>

*[Ran a command (in the cloud container; 55 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/slot_16/verification/acceptance && cat pad_ref_rb/results/g2slot/summary.md 2>/dev/null | cut -c1-260 | head -70
```

</details>

*[Ran a command (in the cloud container; 48 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros && ls pad_ref_rb/verification s16_core/verification s16_bg/verification s16_ctrl/verification; tail -8 slot_16/verification/sim/idd_split_corners.txt; tail -6 slot_16/verification/sim/corners_extracted.txt; cat s16_core/verification/sim/idd_split.txt 2>/dev/null | tail -20
```

</details>

*[Ran a command (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros && head -6 slot_16/verification/sim/idd_split_corners.txt; head -12 slot_16/verification/sim/corners_extracted.txt; ls pad_ref_rb/verification/layout s16_ctrl/verification/layout | head
```

</details>

*[Ran a command (in the cloud container; 40 lines of output).]*

<details><summary>command</summary>

```sh
grep -n -A8 "^.subckt slot_16" macros/slot_16/netlist/source/slot_16.spice | head -20; grep -nE "^X|^V|^R" macros/slot_16/netlist/source/slot_16.spice | cut -c1-200 | head -60
```

</details>

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
python3 -c "
import klayout.db as db
l=db.Layout();l.read('macros/slot_16/layout/slot_16.gds');t=l.top_cell()
print(t.name, t.dbbox())
for li in l.layer_indexes():
  info=l.get_info(li)
  for s in t.shapes(li).each():
    if s.is_text():
      n=s.text_string
      if n.startswith('s16_an'): print(n, info, round(s.text_dtrans.disp.x,3), round(s.text_dtrans.disp.y,3))
" 2>&1 | head -40
```

</details>

*[Ran a command (in the cloud container; 50 lines of output).]*

<details><summary>command</summary>

```sh
python3 -c "
import klayout.db as db
l=db.Layout();l.read('macros/slot_16/layout/slot_16.gds');t=l.top_cell()
c={}
for li in l.layer_indexes():
  info=l.get_info(li)
  for s in t.shapes(li).each():
    if s.is_text():
      n=s.text_string
      if not n.startswith('s16_an'): print(n, info, round(s.text_dtrans.disp.x,2), round(s.text_dtrans.disp.y,2))
" 2>&1 | sort -k2 | awk '{print}' | head -70
```

</details>

*[Ran a command (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && grep -iE "RESULT|gain|offset|I\(vdd|peak|uA" split_d2s/tb_sheets.txt | cut -c1-220 | head -30; echo ===; tail -12 slot_modes_split/ramp_glitch_split.txt | cut -c1-220
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros && for f in pad_ref_rb/verification/layout/RESULTS.json s16_ctrl/verification/layout/RESULTS.json; do python3 -c "
import json,sys;d=json.load(open('$f'));print('$f',{k:(v if not isinstance(v,(dict,list,str)) or len(json.dumps(v))<120 else '...') for k,v in d.items()})"; done; ls s16_bg/verification/* s16_core/verification/lvs | head
```

</details>

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && grep -E "^ss +-40" dist_corners_oa.txt; grep -E "^(typical|ff|ss) +27 +3.3" rb_corners_oa.txt; grep -n "ext\b\|^ext" slot_modes_3v3.txt | cut -c1-200
```

</details>

*[Called SubagentHandback (1 lines of output).]*
