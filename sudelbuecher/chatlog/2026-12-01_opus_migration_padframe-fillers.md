<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session padframe-fillers

Session `session_01XU3KH6t685VSjQV4ALLhtT`, Claude (model not named: no model identifiers in repository files).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included. Redacted: model identifiers.
Times are Europe/Berlin. Exported through the record stamped 2026-12-14 18:43; later turns are not in this file.

## Turn 1 — 2026-12-01 23:02

**User:**

You are the session `padframe-fillers` of the gf180mcuD migration. Read `docs/launch/COMMON_RULES.md` (sections 3 and 4 apply; the design sections are background) and then `docs/launch/PADFRAME_FILLER_TASK.md` on the branch `migration` of this repository, completely, and follow them. Create your branch `claude/padframe-fillers` from `migration` and push only there and to your notes folder on `sudel_buecher`. When your report is pushed, tell the coordinator session (your parent, `@parent`) with send_message.

**Assistant:**

*[Ran a command (in the cloud container).]*

<details><summary>command</summary>

```sh
git status | head -3 && git fetch origin migration sudel_buecher 2>&1 | tail -2 && git show origin/migration:docs/launch/COMMON_RULES.md
```

</details>

*[Ran a command (in the cloud container; 59 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/migration:docs/launch/PADFRAME_FILLER_TASK.md
```

</details>

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
git log --oneline -1 && git merge-base --is-ancestor HEAD origin/migration && echo anc; git checkout -B claude/padframe-fillers origin/migration 2>&1|tail -1; grep -cE 'APT_OK|FAILED' /foss/setup.log 2>/dev/null; grep -oE 'APT_OK|[A-Z_]*FAILED' /foss/setup.log 2>/dev/null|sort -u; ls $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/ 2>&1 | head; echo PDK_ROOT=$PDK_ROOT
```

</details>

*[Ran a command (in the cloud container; 78 lines of output).]*

<details><summary>command</summary>

```sh
git branch --unset-upstream; (bash scripts/env/repair_setup.sh > /dev/null 2>&1; tail -6 /foss/repair.log) & 
mkdir -p /var/tmp/w && cd /var/tmp/w && git clone -q -b custom_padframe https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza harness 2>&1|tail -2; cd harness && git log --oneline -3 && ls && ls custom_pads handoff scripts 2>/dev/null; wait
```

</details>

*[Ran a command (in the cloud container; 134 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && cat custom_pads/README.md | head -120; wc -l scripts/gen_padframe*.tcl scripts/run_gen_padframe.sh scripts/setup_custom.sh handoff/MINESWEEPING_NOTES.md; cat config.txt | head -60
```

</details>

*[Ran a command (in the cloud container; 82 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && cat handoff/MINESWEEPING_NOTES.md | head -40; grep -n 'proc \|fill\|FILL' scripts/gen_padframe_template.tcl | head -80
```

</details>

Reading the harness pad-frame generator to count fillers between pads; continuing.

*[Ran a command (in the cloud container; 164 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 40,110p scripts/gen_padframe_template.tcl; sed -n 280,372p scripts/gen_padframe_template.tcl
```

</details>

*[Ran a command (in the cloud container; 151 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && grep -n 'place_pad_\(bottom\|right\|top\|left\) \|place_spacers_\|place_corner\|corner\|box values\|box move' scripts/gen_padframe.tcl | sed -n 1,400p | awk '{print}' | cut -c1-110 | grep -v '^\s*[0-9]*:\s*#' | head -150
```

</details>

*[Ran a command (in the cloud container; 57 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 440,720p scripts/gen_padframe.tcl | grep -E 'place_' | awk '{printf "%s %s %s %s | ", $1,$2,$3,$4} NR%3==0{print ""}' | sed 's/place_pad_/P_/g;s/place_spacers_/S_/g;s/gf180mcu_ocd_io__//g'
```

</details>

*[Ran a command (in the cloud container; error).]*

<details><summary>command</summary>

```sh
cd $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/lef && ls; for f in *.lef; do :; done; grep -h -A3 '^MACRO' *.lef | grep -E 'MACRO|SIZE' | paste - - | awk '{print $2, $5, $7}' | column -t
```

</details>

*[Ran a command (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

```sh
cd $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/lef && awk '/^MACRO/{m=$2} /^  SIZE/{print m, $2, $4}' gf180mcu_ocd_io.lef
```

</details>

*[Ran a command (in the cloud container; 38 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 1,60p scripts/run_gen_user_wrappers.sh | grep -v '^#' | head -40; ls scripts/*wrapper* ; grep -n 's16\|an\[' scripts/parse_config.py | head -30; wc -l scripts/parse_config.py
```

</details>

Still mapping how slot wrapper pins are derived from pad positions, then I'll build the inventory table.

*[Ran a command (in the cloud container; 88 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 40,140p scripts/run_gen_user_wrappers.sh | grep -v '^\s*$' | head -90
```

</details>

*[Ran a command (in the cloud container; 52 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && ls magic | head -50; ls -la magic/gf180mcu_padframe.mag 2>&1 | head -2
```

</details>

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
mkdir -p /var/tmp/w/tools && cat > /var/tmp/w/tools/inventory.py <<'EOF'
import sys,re
f=open(sys.argv[1]).read().split('\n')
scale=None;insts=[];cur=None
for l in f:
    if l.startswith('magscale'): a,b=map(int,l.split()[1:3])
    if l.startswith('use '): p=l.split(); cur={'cell':p[1],'inst':p[2]}
    elif l.startswith('transform') and cur: cur['t']=list(map(int,l.split()[1:]))
    elif l.startswith('box') and cur: cur['box']=list(map(int,l.split()[1:])); insts.append(cur); cur=None
# lambda 0.05um? magscale a b: internal unit = lambda*a/b ; gf180 lambda=0.05um
u=0.05*b/a
for i in insts:
    a1,b1,c,d,e,f2=i['t'];x0,y0,x1,y1=i['box']
    xs=[a1*x+b1*y+c for x,y in((x0,y0),(x1,y1))];ys=[d*x+e*y+f2 for x,y in((x0,y0),(x1,y1))]
    i['bb']=[min(xs)*u,min(ys)*u,max(xs)*u,max(ys)*u]
pads=[i for i in insts if 'gf180' in i['cell'] or 'cm_io' in i['cell']]
X=max(i['bb'][2] for i in pads);Y=max(i['bb'][3] for i in pads)
def side(i):
    x0,y0,x1,y1=i['bb']
    if y1-y0>x1-x0+1e-6 and x1<=360: return 'left'
    if y1-y0>x1-x0+1e-6: return 'right'
    if y0<1: return 'bottom'
    return 'top'
out=[]
for s in ['bottom','right','top','left']:
    el=[i for i in pads if side(i)==s and 'cor' not in i['cell'].split('__')[-1][:3]]
    k=0 if s in('bottom','top') else 1
    el.sort(key=lambda i:i['bb'][k])
    gap=[];cells=[]
    for i in el:
        c=i['cell'].split('__')[-1]
        if c.startswith(('fill','brk')): gap.append(i);continue
        cells.append((i,gap));gap=[]
    tail=gap
    for n,(i,g) in enumerate(cells):
        nxt=cells[n+1][1] if n+1<len(cells) else tail
        w=lambda g:sum(j['bb'][k+2]-j['bb'][k] for j in g)
        brk=lambda g:'B' if any('brk' in j['cell'] for j in g) else ''
        lo,hi=i['bb'][k],i['bb'][k+2]
        print(f"{s:6} {i['inst']:16} {i['cell'].split('__')[-1]:10} {lo:8.2f} {hi:8.2f} before {w(g):6.2f}{brk(g):1} after {w(nxt):6.2f}{brk(nxt):1}")
EOF
cd /var/tmp/w/harness && grep -m2 -E 'magscale|tech' magic/gf180mcu_padframe.mag; python3 -I /var/tmp/w/tools/inventory.py magic/gf180mcu_padframe.mag > /var/tmp/w/inv.txt; wc -l /var/tmp/w/inv.txt; grep -E 's16|s15|s17|vss3v3_5|left' /var/tmp/w/inv.txt | head -30
```

</details>

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && grep -n -A4 'pad_s16_an_0' magic/gf180mcu_padframe.mag | head; grep -n -A4 'spacer_74a' magic/gf180mcu_padframe.mag|head -6
```

</details>

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/tools && python3 - <<'EOF'
import re
s=open('inventory.py').read()
s=s.replace("u=0.05*b/a","u=0.005\nW={l.split()[0].split('__')[-1]:float(l.split()[1]) for l in open('/var/tmp/w/widths.txt')}")
s=s.replace("x0,y0,x1,y1=i['box']","cn=i['cell'].split('__')[-1]; x0,y0,x1,y1=0,0,W.get(cn,75)*200,(355 if cn=='cor' else 350)*200")
open('inventory.py','w').write(s)
EOF
awk '/^MACRO/{m=$2} /^  SIZE/{print m, $2}' $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/lef/gf180mcu_ocd_io.lef > /var/tmp/w/widths.txt; echo "gf180_cm_io__asig_in 75" >>/var/tmp/w/widths.txt; echo "gf180_cm_io__asig_out 75" >>/var/tmp/w/widths.txt
cd /var/tmp/w/harness && python3 -I /var/tmp/w/tools/inventory.py magic/gf180mcu_padframe.mag > /var/tmp/w/inv.txt; awk '{print $1}' /var/tmp/w/inv.txt|sort|uniq -c; grep -E 'left' /var/tmp/w/inv.txt
```

</details>

*[Ran a command (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/tools && python3 - <<'EOF'
s=open('inventory.py').read()
s=s.replace("""    if y1-y0>x1-x0+1e-6 and x1<=360: return 'left'
    if y1-y0>x1-x0+1e-6: return 'right'
    if y0<1: return 'bottom'
    return 'top'""","""    if x1-x0>y1-y0+1e-6 and x0<=1: return 'left'
    if x1-x0>y1-y0+1e-6: return 'right'
    if y0<=1: return 'bottom'
    return 'top'""")
open('inventory.py','w').write(s)
EOF
cd /var/tmp/w/harness && python3 -I /var/tmp/w/tools/inventory.py magic/gf180mcu_padframe.mag > /var/tmp/w/inv.txt; awk '{print $1}' /var/tmp/w/inv.txt|sort|uniq -c; grep -E 'left' /var/tmp/w/inv.txt
```

</details>

Inventory extracted: on the left side every pad pitch is 170 µm (75 µm pad + 95 µm of fillers). Now checking what layers a filler cell holds, to see what area an absorbed filler frees.

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && G=$PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds; ls $G; cat > tools/layers.py <<'EOF'
import klayout.db as db, sys
ly=db.Layout(); ly.read(sys.argv[1])
for name in sys.argv[2:]:
    c=ly.cell(name)
    print(name, c.bbox().to_dtype(ly.dbu))
    for li in ly.layer_indexes():
        r=db.Region(c.begin_shapes_rec(li))
        if r.is_empty(): continue
        r.merge(); b=r.bbox().to_dtype(ly.dbu)
        print('  ',ly.get_info(li), round(r.area()*ly.dbu**2,1), b)
EOF
python3 -c 'import klayout.db' 2>&1; ls $G/*.gds* | head -3
```

</details>

*[Ran a command (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I tools/layers.py $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds gf180mcu_ocd_io__fill10 2>&1 | head -40
```

</details>

*[Ran a command (in the cloud container; 100 lines of output).]*

<details><summary>command</summary>

```sh
ls macros/gf180_cm_io/ macros/gf180_cm_io/docs; sed -n 1,80p macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md
```

</details>

*[Ran a command (in the cloud container; 89 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 150,230p scripts/gen_padframe_template.tcl; grep -n 'template\|place_pad\|spacer\|width\|75' scripts/parse_config.py | head -40
```

</details>

*[Ran a command (in the cloud container; 91 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 230,330p scripts/parse_config.py | grep -v '^\s*#' | grep -v '^\s*$' | head -80; grep -n 's16_an\|an_1\b' scripts/gen_padframe_template.tcl | head
```

</details>

*[Ran a command (in the cloud container; 19 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && ls custom_pads/tools; grep -n '75\|350\|width' custom_pads/tools/pad_edge_check.py custom_pads/tools/pad_abutment_check_custom.tcl | head -30; wc -l custom_pads/tools/*
```

</details>

*[Ran a command (in the cloud container; 19 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && grep -rl 'fill10' validate netlist verilog scripts 2>/dev/null | head; grep -c 'fill10\|fill5' verilog/rtl/*padframe* netlist/*/*padframe* 2>/dev/null | head; sed -n 1,40p validate/run_lvs_padframe.sh | grep -v '^#' | grep -v '^$' | head -25
```

</details>

*[Ran a command (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && timeout 120 git clone -q --depth 1 https://gitea.osmocom.org/no2/gf180mcu_no2_chipalooza_3__usb_tests slot15 2>&1 | tail -2; cd slot15 && git log --oneline -1 && ls && find . -name '*.gds*' -o -name '*.lef' | head; cat README* 2>/dev/null | head -60
```

</details>

*[Ran a command (in the cloud container; 55 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/slot15 && ls doc mag py tcl xschem verilog | head -60; python3 -I - <<'EOF'
import klayout.db as db
ly=db.Layout(); ly.read('final/gds/slot_15.gds')
t=ly.top_cell(); print(t.name, t.bbox().to_dtype(ly.dbu))
for i in t.each_inst():
    c=ly.cell(i.cell_index); print(' ',c.name, i.dcplx_trans, c.dbbox())
EOF
```

</details>

*[Ran a command (in the cloud container; 52 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/slot15 && grep -n -i -B2 -A12 'fstx\|pad' doc/design.md | head -80
```

</details>

*[Ran a command (in the cloud container; 35 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I tools/layers.py slot15/final/gds/slot_15.gds pad_rails fstx_test 2>&1 | head -40; grep -E '^\s*PIN' slot15/final/lef/slot_15.lef | head -30 | tr '\n' ' '
```

</details>

*[Ran a command (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
git show origin/claude/h-harness:docs/migration/h-harness/SUMMARY.md 2>/dev/null | grep -n -i -A3 'padframe\|overlay\|minutes\|wrappers' | head -60
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
git fetch -q origin claude/h-harness && git show FETCH_HEAD:docs/migration/h-harness/SUMMARY.md | grep -n -i 'padframe\|overlay\|min\b\|minutes\| s)' | head -30
```

</details>

*[Ran a command (in the cloud container; 21 lines of output).]*

<details><summary>command</summary>

```sh
git show FETCH_HEAD:docs/migration/h-harness/SUMMARY.md | sed -n 14,27p; git show FETCH_HEAD --stat | head -5; git ls-tree -r --name-only FETCH_HEAD | grep -i 'h-harness\|test_build' | head
```

</details>

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF'
import klayout.db as db
ly=db.Layout(); ly.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds')
c=ly.cell('gf180mcu_ocd_io__fill10')
for L in [(36,0),(34,0),(42,0)]:
    r=db.Region(c.begin_shapes_rec(ly.layer(*L))).merged()
    edge=[p.bbox().to_dtype(ly.dbu) for p in r.each() if p.bbox().left<=0 and p.bbox().right>=10/ly.dbu]
    print(L, r.count(), 'spanning both edges:', [(round(b.bottom,2),round(b.top,2)) for b in edge][:20])
print([ (c2.name) for c2 in [ly.cell(i.cell_index) for i in c.each_inst()]])
EOF
ls /home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/ /home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/mag 2>&1 | head
```

</details>

*[Ran a command (in the cloud container; 31 lines of output).]*

<details><summary>command</summary>

```sh
mkdir -p /var/tmp/w/proto/mag && cd /var/tmp/w/proto/mag && cat > mkrails.tcl <<'EOF'
drc off
crashbackups stop
units microns
snap internal
load gf180mcu_ocd_io__fill10 -silent
select top cell
expand
flatten gf180_cm_io__fill10_rails
load gf180_cm_io__fill10_rails
select top cell
box values 0 0 10 350
erase *,-m3,-via3,-m4,-via4,-m5
puts "TYPES [what -list]"
property FIXED_BBOX "0 0 2000 70000"
save gf180_cm_io__fill10_rails
load gf180mcu_ocd_io__fill5 -silent
select top cell
expand
flatten gf180_cm_io__fill5_rails
load gf180_cm_io__fill5_rails
box values 0 0 5 350
erase *,-m3,-via3,-m4,-via4,-m5
property FIXED_BBOX "0 0 1000 70000"
save gf180_cm_io__fill5_rails
quit -noprompt
EOF
export PDK=gf180mcuD; timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc mkrails.tcl 2>&1 | grep -v '^\s*$' | tail -15; ls; grep -E '^<<|^use|FIXED' gf180_cm_io__fill10_rails.mag | head -20
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/proto/mag && rm -f *.mag && sed -i 's/^erase \*.*/erase *,-m3,-via3,-m4,-via4,-m5\nerase mvnmoscap,mvpmoscap,nmoscap,pmoscap,m1,m2,via1,via2\nerase labels/' mkrails.tcl && sed -i 's/"0 0 2000 70000"/"0 0 10 350"/;s/"0 0 1000 70000"/"0 0 5 350"/' mkrails.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc mkrails.tcl 2>&1 | grep -iv 'moving label\|^\s*$' | tail -5; for f in *.mag; do echo $f; grep -E '^<<|FIXED|magscale' $f | tr '\n' ' '; echo; done
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/proto/mag && awk '/<< mvnmoscap >>/{f=1;next} /<</{f=0} f' gf180_cm_io__fill10_rails.mag | head -3; awk '/<< metal1 >>/{f=1;next} /<</{f=0} f' gf180_cm_io__fill10_rails.mag | head -3
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/proto/mag && rm -f *.mag && python3 - <<'EOF'
s=open('mkrails.tcl').read()
s=s.replace("erase mvnmoscap,mvpmoscap,nmoscap,pmoscap,m1,m2,via1,via2\n","foreach t {mvnmoscap mvpmoscap m1 m2 via1 via2 mvnmos mvpmos} {catch {erase $t}}\n")
s=s.replace("box values 0 0 10 350\n","box values -1 -1 11 351\n").replace("box values 0 0 5 350\n","box values -1 -1 6 351\n")
open('mkrails.tcl','w').write(s)
EOF
timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc mkrails.tcl >mk.log 2>&1; grep -i 'error\|unrecog' mk.log | head -5; for f in *.mag; do echo $f; grep -E '^<<|FIXED' $f | tr '\n' ' '; echo; done
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/proto/mag && for f in *.mag; do awk '/^<< mvnmoscap >>/{s=1;next} /^<</{s=0} !s' $f > t && mv t $f; grep -E '^<<' $f | tr '\n' ' '; echo; done
```

</details>

*[Ran a command (in the cloud container; 35 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && H=/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io; ls $H/*; diff <(ls -R custom_pads/gf180_cm_io) <(ls -R $H) | head; grep -n 's16_an\|^s15_an' config.txt | head
```

</details>

*[Ran a command (in the cloud container; 25 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && H=/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io; rm -rf custom_pads/gf180_cm_io/{gds,lef,mag,spice,verilog} && cp -r $H/* custom_pads/gf180_cm_io/; M=custom_pads/gf180_cm_io/mag; head -8 $M/gf180_cm_io__asig_out.mag; grep -n '^use\|^<< \|FIXED\|^transform' $M/gf180_cm_io__asig_out.mag | head -20; grep -n 'module' custom_pads/gf180_cm_io/verilog/gf180_cm_io.v
```

</details>

Building the 170 µm wide test pad (gutted output pad + rails-only fillers) in the scratch harness clone.

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && M=custom_pads/gf180_cm_io/mag && cp /var/tmp/w/proto/mag/*_rails.mag $M/ && python3 - <<'EOF'
M='custom_pads/gf180_cm_io/mag/'
s=open(M+'gf180_cm_io__asig_out.mag').read()
uses=''
x=15000
for i in range(9):
    uses+=f"use gf180_cm_io__fill10_rails  ext_{i}\ntimestamp 0\ntransform 1 0 {x} 0 1 0\nbox 0 0 2000 70000\n"; x+=2000
uses+=f"use gf180_cm_io__fill5_rails  ext_9\ntimestamp 0\ntransform 1 0 {x} 0 1 0\nbox 0 0 1000 70000\n"; x+=1000
assert x==34000
s=s.replace('<< labels >>',uses+'<< labels >>',1)
s=s.replace('string FIXED_BBOX 0 0 15000 70000','string FIXED_BBOX 0 0 34000 70000')
s=s.replace('rect -2042 -2010 17042 72010','rect -2042 -2010 36042 72010')
open(M+'gf180_cm_io__asig_out_w.mag','w').write(s)
v='custom_pads/gf180_cm_io/verilog/gf180_cm_io.v'
t=open(v).read(); i=t.index('module gf180_cm_io__asig_out'); blk=t[i:t.index('endmodule',i)+9]
open(v,'a').write('\n// 170 um wide variant (prototype, padframe-fillers)\n'+blk.replace('gf180_cm_io__asig_out','gf180_cm_io__asig_out_w')+'\n')
EOF
grep -n 'GDS\|string' $M/gf180_cm_io__asig_out_w.mag | head; sed -i 's/^s16_an\[1\]:\tgf180_cm_io__asig_out\t/s16_an[1]:\tgf180_cm_io__asig_out_w\t/' config.txt; grep -n '^s16_an' config.txt
grep -n 'place_spacers_left 75' scripts/gen_padframe_template.tcl && sed -i 's/^place_spacers_left 75$/# place_spacers_left 75  (absorbed by the 170 um wide pad s16_an[1], prototype padframe-fillers)/' scripts/gen_padframe_template.tcl && grep -n 'spacers_left 75' scripts/gen_padframe_template.tcl
```

</details>

*[Ran a command (in the cloud container; 27 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -i '/^string GDS_\(END\|FILE\|START\)/d' custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w.mag && grep -nE '^(clean-config|config|padframe|wrappers|clean-padframe|clean)[a-z-]*:' -A6 Makefile | head -50
```

</details>

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && mkdir -p ../logs && (make clean-config > ../logs/clean-config.log 2>&1; echo rc $?; make config > ../logs/config.log 2>&1; echo rc $?; grep -c 'Bad pad type' ../logs/config.log; grep -n 'asig_out_w\|spacers_left 75' scripts/gen_padframe.tcl | head; time (timeout 1200 make padframe > ../logs/padframe.log 2>&1); echo rc $?) 2>&1 | tail -12; grep -c . ../logs/padframe.log; grep -iE "couldn't be read|Bad cell|error" ../logs/padframe.log | sort | uniq -c | head
```

</details>

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && echo "gf180_cm_io__asig_out_w 170" >> ../widths.txt && python3 -I ../tools/inventory.py magic/gf180mcu_padframe.mag > ../inv_proto.txt; diff ../inv.txt ../inv_proto.txt; grep -n 'Moving label\|s16' ../logs/padframe.log | head
```

</details>

*[Ran a command (in the cloud container; 51 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 1,65p custom_pads/tools/pad_abutment_check_custom.tcl | grep -v '^#' | head -50
```

</details>

*[Ran a command (in the cloud container; 21 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > ../logs/abut.log 2>&1 </dev/null; grep -E 'CUSTOM_|custom_bad|ABUT gf180_cm' ../logs/abut.log | cut -c1-200; (time timeout 1200 make wrappers > ../logs/wrappers.log 2>&1) 2>&1 | grep real; grep -ciE 'error' ../logs/wrappers.log; grep -c '^flabel\|^rlabel' magic/slot16_wrapper.mag; git stash -q 2>/dev/null; true
```

</details>

Pad-frame build and wrappers both passed with the wide pad (slot 16 wrapper still has 63 labels). I ran a stray `git stash` in the scratch clone by mistake; restoring it now.

*[Ran a command (in the cloud container; 22 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git stash list | head -3 && git stash pop -q && git status --short | head -20
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git diff --stat -- config.txt scripts/gen_padframe_template.tcl magic/slot16_wrapper.mag magic/slot15_wrapper.mag magic/slot17_wrapper.mag magic/gf180mcu_padframe.mag | tail -5; diff <(git show HEAD:magic/slot16_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot16_wrapper.mag | sort) | head -20
```

</details>

*[Ran a command (in the cloud container; 21 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git diff magic/slot16_wrapper.mag | grep '^[-+]' | head -20; git diff --stat magic/gf180mcu_padframe.mag
```

</details>

*[Ran a command (in the cloud container; error).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness/custom_pads/gf180_cm_io/mag && mkdir -p /var/tmp/w/proto/gds && cat > /var/tmp/w/proto/wgds.tcl <<'EOF'
drc off
crashbackups stop
gds library true
load gf180_cm_io__fill10_rails
gds write /var/tmp/w/proto/gds/fill10_rails.gds
gds library false
load gf180_cm_io__asig_out_w
gds write /var/tmp/w/proto/gds/gf180_cm_io__asig_out_w.gds
quit -noprompt
EOF
timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc /var/tmp/w/proto/wgds.tcl > /var/tmp/w/logs/wgds.log 2>&1 </dev/null; ls -la /var/tmp/w/proto/gds; python3 -I - <<'EOF'
import klayout.db as db
a=db.Layout(); a.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds')
b=db.Layout(); b.read('/var/tmp/w/proto/gds/fill10_rails.gds')
ca=a.cell('gf180mcu_ocd_io__fill10'); cb=b.cell('gf180_cm_io__fill10_rails')
for L in [(42,0),(40,0),(46,0),(41,0),(81,0)]:
    ra=db.Region(ca.begin_shapes_rec(a.layer(*L))); rb=db.Region(cb.begin_shapes_rec(b.layer(*L)))
    print(L,'xor area um2', round((ra^rb).area()*a.dbu**2,4), 'area', round(ra.area()*a.dbu**2,1))
print('layers in rails cell', sorted({(b.get_info(l).layer,b.get_info(l).datatype) for l in b.layer_indexes() if not db.Region(cb.begin_shapes_rec(l)).is_empty()}))
EOF
```

</details>

*[Ran a command (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF'
import klayout.db as db
a=db.Layout(); a.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds')
b=db.Layout(); b.read('/var/tmp/w/proto/gds/gf180_cm_io__asig_out_w.gds')
print('top', [c.name for c in b.top_cells()], b.top_cell().dbbox())
for n in ['10','5']:
  ca=a.cell('gf180mcu_ocd_io__fill'+n); cb=b.cell('gf180_cm_io__fill%s_rails'%n)
  for L in [(42,0),(40,0),(46,0),(41,0),(81,0)]:
    ra=db.Region(ca.begin_shapes_rec(a.layer(*L))); rb=db.Region(cb.begin_shapes_rec(b.layer(*L)))
    print('fill'+n,L,'xor um2', round((ra^rb).area()*a.dbu**2,4), 'area', round(ra.area()*a.dbu**2,1))
  print(' layers', sorted({(b.get_info(l).layer,b.get_info(l).datatype) for l in b.layer_indexes() if not db.Region(cb.begin_shapes_rec(l)).is_empty()}))
EOF
```

</details>

*[Ran a command (in the cloud container; 39 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 -I custom_pads/tools/pad_edge_check.py --pins /var/tmp/w/proto/gds/gf180_cm_io__asig_out_w.gds gf180_cm_io__asig_out_w > ../logs/edge_w.log 2>&1; grep -v '^WARN' ../logs/edge_w.log | cut -c1-220 | head -20; sed -n 20,50p custom_pads/tools/pad_edge_check.py | cut -c1-160
```

</details>

Prototype checks done (rails in the wide pad XOR-identical to the PDK fillers; edge check fails only on its hard-coded 75 µm). Now quick look at slot 15's `fstx_test` pins, then writing the report.

*[Ran a command (in the cloud container; 22 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/slot15/mag && grep -A1 '^flabel\|^rlabel' fstx_test.mag | grep -B1 '^port' | grep label | awk '{print $NF}' | sort -u | tr '\n' ' '; echo; grep -E '^use (fstx_test|pad_rails)' -A3 slot_15.mag | head -20
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 -I - <<'EOF'
import re
f=open('magic/chipalooza_frame.mag').read().split('\n')
lay=None;hits={}
for l in f:
    if l.startswith('<< '): lay=l[3:-3]
    if l.startswith('use '): lay=None
    if lay and l.startswith('rect '):
        x0,y0,x1,y1=[int(v)*0.005 for v in l.split()[1:5]]
        # absorbed zones: left side x<352, y 1722-1817 (gap 75) and 1892-1987 (gap 74); s15 gaps 2232-2327, 2402-2497
        for z in [(1722,1817),(1892,1987),(2232,2327),(2402,2497)]:
            if x0<352 and y1>z[0] and y0<z[1]: hits.setdefault((lay,z),[]).append((x0,y0,x1,y1))
for k,v in hits.items(): print(k,len(v),v[:3])
print('done')
EOF
```

</details>

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && gh api repos/RTimothyEdwards/gf180mcu_ocd_chipalooza/contents/scripts/gen_padframe_template.tcl -H 'Accept: application/vnd.github.raw' > up_tmpl.tcl 2>/dev/null; wc -l up_tmpl.tcl; diff <(grep -E 'place_spacers|proc place' up_tmpl.tcl) <(grep -E 'place_spacers|proc place' harness/scripts/gen_padframe_template.tcl) | head; gh api repos/RTimothyEdwards/gf180mcu_ocd_chipalooza/commits?per_page=1 --jq '.[0].sha[0:7]+" "+.[0].commit.committer.date' 2>&1 | head -2
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && timeout 60 curl -sfL https://raw.githubusercontent.com/RTimothyEdwards/gf180mcu_ocd_chipalooza/main/scripts/gen_padframe_template.tcl -o up_tmpl.tcl; wc -l up_tmpl.tcl; diff <(grep -E 'place_spacers|proc place|fill' up_tmpl.tcl) <(grep -E 'place_spacers|proc place|fill' harness/scripts/gen_padframe_template.tcl | grep -v 'absorbed') | head; timeout 60 git ls-remote https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza main
```

</details>

Upstream (`fd1c3ba`) has the same spacer logic. Writing the inventory table and report now.

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
mkdir -p /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && cd /var/tmp/w && python3 -I - > /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/FILLER_INVENTORY.md <<'EOF'
rows=[l.split() for l in open('/var/tmp/w/inv.txt')]
print("# Filler inventory of the generated pad frame\n")
print("Source: `magic/gf180mcu_padframe.mag` of `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` @ `c66d733`, as built by")
print("`make clean-config config padframe` (unchanged config); parsed by `inventory.py` (in the notes folder on `sudel_buecher`).")
print("Positions in chip um along the side (x for bottom/top, y for left/right); 'below/left gap' is the filler run on the lower-coordinate side.")
print("Every gap is 9 x fill10 + fill5 (95 um, left/right) or 12 x fill10 + fill5 + 2 x fill1 (127 um, bottom/top), except at the corners")
print("(extra fill1) and where marked **brk**: there the gap holds a `brk5` ring break (power-domain split), which must stay; 90 um of it can go.\n")
print("'Max width alone' = 75 + both gaps (neighbours unmoved, both gaps taken whole); two neighbouring wide pads must split the gap between them.\n")
print("| Side | Pad | Cell | from | to | gap below/left | gap above/right | max width alone |")
print("| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |")
for r in rows:
    side,inst,cell,lo,hi=r[0],r[1],r[2],float(r[3]),float(r[4])
    b=r[6];a=r[8]
    def v(s):
        brk=s.endswith('B'); x=float(s.rstrip('B')); return (x-5 if brk else x), (f"{x:.0f} **brk**" if brk else f"{x:.0f}")
    bv,bs=v(b);av,as_=v(a)
    name=inst.replace('pad_','')
    hl='**' if name.startswith(('s15','s16')) else ''
    print(f"| {side} | {hl}{name}{hl} | {cell} | {lo:.0f} | {hi:.0f} | {bs} | {as_} | {75+bv+av:.0f} |")
EOF
grep -c '^| ' /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/FILLER_INVENTORY.md; grep 's1[56]_' /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/FILLER_INVENTORY.md; grep brk /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/FILLER_INVENTORY.md | tail -4
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
D=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype; mkdir -p $D && cd /var/tmp/w/harness && cp custom_pads/gf180_cm_io/mag/gf180_cm_io__fill10_rails.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__fill5_rails.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w.mag /var/tmp/w/proto/mag/mkrails.tcl /var/tmp/w/tools/inventory.py $D/ && git diff -- config.txt scripts/gen_padframe_template.tcl > $D/harness_prototype.diff && cat $D/harness_prototype.diff | grep '^[-+]' ; cp /var/tmp/w/inv.txt $D/inventory_baseline.txt; cp /var/tmp/w/inv_proto.txt $D/inventory_prototype.txt; du -sh $D
```

</details>

*[Ran a command (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
D=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype; cp /var/tmp/w/widths.txt $D/ && sed -i "s#open('/var/tmp/w/widths.txt')#open(sys.argv[2])#" $D/inventory.py && cd /var/tmp/w/harness && python3 -I $D/inventory.py magic/gf180mcu_padframe.mag $D/widths.txt | diff - $D/inventory_prototype.txt && echo same; ls -la $D | awk '{print $5,$9}'
```

</details>

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
grep -n '12805\|13910' docs/migration/coordinator/STATUS.md | cut -c1-250 | head -4
```

</details>

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 88,100p docs/migration/coordinator/STATUS.md | cut -c1-300
```

</details>

*[Wrote REPORT.md (in the cloud container; 1 lines of output).]*

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
s=s.replace("Metal3 to Metal5 rails over all of it (14 bands of DVDD/DVSS/VDD/VSS as in the pad, tap windows for Via2 everywhere since\nnothing else is there)","Metal3 to Metal5 rails over all of it (the ring's rail bands from y 70 to 348.4, the same as in the pad; Via2 taps possible\neverywhere, since nothing else is on Metal2 there)")
open(p,'w').write(s)
EOF
grep -c 'rail bands from y 70' REPORT.md; cat > SUMMARY.md <<'EOF'
# Session padframe-fillers: summary

Feasibility study, not a production change. The full report with assumptions, the pass / fail table, the five answers
and the rerun commands is `REPORT.md` in this folder; the per-pad filler table is `FILLER_INVENTORY.md`; prototype files
are in `prototype/`. Logs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

In short: every pad of the harness frame sits between 95 um (left/right) or 127 um (top/bottom) of plain fillers. A wider
custom pad that absorbs one 95 um gap (170 um wide) went through `make config`, `make padframe` and `make wrappers` of the
fork with a one-line template change and no other pad moved; the two custom-pad checks fail only on their hard-coded
75 um. A clean harness change is about 80 to 120 lines (2 to 4 hours) and needs the harness maintainer's acceptance.
A 170 um pad has about 33400 um2 free against 13910 / 12805 um2 needed: the class-AB buffer fits.

No circuit was changed; the three first criteria do not apply.
EOF
cd /home/user/gf180_cm_ip__single2diff2single && git add docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: feasibility report on wider custom pads from absorbed pad-frame fillers, inventory, prototype

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3; do git push -q -u origin claude/padframe-fillers 2>&1 | tail -2 && break; sleep 3; done; git log --oneline -1
```

</details>

Report pushed. Now the notes folder and chat log on `sudel_buecher`.

*[Ran a command (in the cloud container; 22 lines of output).]*

<details><summary>command</summary>

```sh
git worktree add -q ../sudel origin/sudel_buecher 2>&1|tail -1; cd ../sudel && git checkout -q -B sudel_buecher origin/sudel_buecher && ls sudelbuecher/chatlog | head -5; ls sudelbuecher/logs/migration | head -30; sed -n 1,30p sudelbuecher/chatlog/export_chatlog.py | grep -iE 'usage|argv|arg' | head
```

</details>

*[Ran a command (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs && cp /var/tmp/w/logs/*.log $N/outputs/ && cp /var/tmp/w/inv.txt $N/outputs/inventory_baseline.txt && cp /var/tmp/w/inv_proto.txt $N/outputs/inventory_prototype.txt && cat > $N/RUNLOG.md <<'EOF'
# RUNLOG padframe-fillers

## 2026-12-01 (about 22:00 to 23:00 UTC)

- Read `docs/launch/COMMON_RULES.md` and `docs/launch/PADFRAME_FILLER_TASK.md` (branch `migration`, `b0c2642` fetched).
  Branch `claude/padframe-fillers` created from `origin/migration`.
- Container setup had failed (`SRC_APT_FAILED MAGIC_FAILED NETGEN_FAILED`); `bash scripts/env/repair_setup.sh` fixed it
  (Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, `magic+PDK tech: ok`, 67 s).
- Cloned the harness fork `custom_padframe` @ `c66d733` into a scratch directory. Read `custom_pads/README.md`,
  `handoff/MINESWEEPING_NOTES.md`, `scripts/gen_padframe_template.tcl` (spacer procedures: 95 um left/right, 127 um
  top/bottom), `scripts/parse_config.py` (template substitution), `scripts/run_gen_user_wrappers.sh` (slot boxes).
- Filler inventory from the committed `magic/gf180mcu_padframe.mag` (`inventory.py`; first attempt used the `.mag` box
  lines, wrong, then the LEF widths with the transforms): `outputs/inventory_baseline.txt`.
- Filler cell content from the PDK GDS: rails Metal3-5 y 70-348.4, MOS decap (poly about 1490 um2 per fill10) y 64-350.
- Slot 15 (`gitea.osmocom.org/no2/gf180mcu_no2_chipalooza_3__usb_tests` @ `bb56245`): `fstx_test` x2 (75 x 151 um),
  `pad_rails`, `pad_rails_shift`, `asw_5v0` inside the slot at its left edge; `fstx_test` ports read from its `.mag`.
- Prototype: rails-only fillers (`mkrails.tcl`; Magic `erase *,-m3,...` left `mvnmoscap` and Metal1; a per-type erase
  removed Metal1, `mvnmoscap` removed by `awk` on the `.mag`). Wide pad `gf180_cm_io__asig_out_w` (170 um) as a text
  copy of the gutted `asig_out.mag` plus ten filler instances; first version kept `GDS_*` properties (would write the old
  GDS), removed. `config.txt` and one template line changed.
- `make clean-config config padframe wrappers`: all rc 0, `padframe.log` only `open_source couldn't be read` (known);
  inventory diff: only `vss3v3_5` gap and `s16_an_1` changed; slot 16 wrapper labels identical (63).
- By mistake ran `git stash` in the scratch harness clone after the wrappers step; `git stash pop` restored it at once
  (scratch clone only, nothing pushed anywhere).
- Abutment and edge checks fail on the hard-coded 75 um, as expected (`outputs/abut.log`, `outputs/edge_w.log`).
- KLayout XOR of the rails-only fillers (as written into the wide pad's GDS) against the PDK fillers on 42/40/46/41/81:
  0.0 um2 each.
- Upstream `main` `fd1c3ba` template: same spacer lines (raw file over HTTPS; the GitHub API refused the repository).
- Report `docs/migration/padframe-fillers/REPORT.md` pushed on `claude/padframe-fillers` (`8c198c6`).
EOF
ls $N/outputs
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
ls -t ~/.claude/projects/*/*.jsonl | head -3; tail -3 /home/user/sudel/sudelbuecher/chatlog/README.md
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher/chatlog && O=2026-12-01_opus_migration_padframe-fillers.md && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl $O "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] 2>&1 | tail -2; wc -c $O; printf '\n[%s](%s)\n: Migration session padframe-fillers (`docs/launch/PADFRAME_FILLER_TASK.md` on `migration`): feasibility of wider custom pads absorbing the harness pad-frame fillers (filler inventory of all 80 pads, a 170 um wide prototype pad through make padframe/wrappers of the fork, required script changes, slot 15 transmitter cells, area for slot 16). Report on branch `claude/padframe-fillers`, notes `../logs/migration/padframe-fillers/`.\n' $O $O >> README.md; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG, tool outputs, chat log

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git log --oneline -1 origin/sudel_buecher
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && git fetch -q origin sudel_buecher && git status -sb | head -1 && git ls-tree --name-only origin/sudel_buecher sudelbuecher/logs/migration/padframe-fillers/
```

</details>

Everything is pushed. Notifying the coordinator.

*[Called ToolSearch (0 lines of output).  
Called mcp__claude-code-remote__send_message (1 lines of output).]*

Making a custom pad wider by taking the room of the filler cells beside it works, and it's easy on the harness side. A 170 µm wide test pad went through the harness fork's `make config`, `make padframe` and `make wrappers` with no other pad moving. The report is pushed and the coordinator has been told.

1. **Filler inventory:** every pad is separated from the next by plain filler cells: 95 µm on the left and right sides, 127 µm on top and bottom. The slot 16 and slot 15 pads (left side) each have 95 µm on both sides, so a single pad could reach 265 µm. Two of the left/right gaps contain a ring-break cell (`brk5`) that must stay; there only 90 µm can go. The table for all 80 pads is in `FILLER_INVENTORY.md`.
2. **Script changes:** about 80–120 lines, roughly 2–4 hours:
   - `parse_config.py`: read the declared pad width.
   - `gen_padframe_template.tcl`: the four `place_spacers_*` procedures take a trim amount.
   - The two custom-pad checks: allow widths other than 75 µm.

   Risk to other slots is low: with no wide pad declared, the generated script is unchanged. The wide pad has to carry the supply rails (Metal3–5) across its full width. The harness maintainer must accept the change, because it breaks the current rule that a custom pad is 75 × 350 µm.
3. **Prototype:** the gutted output pad widened to 170 µm at `s16_an[1]`, with rails copied from the PDK fillers (layer-by-layer comparison: 0.0 µm² difference).
   - `make config`, `make padframe` and `make wrappers` all succeeded.
   - Only that pad and the gap beside it changed position; every other pad stayed put.
   - The slot 16 wrapper's 63 labels are identical to before.
   - The bond pad stays where it was, so the package and bonding are unaffected.
   - The two custom-pad checks fail, but only because they hard-code 75 µm.
4. **Slot 15:** each of its two USB transmitter cells (75 × 151 µm) would fit in one absorbed gap beside its pad. That needs slot 15's designer to build a custom pad library, add nine pins toward the slot and redo the slot layout. Proposed split with no overlap:
   - `s16_an[1]` takes the gap toward `vss3v3_5`.
   - `s16_an[0]` takes the gap between the two slot 16 pads.
   - Slot 15 takes the two gaps on the far side of its pads.
   - The gap between `s16_an[0]` and `s15_an[1]` stays filled.
5. **What it buys slot 16:** one absorbed 95 µm gap adds about 25,400 µm² under the rails (Metal1/Metal2 free). A 170 µm pad then has about 33,400 µm² free, against 13,910 µm² (output pad) and 12,805 µm² (input pad) needed before routing. The class-AB buffer fits with room for routing. This is an area count from the filler geometry, not a placed layout.

**Not run:** pad-frame extraction and LVS, and DRC of the wide pad. Absorbed gaps lose the fillers' built-in supply decoupling capacitors.

In the scratch clone of the harness I ran a `git stash` by mistake and restored it right away; nothing was pushed to the harness.

Files are in `docs/migration/padframe-fillers/` on `claude/padframe-fillers`:
- `REPORT.md`
- `FILLER_INVENTORY.md`
- `prototype/`

Run log, tool outputs and chat log are on `sudel_buecher` under `sudelbuecher/logs/migration/padframe-fillers/`.

## Turn 2 — 2026-12-01 23:13

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>3 unread notifications (message from another Claude session: 3)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (32 lines of output).]*

*[Ran a command (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
git fetch -q origin migration && git log --oneline -4 origin/migration && git diff 9643a4e origin/migration -- docs/launch/PADFRAME_FILLER_TASK.md | grep '^[+-]' | cut -c1-400
```

</details>

The guidance is confirmed in the task file on `migration` (`4977c1b`, `32dbab3`, `6fbb5ef`). Attaching the harness fork for push, then implementing the per-pad, per-side filler parameter there.

*[Called mcp__claude-code-remote__add_repo (error).]*

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && for p in pad_SDO pad_s1_an_0 pad_gpio_8 pad_s16_an_0; do grep -A2 "^use .* $p\b" magic/gf180mcu_padframe.mag | grep transform | sed "s/^/$p /"; done
```

</details>

*[Ran a command (in the cloud container; 149 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- config.txt scripts/gen_padframe_template.tcl && git status --short | grep -v '^ M archive\|^ M magic\|^ M verilog\|^ M netlist\|^ M xschem' | head; sed -n 80,230p scripts/parse_config.py | grep -v '^\s*$'
```

</details>

*[Ran a command (in the cloud container; 91 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && grep -n 'tcl_lines\|tcl_in_file\|tcl_out_file' scripts/parse_config.py | head; sed -n "$(grep -n 'Prepare the gen_padframe' scripts/parse_config.py | cut -d: -f1),\$p" scripts/parse_config.py | head -80
```

</details>

*[Ran a command (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && grep -n 'tcl_out_file\|tcl_lines:' scripts/parse_config.py | tail -4; sed -n "$(grep -n "with open(tcl_out_file, 'w')" scripts/parse_config.py | cut -d: -f1),+6p" scripts/parse_config.py; grep -n 'analog_pad_types *=' scripts/parse_config.py; grep -n 'project_path *=' scripts/parse_config.py
```

</details>

*[Ran a command (in the cloud container; 54 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -n 1,19p custom_pads/tools/pad_edge_check.py; sed -n 50,67p custom_pads/tools/pad_edge_check.py; sed -n 50,65p custom_pads/tools/pad_abutment_check_custom.tcl
```

</details>

*[Ran a command (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -b padframe-fillers/absorb-fillers && cat > custom_pads/tools/make_wide_pad.py <<'EOF'
# SPDX-License-Identifier: Apache-2.0
# make_wide_pad.py --- widen a custom pad by absorbing pad-frame filler stripes (10 um each) on either side.
# usage: python3 -I make_wide_pad.py <custom pad lib dir> <cell> <lo> <hi>
#   lo: stripes on the pad-local low-x side (x -10*lo..0), hi: on the high-x side (x 75..75+10*hi).
#   Writes mag/<cell>_w<lo>_<hi>.mag: the pad's own .mag (pad-local coordinates unchanged, so pins and the bond pad stay
#   where they are) plus gf180_cm_io__fill10_rails instances (Metal3-5 and Via3/4 of gf180mcu_ocd_io__fill10, nothing
#   below), abutment box (-10*lo, 0, 75+10*hi, 350); and verilog/<cell>_w<lo>_<hi>.v (the module, renamed).
#   The free area under the rails (Metal1, Metal2, devices) is for the pad's own circuits.
#   config.txt then names the cell with "absorb=<lo>,<hi>" (scripts/parse_config.py checks the width).
import sys, os, re
lib, cell, lo, hi = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
new = f'{cell}_w{lo}_{hi}'
s = open(os.path.join(lib, 'mag', cell + '.mag')).read()
if 'string FIXED_BBOX 0 0 15000 70000' not in s:
    sys.exit(f'{cell}: abutment box is not 0 0 75 350')
s = re.sub(r'^string GDS_(START|END|FILE) .*\n', '', s, flags=re.M)   # Magic must write the cell from the .mag
uses = ''
xs = [-2000 * (k + 1) for k in range(lo)] + [15000 + 2000 * k for k in range(hi)]
for k, x in enumerate(xs):
    uses += (f'use gf180_cm_io__fill10_rails  absorbed_{k}\ntimestamp 0\n'
             f'transform 1 0 {x} 0 1 0\nbox 0 0 2000 70000\n')
s = s.replace('<< labels >>', uses + '<< labels >>', 1) if '<< labels >>' in s else s.replace('<< properties >>', uses + '<< properties >>', 1)
s = s.replace('string FIXED_BBOX 0 0 15000 70000', f'string FIXED_BBOX {-2000 * lo} 0 {15000 + 2000 * hi} 70000')
s = re.sub(r'(<< checkpaint >>\nrect) (-?\d+) (-?\d+) (-?\d+) (-?\d+)',
           lambda m: f'{m.group(1)} {int(m.group(2)) - 2000 * lo} {m.group(3)} {int(m.group(4)) + 2000 * hi} {m.group(5)}', s)
open(os.path.join(lib, 'mag', new + '.mag'), 'w').write(s)
vtext = ''
for f in sorted(os.listdir(os.path.join(lib, 'verilog'))):
    if f.endswith('.v'): vtext += open(os.path.join(lib, 'verilog', f)).read()
m = re.search(r'^module[ \t]+' + re.escape(cell) + r'\b.*?^endmodule', vtext, re.M | re.S)
if not m: sys.exit(f'no verilog module {cell}')
open(os.path.join(lib, 'verilog', new + '.v'), 'w').write(
    f'// {new}: {cell} widened by {lo} + {hi} absorbed filler stripes (custom_pads/tools/make_wide_pad.py)\n'
    + re.sub(r'^module[ \t]+' + re.escape(cell), 'module ' + new, m.group(0)) + '\n')
print(new, 'abutment', -10 * lo, 0, 75 + 10 * hi, 350)
EOF
cp /var/tmp/w/proto/mag/gf180_cm_io__fill10_rails.mag custom_pads/gf180_cm_io/mag/ && rm -f custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__fill5_rails.mag && git checkout -q -- custom_pads/gf180_cm_io/verilog/gf180_cm_io.v && for c in asig_in asig_out; do python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io gf180_cm_io__$c 3 3; done; ls custom_pads/gf180_cm_io/mag custom_pads/gf180_cm_io/verilog
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && rm -rf custom_pads/gf180_cm_io/{gds,lef,mag,spice,verilog} && git checkout -q -- custom_pads/gf180_cm_io && cp /var/tmp/w/proto/mag/gf180_cm_io__fill10_rails.mag custom_pads/gf180_cm_io/mag/ && grep -h 'FIXED_BBOX\|GDS_' custom_pads/gf180_cm_io/mag/*.mag; for c in asig_in asig_out; do python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io gf180_cm_io__$c 3 3; done; git status --short custom_pads
```

</details>

Now the `parse_config.py` changes.

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 - <<'EOF'
p='scripts/parse_config.py'; s=open(p).read()
old="idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)$')"
assert old in s
s=s.replace(old,"""idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)(?:[ \\t]+absorb=([0-9]+),([0-9]+))?[ \\t]*$')

# Wide custom pads (optional 4th field "absorb=<lo>,<hi>" of an s<N>_an[k] line):
# the pad takes the room of <lo> filler stripes (10 um each, gf180mcu_ocd_io__fill10)
# on its pad-local low-x side and <hi> on its high-x side.  Its abutment box must
# then be (-10*lo, 0, 75+10*hi, 350) (checked against FIXED_BBOX of its .mag), and
# the spacer runs beside it in gen_padframe.tcl are shortened by as many stripes.
# Without the field a pad must be 75 um wide, as before.
def custom_pad_abutment(cellname):
    for lib in sorted(os.listdir(custom_pads_path)) if os.path.isdir(custom_pads_path) else []:
        magfile = os.path.join(custom_pads_path, lib, 'mag', cellname + '.mag')
        if os.path.isfile(magfile):
            with open(magfile, 'r') as ifile:
                bmatch = re.search(r'^string FIXED_BBOX (-?[0-9]+) (-?[0-9]+) (-?[0-9]+) (-?[0-9]+)', ifile.read(), re.M)
            if bmatch:
                # magscale 1 10 in gf180mcuD: 200 internal units per um
                return tuple(int(x) / 200 for x in bmatch.groups())
    return None
""")
old2="""            signal_name = imatch.group(4)
            padlist[slot_index, pin_index] = [pad_type, signal_name]"""
assert old2 in s
s=s.replace(old2,"""            signal_name = imatch.group(4)
            absorb = (int(imatch.group(5) or 0), int(imatch.group(6) or 0))
            if pad_type in custom_pad_types:
                abut = custom_pad_abutment(pad_type)
                want = (-10.0 * absorb[0], 0.0, 75.0 + 10.0 * absorb[1], 350.0)
                if abut != want:
                    print('Error:  custom pad ' + pad_type + ' of s' + slot_index + '_an[' + pin_index + '] has abutment box '
                          + str(abut) + ', but absorb=' + str(absorb[0]) + ',' + str(absorb[1]) + ' needs ' + str(want))
                    bad_pad_types += 1
            elif absorb != (0, 0):
                print('Error:  absorb= is only for custom pads (s' + slot_index + '_an[' + pin_index + '] is ' + pad_type + ')')
                bad_pad_types += 1
            padlist[slot_index, pin_index] = [pad_type, signal_name, absorb]""")
old3="""with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:"""
assert old3 in s
s=s.replace(old3,"""# Shorten the spacer runs beside wide custom pads.  Pad-local low x faces the
# previous spacer run on the bottom and right sides (placed east resp. north,
# rotation 0 resp. 270) and the next one on the top and left sides (rotation
# 180 resp. 90).  A run shared by two wide pads loses the stripes of both.
spacer_trim = {}
placerex = re.compile(r'^place_pad_(bottom|right|top|left)[ \\t]+pad_s([0-9]+)_an_([0-9]+)[ \\t]')
spacerex = re.compile(r'^place_spacers_(bottom|right|top|left)[ \\t]+([0-9]+)')
for k, line in enumerate(tcl_lines):
    pmatch = re.match(placerex, line)
    if not pmatch:
        continue
    side = pmatch.group(1)
    lo, hi = padlist[pmatch.group(2), pmatch.group(3)][2]
    before, after = (lo, hi) if side in ('bottom', 'right') else (hi, lo)
    for trim, rng in ((before, range(k - 1, -1, -1)), (after, range(k + 1, len(tcl_lines)))):
        if trim == 0:
            continue
        j = next(j for j in rng if re.match(spacerex, tcl_lines[j]))
        spacer_trim[j] = spacer_trim.get(j, 0) + trim
for j, trim in spacer_trim.items():
    words = tcl_lines[j].split()
    if len(words) == 2:
        words.append('0')
    tcl_lines[j] = ' '.join(words[:3]) + ' ' + str(trim) + '\t;# ' + str(trim) + ' fill10 absorbed by wide pad(s)'

with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:""")
open(p,'w').write(s)
EOF
grep -n 'bad_pad_types = 0' scripts/parse_config.py; grep -n "padlist\[" scripts/parse_config.py | head
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && grep -n '= padrec$\|, *signal_name *= *\(padrec\|entry\)' scripts/parse_config.py; python3 - <<'EOF'
p='scripts/gen_padframe_template.tcl'; s=open(p).read()
for side,n in (('bottom',12),('top',12),('right',9),('left',9)):
    old=f"proc place_spacers_{side} {{idx {{extra 0}}}} {{\n    for {{set i 0}} {{$i < {n}}} {{incr i}} {{"
    assert old in s, side
    s=s.replace(old,f"""proc place_spacers_{side} {{idx {{extra 0}} {{trim 0}}}} {{
    # trim: fill10 stripes taken by wide custom pads beside this run (parse_config.py, absorb=)
    if {{$trim > {n}}} {{
        puts stderr "Bad spacer trim: spacer run $idx has {n} fill10, $trim requested"
        set trim {n}
    }}
    for {{set i 0}} {{$i < [expr {n} - $trim]}} {{incr i}} {{""")
s=s.replace("# Top and bottom: 127um = 12x fill10, 1x fill5, 2x fill1\n# Left and right: 95um = 9x fill10, 1x fill5\n",
 "# Top and bottom: 127um = 12x fill10, 1x fill5, 2x fill1\n# Left and right: 95um = 9x fill10, 1x fill5\n# minus \"trim\" fill10 stripes where a wide custom pad absorbs them (config.txt absorb=)\n")
open(p,'w').write(s)
EOF
git diff --stat scripts/
```

</details>

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs2 && mkdir -p $L && make clean-config >$L/a0_clean.log 2>&1; make config >$L/a0_config.log 2>&1; echo cfg $?; git diff --stat scripts/gen_padframe.tcl; git diff scripts/gen_padframe.tcl | grep '^[-+]place' | head; make padframe > $L/a0_padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad" $L/a0_padframe.log; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths.txt > $L/inv_a0.txt; diff /var/tmp/w/inv.txt $L/inv_a0.txt && echo PLACEMENT_SAME
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && diff <(git show HEAD:magic/gf180mcu_padframe.mag | grep -v timestamp) <(grep -v timestamp magic/gf180mcu_padframe.mag) | wc -l; cp magic/gf180mcu_padframe.mag /var/tmp/w/logs2/padframe_a0.mag; diff <(git show HEAD:magic/gf180mcu_padframe.mag | grep -v timestamp) <(grep -v timestamp magic/gf180mcu_padframe.mag) | head -8
```

</details>

With no `absorb=` field, the pad frame comes out identical to the committed one, apart from the known missing logo library. Now testing with both slot 16 pads at 3 stripes per side.

*[Ran a command (in the cloud container; 26 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs2 && sed -i 's/^s16_an\[0\]:\tgf180_cm_io__asig_in\t\ts16_an_0$/s16_an[0]:\tgf180_cm_io__asig_in_w3_3\ts16_an_0\tabsorb=2,3/; s/^s16_an\[1\]:\tgf180_cm_io__asig_out\t\ts16_an_1$/s16_an[1]:\tgf180_cm_io__asig_out_w3_3\ts16_an_1\tabsorb=3,3/' config.txt && grep '^s16' config.txt && make clean-config >/dev/null 2>&1; make config > $L/neg_config.log 2>&1; echo "neg rc $?"; grep -i error $L/neg_config.log; sed -i 's/absorb=2,3/absorb=3,3/' config.txt; make clean-config >/dev/null 2>&1; make config > $L/b_config.log 2>&1; echo "cfg rc $?"; grep -n 'absorbed\|_w3_3' scripts/gen_padframe.tcl; make padframe > $L/b_padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/b_padframe.log; printf 'gf180_cm_io__asig_in_w3_3 135\ngf180_cm_io__asig_out_w3_3 135\n' >> /var/tmp/w/widths.txt; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths.txt > $L/inv_b.txt; diff /var/tmp/w/inv.txt $L/inv_b.txt
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && for p in pad_s16_an_1 pad_s16_an_0 spacer_75a spacer_75f spacer_75g spacer_74a spacer_74c spacer_74d spacer_73a spacer_73f spacer_73g; do grep -A2 "^use .* $p\$" magic/gf180mcu_padframe.mag | grep -E '^use|transform' | tr '\n' ' ' | awk '{print $2, $3, $(NF)/200, $(NF-2)/200}'; done
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype; python3 - <<EOF
p='$P/inventory.py'; s=open(p).read()
s=s.replace("W={l.split()[0].split('__')[-1]:float(l.split()[1]) for l in open(sys.argv[2])}",
"W={l.split()[0].split('__')[-1]:float(l.split()[1]) for l in open(sys.argv[2])}\nX0={l.split()[0].split('__')[-1]:float(l.split()[2]) for l in open(sys.argv[2]) if len(l.split())>2}  # abutment box x0 (wide pads)")
s=s.replace("x0,y0,x1,y1=0,0,W.get(cn,75)*200","x0,y0,x1,y1=X0.get(cn,0)*200,0,(X0.get(cn,0)+W.get(cn,75))*200")
open(p,'w').write(s)
EOF
sed -i 's/^gf180_cm_io__asig_in_w3_3 135$/gf180_cm_io__asig_in_w3_3 135 -30/; s/^gf180_cm_io__asig_out_w3_3 135$/gf180_cm_io__asig_out_w3_3 135 -30/' /var/tmp/w/widths.txt; cp /var/tmp/w/widths.txt $P/widths.txt; cd /var/tmp/w/harness && python3 -I $P/inventory.py magic/gf180mcu_padframe.mag $P/widths.txt > /var/tmp/w/logs2/inv_b.txt; diff /var/tmp/w/inv.txt /var/tmp/w/logs2/inv_b.txt
```

</details>

Now the wrappers step and the two check updates.

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs2 && make wrappers > $L/b_wrappers.log 2>&1; echo wr $?; grep -ci error $L/b_wrappers.log; diff <(git show HEAD:magic/slot16_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot16_wrapper.mag | sort) && echo LABELS_SAME $(grep -cE '^[fr]label' magic/slot16_wrapper.mag); for s in 15 17; do diff <(git show HEAD:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo slot$s same; done
python3 - <<'EOF'
p='custom_pads/tools/pad_abutment_check_custom.tcl'; s=open(p).read()
old='    if {$abut($c) ne $abut($ref)} {lappend why "abutment $abut($c) != $abut($ref)"}'
assert old in s
s=s.replace(old,'''    # A wide pad (config.txt absorb=<lo>,<hi>, custom_pads/tools/make_wide_pad.py) has the abutment box
    # (-10*lo, 0, 75+10*hi, 350): whole fill10 stripes on either side of the 75 x 350 pad.
    lassign $abut($c) ax0 ay0 ax1 ay1
    set lo [expr {-$ax0 / 10.0}]; set hi [expr {($ax1 - 75) / 10.0}]
    if {$ay0 != 0 || $ay1 != 350 || $lo < 0 || $hi < 0 || $lo != int($lo) || $hi != int($hi)} {
        lappend why "abutment $abut($c) is not (-10*lo, 0, 75+10*hi, 350)"
    } elseif {$lo > 0 || $hi > 0} {puts "WIDE $c absorbs [expr int($lo)] + [expr int($hi)] fill10"}''')
old2='foreach d $dirs {foreach f [lsort [glob -nocomplain $d/*.mag]] {lappend files $f; lappend custom [file rootname [file tail $f]]}}'
assert old2 in s
s=s.replace(old2,'''# *_rails.mag are the rails-only filler stripes of the wide pads, not pads
foreach d $dirs {foreach f [lsort [glob -nocomplain $d/*.mag]] {lappend files $f; if {![string match *_rails [file rootname [file tail $f]]]} {lappend custom [file rootname [file tail $f]]}}}''')
s=s.replace('# 2. For each custom pad: its abutment box must equal that of gf180mcu_ocd_io__asig_5p0 (75 x 350 um), and it must have',
            '# 2. For each custom pad: its abutment box must equal that of gf180mcu_ocd_io__asig_5p0 (75 x 350 um), or be widened by\n#    whole fill10 stripes on either side (wide pads, config.txt absorb=), and it must have')
open(p,'w').write(s)
EOF
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/b_abut.log 2>&1 </dev/null; grep -E 'CUSTOM_|SUMMARY|WIDE' $L/b_abut.log | cut -c1-160
```

</details>

The check reads the placed instance's box, which is normalised to 0, so it can't see the sides; switching it to read the cell's own `FIXED_BBOX`.

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs2 && python3 - <<'EOF'
p='custom_pads/tools/pad_abutment_check_custom.tcl'; s=open(p).read()
old='    lassign $abut($c) ax0 ay0 ax1 ay1\n'
s=s.replace(old,'''    # (read from FIXED_BBOX in the .mag: "instance list abutment" is relative to where getcell put the cell)
    set fh [open $path($c) r]; set txt [read $fh]; close $fh
    if {[regexp -line {^string FIXED_BBOX (-?\\d+) (-?\\d+) (-?\\d+) (-?\\d+)} $txt -> ax0 ay0 ax1 ay1]} {
        # magscale 1 10: 200 internal units per um
        foreach v {ax0 ay0 ax1 ay1} {set $v [expr {[set $v] / 200.0}]}
    } else {lassign $abut($c) ax0 ay0 ax1 ay1}
''')
open(p,'w').write(s)
EOF
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/b_abut.log 2>&1 </dev/null; grep -E 'CUSTOM_|SUMMARY|WIDE' $L/b_abut.log | cut -c1-160
```

</details>

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 - <<'EOF'
p='custom_pads/tools/pad_edge_check.py'; s=open(p).read()
rep=[
("# usage: python3 -I pad_edge_check.py [--pins] <custom.gds> <cell> [<pdk gds>]\n",
 "# usage: python3 -I pad_edge_check.py [--pins] [--absorb <lo>,<hi>] <custom.gds> <cell> [<pdk gds>]\n"
 "#   --absorb: a wide pad (config.txt absorb=, custom_pads/tools/make_wide_pad.py): abutment box (-10*lo,0)-(75+10*hi,350);\n"
 "#     a side edge with absorbed stripes is compared with gf180mcu_ocd_io__fill10's edge on the rail layers 42/0 46/0 81/0\n"
 "#     (the rails-only stripes carry nothing else), a side edge without them with the pad's as below.\n"),
("args = [a for a in sys.argv[1:] if a != '--pins']\n",
 "argv = sys.argv[1:]\nlo = hi = 0\nif '--absorb' in argv:\n    k = argv.index('--absorb'); lo, hi = map(int, argv[k + 1].split(',')); del argv[k:k + 2]\n"
 "args = [a for a in argv if a != '--pins']\n"),
("def spans(ly, c, layer, side):\n","def spans(ly, c, layer, side, xw=0.0, xe=None):\n    xe = W if xe is None else xe\n"),
("    b = {'W': db.DBox(-e, 0, e, H), 'E': db.DBox(W - e, 0, W + e, H), 'N': db.DBox(0, H - e, W, H + e)}[side]\n",
 "    b = {'W': db.DBox(xw - e, 0, xw + e, H), 'E': db.DBox(xe - e, 0, xe + e, H), 'N': db.DBox(0, H - e, W, H + e)}[side]\n"),
("if bb.left < -0.16 - e or bb.right > 75.16 + e or bb.bottom < -e or bb.top > 350 + e: bad.append(f'bbox {bb} outside (-0.16,0;75.16,350)')\n",
 "X0, X1 = -10.0 * lo, 75.0 + 10.0 * hi\nlf, cf = load(pdk, 'gf180mcu_ocd_io__fill10')\n"
 "if bb.left < X0 - 0.16 - e or bb.right > X1 + 0.16 + e or bb.bottom < -e or bb.top > 350 + e: bad.append(f'bbox {bb} outside ({X0 - 0.16:g},0;{X1 + 0.16:g},350)')\n"),
("if pr != ['(0,0;75,350)']: bad.append(f'PR boundary 0/0 in top cell: {pr} (PDK pad: [(0,0;75,350)])')\n",
 "if pr != [f'({X0:g},0;{X1:g},350)']: bad.append(f'PR boundary 0/0 in top cell: {pr} (expected [({X0:g},0;{X1:g},350)])')\n"),
("        a, b = spans(lc, cc, L, s), spans(lp, cp, L, s)\n",
 "        if (s == 'W' and lo) or (s == 'E' and hi):\n"
 "            if L not in ((42, 0), (46, 0), (81, 0)): continue\n"
 "            a, b = spans(lc, cc, L, s, X0, X1), spans(lf, cf, L, s, 0.0, 10.0)\n"
 "            if a != b: bad.append(f'side {s} (absorbed stripes) layer {L[0]}/{L[1]}: {a[:6]} != fill10 {b[:6]}')\n"
 "            continue\n"
 "        a, b = spans(lc, cc, L, s, X0, X1), spans(lp, cp, L, s)\n"),
]
for o,n in rep:
    assert o in s, o[:50]
    s=s.replace(o,n)
open(p,'w').write(s)
EOF
grep -n "layers = sorted" custom_pads/tools/pad_edge_check.py
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness/custom_pads/gf180_cm_io/mag && L=/var/tmp/w/logs2 && printf 'drc off\ncrashbackups stop\nload gf180_cm_io__asig_in_w3_3\ngds write %s/asig_in_w3_3.gds\nload gf180_cm_io__asig_out_w3_3\ngds write %s/asig_out_w3_3.gds\nquit -noprompt\n' $L $L > $L/w.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/w.tcl > $L/wgds.log 2>&1 </dev/null; cd /var/tmp/w/harness && for c in asig_in asig_out; do python3 -I custom_pads/tools/pad_edge_check.py --pins custom_pads/gf180_cm_io/gds/gf180_cm_io__$c.gds.gz gf180_cm_io__$c | tail -1; python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 3,3 $L/${c}_w3_3.gds gf180_cm_io__${c}_w3_3 > $L/b_edge_$c.log 2>&1; grep -E 'BAD|SUMMARY' $L/b_edge_$c.log | cut -c1-200; done
```

</details>

The wide pads pass. The plain pads report one problem; checking whether that predates my edit.

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git show HEAD:custom_pads/tools/pad_edge_check.py > /var/tmp/w/edge_orig.py && for c in asig_in asig_out; do python3 -I /var/tmp/w/edge_orig.py --pins custom_pads/gf180_cm_io/gds/gf180_cm_io__$c.gds.gz gf180_cm_io__$c | grep -E 'BAD|SUMM' | cut -c1-200; python3 -I custom_pads/tools/pad_edge_check.py --pins custom_pads/gf180_cm_io/gds/gf180_cm_io__$c.gds.gz gf180_cm_io__$c | grep BAD | cut -c1-200; done
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -i 's/^X0, X1 = -10.0 \* lo, 75.0 + 10.0 \* hi$/X0, X1 = 0.0 - 10.0 * lo, 75.0 + 10.0 * hi\nX0 = X0 + 0.0  # no "-0" in the boundary string/' custom_pads/tools/pad_edge_check.py && sed -i "s/^X0 = X0 + 0.0  # no \"-0\" in the boundary string$/X0 = abs(X0) * -1 if lo else 0.0  # no '-0' in the boundary string/" custom_pads/tools/pad_edge_check.py && grep -n '^X0' custom_pads/tools/pad_edge_check.py; L=/var/tmp/w/logs2; for c in asig_in asig_out; do python3 -I custom_pads/tools/pad_edge_check.py --pins custom_pads/gf180_cm_io/gds/gf180_cm_io__$c.gds.gz gf180_cm_io__$c | tail -1; python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 3,3 $L/${c}_w3_3.gds gf180_cm_io__${c}_w3_3 > $L/b_edge_$c.log 2>&1; tail -1 $L/b_edge_$c.log; done; python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 2,3 $L/asig_in_w3_3.gds gf180_cm_io__asig_in_w3_3 | grep -E 'BAD|SUMM' | cut -c1-150
```

</details>

Both checks now work for plain and wide pads, and reject a wrong `absorb=` value. Committing on the local fork branch in two steps: the mechanism (with config unchanged), then the slot 16 prototype.

*[Ran a command (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 - <<'EOF'
p='custom_pads/tools/pad_edge_check.py'; s=open(p).read()
s=s.replace("X0, X1 = 0.0 - 10.0 * lo, 75.0 + 10.0 * hi\nX0 = abs(X0) * -1 if lo else 0.0  # no '-0' in the boundary string\n","X0, X1 = (-10.0 * lo if lo else 0.0), 75.0 + 10.0 * hi   # (no '-0' in the boundary string)\n")
open(p,'w').write(s)
EOF
python3 -I custom_pads/tools/pad_edge_check.py --pins custom_pads/gf180_cm_io/gds/gf180_cm_io__asig_in.gds.gz gf180_cm_io__asig_in | tail -1; python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 3,3 /var/tmp/w/logs2/asig_in_w3_3.gds gf180_cm_io__asig_in_w3_3 | tail -1
cp config.txt /var/tmp/w/config_proto.txt && git checkout -q -- config.txt && export PDK=gf180mcuD && make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; echo cfg $?; git status --short | grep -v '^ M archive/\|^ M magic/'
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && cat >> custom_pads/README.md <<'EOF'

## Wide custom pads: absorbed filler stripes (`absorb=`)

Every pad of the frame stands between runs of filler cells: 95 um (`9 x fill10 + fill5`) on the left and right sides,
127 um (`12 x fill10 + fill5 + 2 x fill1`) on top and bottom. A custom pad may take some of the `fill10` stripes beside it
and grow by 10 um per stripe, **per pad and per side**, without moving any other pad or its own bond pad:

- `config.txt`: an optional 4th field on the pad's line, `absorb=<lo>,<hi>`: `<lo>` stripes on the pad's pad-local low-x
  side, `<hi>` on its high-x side (pad-local as in the cell: x 0..75 is the pad, y = 350 the core edge). Example:
  `s16_an[1]:  gf180_cm_io__asig_out_w3_3  s16_an_1  absorb=3,3`. Without the field a pad stays 75 um wide.
- The cell's abutment box must be `(-10*lo, 0, 75+10*hi, 350)` (`FIXED_BBOX` of its `.mag`); `scripts/parse_config.py`
  checks it and stops (`make config` exits 1) if the cell and the field disagree.
- `scripts/parse_config.py` shortens the spacer runs beside the pad in `gen_padframe.tcl` (third argument of
  `place_spacers_<side>`, the number of `fill10` left out); a run shared by two wide pads loses the stripes of both, and
  `place_spacers_*` prints `Bad spacer trim` if more stripes are asked than the run has (9 left/right, 12 top/bottom).
  Pad-local low x faces the previous run on the bottom and right sides and the next run on the top and left sides.
- The wide cell must carry the ring's Metal3 to Metal5 rails over its whole width. `tools/make_wide_pad.py <lib> <cell>
  <lo> <hi>` writes `<cell>_w<lo>_<hi>` (`.mag` and verilog module): the pad unchanged plus instances of
  `gf180_cm_io__fill10_rails` (the rails, Via3 and Via4 of `gf180mcu_ocd_io__fill10`, nothing below, XOR 0 against the
  PDK cell), so Metal1, Metal2 and the devices under the absorbed stripes are free for the pad's own circuits. The
  fillers' MOS decoupling between the rails is lost there.
- Checks: `tools/pad_abutment_check_custom.tcl` accepts the widened abutment box (prints `WIDE <cell> absorbs lo + hi`);
  `tools/pad_edge_check.py --absorb <lo>,<hi>` compares an absorbed side edge with `fill10`'s rails.
EOF
git add scripts/parse_config.py scripts/gen_padframe_template.tcl scripts/gen_padframe.tcl custom_pads/tools custom_pads/gf180_cm_io/mag/gf180_cm_io__fill10_rails.mag custom_pads/README.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Wide custom pads: absorb=<lo>,<hi> filler stripes per pad and side

config.txt takes an optional 4th field absorb=<lo>,<hi> on an s<N>_an[k] line:
the custom pad takes <lo> fill10 stripes on its pad-local low-x side and <hi>
on its high-x side.  parse_config.py checks the cell's abutment box
(-10*lo, 0, 75+10*hi, 350) and shortens the spacer runs beside it in
gen_padframe.tcl (new trim argument of place_spacers_*).  Without the field
the generated pad frame is unchanged (placement identical; checked).

custom_pads/tools/make_wide_pad.py writes a widened pad from a 75 um one with
rails-only filler stripes (gf180_cm_io__fill10_rails: Metal3-5, Via3/4 of
gf180mcu_ocd_io__fill10).  pad_abutment_check_custom.tcl and pad_edge_check.py
accept the wider abutment box.  README section 'Wide custom pads'.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1 && git show --stat HEAD | tail -10
```

</details>

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && cp /var/tmp/w/config_proto.txt config.txt && export PDK=gf180mcuD && make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; echo cfg $?; git status --short | grep -v '^ M archive/\|^ D magic/\|^ M magic/'; git diff --stat -- verilog | tail -3
```

</details>

*[Ran a command (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git add config.txt scripts/gen_padframe.tcl verilog/gl/chipalooza_frame_wrapper.v verilog/gl/gf180mcu_padframe.v custom_pads/gf180_cm_io/mag/*_w3_3.mag custom_pads/gf180_cm_io/verilog/*_w3_3.v && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Prototype: slot 16 pads widened by 3 + 3 filler stripes (135 um)

config.txt: s16_an[0] gf180_cm_io__asig_in_w3_3 absorb=3,3, s16_an[1]
gf180_cm_io__asig_out_w3_3 absorb=3,3; the two cells made by
custom_pads/tools/make_wide_pad.py from the placeholder pads of this branch.
make config regenerated gen_padframe.tcl and the two verilog/gl netlists.
Spacer runs 75 and 73 lose 3 fill10, run 74 (between the two pads) 6;
no other pad and neither bond pad moves.  Not for tapeout: placeholder
pads, no gds/lef/spice views of the wide cells yet.  Generated layout
(magic/*.mag) not committed (built without the logo library).

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -3; P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches; mkdir -p $P && git format-patch -q -o $P custom_padframe..HEAD && ls -la $P | awk '{print $5,$9}'
```

</details>

Patches made. Checking they apply cleanly to `custom_padframe` before writing up.

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git worktree add -q /var/tmp/w/applytest c66d733 2>&1 | tail -1; cd /var/tmp/w/applytest && git -c user.name=t -c user.email=t@t am -q /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches/*.patch && git diff --stat 1521c0c HEAD | tail -1; echo "tree-equal: $( [ $(git rev-parse HEAD^{tree}) = $(git -C /var/tmp/w/harness rev-parse 1521c0c^{tree}) ] && echo yes)"; cd /var/tmp/w/harness && git worktree remove --force /var/tmp/w/applytest
```

</details>

Patches reproduce the branch exactly. Updating the report with the parameter, the per-stripe area table and the fork-branch status.

*[Ran a command (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
for n in range(1,10):
    one=6844+2790*n; sym=5728+5580*n
    print(n, 10*n-4, 75+10*n, one, 75+20*n, sym, round(one/13910,2), round(sym/13910,2))
EOF
```

</details>

*[Wrote REPORT.md (in the cloud container; 1 lines of output).]*

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git diff --numstat custom_padframe da54dcf | grep -v rails
```

</details>

*[Ran a command (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
for o,n in [("| +54 |","| +56 / -2 |"),("| +29 |","| +29 / -8 |"),("| +16 |","| +16 / -3 |"),("| +20 |","| +22 / -7 |"),
 ("That is **about 175 lines** in five files","That is **about 180 lines** (plus the README) in five files"),
 ("4. Latch-up spacing between new devices in the strip and the neighbouring pad (`vss3v3_5` is a supply pad without\n   drivers; `s16_an[0]`'s neighbour below is `s16_an[1]`'s strip side, which is ours) [U].",
  "4. Latch-up spacing between new devices in a strip and the pad on the other side of the remaining fillers (with\n   `absorb=0,6`: `vss3v3_5`, a supply pad without drivers, and `s16_an[1]`, ours; 35 um of fillers in between) [U].")]:
    assert o in s, o[:40]; s=s.replace(o,n)
open(p,'w').write(s)
EOF
python3 - <<'EOF'
p='/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/SUMMARY.md'
open(p,'w').write("""# Session padframe-fillers: summary

Feasibility study with a working harness change. Full report (assumptions, pass / fail, the five answers, fork commits,
rerun commands): `REPORT.md` in this folder; per-pad filler table `FILLER_INVENTORY.md`; first prototype in `prototype/`;
the harness change as `git format-patch` files in `fork_patches/` (not pushed: push access to the fork was refused in
this session). Logs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

In short: every pad of the harness frame stands between plain runs of 10 um filler stripes (9 per run on the left and right
sides). A config field `absorb=<lo>,<hi>` per custom pad (stripes per side, checked against the cell's width) lets the
generator shorten the runs beside it; no other pad and no bond pad moves, and without the field the frame is unchanged.
Tested through `make config padframe wrappers` and both custom-pad checks. Needs the harness maintainer's acceptance.
Recommended for slot 16: `absorb=0,6` (135 um), about 23600 um2 free, 1.7x the output pad's 13910 um2, one 56 um strip.

No circuit was changed; the three first criteria do not apply.
""")
EOF
cd /home/user/gf180_cm_ip__single2diff2single && git add docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: absorb=<lo>,<hi> per pad and side (fork patches), stripes-per-side area table, pick 0+6 for slot 16

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1 | tail -1; git log --oneline -1
```

</details>

Now the notes, logs and chat log on `sudel_buecher`.

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs2 && cp /var/tmp/w/logs2/*.log /var/tmp/w/logs2/inv_*.txt $N/outputs2/ 2>/dev/null; rm -f $N/outputs2/wgds.log; cat >> $N/RUNLOG.md <<'EOF'

## 2026-12-01 (about 22:15 to 23:30 UTC): owner's notes of 22:05, 22:10, 22:12

- Coordinator messages relayed the owner's notes; checked them in `docs/launch/PADFRAME_FILLER_TASK.md` on `migration`
  (`4977c1b`, `32dbab3`, `6fbb5ef`): fork writable on own branches; take only as many fillers as needed, table per stripe
  count; the stripe count a parameter per pad and side.
- `add_repo` for `tatzelbrumm/gf180mcu_ocd_chipalooza` with push access: **refused by the session's permission system**.
  Not worked around. Built the change on a local branch `padframe-fillers/absorb-fillers` of the scratch clone and
  exported `git format-patch` files to `docs/migration/padframe-fillers/fork_patches/` on `claude/padframe-fillers`.
- Orientation per side from the padframe transforms: bottom `1 0 c 0 1 f`, right `0 -1 c 1 0 f`, top `-1 0 c 0 -1 f`,
  left `0 1 c -1 0 f`: pad-local low x faces the previous run on bottom/right, the next run on top/left.
- `parse_config.py` (absorb field, FIXED_BBOX width check, spacer trims), template `place_spacers_*` trim argument,
  `make_wide_pad.py` (wide pad = pad `.mag` + rails stripes at x < 0 and x >= 75, negative abutment x0),
  `gf180_cm_io__fill10_rails.mag`, both checks.
- First abutment-check version read `instance list abutment`, which `getcell` normalises to x0 = 0 (reported 0 + 6);
  changed to read `FIXED_BBOX`. First edge-check version printed `(-0,0;75,350)` for plain pads (a false error);
  fixed. First inventory of the wide pads ignored the negative x0; `widths.txt` takes an x0 column now.
- Runs (`outputs2/`): unchanged config -> placement identical, `.mag` differs only by the logo cell; `absorb=2,3` on the
  3 + 3 cell -> `make config` stops; `absorb=3,3` both slot 16 pads -> config, padframe, wrappers rc 0, only the slot 16
  pads and the runs beside them changed, bond pads unmoved, wrapper labels of slots 15/16/17 identical; abutment check
  `custom_bad 0`; edge check ok on both wide and both plain pads.
- Commits on the local fork branch: `da54dcf` (mechanism), `1521c0c` (slot 16 prototype `absorb=3,3`); `git am` of the
  patches on `c66d733` reproduces the tree of `1521c0c`.
- Report updated: stripes-per-side table, pick `absorb=0,6` (135 um) for both slot 16 pads, slot 15 `absorb=8,0`.
  Pushed `29dc75c` on `claude/padframe-fillers`.
EOF
cd /home/user/sudel/sudelbuecher/chatlog && O=2026-12-01_opus_migration_padframe-fillers.md && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl $O "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG and outputs of the parametrised absorb= change, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

I've reworked the pad-frame change so the number of filler stripes absorbed is a setting per pad and per side. It is tested in a local copy of the harness fork, but not pushed there: the session's request for push access to `tatzelbrumm/gf180mcu_ocd_chipalooza` was refused. I didn't try to get around that. The two commits are saved as patch files on my branch for you to push.

**How it's set:** each custom pad's line in `config.txt` takes an optional `absorb=<lo>,<hi>`. The two numbers are 10 µm filler stripes taken on the pad's left and right side as drawn in the pad cell. For example: `s16_an[1]: gf180_cm_io__asig_out_w0_6 s16_an_1 absorb=0,6`.
- `parse_config.py` checks the numbers against the pad cell's actual width. On a mismatch, `make config` stops with an error; I tested this with a deliberately wrong value.
- It then shortens the filler runs beside that pad. A run between two wide pads loses both pads' stripes.
- A new tool, `make_wide_pad.py <lib> <cell> <lo> <hi>`, builds the wide pad: the 75 µm pad unchanged, plus filler stripes that keep only the supply rails (Metal3–5), so the space underneath is free for circuits.
- Both custom-pad checks now accept wide pads.
- Nothing is specific to slot 16. The change is about 180 lines in five files, plus a README section.

**Test results:**
- Without the field, the pad frame comes out the same as the committed one. The only difference is a logo cell missing from this container's PDK.
- With both slot 16 pads at 3 stripes per side, `make config`, `make padframe`, `make wrappers` and both checks pass. Only those two pads and the fillers beside them changed. The bond pads stayed in place, and the slot 15, 16 and 17 wrapper labels are identical.
- Frame extraction, LVS and DRC of a wide pad were not run.

**How many stripes for slot 16** (free area compared with the output pad's 13,910 µm² before routing; my estimate, not a layout):

| Stripes on one side | Pad width | Free area | Ratio | Usable strip |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 125 µm | ~20,800 µm² | 1.49× | 46 µm |
| 6 | 135 µm | ~23,600 µm² | 1.70× | 56 µm |

I recommend 6 stripes on one side for both slot 16 pads (`absorb=0,6`, 135 µm wide). Splitting the same width 3 + 3 gives two 26 µm strips, too narrow for the transistor arrays. 6 on one side gives one 56 µm strip that holds the 52.3 µm six-unit array that fits nowhere in today's pad. Five stripes is the minimum by area alone, but its 46 µm strip doesn't take that array.

Slot 15's two USB transmitter cells would each need 8 stripes on one side of their pads (155 µm wide), with no conflict with slot 16. That needs slot 15's designer, and the whole change needs the harness maintainer's acceptance.

To push the fork branch (it reproduces my local commits exactly, which I checked):
```
git checkout -b padframe-fillers/absorb-fillers custom_padframe
git am docs/migration/padframe-fillers/fork_patches/*.patch
```

The report, summary and patches are pushed on `claude/padframe-fillers`. The run log, tool outputs and chat log are on `sudel_buecher`, and the coordinator has been told.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `SUMMARY.md`
- `fork_patches/`

## Turn 3 — 2026-12-01 23:21

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>3 unread notifications (message from another Claude session: 3)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (32 lines of output).]*

*[Ran a command (in the cloud container; 59 lines of output).]*

<details><summary>command</summary>

```sh
git fetch -q origin migration && git log --oneline -4 origin/migration && git show origin/migration:docs/launch/PADFRAME_FILLER_TASK.md | sed -n '/^## /p' && git show origin/migration:docs/launch/PADFRAME_FILLER_TASK.md | awk '/^## /{n++} END{}' ; git show origin/migration:docs/launch/PADFRAME_FILLER_TASK.md | tail -40; git show origin/migration:docs/launch/COMMON_RULES.md | grep -n -A8 'Wide pads'
```

</details>

*[Ran a command (in the cloud container; 56 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && timeout 120 git clone -q https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza up 2>&1|tail -1; cd up && git log --oneline -1 && ls; grep -n 'custom' scripts/parse_config.py | head -20; grep -n 'custom\|addpath' scripts/gen_padframe_template.tcl | head; sed -n 1,40p scripts/setup_custom.sh | grep -v '^\s*$' | head -30
```

</details>

*[Ran a command (in the cloud container; 95 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && sed -n 40,200p scripts/setup_custom.sh | grep -v '^\s*$' | grep -v '^#\s*$' | head -70; grep -n "idxrex\|analog_pad_types\|Bad pad type\|valid_pad\|pad_type" scripts/parse_config.py | head -20; grep -n 's16_an\|^s1_an' config.txt
```

</details>

*[Ran a command (in the cloud container; 34 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && export PDK=gf180mcuD && git checkout -q -b wide-custom-pads && make clean-config > /dev/null 2>&1; make config > /var/tmp/w/up_orig_config.log 2>&1; echo rc $?; tail -3 /var/tmp/w/up_orig_config.log; git status --short | head; sed -n 40,60p scripts/parse_config.py
```

</details>

*[Ran a command (in the cloud container; 31 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && mkdir -p /var/tmp/w/byte/orig && cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v /var/tmp/w/byte/orig/ && git checkout -q -- . && git status --short | head -3; sed -n 70,95p scripts/parse_config.py; grep -n "^with open(tcl_out_file" -A3 scripts/parse_config.py
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && cat > scripts/wide_pads.py <<'EOF'
#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
#
# wide_pads.py:  wide custom pads that absorb pad-frame filler cells.
#
# Used by parse_config.py.  A dedicated pad line of config.txt may end in an
# optional field "absorb=<n>":
#
#	s16_an[1]:	my_wide_pad		s16_an_1	absorb=3
#
# The pad then takes the room of <n> gf180mcu_ocd_io__fill10 cells (10 um each)
# on EACH side, so it is 75 + 20*n um wide.  The spacer runs on both sides of
# the pad lose <n> fill10 each;  the fill5 (or brk5) and fill1 cells of every
# run stay, so neighbouring pads never abut, and every other pad keeps its
# position.  The bond pad of the wide cell must stay centred (at x 10*n to
# 10*n+75 of its abutment box), so it stays exactly where the 75 um pad was.
# The wide cell must carry the pad ring's Metal3-Metal5 rails over its whole
# width (magic/gf180mcu_padframe_fill10_rails.mag is a rails-only fill10).
#
# Without any "absorb=" field (or with absorb=0) nothing here changes a byte of
# the generated files.

import os
import re

absorbrex = re.compile(r'^absorb=([0-9]+)$')
placerex = re.compile(r'^place_pad_(bottom|right|top|left)[ \t]+pad_s([0-9]+)_an_([0-9]+)[ \t]')
spacerex = re.compile(r'^place_spacers_(bottom|right|top|left)[ \t]+([0-9]+)(?:[ \t]+([0-9s]+))?[ \t]*$')

# fill10 cells per spacer run (scripts/gen_padframe_template.tcl, place_spacers_*)
FILL10_PER_RUN = {'bottom': 12, 'top': 12, 'right': 9, 'left': 9}


def parse_absorb(field):
    """Return the absorbed fill10 count per side of an optional 'absorb=<n>' field."""
    if field is None or field == '':
        return 0
    amatch = re.match(absorbrex, field)
    if not amatch:
        raise ValueError('bad field "' + field + '" (expected absorb=<n>)')
    return int(amatch.group(1))


def pad_width(cellname, project_path):
    """Width in um of a custom pad cell's abutment box, or None if no view is found.
    Looks at FIXED_BBOX of magic/custom_io/<cell>.mag (scripts/setup_custom.sh) and of
    custom_pads/*/mag/<cell>.mag, then at SIZE in a LEF view next to them."""
    dirs = [os.path.join(project_path, 'magic', 'custom_io')]
    cpath = os.path.join(project_path, 'custom_pads')
    if os.path.isdir(cpath):
        dirs += [os.path.join(cpath, d, 'mag') for d in sorted(os.listdir(cpath))]
    for d in dirs:
        magfile = os.path.join(d, cellname + '.mag')
        if os.path.isfile(magfile):
            with open(magfile, 'r') as ifile:
                text = ifile.read()
            bmatch = re.search(r'^string FIXED_BBOX (-?[0-9]+) (-?[0-9]+) (-?[0-9]+) (-?[0-9]+)', text, re.M)
            smatch = re.search(r'^magscale ([0-9]+) ([0-9]+)', text, re.M)
            if bmatch:
                # gf180mcuD: 1 lambda = 0.05 um, internal unit = lambda * a / b
                a, b = (int(smatch.group(1)), int(smatch.group(2))) if smatch else (1, 1)
                return (int(bmatch.group(3)) - int(bmatch.group(1))) * 0.05 * a / b
        leffile = os.path.join(os.path.dirname(d), 'lef', cellname + '.lef')
        if os.path.isfile(leffile):
            with open(leffile, 'r') as ifile:
                lmatch = re.search(r'^\s*SIZE\s+([0-9.]+)\s+BY', ifile.read(), re.M)
            if lmatch:
                return float(lmatch.group(1))
    return None


def check_widths(padlist, project_path):
    """padlist[slot, pin] = [pad_type, signal_name, absorb].  Returns the number of errors."""
    errors = 0
    for (slot, pin), rec in sorted(padlist.items()):
        n = rec[2]
        if n == 0:
            continue
        want = 75 + 20 * n
        width = pad_width(rec[0], project_path)
        name = 's' + slot + '_an[' + pin + ']'
        if width is None:
            print('Warning:  ' + name + ' absorb=' + str(n) + ':  no view of ' + rec[0]
                  + ' found, width not checked (must be ' + str(want) + ' um)')
        elif abs(width - want) > 0.001:
            print('Error:  ' + name + ' absorb=' + str(n) + ' needs a ' + str(want) + ' um wide pad, but '
                  + rec[0] + ' is ' + str(width) + ' um wide')
            errors += 1
    return errors


def spacer_lines(side, idx, extra, trim):
    """The place_pad_<side> lines that place_spacers_<side> would run, with 'trim' fewer fill10."""
    nfill = FILL10_PER_RUN[side]
    lines = []
    def put(i, cell):
        lines.append('place_pad_' + side + ' spacer_' + idx + chr(i + 97) + '\tgf180mcu_ocd_io__' + cell)
    n10 = nfill - trim
    for i in range(n10):
        put(i, 'fill10')
    i = n10
    if side in ('bottom', 'top'):
        put(i, 'fill5'); put(i + 1, 'fill1'); put(i + 2, 'fill1')
        for j in range(15, 15 + int(extra or 0)):
            put(j, 'fill1')
    else:
        if extra == 's':
            put(i, 'brk5')
            extra = 0
        else:
            put(i, 'fill5')
        for j in range(11, 11 + int(extra or 0)):
            put(j, 'fill1')
    return lines


def absorb_fillers(tcl_lines, padlist):
    """Shorten the spacer runs beside wide pads in the lines of gen_padframe.tcl.
    Returns (new lines, number of errors).  Unchanged if no pad absorbs anything."""
    trims = {}
    for k, line in enumerate(tcl_lines):
        pmatch = re.match(placerex, line)
        if not pmatch:
            continue
        n = padlist[pmatch.group(2), pmatch.group(3)][2]
        if n == 0:
            continue
        for rng in (range(k - 1, -1, -1), range(k + 1, len(tcl_lines))):
            j = next(j for j in rng if re.match(spacerex, tcl_lines[j]))
            trims[j] = trims.get(j, 0) + n
    errors = 0
    out = []
    for k, line in enumerate(tcl_lines):
        if k not in trims:
            out.append(line)
            continue
        smatch = re.match(spacerex, line)
        side, idx, extra = smatch.group(1), smatch.group(2), smatch.group(3)
        if trims[k] > FILL10_PER_RUN[side]:
            print('Error:  spacer run ' + idx + ' has ' + str(FILL10_PER_RUN[side]) + ' fill10, wide pads absorb '
                  + str(trims[k]))
            errors += 1
            out.append(line)
            continue
        out.append('# ' + line.strip() + '\t(' + str(trims[k]) + ' fill10 absorbed by wide pads, wide_pads.py)')
        out += spacer_lines(side, idx, extra, trims[k])
    return out, errors
EOF
python3 - <<'EOF'
p='scripts/parse_config.py'; s=open(p).read()
o1="idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)$')"
assert o1 in s
s=s.replace(o1,"""# An optional last field "absorb=<n>" makes a wide custom pad (see wide_pads.py)
idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)(?:[ \\t]+([^ \\t]+))?[ \\t]*$')
import wide_pads
wide_pad_errors = 0""")
o2="""            signal_name = imatch.group(4)
            padlist[slot_index, pin_index] = [pad_type, signal_name]
"""
assert o2 in s
s=s.replace(o2,"""            signal_name = imatch.group(4)
            try:
                absorb = wide_pads.parse_absorb(imatch.group(5))
            except ValueError as err:
                print('Error:  s' + slot_index + '_an[' + pin_index + ']: ' + str(err))
                wide_pad_errors += 1
                absorb = 0
            padlist[slot_index, pin_index] = [pad_type, signal_name, absorb]

wide_pad_errors += wide_pads.check_widths(padlist, project_path)
""")
o3="""with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:"""
assert o3 in s
s=s.replace(o3,"""tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)
wide_pad_errors += errors

with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:""")
o4="print('Done with generating layout Tcl script')"
assert o4 in s
s=s.replace(o4,o4+"""

if wide_pad_errors > 0:
    print('Error:  ' + str(wide_pad_errors) + ' wide pad error(s) (absorb=);  the generated files are not usable.')
    sys.exit(1)""",1)
open(p,'w').write(s)
EOF
git diff --stat
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && grep -n '= entry$\|= padrec$' scripts/parse_config.py; export PDK=gf180mcuD; make clean-config >/dev/null 2>&1; make config > /var/tmp/w/byte/patched_config.log 2>&1; echo rc $?; mkdir -p /var/tmp/w/byte/patched && cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v /var/tmp/w/byte/patched/ && diff -r /var/tmp/w/byte/orig /var/tmp/w/byte/patched && echo BYTE_IDENTICAL; diff <(grep -v '^$' /var/tmp/w/up_orig_config.log) <(grep -v '^$' /var/tmp/w/byte/patched_config.log) && echo LOG_SAME; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; git status --short
```

</details>

*[Ran a command (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && sed -n '/The "s\[x\]_an\[\[y\]\]" entry has two fields/,/^#----/p' config.txt | head -40
```

</details>

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && python3 - <<'EOF'
p='config.txt'; s=open(p).read()
o="""#    B. The "core signal name" is an arbitrary name for the core signal
#	(root name) at each pin.
#
"""
assert o in s
s=s.replace(o,o+"""#    C. Optional, custom pads only:  "absorb=<n>" makes a wide pad that
#	takes the room of <n> gf180mcu_ocd_io__fill10 filler cells on each
#	side (pad width 75 + 20*n um;  bond pad centred, at the position of
#	the 75 um pad;  no other pad moves;  at least the fill5 / brk5 of
#	every spacer run stays).  scripts/parse_config.py checks the pad
#	cell's width.  Up to 9 per side on the left and right edges, 12 on
#	top and bottom, shared with a wide neighbour.  See scripts/wide_pads.py.
#
""")
open(p,'w').write(s)
EOF
cp /var/tmp/w/proto/mag/gf180_cm_io__fill10_rails.mag magic/gf180mcu_padframe_fill10_rails.mag && head -4 magic/gf180mcu_padframe_fill10_rails.mag && cd magic && printf 'drc off\ncrashbackups stop\nload gf180mcu_padframe_fill10_rails\ngds write ../gds/gf180mcu_padframe_fill10_rails.gds\nquit -noprompt\n' > /var/tmp/w/wr.tcl && timeout 120 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc /var/tmp/w/wr.tcl >/dev/null 2>&1 </dev/null; ls -la ../gds/gf180mcu_padframe_fill10_rails.gds | awk '{print $5}'; python3 -I - <<'EOF'
import klayout.db as db
a=db.Layout(); a.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds')
b=db.Layout(); b.read('/var/tmp/w/up/gds/gf180mcu_padframe_fill10_rails.gds')
ca=a.cell('gf180mcu_ocd_io__fill10'); cb=b.top_cell(); print(cb.name, cb.dbbox())
for L in [(42,0),(40,0),(46,0),(41,0),(81,0)]:
    ra=db.Region(ca.begin_shapes_rec(a.layer(*L))); rb=db.Region(cb.begin_shapes_rec(b.layer(*L)))
    print(L,'xor', round((ra^rb).area()*a.dbu**2,4))
print(sorted({(b.get_info(l).layer,b.get_info(l).datatype) for l in b.layer_indexes() if not db.Region(cb.begin_shapes_rec(l)).is_empty()}))
EOF
```

</details>

The rails-only cell XORs to 0 against the PDK filler on all five rail layers. Quick functional check of the upstream script with `absorb=3` and with a malformed field:

*[Ran a command (in the cloud container; 38 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && export PDK=gf180mcuD && git status --short; cp config.txt /var/tmp/w/up_config_doc.txt; sed -i 's/^\(s16_an\[[01]\]:.*\)$/\1\tabsorb=3/' config.txt && grep '^s16_an' config.txt | cat -A | cut -c1-80; make clean-config >/dev/null 2>&1; make config > /var/tmp/w/byte/up_absorb3.log 2>&1; echo rc $?; grep -iE 'warn|error' /var/tmp/w/byte/up_absorb3.log; grep -n -B1 -A1 'absorbed by wide' scripts/gen_padframe.tcl | cut -c1-110 | head; grep -c 'spacer_74' scripts/gen_padframe.tcl; sed -i 's/absorb=3$/absorb=x/' config.txt; make clean-config >/dev/null 2>&1; make config 2>&1 | grep -i error; cp /var/tmp/w/up_config_doc.txt config.txt; make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v /var/tmp/w/byte/; for f in gen_padframe.tcl gf180mcu_padframe.v chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$f /var/tmp/w/byte/$f && echo "$f identical (doc-patched config)"; done; git checkout -q -- archive magic/chipalooza_frame_wrapper.mag magic/gf180mcu_padframe.mag scripts/gen_padframe.tcl verilog; git status --short
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git add magic/gf180mcu_padframe_fill10_rails.mag gds/gf180mcu_padframe_fill10_rails.gds && git $C commit -q -m "Rails-only fill10 for wide custom pads

gf180mcu_padframe_fill10_rails (10 x 350 um, .mag and .gds): the Metal3,
Via3, Metal4, Via4 and Metal5 of gf180mcu_ocd_io__fill10 and nothing
below (no MOS decoupling capacitor, no Metal1/Metal2, no COMP).  A wide
custom pad places it in the room of the fill10 cells it absorbs, so the
pad ring's supply rails run on through the pad while the space under
them is free for the pad's own circuits.  XOR against the PDK fill10 on
42/0, 40/0, 46/0, 41/0, 81/0: 0.0 um2.
$T" && git add scripts/wide_pads.py scripts/parse_config.py && git $C commit -q -m "parse_config.py: optional absorb=<n> for wide custom pads

A dedicated pad line of config.txt may end in absorb=<n>: the custom pad
takes the room of <n> fill10 cells on each side (width 75 + 20*n um, bond
pad centred at the old position).  scripts/wide_pads.py checks the pad
cell's width (FIXED_BBOX of its .mag in magic/custom_io/ or LEF SIZE) and
replaces the place_spacers_<side> line on each side of the pad in
gen_padframe.tcl by the place_pad_<side> lines of that spacer run with
<n> fill10 fewer (a run between two wide pads loses both counts).  The
fill5 / brk5 / fill1 cells of every run stay, no other pad moves.

The template is not changed.  Without any absorb= field the generated
gen_padframe.tcl, gf180mcu_padframe.v and chipalooza_frame_wrapper.v are
byte-identical to those of the unpatched script (checked by diff).
$T" && git add config.txt && git $C commit -q -m "config.txt: document the optional absorb=<n> field (comment only)
$T" && git log --oneline -4
```

</details>

Upstream branch committed (`eeb6596`, `135b8ad`, `5719015`). Now the second branch, on `custom_padframe`, which applies this to the owner's custom-pad setup.

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- . && git clean -fdq custom_pads scripts 2>/dev/null; git status --short | grep -v '^ M archive\|^ M magic\|^ D magic\|^ M verilog' | head; git checkout -q -b wide-custom-pads-cm c66d733 && git fetch -q /var/tmp/w/up wide-custom-pads && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick eeb6596 5719015 2>&1 | tail -2; git log --oneline -3; git status --short | head
```

</details>

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && B=/var/tmp/w/byte_cm && mkdir -p $B/orig $B/patched && git show c66d733:config.txt > $B/config_orig.txt && cp config.txt $B/config_doc.txt && cp $B/config_orig.txt config.txt && make clean-config >/dev/null 2>&1; make config > $B/orig_config.log 2>&1; echo rc $?; cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v $B/orig/; git checkout -q -- . ; git status --short
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && cp /var/tmp/w/up/scripts/wide_pads.py scripts/ && python3 - <<'EOF'
p='scripts/parse_config.py'; s=open(p).read()
o1="idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)$')"
assert o1 in s
s=s.replace(o1,"""# An optional last field "absorb=<n>" makes a wide custom pad (see wide_pads.py)
idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)(?:[ \\t]+([^ \\t]+))?[ \\t]*$')
import wide_pads
wide_pad_errors = 0""")
o2="""            signal_name = imatch.group(4)
            padlist[slot_index, pin_index] = [pad_type, signal_name]
"""
assert o2 in s
s=s.replace(o2,"""            signal_name = imatch.group(4)
            try:
                absorb = wide_pads.parse_absorb(imatch.group(5))
            except ValueError as err:
                print('Error:  s' + slot_index + '_an[' + pin_index + ']: ' + str(err))
                wide_pad_errors += 1
                absorb = 0
            padlist[slot_index, pin_index] = [pad_type, signal_name, absorb]

wide_pad_errors += wide_pads.check_widths(padlist, project_path)
""")
o3="""with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:"""
assert o3 in s
s=s.replace(o3,"""tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)
wide_pad_errors += errors

with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:""")
o4="print('Done with generating layout Tcl script')"
assert o4 in s
s=s.replace(o4,o4+"""

if wide_pad_errors > 0:
    print('Error:  ' + str(wide_pad_errors) + ' wide pad error(s) (absorb=);  the generated files are not usable.')
    sys.exit(1)""",1)
open(p,'w').write(s)
EOF
export PDK=gf180mcuD; B=/var/tmp/w/byte_cm; for cfg in orig doc; do cp $B/config_$cfg.txt config.txt; make clean-config >/dev/null 2>&1; make config > $B/patched_$cfg.log 2>&1; echo "$cfg rc $?"; for f in gen_padframe.tcl gf180mcu_padframe.v chipalooza_frame_wrapper.v; do src=$( [ $f = gen_padframe.tcl ] && echo scripts || echo verilog/gl ); cmp $B/orig/$f $src/$f >/dev/null && echo "  $f identical" || echo "  $f DIFFERS"; done; done; diff $B/orig_config.log $B/patched_orig.log && echo LOG_SAME; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog config.txt; git status --short
```

</details>

Byte-identical on the fork as well, with both the original and the documented `config.txt`. Committing, then the symmetric wide-pad tool and the two checks.

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git add scripts/wide_pads.py scripts/parse_config.py && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "parse_config.py: optional absorb=<n> for wide custom pads

Same change as 135b8ad of the upstream-based branch wide-custom-pads
(scripts/wide_pads.py identical), hooked into this branch's
parse_config.py at the same three places.  Without any absorb= field the
generated gen_padframe.tcl, gf180mcu_padframe.v and
chipalooza_frame_wrapper.v are byte-identical to those of c66d733's
script (checked by cmp, with the original and the documented config.txt).
$T" && cat > custom_pads/tools/make_wide_pad.py <<'EOF'
# SPDX-License-Identifier: Apache-2.0
# make_wide_pad.py --- a wide custom pad for config.txt "absorb=<n>" (scripts/wide_pads.py).
# usage: python3 -I make_wide_pad.py <custom pad lib dir> <cell> <n>
#   Writes <lib>/mag/<cell>_w<n>.mag: the 75 x 350 um pad's own .mag unchanged (pad-local coordinates, pins and bond pad
#   stay; pad at x 0..75) plus <n> instances of magic/gf180mcu_padframe_fill10_rails on each side (x -10n..0 and
#   75..75+10n): the pad ring's Metal3-5 rails, nothing below, so Metal1/Metal2 and devices there are free for the pad's
#   circuits.  Abutment box (-10n, 0, 75+10n, 350): the bond pad is centred.  Also <lib>/verilog/<cell>_w<n>.v.
import sys, os, re
lib, cell, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
new = f'{cell}_w{n}'
s = open(os.path.join(lib, 'mag', cell + '.mag')).read()
if 'string FIXED_BBOX 0 0 15000 70000' not in s:
    sys.exit(f'{cell}: abutment box is not 0 0 75 350')
s = re.sub(r'^string GDS_(START|END|FILE) .*\n', '', s, flags=re.M)   # Magic must write the cell from the .mag
xs = [-2000 * (k + 1) for k in range(n)] + [15000 + 2000 * k for k in range(n)]
uses = ''.join(f'use gf180mcu_padframe_fill10_rails  absorbed_{k}\ntimestamp 0\ntransform 1 0 {x} 0 1 0\n'
               f'box 0 0 2000 70000\n' for k, x in enumerate(xs))
key = '<< labels >>' if '<< labels >>' in s else '<< properties >>'
s = s.replace(key, uses + key, 1)
s = s.replace('string FIXED_BBOX 0 0 15000 70000', f'string FIXED_BBOX {-2000 * n} 0 {15000 + 2000 * n} 70000')
s = re.sub(r'(<< checkpaint >>\nrect) (-?\d+) (-?\d+) (-?\d+) (-?\d+)',
           lambda m: f'{m.group(1)} {int(m.group(2)) - 2000 * n} {m.group(3)} {int(m.group(4)) + 2000 * n} {m.group(5)}', s)
open(os.path.join(lib, 'mag', new + '.mag'), 'w').write(s)
vtext = ''.join(open(os.path.join(lib, 'verilog', f)).read() for f in sorted(os.listdir(os.path.join(lib, 'verilog'))) if f.endswith('.v'))
m = re.search(r'^module[ \t]+' + re.escape(cell) + r'\b.*?^endmodule', vtext, re.M | re.S)
if not m: sys.exit(f'no verilog module {cell}')
open(os.path.join(lib, 'verilog', new + '.v'), 'w').write(
    f'// {new}: {cell} widened by {n} absorbed fill10 on each side (custom_pads/tools/make_wide_pad.py)\n'
    + re.sub(r'^module[ \t]+' + re.escape(cell), 'module ' + new, m.group(0)) + '\n')
print(new, 'abutment', -10 * n, 0, 75 + 10 * n, 350)
EOF
git show da54dcf:custom_pads/tools/pad_abutment_check_custom.tcl > /dev/null && echo ok
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 - <<'EOF'
p='custom_pads/tools/pad_abutment_check_custom.tcl'; s=open(p).read()
o='    if {$abut($c) ne $abut($ref)} {lappend why "abutment $abut($c) != $abut($ref)"}'
assert o in s
s=s.replace(o,'''    # A wide pad (config.txt absorb=<n>, scripts/wide_pads.py) has the abutment box (-10n, 0, 75+10n, 350): <n> fill10
    # on each side of the 75 x 350 um pad, bond pad centred.  Read from FIXED_BBOX in the .mag ("instance list
    # abutment" is relative to where getcell put the cell).
    set fh [open $path($c) r]; set txt [read $fh]; close $fh
    if {[regexp -line {^string FIXED_BBOX (-?\\d+) (-?\\d+) (-?\\d+) (-?\\d+)} $txt -> ax0 ay0 ax1 ay1]} {
        foreach v {ax0 ay0 ax1 ay1} {set $v [expr {[set $v] / 200.0}]}   ;# magscale 1 10: 200 units per um
    } else {lassign $abut($c) ax0 ay0 ax1 ay1}
    set nw [expr {-$ax0 / 10.0}]
    if {$ay0 != 0 || $ay1 != 350 || $nw < 0 || $nw != int($nw) || $ax1 != 75 + 10 * $nw} {
        lappend why "abutment $ax0 $ay0 $ax1 $ay1 is not (-10n, 0, 75+10n, 350)"
    } elseif {$nw > 0} {puts "WIDE $c absorbs [expr int($nw)] fill10 per side"}''')
o2='foreach d $dirs {addpath $d}'
assert o2 in s
s=s.replace(o2,'foreach d $dirs {addpath $d}\naddpath magic   ;# gf180mcu_padframe_fill10_rails of the wide pads')
s=s.replace('# 2. For each custom pad: its abutment box must equal that of gf180mcu_ocd_io__asig_5p0 (75 x 350 um), and it must have',
            '# 2. For each custom pad: its abutment box must equal that of gf180mcu_ocd_io__asig_5p0 (75 x 350 um), or be widened by\n#    n fill10 on each side (wide pads, config.txt absorb=<n>), and it must have')
open(p,'w').write(s)
p='custom_pads/tools/pad_edge_check.py'; s=open(p).read()
rep=[
("# usage: python3 -I pad_edge_check.py [--pins] <custom.gds> <cell> [<pdk gds>]\n",
 "# usage: python3 -I pad_edge_check.py [--pins] [--absorb <n>] <custom.gds> <cell> [<pdk gds>]\n"
 "#   --absorb: a wide pad (config.txt absorb=<n>, custom_pads/tools/make_wide_pad.py): abutment box (-10n,0)-(75+10n,350);\n"
 "#     its side edges are compared with gf180mcu_ocd_io__fill10's edge on the rail layers 42/0 46/0 81/0.\n"),
("args = [a for a in sys.argv[1:] if a != '--pins']\n",
 "argv = sys.argv[1:]\nnw = 0\nif '--absorb' in argv:\n    k = argv.index('--absorb'); nw = int(argv[k + 1]); del argv[k:k + 2]\n"
 "args = [a for a in argv if a != '--pins']\n"),
("def spans(ly, c, layer, side):\n","def spans(ly, c, layer, side, xw=0.0, xe=None):\n    xe = W if xe is None else xe\n"),
("    b = {'W': db.DBox(-e, 0, e, H), 'E': db.DBox(W - e, 0, W + e, H), 'N': db.DBox(0, H - e, W, H + e)}[side]\n",
 "    b = {'W': db.DBox(xw - e, 0, xw + e, H), 'E': db.DBox(xe - e, 0, xe + e, H), 'N': db.DBox(0, H - e, W, H + e)}[side]\n"),
("if bb.left < -0.16 - e or bb.right > 75.16 + e or bb.bottom < -e or bb.top > 350 + e: bad.append(f'bbox {bb} outside (-0.16,0;75.16,350)')\n",
 "X0, X1 = (-10.0 * nw if nw else 0.0), 75.0 + 10.0 * nw   # (no '-0' in the boundary string)\n"
 "lf, cf = load(pdk, 'gf180mcu_ocd_io__fill10')\n"
 "if bb.left < X0 - 0.16 - e or bb.right > X1 + 0.16 + e or bb.bottom < -e or bb.top > 350 + e: bad.append(f'bbox {bb} outside ({X0 - 0.16:g},0;{X1 + 0.16:g},350)')\n"),
("if pr != ['(0,0;75,350)']: bad.append(f'PR boundary 0/0 in top cell: {pr} (PDK pad: [(0,0;75,350)])')\n",
 "if pr != [f'({X0:g},0;{X1:g},350)']: bad.append(f'PR boundary 0/0 in top cell: {pr} (expected [({X0:g},0;{X1:g},350)])')\n"),
("        a, b = spans(lc, cc, L, s), spans(lp, cp, L, s)\n",
 "        if nw:\n"
 "            if L not in ((42, 0), (46, 0), (81, 0)): continue\n"
 "            a, b = spans(lc, cc, L, s, X0, X1), spans(lf, cf, L, s, 0.0, 10.0)\n"
 "            if a != b: bad.append(f'side {s} (absorbed fill10) layer {L[0]}/{L[1]}: {a[:6]} != fill10 {b[:6]}')\n"
 "            continue\n"
 "        a, b = spans(lc, cc, L, s), spans(lp, cp, L, s)\n"),
]
for o,n in rep:
    assert o in s, o[:50]; s=s.replace(o,n)
open(p,'w').write(s)
EOF
for c in asig_in asig_out; do python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io gf180_cm_io__$c 3; done
```

</details>

*[Ran a command (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs3 && mkdir -p $L && sed -i 's/^s16_an\[0\]:\tgf180_cm_io__asig_in\t\ts16_an_0$/s16_an[0]:\tgf180_cm_io__asig_in_w3\ts16_an_0\tabsorb=3/; s/^s16_an\[1\]:\tgf180_cm_io__asig_out\t\ts16_an_1$/s16_an[1]:\tgf180_cm_io__asig_out_w3\ts16_an_1\tabsorb=3/' config.txt && grep '^s16_an' config.txt && make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; grep -iE 'warn|error' $L/config.log; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/padframe.log; W=/var/tmp/w/widths3.txt; cp /var/tmp/w/widths.txt $W; printf 'gf180_cm_io__asig_in_w3 135 -30\ngf180_cm_io__asig_out_w3 135 -30\n' >> $W; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag $W > $L/inv.txt; diff /var/tmp/w/inv.txt $L/inv.txt; make wrappers > $L/wrappers.log 2>&1; echo wr $?; grep -ci error $L/wrappers.log; for s in 15 16 17; do diff <(git show HEAD:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same ($(grep -cE '^[fr]label' magic/slot${s}_wrapper.mag))"; done
```

</details>

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && python3 - <<'EOF'
p='custom_pads/tools/make_wide_pad.py'; s=open(p).read()
o="open(os.path.join(lib, 'mag', new + '.mag'), 'w').write(s)\n"
s=s.replace(o,o+"""# Magic looks for the subcell next to the pad (the instance carries the pad's path), so keep a copy there.
rails = 'gf180mcu_padframe_fill10_rails.mag'
here = os.path.join(lib, 'mag', rails)
if not os.path.isfile(here):
    top = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'magic', rails)
    open(here, 'w').write(open(top).read())
""")
s=s.replace("#   circuits.  Abutment box (-10n, 0, 75+10n, 350): the bond pad is centred.  Also <lib>/verilog/<cell>_w<n>.v.",
"#   circuits.  Abutment box (-10n, 0, 75+10n, 350): the bond pad is centred.  Also <lib>/verilog/<cell>_w<n>.v, and a copy\n#   of the rails cell in <lib>/mag/ (Magic resolves the subcell next to the pad).")
open(p,'w').write(s)
p='custom_pads/tools/pad_abutment_check_custom.tcl'; s=open(p).read()
o2='foreach d $dirs {foreach f [lsort [glob -nocomplain $d/*.mag]] {lappend files $f; lappend custom [file rootname [file tail $f]]}}'
assert o2 in s
s=s.replace(o2,'''# *_rails.mag: rails-only fill10 copies used by wide pads, not pads
foreach d $dirs {foreach f [lsort [glob -nocomplain $d/*.mag]] {lappend files $f; if {![string match *_rails [file rootname [file tail $f]]]} {lappend custom [file rootname [file tail $f]]}}}''')
s=s.replace('addpath magic   ;# gf180mcu_padframe_fill10_rails of the wide pads\n','')
open(p,'w').write(s)
EOF
for c in asig_in asig_out; do python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io gf180_cm_io__$c 3; done; cmp magic/gf180mcu_padframe_fill10_rails.mag custom_pads/gf180_cm_io/mag/gf180mcu_padframe_fill10_rails.mag && echo copy-ok; export PDK=gf180mcuD; L=/var/tmp/w/logs3; git checkout -q -- archive magic/slot*_wrapper.mag 2>/dev/null; rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error|warning" $L/padframe.log; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths3.txt | diff - $L/inv.txt && echo inv-same; make wrappers > $L/wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show HEAD:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done
```

</details>

No `Bad cell path` now. Running the two custom-pad checks and the negative test:

*[Ran a command (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs3 && CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/abut.log 2>&1 </dev/null; grep -E 'CUSTOM_|SUMMARY|WIDE' $L/abut.log | cut -c1-140; cd custom_pads/gf180_cm_io/mag && printf 'drc off\ncrashbackups stop\nload gf180_cm_io__asig_in_w3\ngds write %s/asig_in_w3.gds\nload gf180_cm_io__asig_out_w3\ngds write %s/asig_out_w3.gds\nquit -noprompt\n' $L $L > $L/w.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/w.tcl > $L/wgds.log 2>&1 </dev/null; cd /var/tmp/w/harness; for c in asig_in asig_out; do python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 3 $L/${c}_w3.gds gf180_cm_io__${c}_w3 > $L/edge_$c.log 2>&1; tail -1 $L/edge_$c.log; python3 -I custom_pads/tools/pad_edge_check.py --pins custom_pads/gf180_cm_io/gds/gf180_cm_io__$c.gds.gz gf180_cm_io__$c | tail -1; done; python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 2 $L/asig_in_w3.gds gf180_cm_io__asig_in_w3 | grep -c EDGE_BAD; cp config.txt /var/tmp/w/cfg3.txt; sed -i 's/asig_in_w3\ts16_an_0\tabsorb=3/asig_in_w3\ts16_an_0\tabsorb=2/' config.txt; make clean-config >/dev/null 2>&1; make config > $L/neg_config.log 2>&1; echo "neg rc $?"; grep Error $L/neg_config.log; cp /var/tmp/w/cfg3.txt config.txt
```

</details>

*[Ran a command (in the cloud container; 24 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs3 && sed -i 's/^\(s1_an\[0\]:.*s1_an_0\)$/\1\tabsorb=1/' config.txt && grep '^s1_an\[0\]' config.txt && rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config 2>&1 | grep -i warn; make padframe > $L/right_test.log 2>&1; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths3.txt > $L/inv_right.txt; diff <(grep right /var/tmp/w/inv.txt) <(grep right $L/inv_right.txt) | head -8; cp /var/tmp/w/cfg3.txt config.txt; rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; make padframe >/dev/null 2>&1; git status --short | grep -v '^ M archive\|^ M magic/slot\|^ M magic/gf180mcu_padframe.mag\|^ M magic/chipalooza_frame_wrapper.mag'
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
grep right /var/tmp/w/logs3/inv_right.txt | sed -n 3,6p
```

</details>

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && git add custom_pads/tools/make_wide_pad.py custom_pads/tools/pad_abutment_check_custom.tcl custom_pads/tools/pad_edge_check.py && git $C commit -q -m "custom_pads/tools: wide pads (absorb=<n>) in the checks, make_wide_pad.py

pad_abutment_check_custom.tcl: a custom pad may have the abutment box
(-10n, 0, 75+10n, 350) (read from FIXED_BBOX), prints WIDE <cell>;
*_rails.mag cells are skipped.  pad_edge_check.py --absorb <n>: bbox and
PR boundary of the wide box, side edges compared with fill10's rails.
make_wide_pad.py <lib> <cell> <n>: <cell>_w<n> = the 75 um pad plus <n>
gf180mcu_padframe_fill10_rails on each side (bond pad centred), with a
copy of the rails cell next to it and the renamed verilog module.
$T" && git add config.txt scripts/gen_padframe.tcl verilog/gl/chipalooza_frame_wrapper.v verilog/gl/gf180mcu_padframe.v custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_in_w3.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w3.mag custom_pads/gf180_cm_io/mag/gf180mcu_padframe_fill10_rails.mag custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_in_w3.v custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_out_w3.v && git $C commit -q -m "Slot 16: wide placeholder pads, absorb=3 (135 um)

s16_an[0] gf180_cm_io__asig_in_w3, s16_an[1] gf180_cm_io__asig_out_w3,
both absorb=3, made by make_wide_pad.py from the placeholder pads.
make config regenerated gen_padframe.tcl and the two verilog/gl netlists:
spacer runs 75 and 73 lose 3 fill10, run 74 (between the pads) 6, and
keep their fill5.  make padframe / wrappers: only these pads and the runs
beside them change, the bond pads stay, slot 15/16/17 wrapper labels are
unchanged.  Placeholders, not for tapeout; generated magic/*.mag not
committed (this PDK lacks the logo library).
$T" && git log --oneline -6
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
mkdir -p /var/tmp/w/up/doc && cat > /var/tmp/w/up/doc/WIDE_CUSTOM_PADS.md <<'EOF'
# Wide custom pads: a proposal for the harness

For the harness maintainer. From the owner of slot 16 (fork `tatzelbrumm/gf180mcu_ocd_chipalooza`), 2026-12-01.

## What and why

Slot 16's analog pads hold a class-AB amplifier each. The circuits do not fit a 75 x 350 um pad (about 13900 um2
needed against about 8000 um2 free under the rails of a gutted `gf180mcu_ocd_io` pad). Every pad of the frame stands
between runs of filler cells (95 um, `9 x fill10 + fill5`, on the left and right edges; 127 um on top and bottom). The
proposal: a custom pad may take the room of `n` `fill10` cells **on each side** and so be `75 + 20 n` um wide.

- One optional field per pad line in `config.txt`: `absorb=<n>`, e.g. `s16_an[1]:  my_pad  s16_an_1  absorb=3`.
- The bond pad stays centred in the wide cell, so it stays **exactly where it was**; **no other pad moves**; the `fill5`
  (or `brk5`) and `fill1` of every spacer run stay, so pads never abut. Up to 9 per side on the left/right edges, 12 on
  top/bottom; a run between two wide pads gives up both counts.
- The wide cell must carry the ring's Metal3 to Metal5 rails over its full width. `gf180mcu_padframe_fill10_rails`
  (`magic/` and `gds/`) is `fill10` with only Metal3, Via3, Metal4, Via4, Metal5 (XOR against the PDK cell: 0 on those
  layers), for the designer to place in the absorbed room; the space under it is free for the pad's circuits. The
  absorbed fillers' MOS decoupling between the rails is lost there.

## How to review: branch `wide-custom-pads` (from upstream `main` `fd1c3ba`)

Three small commits, no slot-specific files:

1. `eeb6596` the rails-only cell (`magic/gf180mcu_padframe_fill10_rails.mag`, `gds/gf180mcu_padframe_fill10_rails.gds`).
2. `135b8ad` `scripts/wide_pads.py` (new, about 150 lines) and three hooks in `scripts/parse_config.py` (+20 / -2):
   parse the optional field; check the pad cell's width (`FIXED_BBOX` of its `.mag` in `magic/custom_io/`, else LEF
   `SIZE`; a warning if no view is found yet); in `gen_padframe.tcl` replace the `place_spacers_<side>` line on each side
   of a wide pad by the `place_pad_<side>` lines that procedure would run, with `n` fewer `fill10`. **The template and
   its procedures are not changed.** Errors (bad field, wrong width, more stripes than a run has) stop `make config`.
3. `5719015` the field documented in the header of `config.txt` (comment only).

Evidence (runs in a clean clone, Magic 8.3.706, PDK gf180mcuD open_pdks `e7a6777`):

- **Default unchanged, byte for byte:** `make clean-config config` with the patched scripts on the unmodified
  `config.txt` (and on the comment-patched one) writes `scripts/gen_padframe.tcl`, `verilog/gl/gf180mcu_padframe.v` and
  `verilog/gl/chipalooza_frame_wrapper.v` identical (`cmp`) to those of the unpatched scripts; the console output is the
  same. Shown on upstream `main` and on the fork's `custom_padframe`.
- With `absorb=3` on two pads: the three runs beside them are written as 6, 3 and 6 + fill5 cells (`gen_padframe.tcl`);
  `absorb=x` stops `make config`.
- The expanded runs place the same cells as the procedures: `absorb=1` on a plain 75 um pad of the right edge moves the
  following pads by exactly 10 and 20 um (padframe inventory), as it must when the pad itself is not wider.
- Not run: full-chip DRC and LVS. A wide pad's own views (gds, lef, spice) come with the pad as for any custom pad.

Review risk: the only behaviour change is behind the new field. `wide_pads.py` duplicates the spacer composition of
`place_spacers_*` (`FILL10_PER_RUN` and `spacer_lines()`); if the template's runs change, that function must follow.

## Branch `wide-custom-pads-cm` (on the fork's `custom_padframe` `c66d733`): the owner's setup

The same three commits (cherry-picked, `parse_config.py` hooks re-applied to that branch's version), then:

4. `035b4f2` `custom_pads/tools`: `pad_abutment_check_custom.tcl` and `pad_edge_check.py --absorb <n>` accept the wide
   box (-10n, 0, 75+10n, 350); `make_wide_pad.py <lib> <cell> <n>` builds a wide pad from a 75 um one.
5. `ce71601` slot 16's placeholder pads at `absorb=3` (135 um). `make config padframe wrappers` pass; only those two
   pads and the runs beside them change, the bond pads stay at their old positions, the wrapper labels of slots 15, 16
   and 17 are unchanged; both custom-pad checks pass on the wide and the plain pads.
6. This note.

To take only the generic part: `git pull <fork> wide-custom-pads` (or cherry-pick its three commits) onto `main`.
EOF
cd /var/tmp/w/up && git add doc/WIDE_CUSTOM_PADS.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "doc/WIDE_CUSTOM_PADS.md: note for the harness maintainer

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1 && cd /var/tmp/w/harness && git fetch -q /var/tmp/w/up wide-custom-pads && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick FETCH_HEAD >/dev/null && git log --oneline -1; wc -l /var/tmp/w/up/scripts/wide_pads.py
```

</details>

*[Ran a command (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches && cd /home/user/gf180_cm_ip__single2diff2single && git rm -q -r docs/migration/padframe-fillers/fork_patches && mkdir -p $P/wide-custom-pads $P/wide-custom-pads-cm && git -C /var/tmp/w/up format-patch -q --binary -o $P/wide-custom-pads fd1c3ba..wide-custom-pads && git -C /var/tmp/w/harness format-patch -q --binary -o $P/wide-custom-pads-cm c66d733..wide-custom-pads-cm && ls $P/*; du -sh $P; for spec in "up fd1c3ba wide-custom-pads" "harness c66d733 wide-custom-pads-cm"; do set -- $spec; R=/var/tmp/w/$1; git -C $R worktree add -q /var/tmp/w/at $2 2>/dev/null; (cd /var/tmp/w/at && git -c user.name=t -c user.email=t@t am -q $P/$3/*.patch && [ $(git rev-parse HEAD^{tree}) = $(git -C $R rev-parse $3^{tree}) ] && echo "$3: tree identical"); git -C $R worktree remove --force /var/tmp/w/at; done
```

</details>

Both patch series reproduce the branch trees exactly. Adding git bundles as well, so the owner can push the branches with the same commit IDs the note quotes.

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches && git -C /var/tmp/w/up bundle create -q $P/wide-custom-pads.bundle fd1c3ba..wide-custom-pads && git -C /var/tmp/w/harness bundle create -q $P/wide-custom-pads-cm.bundle c66d733..wide-custom-pads-cm && git -C /var/tmp/w/harness bundle verify $P/wide-custom-pads-cm.bundle 2>&1 | tail -1; git bundle list-heads $P/wide-custom-pads.bundle; git bundle list-heads $P/wide-custom-pads-cm.bundle; du -sh $P
```

</details>

Updating the report: a new final section for the symmetric version, with the earlier one-sided material marked as superseded.

*[Ran a command (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && grep -n '^## \|^\*\*B\. \|^\*\*Pick' REPORT.md
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

~~~~sh
python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
lines=s.split('\n')
# insert a banner after the answer heading
i=lines.index('## Answer: how difficult')
banner='''**Final state (2026-12-01, 23:00 UTC): section 6.** After the owner's requirements of 22:25 UTC the harness change is
**symmetric** (one count `absorb=<n>` per pad, `n` fill10 on each side, bond pad centred), the **default output is
byte-identical** to the original scripts' (shown by `cmp`), and it lives on two branches made for the fork:
`wide-custom-pads` (from upstream `main`, generic only, for the harness maintainer) and `wide-custom-pads-cm` (on
`custom_padframe`, with the checks and slot 16's placeholder pads at `absorb=3`). Recommended for slot 16:
**`absorb=3`, 135 um**. Sections 2, 3 B and the pick of section 5 describe the earlier one-sided version
(`absorb=<lo>,<hi>`) and are superseded; its patches were removed from `fork_patches/`.
'''
lines.insert(i+1, '\n'+banner)
s='\n'.join(lines)
s=s.replace('## 2. Script changes (implemented, fork commit `da54dcf`)','## 2. Script changes, first version (superseded by section 6)')
s=s.replace('**B. Parametrised (fork commits `da54dcf` + `1521c0c`, local branch `padframe-fillers/absorb-fillers`):**',
            '**B. Parametrised, one-sided version (local commits `da54dcf` + `1521c0c`, never pushed; superseded by section 6):**')
s=s.replace('**Pick: 6 stripes on one side for each slot 16 pad, `absorb=0,6`, 135 um wide** [I]',
            '**Pick under the one-sided version (superseded; symmetric pick in section 6): 6 stripes on one side, `absorb=0,6`, 135 um wide** [I]')
i=s.index('## Fork branch and commits'); j=s.index('## Pass / fail')
s=s[:i]+'''## 6. Final harness change: symmetric, default byte for byte, two branches

Owner's requirements, `docs/launch/PADFRAME_FILLER_TASK.md` on `migration` (`cf15893`), and `docs/launch/COMMON_RULES.md`
section 2 "Wide pads" (`4dce405`).

### 6.1 Symmetric sizing (no new runs; assumption 4)

A gap on the left / right edge is `9 x fill10 + fill5` (95 um); with `n` fill10 absorbed on each side the pad is
`75 + 20 n` um wide and gains two strips of `(10 n - 4) x 279` um (2 um margin to the pad's own edge and to the remaining
filler). Free area = 7960 + 2 (10 n - 4) 279 um2 [I]. Need before routing: output 13910 um2, input 12805 um2.
**Routing margin used: 30 %** (18083 / 16647 um2).

| n per side | pad width | left between two such pads (one gap) | free area | / output 13910 | / input 12805 |
| ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 95 | 7 fill10 + fill5 = 75 um | 11308 | 0.81 | 0.88 |
| 2 | 115 | 5 fill10 + fill5 = 55 um | 16888 | 1.21 | 1.32 |
| **3** | **135** | **3 fill10 + fill5 = 35 um** | **22468** | **1.62** | **1.75** |
| 4 | 155 | 1 fill10 + fill5 = 15 um | 28048 | 2.02 | 2.19 |

(n = 5 would need 10 fill10 from the gap between the two slot 16 pads, which has 9: not possible for both.)

**Smallest count with the 30 % margin: n = 3, 135 um, for both pads** (22468 um2). n = 2 (115 um) holds the bare area
with 21 % (output) / 32 % (input) to spare, too little for routing [I]. The coordinator's rough "20 to 25 um extra" is
n = 1 (+20 um): 11308 um2, short of both needs. With n = 3 each strip is 26 um wide; if the wide pad moves its side
substrate-tap rings out to its new edges, the strips join the pad's own zones (D0 becomes about 128 x 54.75 um, D1 about
128 x 35 um), and the six-unit array (52.3 x 116.8 um) fits D0 turned on its side [I]. Slot 15's transmitter cells
(75 um along the ring) would need n = 4 for a 36 um strip on each side only if split; whole they need a 79 um strip,
which the symmetric scheme does not give below n = 8 (not possible next to slot 16's pads, and 4 + 4 would take the
gap between them): slot 15 needs a redesign of the cell to two halves, or the one-sided option back [I].

### 6.2 The parameter

`config.txt`, dedicated pad line, optional last field **`absorb=<n>`** (fill10 per side):

```
s16_an[0]:	gf180_cm_io__asig_in_w3		s16_an_0	absorb=3
```

- `scripts/wide_pads.py` (new, 147 lines) + three hooks in `scripts/parse_config.py` (+20 / -2). The pad cell's width
  (`FIXED_BBOX` of its `.mag` in `magic/custom_io/` or `custom_pads/*/mag/`, else LEF `SIZE`) must be `75 + 20 n`;
  a mismatch stops `make config`: `Error:  s16_an[0] absorb=2 needs a 115 um wide pad, but gf180_cm_io__asig_in_w3 is
  135.0 um wide` [V]. No view yet: a warning. A bad field (`absorb=x`) or more fill10 than a run has: errors.
- In `gen_padframe.tcl` the `place_spacers_<side>` line on each side of a wide pad is replaced by the `place_pad_<side>`
  lines that procedure would run, with `n` fewer fill10; the fill5 / brk5 / fill1 stay, so some filler always remains
  between pads; a run between two wide pads gives up both counts. **The template is not touched**, so absent / zero
  fields leave every generated file byte-identical.
- Fork branch only: `custom_pads/tools/make_wide_pad.py <lib> <cell> <n>` (the 75 um pad plus `n`
  `gf180mcu_padframe_fill10_rails` per side, bond pad centred at x 0..75 of the box (-10n, 0, 75+10n, 350), a copy of
  the rails cell next to it so Magic finds it); `pad_abutment_check_custom.tcl` and `pad_edge_check.py --absorb <n>`
  accept the wide box (+20 and +24 lines).
- Line count: about 170 lines of Python/Tcl in total plus the rails cell and the docs; about 2.5 hours including the tests.

### 6.3 Branches and commits (made locally; **not pushed**, see below)

| Branch (for `tatzelbrumm/gf180mcu_ocd_chipalooza`) | Base | Commits |
| --- | --- | --- |
| `wide-custom-pads` (generic, for the harness maintainer) | upstream `RTimothyEdwards/gf180mcu_ocd_chipalooza` `main` `fd1c3ba` | `eeb6596` rails-only cell (`magic/`, `gds/gf180mcu_padframe_fill10_rails`); `135b8ad` `wide_pads.py` + `parse_config.py` hooks; `5719015` `config.txt` comment; `5405869` `doc/WIDE_CUSTOM_PADS.md` (the note for the maintainer) |
| `wide-custom-pads-cm` (the owner's setup) | `custom_padframe` `c66d733` | `90a4be0`, `5c0b6fb` (cherry-picks), `a221c6b` (`parse_config.py` hooks on this branch's version, same `wide_pads.py`), `035b4f2` checks + `make_wide_pad.py`, `ce71601` slot 16 placeholder pads `absorb=3`, `dc0a6f0` the note |

**Push:** the session's request to attach the fork with push access (`add_repo`) was refused by its permission system
and not retried. Delivered in `fork_patches/` instead:
`wide-custom-pads.bundle` and `wide-custom-pads-cm.bundle` (exact commits; `git fetch <bundle> wide-custom-pads:wide-custom-pads`,
then push the branch), and the same series as `git format-patch` files in `fork_patches/wide-custom-pads/` and
`fork_patches/wide-custom-pads-cm/` for reading (`git am` on the base reproduces each branch's tree exactly [V];
commit IDs then differ).

### 6.4 Evidence

| Check | How | Result |
| --- | --- | --- |
| default byte for byte, upstream | `make clean-config config` on `fd1c3ba` (original scripts) and on `wide-custom-pads`, unmodified and comment-patched `config.txt`; `cmp` of `gen_padframe.tcl`, `gf180mcu_padframe.v`, `chipalooza_frame_wrapper.v`; console logs diffed | identical [V] |
| default byte for byte, fork | the same on `c66d733` and `wide-custom-pads-cm` (before its slot 16 commit) | identical [V] |
| `absorb=3` on slot 16 (fork) | `make config padframe wrappers` | rc 0; only the known `open_source` logo line; runs 75 / 74 / 73 become 6 / 3 / 6 fill10 + fill5 [V] |
| placement | padframe inventory against the baseline | only `vss3v3_5`'s and `s15_an_1`'s runs (95 -> 65), `s16_an_1` 1787-1922, `s16_an_0` 1957-2092 change; pad parts and bond pads stay at 1817-1892 / 1987-2062; all other pads unmoved [V] |
| wrappers | label lines of slots 15, 16, 17 against the committed ones | identical (52, 63, 53) [V] |
| custom-pad checks | `pad_abutment_check_custom.tcl`; `pad_edge_check.py --pins --absorb 3` on Magic-written GDS | `custom_bad 0`, `WIDE ... 3 fill10 per side`; `EDGE_SUMMARY ... ok` for wide and plain pads; `--absorb 2` on a 3 cell: 2 errors [V] |
| width check | `absorb=2` on the 135 um cell | `make config` stops with the error above [V] |
| spacer composition reproduced | `absorb=1` on a plain right-edge pad | runs 85 / 85, following pads shifted by 10 then 20 um, as expected [V]; top/bottom and `brk5` runs by reading only |
| rails cell | KLayout XOR with the PDK `fill10` on 42/0 40/0 46/0 41/0 81/0 | 0.0 um2 [V] |
| not run | frame extraction / LVS, DRC of a wide pad, full-chip DRC | |

Logs: `outputs3/` in the notes folder on `sudel_buecher`.

'''+s[j:]
open(p,'w').write(s)
EOF
grep -n '^## ' REPORT.md
~~~~

</details>

*[Ran a command (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

~~~~sh
python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
i=s.index("Slot 15's transmitter cells\n(75 um along the ring)"); j=s.index("### 6.2 The parameter")
s=s[:i]+"""Slot 15 under the symmetric scheme: a whole
`fstx_test` (75 um along the ring) needs a strip of at least 79 um, i.e. n = 8 per side, and its two pads share one gap
of 9 fill10 (G72), so at most n = 4 each (36 um strips): **the transmitter cells do not fit whole**; they would have to be
redrawn in two halves of at most 36 um, or slot 15 needs the one-sided option back [I]. Slot 15's designer decides.

"""+s[j:]
i=s.index('## Rerun'); s=s[:i]+'''## Rerun

```
# generic branch, from upstream main
git clone https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza up && cd up          # main fd1c3ba
export PDK=gf180mcuD; make clean-config; make config; mkdir -p ../orig
cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v ../orig/
git checkout -- . && git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads.bundle wide-custom-pads:wide-custom-pads
git checkout wide-custom-pads && git show fd1c3ba:config.txt > config.txt     # the unmodified config
make clean-config; make config
for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp ../orig/$(basename $f) $f; done

# owner's setup
git clone -b custom_padframe https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza cm && cd cm    # c66d733
git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads-cm.bundle wide-custom-pads-cm:wide-custom-pads-cm
git checkout wide-custom-pads-cm && export PDK=gf180mcuD
make clean-config; make config; make padframe; make wrappers
python3 -I <this repo>/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag widths3.txt
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc \\
    custom_pads/tools/pad_abutment_check_custom.tcl
```

`widths3.txt` (in `prototype/`) adds `gf180_cm_io__asig_in_w3 135 -30` and `gf180_cm_io__asig_out_w3 135 -30` (width and
abutment x0) to `widths.txt`. Another count: `python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io
gf180_cm_io__asig_out <n>` and `absorb=<n>` in `config.txt`.
'''
open(p,'w').write(s)
EOF
cp /var/tmp/w/widths3.txt prototype/widths3.txt; python3 - <<'EOF'
p='/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/SUMMARY.md'
open(p,'w').write("""# Session padframe-fillers: summary

Feasibility study, then the harness change. Full report: `REPORT.md` (section 6 is the final state); per-pad filler
table `FILLER_INVENTORY.md`; the change for the fork in `fork_patches/` (git bundles and patch series; not pushed,
because push access to the fork was refused in this session). Logs: `sudelbuecher/logs/migration/padframe-fillers/`
on `sudel_buecher`.

- Every pad of the harness frame stands between runs of filler cells (95 um on the left and right edges).
- `absorb=<n>` on a custom pad's `config.txt` line: the pad takes `n` fill10 on each side (75 + 20 n um, bond pad
  centred and in place, fill5 always stays, no other pad moves), width checked against the cell. Without the field the
  generated files are byte-identical to the original scripts' (`cmp`, on upstream `main` and on `custom_padframe`).
- Branch `wide-custom-pads` from upstream `main`: generic only (rails-only fill10 cell, `wide_pads.py` + hooks,
  config comment, note for the maintainer). Branch `wide-custom-pads-cm` on `custom_padframe`: plus the custom-pad
  checks, `make_wide_pad.py`, slot 16's placeholder pads at `absorb=3`, tested through config / padframe / wrappers
  and both checks.
- Slot 16: `absorb=3` (135 um), 22468 um2 free, 1.62x the output pad's 13910 um2 before routing (margin used 30 %).
- Slot 15's transmitter cells do not fit whole in the symmetric scheme.

No circuit was changed; the three first criteria do not apply.
""")
EOF
cd /home/user/gf180_cm_ip__single2diff2single && git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: symmetric absorb=<n>, byte-identical default, branches wide-custom-pads (upstream main) and wide-custom-pads-cm as bundles and patches; symmetric sizing, pick n=3

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1 | tail -1; git log --oneline -1
~~~~

</details>

Report pushed (`91eb182`). Now the notes and chat log, then the message to the coordinator.

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs3 && cp /var/tmp/w/logs3/*.log /var/tmp/w/logs3/inv*.txt $N/outputs3/ 2>/dev/null; rm -f $N/outputs3/wgds.log; cp /var/tmp/w/up_orig_config.log $N/outputs3/upstream_orig_config.log; cp /var/tmp/w/byte/patched_config.log $N/outputs3/upstream_patched_config.log; cp /var/tmp/w/byte/up_absorb3.log $N/outputs3/upstream_absorb3_config.log; cp /var/tmp/w/byte_cm/orig_config.log $N/outputs3/cm_orig_config.log; cp /var/tmp/w/byte_cm/patched_orig.log $N/outputs3/cm_patched_config.log; cat >> $N/RUNLOG.md <<'EOF'

## 2026-12-01 (about 22:20 to 23:10 UTC): owner's requirements of 22:25 (symmetric, byte-identical default, upstream-based branch)

- Coordinator messages relayed the decision (COMMON_RULES section 2 "Wide pads", `4dce405`) and the owner's 22:25
  requirements (`PADFRAME_FILLER_TASK.md`, `cf15893`); checked in the files on `migration`.
- Upstream `main` `fd1c3ba` cloned: no `custom_pads/`, custom pads come through `setup_custom.sh` into `magic/custom_io/`;
  its `parse_config.py` has no custom pad types ("Bad pad type gf180_cm_io__*" on its own `config.txt`, pre-existing).
- Design: template untouched; `scripts/wide_pads.py` replaces the spacer lines beside a wide pad with explicit
  `place_pad_<side>` lines (n fewer fill10), so absent fields leave the output byte-identical.
- Upstream branch `wide-custom-pads`: `eeb6596`, `135b8ad`, `5719015`, `5405869`. Byte test: original vs patched
  scripts on unmodified and comment-patched `config.txt`: `gen_padframe.tcl`, `gf180mcu_padframe.v`,
  `chipalooza_frame_wrapper.v` identical (`cmp`), logs identical.
- Fork branch `wide-custom-pads-cm` on `c66d733`: cherry-picks, hooks re-applied (`a221c6b`; byte test identical),
  checks + `make_wide_pad.py` (`035b4f2`), slot 16 `absorb=3` (`ce71601`), note (`dc0a6f0`).
- First padframe run printed `Bad cell path` for the rails cell (the instance inherits the pad's path); fixed by copying
  the rails cell next to the wide pad in `make_wide_pad.py`. Rerun clean (only the known logo line).
- Tests: placement (only slot 16 pads and the runs beside them change, bond pads in place), wrapper labels of slots
  15/16/17 identical, abutment check `custom_bad 0`, edge check ok, width mismatch stops `make config`, `absorb=1` on a
  plain right-edge pad shifts the following pads by 10 / 20 um (composition reproduced).
- `add_repo` not retried (refused before). Branches delivered as bundles and format-patch series in
  `docs/migration/padframe-fillers/fork_patches/` (old one-sided patches removed); `git am` reproduces both trees.
- Report section 6 (symmetric sizing, pick n = 3, parameter, branches, evidence). Pushed `91eb182`.
EOF
cd /home/user/sudel/sudelbuecher/chatlog && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl 2026-12-01_opus_migration_padframe-fillers.md "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG and outputs of the symmetric harness change, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1; git log --oneline -1
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

I reworked the harness change to your 22:25 requirements: one count per pad, applied equally on both sides, and with no count set it produces exactly the original files. Both fork branches are built and tested locally but **not pushed**: the session's request for push access to `tatzelbrumm/gf180mcu_ocd_chipalooza` was refused earlier, and I didn't retry it. You need to push them yourself, or give a session push access.

- **The setting:** an optional last field on a custom pad's line in `config.txt`, `absorb=<n>`. The pad takes `n` filler cells (10 µm each) from each side, making it 75 + 20n µm wide.
  - Its bond pad stays centred, at exactly its old position, and no other pad moves.
  - At least a 5 µm filler always stays between neighbouring pads.
  - `parse_config.py` checks that the pad cell really is that wide; a mismatch stops `make config`, which I tested.
- **Default unchanged, byte for byte:** I ran the original and the patched scripts on the unmodified `config.txt` and compared the three generated files with `cmp`. They are identical, on both upstream `main` and the fork's `custom_padframe`. The pad-frame template itself is not touched.
- **Slot 16:** use `absorb=3`, giving 135 µm wide pads. With an assumed 30 % routing allowance, 3 is the smallest count that fits; this is an area estimate, not a layout.

  | Fillers per side | Pad width | Free area | vs. output pad's 13,910 µm² |
  | ---: | ---: | ---: | ---: |
  | 1 | 95 µm | ~11,300 µm² | not enough |
  | 2 | 115 µm | ~16,900 µm² | 1.21× |
  | 3 | 135 µm | ~22,500 µm² | 1.62× |

  At 3 per side, 35 µm of filler stays between the two slot 16 pads. The coordinator's guess of 20–25 µm extra width (1 per side) isn't enough.
- **Slot 15:** its USB transmitter cells don't fit whole under the symmetric scheme: they would need 8 fillers per side, but the gap between its two pads holds only 9 in total. Its designer would have to split the cells in two or ask for the one-sided option back.
- **Branch `wide-custom-pads`** (from upstream `RTimothyEdwards` `main`, generic only, for Tim):
  - the rails-only filler cell;
  - `wide_pads.py` and the `parse_config.py` hooks;
  - the `config.txt` comment;
  - the note for Tim, `doc/WIDE_CUSTOM_PADS.md`, which describes both branches.
- **Branch `wide-custom-pads-cm`** (on `custom_padframe`): the same changes, plus:
  - the two custom-pad checks updated for wide pads;
  - a `make_wide_pad.py` tool;
  - slot 16's placeholder pads at `absorb=3`.

  On that branch:
  - `make config`, `make padframe` and `make wrappers` pass.
  - Only the two slot 16 pads and the fillers beside them change.
  - The slot 15/16/17 wrapper labels are unchanged.
  - Both checks pass.

  LVS and DRC were not run.

To push, fetch each bundle into the fork and push the branch, e.g. `git fetch <bundle> wide-custom-pads:wide-custom-pads`. The bundles keep the exact commit IDs quoted in Tim's note. The patch series are there for reading, and applying them reproduces both branches exactly (checked).

The report (section 6 is the final state) is pushed on `claude/padframe-fillers` (`91eb182`). The run log and chat log are on `sudel_buecher`, the coordinator has been told, and I've stopped there as asked.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `SUMMARY.md`
- `fork_patches/wide-custom-pads.bundle`
- `fork_patches/wide-custom-pads-cm.bundle`

## Turn 4 — 2026-12-01 23:29

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>5 unread notifications (message from another Claude session: 5)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (48 lines of output).]*

Five coordinator messages relay the owner's further refinements. Checking them against the task file on `migration` first.

*[Ran a command (in the cloud container; 41 lines of output).]*

<details><summary>command</summary>

```sh
git fetch -q origin migration && git log --oneline -6 origin/migration | cut -c1-150 && git show origin/migration:docs/launch/PADFRAME_FILLER_TASK.md | sed -n '/^## Owner.s requirements/,$p'
```

</details>

Requirements confirmed (items 4–8, up to `82cfd31`). First the ring-break question (item 7): what the `brk5` cell cuts compared with `fill5`, and what sits next to slot 15's pads.

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF'
import klayout.db as db
ly=db.Layout(); ly.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds')
def bands(cn,L,x):
    c=ly.cell(cn); r=db.Region(c.begin_shapes_rec(ly.layer(*L))).merged()
    probe=db.Region(db.DBox(x-0.001,0,x+0.001,350).to_itype(ly.dbu))
    return [(round(p.bbox().to_dtype(ly.dbu).bottom,2),round(p.bbox().to_dtype(ly.dbu).top,2)) for p in (r&probe).merged().each()]
for L in [(42,0),(46,0),(81,0),(34,0),(36,0)]:
    f=bands('gf180mcu_ocd_io__fill5',L,2.5); b=bands('gf180mcu_ocd_io__brk5',L,2.5)
    bl=bands('gf180mcu_ocd_io__brk5',L,0.0); br=bands('gf180mcu_ocd_io__brk5',L,5.0)
    print(L,'fill5 mid',len(f),'brk5 mid',len(b),'brk5 edges',len(bl),len(br))
    missing=[x for x in bl if not any(abs(x[0]-y[0])<0.01 for y in b)]
    print('   bands at brk5 edge but not through its middle:',missing)
# labels in brk5
c=ly.cell('gf180mcu_ocd_io__brk5')
for li in ly.layer_indexes():
    for s in c.shapes(li).each():
        if s.is_text(): print('label',ly.get_info(li),s.text.string, round(s.text.y*ly.dbu,1))
EOF
```

</details>

*[Ran a command (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && grep -n -i -B3 'brk\|break\|domain' scripts/gen_padframe_template.tcl | head -30; grep -n -i 'domain\|break\|brk' config.txt README doc/* 2>/dev/null | head
```

</details>

*[Ran a command (in the cloud container; 32 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && sed -n 170,195p README; grep -n -B2 -A2 'Global/housekeeping 3.3V\|Project 3.3V domain power' doc/gf180mcu_chipalooza_harness.ps | grep '(' | head -12
```

</details>

`brk5` carries only the two VSS bands on Metal3–5 and cuts every DVDD, DVSS and VDD band. Checking the "kinked" cells next to slot 15 (its own `pad_rails_shift`):

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF'
import klayout.db as db
ly=db.Layout(); ly.read('slot15/final/gds/slot_15.gds')
for cn in ['pad_rails','pad_rails_shift']:
    c=ly.cell(cn); r=db.Region(c.begin_shapes_rec(ly.layer(42,0))).merged()
    print(cn, c.dbbox(), r.count(), 'polys; first bboxes:', [str(p.bbox().to_dtype(ly.dbu)) for p in list(r.each())[:4]])
t=ly.top_cell()
for i in t.each_inst():
    n=ly.cell(i.cell_index).name
    if 'rails' in n or 'fstx' in n: print(n, i.dcplx_trans, i.dbbox())
EOF
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git checkout -q -b wide-custom-pads-v2 fd1c3ba && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick eeb6596 >/dev/null && git log --oneline -1 && cat > scripts/wide_pads.py <<'EOF'
#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
#
# wide_pads.py:  wide custom pads that take the room of pad-frame filler cells.
#
# Used by parse_config.py.  A dedicated pad line of config.txt may end in an
# optional field "absorb=<lo>,<hi>":
#
#	s16_an[1]:	my_wide_pad		s16_an_1	absorb=4,4
#
# The pad takes the room of <lo> gf180mcu_ocd_io__fill10 cells (10 um each)
# on its pad-local low-x side and <hi> on its high-x side ("pad-local" as in
# the pad cell:  x 0..75 is the 75 um pad, y = 350 is the core edge), so it is
# 75 + 10*(lo+hi) um wide, with its abutment box at (-10*lo, 0, 75+10*hi, 350):
# the bond pad stays exactly where the 75 um pad had it, and no other pad
# moves.  Whole fill10 cells only;  the fill5 and fill1 cells of every spacer
# run stay, so pads never abut.  The wide cell must carry the pad ring's
# Metal3-Metal5 rails over its whole width (magic/gf180mcu_padframe_fill10_rails
# is fill10 with only those rails;  scripts/make_wide_pad.py builds the cell).
#
# Refused (make config stops):  a spacer run from which the pads on its two
# sides take more fill10 together than it has (overlap), a run holding a ring
# break (brk5, the "s" runs of place_spacers_*:  supply domains are separated
# there on purpose), a pad cell whose width or abutment box does not match.
#
# Without any "absorb=" field (or with absorb=0,0) nothing here changes a byte
# of the generated files.

import os
import re

absorbrex = re.compile(r'^absorb=([0-9]+),([0-9]+)$')
placerex = re.compile(r'^place_pad_(bottom|right|top|left)[ \t]+(pad_[^ \t]+)[ \t]+([^ \t]+)')
spacerex = re.compile(r'^place_spacers_(bottom|right|top|left)[ \t]+([0-9]+)(?:[ \t]+([0-9s]+))?[ \t]*$')
slotrex = re.compile(r'^pad_s([0-9]+)_an_([0-9]+)$')

# fill10 cells per spacer run (scripts/gen_padframe_template.tcl, place_spacers_*)
FILL10_PER_RUN = {'bottom': 12, 'top': 12, 'right': 9, 'left': 9}


def parse_absorb(field):
    """(lo, hi) of an optional 'absorb=<lo>,<hi>' field."""
    if field is None or field == '':
        return (0, 0)
    amatch = re.match(absorbrex, field)
    if not amatch:
        raise ValueError('bad field "' + field + '" (expected absorb=<lo>,<hi>)')
    return (int(amatch.group(1)), int(amatch.group(2)))


def pad_box(cellname, project_path):
    """Abutment box (x0, y0, x1, y1) in um of a custom pad cell, or (None, width) from LEF, or None.
    Looks at FIXED_BBOX of magic/custom_io/<cell>.mag (scripts/setup_custom.sh) and of
    custom_pads/*/mag/<cell>.mag, then at SIZE of a LEF view next to them."""
    dirs = [os.path.join(project_path, 'magic', 'custom_io')]
    cpath = os.path.join(project_path, 'custom_pads')
    if os.path.isdir(cpath):
        dirs += [os.path.join(cpath, d, 'mag') for d in sorted(os.listdir(cpath))]
    for d in dirs:
        magfile = os.path.join(d, cellname + '.mag')
        if os.path.isfile(magfile):
            with open(magfile, 'r') as ifile:
                text = ifile.read()
            bmatch = re.search(r'^string FIXED_BBOX (-?[0-9]+) (-?[0-9]+) (-?[0-9]+) (-?[0-9]+)', text, re.M)
            smatch = re.search(r'^magscale ([0-9]+) ([0-9]+)', text, re.M)
            if bmatch:
                # gf180mcuD: 1 lambda = 0.05 um, internal unit = lambda * a / b
                a, b = (int(smatch.group(1)), int(smatch.group(2))) if smatch else (1, 1)
                return tuple(round(int(v) * 0.05 * a / b, 3) for v in bmatch.groups())
        leffile = os.path.join(os.path.dirname(d), 'lef', cellname + '.lef')
        if os.path.isfile(leffile):
            with open(leffile, 'r') as ifile:
                lmatch = re.search(r'^\s*SIZE\s+([0-9.]+)\s+BY', ifile.read(), re.M)
            if lmatch:
                return (None, float(lmatch.group(1)))
    return None


def check_cells(padlist, project_path):
    """padlist[slot, pin] = [pad_type, signal_name, (lo, hi)].  Returns the number of errors."""
    errors = 0
    for (slot, pin), rec in sorted(padlist.items()):
        lo, hi = rec[2]
        if (lo, hi) == (0, 0):
            continue
        name = 's' + slot + '_an[' + pin + '] absorb=' + str(lo) + ',' + str(hi)
        want = (-10.0 * lo, 0.0, 75.0 + 10.0 * hi, 350.0)
        box = pad_box(rec[0], project_path)
        if box is None:
            print('Warning:  ' + name + ':  no view of ' + rec[0] + ' found, its abutment box ' + str(want)
                  + ' is not checked')
        elif box[0] is None:
            if abs(box[1] - (want[2] - want[0])) > 0.001:
                print('Error:  ' + name + ' needs a ' + str(want[2] - want[0]) + ' um wide pad, but ' + rec[0]
                      + ' is ' + str(box[1]) + ' um wide (LEF)')
                errors += 1
        elif any(abs(u - v) > 0.001 for u, v in zip(box, want)):
            print('Error:  ' + name + ' needs the abutment box ' + str(want) + ' (bond pad in place), but '
                  + rec[0] + ' has ' + str(box))
            errors += 1
    return errors


def spacer_lines(side, idx, extra, trim):
    """The place_pad_<side> lines that place_spacers_<side> would run, with 'trim' fewer fill10."""
    lines = []
    def put(i, cell):
        lines.append('place_pad_' + side + ' spacer_' + idx + chr(i + 97) + '\tgf180mcu_ocd_io__' + cell)
    n10 = FILL10_PER_RUN[side] - trim
    for i in range(n10):
        put(i, 'fill10')
    i = n10
    if side in ('bottom', 'top'):
        put(i, 'fill5'); put(i + 1, 'fill1'); put(i + 2, 'fill1')
        for j in range(15, 15 + int(extra or 0)):
            put(j, 'fill1')
    else:
        if extra == 's':
            put(i, 'brk5')
            extra = 0
        else:
            put(i, 'fill5')
        for j in range(11, 11 + int(extra or 0)):
            put(j, 'fill1')
    return lines


def pad_label(inst):
    smatch = re.match(slotrex, inst)
    return 's' + smatch.group(1) + '_an[' + smatch.group(2) + ']' if smatch else inst


def absorb_fillers(tcl_lines, padlist):
    """Shorten the spacer runs beside wide pads in the lines of gen_padframe.tcl.
    Returns (new lines, number of errors).  Unchanged if no pad absorbs anything."""
    takers = {}         # spacer line index -> [(pad, stripes), ...]
    for k, line in enumerate(tcl_lines):
        pmatch = re.match(placerex, line)
        if not pmatch:
            continue
        smatch = re.match(slotrex, pmatch.group(2))
        if not smatch or (smatch.group(1), smatch.group(2)) not in padlist:
            continue
        side = pmatch.group(1)
        lo, hi = padlist[smatch.group(1), smatch.group(2)][2]
        # Pad-local low x faces the previous run on the bottom and right sides
        # (rotation 0 resp. 270) and the next run on the top and left sides
        # (rotation 180 resp. 90).
        before, after = (lo, hi) if side in ('bottom', 'right') else (hi, lo)
        for n, rng in ((before, range(k - 1, -1, -1)), (after, range(k + 1, len(tcl_lines)))):
            if n == 0:
                continue
            j = next(j for j in rng if re.match(spacerex, tcl_lines[j]))
            takers.setdefault(j, []).append((pad_label(pmatch.group(2)), n))
    errors = 0
    out = []
    for k, line in enumerate(tcl_lines):
        if k not in takers:
            out.append(line)
            continue
        smatch = re.match(spacerex, line)
        side, idx, extra = smatch.group(1), smatch.group(2), smatch.group(3)
        total = sum(n for _, n in takers[k])
        who = ' and '.join(p + ' (' + str(n) + ')' for p, n in takers[k])
        if extra == 's':
            print('Error:  spacer run ' + idx + ' (' + side + ') holds the ring break brk5;  it separates supply '
                  + 'domains and must not be absorbed:  ' + who)
            errors += 1
            out.append(line)
            continue
        if total > FILL10_PER_RUN[side]:
            print('Error:  spacer run ' + idx + ' (' + side + ') has ' + str(FILL10_PER_RUN[side])
                  + ' fill10, but ' + who + ' take ' + str(total) + ' (the pads would overlap)')
            errors += 1
            out.append(line)
            continue
        out.append('# ' + line.strip() + '\t(' + str(total) + ' fill10 taken by ' + who + ';  wide_pads.py)')
        out += spacer_lines(side, idx, extra, total)
    return out, errors
EOF
echo ok
```

</details>

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && cat > /var/tmp/w/hook.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
o1="idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)$')"
assert o1 in s
s=s.replace(o1,"""# An optional last field "absorb=<lo>,<hi>" makes a wide custom pad (see wide_pads.py)
idxrex = re.compile(r'^s([0-9]+)_an\\[([0-9]+)\\]:[ \\t]+([^ \\t]+)[ \\t]+([^ \\t]+)(?:[ \\t]+([^ \\t]+))?[ \\t]*$')
import wide_pads
wide_pad_errors = 0""")
o2="""            signal_name = imatch.group(4)
            padlist[slot_index, pin_index] = [pad_type, signal_name]
"""
assert o2 in s
s=s.replace(o2,"""            signal_name = imatch.group(4)
            try:
                absorb = wide_pads.parse_absorb(imatch.group(5))
            except ValueError as err:
                print('Error:  s' + slot_index + '_an[' + pin_index + ']: ' + str(err))
                wide_pad_errors += 1
                absorb = (0, 0)
            padlist[slot_index, pin_index] = [pad_type, signal_name, absorb]

wide_pad_errors += wide_pads.check_cells(padlist, project_path)
""")
o3="""with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:"""
assert o3 in s
s=s.replace(o3,"""tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)
wide_pad_errors += errors

with open(tcl_out_file, 'w') as ofile:
    for line in tcl_lines:""")
o4="print('Done with generating layout Tcl script')"
assert o4 in s
s=s.replace(o4,o4+"""

if wide_pad_errors > 0:
    print('Error:  ' + str(wide_pad_errors) + ' wide pad error(s) (absorb=);  the generated files are not usable.')
    sys.exit(1)""",1)
open(p,'w').write(s)
EOF
python3 /var/tmp/w/hook.py scripts/parse_config.py && export PDK=gf180mcuD && make clean-config >/dev/null 2>&1; make config > /var/tmp/w/byte/v2_config.log 2>&1; echo rc $?; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$(basename $f) $f && echo "$(basename $f) identical"; done; diff /var/tmp/w/up_orig_config.log /var/tmp/w/byte/v2_config.log && echo LOG_SAME; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; git status --short
```

</details>

Byte-identical again with the two-count version. Testing the refusals: an overlap through the config, and the ring-break case (no dedicated pad sits next to a `brk5` today) through a direct call.

*[Ran a command (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && export PDK=gf180mcuD && cp config.txt /var/tmp/w/cfg_up.txt && sed -i 's/^\(s16_an\[[01]\]:.*\)$/\1\tabsorb=5,5/' config.txt && make clean-config >/dev/null 2>&1; make config > /var/tmp/w/byte/v2_overlap.log 2>&1; echo "rc $?"; grep -E 'Error|Warning' /var/tmp/w/byte/v2_overlap.log; cp /var/tmp/w/cfg_up.txt config.txt; sed -i 's/^\(s16_an\[[01]\]:.*\)$/\1\tabsorb=4,4/' config.txt; make clean-config >/dev/null 2>&1; make config > /var/tmp/w/byte/v2_44.log 2>&1; echo "rc44 $?"; grep -E 'wide_pads|Error:  [0-9]' scripts/gen_padframe.tcl /var/tmp/w/byte/v2_44.log | cut -c1-160; cp /var/tmp/w/cfg_up.txt config.txt; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; cd scripts && python3 -I -c "
import sys; sys.path.insert(0,'.'); import wide_pads as w
lines=['place_pad_left pad_vss3v3_6 gf180mcu_ocd_io__vss','place_spacers_left 82 s','place_pad_left pad_s99_an_0 x','place_spacers_left 81']
out,e=w.absorb_fillers(lines,{('99','0'):['x','s',(1,2)]}); print('errors',e); print('\n'.join(out))" | tee /var/tmp/w/byte/v2_brk_unit.log
```

</details>

Overlap and ring-break refusals both work, and 4,4 leaves 1 `fill10` + `fill5` between the slot 16 pads. Committing, then the generic `make_wide_pad.py` and docs.

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && git add scripts/wide_pads.py scripts/parse_config.py && git $C commit -q -m "parse_config.py: optional absorb=<lo>,<hi> for wide custom pads

A dedicated pad line of config.txt may end in absorb=<lo>,<hi>: the custom
pad takes the room of <lo> fill10 cells on its pad-local low-x side and
<hi> on its high-x side (whole cells only), so it is 75 + 10*(lo+hi) um
wide with the abutment box (-10*lo, 0, 75+10*hi, 350): its bond pad stays
where it was and no other pad moves.  scripts/wide_pads.py checks the
cell's abutment box (FIXED_BBOX of its .mag in magic/custom_io/, else the
LEF width) and replaces the place_spacers_<side> line on each side of the
pad in gen_padframe.tcl by the place_pad_<side> lines of that run with
fewer fill10.  The fill5 / fill1 of every run stay.

make config stops if the two pads beside a run take more fill10 than it
has (the message names both pads and the run), if a run holding the ring
break brk5 would be absorbed into, or if a cell's box does not match.

The template is not changed.  Without any absorb= field the generated
gen_padframe.tcl, gf180mcu_padframe.v and chipalooza_frame_wrapper.v are
byte-identical to those of the unpatched script (checked by cmp).
$T" && cat > scripts/make_wide_pad.py <<'EOF'
#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
#
# make_wide_pad.py:  a wide custom pad for config.txt "absorb=<lo>,<hi>" (scripts/wide_pads.py).
#
# usage:  python3 scripts/make_wide_pad.py <pad.mag> <lo> <hi>
#
# Reads a 75 x 350 um custom pad (.mag with FIXED_BBOX 0 0 75 350) and writes <cell>_w<lo>_<hi>.mag next to it:
# the pad unchanged (pad-local coordinates, pins and bond pad stay;  pad at x 0..75) plus <lo> instances of
# gf180mcu_padframe_fill10_rails at x -10*lo..0 and <hi> at x 75..75+10*hi, abutment box (-10*lo, 0, 75+10*hi, 350).
# The rails-only stripes abut the pad and each other exactly as the frame's fill10 cells do, so the ring's Metal3 to
# Metal5 buses run on by abutment;  below them (Metal1, Metal2, devices) the room is free for the pad's circuits.
# Also copies magic/gf180mcu_padframe_fill10_rails.mag next to the pad (Magic looks for a subcell next to its
# parent) and, if ../verilog/*.v beside the pad's directory has the pad's module, writes the renamed module to
# ../verilog/<cell>_w<lo>_<hi>.v.  GDS_* properties are dropped, so Magic writes the new cell from the .mag.

import os
import re
import sys

if len(sys.argv) != 4:
    sys.exit('usage: make_wide_pad.py <pad.mag> <lo> <hi>')
magfile, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
magdir, cell = os.path.dirname(os.path.abspath(magfile)), os.path.splitext(os.path.basename(magfile))[0]
new = cell + '_w' + str(lo) + '_' + str(hi)
with open(magfile, 'r') as ifile:
    s = ifile.read()
if not re.search(r'^magscale 1 10$', s, re.M) or 'string FIXED_BBOX 0 0 15000 70000' not in s:
    sys.exit(cell + ': expected magscale 1 10 and the abutment box 0 0 75 350')
s = re.sub(r'^string GDS_(START|END|FILE) .*\n', '', s, flags=re.M)
xs = [-2000 * (k + 1) for k in range(lo)] + [15000 + 2000 * k for k in range(hi)]
uses = ''.join('use gf180mcu_padframe_fill10_rails  absorbed_' + str(k) + '\ntimestamp 0\ntransform 1 0 ' + str(x)
               + ' 0 1 0\nbox 0 0 2000 70000\n' for k, x in enumerate(xs))
key = '<< labels >>' if '<< labels >>' in s else '<< properties >>'
s = s.replace(key, uses + key, 1)
s = s.replace('string FIXED_BBOX 0 0 15000 70000',
              'string FIXED_BBOX ' + str(-2000 * lo) + ' 0 ' + str(15000 + 2000 * hi) + ' 70000')
s = re.sub(r'(<< checkpaint >>\nrect) (-?\d+) (-?\d+) (-?\d+) (-?\d+)',
           lambda m: m.group(1) + ' ' + str(int(m.group(2)) - 2000 * lo) + ' ' + m.group(3) + ' '
           + str(int(m.group(4)) + 2000 * hi) + ' ' + m.group(5), s)
with open(os.path.join(magdir, new + '.mag'), 'w') as ofile:
    ofile.write(s)
rails = 'gf180mcu_padframe_fill10_rails.mag'
if not os.path.isfile(os.path.join(magdir, rails)):
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'magic', rails)
    with open(src, 'r') as ifile, open(os.path.join(magdir, rails), 'w') as ofile:
        ofile.write(ifile.read())
vdir = os.path.join(os.path.dirname(magdir), 'verilog')
if os.path.isdir(vdir):
    vtext = ''.join(open(os.path.join(vdir, f)).read() for f in sorted(os.listdir(vdir)) if f.endswith('.v'))
    m = re.search(r'^module[ \t]+' + re.escape(cell) + r'\b.*?^endmodule', vtext, re.M | re.S)
    if m:
        with open(os.path.join(vdir, new + '.v'), 'w') as ofile:
            ofile.write('// ' + new + ': ' + cell + ' widened by ' + str(lo) + ' + ' + str(hi)
                        + ' fill10 (scripts/make_wide_pad.py)\n'
                        + re.sub(r'^module[ \t]+' + re.escape(cell), 'module ' + new, m.group(0)) + '\n')
print(new, 'abutment box', -10 * lo, 0, 75 + 10 * hi, 350)
EOF
git add scripts/make_wide_pad.py && git $C commit -q -m "scripts/make_wide_pad.py: build a wide custom pad from a 75 um one

<cell>_w<lo>_<hi>.mag = the pad's .mag unchanged plus <lo> + <hi>
gf180mcu_padframe_fill10_rails instances beside it, abutment box
(-10*lo, 0, 75+10*hi, 350), the rails cell copied next to it, and the
renamed verilog module if a ../verilog/ view exists.
$T" && git log --oneline -4
```

</details>

*[Ran a command (in the cloud container; 36 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && grep -n -i 'custom' README | head; grep -n '^ *[0-9]*\. \|^[A-Z]' README | sed -n 1,40p | cut -c1-80
```

</details>

*[Ran a command (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && sed -n 276,297p README
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && python3 - <<'EOF'
p='README'; s=open(p).read()
o="""     All pads in this library are the same size.
"""
assert s.count(o)==1
s=s.replace(o,o+"""
     Wide custom pads:  a custom pad may be wider than 75um by taking the
     room of whole gf180mcu_ocd_io__fill10 cells beside it.  Its line in
     config.txt then ends in "absorb=<lo>,<hi>" (fill10 cells on the pad's
     own low-x and high-x side), e.g.

	s16_an[1]:	my_wide_pad		s16_an_1	absorb=4,4

     The pad cell has the abutment box (-10*lo, 0, 75+10*hi, 350), so its
     bond pad stays where the 75um pad had it and no other pad moves;  it
     carries the ring's Metal3-Metal5 rails over its whole width by placing
     magic/gf180mcu_padframe_fill10_rails (fill10 without anything below the
     rails) in the absorbed room (scripts/make_wide_pad.py builds it from a
     75um pad).  The fill5 / fill1 of every spacer run stay.  make config
     stops if two pads take more from one run than it has, if a run with a
     ring break (brk5) would be absorbed into, or if the cell's box does not
     match.  Without "absorb=" nothing changes (scripts/wide_pads.py).
""")
open(p,'w').write(s)
p='config.txt'; s=open(p).read()
o="""#    B. The "core signal name" is an arbitrary name for the core signal
#	(root name) at each pin.
#
"""
assert o in s
s=s.replace(o,o+"""#    C. Optional, custom pads only:  "absorb=<lo>,<hi>" makes a wide pad
#	that takes the room of <lo> and <hi> gf180mcu_ocd_io__fill10 filler
#	cells on its own low-x and high-x side (width 75 + 10*(lo+hi) um, bond
#	pad in place, no other pad moves).  See README ("Wide custom pads")
#	and scripts/wide_pads.py.
#
""")
open(p,'w').write(s)
EOF
export PDK=gf180mcuD; make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$(basename $f) $f && echo "$(basename $f) identical (documented config)"; done; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; git add README config.txt && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "README, config.txt: document absorb=<lo>,<hi> (wide custom pads)

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1
```

</details>

Upstream series done (4 commits on `fd1c3ba`). Now the owner-setup series on `custom_padframe` `c66d733`.

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- . && git clean -fdq custom_pads scripts magic 2>/dev/null; git checkout -q -b wide-custom-pads-cm2 c66d733 && git fetch -q /var/tmp/w/up wide-custom-pads-v2 && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && git $C cherry-pick 3136505 >/dev/null && cp /var/tmp/w/up/scripts/wide_pads.py scripts/ && python3 /var/tmp/w/hook.py scripts/parse_config.py && export PDK=gf180mcuD && B=/var/tmp/w/byte_cm && cp $B/config_orig.txt config.txt && make clean-config >/dev/null 2>&1; make config > $B/v2_patched.log 2>&1; echo rc $?; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp $B/orig/$(basename $f) $f && echo "$(basename $f) identical"; done; diff $B/orig_config.log $B/v2_patched.log && echo LOG_SAME; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog config.txt; git status --short
```

</details>

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && git add scripts/wide_pads.py scripts/parse_config.py && git $C commit -q -m "parse_config.py: optional absorb=<lo>,<hi> for wide custom pads

Same change as the generic series on upstream main (scripts/wide_pads.py
identical), hooked into this branch's parse_config.py at the same three
places.  Without any absorb= field the generated gen_padframe.tcl,
gf180mcu_padframe.v and chipalooza_frame_wrapper.v are byte-identical to
those of c66d733's script (checked by cmp).
$T" && git $C cherry-pick 986b630 >/dev/null && git $C cherry-pick edf71db 2>&1 | tail -1; git status --short | head
```

</details>

*[Ran a command (in the cloud container; 24 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git show da54dcf:custom_pads/tools/pad_abutment_check_custom.tcl > custom_pads/tools/pad_abutment_check_custom.tcl && git show da54dcf:custom_pads/tools/pad_edge_check.py > custom_pads/tools/pad_edge_check.py && grep -n 'FIXED_BBOX\|_rails\|absorb' custom_pads/tools/pad_abutment_check_custom.tcl custom_pads/tools/pad_edge_check.py | cut -c1-120 | head; cat >> custom_pads/README.md <<'EOF'

## Wide custom pads (`absorb=<lo>,<hi>`)

A custom pad may take the room of whole `fill10` cells beside it (README, "Wide custom pads"; `scripts/wide_pads.py`):
`config.txt` line ending in `absorb=<lo>,<hi>`, cell made by `python3 scripts/make_wide_pad.py
custom_pads/<lib>/mag/<cell>.mag <lo> <hi>` (writes `<cell>_w<lo>_<hi>`, the rails cell next to it and the verilog
module). Checks: `tools/pad_abutment_check_custom.tcl` accepts the box `(-10 lo, 0, 75 + 10 hi, 350)` (prints `WIDE`,
skips `*_rails` cells); `tools/pad_edge_check.py --absorb <lo>,<hi>` compares an absorbed side edge with `fill10`'s rails.
EOF
git add custom_pads && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "custom_pads/tools: the custom-pad checks accept wide pads (absorb=<lo>,<hi>)

pad_abutment_check_custom.tcl: abutment box (-10*lo, 0, 75+10*hi, 350)
read from FIXED_BBOX, prints WIDE <cell> absorbs lo + hi;  *_rails cells
are skipped.  pad_edge_check.py --absorb <lo>,<hi>: bbox and PR boundary of
the wide box;  an absorbed side edge is compared with fill10's rails.
custom_pads/README.md: short section.  (Same check changes as the earlier
one-sided series, da54dcf.)

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py custom_pads/gf180_cm_io/mag/gf180_cm_io__$c.mag 4 4; done; ls custom_pads/gf180_cm_io/mag custom_pads/gf180_cm_io/verilog
```

</details>

*[Ran a command (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -i 's#custom_pads/tools/make_wide_pad.py#scripts/make_wide_pad.py#' custom_pads/tools/pad_abutment_check_custom.tcl custom_pads/tools/pad_edge_check.py && git add custom_pads/tools && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q --amend --no-edit && export PDK=gf180mcuD && L=/var/tmp/w/logs4 && mkdir -p $L && cp config.txt /var/tmp/w/cfg_cm.txt && sed -i 's/^s16_an\[0\]:\tgf180_cm_io__asig_in\t\ts16_an_0$/s16_an[0]:\tgf180_cm_io__asig_in_w4_4\ts16_an_0\tabsorb=5,5/; s/^s16_an\[1\]:\tgf180_cm_io__asig_out\t\ts16_an_1$/s16_an[1]:\tgf180_cm_io__asig_out_w4_4\ts16_an_1\tabsorb=5,5/' config.txt && make clean-config >/dev/null 2>&1; make config > $L/overlap_config.log 2>&1; echo "overlap rc $?"; grep Error $L/overlap_config.log; sed -i 's/absorb=5,5/absorb=4,4/' config.txt; grep '^s16_an' config.txt; make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; grep -E 'Error|Warn' $L/config.log; grep 'wide_pads' scripts/gen_padframe.tcl; rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/padframe.log; W=/var/tmp/w/widths4.txt; cp /var/tmp/w/widths.txt $W; printf 'gf180_cm_io__asig_in_w4_4 155 -40\ngf180_cm_io__asig_out_w4_4 155 -40\n' >> $W; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag $W > $L/inv.txt; diff /var/tmp/w/inv.txt $L/inv.txt; make wrappers > $L/wrappers.log 2>&1; echo wr $?; grep -ci error $L/wrappers.log; for s in 15 16 17; do diff <(git show HEAD:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs4 && CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/abut.log 2>&1 </dev/null; grep -E 'CUSTOM_|SUMMARY|WIDE' $L/abut.log | cut -c1-120; cd custom_pads/gf180_cm_io/mag && printf 'drc off\ncrashbackups stop\nload gf180_cm_io__asig_in_w4_4\ngds write %s/asig_in_w4_4.gds\nload gf180_cm_io__asig_out_w4_4\ngds write %s/asig_out_w4_4.gds\nquit -noprompt\n' $L $L > $L/w.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/w.tcl > /dev/null 2>&1 </dev/null; cd /var/tmp/w/harness; for c in asig_in asig_out; do python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 4,4 $L/${c}_w4_4.gds gf180_cm_io__${c}_w4_4 > $L/edge_$c.log 2>&1; tail -1 $L/edge_$c.log; done
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness/magic && L=/var/tmp/w/logs4 && python3 - <<'EOF'
# build a segment cell: the left-side instances between pad_vss3v3_5 and pad_s15_an_1 (inclusive) of the generated padframe
import re
t=open('gf180mcu_padframe.mag').read().split('\n')
hdr=[l for l in t[:4]]
blocks=[];i=0
while i<len(t):
    if t[i].startswith('use '):
        j=i+1
        while j<len(t) and not t[j].startswith('box'): j+=1
        blk=t[i:j+1]; tr=[l for l in blk if l.startswith('transform')][0].split()
        a,b,c,d,e,f=map(int,tr[1:])
        if a==0 and b==1 and c==0 and d==-1:     # left side, rotation 90
            y=f/200
            if 1647 <= y <= 2232+0.1: blocks.append(blk)
        i=j+1
    else: i+=1
open('segment_s16.mag','w').write('\n'.join(hdr+['<< checkpaint >>']+[l for b in blocks for l in b]+['<< end >>'])+'\n')
print(len(blocks),'instances')
EOF
printf 'drc off\ncrashbackups stop\ngds library false\nload segment_s16\ngds write %s/segment_s16.gds\nquit -noprompt\n' $L > $L/seg.tcl; timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/seg.tcl > $L/seg.log 2>&1 </dev/null; rm -f segment_s16.mag; ls -la $L/segment_s16.gds | awk '{print $5}'; grep -ci "couldn't\|error" $L/seg.log
```

</details>

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF' | tee /var/tmp/w/logs4/bus_continuity.txt
import klayout.db as db
ly=db.Layout(); ly.read('/var/tmp/w/logs4/segment_s16.gds'); top=ly.top_cell()
print('segment', top.name, top.dbbox())
y0,y1=1722.0,2157.0      # top of vss3v3_5 .. bottom of s15_an_1: runs G75, G74, G73 and both wide pads
win=db.Region(db.DBox(-1,y0,400,y1).to_itype(ly.dbu))
for L in [(42,0),(46,0),(81,0)]:
    r=(db.Region(top.begin_shapes_rec(ly.layer(*L))).merged() & win).merged()
    polys=list(r.each())
    full=[p for p in polys if p.bbox().to_dtype(ly.dbu).bottom<=y0+0.01 and p.bbox().to_dtype(ly.dbu).top>=y1-0.01]
    print(f'{L}: {len(polys)} merged polygons in the window, {len(full)} run through it from y {y0} to {y1}')
    if len(polys)!=len(full):
        for p in polys:
            b=p.bbox().to_dtype(ly.dbu)
            if p not in full: print('   partial', b)
EOF
```

</details>

Each of Metal3, Metal4 and Metal5 has 18 bands running unbroken through the whole segment; the only partial shapes are the two bond pads. Comparing with the same segment of the unchanged frame:

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness/magic && L=/var/tmp/w/logs4 && python3 - <<'EOF'
t=open('/var/tmp/w/logs2/padframe_a0.mag').read().split('\n')
blocks=[];i=0
while i<len(t):
    if t[i].startswith('use '):
        j=i+1
        while not t[j].startswith('box'): j+=1
        blk=t[i:j+1]; a,b,c,d,e,f=map(int,[l for l in blk if l.startswith('transform')][0].split()[1:])
        if a==0 and b==1 and c==0 and d==-1 and 1647<=f/200<=2232.1: blocks.append(blk)
        i=j+1
    else: i+=1
open('segment_base.mag','w').write('\n'.join(t[:4]+['<< checkpoint >>'.replace('checkpoint','checkpaint')]+[l for b in blocks for l in b]+['<< end >>'])+'\n')
print(len(blocks))
EOF
printf 'drc off\ncrashbackups stop\nload segment_base\ngds write %s/segment_base.gds\nquit -noprompt\n' $L > $L/segb.tcl; timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/segb.tcl > /dev/null 2>&1 </dev/null; rm -f segment_base.mag; cd /var/tmp/w && python3 -I - <<'EOF' | tee -a /var/tmp/w/logs4/bus_continuity.txt
import klayout.db as db
ly=db.Layout(); ly.read('/var/tmp/w/logs4/segment_base.gds'); top=ly.top_cell()
y0,y1=1722.0,2157.0
win=db.Region(db.DBox(-1,y0,400,y1).to_itype(ly.dbu))
print('baseline (unchanged frame), same window:')
for L in [(42,0),(46,0),(81,0)]:
    r=(db.Region(top.begin_shapes_rec(ly.layer(*L))).merged() & win).merged()
    polys=list(r.each()); full=[p for p in polys if p.bbox().to_dtype(ly.dbu).bottom<=y0+0.01 and p.bbox().to_dtype(ly.dbu).top>=y1-0.01]
    print(f'{L}: {len(polys)} merged polygons, {len(full)} run through')
EOF
```

</details>

The frame around the wide pads has the same bus structure as the unchanged frame: 18 continuous bands per layer, joined only by abutment. Committing the slot 16 setup, then the note for Tim.

*[Ran a command (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git status --short | grep -v '^ M archive\|^ M magic/\|^ D magic/' ; git add config.txt scripts/gen_padframe.tcl verilog/gl/chipalooza_frame_wrapper.v verilog/gl/gf180mcu_padframe.v custom_pads/gf180_cm_io/mag/*_w4_4.mag custom_pads/gf180_cm_io/mag/gf180mcu_padframe_fill10_rails.mag custom_pads/gf180_cm_io/verilog/*_w4_4.v && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Slot 16: wide placeholder pads, absorb=4,4 (155 um)

s16_an[0] gf180_cm_io__asig_in_w4_4, s16_an[1] gf180_cm_io__asig_out_w4_4,
both absorb=4,4, made by scripts/make_wide_pad.py from the placeholder
pads (with the rails cell copied next to them).  make config regenerated
gen_padframe.tcl and the two verilog/gl netlists: runs 75 and 73 lose
4 fill10, run 74 (between the pads) 8 of 9, so 1 fill10 + fill5 stay
between them.  make padframe / wrappers: only these pads and the runs
beside them change, the bond pads stay, slot 15/16/17 wrapper labels are
unchanged;  Metal3-5 buses continuous through the segment by abutment
(18 bands per layer, as in the unchanged frame).  Placeholders, not for
tapeout;  generated magic/*.mag not committed (no logo library here).

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline c66d733..HEAD
```

</details>

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cat > /var/tmp/w/up/doc/WIDE_CUSTOM_PADS.md <<'EOF'
# Wide custom pads: a proposal for the harness

For the harness maintainer, from the owner of slot 16 (fork `tatzelbrumm/gf180mcu_ocd_chipalooza`), 2026-12-01.

## What and why

Slot 16's analog pads hold an amplifier each, which does not fit a 75 x 350 um pad (about 13900 um2 needed against
about 8000 um2 free under the rails of a gutted `gf180mcu_ocd_io` pad). Every pad of the frame stands between spacer runs
of filler cells (`9 x fill10 + fill5` = 95 um on the left and right edges, `12 x fill10 + fill5 + 2 x fill1` on top and
bottom). Proposal: a custom pad may take the room of whole `fill10` cells beside it.

- **One optional field** on the pad's line in `config.txt`: `absorb=<lo>,<hi>`, the `fill10` count taken on the pad's own
  low-x and high-x side (pad-local, as in the cell). Example: `s16_an[1]:  my_pad  s16_an_1  absorb=4,4`.
- The pad cell has the abutment box `(-10 lo, 0, 75 + 10 hi, 350)`: **its bond pad stays exactly where the 75 um pad had
  it, and no other pad moves.** Whole `fill10` cells only; the `fill5` / `fill1` of every run stay, so pads never abut.
- The wide cell carries the ring's Metal3 to Metal5 buses over its whole width **by abutment only**: it places
  `gf180mcu_padframe_fill10_rails` (new, `magic/` and `gds/`: `fill10` with only Metal3, Via3, Metal4, Via4, Metal5;
  XOR against the PDK cell 0 on those layers) in the absorbed room, exactly where the `fill10` cells were. Below the
  rails the room is free for the pad's circuits. The absorbed fillers' MOS decoupling between the rails is lost.
- `make config` **refuses**: two pads taking more from one run than it has (the message names both pads and the run);
  any absorption from a run holding the ring break `brk5` (it separates the housekeeping supply domain of the bottom
  edge from the project domain: `brk5` continues only the two VSS bands and cuts every DVDD, DVSS and VDD band); a pad
  cell whose abutment box does not match the field (FIXED_BBOX of its `.mag` in `magic/custom_io/`, else LEF width;
  a warning if no view exists yet); a malformed field.

## Branch 1, generic: `wide-custom-pads` on upstream `main` `fd1c3ba`

Five small commits, no slot-specific files:

1. Rails-only fill10 (`magic/gf180mcu_padframe_fill10_rails.mag`, `gds/gf180mcu_padframe_fill10_rails.gds`).
2. `parse_config.py`: three hooks (+20 / -2) and `scripts/wide_pads.py` (new, about 190 lines). In `gen_padframe.tcl`
   the `place_spacers_<side>` line on each side of a wide pad is replaced by the `place_pad_<side>` lines that procedure
   would run, with fewer `fill10`. **The template is not changed.**
3. `scripts/make_wide_pad.py <pad.mag> <lo> <hi>`: builds the wide cell from a 75 um pad (`.mag`), with the rails cell.
4. `README` ("Wide custom pads", after the pad types) and a comment in the `config.txt` header.
5. This note.

**Default unchanged, byte for byte:** `make clean-config config` with the patched scripts on the unmodified `config.txt`
(and on the one with the new comment) writes `scripts/gen_padframe.tcl`, `verilog/gl/gf180mcu_padframe.v` and
`verilog/gl/chipalooza_frame_wrapper.v` identical (`cmp`) to those of the unpatched scripts, with the same console
output. Review risk: everything is behind the new field; `wide_pads.py` repeats the spacer composition of
`place_spacers_*` (`FILL10_PER_RUN`, `spacer_lines()`), which must follow if the template's runs change.

## Branch 2, the owner's setup: on the fork's `custom_padframe` `c66d733`

The same commits (the `parse_config.py` hooks re-applied to that branch's version), then the fork's custom-pad checks
(`custom_pads/tools/pad_abutment_check_custom.tcl`, `pad_edge_check.py --absorb <lo>,<hi>`) taught the wide box, and
slot 16's two placeholder pads at `absorb=4,4` (155 um). Results: `make config padframe wrappers` pass (only the known
missing-logo line of this PDK); only those two pads and the runs beside them change; their bond pads stay; the slot
15, 16 and 17 wrapper labels are unchanged; both checks pass; the Metal3, Metal4 and Metal5 buses run through the
segment from `vss3v3_5` to `s15_an[1]` as 18 unbroken bands each, the same as in the unchanged frame; `absorb=5,5` on
both pads stops `make config` (run 74 has 9 `fill10`, the two pads would take 10). Not run: frame LVS, DRC.

To take only the generic part: `git pull <fork> wide-custom-pads` or cherry-pick its five commits onto `main`.
EOF
cd /var/tmp/w/up && git add doc/WIDE_CUSTOM_PADS.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "doc/WIDE_CUSTOM_PADS.md: note for the harness maintainer

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && wc -l scripts/wide_pads.py && cd /var/tmp/w/harness && git fetch -q /var/tmp/w/up wide-custom-pads-v2 && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick FETCH_HEAD >/dev/null && git log --oneline -1 && git -C /var/tmp/w/up log --oneline fd1c3ba..wide-custom-pads-v2
```

</details>

*[Ran a command (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && sed -i 's/(new, about 190 lines)/(new, 179 lines)/' doc/WIDE_CUSTOM_PADS.md && git add doc && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q --amend --no-edit && cd /var/tmp/w/harness && git reset -q --hard HEAD~1 && git fetch -q /var/tmp/w/up wide-custom-pads-v2 && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick FETCH_HEAD >/dev/null && git log --oneline c66d733..HEAD; git -C /var/tmp/w/up log --oneline -1; P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches; cd /home/user/gf180_cm_ip__single2diff2single && git rm -q -r docs/migration/padframe-fillers/fork_patches && mkdir -p $P && git -C /var/tmp/w/up format-patch -q --binary -o $P/1-generic-on-upstream-main-fd1c3ba fd1c3ba..wide-custom-pads-v2 && git -C /var/tmp/w/harness format-patch -q --binary -o $P/2-owner-setup-on-custom_padframe-c66d733 c66d733..wide-custom-pads-cm2 && git -C /var/tmp/w/harness format-patch -q --binary -o $P/0-history-asymmetric-first-version-on-custom_padframe-c66d733 c66d733..padframe-fillers/absorb-fillers && ls $P/*; du -sh $P
```

</details>

Verifying each series applies with `git am` to its base and reproduces the tree:

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches; for spec in "up fd1c3ba 1-generic-on-upstream-main-fd1c3ba wide-custom-pads-v2" "harness c66d733 2-owner-setup-on-custom_padframe-c66d733 wide-custom-pads-cm2" "harness c66d733 0-history-asymmetric-first-version-on-custom_padframe-c66d733 padframe-fillers/absorb-fillers"; do set -- $spec; R=/var/tmp/w/$1; git -C $R worktree add -q /var/tmp/w/at $2 2>/dev/null; (cd /var/tmp/w/at && git -c user.name=t -c user.email=t@t am -q $P/$3/*.patch && [ $(git rev-parse HEAD^{tree}) = $(git -C $R rev-parse $4^{tree}) ] && echo "$3: applies, tree identical"); git -C $R worktree remove --force /var/tmp/w/at; done
```

</details>

All three series apply cleanly and reproduce their branches. Rewriting section 6 of the report for the final state.

*[Ran a command (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

~~~~sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && cp /var/tmp/w/widths4.txt prototype/widths4.txt && cp /var/tmp/w/logs4/bus_continuity.txt prototype/bus_continuity.txt && python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
i=s.index('**Final state (2026-12-01, 23:00 UTC): section 6.**'); j=s.index('\n## Assumptions')
s=s[:i]+'''**Final state (2026-12-01, about 23:40 UTC): section 6.** Owner's requirements up to `82cfd31` on `migration`: two
counts per pad, `absorb=<lo>,<hi>` (whole `fill10` stripes, pad-local low-x / high-x side), symmetric `4,4` for both
slot 16 pads (155 um); bond pad in place; `make config` refuses overlapping runs and any absorption from a ring-break
run; with no field the generated files are byte-identical to the original scripts' (`cmp`). Delivered as three
`git format-patch` directories in `fork_patches/` (generic series on upstream `main` `fd1c3ba`, owner's setup on
`custom_padframe` `c66d733`, and the first asymmetric version kept as history). Sections 2, 3 B and 5's pick describe
earlier versions and are superseded.
'''+s[j:]
i=s.index('## 6. '); j=s.index('## Pass / fail')
s=s[:i]+'''## 6. Final harness change (owner's requirements 1 to 8, `PADFRAME_FILLER_TASK.md` on `migration` `82cfd31`)

### 6.1 Parameter and checks

`config.txt`, optional last field on a dedicated pad's line: **`absorb=<lo>,<hi>`**, the number of whole
`gf180mcu_ocd_io__fill10` stripes the pad takes on its pad-local low-x and high-x side (pad-local as in the pad cell:
x 0..75 is the pad, y = 350 the core edge). Two counts, as the owner settled (22:45); slot 16 uses `4,4`.

```
s16_an[1]:	gf180_cm_io__asig_out_w4_4	s16_an_1	absorb=4,4
```

- The pad cell's abutment box must be `(-10 lo, 0, 75 + 10 hi, 350)` (bond pad in place); `scripts/wide_pads.py` reads
  `FIXED_BBOX` of the cell's `.mag` (`magic/custom_io/` as `setup_custom.sh` makes it, or `custom_pads/*/mag/`), else
  the LEF width; no view yet: a warning.
- Every spacer run: the stripes taken by the pads on its two sides together may not exceed its `fill10` count (9
  left/right, 12 top/bottom); a run holding `brk5` may not be absorbed at all. Violations stop `make config`:
  `Error:  spacer run 74 (left) has 9 fill10, but s16_an[1] (5) and s16_an[0] (5) take 10 (the pads would overlap)` and
  `Error:  spacer run 82 (left) holds the ring break brk5;  it separates supply domains and must not be absorbed:  ...`
  [V: overlap from a test `config.txt` with `absorb=5,5` on both slot 16 pads, `outputs4/overlap_config.log`; ring break
  from a direct call of `absorb_fillers()`, because no dedicated pad sits next to a `brk5` today].
- The template is not changed: the `place_spacers_<side>` line beside a wide pad is replaced in `gen_padframe.tcl` by the
  `place_pad_<side>` lines that procedure would run, with fewer `fill10`; the `fill5` / `fill1` always stay.
- Size: `scripts/wide_pads.py` 179 lines (new), `parse_config.py` +20 / -2, `scripts/make_wide_pad.py` 63 lines (new),
  the fork's two checks +16 / +22, README / config comments. Written and tested in about 3 hours in all versions.

### 6.2 Slot 16 at 4,4 (155 um)

Each pad gains two strips of `(40 - 4) x 279` = 36 x 279 um (2 um margin to the pad's own edge and to the remaining
filler), 10044 um2 each [I, assumption 4]:

| | per pad |
| --- | --- |
| width | 155 um (75 + 2 x 40) |
| free area | 7960 + 2 x 10044 = **28048 um2**: 2.02x the output pad's 13910, 2.19x the input pad's 12805 (before routing) |
| left between the two slot 16 pads | 1 fill10 + fill5 = 15 um (run 74: 8 of 9 taken) |
| `stack2` (22.54 um wide) | fits a strip |
| `array4`, `stack4` (36.42 um wide) | **do not fit a 36 um strip by 0.42 um** with the 2 um margins; they fit if the margin on one side is at most 1.58 um, or if the wide pad drops its own side substrate-tap ring at the inner edge so the strip joins the pad's zones (then D0 is about 148 x 54.75 um) [I, needs DRC] |

**Is 4 enough?** By area clearly yes (2x). For the 36.42 um arrays it is 0.42 um short in a strip on its own; the owner's
two-count parameter allows more on the outer sides without touching the shared run: `s16_an[1]` `absorb=4,5` (5 from
run 75) and `s16_an[0]` `absorb=5,4` (5 from run 73; pad-local sides on the left edge: `hi` faces the run below),
giving each pad one 46 um strip (arrays fit with 9.6 um to spare) and one 36 um strip, 165 um wide, still leaving
4 fill10 + fill5 in runs 75 and 73 [I]. Or keep 4,4 and drop the inner ring.

### 6.3 Buses by abutment (owner item 6)

The wide cell is the pad plus rails-only stripes placed exactly where the `fill10` were; no straps. Check
[V, `prototype/bus_continuity.txt`]: the frame segment from `vss3v3_5` to `s15_an[1]` (19 instances of the generated
pad frame, written to GDS by Magic) has on Metal3, Metal4 and Metal5 each **18 merged bands that run unbroken** from
y 1722 to 2157 (through both wide pads and runs 75, 74, 73) plus the two bond-pad plates; the same segment of the
unchanged frame gives the same 18 + 2. This is a geometric connectivity check of each bus layer (one polygon per band
= one net per band), not a Magic netlist extraction (budget).

### 6.4 Slot 15's cells and the ring breaks (owner item 7; nothing changed for slot 15)

- **Next to slot 15's pads the pad frame has no ring break**: runs 71, 72, 73 are plain `9 x fill10 + fill5` [V,
  `FILLER_INVENTORY.md`]. The frame's only ring breaks are two `brk5`, in run 17 (right edge, between `vdd5v0_0` and
  `vdd3v3_0`) and run 82 (left edge, between `vss3v3_6` and `vdd3v3_4`), both near the bottom corners [V].
- **`brk5` is a ring break**: on Metal3/4/5 it carries only the two `VSS` bands (y 246-253, 318-325, labelled `VSS`) and
  cuts every `DVDD`, `DVSS` and `VDD` band [V, KLayout on the PDK GDS]. The two breaks split the ring into the bottom
  edge (SPI, clock, gpio pads, `vddd` = `gf180mcu_ocd_io__vdd` pads `vddd_0/1`: the "global/housekeeping 3.3 V domain")
  and the rest (project pads, project 3.3 V supply `vdd3v3_*`, project 5 V `vdd5v0_*`); `VSS` is common ("project and
  housekeeping 3.3 V domain ground return", `doc/gf180mcu_chipalooza_harness.ps`) [V by reading]. They are necessary
  and stay; the script refuses to absorb from them.
- **The kinked cells near slot 15 are slot 15's own**, inside its slot, not pad-frame cells: `pad_rails` (75 x 143) and
  two `pad_rails_shift` (50 x 143, bands stepping 0-17, 16-35, 32-53 ...) at slot-local x 25-168, a private copy of the
  rail pattern that feeds the two `fstx_test` cells [V, KLayout on `final/gds/slot_15.gds`]. They are plain metal, not
  ring breaks; they would become unnecessary only if the transmitters moved into the frame (section 4), which needs
  `absorb=8,0`-like counts per pad (asymmetric, 8 + 8 would overlap in run 72 if both took from it: slot 15 would take
  from runs 72 and 71 on one side each) and slot 15's designer.

### 6.5 Patch series (owner item 5): `fork_patches/`

| Directory | Applies to | Commits (subject) |
| --- | --- | --- |
| `1-generic-on-upstream-main-fd1c3ba/` (for Tim) | `RTimothyEdwards/gf180mcu_ocd_chipalooza` `main` `fd1c3ba` | rails-only fill10 cell; `parse_config.py` + `wide_pads.py`; `make_wide_pad.py`; README + `config.txt` comment; `doc/WIDE_CUSTOM_PADS.md` (note for Tim, describing both series) |
| `2-owner-setup-on-custom_padframe-c66d733/` | fork `custom_padframe` `c66d733` | the same five (hooks re-applied to that branch's `parse_config.py`), custom-pad checks for wide pads, slot 16 placeholder pads at `absorb=4,4` |
| `0-history-asymmetric-first-version-on-custom_padframe-c66d733/` (kept as history, owner 22:27) | fork `custom_padframe` `c66d733` | first version (`absorb=<lo>,<hi>` with the template changed), slot 16 at `3,3` |

`git am` of each directory on its base reproduces the local branch's tree exactly [V]. The coordinator pushes them to
new branches of the fork (this session's push access was refused). The interim one-count series (`absorb=<n>`) is not
delivered; it is in this branch's history (`91eb182`).

### 6.6 Evidence

| Check | Command / file | Result |
| --- | --- | --- |
| default byte for byte, upstream | original vs patched scripts, unmodified and documented `config.txt`; `cmp` of `gen_padframe.tcl`, `gf180mcu_padframe.v`, `chipalooza_frame_wrapper.v`; logs diffed | identical [V] |
| default byte for byte, fork | the same on `c66d733` | identical [V] |
| overlap refused | `absorb=5,5` on both slot 16 pads, `outputs4/overlap_config.log` | stops, names run 74 and both pads [V] |
| ring break refused | `absorb_fillers()` on a run with `brk5` | refused [V] |
| 4,4: config, padframe, wrappers | `outputs4/config.log`, `padframe.log`, `wrappers.log` | rc 0, only the known logo line [V] |
| placement | `outputs4/inv.txt` vs baseline | only runs 75/74/73 (95 -> 55 / 15 / 55) and the two pads (1777-1932, 1947-2102) change; bond pads at 1817-1892 / 1987-2062; others unmoved [V] |
| wrapper labels slots 15/16/17 | sorted label diff | identical [V] |
| custom-pad checks | `outputs4/abut.log`, `edge_asig_*.log` | `custom_bad 0`, `WIDE ... 4 + 4`; `EDGE_SUMMARY ok` [V] |
| buses by abutment | `prototype/bus_continuity.txt` | 18 unbroken bands per layer, as unchanged frame [V] |
| not run | frame LVS / extraction, DRC of a wide pad, full-chip DRC | |

'''+s[j:]
open(p,'w').write(s)
EOF
grep -n '^## \|^### ' REPORT.md | sed -n 1,40p
~~~~

</details>

*[Ran a command (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

~~~~sh
python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
i=s.index('\n## Assumptions')
s=s[:i]+'''
**Answer.** Making a custom pad wider by taking whole filler cells beside it is easy and low-risk for the harness. Every
pad stands between plain filler runs (95 um on the left and right edges); the generator places cells one after another,
so a wider pad that replaces some `fill10` moves no other pad and not its own bond pad. The change is one optional
config field per pad (`absorb=<lo>,<hi>`), a 179-line helper (`scripts/wide_pads.py`) with three hooks in
`parse_config.py`, a rails-only filler cell and a cell builder; the template is untouched and the default output is
byte-identical. Effort so far about 3 hours; review by the harness maintainer, who must accept it (it changes the "75 x
350 um" custom-pad contract). For slot 16, `absorb=4,4` gives 155 um wide pads with about 28000 um2 free each (2x the
need); the 36.42 um wide arrays need 0.42 um more than a 36 um strip offers, which `4,5` / `5,4` (165 um) or a relaxed
inner margin provides.
'''+s[i:]
o=s[s.index('  ring breaks; they would become unnecessary'):s.index('### 6.5')]
s=s.replace(o,'''  ring breaks. They would become unnecessary only if the transmitters moved into the frame (section 4): each needs a
  79 um strip, 8 stripes on one side of its pad (`absorb=8,0` for both pads, taking from runs 72 and 71), which the
  overlap check allows; that is slot 15's designer's decision.

''')
s=s.replace('## Pass / fail\n','## Pass / fail (earlier versions; the final checks are in section 6.6)\n',1)
i=s.index('## Rerun'); s=s[:i]+'''## Rerun (final version)

```
# generic series, on upstream main
git clone https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza up && cd up && git checkout fd1c3ba
export PDK=gf180mcuD; make clean-config; make config; mkdir -p ../orig
cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v ../orig/; git checkout -- .
git checkout -b wide-custom-pads && git am <this repo>/docs/migration/padframe-fillers/fork_patches/1-generic-on-upstream-main-fd1c3ba/*.patch
git show fd1c3ba:config.txt > config.txt; make clean-config; make config
for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp ../orig/$(basename $f) $f; done

# owner's setup
git clone -b custom_padframe https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza cm && cd cm      # c66d733
git checkout -b wide-custom-pads-cm && git am <this repo>/docs/migration/padframe-fillers/fork_patches/2-owner-setup-on-custom_padframe-c66d733/*.patch
export PDK=gf180mcuD; make clean-config; make config; make padframe; make wrappers
python3 -I <this repo>/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag <this repo>/docs/migration/padframe-fillers/prototype/widths4.txt
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc \\
    custom_pads/tools/pad_abutment_check_custom.tcl
# overlap test: absorb=5,5 on both s16 lines -> make config stops naming run 74 and both pads
```
'''
open(p,'w').write(s)
EOF
python3 - <<'EOF'
p='/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/SUMMARY.md'
open(p,'w').write("""# Session padframe-fillers: summary

Feasibility study, then the harness change. Full report: `REPORT.md` (section 6 is the final state); per-pad filler
table `FILLER_INVENTORY.md`; the change as `git format-patch` directories in `fork_patches/` (one per fork branch, base
commit in the directory name). Logs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

- `absorb=<lo>,<hi>` on a custom pad's `config.txt` line: the pad takes whole `fill10` cells on each side (bond pad in
  place, no other pad moves, fill5 always stays). `make config` refuses overlapping runs, any absorption from a ring
  break (`brk5`) and a cell whose box does not match. Without the field the generated files are byte-identical (`cmp`).
- Generic series for the harness maintainer on upstream `main` `fd1c3ba`; owner's setup on `custom_padframe` `c66d733`
  with slot 16 at `absorb=4,4` (155 um), tested through config / padframe / wrappers, both custom-pad checks and a bus
  continuity check (18 unbroken bands per layer, as in the unchanged frame). First asymmetric version kept as history.
- Slot 16 at 4,4: about 28000 um2 free per pad (2x the need); 36.42 um arrays need `4,5`/`5,4` or a relaxed inner margin.
- No ring break next to slot 15; the two `brk5` separate the housekeeping (bottom) and project supply domains and stay.

No circuit was changed; the three first criteria do not apply.
""")
EOF
cd /home/user/gf180_cm_ip__single2diff2single && git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: final harness change absorb=<lo>,<hi> with overlap and ring-break refusal, slot 16 at 4,4, bus continuity, ring-break analysis; three format-patch series

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1 | tail -1; git log --oneline -1
~~~~

</details>

Pushed (`452c678`). Notes, chat log, and the message to the coordinator.

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs4 && cp /var/tmp/w/logs4/*.log /var/tmp/w/logs4/inv.txt /var/tmp/w/logs4/bus_continuity.txt $N/outputs4/ && cp /var/tmp/w/byte/v2_*.log $N/outputs4/ && cp /var/tmp/w/byte_cm/v2_patched.log $N/outputs4/cm_v2_patched_config.log; cat >> $N/RUNLOG.md <<'EOF'

## 2026-12-01 (about 22:30 to 23:45 UTC): owner's items 4 to 8 (two counts, no overlap, ring breaks, buses, patches)

- Checked the owner's items in `PADFRAME_FILLER_TASK.md` on `migration` (`ba2b33e` .. `82cfd31`).
- `brk5` vs `fill5` (KLayout, PDK GDS): `brk5` keeps only the two VSS bands on Metal3-5, cuts all DVDD/DVSS/VDD bands.
  Ring breaks in the frame: runs 17 and 82 only; none next to slot 15 (runs 71-73 plain). Slot 15's kinked rails are its
  own `pad_rails` / `pad_rails_shift` cells inside the slot.
- `wide_pads.py` v2: `absorb=<lo>,<hi>`, box check (-10lo,0,75+10hi,350), per-run overlap check naming both pads,
  ring-break refusal, expanded spacer lines (template untouched). Byte test identical on `fd1c3ba` and `c66d733`
  (original and documented config). Overlap (`5,5`) refused; ring-break refusal by a direct call.
- Generic series on `fd1c3ba`: rails cell, wide_pads + hooks, `scripts/make_wide_pad.py`, README/config comment, note.
  Owner series on `c66d733`: the same, checks (from the first version), slot 16 `absorb=4,4`; config/padframe/wrappers
  pass, placement and labels as expected, checks pass.
- Bus continuity: segment `vss3v3_5`..`s15_an[1]` written to GDS by Magic from the padframe's use blocks; 18 unbroken
  bands per layer on Metal3/4/5, same as the unchanged frame (`bus_continuity.txt`). Geometric, not a netlist extraction.
- Three format-patch directories (history / generic / owner); `git am` reproduces each tree. Report section 6
  rewritten; pushed `452c678`.
EOF
cd /home/user/sudel/sudelbuecher/chatlog && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl 2026-12-01_opus_migration_padframe-fillers.md "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG and outputs of the final absorb=<lo>,<hi> change, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1; git log --oneline -1
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

The harness change is finished and delivered as three patch sets for the coordinator to apply with `git am` and push to your fork. With no `absorb=` field the scripts produce byte-identical output, and both slot 16 pads at 155 µm pass every harness step I ran. For your amplifier arrays, 4,4 is 0.42 µm short; I recommend 4,5 and 5,4 instead (details below).

**How the setting works:** a custom pad's line in `config.txt` can end in `absorb=<lo>,<hi>`. That is the number of whole 10 µm filler cells (`fill10`) the pad takes on each side. The bond pad stays where it was, no other pad moves, and at least a 5 µm filler stays between neighbouring pads. `make config` stops with a clear message if:
- the two pads beside one filler run take more than it holds. Tested with 5,5 on both slot 16 pads: it named run 74 and both pads.
- a pad would take cells from a run that contains a ring break (`brk5`). No custom pad sits next to one today, so I tested this through a direct call to the script.
- the pad cell's size doesn't match the counts.

The pad-frame template itself is not changed.

**Default unchanged:** I ran the original and the patched scripts on the unmodified `config.txt` and compared the three generated files with `cmp`. They are byte-identical, on both upstream `main` and your `custom_padframe`.

**Slot 16 at 4,4 (155 µm wide):**
- `make config`, `make padframe` and `make wrappers` pass.
- Only the two pads and the filler runs beside them change; one `fill10` + `fill5` stays between them, and the bond pads don't move.
- Slot 15/16/17 wrapper labels are unchanged, and both custom-pad checks pass.
- The supply rails stay continuous: around the wide pads each of Metal3, Metal4 and Metal5 has 18 unbroken bands, the same as the unchanged frame. That was a geometry check per layer, not a full netlist extraction.
- Free area is about 28,000 µm² per pad, about twice what the amplifiers need (estimate, not a layout).

**Decision for you:** each pad gets two 36 µm strips. The 2-transistor stack (22.54 µm wide) fits, but the 4-unit array and 4-transistor stack (36.42 µm) miss by 0.42 µm. Two fixes:
- **4,5 on `s16_an[1]` and 5,4 on `s16_an[0]` (165 µm, recommended):** the extra cell comes from the outer runs, and the shared run between the pads is unchanged.
- **Keep 4,4:** relax one 2 µm margin, or drop the pad's inner tap ring. Either needs DRC.

**Slot 15 and ring breaks (nothing changed there):**
- There are no ring breaks next to slot 15's pads.
- The frame's only two `brk5` cells separate the bottom edge's housekeeping supply from the project supply, sharing only the 3.3 V core ground. They are needed and stay, and the script refuses to take cells from them.
- The kinked rails near slot 15 are its own rail copies inside its slot, not pad-frame cells.

Not run: pad-frame LVS and DRC of a wide pad.

The patch directories, each named with the commit it applies to (all three reproduce their branches exactly):
- `1-generic-on-upstream-main-fd1c3ba`: the generic change for Tim, with `doc/WIDE_CUSTOM_PADS.md` as his note covering both sets.
- `2-owner-setup-on-custom_padframe-c66d733`: the same plus the checks and slot 16 at 4,4.
- `0-history-asymmetric-first-version-on-custom_padframe-c66d733`: the first version, kept as history as you asked.

Report pushed at `452c678` on `claude/padframe-fillers` (section 6 is the final state). Run log and chat log are on `sudel_buecher`, the coordinator has been told, and I've stopped.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `SUMMARY.md`
- `fork_patches/`

## Turn 5 — 2026-12-01 23:36

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>2 unread notifications (message from another Claude session: 2)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (24 lines of output).]*

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git checkout -q -b wcp3 wide-custom-pads && git log --oneline -1 && git checkout wide-custom-pads-v2 -- scripts/parse_config.py scripts/wide_pads.py scripts/make_wide_pad.py README config.txt && git status --short && python3 - <<'EOF'
p='scripts/wide_pads.py'; s=open(p).read()
o="""absorbrex = re.compile(r'^absorb=([0-9]+),([0-9]+)$')"""
assert o in s
s=s.replace(o,"""absorbrex = re.compile(r'^absorb=([0-9]+)(?:,([0-9]+))?$')    # absorb=<n> is short for absorb=<n>,<n>""")
o2="""    return (int(amatch.group(1)), int(amatch.group(2)))"""
s=s.replace(o2,"""    lo = int(amatch.group(1))
    return (lo, int(amatch.group(2)) if amatch.group(2) is not None else lo)""")
s=s.replace("        raise ValueError('bad field \"' + field + '\" (expected absorb=<lo>,<hi>)')","        raise ValueError('bad field \"' + field + '\" (expected absorb=<lo>,<hi> or absorb=<n>)')")
s=s.replace("""# optional field "absorb=<lo>,<hi>":""","""# optional field "absorb=<lo>,<hi>" ("absorb=<n>" is short for "absorb=<n>,<n>"):""")
open(p,'w').write(s)
EOF
python3 -I -c "
import sys; sys.path.insert(0,'scripts'); import wide_pads as w
print(w.parse_absorb('absorb=4'), w.parse_absorb('absorb=4,5'), w.parse_absorb(None))"
```

</details>

*[Ran a command (in the cloud container; 22 lines of output).]*

<details><summary>command</summary>

```sh
M=/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/mag; awk '/^<< labels >>/{f=1;next} /^<</{f=0} f' $M/gf180_cm_io__asig_out.mag | head -6; awk '/^<< labels >>/{f=1;next} /^<</{f=0} f' $M/gf180_cm_io__asig_out.mag | awk '{print $1}' | sort | uniq -c; sed -n '/<< properties >>/,$p' $M/gf180_cm_io__asig_out.mag; awk '/^<< labels >>/{f=1;next} /^<</{f=0} f' /var/tmp/w/harness/custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out.mag | head -4
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git rm -q magic/gf180mcu_padframe_fill10_rails.mag gds/gf180mcu_padframe_fill10_rails.gds && cat > scripts/gen_fill10_rails.tcl <<'EOF'
# SPDX-License-Identifier: Apache-2.0
#
# gen_fill10_rails.tcl:  make gf180mcu_padframe_fill10_rails.mag in the current
# directory from the PDK's gf180mcu_ocd_io__fill10:  the same 10 x 350 um cell
# with only its Metal3, Via3, Metal4, Via4 and Metal5 (the pad ring's supply
# rails), nothing below.  Wide custom pads (config.txt "absorb=", see
# scripts/wide_pads.py) place it in the room of the fill10 cells they replace.
#
# Sourced by gen_padframe.tcl (in magic/) when config.txt declares a wide pad,
# or run on its own from magic/:
#	magic -dnull -noconsole -rcfile <pdk magicrc> ../scripts/gen_fill10_rails.tcl

drc off
crashbackups stop
units microns
snap internal
load gf180mcu_ocd_io__fill10 -silent
select top cell
expand
flatten gf180mcu_padframe_fill10_rails
load gf180mcu_padframe_fill10_rails -silent
select top cell
box values -1 -1 11 351
erase *,-m3,-via3,-m4,-via4,-m5
foreach t {m1 m2 via1 via2} {catch {erase $t}}
erase labels
property FIXED_BBOX "0 0 10 350"
save gf180mcu_padframe_fill10_rails
# Device types (the fillers' MOS decoupling capacitors) that "erase" leaves
# in the flattened cell are removed from the saved file.
set fh [open gf180mcu_padframe_fill10_rails.mag r]; set text [read $fh]; close $fh
set out {}; set keep 1
foreach line [split $text "\n"] {
    if {[regexp {^<< (.*) >>$} $line -> layer]} {
	set keep [expr {[lsearch -exact {checkpaint metal3 via3 metal4 via4 metal5 properties end} $layer] >= 0}]
    }
    if {$keep || [regexp {^(magic|tech|magscale|timestamp)} $line]} {lappend out $line}
}
set fh [open gf180mcu_padframe_fill10_rails.mag w]; puts -nonewline $fh [join $out "\n"]; close $fh
load gf180mcu_padframe_fill10_rails -silent
puts stdout "gen_fill10_rails.tcl:  wrote gf180mcu_padframe_fill10_rails.mag"
if {![info exists ::wide_pads_inline]} {quit -noprompt}
EOF
mkdir -p /var/tmp/w/rt && cd /var/tmp/w/rt && rm -f *.mag && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc /var/tmp/w/up/scripts/gen_fill10_rails.tcl > gen.log 2>&1 </dev/null; tail -2 gen.log; grep -E '^<<|FIXED' gf180mcu_padframe_fill10_rails.mag | tr '\n' ' '; echo; diff <(grep -v timestamp gf180mcu_padframe_fill10_rails.mag) <(grep -v timestamp /var/tmp/w/proto/mag/gf180_cm_io__fill10_rails.mag) | head -5; echo diffrc $?
```

</details>

The generated rails cell is identical (apart from its timestamp) to the committed one that XORed to 0 against the PDK. Now `make_wide_pad.py`, instancing the pad:

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && cat > scripts/make_wide_pad.py <<'EOF'
#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
#
# make_wide_pad.py:  a wide custom pad for config.txt "absorb=<lo>,<hi>" (scripts/wide_pads.py).
#
# usage:  python3 scripts/make_wide_pad.py <pad.mag> <lo> <hi>
#
# Writes <cell>_w<lo>_<hi>.mag next to the 75 x 350 um pad <cell>.mag:  a new cell that INSTANCES the pad unchanged
# (as "pad_0" at the origin, so the pad keeps its own views:  Magic writes it from its GDS_FILE if it has one, and
# nothing of its geometry, markers or labels is altered) plus <lo> instances of gf180mcu_padframe_fill10_rails at
# x -10*lo..0 and <hi> at x 75..75+10*hi;  abutment box (-10*lo, 0, 75+10*hi, 350), so the bond pad stays in place.
# The rails-only stripes abut the pad and each other exactly as the frame's fill10 cells do (buses by abutment only);
# below them the room is free for the pad's circuits, which the designer adds to the wide cell.
# The pad's port labels are repeated (sticky) in the wide cell, so the padframe generator finds the pins.
# The rails cell is made in magic/ by scripts/gen_fill10_rails.tcl;  the wide cell refers to it by a relative path.
# If ../verilog/*.v beside the pad's directory has the pad's module, the renamed module is written there too.

import os
import re
import sys

if len(sys.argv) != 4:
    sys.exit('usage: make_wide_pad.py <pad.mag> <lo> <hi>')
magfile, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
magdir, cell = os.path.dirname(os.path.abspath(magfile)), os.path.splitext(os.path.basename(magfile))[0]
new = cell + '_w' + str(lo) + '_' + str(hi)
with open(magfile, 'r') as ifile:
    s = ifile.read()
if not re.search(r'^magscale 1 10$', s, re.M) or 'string FIXED_BBOX 0 0 15000 70000' not in s:
    sys.exit(cell + ': expected magscale 1 10 and the abutment box 0 0 75 350')
railsdir = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'magic'), magdir)

lines = ['magic', 'tech gf180mcuD', 'magscale 1 10', 'timestamp 0', '<< checkpaint >>',
         'rect ' + str(-2000 * lo - 2000) + ' -2000 ' + str(15000 + 2000 * hi + 2000) + ' 72000',
         'use ' + cell + '  pad_0', 'timestamp 0', 'transform 1 0 0 0 1 0', 'box 0 0 15000 70000']
xs = [-2000 * (k + 1) for k in range(lo)] + [15000 + 2000 * k for k in range(hi)]
for k, x in enumerate(xs):
    lines += ['use gf180mcu_padframe_fill10_rails  absorbed_' + str(k) + ' ' + railsdir, 'timestamp 0',
              'transform 1 0 ' + str(x) + ' 0 1 0', 'box 0 0 2000 70000']
# The pad's labels and ports, made sticky so that they keep their layer without paint in this cell.
lmatch = re.search(r'^<< labels >>\n(.*?)(?=^<< )', s, re.M | re.S)
if lmatch:
    lines.append('<< labels >>')
    for line in lmatch.group(1).splitlines():
        words = line.split()
        if words and words[0] in ('flabel', 'rlabel') and words[2] != 's':
            words.insert(2, 's')
            line = ' '.join(words)
        lines.append(line)
lines.append('<< properties >>')
lines.append('string FIXED_BBOX ' + str(-2000 * lo) + ' 0 ' + str(15000 + 2000 * hi) + ' 70000')
lines += re.findall(r'^string LEF.*$', s, re.M)
lines.append('<< end >>')
with open(os.path.join(magdir, new + '.mag'), 'w') as ofile:
    ofile.write('\n'.join(lines) + '\n')

vdir = os.path.join(os.path.dirname(magdir), 'verilog')
if os.path.isdir(vdir):
    vtext = ''.join(open(os.path.join(vdir, f)).read() for f in sorted(os.listdir(vdir)) if f.endswith('.v'))
    m = re.search(r'^module[ \t]+' + re.escape(cell) + r'\b.*?^endmodule', vtext, re.M | re.S)
    if m:
        with open(os.path.join(vdir, new + '.v'), 'w') as ofile:
            ofile.write('// ' + new + ': ' + cell + ' widened by ' + str(lo) + ' + ' + str(hi)
                        + ' fill10 (scripts/make_wide_pad.py)\n'
                        + re.sub(r'^module[ \t]+' + re.escape(cell), 'module ' + new, m.group(0)) + '\n')
print(new, 'abutment box', -10 * lo, 0, 75 + 10 * hi, 350)
EOF
python3 - <<'EOF'
p='scripts/parse_config.py'; s=open(p).read()
o="""tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)
wide_pad_errors += errors
"""
assert o in s
s=s.replace(o,o+"""tcl_lines = wide_pads.add_rails_cell(tcl_lines, padlist)
""")
open(p,'w').write(s)
p='scripts/wide_pads.py'; s=open(p).read()
s+='''

def add_rails_cell(tcl_lines, padlist):
    """If a wide pad is declared, have gen_padframe.tcl make magic/gf180mcu_padframe_fill10_rails.mag from the PDK's
    fill10 (scripts/gen_fill10_rails.tcl) before it creates the pad frame.  Unchanged otherwise."""
    if all(rec[2] == (0, 0) for rec in padlist.values()):
        return tcl_lines
    k = next(k for k, line in enumerate(tcl_lines) if line.startswith('load gf180mcu_padframe'))
    return tcl_lines[:k] + ['# Rails-only fill10 for the wide custom pads (wide_pads.py)', 'set ::wide_pads_inline 1',
                            'source ../scripts/gen_fill10_rails.tcl', ''] + tcl_lines[k:]
'''
s=s.replace("""# Metal3-Metal5 rails over its whole width (magic/gf180mcu_padframe_fill10_rails
# is fill10 with only those rails;  scripts/make_wide_pad.py builds the cell).""","""# Metal3-Metal5 rails over its whole width (magic/gf180mcu_padframe_fill10_rails,
# fill10 with only those rails, made from the PDK's fill10 by
# scripts/gen_fill10_rails.tcl, which gen_padframe.tcl sources when a wide pad
# is declared;  scripts/make_wide_pad.py builds the wide cell).""")
open(p,'w').write(s)
EOF
grep -n 'load gf180mcu_padframe' scripts/gen_padframe_template.tcl | head -3; export PDK=gf180mcuD; make clean-config >/dev/null 2>&1; make config > /var/tmp/w/byte/v3.log 2>&1; echo rc $?; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$(basename $f) $f && echo "$(basename $f) identical"; done; diff /var/tmp/w/up_orig_config.log /var/tmp/w/byte/v3.log && echo LOG_SAME; git checkout -q -- archive magic/chipalooza_frame_wrapper.mag magic/gf180mcu_padframe.mag scripts/gen_padframe.tcl verilog
```

</details>

Default output is still byte-identical with the rails-cell hook in place. Committing on top of the pushed upstream head in small steps:

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && mkdir -p /var/tmp/w/full && cp scripts/wide_pads.py scripts/parse_config.py /var/tmp/w/full/ && python3 - <<'EOF'
p='scripts/wide_pads.py'; s=open(p).read()
s=s[:s.index('\n\ndef add_rails_cell')]+'\n'
s=s.replace("""# Metal3-Metal5 rails over its whole width (magic/gf180mcu_padframe_fill10_rails,
# fill10 with only those rails, made from the PDK's fill10 by
# scripts/gen_fill10_rails.tcl, which gen_padframe.tcl sources when a wide pad
# is declared;  scripts/make_wide_pad.py builds the wide cell).""","""# Metal3-Metal5 rails over its whole width (magic/gf180mcu_padframe_fill10_rails
# is fill10 with only those rails).""")
open(p,'w').write(s)
p='scripts/parse_config.py'; s=open(p).read()
s=s.replace("tcl_lines = wide_pads.add_rails_cell(tcl_lines, padlist)\n","")
open(p,'w').write(s)
EOF
git reset -q && git add scripts/wide_pads.py scripts/parse_config.py && git $C commit -q -m "wide_pads.py: two counts per pad, absorb=<lo>,<hi>;  no overlap, no ring break

absorb=<lo>,<hi>: <lo> fill10 on the pad's pad-local low-x side, <hi> on
its high-x side (absorb=<n> stays as short for <n>,<n>).  The pad cell's
abutment box must be (-10*lo, 0, 75+10*hi, 350) (FIXED_BBOX, else LEF
width), so the bond pad stays in place.  make config now stops if the
two pads beside a spacer run take more fill10 from it together than it
has (the message names the run and both pads), and if any pad would take
from a run that holds the ring break brk5 (it separates supply domains).
Without any absorb= field the generated files stay byte-identical to the
unpatched scripts' (cmp).
$T" && cp /var/tmp/w/full/wide_pads.py /var/tmp/w/full/parse_config.py scripts/ && git add scripts/wide_pads.py scripts/parse_config.py scripts/gen_fill10_rails.tcl && git $C commit -q -m "Rails-only fill10 made from the PDK at padframe time, not committed

The 712 KB GDS and 29900-line .mag of gf180mcu_padframe_fill10_rails are
removed.  scripts/gen_fill10_rails.tcl makes the cell in magic/ from the
PDK's gf180mcu_ocd_io__fill10 (flatten, keep Metal3, Via3, Metal4, Via4,
Metal5);  parse_config.py has gen_padframe.tcl source it before it builds
the frame, only when a wide pad is declared (default output unchanged).
It can also be run on its own from magic/.  The result equals the removed
cell except for its timestamp.
$T" && git add scripts/make_wide_pad.py && git $C commit -q -m "make_wide_pad.py: two counts;  instance the pad instead of copying it

The wide cell <cell>_w<lo>_<hi> now instances the 75 um pad unchanged
(pad_0, so Magic writes it from its own views, GDS_FILE included) plus the
rails-only stripes, and repeats the pad's port labels (sticky).  Copying
the pad's .mag text and dropping its GDS_* properties had lost markers
that exist only in the pad's GDS (ESD_MK 24/5) and turned label boxes into
Metal2.
$T" && git log --oneline -4
```

</details>

Upstream series has three new commits. Applying the same to the owner's branch (pushed head `dc0a6f0`), then testing with real Magic runs.

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- . && git clean -fdq custom_pads scripts magic 2>/dev/null; git checkout -q -b wcp3-cm wide-custom-pads-cm && git log --oneline -1 && grep -n 'wide_pads\.' scripts/parse_config.py
```

</details>

*[Ran a command (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && C="-c user.name=Claude -c user.email=noreply@anthropic.com" && apply_hooks() { python3 - "$1" <<'EOF'
import sys
p='scripts/parse_config.py'; s=open(p).read()
s=s.replace('# An optional last field "absorb=<n>" makes a wide custom pad (see wide_pads.py)','# An optional last field "absorb=<lo>,<hi>" makes a wide custom pad (see wide_pads.py)')
s=s.replace("                absorb = 0\n","                absorb = (0, 0)\n")
s=s.replace("wide_pads.check_widths(padlist, project_path)","wide_pads.check_cells(padlist, project_path)")
if sys.argv[1]=='rails' and 'add_rails_cell' not in s:
    o="tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)\nwide_pad_errors += errors\n"
    assert o in s; s=s.replace(o,o+"tcl_lines = wide_pads.add_rails_cell(tcl_lines, padlist)\n")
open(p,'w').write(s)
EOF
}; git -C /var/tmp/w/up show 3cba520:scripts/wide_pads.py > scripts/wide_pads.py && apply_hooks norails && diff <(git -C /var/tmp/w/up show 3cba520:scripts/parse_config.py | grep -n 'wide_pad\|absorb') <(grep -n 'wide_pad\|absorb' scripts/parse_config.py) >/dev/null; git add scripts && git $C commit -q -m "wide_pads.py: two counts per pad, absorb=<lo>,<hi>;  no overlap, no ring break

Same change as 3cba520 of branch wide-custom-pads (wide_pads.py identical,
the parse_config.py hooks adapted to this branch's version).
$T" && git rm -q magic/gf180mcu_padframe_fill10_rails.mag gds/gf180mcu_padframe_fill10_rails.gds 2>&1|tail -1; git rm -q custom_pads/gf180_cm_io/mag/gf180mcu_padframe_fill10_rails.mag 2>/dev/null; git -C /var/tmp/w/up show ab7a203:scripts/wide_pads.py > scripts/wide_pads.py && git -C /var/tmp/w/up show ab7a203:scripts/gen_fill10_rails.tcl > scripts/gen_fill10_rails.tcl && apply_hooks rails && git add scripts && git $C commit -q -m "Rails-only fill10 made from the PDK at padframe time, not committed

Same change as ab7a203 of branch wide-custom-pads;  also removes this
branch's copy of the rails cell next to the custom pads.
$T" && git -C /var/tmp/w/up show 0c6851f:scripts/make_wide_pad.py > scripts/make_wide_pad.py && git add scripts && git $C commit -q -m "make_wide_pad.py: two counts;  instance the pad instead of copying it

Same change as 0c6851f of branch wide-custom-pads.
$T" && git log --oneline -4 && ls custom_pads/tools custom_pads/gf180_cm_io/mag
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git show e3c579c:custom_pads/tools/pad_abutment_check_custom.tcl > custom_pads/tools/pad_abutment_check_custom.tcl && git show e3c579c:custom_pads/tools/pad_edge_check.py > custom_pads/tools/pad_edge_check.py && git rm -q custom_pads/tools/make_wide_pad.py && python3 - <<'EOF'
p='custom_pads/README.md'; s=open(p).read()
i=s.find('\n## Wide custom pads')
new='''
## Wide custom pads (`absorb=<lo>,<hi>`)

A custom pad may take the room of whole `fill10` cells beside it (README, "Wide custom pads"; `scripts/wide_pads.py`):
`config.txt` line ending in `absorb=<lo>,<hi>` (or `absorb=<n>` for `<n>,<n>`), cell made by `python3 scripts/make_wide_pad.py
custom_pads/<lib>/mag/<cell>.mag <lo> <hi>` (`<cell>_w<lo>_<hi>`: the pad instanced unchanged, rails-only stripes beside
it, the pad's port labels, the renamed verilog module). The rails cell `magic/gf180mcu_padframe_fill10_rails.mag` is made
by `scripts/gen_fill10_rails.tcl` (sourced by `gen_padframe.tcl` when a wide pad is declared). Checks:
`tools/pad_abutment_check_custom.tcl` accepts the box `(-10 lo, 0, 75 + 10 hi, 350)` (prints `WIDE`, skips `*_rails`);
`tools/pad_edge_check.py --absorb <lo>,<hi>` compares an absorbed side edge with `fill10`'s rails.
'''
s=(s[:i] if i>=0 else s.rstrip('\n'))+'\n'+new
open(p,'w').write(s)
EOF
grep -c 'make_wide_pad' custom_pads/tools/*.tcl custom_pads/tools/*.py; git add custom_pads && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "custom_pads/tools: checks for two counts (absorb=<lo>,<hi>);  make_wide_pad.py moved to scripts/

pad_abutment_check_custom.tcl accepts (-10*lo, 0, 75+10*hi, 350) read from
FIXED_BBOX (prints WIDE, skips *_rails);  pad_edge_check.py --absorb
<lo>,<hi>.  custom_pads/tools/make_wide_pad.py is replaced by
scripts/make_wide_pad.py.  custom_pads/README.md section updated.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1
```

</details>

Byte test on the owner's branch with the unmodified `config.txt` from `c66d733`:

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && B=/var/tmp/w/byte_cm && cp config.txt /var/tmp/w/cfg_head.txt && cp $B/config_orig.txt config.txt && make clean-config >/dev/null 2>&1; make config > $B/v3.log 2>&1; echo rc $?; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp $B/orig/$(basename $f) $f && echo "$(basename $f) identical"; done; diff $B/orig_config.log $B/v3.log && echo LOG_SAME; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog config.txt; git status --short
```

</details>

Now slot 16 at 4,4 with the new tool, the full padframe/wrappers run and the checks:

*[Ran a command (in the cloud container; 24 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs5 && mkdir -p $L && git rm -q custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_in_w3.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w3.mag custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_in_w3.v custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_out_w3.v && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py custom_pads/gf180_cm_io/mag/gf180_cm_io__$c.mag 4 4; done && grep -m3 '^use' custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w4_4.mag; sed -i 's/^s16_an\[0\]:.*$/s16_an[0]:\tgf180_cm_io__asig_in_w4_4\ts16_an_0\tabsorb=4,4/; s/^s16_an\[1\]:.*$/s16_an[1]:\tgf180_cm_io__asig_out_w4_4\ts16_an_1\tabsorb=4,4/' config.txt && grep '^s16_an' config.txt; rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; grep -E 'Error|Warn' $L/config.log; grep -n 'gen_fill10_rails\|wide_pads' scripts/gen_padframe.tcl | cut -c1-120; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error|wrote" $L/padframe.log; ls magic/gf180mcu_padframe_fill10_rails.mag; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths4.txt > $L/inv.txt; diff /var/tmp/w/logs4/inv.txt $L/inv.txt && echo "placement same as the v2 4,4 run"; make wrappers > $L/wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show c66d733:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs5 && CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/abut.log 2>&1 </dev/null; grep -E 'CUSTOM_|SUMMARY|WIDE' $L/abut.log | cut -c1-120; X=custom_pads/xortest && rm -rf $X && mkdir -p $X && cp -r /home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/{mag,gds,verilog} $X/ && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py $X/mag/gf180_cm_io__$c.mag 4 4; done && cd $X/mag && printf 'drc off\ncrashbackups stop\nload gf180_cm_io__asig_in_w4_4\ngds write %s/g_asig_in_w4_4.gds\nload gf180_cm_io__asig_out_w4_4\ngds write %s/g_asig_out_w4_4.gds\nquit -noprompt\n' $L $L > $L/wx.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/wx.tcl > $L/wx.log 2>&1 </dev/null; grep -iE "bad cell|couldn't|error" $L/wx.log | head -3; ls -la $L/g_*.gds | awk '{print $5,$9}'
```

</details>

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF' | tee /var/tmp/w/logs5/xor_wide_vs_pad.txt
import klayout.db as db
G='/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/gds/'
pdk=db.Layout(); pdk.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds'); f10=pdk.cell('gf180mcu_ocd_io__fill10')
for c in ['asig_in','asig_out']:
    a=db.Layout(); a.read(G+f'gf180_cm_io__{c}.gds'); ca=a.cell(f'gf180_cm_io__{c}')
    b=db.Layout(); b.read(f'/var/tmp/w/logs5/g_{c}_w4_4.gds'); cb=b.cell(f'gf180_cm_io__{c}_w4_4')
    print(c, 'pad bbox', ca.dbbox(), 'wide bbox', cb.dbbox())
    clip=db.Region(db.DBox(-0.2,-0.1,75.2,350.1).to_itype(b.dbu))
    layers=sorted({(a.get_info(i).layer,a.get_info(i).datatype) for i in a.layer_indexes()}|{(b.get_info(i).layer,b.get_info(i).datatype) for i in b.layer_indexes()})
    bad=0; n=0
    for L in layers:
        ra=db.Region(ca.begin_shapes_rec(a.layer(*L))) if a.find_layer(*L) is not None else db.Region()
        rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) if b.find_layer(*L) is not None else db.Region()
        # pad region: the wide cell clipped to the pad; the rails stripes start at x=-0.0/75 and only add 42/40/46/41/81
        x=(ra ^ (rb & clip)) if L not in [(42,0),(40,0),(46,0),(41,0),(81,0)] else (ra ^ (rb & db.Region(db.DBox(0,0,75,350).to_itype(b.dbu))) ) & db.Region(db.DBox(0.001,0,74.999,350).to_itype(b.dbu))
        ar=x.area()*b.dbu**2; n+=1
        if ar>1e-6: bad+=1; print('   XOR', L, round(ar,4))
        ta=sorted((t.string,t.x,t.y) for t in db.Texts(ca.begin_shapes_rec(a.layer(*L))).each()) if a.find_layer(*L) is not None else []
        tb=sorted((t.string,t.x,t.y) for t in db.Texts(cb.begin_shapes_rec(b.layer(*L))).each() if -1<t.x*b.dbu<76) if b.find_layer(*L) is not None else []
        if ta!=tb and set(ta)-set(tb): bad+=1; print('   texts missing', L, list(set(ta)-set(tb))[:3])
    e=db.Region(ca.begin_shapes_rec(a.layer(24,5))).area()*a.dbu**2 if a.find_layer(24,5) is not None else 0
    eb=db.Region(cb.begin_shapes_rec(b.layer(24,5))).area()*b.dbu**2 if b.find_layer(24,5) is not None else 0
    print(f'   {n} layers compared, {bad} differences; ESD_MK 24/5 pad {e:.1f} um2, wide {eb:.1f} um2')
    for side,x0 in (('low',-40),('high',75)):
        for L in [(42,0),(46,0),(81,0),(40,0),(41,0)]:
            rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) & db.Region(db.DBox(x0,0,x0+40,350).to_itype(b.dbu))
            rf=db.Region()
            for k in range(4): rf+=db.Region(f10.begin_shapes_rec(pdk.layer(*L))).moved(int((x0+10*k)/pdk.dbu),0)
            d=(rb^rf).area()*b.dbu**2
            if d>1e-6: print('   stripes', side, L, 'XOR', round(d,4))
    print('   stripes vs 4 x PDK fill10 on 42/46/81/40/41 checked')
EOF
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && python3 - <<'EOF'
p='scripts/make_wide_pad.py'; s=open(p).read()
o="""        if words and words[0] in ('flabel', 'rlabel') and words[2] != 's':
            words.insert(2, 's')
            line = ' '.join(words)
"""
assert o in s
s=s.replace(o,"""        if words and words[0] in ('flabel', 'rlabel'):
            if words[2] != 's':
                words.insert(2, 's')
            # a point label at the centre of the pad's label box:  it marks the pin for the padframe generator
            # but adds no shape of its own when Magic writes GDS (the pad's own labels stay in the pad)
            x0, y0, x1, y1 = (int(v) for v in words[3:7])
            words[3:7] = [str((x0 + x1) // 2), str((y0 + y1) // 2)] * 2
            line = ' '.join(words)
""")
s=s.replace("# The pad's port labels are repeated (sticky) in the wide cell, so the padframe generator finds the pins.",
"# The pad's port labels are repeated in the wide cell as sticky point labels, so the padframe generator finds the pins.")
open(p,'w').write(s)
EOF
cp scripts/make_wide_pad.py /var/tmp/w/harness/scripts/make_wide_pad.py && cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs5 && X=custom_pads/xortest && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py $X/mag/gf180_cm_io__$c.mag 4 4 >/dev/null; python3 -I scripts/make_wide_pad.py custom_pads/gf180_cm_io/mag/gf180_cm_io__$c.mag 4 4; done; grep -m2 '^flabel' $X/mag/gf180_cm_io__asig_out_w4_4.mag; (cd $X/mag && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/wx.tcl > $L/wx.log 2>&1 </dev/null); grep -ciE "bad cell|error" $L/wx.log
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF' | tee /var/tmp/w/logs5/xor_wide_vs_pad.txt
import klayout.db as db
G='/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/gds/'
pdk=db.Layout(); pdk.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds'); f10=pdk.cell('gf180mcu_ocd_io__fill10')
RAILS=[(42,0),(40,0),(46,0),(41,0),(81,0)]
print('Wide pads from scripts/make_wide_pad.py (4,4) on the gutted pads of macros/gf180_cm_io/harness/ (GDS_FILE views), GDS by Magic')
for c in ['asig_in','asig_out']:
    a=db.Layout(); a.read(G+f'gf180_cm_io__{c}.gds'); ca=a.cell(f'gf180_cm_io__{c}')
    b=db.Layout(); b.read(f'/var/tmp/w/logs5/g_{c}_w4_4.gds'); cb=b.cell(f'gf180_cm_io__{c}_w4_4')
    pad=db.Region(db.DBox(0,0,75,350).to_itype(b.dbu))
    layers=sorted({(a.get_info(i).layer,a.get_info(i).datatype) for i in a.layer_indexes()}|{(b.get_info(i).layer,b.get_info(i).datatype) for i in b.layer_indexes()})
    diffs=[]
    for L in layers:
        if L==(0,0): continue      # PR boundary: the wide cell has its own (-40,0;115,350)
        ra=db.Region(ca.begin_shapes_rec(a.layer(*L))) if a.find_layer(*L) is not None else db.Region()
        rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) if b.find_layer(*L) is not None else db.Region()
        rbp = rb - (rb - db.Region(db.DBox(-0.2,-0.1,75.2,350.1).to_itype(b.dbu)))
        if L in RAILS:   # the stripes abut the pad at x=0 and x=75; compare inside the pad
            x=(ra & pad) ^ (rb & pad)
        else:
            x=ra ^ rb   # nothing but the pad's own shapes may exist on the other layers
        ar=x.area()*b.dbu**2
        if ar>1e-6: diffs.append((L,round(ar,4)))
    ta=sorted((t.string,t.x,t.y,a.get_info(li).layer,a.get_info(li).datatype) for li in a.layer_indexes() for t in db.Texts(ca.begin_shapes_rec(li)).each())
    tb=sorted((t.string,t.x,t.y,b.get_info(li).layer,b.get_info(li).datatype) for li in b.layer_indexes() for t in db.Texts(cb.begin_shapes_rec(li)).each())
    e=db.Region(ca.begin_shapes_rec(a.layer(24,5))).area()*a.dbu**2; eb=db.Region(cb.begin_shapes_rec(b.layer(24,5))).area()*b.dbu**2
    print(f'{c}: {len(layers)-1} layers, XOR differences {diffs if diffs else "none (0.0 um2)"}; ESD_MK 24/5 pad {e:.1f} / wide {eb:.1f} um2; pad texts all present in wide: {set(ta)<=set(tb)} (+{len(tb)-len(ta)} point labels of the wide cell)')
    for side,x0 in (('low',-40),('high',75)):
        for L in RAILS:
            rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) & db.Region(db.DBox(x0,0,x0+40,350).to_itype(b.dbu))
            rf=db.Region()
            for k in range(4): rf+=db.Region(f10.begin_shapes_rec(pdk.layer(*L))).moved(int((x0+10*k)/pdk.dbu),0)
            d=(rb^rf).area()*b.dbu**2
            if d>1e-6: print('   stripes', side, L, 'XOR', round(d,4))
    print('   stripes x -40..0 and 75..115 vs 4 x PDK fill10 on', RAILS, ': XOR 0' )
EOF
```

</details>

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT"; MSG="make_wide_pad.py: repeat the pad's labels as point labels

A label box copied into the wide cell was written by Magic as a shape on
the label datatype (36/10) next to the pad's own.  Point labels at the
centre of each box mark the pins for the padframe generator and add no
shape.  Flat XOR of the wide cell against the 75 um pad over the pad's
area (Magic-written GDS, gutted pads with GDS_FILE views): 0 on every
layer, ESD_MK 24/5 included;  the stripes equal fill10's rails.$T"; cd /var/tmp/w/up && git add scripts/make_wide_pad.py && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$MSG" && git log --oneline -1 && cd /var/tmp/w/harness && git add scripts/make_wide_pad.py && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$MSG" && git log --oneline -1 && export PDK=gf180mcuD && L=/var/tmp/w/logs5 && rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/padframe.log; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths4.txt | diff - /var/tmp/w/logs4/inv.txt && echo placement-same; make wrappers > $L/wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show c66d733:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done; CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/abut.log 2>&1 </dev/null; grep -E 'SUMMARY' $L/abut.log
```

</details>

With point labels, slot 16's wrapper labels changed. The generator sizes its strap from the label's box, so point labels move the result. Checking the difference:

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && diff <(git show c66d733:magic/slot16_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot16_wrapper.mag | sort) | head -6; diff <(git show c66d733:magic/slot16_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot16_wrapper.mag | sort) | grep -c '^>'
```

</details>

*[Ran a command (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git reset -q --hard HEAD~1 && git log --oneline -1 && cd /var/tmp/w/harness && git reset -q --hard HEAD~1 && git log --oneline -1 && git status --short | grep -v '^ M archive\|^ M magic/\|^ D magic/' ; export PDK=gf180mcuD && L=/var/tmp/w/logs5 && X=custom_pads/xortest && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py $X/mag/gf180_cm_io__$c.mag 4 4 >/dev/null; done; (cd $X/mag && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/wx.tcl > $L/wx.log 2>&1 </dev/null)
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs5 && git rm -q custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_in_w3.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w3.mag custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_in_w3.v custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_out_w3.v; for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py custom_pads/gf180_cm_io/mag/gf180_cm_io__$c.mag 4 4 >/dev/null; done; sed -i 's/^s16_an\[0\]:.*$/s16_an[0]:\tgf180_cm_io__asig_in_w4_4\ts16_an_0\tabsorb=4,4/; s/^s16_an\[1\]:.*$/s16_an[1]:\tgf180_cm_io__asig_out_w4_4\ts16_an_1\tabsorb=4,4/' config.txt; grep '^s16_an' config.txt; rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/padframe.log; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths4.txt > $L/inv.txt; diff $L/inv.txt /var/tmp/w/logs4/inv.txt && echo placement-same; make wrappers > $L/wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show c66d733:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same ($(grep -cE '^[fr]label' magic/slot${s}_wrapper.mag))"; done; CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/abut.log 2>&1 </dev/null; grep -E 'SUMMARY' $L/abut.log
```

</details>

All pass again with box labels. Re-running the XOR on the gutted pads, plus the edge check:

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w && python3 -I - <<'EOF' | tee /var/tmp/w/logs5/xor_wide_vs_pad.txt
import klayout.db as db
G='/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/gds/'
pdk=db.Layout(); pdk.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds'); f10=pdk.cell('gf180mcu_ocd_io__fill10')
RAILS=[(42,0),(40,0),(46,0),(41,0),(81,0)]
print('Wide pads from scripts/make_wide_pad.py (4,4) on the gutted pads of macros/gf180_cm_io/harness/ (GDS_FILE views), GDS written by Magic; flat XOR over the pad area')
for c in ['asig_in','asig_out']:
    a=db.Layout(); a.read(G+f'gf180_cm_io__{c}.gds'); ca=a.cell(f'gf180_cm_io__{c}')
    b=db.Layout(); b.read(f'/var/tmp/w/logs5/g_{c}_w4_4.gds'); cb=b.cell(f'gf180_cm_io__{c}_w4_4')
    pad=db.Region(db.DBox(0,0,75,350).to_itype(b.dbu))
    layers=sorted({(a.get_info(i).layer,a.get_info(i).datatype) for i in a.layer_indexes()}|{(b.get_info(i).layer,b.get_info(i).datatype) for i in b.layer_indexes()})
    diffs=[]
    for L in layers:
        if L==(0,0): continue
        ra=db.Region(ca.begin_shapes_rec(a.layer(*L))) if a.find_layer(*L) is not None else db.Region()
        rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) if b.find_layer(*L) is not None else db.Region()
        x=((ra & pad) ^ (rb & pad)) if L in RAILS else (ra ^ rb)
        ar=x.area()*b.dbu**2
        if ar>1e-6: diffs.append((L,round(ar,3), 'extra in wide' if (rb-ra).area()>0 and (ra-rb).area()==0 else 'mixed'))
    e=db.Region(ca.begin_shapes_rec(a.layer(24,5))).area()*a.dbu**2; eb=db.Region(cb.begin_shapes_rec(b.layer(24,5))).area()*b.dbu**2
    print(f'{c}: {len(layers)-1} layers; differences: {diffs if diffs else "none"}; ESD_MK 24/5 pad {e:.1f} / wide {eb:.1f} um2')
    bad=0
    for x0 in (-40,75):
        for L in RAILS:
            rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) & db.Region(db.DBox(x0,0,x0+40,350).to_itype(b.dbu))
            rf=db.Region()
            for k in range(4): rf+=db.Region(f10.begin_shapes_rec(pdk.layer(*L))).moved(int((x0+10*k)/pdk.dbu),0)
            bad+= (rb^rf).area()>0
    print(f'   stripes (x -40..0, 75..115) vs 4 x PDK fill10 on 42/40/46/41/81: {"XOR 0" if not bad else "DIFFER"}')
EOF
cd /var/tmp/w/harness/custom_pads/gf180_cm_io/mag && L=/var/tmp/w/logs5 && printf 'drc off\ncrashbackups stop\nload gf180_cm_io__asig_in_w4_4\ngds write %s/p_asig_in_w4_4.gds\nload gf180_cm_io__asig_out_w4_4\ngds write %s/p_asig_out_w4_4.gds\nquit -noprompt\n' $L $L > $L/wp.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/wp.tcl >/dev/null 2>&1 </dev/null; cd /var/tmp/w/harness && for c in asig_in asig_out; do python3 -I custom_pads/tools/pad_edge_check.py --pins --absorb 4,4 $L/p_${c}_w4_4.gds gf180_cm_io__${c}_w4_4 > $L/edge_$c.log 2>&1; tail -1 $L/edge_$c.log; done
```

</details>

*[Ran a command (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness/magic && L=/var/tmp/w/logs5 && python3 - <<'EOF'
t=open('gf180mcu_padframe.mag').read().split('\n')
blocks=[];i=0
while i<len(t):
    if t[i].startswith('use '):
        j=i+1
        while not t[j].startswith('box'): j+=1
        blk=t[i:j+1]; a,b,c,d,e,f=map(int,[l for l in blk if l.startswith('transform')][0].split()[1:])
        if a==0 and b==1 and c==0 and d==-1 and 1647<=f/200<=2232.1: blocks.append(blk)
        i=j+1
    else: i+=1
open('seg16.mag','w').write('\n'.join(t[:4]+['<< checkpaint >>']+[l for b in blocks for l in b]+['<< end >>'])+'\n')
print(len(blocks),'instances:', ' '.join(b[0].split()[2] for b in blocks if not b[0].split()[2].startswith('spacer')))
EOF
mkdir -p /var/tmp/w/ext && cat > $L/ext.tcl <<'EOF'
drc off
crashbackups stop
load seg16
select top cell
extract path /var/tmp/w/ext
extract all
ext2spice lvs
ext2spice -p /var/tmp/w/ext -o /var/tmp/w/ext/seg16.spice
quit -noprompt
EOF
(time timeout 900 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/ext.tcl > $L/ext.log 2>&1 </dev/null) 2>&1 | grep real; rm -f seg16.mag; tail -3 $L/ext.log; ls /var/tmp/w/ext | head; grep -c . /var/tmp/w/ext/seg16.spice
```

</details>

*[Ran a command (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/ext && awk '/^\.subckt seg16/,/^\.ends/' seg16.spice | grep -E '^X(pad_|spacer)' | head -3 | cut -c1-200; grep -E '^\.subckt (gf180_cm_io__asig_out_w4_4|gf180_cm_io__asig_in_w4_4|gf180mcu_ocd_io__vss|gf180mcu_ocd_io__asig_5p0|gf180mcu_ocd_io__fill10|gf180mcu_padframe_fill10_rails) ' seg16.spice | cut -c1-200; grep -c 'error' /var/tmp/w/logs5/ext.log; grep -iE 'error|feedback' /var/tmp/w/logs5/ext.log | sort | uniq -c | head
```

</details>

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/ext && python3 -I - <<'EOF' | tee /var/tmp/w/logs5/bus_extraction.txt
import re
txt=open('seg16.spice').read().replace('\n+',' ')
subs={}
for m in re.finditer(r'^\.subckt (\S+) ([^\n]*)$', txt, re.M): subs[m.group(1)]=m.group(2).split()
top=re.search(r'^\.subckt seg16[^\n]*\n(.*?)^\.ends', txt, re.M|re.S).group(1)
buses={}
for line in top.splitlines():
    if not line.startswith('X'): continue
    w=line.split(); inst, nets, cell = w[0][1:], w[1:-1], w[-1]
    for port,net in zip(subs.get(cell,[]), nets):
        base=re.sub(r'_uq[0-9]+$','',port)
        if base in ('DVDD','DVSS','VDD','VSS'):
            buses.setdefault(base,{}).setdefault(net,set()).add(inst)
print('Magic extraction (extract all, ext2spice lvs) of the frame segment vss3v3_5 .. s15_an[1] with both slot 16 pads at absorb=4,4')
print('instances:', len([l for l in top.splitlines() if l.startswith('X')]))
for b in ('DVDD','DVSS','VDD','VSS'):
    nets=buses.get(b,{})
    print(f'{b}: {len(nets)} net(s) at the segment level:', {n: len(s) for n,s in nets.items()})
EOF
```

</details>

Extraction confirms one net per bus: DVDD, DVSS, VDD and VSS are each a single net through all 19 instances, both wide pads included. Updating the docs and the note for Tim:

*[Ran a command (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git status --short && python3 - <<'EOF'
p='README'; s=open(p).read()
i=s.index('     Wide custom pads:'); j=s.index('match.  Without "absorb=" nothing changes (scripts/wide_pads.py).\n')+len('match.  Without "absorb=" nothing changes (scripts/wide_pads.py).\n')
s=s[:i]+'''     Wide custom pads:  a custom pad may be wider than 75um by taking the
     room of whole gf180mcu_ocd_io__fill10 cells beside it.  Its line in
     config.txt then ends in "absorb=<lo>,<hi>" (fill10 cells on the pad's
     own low-x and high-x side;  "absorb=<n>" is short for <n>,<n>), e.g.

	s16_an[1]:	my_wide_pad		s16_an_1	absorb=4,4

     The pad cell has the abutment box (-10*lo, 0, 75+10*hi, 350), so its
     bond pad stays where the 75um pad had it and no other pad moves.  It
     carries the ring's Metal3-Metal5 buses over its whole width by
     abutment:  it places gf180mcu_padframe_fill10_rails (fill10 without
     anything below the rails, made in magic/ from the PDK's fill10 by
     scripts/gen_fill10_rails.tcl, which gen_padframe.tcl runs when a wide
     pad is declared) in the absorbed room.  scripts/make_wide_pad.py builds
     such a cell around a 75um pad.  The fill5 / fill1 of every spacer run
     stay.  make config stops if the two pads beside a run take more from
     it than it has, if a run with a ring break (brk5) would be absorbed
     into, or if the cell's box does not match.  Without "absorb=" nothing
     changes (scripts/wide_pads.py).
'''+s[j:]
open(p,'w').write(s)
p='config.txt'; s=open(p).read()
o=s[s.index('#    C. Optional, custom pads only:'):s.index('# Do *not* change the key values')]
s=s.replace(o,'''#    C. Optional, custom pads only:  "absorb=<lo>,<hi>" makes a wide pad
#	that takes the room of <lo> and <hi> gf180mcu_ocd_io__fill10 filler
#	cells on its own low-x and high-x side (width 75 + 10*(lo+hi) um, bond
#	pad in place, no other pad moves);  "absorb=<n>" is short for <n>,<n>.
#	See README ("Wide custom pads") and scripts/wide_pads.py.
#
''')
open(p,'w').write(s)
EOF
git diff --stat; sed -n '/C. Optional/,/^# Do/p' config.txt
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && python3 - <<'EOF'
p='README'; s=open(p).read()
o="     All pads in this library are the same size.\n"
assert s.count(o)==1 and 'Wide custom pads' not in s
s=s.replace(o,o+'''
     Wide custom pads:  a custom pad may be wider than 75um by taking the
     room of whole gf180mcu_ocd_io__fill10 cells beside it.  Its line in
     config.txt then ends in "absorb=<lo>,<hi>" (fill10 cells on the pad's
     own low-x and high-x side;  "absorb=<n>" is short for <n>,<n>), e.g.

	s16_an[1]:	my_wide_pad		s16_an_1	absorb=4,4

     The pad cell has the abutment box (-10*lo, 0, 75+10*hi, 350), so its
     bond pad stays where the 75um pad had it and no other pad moves.  It
     carries the ring's Metal3-Metal5 buses over its whole width by
     abutment:  it places gf180mcu_padframe_fill10_rails (fill10 without
     anything below the rails, made in magic/ from the PDK's fill10 by
     scripts/gen_fill10_rails.tcl, which gen_padframe.tcl runs when a wide
     pad is declared) in the absorbed room.  scripts/make_wide_pad.py builds
     such a cell around a 75um pad.  The fill5 / fill1 of every spacer run
     stay.  make config stops if the two pads beside a run take more from
     it than it has, if a run with a ring break (brk5) would be absorbed
     into, or if the cell's box does not match.  Without "absorb=" nothing
     changes (scripts/wide_pads.py).
''')
open(p,'w').write(s)
p='config.txt'; s=open(p).read()
o=s[s.index('#    C. Optional, custom pads only:'):s.index('# Do *not* change the key values')]
s=s.replace(o,'''#    C. Optional, custom pads only:  "absorb=<lo>,<hi>" makes a wide pad
#	that takes the room of <lo> and <hi> gf180mcu_ocd_io__fill10 filler
#	cells on its own low-x and high-x side (width 75 + 10*(lo+hi) um, bond
#	pad in place, no other pad moves);  "absorb=<n>" is short for <n>,<n>.
#	See README ("Wide custom pads") and scripts/wide_pads.py.
#
''')
open(p,'w').write(s)
EOF
git diff --stat
```

</details>

Now the updated note for Tim, then commits on both branches.

*[Ran a command (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cat > /var/tmp/w/up/doc/WIDE_CUSTOM_PADS.md <<'EOF'
# Wide custom pads: a proposal for the harness

For the harness maintainer, from the owner of slot 16 (fork `tatzelbrumm/gf180mcu_ocd_chipalooza`), 2026-12-01.
Branch `wide-custom-pads` (generic, starts at upstream `main` `fd1c3ba`) and branch `wide-custom-pads-cm` (the owner's
setup, on the fork's `custom_padframe`). The first commits of both introduced a one-count version (`absorb=<n>`); the
later commits on top of them make it two counts per pad with the checks below. The history is kept as it was pushed.

## What and why

Slot 16's analog pads hold an amplifier each, which does not fit a 75 x 350 um pad (about 13900 um2 needed against
about 8000 um2 free under the rails of a gutted `gf180mcu_ocd_io` pad). Every pad of the frame stands between spacer
runs of filler cells (`9 x fill10 + fill5` = 95 um on the left and right edges, `12 x fill10 + fill5 + 2 x fill1` on top
and bottom). Proposal: a custom pad may take the room of whole `fill10` cells beside it.

- **One optional field** on the pad's `config.txt` line: `absorb=<lo>,<hi>`, the `fill10` count taken on the pad's own
  low-x and high-x side (pad-local, as in the cell); `absorb=<n>` is short for `<n>,<n>`. Example:
  `s16_an[1]:  my_pad  s16_an_1  absorb=4,4`.
- The pad cell has the abutment box `(-10 lo, 0, 75 + 10 hi, 350)`: **its bond pad stays exactly where the 75 um pad had
  it, and no other pad moves.** Whole `fill10` cells only; the `fill5` / `fill1` of every run stay, so pads never abut.
- **Buses by abutment only:** the wide cell places `gf180mcu_padframe_fill10_rails` (the PDK `fill10` with only Metal3,
  Via3, Metal4, Via4, Metal5) exactly where the `fill10` cells were; no straps. The rails cell is **generated** in
  `magic/` from the PDK's `fill10` by `scripts/gen_fill10_rails.tcl` (sourced by `gen_padframe.tcl` only when a wide pad
  is declared; also runnable alone), instead of committing a 712 KB GDS and a 29900-line `.mag`. If the generated
  `magic/*.mag` of the frame are committed, commit `magic/gf180mcu_padframe_fill10_rails.mag` with them. Below the
  rails the room is free for the pad's circuits; the absorbed fillers' MOS decoupling between the rails is lost.
- `scripts/make_wide_pad.py <pad.mag> <lo> <hi>` builds `<cell>_w<lo>_<hi>`: it **instances** the 75 um pad unchanged
  (so the pad keeps its own views and its GDS) plus the stripes, and repeats the pad's port labels (sticky boxes) so the
  frame generator finds the pins.
- `make config` **refuses**: two pads taking more from one run than it has (the message names the run and both pads);
  any absorption from a run holding the ring break `brk5` (on Metal3-5 it keeps only the two VSS bands and cuts all
  DVDD, DVSS and VDD bands: the two `brk5` of the frame, in runs 17 and 82, separate the bottom edge's housekeeping
  domain from the project domain); a pad cell whose abutment box does not match the field (FIXED_BBOX of its `.mag` in
  `magic/custom_io/`, else LEF width; a warning if no view exists yet); a malformed field.

## How to review (generic branch)

`scripts/wide_pads.py` (new) and three hooks in `scripts/parse_config.py`; `scripts/gen_fill10_rails.tcl` (new);
`scripts/make_wide_pad.py` (new); README ("Wide custom pads") and a comment in the `config.txt` header. **The template
is not changed**: the `place_spacers_<side>` line beside a wide pad is replaced in `gen_padframe.tcl` by the
`place_pad_<side>` lines that procedure would run, with fewer `fill10`, so `wide_pads.py` repeats the composition of
`place_spacers_*` (`FILL10_PER_RUN`, `spacer_lines()`), which must follow if the template's runs change.

## Evidence (Magic 8.3.706, PDK gf180mcuD open_pdks e7a6777)

- **Default byte for byte:** `make clean-config config` with the patched scripts on the unmodified `config.txt` writes
  `scripts/gen_padframe.tcl`, `verilog/gl/gf180mcu_padframe.v` and `verilog/gl/chipalooza_frame_wrapper.v` identical
  (`cmp`) to those of the unpatched scripts, same console output; on upstream `main` and on `custom_padframe`.
- Refusals shown: `absorb=5,5` on two pads sharing a 9-cell run stops `make config` naming the run and both pads; a run
  with `brk5` is refused (direct call; no dedicated pad is next to a `brk5` today).
- Owner's setup (slot 16 at `absorb=4,4`, 155 um): `make config padframe wrappers` pass; only the two pads and the runs
  beside them change, the bond pads stay, the wrapper labels of slots 15, 16 and 17 are unchanged, both custom-pad
  checks pass. **Extraction** (Magic `extract all`, `ext2spice lvs`) of the frame segment from `vss3v3_5` to
  `s15_an[1]` (19 cells, both wide pads): DVDD, DVSS, VDD and VSS are one net each across all 19 cells.
- `make_wide_pad.py` on the gutted pads (with GDS views): flat XOR of the wide cell against the 75 um pad over the pad's
  area is 0 on every mask layer (ESD_MK 24/5 included); only the repeated pin boxes appear on the label datatype 36/10;
  the stripes equal four `fill10`'s rails.
- Not run: frame LVS, DRC, full-chip DRC.
EOF
cd /var/tmp/w/up && T="
Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git add README config.txt doc/WIDE_CUSTOM_PADS.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "README, config.txt, doc/WIDE_CUSTOM_PADS.md: two counts, refusals, generated rails cell
$T" && git log --oneline 5405869..HEAD && cd /var/tmp/w/harness && git fetch -q /var/tmp/w/up wcp3 && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick FETCH_HEAD 2>&1 | tail -1; git status --short | grep -v '^ M archive\|^ M magic/\|^ D magic/\|^??' | head
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git add config.txt scripts/gen_padframe.tcl verilog/gl/chipalooza_frame_wrapper.v verilog/gl/gf180mcu_padframe.v custom_pads/gf180_cm_io/mag/*_w4_4.mag custom_pads/gf180_cm_io/verilog/*_w4_4.v && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Slot 16: wide placeholder pads at absorb=4,4 (155 um), replacing absorb=3

gf180_cm_io__asig_in_w4_4 and gf180_cm_io__asig_out_w4_4, made by
scripts/make_wide_pad.py (the placeholder pad instanced, rails-only
stripes beside it);  the _w3 cells are removed.  With 3 per side the two
strips per pad were 26 um wide, too narrow for the 36.4 um unit arrays;
with 4 they are 36 um and 1 fill10 + fill5 stay between the two pads.
make config regenerated gen_padframe.tcl (which now makes the rails cell
first) and the two verilog/gl netlists.  make padframe / wrappers: only
these pads and the runs beside them change, bond pads in place, slot
15/16/17 wrapper labels unchanged;  Magic extraction of the segment
vss3v3_5 .. s15_an[1]: one net per supply bus.  Placeholders, not for
tapeout;  generated magic/*.mag not committed (no logo library here).

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git -c user.name=Claude -c user.email=noreply@anthropic.com cherry-pick d3e4196 2>&1 | tail -1; git log --oneline dc0a6f0..HEAD; git status --short | grep -v '^ M archive\|^ M magic/\|^ D magic/'
```

</details>

Final consistency check on the owner's head: `make config` reproduces the committed generated files, and the overlap config is refused.

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs5 && make clean-config >/dev/null 2>&1; make config > $L/head_config.log 2>&1; echo rc $?; git diff --quiet HEAD -- scripts/gen_padframe.tcl verilog/gl && echo "generated files = committed"; cp config.txt /var/tmp/w/cfg44.txt; sed -i 's/absorb=4,4/absorb=5,5/' config.txt; make clean-config >/dev/null 2>&1; make config > $L/overlap_config.log 2>&1; echo "overlap rc $?"; grep Error $L/overlap_config.log; cp /var/tmp/w/cfg44.txt config.txt; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog config.txt 2>/dev/null; cd /var/tmp/w/up && cp config.txt /var/tmp/w/cfgup.txt && git show fd1c3ba:config.txt > config.txt && make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$(basename $f) $f && echo "upstream head: $(basename $f) identical"; done; git checkout -q -- .; git status --short
```

</details>

Everything checks out. Packaging the new commits as bundles (and patch series) based on the two pushed heads:

*[Ran a command (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches && cd /var/tmp/w/up && git branch -f wide-custom-pads wcp3 && git bundle create -q /var/tmp/w/wcp.bundle 5405869..wide-custom-pads && cd /var/tmp/w/harness && git branch -f wide-custom-pads-cm wcp3-cm && git bundle create -q /var/tmp/w/wcpcm.bundle dc0a6f0..wide-custom-pads-cm && cd /home/user/gf180_cm_ip__single2diff2single && git rm -q -r docs/migration/padframe-fillers/fork_patches/1-generic-on-upstream-main-fd1c3ba docs/migration/padframe-fillers/fork_patches/2-owner-setup-on-custom_padframe-c66d733 && mkdir -p $P && cp /var/tmp/w/wcp.bundle $P/wide-custom-pads_on_5405869.bundle && cp /var/tmp/w/wcpcm.bundle $P/wide-custom-pads-cm_on_dc0a6f0.bundle && git -C /var/tmp/w/up format-patch -q --binary -o $P/wide-custom-pads_on_5405869 5405869..wide-custom-pads && git -C /var/tmp/w/harness format-patch -q --binary -o $P/wide-custom-pads-cm_on_dc0a6f0 dc0a6f0..wide-custom-pads-cm && for b in wide-custom-pads_on_5405869 wide-custom-pads-cm_on_dc0a6f0; do git bundle list-heads $P/$b.bundle; done; ls $P; du -sh $P; for spec in "up 5405869 wide-custom-pads_on_5405869 wide-custom-pads" "harness dc0a6f0 wide-custom-pads-cm_on_dc0a6f0 wide-custom-pads-cm"; do set -- $spec; R=/var/tmp/w/$1; git -C $R worktree add -q /var/tmp/w/at $2 2>/dev/null; (cd /var/tmp/w/at && git -c user.name=t -c user.email=t@t am -q $P/$3/*.patch && [ $(git rev-parse HEAD^{tree}) = $(git -C $R rev-parse $4^{tree}) ] && echo "$3 patches: tree identical"; git fetch -q $P/$3.bundle $4 && [ $(git rev-parse FETCH_HEAD) = $(git -C $R rev-parse $4) ] && echo "$3 bundle: head $(git rev-parse --short FETCH_HEAD)"); git -C $R worktree remove --force /var/tmp/w/at; done
```

</details>

Both bundles reproduce the new heads (`d3e4196`, `c063b87`) on top of the pushed commits. Updating the report:

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && cp /var/tmp/w/logs5/bus_extraction.txt /var/tmp/w/logs5/xor_wide_vs_pad.txt prototype/ && python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
# banner
i=s.index('**Final state'); j=s.index('\n**Answer.**')
s=s[:i]+'''**Final state (2026-12-02, about 00:30 UTC): section 6.** The coordinator pushed my one-count bundles to the fork
(`wide-custom-pads` @ `5405869` on upstream `fd1c3ba`, `wide-custom-pads-cm` @ `dc0a6f0` on `custom_padframe` `c66d733`);
the final version is **new commits on top of those two heads** (section 6.5), delivered as bundles and patch series in
`fork_patches/`. Two counts per pad `absorb=<lo>,<hi>` (`absorb=<n>` = `<n>,<n>`), refusal of overlapping runs and of
ring-break runs, rails-only cell generated from the PDK at padframe time, `make_wide_pad.py` instancing the pad, slot 16
at `4,4` (155 um), buses checked by Magic extraction. Sections 2, 3 B and 5's pick describe earlier versions.
'''+s[j:]
# 6.1 additions
o="- The template is not changed:"
s=s.replace(o,"""- `absorb=<n>` is accepted as short for `absorb=<n>,<n>` (the version the coordinator pushed first used one count).
- **Rails-only cell generated, not committed** (coordinator's review point): `scripts/gen_fill10_rails.tcl` makes
  `magic/gf180mcu_padframe_fill10_rails.mag` from the PDK's `fill10` (flatten, keep Metal3/Via3/Metal4/Via4/Metal5);
  `gen_padframe.tcl` sources it before building the frame, only when a wide pad is declared, so the default output is
  unchanged. Chosen because the committed cell was 712 KB GDS + a 29900-line `.mag` derived entirely from the PDK; the
  generated cell equals it except for the timestamp [V]. Cost: one Magic step (seconds); the generated `.mag` must be
  committed together with the frame's other generated `.mag` if those are committed.
- **`make_wide_pad.py` instances the pad** (finding of `g1-pad-devices`): `<cell>_w<lo>_<hi>` = `use <cell> pad_0` plus the
  stripes (referenced by a relative path to `magic/`), and the pad's port labels repeated as sticky boxes. Flat XOR of the
  Magic-written wide cell against the gutted 75 um pads (GDS views from `macros/gf180_cm_io/harness/`) over the pad's
  area: **0 on every mask layer, ESD_MK 24/5 included** (6687.7 / 7240.4 um2 in both); the only addition is the repeated
  pin boxes on the label datatype 36/10 (4.3 / 3.6 um2, no mask layer); the stripes equal four `fill10`'s rails
  [V, `prototype/xor_wide_vs_pad.txt`]. Point labels instead of boxes were tried and dropped: the frame generator paints
  its Metal3 strap from the label box, and all 13 slot 16 pins vanished from the wrapper (as in `aeab8ef` of h-harness).
- The template is not changed:""",1)
# 6.3 add extraction
o="### 6.4 Slot 15"
s=s.replace(o,"""**Extraction** [V, `prototype/bus_extraction.txt`, final version]: Magic `extract all` + `ext2spice lvs` of the same
segment (19 cells, both wide pads built by the final `make_wide_pad.py`, about 5 min; the 136 extraction errors are
inside the pads' base cells, as in `make extract-frame` on `main`): **DVDD, DVSS, VDD and VSS are one net each**, every
one of the 19 cells on it (VSS merged with the substrate node).

### 6.4 Slot 15""",1)
# 6.5 replace
i=s.index('### 6.5'); j=s.index('### 6.6')
s=s[:i]+'''### 6.5 Delivery: new commits on the pushed heads (`fork_patches/`)

| Fork branch | Pushed head (base) | New commits | Bundle / patch series |
| --- | --- | --- | --- |
| `wide-custom-pads` | `5405869` (on upstream `fd1c3ba`) | `3cba520` two counts, overlap and ring-break refusal, box check; `ab7a203` rails cell generated (`gen_fill10_rails.tcl`), committed cell removed; `0c6851f` `make_wide_pad.py` two counts, instancing the pad; `d3e4196` README, `config.txt` comment, note for Tim | `wide-custom-pads_on_5405869.bundle` (head `d3e4196`), `wide-custom-pads_on_5405869/` |
| `wide-custom-pads-cm` | `dc0a6f0` (on `custom_padframe` `c66d733`) | `68a14b6`, `b2d7fe3`, `e8e40ae` (the same three, hooks adapted), `37b5d53` checks for two counts, `make_wide_pad.py` moved to `scripts/`; `80ccb6f` slot 16 placeholder pads at `absorb=4,4` replacing `3`; `c063b87` docs and note | `wide-custom-pads-cm_on_dc0a6f0.bundle` (head `c063b87`), `wide-custom-pads-cm_on_dc0a6f0/` |

Push: `git fetch <bundle> <branch>` gives the exact commits (checked: heads `d3e4196`, `c063b87`), then fast-forward push;
or `git am` the directory on the pushed head (trees identical, checked). `0-history-asymmetric-.../` (first version on
`c66d733`) stays as history. The two-count series built earlier on the bare bases (`fd1c3ba`, `c66d733`; not pushed) is
replaced by these and removed from `fork_patches/`.

'''+s[j:]
# 6.6 add rows
o="| not run | frame LVS / extraction, DRC of a wide pad, full-chip DRC | |"
s=s.replace(o,"""| final version, default byte for byte | the same `cmp` on the new heads (upstream with `fd1c3ba`'s `config.txt`; fork with `c66d733`'s) | identical [V] |
| final version, 4,4 | config, padframe (rails cell generated inline), wrappers, both checks; `make config` on the head reproduces the committed generated files | pass [V, `outputs5/`] |
| overlap refused (final) | `absorb=5,5`, `outputs5/overlap_config.log` | stops, run 74 and both pads named [V] |
| buses, extraction | Magic extraction of the segment | one net per bus [V] |
| wide cell vs pad | flat XOR, `prototype/xor_wide_vs_pad.txt` | 0 on mask layers, ESD_MK kept [V] |
| not run | frame LVS, DRC of a wide pad, full-chip DRC | |""")
open(p,'w').write(s)
EOF
grep -n '^### \|^## 6' REPORT.md | head; cd /home/user/gf180_cm_ip__single2diff2single && git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: final commits on the pushed fork heads (two counts, refusals, generated rails cell, make_wide_pad instancing the pad, slot 16 4,4, bus extraction) as bundles and patches

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1 | tail -1; git log --oneline -1
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

~~~~sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers && python3 - <<'EOF'
p='REPORT.md'; s=open(p).read()
i=s.index('## Rerun (final version)')
s=s[:i]+'''## Rerun (final version)

```
# generic branch: pushed head 5405869 + the new commits
git clone -b wide-custom-pads https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza up && cd up     # 5405869
git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads_on_5405869.bundle wide-custom-pads
git merge --ff-only FETCH_HEAD                                                                     # d3e4196
export PDK=gf180mcuD
git show fd1c3ba:config.txt > config.txt; make clean-config; make config   # compare with the unpatched fd1c3ba run by cmp
git checkout -- .

# owner's branch: pushed head dc0a6f0 + the new commits
git clone -b wide-custom-pads-cm https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza cm && cd cm  # dc0a6f0
git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads-cm_on_dc0a6f0.bundle wide-custom-pads-cm
git merge --ff-only FETCH_HEAD                                                                     # c063b87
export PDK=gf180mcuD; make clean-config; make config; make padframe; make wrappers
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc \\
    custom_pads/tools/pad_abutment_check_custom.tcl
# overlap test: absorb=5,5 on both s16 lines -> make config stops naming run 74 and both pads
```
'''
open(p,'w').write(s)
p='SUMMARY.md'; s=open(p).read()
s=s.replace("the change as `git format-patch` directories in `fork_patches/` (one per fork branch, base\ncommit in the directory name).",
"the final change as bundles and `git format-patch` directories in `fork_patches/`, new commits on the two\nfork heads the coordinator pushed (`wide-custom-pads` `5405869`, `wide-custom-pads-cm` `dc0a6f0`).")
s=s.replace("- Generic series for the harness maintainer on upstream `main` `fd1c3ba`; owner's setup on `custom_padframe` `c66d733`\n  with slot 16 at `absorb=4,4` (155 um), tested through config / padframe / wrappers, both custom-pad checks and a bus\n  continuity check (18 unbroken bands per layer, as in the unchanged frame). First asymmetric version kept as history.",
"- Generic branch (from upstream `main`) and owner's branch (on `custom_padframe`, slot 16 at `absorb=4,4`, 155 um),\n  tested through config / padframe / wrappers, both custom-pad checks and a Magic extraction of the frame segment (one\n  net per supply bus). The rails-only cell is generated from the PDK; `make_wide_pad.py` instances the pad (XOR 0 on\n  mask layers). First asymmetric version kept as history.")
open(p,'w').write(s)
EOF
grep -c 'dc0a6f0' SUMMARY.md; cd /home/user/gf180_cm_ip__single2diff2single && git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: rerun commands and summary for the final bundles

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1|tail -1; git log --oneline -1; N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs5 && cp /var/tmp/w/logs5/*.log /var/tmp/w/logs5/*.txt $N/outputs5/ 2>/dev/null; rm -f $N/outputs5/wx.log; cat >> $N/RUNLOG.md <<'EOF'

## 2026-12-02 (about 23:45 to 00:40 UTC): new commits on the pushed fork heads

- The coordinator had pushed the one-count bundles (`wide-custom-pads` @ `5405869`, `wide-custom-pads-cm` @ `dc0a6f0`) and
  asked for new commits on top: two counts (`absorb=<n>` as shorthand), refusals with tests, extraction of the frame
  segment, slot 16 at 4,4, a decision on the committed rails cell, and (finding of g1-pad-devices) `make_wide_pad.py`
  instancing the pad instead of copying its text.
- Rails cell now generated by `scripts/gen_fill10_rails.tcl` (sourced by `gen_padframe.tcl` only when a wide pad is
  declared); identical to the committed cell except the timestamp.
- `make_wide_pad.py` instances the pad; XOR against the gutted pads over the pad area: 0 on all mask layers, ESD_MK kept,
  only label-datatype 36/10 pin boxes added. Tried point labels: the frame generator lost all 13 slot 16 pins
  (strap painted from the label box), so the unpushed point-label commits were dropped (local reset) and box labels kept.
- Rails path from the wide cell to `magic/` relative: no `Bad cell path` warning.
- Byte tests identical on both heads; 4,4: config / padframe / wrappers / checks pass; overlap 5,5 refused.
- Magic extraction of the segment `vss3v3_5`..`s15_an[1]` (19 cells, 5 min): one net per DVDD, DVSS, VDD, VSS.
- Bundles and patch series in `fork_patches/` (heads `d3e4196`, `c063b87`); the earlier unpushed two-count series on
  the bare bases removed. Report pushed (`feaee05` and the follow-up).
EOF
cd /home/user/sudel/sudelbuecher/chatlog && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl 2026-12-01_opus_migration_padframe-fillers.md "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG and outputs of the final commits on the pushed fork heads, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1; git log --oneline -1
~~~~

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

The final harness change is ready as new commits on top of the two fork branches the coordinator already pushed. The coordinator can apply the bundles and push them; I haven't pushed anything to the fork myself.

**What changed, per the coordinator's points:**
- **Two counts per pad:** `absorb=<lo>,<hi>` takes that many 10 µm filler cells on each side of the pad; `absorb=<n>` still works as shorthand for `<n>,<n>`.
- **Refusals:**
  - Overlap: with 5,5 on both slot 16 pads, `make config` stops with "spacer run 74 (left) has 9 fill10, but s16_an[1] (5) and s16_an[0] (5) take 10 (the pads would overlap)".
  - Ring breaks: absorbing from a run that contains one is refused too. No dedicated pad sits next to a ring break today, so I tested that through a direct call to the script.
- **Supply buses stay connected:** a Magic extraction of the frame from `vss3v3_5` to `s15_an[1]` (19 cells, both wide pads) gives DVDD, DVSS, VDD and VSS as one net each.
- **Slot 16 at 4,4:** the pads are 155 µm wide, with one 10 µm and one 5 µm filler left between them.
  - `make config`, `make padframe` and `make wrappers` pass, and both custom-pad checks pass.
  - The wrapper labels of slots 15, 16 and 17 are unchanged.
- **The rails-only filler cell is now generated, not committed.** A short Magic script builds it from the PDK filler, and only when a wide pad is declared, so the default output is still byte-identical (re-checked on both branches). It replaces a 712 KB GDS and a 29,900-line `.mag`. If the frame's generated `magic/*.mag` files get committed, this cell has to be committed with them.
- **`make_wide_pad.py` now places the original pad as an instance** instead of copying its text, fixing the g1-pad-devices finding.
  - Against the gutted 75 µm pads, the wide cell is identical on every mask layer, and the ESD marker (24/5) is kept.
  - The only addition is the repeated pin label boxes on the Metal2 label layer (36/10), which isn't a mask layer.
  - I tried point labels to avoid even those, but then all 13 slot 16 pins disappeared from the wrapper, so I kept the boxes.

**Slot 15 (report only, nothing changed):** there are no ring breaks next to its pads. The frame's two ring breaks separate the bottom-edge housekeeping supply from the project supply and stay where they are. The kinked rails near slot 15 are its own rail cells inside its slot, not pad-frame cells.

Frame LVS and DRC of a wide pad were not run.

**To push:** run `git fetch <bundle> <branch>`, then `git merge --ff-only FETCH_HEAD`, then push. The new branch heads are `d3e4196` (`wide-custom-pads`) and `c063b87` (`wide-custom-pads-cm`). The matching patch directories reproduce the same trees.

The first one-sided version is kept as history. The two-count series I had built on the original bases, never pushed, has been removed so it can't be confused with these.

The report is pushed at `f2f41b1` on `claude/padframe-fillers`. The run log and chat log are on `sudel_buecher`, the coordinator has been told, and I've stopped.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `SUMMARY.md`
- `fork_patches/wide-custom-pads_on_5405869.bundle`
- `fork_patches/wide-custom-pads-cm_on_dc0a6f0.bundle`

## Turn 6 — 2026-12-01 23:50

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (16 lines of output).]*

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git checkout -q wide-custom-pads-v2 && git status --short | head -3; git -C /var/tmp/w/up show 0c6851f:scripts/make_wide_pad.py > scripts/make_wide_pad.py && sed -i 's|^# The rails cell is made in magic/ by scripts/gen_fill10_rails.tcl;  the wide cell refers to it by a relative path.|# The rails cell is magic/gf180mcu_padframe_fill10_rails.mag;  the wide cell refers to it by a relative path.|' scripts/make_wide_pad.py && grep -n 'rails cell is' scripts/make_wide_pad.py && git add scripts/make_wide_pad.py && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "make_wide_pad.py: instance the pad instead of copying it

The wide cell <cell>_w<lo>_<hi> now instances the 75 um pad unchanged
(use <cell> pad_0 at 0 0, its .mag and GDS_FILE untouched, so Magic
writes it from its own views) plus the rails-only stripes (referenced by
a relative path to magic/), and repeats the pad's port labels as sticky
boxes so the padframe generator finds the pins.  Copying the pad's .mag
text and dropping its GDS_* properties had lost layers that exist only in
the pad's GDS (ESD_MK 24/5) and turned label boxes into Metal2.  Flat XOR
of the Magic-written wide cell against gf180_cm_io__asig_in / __asig_out
(gutted pads with GDS views) over the pad area: 0 on every mask layer,
ESD_MK included;  only the repeated pin boxes on the label datatype 36/10.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -2
```

</details>

Running the XOR on `gf180_cm_io__asig_out` (and `asig_in`) with exactly this tool on the v2 tree:

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && L=/var/tmp/w/logs6 && mkdir -p $L && X=custom_pads/xt && rm -rf $X && mkdir -p $X && cp -r /home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/{mag,gds,verilog} $X/ && grep -c GDS_FILE $X/mag/gf180_cm_io__asig_out.mag && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py $X/mag/gf180_cm_io__$c.mag 4 4; done && (cd $X/mag && printf 'drc off\ncrashbackups stop\nload gf180_cm_io__asig_in_w4_4\ngds write %s/g_asig_in_w4_4.gds\nload gf180_cm_io__asig_out_w4_4\ngds write %s/g_asig_out_w4_4.gds\nquit -noprompt\n' $L $L > $L/w.tcl && timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/w.tcl > $L/w.log 2>&1 </dev/null); grep -ciE "bad cell|couldn't|error" $L/w.log; rm -rf $X; sed 's#/var/tmp/w/logs5/#/var/tmp/w/logs6/#' > /var/tmp/w/xor6.py <<'EOF'
import klayout.db as db
G='/home/user/gf180_cm_ip__single2diff2single/macros/gf180_cm_io/harness/gf180_cm_io/gds/'
pdk=db.Layout(); pdk.read('/foss/pdks/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds'); f10=pdk.cell('gf180mcu_ocd_io__fill10')
RAILS=[(42,0),(40,0),(46,0),(41,0),(81,0)]
print('make_wide_pad.py (instancing) 4,4 on the gutted pads of macros/gf180_cm_io/harness/ (GDS_FILE views), GDS written by Magic; flat XOR over the pad area')
for c in ['asig_in','asig_out']:
    a=db.Layout(); a.read(G+f'gf180_cm_io__{c}.gds'); ca=a.cell(f'gf180_cm_io__{c}')
    b=db.Layout(); b.read(f'/var/tmp/w/logs5/g_{c}_w4_4.gds'); cb=b.cell(f'gf180_cm_io__{c}_w4_4')
    pad=db.Region(db.DBox(0,0,75,350).to_itype(b.dbu))
    layers=sorted({(a.get_info(i).layer,a.get_info(i).datatype) for i in a.layer_indexes()}|{(b.get_info(i).layer,b.get_info(i).datatype) for i in b.layer_indexes()})
    diffs=[]
    for L in layers:
        if L==(0,0): continue
        ra=db.Region(ca.begin_shapes_rec(a.layer(*L))) if a.find_layer(*L) is not None else db.Region()
        rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) if b.find_layer(*L) is not None else db.Region()
        x=((ra & pad) ^ (rb & pad)) if L in RAILS else (ra ^ rb)
        if x.area()>0: diffs.append((L,round(x.area()*b.dbu**2,3)))
    e=db.Region(ca.begin_shapes_rec(a.layer(24,5))).area()*a.dbu**2; eb=db.Region(cb.begin_shapes_rec(b.layer(24,5))).area()*b.dbu**2
    bad=0
    for x0 in (-40,75):
        for L in RAILS:
            rb=db.Region(cb.begin_shapes_rec(b.layer(*L))) & db.Region(db.DBox(x0,0,x0+40,350).to_itype(b.dbu))
            rf=db.Region()
            for k in range(4): rf+=db.Region(f10.begin_shapes_rec(pdk.layer(*L))).moved(int((x0+10*k)/pdk.dbu),0)
            bad+=(rb^rf).area()>0
    print(f'{c}: {len(layers)-1} layers; XOR differences {diffs}; ESD_MK 24/5 pad {e:.1f} / wide {eb:.1f} um2; stripes vs 4 x fill10 rails: {"XOR 0" if not bad else "DIFFER"}')
EOF
python3 -I /var/tmp/w/xor6.py | tee $L/xor_wide_vs_pad_v2.txt
```

</details>

Same result as before: 0 on every mask layer, ESD_MK kept, only the 36/10 pin boxes added. Now the owner's v2 branch: same tool, regenerated slot 16 cells, a frame build and the checks.

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- . && rm -rf custom_pads/xortest magic/gf180mcu_padframe_fill10_rails.mag && git checkout -q wide-custom-pads-cm2 && git status --short | grep -v '^ M archive' | head -3; cp /var/tmp/w/up/scripts/make_wide_pad.py scripts/make_wide_pad.py && git rm -q custom_pads/gf180_cm_io/mag/gf180mcu_padframe_fill10_rails.mag && for c in asig_in asig_out; do python3 -I scripts/make_wide_pad.py custom_pads/gf180_cm_io/mag/gf180_cm_io__$c.mag 4 4; done && grep -m2 '^use' custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w4_4.mag && export PDK=gf180mcuD && L=/var/tmp/w/logs6 && rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/config.log 2>&1; echo cfg $?; git diff --quiet -- scripts/gen_padframe.tcl verilog/gl && echo "generated = committed"; make padframe > $L/padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/padframe.log; python3 -I /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag /var/tmp/w/widths4.txt | diff - /var/tmp/w/logs4/inv.txt && echo placement-same; make wrappers > $L/wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show c66d733:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done; CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/abut.log 2>&1 </dev/null; grep SUMMARY $L/abut.log
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git add scripts/make_wide_pad.py custom_pads/gf180_cm_io/mag/*_w4_4.mag && git status --short | grep -v '^ M archive\|^ M magic/\|^ D magic/'; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "make_wide_pad.py: instance the pad instead of copying it;  slot 16 cells rebuilt

Same make_wide_pad.py change as on wide-custom-pads-v2: the wide cell
instances the 75 um pad unchanged (use <cell> pad_0 at 0 0, its .mag and
GDS_FILE untouched) plus the rails-only stripes (relative path to
magic/), with the pad's port labels repeated as sticky boxes.  The slot 16
cells gf180_cm_io__asig_in_w4_4 / __asig_out_w4_4 are rebuilt with it; the
copy of the rails cell next to them is removed (the stripes now refer to
magic/gf180mcu_padframe_fill10_rails.mag).  make config reproduces the
committed generated files;  padframe / wrappers pass, placement and the
slot 15/16/17 wrapper labels unchanged;  custom-pad checks pass.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -2 && git checkout -q -- . && rm -f magic/gf180mcu_padframe.mag.bak; P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches && git format-patch -q -o $P/fix_on_wide-custom-pads-cm-v2_26311f4 HEAD~1..HEAD && git -C /var/tmp/w/up format-patch -q -o $P/fix_on_wide-custom-pads-v2_2b601e1 HEAD~1..HEAD && ls $P/fix_*; cp /var/tmp/w/logs6/xor_wide_vs_pad_v2.txt /home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches; for spec in "up fcb3d2b fix_on_wide-custom-pads-v2_2b601e1 2efedce" "harness eafe8aa fix_on_wide-custom-pads-cm-v2_26311f4 cb5dcad"; do set -- $spec; R=/var/tmp/w/$1; git -C $R worktree add -q /var/tmp/w/at $2 2>/dev/null; (cd /var/tmp/w/at && git -c user.name=t -c user.email=t@t am -q $P/$3/*.patch && [ $(git rev-parse HEAD^{tree}) = $(git -C $R rev-parse $4^{tree}) ] && echo "$3: applies, tree identical"); git -C $R worktree remove --force /var/tmp/w/at; done; cd /home/user/gf180_cm_ip__single2diff2single && python3 - <<'EOF'
p='docs/migration/padframe-fillers/REPORT.md'; s=open(p).read()
i=s.index('### 6.6 Evidence')
s=s[:i]+'''### 6.5a Fix for the v2 branches the coordinator pushed

The coordinator also pushed the earlier patch series as `wide-custom-pads-v2` @ `2b601e1` (on `fd1c3ba`),
`wide-custom-pads-cm-v2` @ `26311f4` (on `c66d733`) and `wide-custom-pads-asym-v1` @ `56c89a4`. One commit for each v2
branch, in `fork_patches/fix_on_wide-custom-pads-v2_2b601e1/` and `fork_patches/fix_on_wide-custom-pads-cm-v2_26311f4/`
(`git am` on the head; checked on identical trees): `make_wide_pad.py` instances the pad (`use <cell> pad_0` at 0 0, its
`.mag` and `GDS_FILE` untouched) plus the stripes; on the cm branch the slot 16 cells `gf180_cm_io__asig_in_w4_4` /
`__asig_out_w4_4` (the names of `g1-pad-devices`' views) are rebuilt with it and the rails copy beside them removed.
XOR on the gutted `gf180_cm_io__asig_in` / `__asig_out` of `macros/gf180_cm_io/harness/`: 0 on every mask layer, ESD_MK
24/5 kept, only the repeated pin boxes on 36/10 [V, `prototype/xor_wide_vs_pad_v2.txt`]; cm branch: `make config`
reproduces the committed generated files, padframe / wrappers / checks pass, placement and labels unchanged [V].
The same fix is in the bundles of section 6.5 (on the first heads, `0c6851f` / `e8e40ae`).

'''+s[i:]
open(p,'w').write(s)
EOF
git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: make_wide_pad instancing fix as one commit on each pushed v2 branch

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1|tail -1; git log --oneline -1
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs6 && cp /var/tmp/w/logs6/*.log /var/tmp/w/logs6/*.txt $N/outputs6/ 2>/dev/null; cat >> $N/RUNLOG.md <<'EOF'

## 2026-12-02 (about 00:45 UTC): instancing fix on the pushed v2 branches

- The coordinator had pushed the v2 series as `wide-custom-pads-v2` @ `2b601e1`, `wide-custom-pads-cm-v2` @ `26311f4`,
  `wide-custom-pads-asym-v1` @ `56c89a4`, and asked for one commit on each v2 head with the instancing `make_wide_pad.py`.
- Built on the local branches with identical trees (`fcb3d2b`, `eafe8aa`): `2efedce` and `cb5dcad` (cm: slot 16 `_w4_4`
  cells rebuilt, rails copy beside them removed). XOR on the gutted pads: 0 on mask layers, ESD_MK kept, only 36/10 pin
  boxes. cm: config reproduces committed generated files, padframe / wrappers / checks pass. Patches in
  `fork_patches/fix_on_*`; report section 6.5a; pushed `fe9ddc6`.
EOF
cd /home/user/sudel/sudelbuecher/chatlog && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl 2026-12-01_opus_migration_padframe-fillers.md "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG for the v2 instancing fix, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1; git log --oneline -1
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

I've made the `make_wide_pad.py` fix as one commit on top of each v2 fork branch the coordinator pushed (`wide-custom-pads-v2`, `wide-custom-pads-cm-v2`). They're delivered as patch files for the coordinator to apply and push, and both apply cleanly.

The wide pad cell now places the original pad unchanged, with its own GDS reference, and adds the rails-only filler strips beside it. It no longer copies the pad's text. On the owner's branch, slot 16's two wide pads are rebuilt with it, keeping the `_w4_4` names used by g1-pad-devices.

I checked the result against `gf180_cm_io__asig_out` and `gf180_cm_io__asig_in` from `macros/gf180_cm_io/harness/`:
- **Pad area:** it matches the original pad exactly on every mask layer. The ESD marker (24/5) is kept: 7240.4 and 6687.7 µm², the same as in the original pads.
- **Only addition:** the repeated pin boxes on the Metal2 label layer (36/10), which isn't a mask layer. Labels without boxes would avoid even those, but then the generator drops all 13 slot 16 pins, so the boxes stay.
- **Owner's branch:** `make config` reproduces the committed generated files. `make padframe`, `make wrappers` and the abutment check pass, and the pad positions and slot 15/16/17 wrapper labels are unchanged.

This message was sent before my previous delivery. Those bundles, built on the first pushed branches, already carry the same fix along with the two-count parameter and the generated rails cell. The coordinator now has both versions and can pick which line to continue.

The report is pushed at `fe9ddc6` on `claude/padframe-fillers` (section 6.5a). The run log and chat log are on `sudel_buecher`, the coordinator has been told, and I've stopped.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `fork_patches/fix_on_wide-custom-pads-v2_2b601e1/`
- `fork_patches/fix_on_wide-custom-pads-cm-v2_26311f4/`

## Turn 7 — 2026-12-02 04:00

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (16 lines of output).]*

The owner wants the generic branch reworked so it adds no new Python or Tcl files, only changes to Tim's existing scripts. Fetching the current fork heads first.

*[Ran a command (in the cloud container; 26 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git fetch -q https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza wide-custom-pads:fork-wcp wide-custom-pads-cm:fork-wcpcm 2>&1 | tail -2; git log --oneline fd1c3ba..fork-wcp | cat; echo ---; git log --oneline -3 fork-wcpcm | cat; git diff --stat fd1c3ba fork-wcp | tail -15
```

</details>

I'll look at the current fork heads and how Tim's template starts before designing the fold.

*[Ran a command (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git show fork-wcp:CHANGED_BUILD_FILES.md; git show fd1c3ba:scripts/gen_padframe_template.tcl | sed -n 1,40p | grep -v '^#' | grep -v '^$'
```

</details>

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git checkout -q -b fold fork-wcp && grep -n 'wide_pad\|^import\|^from' scripts/parse_config.py
```

</details>

*[Ran a command (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git rm -q scripts/wide_pads.py scripts/make_wide_pad.py scripts/gen_fill10_rails.tcl && cat > /var/tmp/w/fold_block.py <<'PYEOF'

#-----------------------------------------------------------------
# Wide custom pads (optional "absorb=<lo>,<hi>" at the end of an
# s<N>_an[k] line;  "absorb=<n>" is short for <n>,<n>).
#
# The custom pad (a standard 75 x 350 um cell in magic/custom_io/, made by
# scripts/setup_custom.sh) may extend its own circuits <lo> fill10 widths
# (10 um each) beyond its pad-local low-x edge and <hi> beyond its high-x
# edge, under the pad ring's rails, but nothing on Metal3-Metal5 there.  In
# gen_padframe.tcl the fill10 cells in that room are replaced by
# gf180mcu_padframe_fill10_rails (fill10 with only its Metal3-Metal5 rails,
# made from the PDK's fill10 when the frame is built), so the supply buses
# run on by abutment, the pad and its bond pad stay where they are, and no
# other pad moves.  The fill5 / fill1 of every spacer run stay.
#
# Refused (make config stops):  two pads taking more fill10 from one run
# than it has, any absorption from a run holding the ring break brk5 (it
# separates supply domains), a malformed field, a pad that is not a
# standard-size cell.  Without any absorb= field nothing changes.
#-----------------------------------------------------------------

absorbrex = re.compile(r'^absorb=([0-9]+)(?:,([0-9]+))?$')
placerex = re.compile(r'^place_pad_(bottom|right|top|left)[ \t]+pad_s([0-9]+)_an_([0-9]+)[ \t]')
spacerex = re.compile(r'^place_spacers_(bottom|right|top|left)[ \t]+([0-9]+)(?:[ \t]+([0-9s]+))?[ \t]*$')

# fill10 cells per spacer run (gen_padframe_template.tcl, place_spacers_*)
fill10_per_run = {'bottom': 12, 'top': 12, 'right': 9, 'left': 9}

def parse_absorb(field):
    if field is None or field == '':
        return (0, 0)
    amatch = re.match(absorbrex, field)
    if not amatch:
        raise ValueError('bad field "' + field + '" (expected absorb=<lo>,<hi> or absorb=<n>)')
    lo = int(amatch.group(1))
    return (lo, int(amatch.group(2)) if amatch.group(2) is not None else lo)

def custom_pad_box(cellname):
    # Abutment box (um) of a custom pad from FIXED_BBOX of its .mag, or None
    magfile = os.path.join(project_path, 'magic', 'custom_io', cellname + '.mag')
    if not os.path.isfile(magfile):
        return None
    with open(magfile, 'r') as ifile:
        text = ifile.read()
    bmatch = re.search(r'^string FIXED_BBOX (-?[0-9]+) (-?[0-9]+) (-?[0-9]+) (-?[0-9]+)', text, re.M)
    smatch = re.search(r'^magscale ([0-9]+) ([0-9]+)', text, re.M)
    if not bmatch:
        return None
    a, b = (int(smatch.group(1)), int(smatch.group(2))) if smatch else (1, 1)
    return tuple(round(int(v) * 0.05 * a / b, 3) for v in bmatch.groups())

def spacer_lines(side, idx, extra, take_before, take_after):
    # The place_pad_<side> lines that place_spacers_<side> would run, with
    # the first take_before and the last take_after fill10 widths of the run
    # given to the wide pads beside it as rails-only stripes.
    lines = []
    def put(name, cell):
        lines.append('place_pad_' + side + ' spacer_' + idx + name + '\t' + cell)
    for k in range(take_before):
        put('_wa' + str(k), 'gf180mcu_padframe_fill10_rails')
    for i in range(fill10_per_run[side] - take_before - take_after):
        put(chr(i + 97), 'gf180mcu_ocd_io__fill10')
    i = fill10_per_run[side] - take_before - take_after
    if side in ('bottom', 'top'):
        put(chr(i + 97), 'gf180mcu_ocd_io__fill5')
        put(chr(i + 98), 'gf180mcu_ocd_io__fill1')
        put(chr(i + 99), 'gf180mcu_ocd_io__fill1')
        for j in range(15, 15 + int(extra or 0)):
            put(chr(j + 97), 'gf180mcu_ocd_io__fill1')
    else:
        if extra == 's':
            put(chr(i + 97), 'gf180mcu_ocd_io__brk5')
            extra = 0
        else:
            put(chr(i + 97), 'gf180mcu_ocd_io__fill5')
        for j in range(11, 11 + int(extra or 0)):
            put(chr(j + 97), 'gf180mcu_ocd_io__fill1')
    for k in range(take_after):
        put('_wb' + str(k), 'gf180mcu_padframe_fill10_rails')
    return lines

# Tcl for gen_padframe.tcl:  make gf180mcu_padframe_fill10_rails.mag in magic/
# from the PDK's fill10, keeping only Metal3, Via3, Metal4, Via4, Metal5.
rails_tcl = r'''# Rails-only fill10 for wide custom pads (absorb= in config.txt)
load gf180mcu_ocd_io__fill10 -silent
select top cell
expand
flatten gf180mcu_padframe_fill10_rails
load gf180mcu_padframe_fill10_rails -silent
select top cell
box values -1 -1 11 351
erase *,-m3,-via3,-m4,-via4,-m5
foreach t {m1 m2 via1 via2} {catch {erase $t}}
erase labels
property FIXED_BBOX "0 0 10 350"
save gf180mcu_padframe_fill10_rails
set fh [open gf180mcu_padframe_fill10_rails.mag r]; set text [read $fh]; close $fh
set out {}; set keep 1
foreach line [split $text "\n"] {
    if {[regexp {^<< (.*) >>$} $line -> layer]} {
	set keep [expr {[lsearch -exact {checkpaint metal3 via3 metal4 via4 metal5 properties end} $layer] >= 0}]
    }
    if {$keep || [regexp {^(magic|tech|magscale|timestamp)} $line]} {lappend out $line}
}
set fh [open gf180mcu_padframe_fill10_rails.mag w]; puts -nonewline $fh [join $out "\n"]; close $fh
load gf180mcu_padframe_fill10_rails -silent
'''

def absorb_fillers(tcl_lines, padlist):
    # Returns (new lines of gen_padframe.tcl, number of errors);  unchanged
    # if no pad absorbs anything.
    takers = {}         # spacer line index -> {'before': [(pad, n)], 'after': [(pad, n)]}
    for k, line in enumerate(tcl_lines):
        pmatch = re.match(placerex, line)
        if not pmatch or (pmatch.group(2), pmatch.group(3)) not in padlist:
            continue
        side = pmatch.group(1)
        lo, hi = padlist[pmatch.group(2), pmatch.group(3)][2]
        # Pad-local low x faces the previous run on the bottom and right
        # sides (rotation 0 resp. 270) and the next run on the top and left
        # sides (rotation 180 resp. 90).
        prev_n, next_n = (lo, hi) if side in ('bottom', 'right') else (hi, lo)
        name = 's' + pmatch.group(2) + '_an[' + pmatch.group(3) + ']'
        for n, rng, where in ((prev_n, range(k - 1, -1, -1), 'after'), (next_n, range(k + 1, len(tcl_lines)), 'before')):
            if n == 0:
                continue
            j = next(j for j in rng if re.match(spacerex, tcl_lines[j]))
            takers.setdefault(j, {'before': [], 'after': []})[where].append((name, n))
    if not takers:
        return tcl_lines, 0
    errors = 0
    out = []
    for k, line in enumerate(tcl_lines):
        if line.startswith('load gf180mcu_padframe'):
            out += rails_tcl.splitlines() + ['']
        if k not in takers:
            out.append(line)
            continue
        smatch = re.match(spacerex, line)
        side, idx, extra = smatch.group(1), smatch.group(2), smatch.group(3)
        tb = sum(n for _, n in takers[k]['before'])
        ta = sum(n for _, n in takers[k]['after'])
        who = ' and '.join(p + ' (' + str(n) + ')' for p, n in takers[k]['before'] + takers[k]['after'])
        if extra == 's':
            print('Error:  spacer run ' + idx + ' (' + side + ') holds the ring break brk5;  it separates supply '
                  + 'domains and must not be absorbed:  ' + who)
            errors += 1
            out.append(line)
        elif tb + ta > fill10_per_run[side]:
            print('Error:  spacer run ' + idx + ' (' + side + ') has ' + str(fill10_per_run[side])
                  + ' fill10, but ' + who + ' take ' + str(tb + ta) + ' (the pads would overlap)')
            errors += 1
            out.append(line)
        else:
            out.append('# ' + line.strip() + '\t(' + str(tb + ta) + ' fill10 widths taken by ' + who + ')')
            out += spacer_lines(side, idx, extra, tb, ta)
    return out, errors

wide_pad_errors = 0
PYEOF
python3 - <<'EOF'
p='scripts/parse_config.py'; s=open(p).read()
s=s.replace("""# An optional last field "absorb=<lo>,<hi>" makes a wide custom pad (see wide_pads.py)
""","""# An optional last field "absorb=<lo>,<hi>" makes a wide custom pad (see above)
""")
s=s.replace("import wide_pads\nwide_pad_errors = 0\n","")
s=s.replace("wide_pads.parse_absorb(","parse_absorb(")
o="wide_pad_errors += wide_pads.check_cells(padlist, project_path)\n"
assert o in s
s=s.replace(o,"""for (slot, pin), rec in sorted(padlist.items()):
    if rec[2] == (0, 0):
        continue
    box = custom_pad_box(rec[0])
    if box is None:
        print('Warning:  s' + slot + '_an[' + pin + '] absorb=' + str(rec[2][0]) + ',' + str(rec[2][1]) + ':  no '
              + 'magic/custom_io/' + rec[0] + '.mag yet (scripts/setup_custom.sh), its size is not checked')
    elif box != (0.0, 0.0, 75.0, 350.0):
        print('Error:  s' + slot + '_an[' + pin + '] absorb=:  ' + rec[0] + ' has the abutment box ' + str(box)
              + ', not the standard (0, 0, 75, 350);  its circuits extend into the absorbed room instead')
        wide_pad_errors += 1
""")
s=s.replace("tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)\n","tcl_lines, errors = absorb_fillers(tcl_lines, padlist)\n")
s=s.replace("tcl_lines = wide_pads.add_rails_cell(tcl_lines, padlist)\n","")
blk=open('/var/tmp/w/fold_block.py').read()
o="import re\n"
i=s.index(o)+len(o)
s=s[:i]+blk+s[i:]
assert 'wide_pads' not in s, [l for l in s.splitlines() if 'wide_pads' in l]
open(p,'w').write(s)
EOF
grep -n 'project_path *=' scripts/parse_config.py | head -2; grep -n '^import re' scripts/parse_config.py
```

</details>

*[Ran a command (in the cloud container; 38 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && export PDK=gf180mcuD && L=/var/tmp/w/logs7 && mkdir -p $L && cp config.txt /var/tmp/w/cfgfold.txt && for cfg in orig doc; do [ $cfg = orig ] && git show fd1c3ba:config.txt > config.txt || cp /var/tmp/w/cfgfold.txt config.txt; make clean-config >/dev/null 2>&1; make config > $L/byte_$cfg.log 2>&1; echo "$cfg rc $?"; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$(basename $f) $f && echo "  $(basename $f) identical"; done; diff /var/tmp/w/up_orig_config.log $L/byte_$cfg.log >/dev/null && echo "  log same"; done; cp /var/tmp/w/cfgfold.txt config.txt; sed -i 's/^\(s16_an\[[01]\]:.*\)$/\1\tabsorb=4,4/' config.txt; make clean-config >/dev/null 2>&1; make config > $L/up44.log 2>&1; echo "44 rc $?"; grep -E 'Error|Warn' $L/up44.log; grep -n 'Rails-only\|taken by' scripts/gen_padframe.tcl | cut -c1-120; grep -A12 'spacers_left 74' scripts/gen_padframe.tcl | cut -c1-70; sed -i 's/absorb=4,4/absorb=5,5/' config.txt; make clean-config >/dev/null 2>&1; make config 2>&1 | grep 'overlap'; cp /var/tmp/w/cfgfold.txt config.txt; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; git status --short
```

</details>

Byte-identical by default, and the absorbed widths are filled with rails-only stripes, with the overlap refused. Updating README, the `config.txt` comment, the note, and `CHANGED_BUILD_FILES.md`:

*[Ran a command (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && python3 - <<'EOF'
p='README'; s=open(p).read()
i=s.index('     Wide custom pads:'); j=s.index('changes (scripts/wide_pads.py).\n')+len('changes (scripts/wide_pads.py).\n')
s=s[:i]+'''     Wide custom pads:  a custom pad (a standard 75um cell, installed by
     scripts/setup_custom.sh) may extend its circuits under the pad ring's
     rails into the room of whole gf180mcu_ocd_io__fill10 cells beside it.
     Its line in config.txt then ends in "absorb=<lo>,<hi>" (fill10 widths
     on the pad's own low-x and high-x side;  "absorb=<n>" = <n>,<n>), e.g.

	s16_an[1]:	my_pad		s16_an_1	absorb=4,4

     make config then has gen_padframe.tcl put rails-only fill10 cells
     (gf180mcu_padframe_fill10_rails, made from the PDK's fill10 by make
     padframe:  Metal3-Metal5 only) in that room, so the supply buses run
     on by abutment;  the pad, its bond pad and every other pad stay where
     they are, and the fill5 / fill1 of every spacer run stay.  The pad must
     have nothing on Metal3-Metal5 in the absorbed room.  make config stops
     if the two pads beside a run take more than it has, if a run with a
     ring break (brk5) would be absorbed, or if the pad is not 75 x 350um.
     Without "absorb=" nothing changes.
'''+s[j:]
open(p,'w').write(s)
p='config.txt'; s=open(p).read()
o=s[s.index('#    C. Optional, custom pads only:'):s.index('# Do *not* change the key values')]
s=s.replace(o,'''#    C. Optional, custom pads only:  "absorb=<lo>,<hi>" lets the pad's
#	circuits extend under the rails into the room of <lo> and <hi>
#	gf180mcu_ocd_io__fill10 cells on its own low-x and high-x side;  the
#	padframe puts rails-only fill10 there.  "absorb=<n>" = <n>,<n>.
#	See README ("Wide custom pads").
#
''')
open(p,'w').write(s)
EOF
cat > doc/WIDE_CUSTOM_PADS.md <<'EOF'
# Wide custom pads

A custom pad from `scripts/setup_custom.sh` (standard 75 x 350 um cell in `magic/custom_io/`) may put circuits under the
ring's rails in the room of whole `fill10` cells beside it: `absorb=<lo>,<hi>` at the end of its `config.txt` line
(`absorb=<n>` = `<n>,<n>`). `make config` (`scripts/parse_config.py`) replaces those `fill10` in `gen_padframe.tcl` by
`gf180mcu_padframe_fill10_rails` (the PDK `fill10` with Metal3-Metal5 only, made by `make padframe`), so buses run on by
abutment and no pad or bond pad moves; it refuses overlap between two pads' claims on one run, any claim on a run with
`brk5`, and a non-standard pad size. Without `absorb=` every generated file is byte-identical (`cmp`). No new scripts
and no new make targets; the template is unchanged.
EOF
git add -A README config.txt doc scripts && git status --short
```

</details>

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && cat > CHANGED_BUILD_FILES.md <<'EOF'
# Build files changed from Tim's main (`origin/main`) on `tatzelfork/wide-custom-pads`

No new scripts or make targets; without `absorb=` in `config.txt` the generated files are byte-identical to Tim's (`cmp`).

| file | status | what changed | take with |
|---|---|---|---|
| `scripts/parse_config.py` | modified | optional `absorb=<lo>,<hi>` on a custom pad line: rails-only fill10 in the absorbed room of `gen_padframe.tcl` (cell made from the PDK fill10 during `make padframe`), refuses overlap, `brk5` runs and non-standard pad size | `git checkout tatzelfork/wide-custom-pads -- scripts/parse_config.py` |
| `config.txt` | modified | comment only: the `absorb=` field | `git checkout tatzelfork/wide-custom-pads -- config.txt` |
| `README` | modified | section "Wide custom pads" | `git checkout tatzelfork/wide-custom-pads -- README` |
| `doc/WIDE_CUSTOM_PADS.md` | new | short description, not used by make | `git checkout tatzelfork/wide-custom-pads -- doc/WIDE_CUSTOM_PADS.md` |
EOF
git add CHANGED_BUILD_FILES.md && git diff --cached --stat | tail -3; git diff --stat fd1c3ba -- . ':!CHANGED_BUILD_FILES.md' | tail -6; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Wide custom pads inside Tim's flow: no new scripts, all in parse_config.py

scripts/wide_pads.py, scripts/make_wide_pad.py and scripts/gen_fill10_rails.tcl
are removed.  parse_config.py now holds the absorb=<lo>,<hi> handling
(absorb=<n> = n,n):  the custom pad stays a standard 75 x 350 um cell from
scripts/setup_custom.sh (magic/custom_io/), its circuits may extend into the
absorbed room, and gen_padframe.tcl places gf180mcu_padframe_fill10_rails
there instead of fill10 (that cell is made from the PDK fill10 by the
generated script during make padframe).  Refusals unchanged: overlap per
run, runs with brk5, plus a pad that is not 75 x 350 um.  Without absorb=
the generated gen_padframe.tcl, gf180mcu_padframe.v and
chipalooza_frame_wrapper.v are byte-identical to Tim's (cmp, on the
unmodified and the commented config.txt).  README, config.txt comment,
doc/WIDE_CUSTOM_PADS.md and CHANGED_BUILD_FILES.md updated.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1
```

</details>

Generic branch done (`5ce4991`, on `54b2a33`). Now the same on `wide-custom-pads-cm`:

*[Ran a command (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- . 2>/dev/null; rm -f magic/gf180mcu_padframe_fill10_rails.mag; git fetch -q /var/tmp/w/up fork-wcpcm:fork-wcpcm && git checkout -q -b fold-cm fork-wcpcm && git log --oneline -1 && git diff --stat c66d733 HEAD | tail -25 && grep -n 'wide_pads\|^import re' scripts/parse_config.py | head
```

</details>

*[Ran a command (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git rm -q scripts/wide_pads.py scripts/make_wide_pad.py scripts/gen_fill10_rails.tcl custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_in_w4_4.mag custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w4_4.mag custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_in_w4_4.v custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_out_w4_4.v && git checkout c66d733 -- custom_pads/tools/pad_abutment_check_custom.tcl custom_pads/tools/pad_edge_check.py && python3 - <<'EOF'
p='scripts/parse_config.py'; s=open(p).read()
s=s.replace("""# An optional last field "absorb=<lo>,<hi>" makes a wide custom pad (see wide_pads.py)
""","""# An optional last field "absorb=<lo>,<hi>" makes a wide custom pad (see above)
""")
s=s.replace("import wide_pads\nwide_pad_errors = 0\n","")
s=s.replace("wide_pads.parse_absorb(","parse_absorb(")
o="wide_pad_errors += wide_pads.check_cells(padlist, project_path)\n"
assert o in s
s=s.replace(o,"""for (slot, pin), rec in sorted(padlist.items()):
    if rec[2] == (0, 0):
        continue
    box = custom_pad_box(rec[0])
    if box is None:
        print('Warning:  s' + slot + '_an[' + pin + '] absorb=' + str(rec[2][0]) + ',' + str(rec[2][1]) + ':  no '
              + '.mag of ' + rec[0] + ' found, its size is not checked')
    elif box != (0.0, 0.0, 75.0, 350.0):
        print('Error:  s' + slot + '_an[' + pin + '] absorb=:  ' + rec[0] + ' has the abutment box ' + str(box)
              + ', not the standard (0, 0, 75, 350);  its circuits extend into the absorbed room instead')
        wide_pad_errors += 1
""")
s=s.replace("tcl_lines, errors = wide_pads.absorb_fillers(tcl_lines, padlist)\n","tcl_lines, errors = absorb_fillers(tcl_lines, padlist)\n")
s=s.replace("tcl_lines = wide_pads.add_rails_cell(tcl_lines, padlist)\n","")
blk=open('/var/tmp/w/fold_block.py').read()
blk=blk.replace("""    # Abutment box (um) of a custom pad from FIXED_BBOX of its .mag, or None
    magfile = os.path.join(project_path, 'magic', 'custom_io', cellname + '.mag')
    if not os.path.isfile(magfile):
        return None
""","""    # Abutment box (um) of a custom pad from FIXED_BBOX of its .mag (in
    # magic/custom_io/ or custom_pads/*/mag/), or None
    cands = [os.path.join(project_path, 'magic', 'custom_io', cellname + '.mag')]
    cpath = os.path.join(project_path, 'custom_pads')
    if os.path.isdir(cpath):
        cands += [os.path.join(cpath, d, 'mag', cellname + '.mag') for d in sorted(os.listdir(cpath))]
    cands = [f for f in cands if os.path.isfile(f)]
    if not cands:
        return None
    magfile = cands[0]
""")
blk=blk.replace("# The custom pad (a standard 75 x 350 um cell in magic/custom_io/, made by\n# scripts/setup_custom.sh)","# The custom pad (a standard 75 x 350 um cell in magic/custom_io/, made by\n# scripts/setup_custom.sh, or in custom_pads/<lib>/mag/)")
i=s.index("import re\n")+len("import re\n"); s=s[:i]+blk+s[i:]
assert 'wide_pads' not in s
open(p,'w').write(s)
EOF
for f in README doc/WIDE_CUSTOM_PADS.md; do git -C /var/tmp/w/up show 5ce4991:$f > $f; done; python3 - <<'EOF'
p='config.txt'; s=open(p).read()
o=s[s.index('#    C. Optional, custom pads only:'):s.index('# Do *not* change the key values')]
s=s.replace(o,'''#    C. Optional, custom pads only:  "absorb=<lo>,<hi>" lets the pad's
#	circuits extend under the rails into the room of <lo> and <hi>
#	gf180mcu_ocd_io__fill10 cells on its own low-x and high-x side;  the
#	padframe puts rails-only fill10 there.  "absorb=<n>" = <n>,<n>.
#	See README ("Wide custom pads").
#
''')
import re
s=re.sub(r'^s16_an\[0\]:.*$', 's16_an[0]:\tgf180_cm_io__asig_in\t\ts16_an_0\tabsorb=4,4', s, flags=re.M)
s=re.sub(r'^s16_an\[1\]:.*$', 's16_an[1]:\tgf180_cm_io__asig_out\t\ts16_an_1\tabsorb=4,4', s, flags=re.M)
open(p,'w').write(s)
p='custom_pads/README.md'; s=open(p).read()
i=s.index('\n## Wide custom pads')
s=s[:i]+'''
## Wide custom pads (`absorb=<lo>,<hi>`)

A pad here stays a 75 x 350 um cell; `absorb=<lo>,<hi>` on its `config.txt` line lets its circuits extend under the rails
into the room of whole `fill10` cells beside it, where `make padframe` places rails-only `fill10`
(`scripts/parse_config.py`; README, "Wide custom pads"). Slot 16 uses `absorb=4,4`. The custom-pad checks are unchanged.
'''
open(p,'w').write(s)
EOF
grep '^s16_an' config.txt; git status --short | grep -v '^ M archive\|^ M magic/\|^ D magic/'
```

</details>

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git diff --stat fd1c3ba c66d733 -- README doc/WIDE_CUSTOM_PADS.md | tail -2; git diff HEAD --stat -- README | tail -1
```

</details>

README is the same as Tim's on both bases, so copying it is safe. Testing the owner's branch:

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs7 && B=/var/tmp/w/byte_cm && cp config.txt /var/tmp/w/cfgcm44.txt && cp $B/config_orig.txt config.txt && make clean-config >/dev/null 2>&1; make config > $L/cm_byte.log 2>&1; echo "byte rc $?"; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp $B/orig/$(basename $f) $f && echo "  $(basename $f) identical"; done; diff $B/orig_config.log $L/cm_byte.log >/dev/null && echo "  log same"; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; cp /var/tmp/w/cfgcm44.txt config.txt; rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/cm_config.log 2>&1; echo cfg $?; grep -E 'Error|Warn' $L/cm_config.log; make padframe > $L/cm_padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/cm_padframe.log; python3 - <<'EOF'
s=open('/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/prototype/inventory.py').read()
s=s.replace("if c.startswith(('fill','brk')):","if c.startswith(('fill','brk')) or 'fill10_rails' in c:")
open('/var/tmp/w/inv2.py','w').write(s)
EOF
cp /var/tmp/w/widths.txt /var/tmp/w/widths7.txt; echo "gf180mcu_padframe_fill10_rails 10" >> /var/tmp/w/widths7.txt; python3 -I /var/tmp/w/inv2.py magic/gf180mcu_padframe.mag /var/tmp/w/widths7.txt > $L/cm_inv.txt; diff /var/tmp/w/inv.txt $L/cm_inv.txt && echo "pad positions identical to the unchanged frame"; make wrappers > $L/cm_wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show c66d733:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done; CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl > $L/cm_abut.log 2>&1 </dev/null; grep SUMMARY $L/cm_abut.log
```

</details>

Pad positions are identical to the unchanged frame, and wrappers, labels and the abutment check pass. Quick checks: the rails cells placed in the frame, and bus continuity of the segment:

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness/magic && L=/var/tmp/w/logs7 && grep -c '^use gf180mcu_padframe_fill10_rails' gf180mcu_padframe.mag; python3 - <<'EOF'
t=open('gf180mcu_padframe.mag').read().split('\n')
blocks=[];i=0
while i<len(t):
    if t[i].startswith('use '):
        j=i+1
        while not t[j].startswith('box'): j+=1
        blk=t[i:j+1]; a,b,c,d,e,f=map(int,[l for l in blk if l.startswith('transform')][0].split()[1:])
        if a==0 and b==1 and c==0 and d==-1 and 1647<=f/200<=2232.1: blocks.append(blk)
        i=j+1
    else: i+=1
open('seg7.mag','w').write('\n'.join(t[:4]+['<< checkpaint >>']+[l for b in blocks for l in b]+['<< end >>'])+'\n')
print(len(blocks),'cells in segment')
EOF
printf 'drc off\ncrashbackups stop\nload seg7\ngds write %s/seg7.gds\nquit -noprompt\n' $L > $L/seg7.tcl; timeout 300 magic -dnull -noconsole -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc $L/seg7.tcl > /dev/null 2>&1 </dev/null; rm -f seg7.mag; python3 -I - <<'EOF' | tee /var/tmp/w/logs7/cm_bus_bands.txt
import klayout.db as db
ly=db.Layout(); ly.read('/var/tmp/w/logs7/seg7.gds'); top=ly.top_cell()
y0,y1=1722.0,2157.0
win=db.Region(db.DBox(-1,y0,400,y1).to_itype(ly.dbu))
print('segment vss3v3_5 .. s15_an[1], slot 16 pads absorb=4,4 (75 um pads + rails-only fill10 in the frame):')
for L in [(42,0),(46,0),(81,0)]:
    r=(db.Region(top.begin_shapes_rec(ly.layer(*L))).merged() & win).merged()
    polys=list(r.each()); full=[p for p in polys if p.bbox().to_dtype(ly.dbu).bottom<=y0+0.01 and p.bbox().to_dtype(ly.dbu).top>=y1-0.01]
    print(f'{L}: {len(polys)} merged polygons, {len(full)} run unbroken from y {y0} to {y1}')
EOF
```

</details>

16 rails-only cells in the frame (4 + 8 + 4) and 18 unbroken bands per layer, as in the unchanged frame. Writing `CHANGED_BUILD_FILES.md` for this branch and committing:

*[Ran a command (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && git checkout -q -- archive magic 2>/dev/null; git status --short | grep -v '^??'; git diff --stat c66d733 -- verilog scripts/gen_padframe.tcl | tail -3
```

</details>

*[Ran a command (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && cat > CHANGED_BUILD_FILES.md <<'EOF'
# Build files changed from `tatzelfork/custom_padframe` on `tatzelfork/wide-custom-pads-cm`

The generic change of `tatzelfork/wide-custom-pads` (on Tim's `origin/main`) applied to the owner's setup; slot 16 uses `absorb=4,4`.
No new scripts or make targets; without `absorb=` the generated files are byte-identical to `custom_padframe`'s (`cmp`).

| file | status | what changed | take with |
|---|---|---|---|
| `scripts/parse_config.py` | modified | optional `absorb=<lo>,<hi>` on a custom pad line: rails-only fill10 in the absorbed room of `gen_padframe.tcl` (cell made from the PDK fill10 during `make padframe`), refuses overlap, `brk5` runs and non-standard pad size; also looks in `custom_pads/*/mag/` | `git checkout tatzelfork/wide-custom-pads-cm -- scripts/parse_config.py` |
| `config.txt` | modified | comment for the `absorb=` field; `s16_an[0]`, `s16_an[1]` with `absorb=4,4` | `git checkout tatzelfork/wide-custom-pads-cm -- config.txt` |
| `scripts/gen_padframe.tcl` | modified | generated by `make config` from the `config.txt` above (rails cell, slot 16 runs) | `make config` |
| `README` | modified | section "Wide custom pads" | `git checkout tatzelfork/wide-custom-pads-cm -- README` |
| `custom_pads/README.md` | modified | section "Wide custom pads" | `git checkout tatzelfork/wide-custom-pads-cm -- custom_pads/README.md` |
| `doc/WIDE_CUSTOM_PADS.md` | new | short description, not used by make | `git checkout tatzelfork/wide-custom-pads-cm -- doc/WIDE_CUSTOM_PADS.md` |
EOF
sed -i '2,3{/^$/d}' CHANGED_BUILD_FILES.md; head -4 CHANGED_BUILD_FILES.md; git add -A CHANGED_BUILD_FILES.md README config.txt custom_pads doc scripts verilog && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Wide custom pads inside the flow: no new scripts, all in parse_config.py

Same as on wide-custom-pads: scripts/wide_pads.py, scripts/make_wide_pad.py
and scripts/gen_fill10_rails.tcl are removed;  parse_config.py holds the
absorb=<lo>,<hi> handling (pad box also looked up in custom_pads/*/mag/).
Slot 16's pads are the 75 um gf180_cm_io__asig_in / __asig_out again with
absorb=4,4 (the _w4_4 cells are removed);  make padframe places 4 + 8 + 4
rails-only fill10 in runs 75, 74, 73.  The custom-pad checks are back to
custom_padframe's (the pads are standard size again).  Results: default
generated files byte-identical to custom_padframe's (cmp); with 4,4 make
config / padframe / wrappers pass, every pad at its unchanged position,
slot 15/16/17 wrapper labels unchanged, abutment check custom_bad 0,
Metal3-5 buses 18 unbroken bands through the segment as in the unchanged
frame.  CHANGED_BUILD_FILES.md regenerated.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1 && git diff --stat c66d733 HEAD | tail -1
```

</details>

*[Ran a command (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && sed -i '1a\\' CHANGED_BUILD_FILES.md && head -3 CHANGED_BUILD_FILES.md && git add CHANGED_BUILD_FILES.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q --amend --no-edit && P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches && git format-patch -q -o $P/fold_on_wide-custom-pads-cm_ae57686 fork-wcpcm..HEAD && git -C /var/tmp/w/up format-patch -q -o $P/fold_on_wide-custom-pads_54b2a33 fork-wcp..fold && ls $P/fold_*; for spec in "up fork-wcp fold_on_wide-custom-pads_54b2a33 fold" "harness fork-wcpcm fold_on_wide-custom-pads-cm_ae57686 fold-cm"; do set -- $spec; R=/var/tmp/w/$1; git -C $R worktree add -q /var/tmp/w/at $2 2>/dev/null; (cd /var/tmp/w/at && git -c user.name=t -c user.email=t@t am -q $P/$3/*.patch && [ $(git rev-parse HEAD^{tree}) = $(git -C $R rev-parse $4^{tree}) ] && echo "$3: applies, tree identical"); git -C $R worktree remove --force /var/tmp/w/at; done
```

</details>

Both patches apply cleanly on the current fork heads. Pushing to my branch, notes, chat log, then telling the coordinator.

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
git status --short | head -3; python3 - <<'EOF'
p='docs/migration/padframe-fillers/REPORT.md'; s=open(p).read()
i=s.index('### 6.6 Evidence')
s=s[:i]+'''### 6.5b Folded into Tim's flow (owner, 2026-12-02 03:00)

No new Python or Tcl files remain: `scripts/wide_pads.py`, `scripts/make_wide_pad.py`, `scripts/gen_fill10_rails.tcl` are
removed and their logic is in `scripts/parse_config.py`. The custom pad stays a standard 75 x 350 um cell (Tim's
`setup_custom.sh` / `magic/custom_io/`; on the cm branch also `custom_pads/*/mag/`); `absorb=<lo>,<hi>` lets its circuits
extend under the rails, and `gen_padframe.tcl` places `gf180mcu_padframe_fill10_rails` (made from the PDK fill10 inside
the generated script during `make padframe`) in the absorbed room instead of `fill10`. No wide wrapper cell is needed.
One commit each: `fork_patches/fold_on_wide-custom-pads_54b2a33/` and `fork_patches/fold_on_wide-custom-pads-cm_ae57686/`
(`git am` checked). Evidence [V, `outputs7/` in the notes]: default byte-identical (`cmp`) on Tim's `fd1c3ba` config and
on `custom_padframe`'s; refusals as before; cm with slot 16 `absorb=4,4`: config / padframe / wrappers pass, all pads at
unchanged positions, 16 rails-only cells in runs 75 / 74 / 73, slot 15/16/17 wrapper labels unchanged, abutment check
`custom_bad 0`, 18 unbroken Metal3/4/5 bands through the segment as in the unchanged frame. `CHANGED_BUILD_FILES.md`
regenerated (one table).

'''+s[i:]
open(p,'w').write(s)
EOF
git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: fold into Tim's flow, one commit on each fork head (wide-custom-pads, wide-custom-pads-cm)

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1|tail -1; git log --oneline -1; N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs7 && cp /var/tmp/w/logs7/*.log /var/tmp/w/logs7/*.txt $N/outputs7/; cat >> $N/RUNLOG.md <<'EOF'

## 2026-12-02 (03:00 to about 03:40 UTC): fold into Tim's flow

- Owner's order via the coordinator: no new Python/Tcl files; use Tim's custom pad support; default byte-identical;
  CHANGED_BUILD_FILES.md one table. Fork heads fetched: wide-custom-pads 54b2a33, wide-custom-pads-cm ae57686.
- Design: the custom pad stays 75 x 350 (setup_custom.sh / magic/custom_io); absorb=<lo>,<hi> = room for its circuits;
  gen_padframe.tcl places rails-only fill10 (generated inline from the PDK fill10) there. All in parse_config.py.
- Byte test identical on both; overlap refused; cm 4,4: config/padframe/wrappers pass, pad positions unchanged, 16 rails
  cells, labels unchanged, abutment check ok, 18 unbroken bands. Patches fold_on_* (git am checked). Report 6.5b.
EOF
cd /home/user/sudel/sudelbuecher/chatlog && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl 2026-12-01_opus_migration_padframe-fillers.md "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG and outputs of the fold into Tim's flow, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1
```

</details>

*[Called ToolSearch (1 lines of output).  
Called mcp__claude-code-remote__send_message (1 lines of output).]*

I've reworked the generic branch and the owner-setup branch so the change adds no new Python or Tcl files and no new make targets. Each is delivered as one patch file for the coordinator to apply and push; both apply cleanly to the current heads.

**How it works now:** everything is in Tim's `scripts/parse_config.py`; `wide_pads.py`, `make_wide_pad.py` and `gen_fill10_rails.tcl` are gone. A custom pad stays a standard 75 × 350 µm cell, installed through Tim's own `setup_custom.sh` into `magic/custom_io/` (the owner's branch also looks in `custom_pads/*/mag/`).

`absorb=<lo>,<hi>` on its `config.txt` line lets the pad's circuits extend under the supply rails into the room of the filler cells beside it; `absorb=<n>` is short for `<n>,<n>`. `make padframe` fills that room with rails-only filler cells, which it generates from the PDK filler itself. The pad keeps its standard size, so no wide wrapper cell is needed. `make config` still refuses overlapping claims on a filler run, any claim on a run containing a ring break, and a pad that isn't 75 × 350 µm.

**Results:**
- **Default unchanged:** without `absorb=` the three generated files are byte-identical (`cmp`), on Tim's `config.txt`, its commented version, and the owner's.
- **Slot 16 back to the 75 µm pads at `absorb=4,4`:**
  - `make config`, `make padframe` and `make wrappers` pass.
  - Every pad stays at its original position, with 16 rails-only cells around the two slot 16 pads.
  - Slot 15/16/17 wrapper labels are unchanged and the abutment check passes.
  - Metal3, Metal4 and Metal5 each run as 18 unbroken bands through that stretch of the frame, the same as the unchanged frame.
  - `absorb=5,5` is refused.

**What this means for the pad layouts:** the wide pads become 75 µm cells whose circuits extend into the absorbed room, with nothing on Metal3–Metal5 there. g1-pad-devices' `_w4_4` views would need to take that form.

`CHANGED_BUILD_FILES.md` is regenerated on both branches as one table with branch names. The report is pushed at `e0a4cc2` on `claude/padframe-fillers` (section 6.5b). The run log and chat log are on `sudel_buecher`, the coordinator has been told, and I've stopped.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `fork_patches/fold_on_wide-custom-pads_54b2a33/`
- `fork_patches/fold_on_wide-custom-pads-cm_ae57686/`

## Turn 8 — 2026-12-02 04:18

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (16 lines of output).]*

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/up && git fetch -q https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza wide-custom-pads:fork-wcp2 wide-custom-pads-cm:fork-wcpcm2 2>&1|tail -1; git log --oneline -2 fork-wcp2 | cat; git log --oneline -2 fork-wcpcm2 | cat; git diff --stat fold fork-wcp2 | tail -2; cd /var/tmp/w/harness && git fetch -q /var/tmp/w/up fork-wcpcm2:fork-wcpcm2 && git diff --stat fold-cm fork-wcpcm2 | tail -2
```

</details>

Trees are identical to my local branches. Applying the same `parse_config.py` edit to both:

*[Ran a command (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cat > /var/tmp/w/twoform.py <<'PYEOF'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(o,n):
    global s
    assert o in s, o[:60]
    s=s.replace(o,n,1)
rep("""# The custom pad (a standard 75 x 350 um cell in magic/custom_io/, made by""","""# Two forms of pad cell, told apart by their width:
#  - 75 x 350 um, its circuits extending into the absorbed room:  the frame
#    places rails-only fill10 there (below);
#  - 75 + 10*(lo+hi) um wide, bringing its own rails over the absorbed room:
#    the frame only leaves the fill10 out.
# In the first form, the custom pad (a standard 75 x 350 um cell in magic/custom_io/, made by""")
rep("""# separates supply domains), a malformed field, a pad that is not a
# standard-size cell.  Without any absorb= field nothing changes.""","""# separates supply domains), a malformed field, a pad whose width is neither
# 75 um nor 75 + 10*(lo+hi) um.  Without any absorb= field nothing changes.""")
rep("""def spacer_lines(side, idx, extra, take_before, take_after):""","""def spacer_lines(side, idx, extra, take_before, take_after, own_before=0, own_after=0):""")
rep("""    for k in range(take_before):
        put('_wa' + str(k), 'gf180mcu_padframe_fill10_rails')
    for i in range(fill10_per_run[side] - take_before - take_after):""","""    # own_before / own_after:  fill10 widths taken by a wide pad cell that
    # brings its own rails (nothing is placed there)
    for k in range(take_before):
        put('_wa' + str(k), 'gf180mcu_padframe_fill10_rails')
    for i in range(fill10_per_run[side] - take_before - take_after - own_before - own_after):""")
rep("""    i = fill10_per_run[side] - take_before - take_after
""","""    i = fill10_per_run[side] - take_before - take_after - own_before - own_after
""")
rep("""        name = 's' + pmatch.group(2) + '_an[' + pmatch.group(3) + ']'""","""        name = 's' + pmatch.group(2) + '_an[' + pmatch.group(3) + ']'
        own = padlist[pmatch.group(2), pmatch.group(3)][3]   # wide cell with its own rails""")
rep("""            takers.setdefault(j, {'before': [], 'after': []})[where].append((name, n))""","""            takers.setdefault(j, {'before': [], 'after': []})[where].append((name, n, own))""")
rep("""    errors = 0
    out = []
    for k, line in enumerate(tcl_lines):
        if line.startswith('load gf180mcu_padframe'):""","""    need_rails = any(not t[2] for v in takers.values() for t in v['before'] + v['after'])
    errors = 0
    out = []
    for k, line in enumerate(tcl_lines):
        if line.startswith('load gf180mcu_padframe') and need_rails:""")
rep("""        tb = sum(n for _, n in takers[k]['before'])
        ta = sum(n for _, n in takers[k]['after'])
        who = ' and '.join(p + ' (' + str(n) + ')' for p, n in takers[k]['before'] + takers[k]['after'])""","""        tb = sum(n for _, n, o in takers[k]['before'] if not o)
        ta = sum(n for _, n, o in takers[k]['after'] if not o)
        ob = sum(n for _, n, o in takers[k]['before'] if o)
        oa = sum(n for _, n, o in takers[k]['after'] if o)
        who = ' and '.join(p + ' (' + str(n) + ')' for p, n, o in takers[k]['before'] + takers[k]['after'])""")
rep("""        elif tb + ta > fill10_per_run[side]:""","""        elif tb + ta + ob + oa > fill10_per_run[side]:""")
rep("""                  + ' fill10, but ' + who + ' take ' + str(tb + ta) + ' (the pads would overlap)')""","""                  + ' fill10, but ' + who + ' take ' + str(tb + ta + ob + oa) + ' (the pads would overlap)')""")
rep("""            out.append('# ' + line.strip() + '\\t(' + str(tb + ta) + ' fill10 widths taken by ' + who + ')')
            out += spacer_lines(side, idx, extra, tb, ta)""","""            out.append('# ' + line.strip() + '\\t(' + str(tb + ta + ob + oa) + ' fill10 widths taken by ' + who + ')')
            out += spacer_lines(side, idx, extra, tb, ta, ob, oa)""")
# padlist entries get a 4th element: own rails (wide cell)
rep("""            padlist[slot_index, pin_index] = [pad_type, signal_name, absorb]""","""            padlist[slot_index, pin_index] = [pad_type, signal_name, absorb, False]""")
i=s.index("for (slot, pin), rec in sorted(padlist.items()):\n    if rec[2] == (0, 0):")
j=s.index("        wide_pad_errors += 1\n", i)+len("        wide_pad_errors += 1\n")
s=s[:i]+"""for (slot, pin), rec in sorted(padlist.items()):
    if rec[2] == (0, 0):
        continue
    lo, hi = rec[2]
    box = custom_pad_box(rec[0])
    name = 's' + slot + '_an[' + pin + '] absorb=' + str(lo) + ',' + str(hi)
    if box is None:
        print('Warning:  ' + name + ':  no .mag of ' + rec[0] + ' found, its width is not checked;  taken as a 75 um '
              + 'cell (rails-only fill10 in the absorbed room)')
    elif box[1] != 0.0 or box[3] != 350.0 or round(box[2] - box[0], 3) not in (75.0, 75.0 + 10 * (lo + hi)):
        print('Error:  ' + name + ':  ' + rec[0] + ' has the abutment box ' + str(box) + ';  its width must be 75 um '
              + '(circuits extend into the absorbed room) or ' + str(75 + 10 * (lo + hi)) + ' um (own rails)')
        wide_pad_errors += 1
    elif round(box[2] - box[0], 3) != 75.0:
        rec[3] = True
"""+s[j:]
open(p,'w').write(s)
PYEOF
cd /var/tmp/w/up && git checkout -q -b twoform fork-wcp2 && python3 /var/tmp/w/twoform.py scripts/parse_config.py && cd /var/tmp/w/harness && git checkout -q -- . ; git checkout -q -b twoform-cm fork-wcpcm2 && python3 /var/tmp/w/twoform.py scripts/parse_config.py && echo patched-both
```

</details>

Byte tests on both branches, then a mixed test on the owner's branch: `s16_an[1]` as a 155 µm cell with its own rails, `s16_an[0]` as a 75 µm cell, both at `absorb=4,4`.

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
export PDK=gf180mcuD; L=/var/tmp/w/logs8; mkdir -p $L; cd /var/tmp/w/up && cp config.txt /var/tmp/w/c_up.txt && git show fd1c3ba:config.txt > config.txt && make clean-config >/dev/null 2>&1; make config > $L/up_byte.log 2>&1; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp /var/tmp/w/byte/orig/$(basename $f) $f && echo "upstream: $(basename $f) identical"; done; cp /var/tmp/w/c_up.txt config.txt; make clean-config >/dev/null 2>&1; make config >/dev/null 2>&1; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp -s /var/tmp/w/byte/orig/$(basename $f) $f && echo "upstream (commented config): $(basename $f) identical"; done; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; cd /var/tmp/w/harness && B=/var/tmp/w/byte_cm && cp config.txt /var/tmp/w/c_cm.txt && cp $B/config_orig.txt config.txt && make clean-config >/dev/null 2>&1; make config > $L/cm_byte.log 2>&1; for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp $B/orig/$(basename $f) $f && echo "cm: $(basename $f) identical"; done; cp /var/tmp/w/c_cm.txt config.txt; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; git status --short | grep -v '^ M archive'
```

</details>

Default output is byte-identical on both branches. Checking that the committed 75 µm 4,4 setup is unchanged, then the mixed test:

*[Ran a command (in the cloud container; 29 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs8 && rm -f magic/gf180mcu_padframe_fill10_rails.mag && make clean-config >/dev/null 2>&1; make config > $L/cm_44.log 2>&1; echo "44 rc $?"; git diff --quiet -- scripts/gen_padframe.tcl verilog && echo "committed 75-um 4,4 output unchanged"; git checkout -q -- archive magic scripts/gen_padframe.tcl verilog; git -C /var/tmp/w/up show 0c6851f:scripts/make_wide_pad.py > /var/tmp/w/mwp_test.py && sed -i "s|os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'magic')|os.path.join('$PWD', 'magic')|" /var/tmp/w/mwp_test.py && python3 -I /var/tmp/w/mwp_test.py custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out.mag 4 4 && sed -i 's/^s16_an\[1\]:.*$/s16_an[1]:\tgf180_cm_io__asig_out_w4_4\ts16_an_1\tabsorb=4,4/' config.txt && grep '^s16_an' config.txt && rm -f magic/gf180mcu_padframe.mag magic/chipalooza_frame_wrapper.mag; make clean-config >/dev/null 2>&1; make config > $L/mixed_config.log 2>&1; echo "mixed cfg $?"; grep -E 'Error|Warn' $L/mixed_config.log; grep -A11 'spacers_left 74' scripts/gen_padframe.tcl | cut -c1-90; grep -c 'fill10_rails' scripts/gen_padframe.tcl; make padframe > $L/mixed_padframe.log 2>&1; echo pf $?; grep -iE "couldn't|bad|error" $L/mixed_padframe.log; cp /var/tmp/w/widths7.txt /var/tmp/w/widths8.txt; echo "gf180_cm_io__asig_out_w4_4 155 -40" >> /var/tmp/w/widths8.txt; python3 -I /var/tmp/w/inv2.py magic/gf180mcu_padframe.mag /var/tmp/w/widths8.txt > $L/mixed_inv.txt; diff /var/tmp/w/inv.txt $L/mixed_inv.txt
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/w/harness && export PDK=gf180mcuD && L=/var/tmp/w/logs8 && make wrappers > $L/mixed_wrappers.log 2>&1; echo wr $?; for s in 15 16 17; do diff <(git show c66d733:magic/slot${s}_wrapper.mag | grep -E '^[fr]label' | sort) <(grep -E '^[fr]label' magic/slot${s}_wrapper.mag | sort) >/dev/null && echo "slot$s labels same"; done; rm -f custom_pads/gf180_cm_io/mag/gf180_cm_io__asig_out_w4_4.mag custom_pads/gf180_cm_io/verilog/gf180_cm_io__asig_out_w4_4.v magic/gf180mcu_padframe_fill10_rails.mag; git checkout -q -- . ; git status --short; python3 - <<'EOF'
for p,base in (('/var/tmp/w/up/CHANGED_BUILD_FILES.md',''),('/var/tmp/w/harness/CHANGED_BUILD_FILES.md','')):
    s=open(p).read()
    o="optional `absorb=<lo>,<hi>` on a custom pad line: rails-only fill10 in the absorbed room of `gen_padframe.tcl` (cell made from the PDK fill10 during `make padframe`), refuses overlap, `brk5` runs and non-standard pad size"
    assert o in s
    s=s.replace(o,"optional `absorb=<lo>,<hi>` on a custom pad line: a 75 um pad gets rails-only fill10 in the absorbed room of `gen_padframe.tcl` (cell made from the PDK fill10 during `make padframe`), a 75 + 10(lo+hi) um pad with its own rails gets the fill10 left out; refuses overlap, `brk5` runs and other widths")
    open(p,'w').write(s)
EOF
MSG="parse_config.py: absorb= accepts a 75 um pad or a wide pad with its own rails

The same absorb=<lo>,<hi> field now takes either form of pad cell, told
apart by its width:  75 um (its circuits extend into the absorbed room;
the frame places rails-only fill10 there, as before) or 75 + 10*(lo+hi) um
(the pad brings its own rails over the absorbed room;  the frame only
leaves those fill10 out).  Other widths stop make config.  The rails cell
is generated only if some 75 um pad needs it.  Without absorb= the
generated files stay byte-identical (cmp);  the committed 75 um setup
generates the same gen_padframe.tcl as before.  CHANGED_BUILD_FILES.md
updated.

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT"; P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches; for R in up harness; do cd /var/tmp/w/$R && git add scripts/parse_config.py CHANGED_BUILD_FILES.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$MSG" && git log --oneline -1; done; git -C /var/tmp/w/up format-patch -q -o $P/twoform_on_wide-custom-pads_d5634d0 fork-wcp2..twoform; git -C /var/tmp/w/harness format-patch -q -o $P/twoform_on_wide-custom-pads-cm_fc7262a fork-wcpcm2..twoform-cm; ls $P/twoform_*
```

</details>

*[Ran a command (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
P=/home/user/gf180_cm_ip__single2diff2single/docs/migration/padframe-fillers/fork_patches; for spec in "up fork-wcp2 twoform_on_wide-custom-pads_d5634d0 twoform" "harness fork-wcpcm2 twoform_on_wide-custom-pads-cm_fc7262a twoform-cm"; do set -- $spec; R=/var/tmp/w/$1; git -C $R worktree add -q /var/tmp/w/at $2 2>/dev/null; (cd /var/tmp/w/at && git -c user.name=t -c user.email=t@t am -q $P/$3/*.patch && [ $(git rev-parse HEAD^{tree}) = $(git -C $R rev-parse $4^{tree}) ] && echo "$3: applies, tree identical"); git -C $R worktree remove --force /var/tmp/w/at; done; cd /home/user/gf180_cm_ip__single2diff2single && python3 - <<'EOF'
p='docs/migration/padframe-fillers/REPORT.md'; s=open(p).read()
i=s.index('### 6.6 Evidence')
s=s[:i]+'''### 6.5c Both pad forms (owner, 2026-12-02 03:18)

`absorb=<lo>,<hi>` now takes either a 75 um pad (rails-only fill10 placed in the absorbed room, as in 6.5b) or a pad
`75 + 10 (lo + hi)` um wide that brings its own rails (the frame only leaves the fill10 out); other widths stop
`make config`. One commit each: `fork_patches/twoform_on_wide-custom-pads_d5634d0/`,
`fork_patches/twoform_on_wide-custom-pads-cm_fc7262a/` (`git am` checked). Evidence [V, `outputs8/` in the notes]:
default byte-identical (`cmp`) on both; the committed 75 um 4,4 setup generates the same `gen_padframe.tcl`; mixed test
(`s16_an[1]` a 155 um test cell with its own rails, `s16_an[0]` 75 um, both 4,4): runs 75 / 74 / 73 as expected, the wide
cell at 1777-1932 with its pad part at 1817-1892, all other pads unmoved, slot 15/16/17 wrapper labels unchanged.

'''+s[i:]
open(p,'w').write(s)
EOF
git add -A docs/migration/padframe-fillers && git commit -q -m "padframe-fillers: absorb= for both pad forms (75 um + frame rails, or wide with own rails), one commit on each fork head

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git push -q origin claude/padframe-fillers 2>&1|tail -1; git log --oneline -1; N=/home/user/sudel/sudelbuecher/logs/migration/padframe-fillers; mkdir -p $N/outputs8 && cp /var/tmp/w/logs8/*.log /var/tmp/w/logs8/*.txt $N/outputs8/; printf '\n## 2026-12-02 (about 03:20 to 03:45 UTC): both pad forms\n\n- absorb= accepts a 75 um pad (frame rails) or a 75+10(lo+hi) um pad with own rails (fillers only left out). Byte tests identical; committed 4,4 unchanged; mixed test (155 um test cell + 75 um pad) placed as expected, labels unchanged. Patches twoform_on_*; report 6.5c.\n' >> $N/RUNLOG.md; cd /home/user/sudel/sudelbuecher/chatlog && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl 2026-12-01_opus_migration_padframe-fillers.md "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT [model id] | tail -1; cd /home/user/sudel && git add sudelbuecher && git commit -q -m "padframe-fillers: RUNLOG for both pad forms, chat log update

Co-Authored-By: [model] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

`absorb=<lo>,<hi>` now accepts both pad forms the owner asked for. Each branch gets one patch file for the coordinator to apply and push, and both apply cleanly to the current heads.

**What the field does now:** `parse_config.py` tells the forms apart by the pad cell's width.
- **75 µm pad:** its circuits extend into the absorbed room, and the frame puts rails-only filler cells there, as before.
- **Pad 75 + 10·(lo+hi) µm wide** (155 µm at 4,4): it brings its own rails, so the frame only leaves those filler cells out.
- **Any other width:** `make config` stops.

The rails-only cell is only generated when some 75 µm pad needs it.

**Results:**
- **Default unchanged:** without `absorb=` the generated files are byte-identical (`cmp`) on Tim's config and on the owner's.
- **Current 75 µm slot 16 setup at 4,4:** the owner's branch generates the same pad-frame script as before.
- **Mixed test** (not committed): `s16_an[1]` was a 155 µm test cell with its own rails and `s16_an[0]` a 75 µm pad, both at 4,4.
  - `make config`, `make padframe` and `make wrappers` pass.
  - The wide cell sits at 1777–1932 µm, with its pad part still at 1817–1892.
  - `s16_an[0]` stays put with rails-only cells beside it, and no other pad moves.
  - Slot 15/16/17 wrapper labels are unchanged.

`CHANGED_BUILD_FILES.md` is updated in the same table form. The report is pushed at `2880b32` on `claude/padframe-fillers` (section 6.5c). The run log and chat log are on `sudel_buecher`, the coordinator has been told, and I've stopped.

Files are in `docs/migration/padframe-fillers/`:
- `REPORT.md`
- `fork_patches/twoform_on_wide-custom-pads_d5634d0/`
- `fork_patches/twoform_on_wide-custom-pads-cm_fc7262a/`

## Turn 9 — 2026-12-04 16:09

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (20 lines of output).]*

*[Ran a command (in the cloud container; 48 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && git fetch -q origin sudel_buecher && git merge -q --ff-only FETCH_HEAD 2>&1|tail -1; git log --oneline -1; S=sudelbuecher/chatlog/export_chatlog.py; wc -l $S; grep -n 'model\|thinking\|reason\|argv\|def \|redact\|@' $S | head -40; head -15 sudelbuecher/chatlog/2026-12-01_opus_migration_padframe-fillers.md
```

</details>

*[Ran a command (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher/chatlog && git show --stat HEAD | head -12; f=$(git show --name-only --format= HEAD | grep '\.md$' | grep -v README | head -1); echo $f; sed -n 5,12p $f; grep -n 'padframe-fillers' README.md | cut -c1-200
```

</details>

*[Ran a command (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher/chatlog && sed -n 5,12p 2026-12-01_opus_migration_coordinator.md; grep -c -iE 'claude-opus|[model]|sonnet|fable|haiku|claude-[a-z]+-[0-9]' 2026-12-01_opus_migration_coordinator.md; grep -c -E '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}' 2026-12-01_opus_migration_coordinator.md; grep -oE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}' 2026-12-01_opus_migration_coordinator.md | sort | uniq -c | head; grep -oE '\[[a-z ]*redacted[a-z ]*\]' 2026-12-01_opus_migration_coordinator.md | sort | uniq -c | head
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher/chatlog && grep -n -iE 'claude-opus|[model]|sonnet|fable|haiku' 2026-12-01_opus_migration_coordinator.md | cut -c1-160; grep -oE '<[a-z -]*(model|address|e-mail)[a-z -]*>|\[[A-Za-z -]*(model|e-mail|address)[A-Za-z -]*\]' 2026-12-01_opus_migration_coordinator.md | sort | uniq -c
```

</details>

I'll mirror the coordinator's export: the header names no model, and the e-mail address and model identifiers are replaced with `[owner's address]`, `[model id]` and `[model]`.

*[Ran a command (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher/chatlog && O=2026-12-01_opus_migration_padframe-fillers.md && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl $O "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT none | tail -1 && python3 -I - "$O" <<'EOF'
import re,sys
p=sys.argv[1]; s=open(p).read()
s=re.sub(r"Claude \(configured model `[^`]*`; the serving model may differ\)\.", "Claude (model not named: no model identifiers in repository files).", s, count=1)
s=s.replace("The internal reasoning trace is not included.\n","The internal reasoning trace is not included. Redacted: the owner's e-mail address and model identifiers.\n",1)
n={}
def sub(pat,rep,flags=0):
    global s
    s,k=re.subn(pat,rep,s,flags=flags); n[rep]=n.get(rep,0)+k
sub(r'[A-Za-z0-9._%+-]+@(?!anthropic\.com)[A-Za-z0-9.-]+\.[a-z]{2,}', "[owner's address]")
sub(r'claude-(opus|sonnet|haiku|fable)-[0-9]+(-[0-9]+)*(\[1m\])?', '[model id]')
sub(r'(Claude )?(Opus|Sonnet|Haiku|Fable) [0-9]+(\.[0-9]+)?', '[model]')
open(p,'w').write(s); print(n)
EOF
sed -n 5,12p $O; grep -cE 'claude-(opus|sonnet|haiku|fable)|(Opus|Sonnet|Haiku|Fable) [0-9]' $O; grep -oE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}' $O | sort | uniq -c; grep -c 'gmail' $O; grep -c '^## Turn' $O
```

</details>

*[Ran a command (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher/chatlog && O=2026-12-01_opus_migration_padframe-fillers.md && grep -nE 'claude-(opus|sonnet|haiku|fable)|(Opus|Sonnet|Haiku|Fable) [0-9]|gmail' $O | cut -c1-220
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel/sudelbuecher && python3 - <<'EOF'
p='chatlog/README.md'; s=open(p).read()
i=s.index('[2026-12-01_opus_migration_padframe-fillers.md]'); j=s.index('\n',s.index('\n',i)+1)
s=s[:i]+'''[2026-12-01_opus_migration_padframe-fillers.md](2026-12-01_opus_migration_padframe-fillers.md)
: Migration session padframe-fillers (`docs/launch/PADFRAME_FILLER_TASK.md` on `migration`), 1 to 4 Dec, exported through 4 Dec 16:11 Berlin: filler inventory of the harness pad frame, wide custom pads absorbing fillers (`absorb=<lo>,<hi>`), the harness change from first prototype to the version folded into Tim's `parse_config.py` (overlap and ring-break refusals, byte-identical default, both pad forms), slot 15 and ring-break analysis, delivered as `git format-patch` series for the coordinator to push. Design and report on branch `claude/padframe-fillers`, notes `../logs/migration/padframe-fillers/`. Model identifiers and the owner's address redacted.'''+s[j:]
open(p,'w').write(s)
EOF
cat >> logs/migration/padframe-fillers/RUNLOG.md <<'EOF'

## 2026-12-02 03:45 UTC to 2026-12-04 15:15 UTC

- No work between the both-pad-forms delivery (report `2880b32` on `claude/padframe-fillers`) and the owner's request of
  4 Dec to export the logs.
- 2026-12-04: chat log re-exported through 4 Dec 16:11 Berlin with `export_chatlog.py`; header names no model; model
  identifiers replaced by `[model id]` / `[model]`, any personal e-mail address by `[owner's address]` (none found);
  reasoning trace not included (the script never reads it). README entry updated.
EOF
git add -A chatlog/2026-12-01_opus_migration_padframe-fillers.md chatlog/README.md logs/migration/padframe-fillers/RUNLOG.md && git commit -q -m "padframe-fillers: chat log re-exported through 4 Dec (no model named, identifiers redacted), README entry, RUNLOG

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher 2>&1 | tail -1 && break; sleep 4; done; git status -sb | head -1; git log --oneline -1
```

</details>

The push was rejected once (another session pushed in between). Retrying with fetch and merge:

*[Ran a command (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher && echo pushed && break; sleep 5; done; git status -sb | head -1; git log --oneline -1; git log --oneline -4 --format='%h %s' | cut -c1-100; grep -c 'padframe-fillers' sudelbuecher/chatlog/README.md
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

I've exported the chat log and appended to the running log on `sudel_buecher`, through 4 Dec 16:11 Berlin time. The commit is `1578fd9`, merged and pushed as `c905f7e`, and the coordinator has been told.

- **Chat log** (`sudelbuecher/chatlog/2026-12-01_opus_migration_padframe-fillers.md`): made with `export_chatlog.py`, 9 turns.
  - The header names no model, and the internal reasoning trace is left out.
  - 8 model identifiers became `[model id]` and 40 model names became `[model]`.
  - No personal e-mail address appears; the only address is `noreply@anthropic.com`.
  - Two of my shell commands still contain search patterns for such strings, the same as the coordinator's log keeps. They are patterns, not actual identifiers or addresses.
- **README entry** in `sudelbuecher/chatlog/README.md`: updated.
- **Running log** (`sudelbuecher/logs/migration/padframe-fillers/RUNLOG.md`): appended. There was no work between my last delivery on 2 Dec and this export.

## Turn 10 — 2026-12-04 16:11

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (16 lines of output).]*

*[Ran a command (in the cloud container; 21 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD; cd sudelbuecher/chatlog && O=2026-12-01_opus_migration_padframe-fillers.md && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl $O "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT none | tail -1 && python3 -I - "$O" <<'EOF'
import re,sys
p=sys.argv[1]; s=open(p).read()
s=re.sub(r"Claude \(configured model `[^`]*`; the serving model may differ\)\.", "Claude (model not named: no model identifiers in repository files).", s, count=1)
s=s.replace("The internal reasoning trace is not included.\n","The internal reasoning trace is not included. Redacted: model identifiers.\n",1)
s,a=re.subn(r'claude-(opus|sonnet|haiku|fable)-[0-9]+(-[0-9]+)*(\[1m\])?', '[model id]', s)
s,b=re.subn(r'(Claude )?(Opus|Sonnet|Haiku|Fable) [0-9]+(\.[0-9]+)?', '[model]', s)
open(p,'w').write(s); print('model ids', a, 'model names', b)
EOF
sed -n 7,10p $O | cut -c1-140; grep -c "owner's address" $O; sed -i "s/ Model identifiers and the owner's address redacted\./ Model identifiers redacted./" README.md; grep -c 'padframe-fillers.*Model identifiers redacted' README.md; cd /home/user/sudel && printf -- "- 2026-12-04 (correction from the owner): re-exported with no e-mail address redaction (there was none in this transcript); header and README now say only model identifiers are redacted.\n" >> sudelbuecher/logs/migration/padframe-fillers/RUNLOG.md && git add -A sudelbuecher/chatlog/$O sudelbuecher/chatlog/README.md sudelbuecher/logs/migration/padframe-fillers/RUNLOG.md 2>/dev/null; git add sudelbuecher/chatlog/2026-12-01_opus_migration_padframe-fillers.md && git commit -q -m "padframe-fillers: chat log re-exported, only model identifiers redacted (owner's correction)

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH6t685VSjQV4ALLhtT" && git log --oneline -1 && for i in 1 2 3 4; do git fetch -q origin sudel_buecher && git merge -q --no-edit FETCH_HEAD && git push -q origin sudel_buecher && echo pushed && break; sleep 5; done; git log --oneline -1
```

</details>

*[Ran a command (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && git show --stat --format=%s 9c5c9ed | tail -4; git status --short | head
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

I re-exported the chat log as the owner asked: model identifiers are still redacted, and no e-mail address is redacted. It is pushed to `sudel_buecher` (commit `9c5c9ed`, merged as `97426a5`), and the coordinator has been told.

- **Address:** neither export actually removed an address, because the owner's address never appears in this session's transcript. The 5 places that read `[owner's address]` are quotes of the coordinator's and my own messages about the redaction, not replacements.
- **Model identifiers:** 8 still read `[model id]` and 40 read `[model]`.
- **Header and README:** both now say only model identifiers are redacted.
- **Running log:** the correction is appended.

## Turn 11 — 2026-12-14 18:42

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (25 lines of output).]*

The harness has been handed over and the coordinator wants this session's logs closed out: run log through the handover, full chat log re-exported, README index left alone.

*[Ran a command (in the cloud container; 66 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && git status --short | head -3; git fetch -q origin sudel_buecher && git merge -q --ff-only FETCH_HEAD && git log --oneline -1 | cut -c1-90; grep -n -A3 'padframe-fillers' sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md | head -8; grep -n 'redact\|model' sudelbuecher/chatlog/export_chatlog.py | head -8
```

</details>

*[Ran a command (in the cloud container).]*

<details><summary>command</summary>

```sh
git ls-remote origin 'handover/slot16-d5da800/padframe-fillers' claude/padframe-fillers | cut -c1-12,41-; cd /home/user/sudel/sudelbuecher && cat >> logs/migration/padframe-fillers/RUNLOG.md <<'EOF'

## 2026-12-04 15:15 UTC to 2026-12-14: handover

- 2026-12-04: chat log re-exported per the owner's correction (only model identifiers redacted; sudel_buecher `9c5c9ed`).
- No design work after the delivery of 2026-12-02 (both pad forms, report `2880b32` on `claude/padframe-fillers`). The
  fork patch series in `docs/migration/padframe-fillers/fork_patches/` were applied and pushed to
  `tatzelbrumm/gf180mcu_ocd_chipalooza` by the coordinator; this session never pushed to the fork (its push access was
  refused on 2026-12-01).
- 2026-12-14: harness handed over to the harness maintainer and frozen (owner). Coordinator's manifest:
  `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md` (state at `tatzelbrumm/gf180_cm_slot16` `d5da800`).
  Chat log re-exported in full through the handover; no subagents were used by this session.
- frozen at handover/slot16-d5da800/padframe-fillers (commit `2880b327` of `claude/padframe-fillers`).
EOF
cd chatlog && O=2026-12-01_opus_migration_padframe-fillers.md && python3 -I export_chatlog.py /root/.claude/projects/-home-user-gf180-cm-ip--single2diff2single/4bf2b027-fd73-5fdb-9c96-e4efbfc67297.jsonl $O "Migration session padframe-fillers" session_01XU3KH6t685VSjQV4ALLhtT none | tail -1 && python3 -I - "$O" <<'EOF'
import re,sys
p=sys.argv[1]; s=open(p).read()
s=re.sub(r"Claude \(configured model `[^`]*`; the serving model may differ\)\.", "Claude (model not named: no model identifiers in repository files).", s, count=1)
s=s.replace("The internal reasoning trace is not included.\n","The internal reasoning trace is not included. Redacted: model identifiers.\n",1)
s,a=re.subn(r'claude-(opus|sonnet|haiku|fable)-[0-9]+(-[0-9]+)*(\[1m\])?', '[model id]', s)
s,b=re.subn(r'(Claude )?(Opus|Sonnet|Haiku|Fable) [0-9]+(\.[0-9]+)?', '[model]', s)
open(p,'w').write(s); print('model ids', a, 'model names', b)
EOF
sed -n 7,11p $O | cut -c1-130; grep -cE 'claude-(opus|sonnet|haiku|fable)-[0-9]|(Opus|Sonnet|Haiku|Fable) [0-9]' $O; ls ~/.claude/projects/*/ | grep -c subagents
```

</details>
