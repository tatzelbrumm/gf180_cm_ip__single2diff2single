#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# R+C extraction ("rcx") of a layout with Magic (session l2-input-pad, task V). The steps are CACE 2.11's own rcx steps
# (cace/common/cace_regenerate.py: flatten, extract all, ext2sim labels on, extresist tolerance 10, extresist,
# ext2spice lvs, cthresh 0.01, extresist on), plus "extract unique notopports" as in lvs_magic.sh / pex_magic.sh, so
# that the connectivity is the one LVS checked. CACE itself cannot run rcx on the input pad's deck: the deck's DUT is
# the split circuit (pad part + slot part), two layouts. This script extracts one part; split_rcx_model.py joins them.
# The result is wrapped into a subcircuit with the given pin order; nodes that only capacitors touch get 1 TOhm to
# ground (as pex_magic.sh).
# usage: rcx_magic.sh <layout.gds[.gz]> <cell> <outdir> "<pin order>"
# result: <outdir>/<cell>_rcx.spice (wrapper + extracted netlist), <outdir>/<cell>.rcx.spc (raw), <outdir>/*.log,
#         <outdir>/<cell>.rcx.md5 (md5 of the GDS file read and of its uncompressed bytes)
set -u
HERE=$(dirname "$(realpath "$0")")
GDS=$(realpath "$1"); TOP=$2; OUT=$(realpath -m "$3"); PINS=$4
PDKT=${PDK_ROOT:-/foss/pdks}/${PDK:-gf180mcuD}/libs.tech
mkdir -p "$OUT"; cd "$OUT" || exit 2
case "$GDS" in *.gz) gunzip -c "$GDS" > "$TOP.rcxtmp.gds" ;; *) cp "$GDS" "$TOP.rcxtmp.gds" ;; esac
{ echo "$(md5sum < "$GDS" | cut -d' ' -f1)  $1"; echo "$(md5sum < "$TOP.rcxtmp.gds" | cut -d' ' -f1)  (uncompressed)"; } > "$TOP.rcx.md5"
# a cell inside a larger layout (s2d_slot in slot_16.gds): cut its subtree out unchanged (cut_cell.py), see there
GTOP=$(python3 -c "import sys,klayout.db as db; l=db.Layout(); l.read(sys.argv[1]); print(' '.join(t.name for t in l.top_cells()))" "$TOP.rcxtmp.gds")
if [ "$GTOP" != "$TOP" ]; then
    python3 "$HERE/cut_cell.py" "$TOP.rcxtmp.gds" "$TOP" "$TOP.rcxcut.gds" > /dev/null || exit 2
    mv "$TOP.rcxcut.gds" "$TOP.rcxtmp.gds"
    echo "cell $TOP cut out of top cell(s) $GTOP with cut_cell.py (subtree unchanged)" >> "$TOP.rcx.md5"
fi
cat > "rcx_$TOP.tcl" <<EOF
crashbackups stop
drc off
gds read $TOP.rcxtmp.gds
load $TOP
select top cell
expand
flatten ${TOP}_flat
load ${TOP}_flat
select top cell
cellname delete $TOP
cellname rename ${TOP}_flat $TOP
select top cell
extract path .
extract unique notopports
extract all
ext2sim labels on
ext2sim
extresist tolerance 10
extresist
ext2spice lvs
ext2spice cthresh 0.01
ext2spice extresist on
ext2spice -o $TOP.rcx.spc
quit -noprompt
EOF
magic -dnull -noconsole -rcfile "$PDKT/magic/${PDK:-gf180mcuD}.magicrc" "rcx_$TOP.tcl" > "$TOP.rcx.magic.log" 2>&1
rm -f "$TOP.rcxtmp.gds" ./*.ext ./*.sim ./*.nodes ./*.res.ext
[ -s "$TOP.rcx.spc" ] || { echo "RCX $TOP: extraction failed, see $OUT/$TOP.rcx.magic.log"; exit 2; }
python3 - "$TOP" "$PINS" <<'PY'
import collections, re, sys
top = sys.argv[1]
src = open(f"{top}.rcx.spc").read()
m = re.search(rf"^\.subckt\s+{top}\s+(.*?)\n(?!\+)", src, re.M | re.S)
ports = m.group(1).replace("\n+", " ").split()
deck = sys.argv[2].split()
missing = [p for p in deck if p not in ports]
body = re.sub(rf"^\.subckt\s+{top}\b", f".subckt {top}_rcx", src, count=1, flags=re.M)
flat = src.replace("\n+", " ")
capn, devn = collections.Counter(), collections.Counter()
for l in flat.splitlines():
    if not l or l[0] not in "XDRCM":
        continue
    t = l.split()
    if l[0] == "C":
        capn[t[1]] += 1; capn[t[2]] += 1
    elif l[0] == "R":
        devn[t[1]] += 1; devn[t[2]] += 1
    else:
        for n in [x for x in t[1:] if "=" not in x][:-1]:
            devn[n] += 1
floating = [n for n in capn if devn[n] == 0 and n not in ports]
if floating:
    extra = "".join(f"Rfloat{k} {n} 0 1e12\n" for k, n in enumerate(floating))
    body = re.sub(r"^\.ends", extra + ".ends", body, count=1, flags=re.M)
ncap = len(re.findall(r"^C\S*\s", src, re.M))
nres = len(re.findall(r"^R\S*\s", src, re.M))
with open(f"{top}_rcx.spice", "w") as f:
    f.write(f"* {top}: Magic extraction with parasitic R and C (rcx_magic.sh), wrapped to the pin order {' '.join(deck)}\n")
    f.write("".join(f"* {l}" for l in open(f"{top}.rcx.md5")))
    f.write(f"* extracted ports: {' '.join(ports)}\n")
    f.write(f".subckt {top} {' '.join(deck)}\n")
    conn = [p if p in deck else f"nc_{p}" for p in ports]
    f.write(f"Xrcx {' '.join(conn)} {top}_rcx\n.ends {top}\n\n")
    f.write(body)
print(f"RCX {top}: {nres} resistors, {ncap} capacitors; ports {len(ports)}; deck pins missing in the layout: {missing}; "
      f"floating nodes tied by 1 TOhm: {floating}")
PY
