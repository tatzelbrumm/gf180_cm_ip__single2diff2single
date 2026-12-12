#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Transient DUT models with the load capacitors cap_nmos_06v0 written as their charge (session l2-input-pad, task V).

ngspice (47) stalls in transients on the PDK's capacitance-expression form of cap_nmos_06v0 (sm141064.ngspice:
c = cap_nmos_06v0_corner * L * W * (cvar1 + cvar2 * tanh(cvar3 * V + cvar4)); l2-input-pad ENABLE_DIAG.md,
"MOS-capacitor stall"; l2-output-pad found the same for cap_nmos_06v0_b and wrote its charge form, claude/l2-output-pad
f9467aae, cap_nmos_06v0_bq.spice). The same rewrite here, with the constants of cap_nmos_06v0:
  Q(V) = corner * L * W * (cvar1 * V + cvar2 / cvar3 * ln(cosh(cvar3 * V + cvar4))),   dQ/dV = the PDK's C(V).
ngspice keeps the first .subckt of a name, so the substitute has its own name, cap_nmos_06v0_q; the instances that
call cap_nmos_06v0 (the two 100 um2 output load capacitors of s2d_slot) are renamed. Nothing else changes.

Writes, next to the deck (verification/cace/models/):
  cap_nmos_06v0_q.spice                       the substitute
  gf180mcu_IOPadSingle2Diff_rcxq.spice        = models/..._rcx.spice with the substitute    (--model rcxq)
  gf180mcu_IOPadSingle2Diff_schq.spice        = the schematic s2d_sys, netlisted as run_deck.py --model design
                                                does, with the substitute                     (--model schq)
usage: make_qcap_models.py
"""
import os
import re
import sys
import tempfile

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
REPO = os.path.abspath(os.path.join(MAC, "../.."))
DECKDIR = os.path.join(MAC, "verification/cace")
MODELS = os.path.join(DECKDIR, "models")
sys.path.insert(0, os.path.join(REPO, "scripts/acceptance"))
import run_deck  # noqa: E402

QCAP = """* cap_nmos_06v0_q: the GF180MCU PDK's cap_nmos_06v0 (sm141064.ngspice) written as its charge, for ngspice
* transients (session l2-input-pad, scripts/sim_l2/make_qcap_models.py). Same constants and corner factor:
* d/dV of Q is the PDK's c = cap_nmos_06v0_corner * L * W * (cvar1 + cvar2 * tanh(cvar3 * V + cvar4)).
* Include after the PDK libraries (the moscap_* section defines cap_nmos_06v0_corner).
.subckt cap_nmos_06v0_q 1 2 c_length=l c_width=w dtemp=0
.param cvar1=0.001107
.param cvar2=0.00107
.param cvar3=6.25
.param cvar4=-4.1875
C_moscap 1 2 Q='cap_nmos_06v0_corner*c_length*c_width*(cvar1*v(1,2)+cvar2/cvar3*ln(cosh(cvar3*v(1,2)+cvar4)))'
.ends cap_nmos_06v0_q
"""
INST = re.compile(r"^(X\S*\s.*?\s)cap_nmos_06v0(\s)", re.M)


def subst(txt):
    flat = re.sub(r"\n\+", " ", txt)
    new, n = INST.subn(r"\1cap_nmos_06v0_q\2", flat)
    return new, n


def write(name, body, n, what):
    path = os.path.join(MODELS, f"gf180mcu_IOPadSingle2Diff_{name}.spice")
    with open(path, "w") as f:
        f.write(f"* {what}, with its {n} cap_nmos_06v0 instances calling cap_nmos_06v0_q (make_qcap_models.py)\n"
                "*@include macros/gf180mcu_IOPadSingle2Diff/verification/cace/models/cap_nmos_06v0_q.spice\n")
        f.write(body)
    print(f"wrote {os.path.relpath(path, REPO)}: {n} instances substituted")


def main():
    os.makedirs(MODELS, exist_ok=True)
    open(os.path.join(MODELS, "cap_nmos_06v0_q.spice"), "w").write(QCAP)
    rcx, n = subst(open(os.path.join(MODELS, "gf180mcu_IOPadSingle2Diff_rcx.spice")).read())
    assert n == 2, n
    write("rcxq", rcx, n, "models/gf180mcu_IOPadSingle2Diff_rcx.spice")
    ds = yaml.safe_load(open(os.path.join(DECKDIR, "gf180mcu_IOPadSingle2Diff.yaml")))
    top = open(os.path.join(DECKDIR, "design_top.txt")).read().split()[0]
    with tempfile.TemporaryDirectory() as work:
        src = run_deck.design_netlist(ds, DECKDIR, work, top, ds["name"])
        sch, n = subst(open(src).read())
    assert n == 2, n
    write("schq", sch, n, f"the schematic {top}.sch netlisted as run_deck.py --model design does")


if __name__ == "__main__":
    main()
