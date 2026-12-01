# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Checks of one generated primitive with the PDK's KLayout decks (session l1-pmos-arrays).

drc(gds, cell, outdir)      sak-drc.sh -k -l macro (the PDK deck gf180mcu.drc, all rules but density and antenna);
                            returns (violation count, {rule: count}, report path)
lvs(gds, cell, cdl, outdir) the PDK deck gf180mcu.lvs, called as sak-lvs.sh calls it, but with check_ports=true
                            (every reference port must be a labelled layout net of that name; with false, a swapped
                            pair of labels still matches) and combine=true (fingers merged into one device on both
                            sides, so that an nf>1 reference device compares); returns (match, log path)
lvs_negative(...)           swaps two pin labels in a copy of the layout and checks that LVS then fails

The cell's file name must be <cell>.gds (the DRC deck takes the top cell from the file name).
"""
import os
import re
import shutil
import subprocess

import klayout.db as kdb
import klayout.rdb as rdb

PDK = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), "gf180mcuD")
LVS_DECK = os.path.join(PDK, "libs.tech/klayout/tech/lvs/gf180mcu.lvs")


def drc(gds, cell, outdir):
    gds = os.path.abspath(gds)
    outdir = os.path.abspath(outdir)
    os.makedirs(outdir, exist_ok=True)
    env = dict(os.environ, USER=os.environ.get("USER", "root") or "root")
    subprocess.run(["sak-drc.sh", "-d", "-k", "-l", "macro", "-w", outdir, gds], env=env,
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
    rep = os.path.join(outdir, f"{cell}.klayout.drc", f"{cell}.lyrdb")
    if not os.path.exists(rep):
        return None, {}, rep
    db = rdb.ReportDatabase("")
    db.load(rep)
    per = {c.name(): c.num_items() for c in db.each_category() if c.num_items() > 0}
    return sum(per.values()), per, rep


def lvs(gds, cell, cdl, outdir, check_ports=True, combine=True):
    gds, cdl, outdir = os.path.abspath(gds), os.path.abspath(cdl), os.path.abspath(outdir)
    os.makedirs(outdir, exist_ok=True)
    log = os.path.join(outdir, f"{cell}.lvs.log")
    cmd = ["klayout", "-b", "-r", LVS_DECK, "-rd", f"input={gds}", "-rd", f"topcell={cell}", "-rd", f"schematic={cdl}",
           "-rd", f"report={outdir}/{cell}.lvsdb", "-rd", f"target_netlist={outdir}/{cell}_extracted.cir",
           "-rd", "run_mode=deep", "-rd", "metal_top=11K", "-rd", "mim_option=B", "-rd", "metal_level=5LM",
           "-rd", "poly_res=1k", "-rd", "mim_cap=2", "-rd", "spice_net_names=true", "-rd", "spice_comments=false",
           "-rd", f"check_ports={'true' if check_ports else 'false'}", "-rd", f"combine={'true' if combine else 'false'}"]
    env = dict(os.environ, USER=os.environ.get("USER", "root") or "root")
    with open(log, "w") as f:
        subprocess.run(cmd, env=env, stdout=f, stderr=subprocess.STDOUT, check=False, cwd=outdir)
    txt = open(log).read()
    ok = "Congratulations! Netlists match." in txt and "Netlists don't match" not in txt
    return ok, log


def lvs_negative(gds, cell, cdl, outdir, a, b):
    """Swap the pin labels a and b in a copy of the layout; LVS must then fail. Returns (failed_as_expected, log)."""
    os.makedirs(outdir, exist_ok=True)
    ly = kdb.Layout()
    ly.read(gds)
    top = ly.cell(cell)
    n = 0
    for li in ly.layer_indexes():
        for s in top.shapes(li).each():
            if s.is_text() and s.text_string in (a, b):
                s.text_string = b if s.text_string == a else a
                n += 1
    wrong = os.path.join(os.path.abspath(outdir), f"{cell}.gds")
    ly.write(wrong)
    ok, log = lvs(wrong, cell, cdl, outdir)
    return (not ok) and n >= 2, log


def summary_line(name, drc_n, drc_per, lvs_ok, neg_ok):
    d = "clean" if drc_n == 0 else (f"{drc_n} violations {drc_per}" if drc_n is not None else "no report")
    return f"{name}: DRC {d}; LVS {'match' if lvs_ok else 'MISMATCH'}; negative LVS test {'fails as expected' if neg_ok else 'DID NOT FAIL'}"


def magic_netgen(gds, cell, spice, outdir):
    """Secondary path (docs/migration/g1-klayout-flow/FLOW.md section 4): Magic DRC and Magic extraction + netgen LVS,
    as sak-drc.sh -m / sak-lvs.sh run them. Returns (magic DRC count or None, netgen match, report paths)."""
    gds, spice, outdir = os.path.abspath(gds), os.path.abspath(spice), os.path.abspath(outdir)
    os.makedirs(outdir, exist_ok=True)
    env = dict(os.environ, USER=os.environ.get("USER", "root") or "root")
    subprocess.run(["sak-drc.sh", "-m", "-f", "*", "-w", outdir, gds], env=env, stdout=subprocess.PIPE,
                   stderr=subprocess.STDOUT, check=False)
    rpt = os.path.join(outdir, f"{cell}.magic.drc", f"{cell}.magic.drc.rpt")
    count = None
    if os.path.exists(rpt):
        m = re.search(r"COUNT:\s*(\d+)", open(rpt).read())
        count = int(m.group(1)) if m else None
    r = subprocess.run(["sak-lvs.sh", "-w", outdir, "-s", spice, "-l", gds, "-c", cell], env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False, text=True)
    out = os.path.join(outdir, f"{cell}.magic.lvs", f"{cell}.lvs.out")
    txt = open(out).read() if os.path.exists(out) else ""
    ok = "Circuits match uniquely" in txt and "Magic+Netgen LVS is OK" in r.stdout
    return count, ok, rpt, out
