#!/usr/bin/env python3
"""s16_ctrl: the control row of slot 16 (session l2-slot): mode decoder, level shifters, switch matrix, en_3v3
drivers, all from macros/glue cells, as one block in the free band along the slot's bottom edge.

Netlist (schematic is master, owner 2 Dec 19:25 UTC): g2-slot's `s16_ctrl` on `migration` @ 2475ada6
(macros/s16_ctrl/netlist/source/s16_ctrl.spice, drawn sheets macros/s16_ctrl/schematic/xschem/; pin list
docs/migration/g2-slot/CONTROL_PINLIST.md), read with `git show` and expanded here to its glue-cell instances
(s16_mode: 22 gates on vdd3; 8 x s16_ls5 = std_inv_2 + level_shift_5v (wired inverted: in_n = bit, in_p = NOT bit,
out = out_b) + hv_inv_1 on vdd5; 2 x hv_inv_1 for en_3v3 / en_3v3_b; 10 x xgate on vdd5). The two 0 V joins of the
netlist are one net each: bg5 = en5, bg5_b = en5_b (ports en5 / en5_b only). Cells: macros/glue of `migration` @
2475ada6 (scripts/l2_slot/prims.py), unchanged (identical to be8e28c).

Floorplan (block frame; the block sits at slot_16 (CTRL_X, CTRL_Y) below aloisius_art and s16_bg): west end the
switches and the en_3v3 drivers (pad side, left-edge ports), middle the eight shifters in two rows, each with a kept
free strip (KEEP) east of it for a later keeper (owner's open decision: a 0.5 / 50 um x 4 PMOS stack, about 2 x 52 um;
no Metal1 / Metal2 of the routing there), east end the decoder in two abutted rows (dig_in / enable on the right
edge). Same builder and router as s16_core (scripts/l2_slot/s16_core.py, glue mode).

    python3 scripts/l2_slot/s16_ctrl.py -> macros/s16_ctrl/layout/klayout/s16_ctrl.gds, netlist/lvs/s16_ctrl.cdl
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s16_core as B  # noqa: E402
import prims  # noqa: E402

ROOT = B.ROOT
MAC = os.path.join(ROOT, "macros", "s16_ctrl")
NETLIST = ("2475ada6", "migration", "macros/s16_ctrl/netlist/source/s16_ctrl.spice")
JOIN = {"bg5": "en5", "bg5_b": "en5_b"}
W, H = 1180.0, 88.0
CTRL_X, CTRL_Y = 8.0, 12.0          # origin in slot_16
LEAF = {"std_inv_2", "std_nand2_2", "std_nor2_2", "level_shift_5v", "hv_inv_1", "xgate"}
KEEP = (18.0, 1.0, 76.0, 9.0)      # keeper room per shifter, relative to its level_shift_5v origin: x1, y1, x2, y2


def cell_pins(c):
    for line in open(prims.path(c, "net")):
        t = line.split()
        if t and t[0].lower() == ".subckt" and t[1] == c:
            return t[2:]
    raise SystemExit(f"no .subckt {c} in {prims.path(c, 'net')}")


def leaf_instances():
    """[(instance, cell, {pin: net})] of s16_ctrl down to the glue cells; ports of s16_ctrl (after the joins)."""
    txt = subprocess.run(["git", "-C", ROOT, "show", f"{NETLIST[0]}:{NETLIST[2]}"], capture_output=True, text=True,
                         check=True).stdout
    subs, cur, lines = {}, None, []
    for raw in txt.splitlines():
        if raw.startswith("+") and lines:
            lines[-1] += " " + raw[1:]
        elif raw.strip() and not raw.startswith("*"):
            lines.append(raw)
    for line in lines:
        t = line.split()
        if t[0].lower() == ".subckt":
            cur = t[1]
            subs[cur] = (t[2:], [])
        elif t[0].lower().startswith(".ends"):
            cur = None
        elif cur:
            subs[cur][1].append(t)
    out = []

    def expand(sub, prefix, nmap):
        pins, body = subs[sub]
        for t in body:
            if t[0][0] in "Vv":            # 0 V join: one net in the layout (JOIN)
                continue
            name, nets, cell = t[0], t[1:-1], t[-1]
            m = [nmap.get(n, f"{prefix}{n}") for n in nets]
            if cell in LEAF:
                out.append((prefix.upper() + name if prefix else name, cell, dict(zip(cell_pins(cell), m))))
            else:
                expand(cell, f"{prefix}{name}_".lower() if False else f"{name}_", dict(zip(subs[cell][0], m)))

    top_pins = subs["s16_ctrl"][0]
    expand("s16_ctrl", "", {p: JOIN.get(p, p) for p in top_pins})
    for _, _, d in out:
        for k, v in d.items():
            d[k] = JOIN.get(v, v)
    ports = list(dict.fromkeys(JOIN.get(p, p) for p in top_pins))
    return out, ports


INST, PORTS = leaf_instances()
CELL_OF = {n: c for n, c, _ in INST}
NETS_OF = {n: d for n, _, d in INST}

B.GLUE = True
B.CELL = "s16_ctrl"
B.BOX_W, B.BOX_H = W, H
B.SHIELD = None
B.GROUND = "vss"
B.I.clear()
B.PORTS.clear()
B.KEEPOUT.clear()


def put(name, x, y, skip=()):
    nets = {p: ("_" + name + "_" + p if p in skip else n) for p, n in NETS_OF[name].items()}
    B.place(name, CELL_OF[name], x, y, nets)


# west: en_3v3 drivers and the ten transmission gates (one row, 18 um pitch)
put("XH1", 4.0, 40.0)
put("XH2", 11.0, 40.0)
for k in range(10):
    put(f"XT{k + 1}", 24.0 + 18.0 * k, 40.0)
# middle: the eight shifters; switch controls on the lower row, the core enables on the upper row (level_shift_5v
# 9.75 x 16.30 um; the input inverter XI of s16_ls5 just west of it, the output inverter XO (hv_inv_1) just east,
# then the keeper room KEEP, kept free of routing Metal1 / Metal2)
for row, y, names in ((0, 6.0, ["XLLD", "XLLX", "XLSB", "XLBD"]), (1, 50.0, ["XLRC", "XLE", "XLO", "XLS"])):
    for k, n in enumerate(names):
        x0 = 225.0 + 125.0 * k
        put(n + "_XL", x0, y)
        put(n + "_XI", x0 - 7.0, y + 6.0)
        put(n + "_XO", x0 + 12.75, y + 4.0)
        for lay in (0, 1):
            B.KEEPOUT.append((lay, x0 + KEEP[0], y + KEEP[1], x0 + KEEP[2], y + KEEP[3]))
# east: the decoder, two rows of standard cells (PR 3.92 um high), 2.1 um apart (room for the pin accesses; each
# cell's VDD / VSS routed)
ROWS = [["XM_XI3", "XM_XIE", "XM_XIE2", "XM_XNV", "XM_XAS", "XM_XAM", "XM_XAF", "XM_XAX", "XM_XAB", "XM_XIS",
         "XM_XIM"],
        ["XM_XIX", "XM_XIB", "XM_XT1", "XM_XT2", "XM_XT3", "XM_XOLD", "XM_XOLX", "XM_XOSB", "XM_XOBD", "XM_XORC",
         "XM_XOOA"]]
PRW = {"std_inv_2": 3.36, "std_nand2_2": 5.04, "std_nor2_2": 5.04}
for r, row in enumerate(ROWS):
    x = 1060.0
    for k, n in enumerate(row):
        put(n, x, 52.0 - 18.0 * r)
        x += PRW[CELL_OF[n]] + 2.1
placed = set(B.I)
assert placed == set(CELL_OF), (set(CELL_OF) - placed, placed - set(CELL_OF))

LEFT = ["outp", "outn", "vinp", "vinn", "vcm_pad", "vref_pad", "en_3v3", "en_3v3_b"]
RIGHT = ["enable", "d0", "d1", "d2", "d3", "d4", "d5", "d6", "vdd3", "bus0", "bus1"]
TOP = {"vcm_rb": (240.0, 340.0), "vref_rb": (240.0, 340.0), "en5": (300.0, 640.0), "en5_b": (300.0, 640.0),
       "oa5": (540.0, 676.0), "oa5_b": (540.0, 676.0), "bs5": (540.0, 676.0), "bs5_b": (540.0, 676.0),
       "vss": (676.0, 700.0), "vdd5": (676.0, 700.0)}
# west ports at the positions of the last slot build that routed (f9fb151): adjacent ports crowd the 8.7 um channel
# between the slot edge and the block, through which they reach the pads' pins
LEFT_AT = {"vref_pad": 33.95, "vcm_pad": 34.65, "vinp": 37.45, "vinn": 38.15, "en_3v3_b": 42.35, "en_3v3": 43.75,
           "outn": 45.15, "outp": 47.25}
for n in LEFT:
    B.PORTS[n] = ("left", LEFT_AT[n] - 0.05, LEFT_AT[n] + 0.05) if os.environ.get("CTRL_LEFT_FIXED") else \
        ("left", 2.0, H - 2.0)
for n in RIGHT:
    B.PORTS[n] = ("right", 2.0, H - 2.0)
for n, (a, b) in TOP.items():
    B.PORTS[n] = ("top", a, b)
assert set(B.PORTS) == set(PORTS), (set(PORTS) - set(B.PORTS), set(B.PORTS) - set(PORTS))


def lib_text(cells):
    """The cells' netlists (CDL of the pinned commit), each subcircuit once."""
    seen, out = set(), []
    for c in cells:
        cur, keep = None, False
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
    return "".join(f"{n} {' '.join(d[p] for p in cell_pins(c))} {c}\n" for n, c, d in INST)


def write_ref():
    from slot16_top import flatten
    out = os.path.join(MAC, "netlist", "lvs")
    os.makedirs(out, exist_ok=True)
    cells = sorted({c for _, c, _ in INST})
    lib = lib_text(cells)
    head = ("* s16_ctrl, flat LVS reference (session l2-slot, scripts/l2_slot/s16_ctrl.py): g2-slot's s16_ctrl @ "
            f"{NETLIST[0]} expanded to its glue cells\n* (macros/glue @ {prims.GLUE[0]}) and their devices; bg5 = en5, "
            "bg5_b = en5_b (the netlist's 0 V joins)\n")
    with open(os.path.join(out, "s16_ctrl.cdl"), "w") as f:
        f.write(head + f".subckt s16_ctrl {' '.join(PORTS)}\n" + flatten(lib, body()) + ".ends s16_ctrl\n")
    with open(os.path.join(out, "s16_ctrl_cells.spice"), "w") as f:     # glue-cell level, for simulation / netgen
        f.write(head + lib + f".subckt s16_ctrl {' '.join(PORTS)}\n" + body() + ".ends s16_ctrl\n")


if __name__ == "__main__":
    write_ref()
    od = os.environ.get("CTRL_OUT_DIR", os.path.join(MAC, "layout", "klayout"))
    out = os.path.join(od, "s16_ctrl.gds")
    first = [n for n in os.environ.get("CTRL_FIRST", "").split(",") if n]
    for attempt in range(12):
        r = B.build(out, os.path.join(od, "s16_ctrl_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"attempt {attempt}: failed {r['failed']} ({r['time_s']} s)", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    print(json.dumps({k: r[k] for k in ("failed", "ports", "time_s")}))
