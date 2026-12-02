#!/usr/bin/env python3
"""s16_sw: switch matrix and en_3v3 drivers of slot 16 (session l2-slot), west part of the control row.

Function: g2-slot's `s16_ctrl` (branch claude/g2-slot @ cd9e1fb, macros/s16_ctrl/netlist/source/s16_ctrl.spice), the
parts that sit near the pads: the ten switches T1..T10 (`analog_switch_small`: 3.3 V enable, its own shift to vdd_5v0)
and XH1 / XH2 (`hv_inv_1` on vdd_3v3, input the 5 V-domain enable en5). The mode decoder and the fail-safe shifters
(`ls_up_fs`) are the east part (block s16_logic); the decoder's outputs ld / lx / sb / bd / rc arrive here.
Cells: macros/glue of claude/l1-logic-macros @ f0f2940 (scripts/l2_slot/prims.py), unchanged.

Placed in slot_16 below the input pad's pins (west edge). Ports: pad side on the left edge, control / bus /
supplies on the right edge, the replica outputs vcm_rb / vref_rb on the top edge. Same builder and router as
s16_core (scripts/l2_slot/s16_core.py, glue mode).

    python3 scripts/l2_slot/s16_sw.py   -> macros/s16_sw/layout/klayout/s16_sw.gds, netlist/source/s16_sw.cdl|.spice
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s16_core as B  # noqa: E402
import prims  # noqa: E402

ROOT = B.ROOT
MAC = os.path.join(ROOT, "macros", "s16_sw")
W, H = 290.0, 56.0

B.GLUE = True
B.CELL = "s16_sw"
B.BOX_W, B.BOX_H = W, H
B.SHIELD = None
B.GROUND = "vss"
B.I.clear()
B.PORTS.clear()

SW = [  # name, in, enable, out   (s16_ctrl @ cd9e1fb)
    ("T1", "outp", "ld", "vinp"), ("T2", "outn", "ld", "vinn"), ("T3", "outp", "lx", "vinn"),
    ("T4", "outn", "lx", "vinp"), ("T5", "outp", "sb", "bus0"), ("T6", "outn", "sb", "bus1"),
    ("T7", "bus0", "bd", "vinp"), ("T8", "bus1", "bd", "vinn"), ("T9", "vcm_rb", "rc", "vcm_pad"),
    ("T10", "vref_rb", "rc", "vref_pad"),
]
INV = [("H1", "en5", "en_3v3_b"), ("H2", "en_3v3_b", "en_3v3")]   # name, A, X (on vdd3)

for k, (n, a, e, o) in enumerate(SW):
    row, col = divmod(k, 5)
    B.place(n, "analog_switch_small", 22.0 + 52.0 * col, 2.0 + 28.0 * row,
            {"dvdd": "vdd3", "dvss": "vss", "avdd": "vdd5", "avss": "vss", "in": a, "enable": e, "out": o})
for k, (n, a, x) in enumerate(INV):
    B.place(n, "hv_inv_1", 3.0 + 7.0 * k, 20.0, {"vdd": "vdd3", "vss": "vss", "A": a, "X": x})

LEFT = ["outp", "outn", "vinp", "vinn", "vcm_pad", "vref_pad", "en_3v3", "en_3v3_b"]
RIGHT = ["ld", "lx", "sb", "bd", "rc", "en5", "bus0", "bus1", "vdd3", "vdd5", "vss"]
TOP = ["vcm_rb", "vref_rb"]
for n in LEFT:
    B.PORTS[n] = ("left", 2.0, H - 2.0)
for n in RIGHT:
    B.PORTS[n] = ("right", 2.0, H - 2.0)
for n in TOP:
    B.PORTS[n] = ("top", 180.0, W - 2.0)
PORTS = RIGHT[-3:] + LEFT + RIGHT[:-3] + TOP


def lib_text(cells):
    """The cells' netlists (CDL from the pinned commit), each subcircuit once."""
    seen, out = set(), []
    for c in cells:
        cur, keep = [], False
        for line in open(prims.path(c, "net")).read().splitlines():
            t = line.split()
            if t and t[0].lower() == ".subckt":
                keep = t[1] not in seen
                seen.add(t[1])
                cur = [line]
                continue
            if cur is not None and keep:
                cur.append(line)
            if t and t[0].lower().startswith(".ends"):
                if keep:
                    out += cur
                cur, keep = None, False
    return "\n".join(out) + "\n"


def body():
    lines = []
    for n, a, e, o in SW:
        lines.append(f"X{n} vdd3 vss vdd5 {a} vss {e} {o} analog_switch_small")
    for n, a, x in INV:
        lines.append(f"X{n} vdd3 {a} {x} vss hv_inv_1")
    return "\n".join(lines) + "\n"


def write_ref():
    from slot16_top import flatten
    out = os.path.join(MAC, "netlist", "source")
    os.makedirs(out, exist_ok=True)
    lib = lib_text(["analog_switch_small", "hv_inv_1"])
    head = ("* s16_sw: switch matrix + en_3v3 drivers of slot 16 (session l2-slot), scripts/l2_slot/s16_sw.py;\n"
            "* function of g2-slot s16_ctrl @ cd9e1fb; cells macros/glue @ f0f2940 (l1-logic-macros), devices flat\n")
    flat = flatten(lib, body())
    with open(os.path.join(out, "s16_sw.cdl"), "w") as f:
        f.write(head + f".subckt s16_sw {' '.join(PORTS)}\n" + flat + ".ends s16_sw\n")
    with open(os.path.join(out, "s16_sw.spice"), "w") as f:     # hierarchical, for simulation and netgen
        f.write(head + lib + f".subckt s16_sw {' '.join(PORTS)}\n" + body() + ".ends s16_sw\n")


if __name__ == "__main__":
    write_ref()
    out = os.path.join(MAC, "layout", "klayout", "s16_sw.gds")
    first = []
    for attempt in range(12):
        r = B.build(out, os.path.join(MAC, "layout", "klayout", "s16_sw_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    print(json.dumps({k: r[k] for k in ("failed", "ports", "time_s")}))
