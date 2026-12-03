#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Parasitic extraction of the input pad layout with Magic (session l2-input-pad). The pad library's *_dss devices
# and diodes need Magic (FLOW.md); kpex runs the KLayout deck, which does not know them.
# Steps as macros/gf180_cm_io/scripts/lvs_magic.sh (read GDS, flatten, "extract unique notopports"), but with
# capacitance and coupling capacitance on (no resistance), ext2spice cthresh 0. The result is wrapped into a
# subcircuit with the deck's pin order (DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b), or with the
# pin order given as the 4th argument (pad part of the split: "DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y").
# usage: pex_magic.sh <layout.gds[.gz]> <top cell> <outdir> [pin order]
# result: <outdir>/<top>_pex.spice (wrapper + extracted netlist), <outdir>/<top>.pex.spc (raw), <outdir>/*.log
set -u
GDS=$(realpath "$1"); TOP=$2; OUT=$(realpath -m "$3")
PINS=${4:-"DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b"}
PDKT=${PDK_ROOT:-/foss/pdks}/${PDK:-gf180mcuD}/libs.tech
mkdir -p "$OUT"; cd "$OUT" || exit 2
case "$GDS" in *.gz) gunzip -c "$GDS" > "$TOP.pextmp.gds" ;; *) cp "$GDS" "$TOP.pextmp.gds" ;; esac
cat > "pex_$TOP.tcl" <<EOF
crashbackups stop
drc off
gds read $TOP.pextmp.gds
load $TOP
select top cell
flatten ${TOP}_flat
load ${TOP}_flat
cellname delete $TOP
cellname rename ${TOP}_flat $TOP
select top cell
extract path .
extract do capacitance
extract do coupling
extract no resistance
extract no length
extract unique notopports
extract all
ext2spice lvs
ext2spice cthresh 0
ext2spice -o $TOP.pex.spc
quit -noprompt
EOF
magic -dnull -noconsole -rcfile "$PDKT/magic/${PDK:-gf180mcuD}.magicrc" "pex_$TOP.tcl" > "$TOP.pex.magic.log" 2>&1
rm -f "$TOP.pextmp.gds" ./*.ext
[ -s "$TOP.pex.spc" ] || { echo "PEX $TOP: extraction failed, see $OUT/$TOP.pex.magic.log"; exit 2; }
python3 - "$TOP" "$PINS" <<'PY'
import re, sys
top = sys.argv[1]
src = open(f"{top}.pex.spc").read()
m = re.search(rf"^\.subckt\s+{top}\s+(.*?)\n(?!\+)", src, re.M | re.S)
ports = m.group(1).replace("\n+", " ").split()
deck = sys.argv[2].split()
missing = [p for p in deck if p not in ports]
body = re.sub(rf"^\.subckt\s+{top}\b", f".subckt {top}_pex", src, count=1, flags=re.M)
# nodes that only capacitors touch (floating metal, e.g. the pad's three Metal2 label pieces at the core edge)
# make the DC operating point singular: give each a 1 TOhm path to ground (no effect on AC / transient)
import collections
flat = src.replace("\n+", " ")
capn, devn = collections.Counter(), collections.Counter()
for l in flat.splitlines():
    if not l or l[0] not in "XDRCM":
        continue
    t = l.split()
    if l[0] == "C":
        capn[t[1]] += 1; capn[t[2]] += 1
    else:
        for n in [x for x in t[1:] if "=" not in x][:-1]:
            devn[n] += 1
floating = [n for n in capn if devn[n] == 0 and n not in ports]
if floating:
    extra = "".join(f"Rfloat{k} {n} 0 1e12\n" for k, n in enumerate(floating))
    body = re.sub(r"^\.ends", extra + ".ends", body, count=1, flags=re.M)
ncap = len(re.findall(r"^C\d+", src, re.M))
with open(f"{top}_pex.spice", "w") as f:
    f.write(f"* {top}: Magic extraction with parasitic C (pex_magic.sh), wrapped to the pin order {' '.join(deck)}\n")
    f.write(f"* extracted ports: {' '.join(ports)}\n")
    f.write(f".subckt {top} {' '.join(deck)}\n")
    conn = [p if p in deck else f"nc_{p}" for p in ports]
    f.write(f"Xpex {' '.join(conn)} {top}_pex\n.ends {top}\n\n")
    f.write(body)
print(f"PEX {top}: {ncap} capacitors; ports {len(ports)}; deck pins missing in the layout: {missing}; "
      f"floating nodes tied by 1 TOhm: {floating}")
PY
