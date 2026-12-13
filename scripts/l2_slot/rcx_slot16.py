#!/usr/bin/env python3
"""Extracted netlists of slot_16 as delivered (task V row 5, session l2-slot): Magic through the container's
sak-pex.sh, from the delivered GDS only (tatzelbrumm/gf180_cm_slot16 main @ 914eea3, final/gds/slot_16.gds, md5
05e0f3ab...; the same bytes as handoff/gf180_cm_slot16/final/gds/slot_16.gds on migration).

  rcx  sak-pex.sh -m 3 (full RC: extract do resistance, extresist; threshold 10 Ohm, minres 1 Ohm, mindelay 1 ps)
       -> macros/slot_16/netlist/rcx/slot_16.spice
  pex  sak-pex.sh -m 2 (C with coupling, no resistance)  -> macros/slot_16/netlist/pex/slot_16.spice

Each file holds a wrapper `.subckt slot_16` with the pins of the slot_16 sheet (macros/slot_16/netlist/source/
slot_16.spice, the order its symbol and the testbenches use) around the extracted subcircuit `slot_16_rcx` /
`slot_16_pex` (the layout's 64 labelled pins). Sheet names map onto the layout labels dig_in<k> -> dig_in[k],
dig_out<k> -> dig_out[k]; layout pins the sheet does not use (dig_in[7..23], clk, reset, vbias, ibias0, ibias1) stay
inside the wrapper (nc_<name>, each 1 TOhm to ground). Each group of nodes that no device terminal and no used pin reaches (unused harness
pins: metal with R and C only) gets one 1 TOhm resistor to ground, so the DC operating point is not singular; it has
no effect on AC / transient results.

    python3 scripts/l2_slot/rcx_slot16.py [<slot_16.gds>]      # default: handoff/gf180_cm_slot16/final/gds/slot_16.gds
    python3 scripts/l2_slot/rcx_slot16.py <slot_16.gds> --source "<repo> @ <commit> <path>"

Without --source the GDS must be the delivered one (md5 check). With --source it is a candidate not yet delivered (e.g.
a slot pass before the owner accepts it); the label goes into the header as its provenance.
"""
import collections
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DELIVERED = ("tatzelbrumm/gf180_cm_slot16", "914eea3", "final/gds/slot_16.gds", "05e0f3abe5aaf78d2e55e12c875e044e")
SHEET = os.path.join(ROOT, "macros", "slot_16", "netlist", "source", "slot_16.spice")
# sheet pins that are one net with another pin in an extraction: vss_3v3 and vss_5v0 meet in the substrate (Magic's C
# extraction makes them one node, named vss_5v0); the wrapper then joins the sheet pin to it by 1 mOhm (not 0 V, so
# a testbench driving both pins does not get a loop of voltage sources)
JOINED = {"vss_3v3": "vss_5v0"}
MODES = {"rcx": (3, "full RC (sak-pex.sh -m 3: extract do resistance, extresist threshold 10 Ohm, minres 1 Ohm, "
                    "mindelay 1 ps; coupling C)"),
         "pex": (2, "C with coupling, no resistance (sak-pex.sh -m 2)")}


def subckt_ports(text, name):
    t = text.replace("\n+", " ")
    m = re.search(rf"^\.subckt\s+{re.escape(name)}\s+(.*)$", t, re.M | re.I)
    return m.group(1).split()


def floating_groups(body, used):
    """groups of nodes joined by resistors that touch no device terminal and no used pin"""
    parent = {}

    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    anchored = set(used) | {"0", "gnd"}
    for line in body.replace("\n+", " ").splitlines():
        if not line or line[0] not in "XMRCDQ":
            continue
        t = line.split()
        nodes = [x for x in t[1:] if "=" not in x]
        if line[0] == "R":
            a, b = nodes[0], nodes[1]
            parent[find(a)] = find(b)
        elif line[0] == "C":
            find(nodes[0]), find(nodes[1])
        else:
            for n in nodes[:-1]:
                anchored.add(n)
                find(n)
    groups = collections.defaultdict(list)
    for n in list(parent):
        groups[find(n)].append(n)
    anch = {find(n) for n in anchored if n in parent}
    return [sorted(g)[0] for r, g in groups.items() if r not in anch]


def wrap(raw, mode, gds, md5, prov):
    text = open(raw).read()
    inner = f"slot_16_{mode}"
    lports = subckt_ports(text, "slot_16")
    sports = subckt_ports(open(SHEET).read(), "slot_16")
    to_lay = lambda p: re.sub(r"^(dig_in|dig_out)(\d+)$", r"\1[\2]", p)  # noqa: E731
    joined = {p: JOINED[p] for p in sports if to_lay(p) not in lports and JOINED.get(p) in lports}
    missing = [p for p in sports if to_lay(p) not in lports and p not in joined]
    assert not missing, ("sheet pins without a layout pin", missing)
    back = {to_lay(p): p for p in sports}
    conn = [back.get(p, "nc_" + re.sub(r"[\[\]]", "_", p).strip("_")) for p in lports]
    body = re.sub(r"^\.subckt\s+slot_16\b", f".subckt {inner}", text, count=1, flags=re.M | re.I)
    body = re.sub(r"^\.ends\s+slot_16\b", f".ends {inner}", body, count=1, flags=re.M | re.I)
    used = [p for p in lports if p in back]
    flo = floating_groups(body.split(f".subckt {inner}", 1)[1], used)
    extra = "".join(f"Rfloat{k} {n} 0 1e12\n" for k, n in enumerate(flo))
    body = re.sub(rf"^\.ends\s+{inner}\b", extra + f".ends {inner}", body, count=1, flags=re.M)
    cnt = collections.Counter(l[0] for l in text.replace("\n+", " ").splitlines() if l and l[0] in "XMRCDQ")
    head = (f"* slot_16, extracted ({mode}): {MODES[mode][1]}\n"
            f"* layout: {prov} (md5 {md5}); extracted from {gds}\n"
            f"* written by scripts/l2_slot/rcx_slot16.py (session l2-slot, task V row 5)\n"
            f"* devices {cnt.get('X', 0) + cnt.get('M', 0)}, resistors {cnt.get('R', 0)}, capacitors {cnt.get('C', 0)}; "
            f"{len(flo)} floating groups tied to 0 by 1 TOhm (Rfloat*)"
            + (f"; {', '.join(f'{p} = {q}' for p, q in joined.items())} (one net in this extraction, the substrate): "
               f"joined in the wrapper by 1 mOhm" if joined else "") + "\n"
            f"* wrapper pins = the slot_16 sheet's pins ({os.path.relpath(SHEET, ROOT)}); layout pins not on the sheet: "
            f"{' '.join(p for p in lports if p not in back)}\n")
    joins = "".join(f"Rjoin_{p} {p} {q} 1e-3\n" for p, q in joined.items())
    joins += "".join(f"R{c} {c} 0 1e12\n" for c in conn if c.startswith("nc_"))      # unused layout pins: 1 TOhm to 0
    wrapper = f".subckt slot_16 {' '.join(sports)}\nX{mode} {' '.join(conn)} {inner}\n{joins}.ends slot_16\n\n"
    return head + wrapper + body, dict(cnt), len(flo)


def main():
    args, src = sys.argv[1:], None
    if "--source" in args:
        i = args.index("--source")
        src, args = args[i + 1], args[:i] + args[i + 2:]
    gds = os.path.abspath(args[0] if args else
                          os.path.join(ROOT, "handoff", "gf180_cm_slot16", "final", "gds", "slot_16.gds"))
    md5 = hashlib.md5(open(gds, "rb").read()).hexdigest()
    if src is None:
        assert md5 == DELIVERED[3], f"{gds}: md5 {md5}, the delivered slot_16.gds is {DELIVERED[3]} (a candidate: --source)"
        prov = f"{DELIVERED[0]} @ {DELIVERED[1]} {DELIVERED[2]}"
    else:
        prov = f"{src} (candidate, not yet delivered)"
    work = tempfile.mkdtemp()
    shutil.copy(gds, os.path.join(work, "slot_16.gds"))    # sak-pex.sh: the file must be named like its top cell
    for mode, (m, _) in MODES.items():
        wd = os.path.join(work, mode)
        r = subprocess.run(["sak-pex.sh", "-m", str(m), "-w", wd, os.path.join(work, "slot_16.gds")],
                           capture_output=True, text=True)
        raw = os.path.join(wd, "slot_16.pex.spice")
        assert r.returncode == 0 and os.path.exists(raw), (mode, r.stdout[-2000:], r.stderr[-2000:])
        out, cnt, nflo = wrap(raw, mode, os.path.relpath(gds, ROOT) if gds.startswith(ROOT) else gds, md5, prov)
        d = os.path.join(ROOT, "macros", "slot_16", "netlist", mode)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "slot_16.spice"), "w").write(out)
        shutil.copy(os.path.join(wd, "slot_16.pex.log"), os.path.join(d, "slot_16.extract.log"))
        print(f"{mode}: {cnt}; floating groups {nflo} -> macros/slot_16/netlist/{mode}/slot_16.spice")
    shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
