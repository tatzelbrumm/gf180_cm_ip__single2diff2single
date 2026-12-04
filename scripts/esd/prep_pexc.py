#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Copy an extracted (C-only) pad netlist into an ESD deck's netlist_esd/pexc/ folder, for the deck's view = pexc.

Two mechanical changes, nothing else:
  1. net names: the characters / # . [ ] in node names become _ (ngspice vector expressions cannot address names
     such as a_2904_14924# or .../comp018green_esd_cdm_0.IP_IN; the ESD evaluation needs every node). The mapping
     must stay one-to-one; the script stops if two names would collide.
  2. if the extracted subcircuit <dut>'s ports are not in the DUT symbol's order, it is renamed <dut>_pexc and a
     wrapper <dut> with the symbol's port order instantiates it.
Device lines, values and parameters are unchanged.

usage: prep_pexc.py <source.spice> "<provenance text>" <dut> "<port order of the symbol>" <out.spice>
"""
import hashlib
import re
import sys

BAD = re.compile(r"[/#.\[\]]")


def clean(n):
    return BAD.sub("_", n)


def main():
    src, prov, dut, order, out = sys.argv[1:6]
    order = order.split()
    raw = open(src).read()
    md5 = hashlib.md5(raw.encode()).hexdigest()
    # join continuation lines
    lines = []
    for ln in raw.splitlines():
        if ln.startswith("+") and lines:
            lines[-1] += " " + ln[1:].strip()
        else:
            lines.append(ln)
    mapping = {}

    def node(n):
        c = clean(n)
        if c != n:
            if mapping.get(c, n) != n:
                sys.exit(f"name collision: {n} and {mapping[c]} -> {c}")
            mapping[c] = n
        return c

    allnames = set()
    outl = []
    dut_ports = None
    for ln in lines:
        t = ln.split()
        if not t or ln.lstrip().startswith("*"):
            outl.append(ln)
            continue
        k = t[0].lower()
        if k == ".subckt":
            ports = [node(x) for x in t[2:] if "=" not in x]
            params = [x for x in t[2:] if "=" in x]
            if t[1] == dut:
                dut_ports = ports
            outl.append(" ".join([t[0], t[1]] + ports + params))
        elif k[0] in "xdcrlm" and not k.startswith("."):
            pos = [x for x in t[1:] if "=" not in x]
            prm = [x for x in t[1:] if "=" in x]
            nn = {"x": len(pos) - 1, "d": 2, "c": 2, "r": 2, "l": 2, "m": 4}[k[0]]
            nodes = [node(x) for x in pos[:nn]]
            allnames.update(nodes)
            outl.append(" ".join([t[0]] + nodes + pos[nn:] + prm))
        else:
            outl.append(ln)
    clash = [c for c, o in mapping.items() if c in allnames and c != clean(o)]
    if clash:
        sys.exit(f"renamed names collide with existing nets: {clash[:5]}")
    body = "\n".join(outl)
    wrap = ""
    if dut_ports is None:
        sys.exit(f"no .subckt {dut} in {src}")
    if [p.lower() for p in dut_ports] != [p.lower() for p in order]:
        body = re.sub(rf"^\.subckt {re.escape(dut)} ", f".subckt {dut}_pexc ", body, count=1, flags=re.M)
        body = re.sub(rf"^\.ends {re.escape(dut)}\s*$", f".ends {dut}_pexc", body, flags=re.M)
        wrap = (f"\n* wrapper in the DUT symbol's port order\n.subckt {dut} {' '.join(order)}\n"
                f"Xpexc {' '.join(dut_ports)} {dut}_pexc\n.ends {dut}\n")
    hdr = (f"* ESD deck view 'pexc' of {dut} (scripts/esd/prep_pexc.py)\n* source: {prov}, md5 {md5}\n"
           f"* changes: {len(mapping)} net names with / # . [ ] renamed (those characters -> _); "
           f"{'wrapped to the symbol port order' if wrap else 'port order unchanged'}; devices unchanged\n")
    open(out, "w").write(hdr + body + "\n" + wrap)
    print(f"{out}: {len(mapping)} nets renamed, {'wrapped' if wrap else 'no wrapper'}, source md5 {md5}")


if __name__ == "__main__":
    main()
