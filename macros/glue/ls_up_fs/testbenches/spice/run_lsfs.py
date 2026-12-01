#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""ls_up_fs: fail-safe and function over vddh 3.0 / 3.3 / 5.0 / 5.5 V, all corners and temperatures.
Argument `source` uses netlist/source/ls_up_fs.spice (default: the xschem netlist netlist/schematic/ls_up_fs_magic.spice);
`nocap` runs the source netlist without the capacitor XCX (the comparison that justifies it)."""
import os, sys, re
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "../../../scripts"))
from tb_lsfs import run_all
cell = os.path.join(here, "../..")
mode = sys.argv[1] if len(sys.argv) > 1 else "schematic"
T = ("Port of IHP ls_up_fs to 6 V devices: XN1 nfet_06v0 1/1 um, leaker 10 x pfet_06v0 0.5/20 um in series, XPF "
     "pfet_06v0 0.5/5 um, XCX pfet_06v0 4/4 um as a capacitor from x to vddh, inverters pfet_06v0 2/1 um + nfet_06v0 1/1 um.")
if mode == "nocap":
    src = open(os.path.join(cell, "netlist/source/ls_up_fs.spice")).read()
    os.makedirs(os.path.join(here, "runs"), exist_ok=True)
    net = os.path.join(here, "runs", "ls_up_fs_nocap.spice")
    open(net, "w").write(re.sub(r"^XCX .*$", "* XCX removed for this comparison", src, flags=re.M))
    run_all("ls_up_fs", net, "ls_up_fs_nocap", T + " **Without XCX** (comparison).", do_function=False)
elif mode == "source":
    run_all("ls_up_fs", os.path.abspath(os.path.join(cell, "netlist/source/ls_up_fs.spice")), "ls_up_fs_source", T)
else:
    run_all("ls_up_fs", os.path.abspath(os.path.join(cell, "netlist/schematic/ls_up_fs_magic.spice")), "ls_up_fs", T)
