#!/usr/bin/env python3
"""s16_bg: the bandgap group of slot 16, outside the papst_text box (session l2-slot).

Contents (coordinator's split, 2026-12-01 18:08; g2-slot DEVICES.md v4 @ cd9e1fb): `bg_core_pd` without SPG (SPG sits in
s16_core), the distribution's bandgap legs PB0..2 / PBC0..2 and the vcm leg PBV / PBCV (`bias_dist_pd`), RVCM
(`vcm_rb`, 26 stripes), the bandgap start-up MS1 as 2 x 0.36 / 30 um. Placed below the art box, ports on its top edge
facing the box. No shield: `vss` is routed like any net and is a port on Metal3. Same router and builder as s16_core
(`scripts/l2_slot/s16_core.py`, configured here).

    python3 scripts/l2_slot/s16_bg.py      -> macros/s16_bg/layout/klayout/s16_bg.gds, netlist/source/s16_bg.cdl|.spice
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s16_core as B  # noqa: E402

ROOT = B.ROOT
MAC = os.path.join(ROOT, "macros", "s16_bg")
W, H = 238.0, 52.0

B.CELL = "s16_bg"
B.BOX_W, B.BOX_H = W, H
B.SHIELD = None
B.PORT_EDGE = "top"
B.I.clear()
p = B.place
p("J", "pmos_bg_mirror", 1.0, 23.0, {"vpg_bg": "vpg_bg", "ca": "ca", "cb": "cb", "cbv": "cbv", "cb0": "cb0",
                                     "cb1": "cb1", "cb2": "cb2", "vdd": "vdd"})
p("H", "pmos_bg_leg_cascodes", 77.0, 23.6, {"cb0": "cb0", "cb1": "cb1", "cb2": "cb2", "d0": "d0", "d1": "d1",
                                             "d2": "d2", "vpcl": "vpcl", "vdd": "vdd"})
p("I", "pmos_bg_cascodes", 77.0, 39.0, {"ca": "ca", "cb": "cb", "cbv": "cbv", "g": "g", "ivcm": "ivcm",
                                        "vpc_bg": "vpc_bg", "vpg_bg": "vpg_bg", "vdd": "vdd"})
p("L", "pnp8", 97.0, 21.5, {"e2": "e2", "ea": "ea"})
p("O", "bg_nsmall_slot", 130.0, 32.0, {"en_b": "bg5_b", "g": "g", "ks": "ks_bg", "vpg": "vpg_bg"})
p("K", "l2s_su_bg", 145.0, 44.0, {"en_b": "bg5_b", "ks": "ks_bg", "ms1m": "ms1m", "vdd": "vdd"})
p("RB", "bg_res", 1.0, 1.0, {"e2": "e2", "ea": "ea", "eb": "eb", "vpc": "vpc_bg", "vpg": "vpg_bg", "vssr": "vss"})
p("RV", "l2s_rvcm", 116.0, 1.0, {"ivcm": "ivcm", "vssv": "vss"})
p("N", "bg_npair_slot", 165.0, 1.0, {"ea": "ea", "eb": "eb", "g": "g", "vpc": "vpc_bg"})

B.PORTS.clear()
B.PORTS.update({"d0": (60, 140), "d1": (60, 140), "d2": (60, 140), "vpcl": (60, 140), "vpc_bg": (60, 160),
                "vpg_bg": (60, 160), "ivcm": (80, 170), "bg5_b": (120, 237), "vdd": (100, 237), "vss": (1, 237)})

PORTS = ["vdd", "vss", "d0", "d1", "d2", "vpcl", "vpc_bg", "vpg_bg", "ivcm", "bg5_b"]
P, N = "pfet_06v0", "nfet_06v0"
MOS = [  # name, d, g, s, b, model, W, L, nf   (g2-slot v4: bg_core_pd without SPG, bias_dist_pd bandgap legs)
    ("PB", "cb", "vpg_bg", "vdd", "vdd", P, 24, 4, 4), ("PBC", "vpg_bg", "vpc_bg", "cb", "vdd", P, 12, 1, 2),
    ("PA", "ca", "vpg_bg", "vdd", "vdd", P, 24, 4, 4), ("PAC", "g", "vpc_bg", "ca", "vdd", P, 12, 1, 2),
    ("NA", "g", "g", "ea", "vss", N, 10, 10, 2), ("NB", "vpc_bg", "g", "eb", "vss", N, 10, 10, 2),
    ("MS1A", "ms1m", "bg5_b", "vdd", "vdd", P, 0.36, 30, 1), ("MS1B", "ks_bg", "bg5_b", "ms1m", "vdd", P, 0.36, 30, 1),
    ("MS2", "ks_bg", "g", "vss", "vss", N, 10, 1, 1), ("MS3", "vpg_bg", "ks_bg", "vss", "vss", N, 0.5, 2, 1),
    ("SKS", "ks_bg", "bg5_b", "vss", "vss", N, 1, 1, 1),
    ("PB0", "cb0", "vpg_bg", "vdd", "vdd", P, 24, 4, 4), ("PBC0", "d0", "vpcl", "cb0", "vdd", P, 12, 1, 2),
    ("PB1", "cb1", "vpg_bg", "vdd", "vdd", P, 24, 4, 4), ("PBC1", "d1", "vpcl", "cb1", "vdd", P, 12, 1, 2),
    ("PB2", "cb2", "vpg_bg", "vdd", "vdd", P, 24, 4, 4), ("PBC2", "d2", "vpcl", "cb2", "vdd", P, 12, 1, 2),
    ("PBV", "cbv", "vpg_bg", "vdd", "vdd", P, 24, 4, 4), ("PBCV", "ivcm", "vpc_bg", "cbv", "vdd", P, 12, 1, 2),
    # dummies as drawn
    ("DBGE", "vdd", "vdd", "vdd", "vdd", P, 24, 4, 4),     # pmos_bg_mirror row ends (4 x 6/4)
    ("DNBG", "vss", "vss", "vss", "vss", N, 40, 10, 8),    # bg_npair_slot (69808bb): two dummy columns, 4 x 5/10 each
]
# resistors: name, a, b, unit stripes (7.90 um each, W 1 um), as the v4 chains; dummy stripes on vss
RES = [("RC", "vpg_bg", "vpc_bg", 9), ("R1A", "ea", "vss", 32), ("R0", "eb", "e2", 3), ("R1B", "eb", "vss", 29),
       ("RVCM", "ivcm", "vss", 26)]
RDUMMY = 4 + 4      # bg_res: 4, l2s_rvcm: 4 (their generators' end dummies)


def write_ref():
    out = os.path.join(MAC, "netlist", "source")
    os.makedirs(out, exist_ok=True)
    head = "* s16_bg: bandgap group outside the art box (session l2-slot), scripts/l2_slot/s16_bg.py; g2-slot v4 @ cd9e1fb\n"
    for ext, kl in (("cdl", True), ("spice", False)):
        with open(os.path.join(out, f"s16_bg.{ext}"), "w") as f:
            f.write(head + f".subckt s16_bg {' '.join(PORTS)}\n")
            for n, d, g, s, b, m, w, l, nf in MOS:
                f.write(f"{'M' if kl else 'X'}{n} {d} {g} {s} {b} {m} W={w:g}u L={l:g}u" + ("" if kl else f" nf={nf}")
                        + "\n")
            for n, a, b, k in RES:
                nodes = [a] + [f"{n.lower()}_{i}" for i in range(1, k)] + [b]
                for i in range(k):
                    if kl:
                        f.write(f"R{n}_{i} {nodes[i]} {nodes[i + 1]} vss ppolyf_u_1k_6p0 W=1u L=7.9u\n")
                    else:
                        f.write(f"X{n}_{i} {nodes[i]} {nodes[i + 1]} vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u\n")
            for i in range(RDUMMY):
                f.write(f"RDUM{i} vss vss vss ppolyf_u_1k_6p0 W=1u L=7.9u\n" if kl else
                        f"XRDUM{i} vss vss vss ppolyf_u_1k_6p0 r_width=1u r_length=7.9u\n")
            q = [("Q1", "ea")] + [(f"Q2_{i}", "e2") for i in range(8)]
            for n, e in q:
                f.write(f"Q{n} vss vss {e} pnp_05p00x05p00\n" if kl else f"X{n} vss vss {e} pnp_05p00x05p00\n")
            f.write(".ends s16_bg\n")


if __name__ == "__main__":
    import json
    write_ref()
    out = os.path.join(MAC, "layout", "klayout", "s16_bg.gds")
    first = []
    for attempt in range(12):
        r = B.build(out, os.path.join(MAC, "layout", "klayout", "s16_bg_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    print(json.dumps({k: r[k] for k in ("failed", "ports", "time_s")}))
