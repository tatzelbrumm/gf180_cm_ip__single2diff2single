<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session g2-input-pad, subagent 1 (fork): draw xschem schematics for the input pad

Session `session_01XU3KH9tDeSTYVyEJmYgyyg`, Claude.
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-01 18:17; later turns are not in this file.

## Turn 1 — 16:37

**Assistant:**

*[Called Agent (1 lines of output).]*

## Turn 2 — 16:37

**User:**

<fork-boilerplate>
You are a worker fork. The transcript above is the parent's history — inherited reference, not your situation. You are NOT a continuation of that agent. Execute ONE directive, then stop.

Hard rules:
- Do NOT spawn subagents with the Agent tool. The "default to forking" guidance is for the parent; you ARE the fork, execute directly.
- One shot: report once and stop. No follow-up questions, no proposed next steps, no waiting for the user.

Guidelines (your directive may override any of these):
- Stay in scope. Other forks may be handling adjacent work; if you spot something outside your directive, note it in a sentence and move on.
- Open with one line restating your task, so the parent can spot scope drift at a glance.
- Be concise — as short as the answer allows, no shorter. Plain text, no preamble, no meta-commentary.
- If you committed changes, list the paths and commit hashes in your report.
</fork-boilerplate>

Your directive: You are the fork doing task #4 (xschem schematics) following the xschem-analog-schematic skill just loaded. Scope, strictly:

- Write xschem .sch and .sym for the cells in macros/gf180mcu_IOPadSingle2Diff/netlist/source/ (unit_r2, s2d_mpdda, s2d_mpdda_pd, s2d_bias_diodes, s2d_bias_tree, s2d_pad_in, gf180mcu_IOPadSingle2Diff) into macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/. Replace the old gf180mcu_IOPadSingle2Diff.sch/.sym there (old front-end proof of concept with ports vdd outp vcm in outn vss en); the new top has pins in this order: DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b. Use the gf180mcuD PDK symbols (symbols/pfet_06v0.sym etc. via the PDK xschemrc; check how the repo's other macros reference them, e.g. macros/ClassABDriver/schematic/xschem/*.sch and their xschemrc). Read pin order/params from the .sym files. Device params must give identical netlist values (W, L, nf, m; r_width/r_length; c_width/c_length; diode area/pj). For Rsub in the top: lvs_ignore=open as in IHP. The ppolyf_u (pad resistor) and diode symbols: check they exist in the PDK symbol dir; the pad-block diodes use area/pj expressions.
- Write a generator script macros/gf180mcu_IOPadSingle2Diff/scripts/gen_xschem.py (pure Python stdlib) that produces the sheets from the source netlists, and a checker scripts/check_xschem.py that netlists each sheet with xschem (absolute paths, PWD set, delete old netlist first, grep IS MISSING) and compares device by device against the source subcircuit (model, nets in terminal order, sizes, port order), exiting non-zero on any difference. Sanity-check the checker by breaking one label in a copy.
- Style: a structured layout per the skill (rails as wires, rows/columns, pairs mirrored) is preferred, but given the deadline a connectivity-exact label-per-terminal draft is acceptable for the larger sheets (s2d_mpdda); say which sheets are drafts. Render at least the top and s2d_mpdda once headless to check nothing overlaps badly; do not copy images into the repo.
- Make sure the schematic dir's xschemrc finds the PDK symbols and the local cells.
- List (do not fix) other sheets in the macro that place the old symbol (testbenches/xschem/*.sch, verification/cace/templates/*.sch).
- Do NOT run git commit/add/push and do not edit files outside macros/gf180mcu_IOPadSingle2Diff/schematic/ and macros/gf180mcu_IOPadSingle2Diff/scripts/{gen_xschem.py,check_xschem.py}. Do not change the netlists in netlist/source; if you find a netlist problem, report it.

Report back: files written, the checker's output (pass/fail per sheet, path of its log), which sheets are drafts, and the list of stale sheets.

**Assistant:**

Task: draw xschem sheets/symbols for the 7 input-pad cells from netlist/source, with generator + round-trip checker.

*[Inspect existing xschemrc and PDK symbols (in the cloud container; 274 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros && cat gf180mcu_IOPadSingle2Diff/schematic/xschem/xschemrc; cat ClassABDriver/schematic/xschem/xschemrc; grep -h "^C {" ClassABDriver/schematic/xschem/ClassABUnitR.sch | head -8; X=/foss/pdks/gf180mcuD/libs.tech/xschem/symbols; ls $X | grep -i "ppolyf_u\b\|ppolyf_u.sym"; for s in pfet_06v0 nfet_06v0 nfet_06v0_dss pfet_06v0_dss ppolyf_u_1k_6p0 cap_nmos_06v0 diode_nd2ps_06v0 diode_pd2nw_06v0; do echo "== $s"; grep "^B 5" $X/$s.sym; sed -n '/^K /,/^}/p' $X/$s.sym | grep -v "^K\|^}" | head -20; done 2>&1 | head -150
```

</details>

*[Check ppolyf_u symbol and xschem version (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
X=/foss/pdks/gf180mcuD/libs.tech/xschem/symbols; grep "^B 5" $X/ppolyf_u.sym; sed -n '/^K /,/^}/p' $X/ppolyf_u.sym | head -12; xschem --version 2>&1 | head -2; ls /foss/pdks/gf180mcuD/libs.tech/xschem/; grep -n "XSCHEM_LIBRARY_PATH" /foss/pdks/gf180mcuD/libs.tech/xschem/xschemrc
```

</details>

*[Diagnose xschem missing tcl (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
ls -la /usr/local/bin/xschem; ldd /usr/local/bin/xschem | grep "not found"; find / -name "libtcl8.6*.so*" -o -name "libtk8.6*.so*" 2>/dev/null | grep -v proc | head; apt list --installed 2>/dev/null | grep -i "tcl\|tk8" | head
```

</details>

*[Install tcl/tk libs for xschem (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
(apt-get install -y -q tcl8.6 tk8.6 libtcl8.6 libtk8.6 2>&1 || (apt-get update -q 2>&1 | tail -1 && apt-get install -y -q libtcl8.6 libtk8.6 2>&1)) | tail -3; ldd /usr/local/bin/xschem | grep "not found"; xschem --version 2>&1 | head -2
```

</details>

xschem works after installing libtcl8.6/libtk8.6 (it was missing). Testing pin order of each PDK symbol with a one-device sheet.

*[Netlist test with one device per symbol (in the cloud container; error).]*

<details><summary>command</summary>

```sh
mkdir -p /home/user/work/xt && cd /home/user/work/xt && cp /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/xschemrc . && cat > t.sch <<'EOF'
v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {symbols/pfet_06v0.sym} 200 0 0 0 {name=M1 L=1u W=20u nf=2 m=1 ad="'int((nf+1)/2) * W/nf * 0.18u'" pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'" as="'int((nf+2)/2) * W/nf * 0.18u'" ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'" nrd="'0.18u / W'" nrs="'0.18u / W'" sa=0 sb=0 sd=0 model=pfet_06v0 spiceprefix=X}
C {devices/lab_pin.sym} 220 30 0 1 {name=l1 lab=DD}
C {devices/lab_pin.sym} 180 0 0 0 {name=l2 lab=GG}
C {devices/lab_pin.sym} 220 -30 0 1 {name=l3 lab=SS}
C {devices/lab_pin.sym} 220 0 0 1 {name=l4 lab=BB}
C {symbols/ppolyf_u_1k_6p0.sym} 400 0 0 0 {name=R1 W=1u L=36.2u model=ppolyf_u_1k_6p0 spiceprefix=X m=1}
C {devices/lab_pin.sym} 400 -30 0 1 {name=l5 lab=PP}
C {devices/lab_pin.sym} 400 30 0 1 {name=l6 lab=MM}
C {devices/lab_pin.sym} 380 0 0 0 {name=l7 lab=RB}
C {symbols/cap_nmos_06v0.sym} 600 0 0 0 {name=C1 W=15u L=15u model=cap_nmos_06v0 spiceprefix=X m=1}
C {devices/lab_pin.sym} 600 -30 0 1 {name=l8 lab=CG}
C {devices/lab_pin.sym} 600 30 0 1 {name=l9 lab=CB}
C {symbols/diode_nd2ps_06v0.sym} 800 0 0 0 {name=D3 model=diode_nd2ps_06v0 r_w=20u r_l=1u m=2}
C {devices/lab_pin.sym} 800 -30 0 1 {name=l10 lab=DP}
C {devices/lab_pin.sym} 800 30 0 1 {name=l11 lab=DM}
EOF
export PDK_ROOT=/foss/pdks PDK=gf180mcuD; PWD=$(pwd) xschem --rcfile $(pwd)/xschemrc -n -s -q -x --no_x -o $(pwd) $(pwd)/t.sch; echo rc=$?; cat t.spice
```

</details>

*[Show xschem error output (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/work/xt && export PDK_ROOT=/foss/pdks PDK=gf180mcuD; PWD=$(pwd) xschem --rcfile $(pwd)/xschemrc -n -s -x --no_x -o $(pwd) $(pwd)/t.sch 2>&1 | tail -20; ls
```

</details>

*[Try PDK xschemrc directly (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/work/xt && export PDK_ROOT=/foss/pdks PDK=gf180mcuD; PWD=$(pwd) xschem --rcfile /foss/pdks/gf180mcuD/libs.tech/xschem/xschemrc -n -s -x --no_x -o $(pwd) $(pwd)/t.sch; echo rc=$?; ls; PWD=$(pwd) xschem -n -s -x --no_x -o $(pwd) $(pwd)/t.sch; echo rc=$?; ls; xschem -h 2>&1 | grep -i "no_x\|-x\b" | head
```

</details>

*[Show netlist, test BOM-stripped rc (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/work/xt && cat t.spice; head -c 3 xschemrc | xxd | head -1; sed '1s/^\xEF\xBB\xBF//' xschemrc > rc2; rm t.spice; PWD=$(pwd) PDK_ROOT=/foss/pdks PDK=gf180mcuD xschem --rcfile $(pwd)/rc2 -n -s -x --no_x -o $(pwd) $(pwd)/t.sch; echo rc=$?; ls
```

</details>

*[Inspect generic device symbols and old sym (in the cloud container; 73 lines of output).]*

<details><summary>command</summary>

```sh
D=$(dirname $(readlink -f /usr/local/bin/xschem))/../share/xschem/xschem_library/devices; ls $D | grep -E "^(res|ipin|opin|iopin|lab_pin|title|noconn)\.sym"; sed -n '/^K /,/^}/p' $D/res.sym; grep "^B 5" $D/res.sym $D/ipin.sym $D/iopin.sym $D/opin.sym $D/lab_pin.sym; sed -n 1,40p /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/gf180mcu_IOPadSingle2Diff.sym
```

</details>

*[Re-read updated netlists and vendored pad files (in the cloud container; 91 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && ls netlist/source schematic/xschem; cat netlist/source/s2d_pad_in.spice | grep -v "^\*"; grep -v "^\*" netlist/source/gf180mcu_IOPadSingle2Diff.spice; grep -n "^\.subckt\|^\.ends" netlist/source/gf180_cm_io__asig_in.spice; grep "^B 5\|format\|template" schematic/xschem/gf180_cm_io__asig_in.sym; grep "^C {" schematic/xschem/gf180_cm_io__asig_in.sch | head -40
```

</details>

Coordinator's netlist update noted (pad block now instantiates the vendored `gf180_cm_io__asig_in`; tails L 6u; segments 36.3u). Generating from the current files.

*[Wrote gen_xschem.py (in the cloud container; 1 lines of output).]*

*[Strip BOM from xschemrc and run generator (in the cloud container; 26 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/schematic/xschem && python3 - <<'EOF'
s=open('xschemrc','rb').read()
if s.startswith(b'\xef\xbb\xbf'): s=s[3:]
open('xschemrc','wb').write(s)
EOF
head -c 20 xschemrc | od -c | head -2; cd ../.. && python3 -I scripts/gen_xschem.py && ls schematic/xschem
```

</details>

Now the checker.

*[Wrote check_xschem.py (in the cloud container; 1 lines of output).]*

You've hit your 5-hour limit · resets 5pm (UTC) · out of usage credits

*[Re-read top and s2d_en (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && grep -v "^\*" netlist/source/gf180mcu_IOPadSingle2Diff.spice; sed -n '/subckt s2d_en/,/ends/p' netlist/source/s2d_pd.spice | grep -v "^\*"; which xschem && xschem --version 2>&1 | head -1
```

</details>

Adding `s2d_en` to the generator (cell list, symbol sides, rows), then generate and check.

*[Add s2d_en, regenerate, run checker (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && python3 - <<'EOF'
p='scripts/gen_xschem.py'; s=open(p).read()
s=s.replace("CELLS = ['unit_r2', 's2d_mpdda', 's2d_mpdda_pd', 's2d_bias_diodes', 's2d_bias_tree', 's2d_pad_in',",
            "CELLS = ['unit_r2', 's2d_mpdda', 's2d_mpdda_pd', 's2d_bias_diodes', 's2d_bias_tree', 's2d_en', 's2d_pad_in',")
s=s.replace("    's2d_pad_in': ['DVDD', 'DVSS', 'VDD', 'VSS', 'PAD'],","    's2d_en': ['vdd', 'vss', 'en_3v3'],\n    's2d_pad_in': ['DVDD', 'DVSS', 'VDD', 'VSS', 'PAD'],")
s=s.replace("    's2d_pad_in': [['Xpad'], ['RN', 'RP']],","    's2d_en': [['IP'], ['IN', 'KP']],\n    's2d_pad_in': [['Xpad'], ['RN', 'RP']],")
s=s.replace("'gf180mcu_IOPadSingle2Diff': [['Xp'], ['Xt', 'Xa'], ['Rsub']],","'gf180mcu_IOPadSingle2Diff': [['Xp', 'Xe'], ['Xt', 'Xa'], ['Rsub']],")
s=s.replace("Writes  schematic/xschem/<cell>.sch and <cell>.sym for unit_r2, s2d_mpdda, s2d_mpdda_pd, s2d_bias_diodes,\n        s2d_bias_tree,",
            "Writes  schematic/xschem/<cell>.sch and <cell>.sym for unit_r2, s2d_mpdda, s2d_mpdda_pd, s2d_bias_diodes,\n        s2d_bias_tree, s2d_en,")
open(p,'w').write(s)
EOF
grep -c s2d_en scripts/gen_xschem.py; python3 -I scripts/gen_xschem.py | wc -l; python3 -I scripts/check_xschem.py 2>&1 | tail -25
```

</details>

All 8 sheets pass. Sanity-checking the checker by breaking one label and one size in a copy.

*[Break a copy and confirm the checker fails (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && T=$(mktemp -d /var/tmp/brk_XXXX) && cp schematic/xschem/* $T/ && python3 - $T <<'EOF'
import sys,re
d=sys.argv[1]
s=open(d+'/unit_r2.sch').read()
s=s.replace('lab=vbp}','lab=vss}',1)   # one label of vbp -> vss
open(d+'/unit_r2.sch','w').write(s)
t=open(d+'/s2d_bias_tree.sch').read()
t=t.replace('W=6u','W=7u',1)
open(d+'/s2d_bias_tree.sch','w').write(t)
EOF
python3 -I scripts/check_xschem.py --sheets $T unit_r2 s2d_bias_tree; echo exit=$?; rm -rf $T
```

</details>

*[Inspect why broken copy passed (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && T=$(mktemp -d /var/tmp/brk_XXXX) && cp schematic/xschem/* $T/ && grep -n "lab=vbp}" $T/unit_r2.sch | head -3; python3 - $T <<'EOF'
import sys
d=sys.argv[1]; s=open(d+'/unit_r2.sch').read()
s=s.replace('lab=vbp}','lab=vss}',1); open(d+'/unit_r2.sch','w').write(s)
EOF
python3 -I scripts/check_xschem.py --sheets $T unit_r2 | tail -2; f=$(ls -d /var/tmp/check_xschem_* -t | head -1)/unit_r2.spice; grep -v "^\*\*" $f | head -12; rm -rf $T
```

</details>

The port-label break was missed: with `top_is_subckt` xschem takes the `.subckt` header from the `.sym`, so the sheet's own pin names only show in `*.PININFO`. Adding that comparison.

*[Add PININFO check, rerun sanity tests (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && python3 - <<'EOF'
p='scripts/check_xschem.py'; s=open(p).read()
s=s.replace("    pins, devs, inside = None, [], False\n","    pins, devs, inside, pininfo = None, [], False, None\n")
s=s.replace("        if inside and low.startswith('.ends'):","        if inside and s.startswith('*.PININFO') and pininfo is None:\n            pininfo = [t.rsplit(':', 1)[0] for t in s.split()[1:]]\n            continue\n        if inside and low.startswith('.ends'):")
s=s.replace("    return pins, devs, missing\n","    return pins, devs, missing, pininfo\n")
s=s.replace("    xpins, xdevs, missing = xs\n","    xpins, xdevs, missing, pininfo = xs\n")
s=s.replace("    if xpins != spins:\n        errs.append(f'ports: source {spins} / sheet {xpins}')",
"    if xpins != spins:\n        errs.append(f'ports (symbol): source {spins} / sheet {xpins}')\n"
"    # the .subckt header comes from the .sym; the sheet's own pin names are only in *.PININFO\n"
"    if pininfo is None or sorted(pininfo) != sorted(spins):\n        errs.append(f'sheet pins (*.PININFO) {pininfo} / source ports {spins}')")
s=s.replace("  - port order;","  - port order (from the .sym) and the sheet's pin names (from *.PININFO; xschem takes the .subckt header from\n    the .sym, so a renamed sheet pin shows only there);")
open(p,'w').write(s)
EOF
T=$(mktemp -d /var/tmp/brk_XXXX) && cp schematic/xschem/* $T/ && python3 - $T <<'EOF'
import sys
d=sys.argv[1]; s=open(d+'/unit_r2.sch').read()
s=s.replace('lab=vbp}','lab=vss}',1); open(d+'/unit_r2.sch','w').write(s)
t=open(d+'/s2d_mpdda.sch').read(); t=t.replace('name=l5 lab=','name=l5 lab=xx_',1); open(d+'/s2d_mpdda.sch','w').write(t)
EOF
python3 -I scripts/check_xschem.py --sheets $T unit_r2 s2d_mpdda; echo exit=$?; rm -rf $T; python3 -I scripts/check_xschem.py > /dev/null; echo clean_exit=$?
```

</details>

Checker now catches both breaks; clean sheets still pass. Rendering the top and `s2d_mpdda` headless to look at them.

*[Render sheets to SVG headless (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff/schematic/xschem && R=/var/tmp/render && mkdir -p $R && which xvfb-run >/dev/null && for c in gf180mcu_IOPadSingle2Diff s2d_mpdda unit_r2; do PWD=$(pwd) PDK_ROOT=/foss/pdks PDK=gf180mcuD timeout 60 xvfb-run -a xschem -q --rcfile $(pwd)/xschemrc --command "xschem zoom_full; xschem print svg $R/$c.svg; xschem exit closewindow force" $(pwd)/$c.sch >/dev/null 2>&1; done; ls -la $R; python3 -c "import cairosvg" 2>&1 | tail -1
```

</details>

*[Convert SVG to PNG (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/render && python3 -c "
import cairosvg
for c in ['gf180mcu_IOPadSingle2Diff','s2d_mpdda']:
    cairosvg.svg2png(url=c+'.svg', write_to=c+'.png', output_width=1800, background_color='white')
" 2>&1 | tail -2; ls *.png
```

</details>

*[Read gf180mcu_IOPadSingle2Diff.png (in the cloud container; image shown to the assistant).  
Read s2d_mpdda.png (in the cloud container; image shown to the assistant).]*

*[Fix stubs, regenerate, check, re-render (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros/gf180mcu_IOPadSingle2Diff && python3 - <<'EOF'
p='scripts/gen_xschem.py'; s=open(p).read()
old="""        for pin, net in zip(order, nets):
            dx, dy = xform(*geo[pin], 0, flip)
            sh.stub(x + dx, y + dy, dx, dy, net)
        return"""
new="""        for pin, net in zip(order, nets):
            dx, dy = xform(*geo[pin], 0, flip)
            if abs(dx) >= 100:      # side pins of a box symbol: always horizontal stubs
                sh.stub(x + dx, y + dy, dx, 0, net)
            else:
                sh.stub(x + dx, y + dy, dx, dy, net)
        return"""
assert old in s; s=s.replace(old,new)
old2="""    for (pin, dx0, dy0), net in zip(pins, nets):
        dx, dy = xform(dx0, dy0, rot, flip)
        sh.stub(x + dx, y + dy, dx, dy, net)"""
new2="""    pinnet = {pn: net for (pn, _, _), net in zip(pins, nets)}
    for (pin, dx0, dy0), net in zip(pins, nets):
        dx, dy = xform(dx0, dy0, rot, flip)
        if pin == 'B' and 'S' in pinnet and 'fet' in model:
            sdx, sdy = xform(*[(a, b) for (n, a, b) in pins if n == 'S'][0], rot, flip)
            if pinnet['S'] == net:   # bulk on its source: a wire along the source lead
                sh.wire(x + dx, y + dy, x + sdx, y + sdy, net)
            else:                    # bulk elsewhere: a long stub, its label clear of the device text
                sh.stub(x + dx, y + dy, dx, dy, net, length=80)
            continue
        sh.stub(x + dx, y + dy, dx, dy, net)"""
assert old2 in s; s=s.replace(old2,new2)
s=s.replace("Style: DRAFT. Devices are placed in rows (PMOS on top, NMOS below, mirror pairs flipped), every terminal ends in a\nshort stub with a net label",
"Style: DRAFT. Devices are placed in rows (PMOS on top, NMOS below, mirror pairs flipped), every terminal ends in a\nshort stub with a net label (a MOS bulk on its own source is wired to the source instead)")
open(p,'w').write(s)
EOF
python3 -I scripts/gen_xschem.py >/dev/null && python3 -I scripts/check_xschem.py | tail -1; cd schematic/xschem && R=/var/tmp/render; for c in gf180mcu_IOPadSingle2Diff s2d_mpdda; do PWD=$(pwd) PDK_ROOT=/foss/pdks PDK=gf180mcuD timeout 60 xvfb-run -a xschem -q --rcfile $(pwd)/xschemrc --command "xschem zoom_full; xschem print svg $R/$c.svg; xschem exit closewindow force" $(pwd)/$c.sch >/dev/null 2>&1; done; cd $R && python3 -c "
import cairosvg
for c in ['gf180mcu_IOPadSingle2Diff','s2d_mpdda']: cairosvg.svg2png(url=c+'.svg', write_to=c+'.png', output_width=1800, background_color='white')"
```

</details>

*[Read s2d_mpdda.png (in the cloud container; image shown to the assistant).  
Read gf180mcu_IOPadSingle2Diff.png (in the cloud container; image shown to the assistant).]*

Both sheets read cleanly now. Listing the sheets that still place the old symbol.

*[Find stale sheets and BOM in other rc files (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/macros && grep -l "gf180mcu_IOPadSingle2Diff.sym\|InputEnable" -r gf180mcu_IOPadSingle2Diff --include=*.sch | grep -v schematic/xschem; grep -rl "gf180mcu_IOPadSingle2Diff" --include=*.sch . | grep -v "^./gf180mcu_IOPadSingle2Diff/" ; grep -n "IOPadSingle2Diff" gf180mcu_IOPadSingle2Diff/testbenches/xschem/xschemrc gf180mcu_IOPadSingle2Diff/verification/cace/templates/xschemrc 2>/dev/null | head -3; head -c3 gf180mcu_IOPadSingle2Diff/testbenches/xschem/xschemrc | od -c | head -1; head -c3 gf180mcu_IOPadSingle2Diff/verification/cace/templates/xschemrc | od -c | head -1
```

</details>

The 8 xschem sheets and symbols are written and every one netlists back equal to `netlist/source`; all are draft-style, with nets joined by labels rather than wires. Nothing was committed.

**Files written** (`macros/gf180mcu_IOPadSingle2Diff/`):
- `schematic/xschem/*.sch` and `*.sym` for `unit_r2`, `s2d_mpdda`, `s2d_mpdda_pd`, `s2d_bias_diodes`, `s2d_bias_tree`, `s2d_en`, `s2d_pad_in` and `gf180mcu_IOPadSingle2Diff`.
  - The old top `.sch`/`.sym` are replaced; the new top has pins `DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b`.
  - In the top, `en_3v3_b` is an unwired port and `Rsub` carries `lvs_ignore=open`.
  - `s2d_pad_in` places the vendored `gf180_cm_io__asig_in.sym`, which was not modified.
- `schematic/xschem/xschemrc`: I removed a UTF-8 byte-order mark at the start of the file. With it, xschem failed silently (exit status 1, no netlist written); without it, it works.
- `scripts/gen_xschem.py` builds the sheets from the source netlists. It follows your later updates: `s2d_en`, `en_b`, and the new pad block.
- `scripts/check_xschem.py` netlists each sheet with xschem and compares it device by device against the source (model, nets in terminal order, sizes, port order). It also compares the sheet's own pin names. Without that extra check it missed a renamed port: xschem takes the `.subckt` header from the `.sym`, so a renamed sheet port only shows in its pin-info line.

**Checker result:** 8 of 8 sheets pass, exit status 0.

| Sheet | Devices | Ports |
| --- | --- | --- |
| `unit_r2` | 8 | 7 |
| `s2d_mpdda` | 22 | 13 |
| `s2d_mpdda_pd` | 5 | 15 |
| `s2d_bias_diodes` | 4 | 6 |
| `s2d_bias_tree` | 8 | 9 |
| `s2d_en` | 3 | 4 |
| `s2d_pad_in` | 3 | 6 |
| `gf180mcu_IOPadSingle2Diff` | 5 | 12 |

No log file was written; rerun with `python3 -I scripts/check_xschem.py --log <file>` to get one. Its generated netlists go to `/var/tmp/check_xschem_*`.

To test the checker, I broke a copy three ways and each was caught with exit status 1: a renamed port in `unit_r2`, one wrong internal label in `s2d_mpdda` (on `XLN`'s drain), and a wrong W in `s2d_bias_tree`.

**Drafts:** all 8 sheets. Devices sit in rows with mirror pairs flipped, every terminal ends in a short stub with a net label, and a MOS bulk that sits on its own source is wired to that source. I rendered the top and `s2d_mpdda` headless (SVG/PNG in `/var/tmp/render`, not in the repo); after two fixes nothing overlaps.

**Stale sheets** still placing the old symbol and the `InputEnable` front end, not fixed:
- `testbenches/xschem/gf180mcu_IOPadSingle2Diff_tb_dc.sch`
- `verification/cace/templates/gf180mcu_IOPadSingle2Diff_tb_input.sch`

**Netlist differences for you:**
- **Junction areas:** the PDK transistor symbols always write ad/as/pd/ps (plus nrd/nrs and par). The source netlists have none, so simulating the xschem netlist adds junction capacitance the source netlists don't have. The checker deliberately ignores these parameters.
- **Vendored pad cell:** I did not round-trip `gf180_cm_io__asig_in.sch` against its vendored netlist.

**Tooling:** xschem in this container first failed to start for lack of `libtcl8.6`/`libtk8.6`; I installed both with apt-get before your repair message arrived.
