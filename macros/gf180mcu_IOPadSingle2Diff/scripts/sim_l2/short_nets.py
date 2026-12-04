#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Which extracted wiring resistors cause the rcx view's output common-mode shift (session l2-input-pad, task V).

Operating point of the deck's DC bench at case S01 (typical / typical R / 27 C, DVDD = VDD = 3.3 V, v_ref 1.2 V,
v_cm 1.12 V, u = 0, enabled, ideal 5 uA; the sources of templates/src/head_s2d.inc) on the rcx DUT model. For each net
of the slot part (rcx_s2d_slot), its extracted resistors are set to 1 mOhm in turn and the output common-mode error
(outp + outn)/2 - vcm and the differential output are printed; then all of them at once. Also prints the load devices'
supply drop: the largest voltage between the DVDD port and the vdd sub-node of any slot-part device.

usage: short_nets.py [model, default verification/cace/models/gf180mcu_IOPadSingle2Diff_rcx.spice]
"""
import collections
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
REPO = os.path.abspath(os.path.join(MAC, "../.."))
sys.path.insert(0, os.path.join(REPO, "scripts/acceptance"))
import run_deck  # noqa: E402

PDK = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech/ngspice")
TB = f"""* S01 operating point (short_nets.py)
.include {PDK}/design.ngspice
.lib {PDK}/sm141064.ngspice typical
.lib {PDK}/sm141064.ngspice res_typical
.lib {PDK}/sm141064.ngspice moscap_typical
.lib {PDK}/sm141064.ngspice diode_typical
.include {REPO}/scripts/acceptance/iref_source.spice
.temp 27
VDVDD dvdd 0 dc 3.3
VDVSS dvss 0 dc 0
VVDD vdd3 0 dc 3.3
Vslot vslot 0 dc 3.3
Xir iref vslot 0 acc_iref sel=0 i0=5e-6 on=1
Ven en 0 dc 3.3
Venb enb 0 dc 0
Vref vref 0 dc 1.2
Vcm vcm 0 dc 1.12
Rsrc vref pad 50
XDUT dvdd dvss vdd3 0 pad outp outn vcm vref iref en enb gf180mcu_IOPadSingle2Diff
.include DUTFILE
.control
op
set width=250
print all
.endc
.end
"""


def op(dut, work, tag):
    d = os.path.join(work, f"dut_{tag}.spice")
    open(d, "w").write(dut)
    t = os.path.join(work, f"op_{tag}.spice")
    open(t, "w").write(TB.replace("DUTFILE", d))
    out = subprocess.run(["ngspice", "--batch", t], capture_output=True, text=True, cwd=work).stdout
    v = {}
    for k, x in re.findall(r"^(\S+) = (\S+)", out, re.M):
        try:
            v[k.lower()] = float(x)
        except ValueError:
            pass
    return v


def cm(v):
    return ((v["outp"] + v["outn"]) / 2 - v["vcm"]) * 1e3, (v["outp"] - v["outn"]) * 1e3


def main():
    model = sys.argv[1] if len(sys.argv) > 1 else os.path.join(MAC, "verification/cace/models/gf180mcu_IOPadSingle2Diff_rcx.spice")
    flat = run_deck.expand(model).replace("\n+", " ")
    m = re.search(r"^\.subckt\s+s2d_slotpart_rcx\s.*$", flat, re.M)
    start, end = m.end(), flat.index(".ends", m.end())
    body = flat[start:end]
    nets = collections.Counter(l.split()[1].split(".")[0] for l in body.splitlines() if l.startswith("R"))

    def variant(pred):
        out = []
        for l in body.splitlines():
            if l.startswith("R") and pred(l):
                p = l.split()
                p[3] = "1m"
                l = " ".join(p)
            out.append(l)
        return flat[:start] + "\n".join(out) + "\n" + flat[end:]

    with tempfile.TemporaryDirectory() as work:
        v = op(flat, work, "base")
        print(f"model {os.path.relpath(model, REPO)}, case S01")
        print("as extracted:            CM error %8.3f mV, outp - outn %8.4f mV" % cm(v))
        drops = []
        for l in body.splitlines():
            if l[:1] == "X":
                for n in [x for x in l.split()[1:] if "=" not in x][:-1]:
                    if n.startswith("vdd.") and f"xdut.xslot.xrcx.{n}".lower() in v:
                        drops.append(((v["dvdd"] - v[f"xdut.xslot.xrcx.{n}".lower()]) * 1e3, l.split()[0]))
        if drops:
            d, dev = max(drops)
            print(f"largest supply drop of a slot device: {d:.3f} mV ({dev}) below the DVDD port")
        print("all slot resistors 1 mOhm: CM error %8.3f mV, outp - outn %8.4f mV" % cm(op(variant(lambda l: True), work, "all")))
        for net, n in nets.most_common():
            r = cm(op(variant(lambda l, net=net: l.split()[1].split(".")[0] == net), work, net))
            print(f"only {net:14s} ({n:3d} R) 1 mOhm: CM error {r[0]:8.3f} mV, outp - outn {r[1]:8.4f} mV")


if __name__ == "__main__":
    main()
