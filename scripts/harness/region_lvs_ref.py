#!/usr/bin/env python3
"""region_lvs_ref.py <out.spice>: LVS reference of slot 16 and its two pads as placed (the region of
interface_drc_assemble.py, top cell slot16_interface, no ports), from the schematic side (session h-harness).

- Connections: the project top netlist/source/gf180_cm_ip__single2diff2single.spice (instances XS, XP0, XP1).
- slot_16: macros/slot_16/netlist/lvs/slot_16.spice, l2-slot's slot-level LVS reference from g2-slot's sheet. It is
  the sheet with the nets its layout joins (listed in its comment "joined nets: {...}"); XS is connected by port name
  through that map, from the schematic port list of macros/slot_16/netlist/source/slot_16.spice. Where two top nets
  map to one slot port (vss_3v3 and vss_5v0 -> vss_5v0), the reference joins them and says so.
- Pads: the package's spice (handoff/gf180_cm_slot16/pads/<pad>/<pad>.spice: cut from the pads' LVS netlists, harness
  port order). In this region the pads are not on the pad ring, so each pad's DVDD DVSS VDD VSS are its own nets
  (p0_* for XP0, p1_* for XP1); the ring connection is checked by the harness's pad-frame LVS, not here. Exception:
  each pad's VSS sits on the p-substrate (its taps), as does the slot's ground (vss_5v0, with vss_3v3 joined); the
  extraction sees one substrate net, so the reference joins p0_VSS and p1_VSS to the slot ground and says so.
Negative test: REGION_LVS_SWAP=<net a>,<net b> swaps two nets on the pad instances only (e.g. the input pad's x and y),
which the LVS must then reject.
"""
import ast, os, re, sys

TOP = "netlist/source/gf180_cm_ip__single2diff2single.spice"
SLOT_SRC = "macros/slot_16/netlist/source/slot_16.spice"
SLOT_LVS = "macros/slot_16/netlist/lvs/slot_16.spice"
PADS = {"XP0": "gf180mcu_IOPadSingle2Diff", "XP1": "gf180mcu_IOPadDiff2Single"}


def joined(path):
    return re.sub(r"\n\+", " ", open(path).read())


def ports(text, cell):
    m = re.search(rf"^\.subckt\s+{re.escape(cell)}\s+(.*)$", text, re.M | re.I)
    return m.group(1).split()


def main():
    out = sys.argv[1]
    top = joined(TOP)
    inst = {l.split()[0]: l.split()[1:] for l in top.splitlines() if re.match(r"^X(S|P0|P1)\s", l)}
    xs = inst["XS"][:-1]
    sch_ports = ports(joined(SLOT_SRC), "slot_16")
    assert len(sch_ports) == len(xs), (len(sch_ports), len(xs))
    lvs_text = open(SLOT_LVS).read()
    jm = re.search(r"joined nets: (\{.*?\})", lvs_text)
    join = ast.literal_eval(jm.group(1)) if jm else {}
    lvs_ports = ports(re.sub(r"\n\+", " ", lvs_text), "slot_16")
    # union of top nets that land on the same slot port
    parent = {}
    def find(n):
        while parent.get(n, n) != n:
            n = parent[n]
        return n
    by_port, notes = {}, []
    for q, net in zip(sch_ports, xs):
        p = join.get(q, q)
        if p in by_port and find(by_port[p]) != find(net):
            parent[find(net)] = find(by_port[p])
            notes.append(f"top nets {by_port[p]} and {net} joined (slot port {p}: {q} -> {p} in the slot's LVS reference)")
        by_port.setdefault(p, net)
    conn, missing = [], []
    for p in lvs_ports:
        if p in by_port:
            conn.append(find(by_port[p]))
        else:
            conn.append(f"slot_only_{re.sub(r'[^A-Za-z0-9_]', '_', p)}")
            missing.append(p)
    lines = ["* region LVS reference written by scripts/harness/region_lvs_ref.py (session h-harness)",
             f"* top {TOP}; slot {SLOT_LVS} (joins: {len(join)}); pads: package spice"]
    notes = notes + ["pads' VSS (p0_VSS, p1_VSS) joined to the slot ground: one p-substrate net in the extraction"]
    lines += [f"* NOTE {n}" for n in notes] + [f"* NOTE slot port {p} has no top net (left open)" for p in missing]
    lines += [lvs_text.rstrip(), ""]
    for x, cell in PADS.items():
        lines += [open(f"handoff/gf180_cm_slot16/pads/{cell}/{cell}.spice").read().rstrip(), ""]
    lines.append(".subckt slot16_interface")
    lines.append("XS " + " ".join(conn) + " slot_16")
    for x, cell in PADS.items():
        nets = inst[x][:-1]
        k = x[-1]
        gnd = find(by_port["vss_5v0"])               # the slot's ground = the substrate in the extraction
        nets = [f"p{k}_{s}" for s in ("DVDD", "DVSS", "VDD")] + [gnd] + [find(n) for n in nets[4:]]
        sw = os.environ.get("REGION_LVS_SWAP")
        if sw:
            a, b = sw.split(",")
            nets = [b if n == a else a if n == b else n for n in nets]
            lines.insert(2, f"* NEGATIVE TEST: nets {a} and {b} swapped on the pad instances")
        lines.append(f"{x} " + " ".join(nets) + f" {cell}")
    lines += [".ends slot16_interface", ""]
    open(out, "w").write("\n".join(lines))
    print("joins applied:", notes or "none"); print("slot ports without a top net:", missing or "none")


if __name__ == "__main__":
    main()
