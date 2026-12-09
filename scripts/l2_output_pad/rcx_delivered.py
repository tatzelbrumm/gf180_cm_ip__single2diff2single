#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Extracted (rcx) netlists of the output pad as DELIVERED (task V, row 3; docs/launch/V_gaps_TASK.md):

  pad part  pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.gds.gz of the package
  d2s_slot  the cell d2s_slot inside final/gds/slot_16.gds of the package (cut out with its tree; it has no subcells)

The package is tatzelbrumm/gf180_cm_slot16 main @ 914eea3 (the same bytes are in handoff/gf180_cm_slot16/ on
migration). Each input's md5 is checked against the delivered value before anything is extracted.

Extraction: sak-pex.sh -m 3 (Magic, flat, full RC: extresist threshold 10 Ohm, minres 1 Ohm, mindelay 1 ps;
ext2spice cthresh 0.01 fF), the project's magic-pex default (macros/glue/common.mk EXT_MODE 3). The date line that
sak-pex.sh writes is replaced by a fixed header (the netlists are then reproducible byte for byte).

Outputs in macros/gf180mcu_IOPadDiff2Single/netlist/rcx/:
  gf180mcu_IOPadDiff2Single.pex.spice   pad part, subckt gf180mcu_IOPadDiff2Single
  d2s_slot.pex.spice                    d2s_slot, subckt d2s_slot
  d2s_sys_rcx.spice                     both joined as d2s_sys, the deck's pins (DVDD DVSS VDD VSS pad vinp vinn vref
                                        iref en_3v3 en_3v3_b): slot vdd = DVDD, vss = DVSS, vdd3 = VDD, the seven
                                        crossing nets by name (as lvs_split.py sys)
  MANIFEST.md                           inputs with md5, settings, device counts

    export PDK_ROOT=/foss/pdks PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/rcx_delivered.py <checkout of gf180_cm_slot16 @ 914eea3 | handoff/gf180_cm_slot16>
"""
import collections
import gzip
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "netlist", "rcx")
PKG_COMMIT = "914eea3"
SLOT_GDS = ("final/gds/slot_16.gds", "05e0f3abe5aaf78d2e55e12c875e044e")
PAD_GDS = ("pads/gf180mcu_IOPadDiff2Single/gf180mcu_IOPadDiff2Single.gds.gz", "220df963cc2a4f4bbe109421f22c3f6a")
PEX = ["sak-pex.sh", "-m", "3", "-t", "10000", "-r", "1000", "-y", "1"]
PEXC = ["sak-pex.sh", "-m", "2"]          # C-coupled, no wire resistance: keeps DVSS and VSS apart (see MANIFEST)
SYS_PINS = "DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b"
SLOT_MAP = {"vdd": "DVDD", "vss": "DVSS", "vdd3": "VDD"}


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def ports(text, name):
    t = text.replace("\n+", " ")
    m = re.search(r"^\.subckt\s+%s\s+(.*)$" % re.escape(name), t, re.M)
    return m.group(1).split()


def counts(text):
    c = collections.Counter()
    for line in text.replace("\n+", " ").splitlines():
        if line[:1] in "XxDd":
            words = [w for w in line.split() if "=" not in w]
            if len(words) > 2:
                c[words[-1]] += 1
        elif line[:1] in "Rr":
            c["R (parasitic)"] += 1
        elif line[:1] in "Cc":
            c["C (parasitic)"] += 1
    return c


def extract(gds, cell, work, header, cmd=PEX):
    subprocess.run(cmd + ["-w", work, gds], cwd=os.path.dirname(gds), check=True, stdout=subprocess.DEVNULL)
    txt = open(os.path.join(work, cell + ".pex.spice")).read()
    lines = txt.splitlines(keepends=True)
    assert lines[0].startswith("* PEX produced on"), lines[0]
    return header + "".join(lines[1:])


def main():
    pkg = os.path.abspath(sys.argv[1])
    os.makedirs(OUT, exist_ok=True)
    slot_src, pad_src = os.path.join(pkg, SLOT_GDS[0]), os.path.join(pkg, PAD_GDS[0])
    for p, want in ((slot_src, SLOT_GDS[1]), (pad_src, PAD_GDS[1])):
        got = md5(p)
        if got != want:
            sys.exit(f"{p}: md5 {got}, the delivered file has {want}")
    with tempfile.TemporaryDirectory() as w:
        # inputs named like their top cells (sak-pex.sh needs that)
        pad = os.path.join(w, "gf180mcu_IOPadDiff2Single.gds")
        open(pad, "wb").write(gzip.decompress(open(pad_src, "rb").read()))
        ly = db.Layout()
        ly.read(slot_src)
        sub = db.Layout()
        sub.dbu = ly.dbu
        sub.create_cell("d2s_slot").copy_tree(ly.cell("d2s_slot"))
        slot = os.path.join(w, "d2s_slot.gds")
        opt = db.SaveLayoutOptions()
        opt.gds2_write_timestamps = False
        sub.write(slot, opt)
        cmd = " ".join(PEX)
        hdr = lambda what: (f"* {what} -- extracted (full RC) by scripts/l2_output_pad/rcx_delivered.py with "  # noqa: E731
                            f"'{cmd}' (Magic, flat; extresist threshold 10 Ohm, minres 1 Ohm, mindelay 1 ps)\n")
        pad_txt = extract(pad, "gf180mcu_IOPadDiff2Single", os.path.join(w, "pad"),
                          hdr(f"pad part from {PAD_GDS[0]} (md5 {PAD_GDS[1]}, gunzipped md5 {md5(pad)}) of "
                              f"gf180_cm_slot16 @ {PKG_COMMIT}"))
        slot_txt = extract(slot, "d2s_slot", os.path.join(w, "slot"),
                           hdr(f"d2s_slot cut from {SLOT_GDS[0]} (md5 {SLOT_GDS[1]}) of gf180_cm_slot16 @ "
                               f"{PKG_COMMIT}; the cut cell's md5 {md5(slot)}"))
        hdrc = lambda what: (f"* {what} -- extracted (C-coupled, no wire resistance) by "  # noqa: E731
                             f"scripts/l2_output_pad/rcx_delivered.py with '{' '.join(PEXC)}' (Magic, flat)\n")
        padc_txt = extract(pad, "gf180mcu_IOPadDiff2Single", os.path.join(w, "padc"),
                           hdrc(f"pad part from {PAD_GDS[0]} (md5 {PAD_GDS[1]}) of gf180_cm_slot16 @ {PKG_COMMIT}"),
                           PEXC)
        slotc_txt = extract(slot, "d2s_slot", os.path.join(w, "slotc"),
                            hdrc(f"d2s_slot cut from {SLOT_GDS[0]} (md5 {SLOT_GDS[1]}) of gf180_cm_slot16 @ "
                                 f"{PKG_COMMIT}"), PEXC)
        cut_md5, pad_raw_md5 = md5(slot), md5(pad)
    open(os.path.join(OUT, "gf180mcu_IOPadDiff2Single.pex.spice"), "w").write(pad_txt)
    open(os.path.join(OUT, "d2s_slot.pex.spice"), "w").write(slot_txt)
    open(os.path.join(OUT, "gf180mcu_IOPadDiff2Single.pexc.spice"), "w").write(padc_txt)
    open(os.path.join(OUT, "d2s_slot.pexc.spice"), "w").write(slotc_txt)
    pp, sp = ports(pad_txt, "gf180mcu_IOPadDiff2Single"), ports(slot_txt, "d2s_slot")
    sysd = ("* d2s_sys of the delivered pad part and d2s_slot, both extracted with full RC (rcx_delivered.py).\n"
            "* Pins as the acceptance deck: slot vdd = DVDD, vss = DVSS, vdd3 = VDD; the crossing nets by name.\n"
            ".include gf180mcu_IOPadDiff2Single.pex.spice\n.include d2s_slot.pex.spice\n"
            f".subckt d2s_sys {SYS_PINS}\n"
            f"Xpad {' '.join(pp)} gf180mcu_IOPadDiff2Single\n"
            f"Xslot {' '.join(SLOT_MAP.get(p, p) for p in sp)} d2s_slot\n.ends d2s_sys\n")
    open(os.path.join(OUT, "d2s_sys_rcx.spice"), "w").write(sysd)
    open(os.path.join(OUT, "d2s_sys_pexc.spice"), "w").write(
        sysd.replace("full RC", "C-coupled, no wire resistance").replace(".pex.spice", ".pexc.spice"))
    cp, cs = counts(pad_txt), counts(slot_txt)
    man = ["# Extracted netlists of the delivered output pad (task V, row 3)", "",
           "Made by `python3 scripts/l2_output_pad/rcx_delivered.py <package>`; see its header.", "",
           "| input | file in gf180_cm_slot16 @ " + PKG_COMMIT + " | md5 |", "| --- | --- | --- |",
           f"| slot | `{SLOT_GDS[0]}` | `{SLOT_GDS[1]}` |",
           f"| d2s_slot (cut from it, no timestamps) | cell `d2s_slot` | `{cut_md5}` |",
           f"| pad part | `{PAD_GDS[0]}` | `{PAD_GDS[1]}` (gunzipped `{pad_raw_md5}`) |", "",
           f"Extraction: `{' '.join(PEX)}` (Magic full RC, flat): `*.pex.spice`, `d2s_sys_rcx.spice`. Also "
           f"`{' '.join(PEXC)}` (C-coupled, no wire resistance, flat): `*.pexc.spice`, `d2s_sys_pexc.spice`.", "",
           "**DVSS and VSS of the pad part are one net in the full-RC netlist.** Magic's `extract do resistance` "
           "ignores the ISOSUB marker (23/5) that keeps the substrate under the pad part's DVSS devices apart from the "
           "VSS substrate (bisected: `extract do unique` alone keeps the ON sources on DVSS, `extract do resistance` "
           "with or without extresist puts them on VSS). Silicon has one p-substrate under both; the marker is an LVS "
           "device. Effect on the acceptance deck: none. Every bench holds DVSS at 0 V (VDVSS) and VSS on node 0, and "
           "no measure reads the DVSS current. Use the C-coupled `*.pexc.spice` (DVSS and VSS apart, all devices as in "
           "LVS, coupling C but no wire R) where the two grounds must be distinct (e.g. ESD between DVSS and VSS).", "",
           f"Ports: `gf180mcu_IOPadDiff2Single {' '.join(pp)}`; `d2s_slot {' '.join(sp)}`; "
           f"`d2s_sys {SYS_PINS}`.", "", "| element | pad part | d2s_slot |", "| --- | --- | --- |"]
    for k in sorted(set(cp) | set(cs)):
        man.append(f"| {k} | {cp.get(k, 0)} | {cs.get(k, 0)} |")
    open(os.path.join(OUT, "MANIFEST.md"), "w").write("\n".join(man) + "\n")
    print("\n".join(man))


if __name__ == "__main__":
    main()
