# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Compare a reference subcircuit (netlist/schematic/<cell>.spice) with the KLayout-Python extraction of a pad GDS
(scripts/kl_extract_pad.py, one device per gate finger). Name-based: every net of these cells carries a label.

This is an interim layout-versus-schematic by KLayout's extraction engine with a hand-written device recogniser, not
the PDK deck and not Magic/netgen. Net aliases joined in the layout are reported, then mapped:
  "DVSS,VSS" -> DVSS (VSS straps tap the substrate), "IP_IN,ana" -> ana (IP_IN is the library's own label).

usage: python3 -I compare_kl_extraction.py <pad.gds[.gz]> <gds top cell> <ref.spice>    exit 0 = match
"""
import gzip
import os
import re
import shutil
import sys
import tempfile
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kl_extract_pad  # noqa: E402
from check_sch import parse_spice  # noqa: E402

ALIAS = {"DVSS,VSS": "DVSS", "IP_IN,ana": "ana"}
CLS = {"nfet": "nfet_06v0_dss", "pfet": "pfet_06v0_dss"}


def um(v):
    v = v.strip("'")
    m = re.match(r"([-\d.e]+)([pu]?)", v)
    x = float(m.group(1))
    return round(x * 1e6, 3) if "e" in m.group(1) and not m.group(2) else round(x, 3)


def ref_keys(spice):
    sub, devs = parse_spice(spice)
    keys = Counter()
    for name, d in devs.items():
        m, n, p = d["model"], d["nets"], d["params"]
        if m.endswith("dss"):
            keys[(m, tuple(sorted((n[0], n[2]))), n[1], n[3], um(p["W"]), um(p["L"]))] += 1
        elif m == "ppolyf_u":
            keys[(m, tuple(sorted((n[0], n[1]))), n[2], um(p["r_width"]), um(p["r_length"]))] += 1
        else:
            a = re.findall(r"[\d.]+", p["area"])
            keys[(m, n[0], n[1], round(float(a[0]) * float(a[1]), 3))] += 1
    return sub, keys


def lay_keys(gds, top):
    tmp = None
    if gds.endswith(".gz"):
        tmp = tempfile.mkdtemp()
        g = os.path.join(tmp, "pad.gds")
        with gzip.open(gds, "rb") as fi, open(g, "wb") as fo:
            shutil.copyfileobj(fi, fo)
        gds = g
    l2n, nl, ly, c, R = kl_extract_pad.extract(gds, top, combine=False)
    if tmp:
        shutil.rmtree(tmp)
    circ = nl.circuit_by_name(top)
    joined = set()

    def net(d, t):
        n = d.net_for_terminal(d.device_class().terminal_id(t))
        nm = n.expanded_name() if n else "?"
        if "," in nm:
            joined.add(nm)
        return ALIAS.get(nm, nm)

    keys = Counter()
    for d in circ.each_device():
        cl = d.device_class().name
        par = lambda k: round(d.parameter(d.device_class().parameter_id(k)), 3)  # noqa: E731
        if cl in CLS:
            keys[(CLS[cl], tuple(sorted((net(d, "S"), net(d, "D")))), net(d, "G"), net(d, "B"), par("W"), par("L"))] += 1
        elif cl == "ppolyf_u":
            keys[(cl, tuple(sorted((net(d, "A"), net(d, "B")))), net(d, "W"), par("W"), par("L"))] += 1
        else:
            keys[(cl, net(d, "A"), net(d, "C"), par("A"))] += 1
    pins = sorted({n.expanded_name() for n in circ.each_net() if n.expanded_name() and not n.expanded_name().startswith("$")})
    texts = set()
    it = c.begin_shapes_rec(ly.layer(36, 10))
    for li in ly.layer_indexes():
        it = c.begin_shapes_rec(li)
        while not it.at_end():
            if it.shape().is_text():
                texts.add(it.shape().text_string)
            it.next()
    return keys, joined, pins, texts


def main(gds, top, spice):
    sub, rk = ref_keys(spice)
    lk, joined, names, texts = lay_keys(gds, top)
    print(f"layout {os.path.basename(gds)} ({top}): {sum(lk.values())} devices; reference {os.path.basename(spice)}: "
          f"{sum(rk.values())} devices")
    print(f"  named nets in layout: {names}")
    print(f"  nets joined in layout (mapped by ALIAS): {sorted(joined)}")
    used = {n for d in parse_spice(spice)[1].values() for n in d["nets"]}
    idle = [p for p in sub if p not in used]
    missing = [p for p in sub if p in used and p not in {ALIAS.get(n, n) for n in names}]
    ok = True
    print(f"  ports with no device (checked as labels in the GDS): {idle}: "
          f"{'labels present' if all(p in texts for p in idle) else 'MISSING ' + str([p for p in idle if p not in texts])}")
    if not all(p in texts for p in idle):
        ok = False
    if missing:
        print(f"  reference ports without a labelled layout net: {missing}")
        ok = False
    for k in sorted(set(rk) | set(lk), key=str):
        if rk[k] != lk[k]:
            ok = False
            print(f"  MISMATCH {k}: reference {rk[k]}, layout {lk[k]}")
    print("  RESULT: " + ("MATCH (device by device, by net name, W/L/area)" if ok else "DIFFERENCES"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
