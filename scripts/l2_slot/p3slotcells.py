#!/usr/bin/env python3
"""Cell checks of slot_16's own devices (session l2-slot; coordinator 2026-12-03 05:35: keep l2s_pd, l2s_do and
l2s_rbus as accepted with slot_16 on 2 Dec, but put them through the same checks as the other l2s cells).

    l2s_pd    XPDV / XPDR  (vcm / vref pulled to vss_5v0 while en5_b is high)
    l2s_do    XDO0..11     (dig_out0..11 held low, gate vdd_3v3, source vss_3v3)
    l2s_rbus  XRB0..3      (50 kOhm ppolyf_u_1k_6p0 between each analog_bus pin and the slot)

Cells: macros/s16_core/layout/klayout/prims/<cell>.gds at b7ad4fa8 (pinned in p3prims.LOCK). Reference: the devices
of g2-slot's slot_16 sheet (macros/slot_16/netlist/source/slot_16.spice at the checkout given), each sheet net mapped
onto the cell's port, written as SPICE (xschem dialect, netgen) and through the PDK converter as CDL (KLayout); a
cell's layout-only dummies (devices with every terminal on one port) that the sheet does not list are added and listed.
Checks: KLayout DRC (PDK deck), KLayout LVS, negative LVS (the first device's W doubled must fail), Magic DRC +
netgen, lu_check --per-well, render. Outputs under macros/slot_16/cells/<cell>/.

    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3slotcells.py <checkout of claude/g2-slot> [cell ...]
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402
import p3prims as P  # noqa: E402

ROOT = PB.ROOT
OUT = os.path.join(ROOT, "macros", "slot_16", "cells")
SHEET = "macros/slot_16/netlist/source/slot_16.spice"
# cell -> (sheet instances, {sheet net: cell port})
CELLS = {
    "l2s_pd": (["XPDV", "XPDR"], {"vcm": "vcm", "vref": "vref", "en5_b": "en_b", "vss_5v0": "vss"}),
    "l2s_do": ([f"XDO{k}" for k in range(12)],
               dict({f"dig_out{k}": f"do{k}" for k in range(12)}, vdd_3v3="g", vss_3v3="vss")),
    "l2s_rbus": ([f"XRB{k}" for k in range(4)] + ["XRR0", "XRR1", "XRR6", "XRR7"],    # XRR*: on the sheet since 6d458b1e
                 dict({f"analog_bus{k}": f"analog_bus{k}" for k in range(4)}, bus0_i="bus0_i", bus1_i="bus1_i",
                      vcm="vcm", vref="vref", vss_5v0="sub")),
}


def cell_dummies(cell):
    """layout-only dummies of the cell's own netlist: devices whose terminals are all one net (e.g. RR0 sub sub sub)"""
    out = []
    for line in open(P.path(cell, "net")):
        t = line.split()
        if not t or t[0][0] in "*.":
            continue
        nodes = [x for x in t[1:] if "=" not in x][:-1]
        if len(set(nodes)) == 1:
            out.append(t)
    return out


def refs(sheets, cell, d):
    import xs
    subs = xs.read_spice(os.path.join(sheets, SHEET))
    rev = subprocess.run(["git", "-C", sheets, "rev-parse", "--short=8", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    insts, nmap = CELLS[cell]
    ports = P.subckt_ports(cell)
    blk = {"join": {}}
    lines, missing = [], []
    for iname in insts:
        ins = subs["slot_16"]["insts"].get(iname)
        if ins is None:
            if not iname.startswith("XRR"):      # the dummies are optional (sheets before 6d458b1e lack them)
                missing.append(iname)
            continue
        ins = dict(ins, nodes=[nmap[n] for n in ins["nodes"]])
        lines.append(PB.card(blk, subs, iname, ins, "X"))
    assert not missing, (cell, missing)
    on_sheet = {i[1:] for i in insts if i in subs["slot_16"]["insts"]}
    dums = [t for t in cell_dummies(cell) if t[0] not in on_sheet]     # the cell's dummies the sheet does not list
    for t in dums:         # the cell's dummies in the sheet's dialect: same model and size
        m = re.search(r"W=([0-9.]+)u L=([0-9.]+)u", " ".join(t))
        model = [x for x in t[1:] if "=" not in x][-1]
        if "ppolyf" in model:
            lines.append(f"X{t[0]} {' '.join(t[1:4])} {model} r_width={m.group(1)}u r_length={m.group(2)}u")
        else:
            lines.append(f"X{t[0]} {' '.join(t[1:5])} {model} W={m.group(1)}u L={m.group(2)}u nf=1")
    os.makedirs(d, exist_ok=True)
    hdr = (f"* {cell}: reference from g2-slot's slot_16 sheet ({SHEET} at {rev}), instances {', '.join(insts)}, nets "
           f"mapped to the cell's ports; layout-only dummies of the cell added: {', '.join(t[0] for t in dums) or 'none'}"
           f"\n* written by scripts/l2_slot/p3slotcells.py\n")
    sp = os.path.join(d, cell + ".spice")
    with open(sp, "w") as f:
        f.write(hdr + f".subckt {cell} {' '.join(ports)}\n" + "\n".join(lines) + f"\n.ends {cell}\n")
    cdl = os.path.join(d, cell + ".cdl")
    conv = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech",
                        "klayout", "tech", "lvs", "gf180_xschem_klayout_spice_convert.py")
    subprocess.run([sys.executable, conv, "-o", cdl, sp], check=True, capture_output=True)
    txt = open(cdl).read()
    m = re.search(r"^([A-Z]\S+ .*?\bW=)([0-9.e+-]+)(u|e-6)", txt, re.M | re.I)
    neg = os.path.join(d, cell + "_negative.cdl")
    with open(neg, "w") as f:
        f.write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    return dict(spice=sp, cdl=cdl, neg=neg, neg_dev=m.group(1).split()[0], rev=rev, dummies=[t[0] for t in dums])


def check(sheets, cell):
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    sys.path.insert(0, PB.CHECKS)
    import l1_checks
    import relayout_prims as RP
    base = os.path.join(OUT, cell)
    r = refs(sheets, cell, os.path.join(base, "netlist"))
    lay = os.path.join(base, "layout")
    os.makedirs(lay, exist_ok=True)
    gds = os.path.join(lay, cell + ".gds")
    shutil.copy(P.path(cell), gds)
    vd = os.path.join(base, "verification")
    shutil.rmtree(vd, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, cell, os.path.join(vd, "drc"))
    ok, log = l1_checks.lvs(gds, cell, r["cdl"], os.path.join(vd, "lvs"))
    nok, nlog = l1_checks.lvs(gds, cell, r["neg"], os.path.join(vd, "lvs_negative"))
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, cell, r["spice"], os.path.join(vd, "magic"))
    lu = subprocess.run([sys.executable, os.path.join(HERE, "lu_check.py"), "--per-well", gds], capture_output=True,
                        text=True).stdout.strip()
    RP.draw(gds, os.path.join(lay, cell + ".png"))
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    bnd, _ = P.pins(cell)
    res = dict(cell=cell, source=P.LOCK[cell][0], sheets_commit=r["rev"], size=[round(bnd.width(), 2),
               round(bnd.height(), 2)], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log),
               negative=dict(changed=r["neg_dev"], fails=not nok, log=rel(nlog)), magic_drc=mn, netgen=mok,
               magic_report=rel(mrpt), netgen_report=rel(mout), lu_check=lu, dummies_not_on_sheet=r["dummies"])
    with open(os.path.join(vd, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{cell} ({P.LOCK[cell][0]}, {res['size'][0]} x {res['size'][1]} um): KLayout DRC {n} {per or ''}; LVS "
          f"{'match' if ok else 'MISMATCH'}; negative {'fails as expected' if not nok else 'DID NOT FAIL'}; Magic DRC "
          f"{mn}; netgen {'match' if mok else 'MISMATCH'}; dummies not on the sheet: {r['dummies'] or 'none'}",
          flush=True)
    print(lu, flush=True)
    return res


if __name__ == "__main__":
    sheets = sys.argv[1]
    for c in sys.argv[2:] or CELLS:
        check(sheets, c)
