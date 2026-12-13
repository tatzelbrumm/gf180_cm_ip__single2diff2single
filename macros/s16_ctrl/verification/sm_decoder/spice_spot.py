#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Transistor-level spot check of s16_sm_decoder: the xschem netlist with the PDK's Avalon cell netlists and the
glue cells' transistors (level shifters included), simulated in ngspice, one input vector every 200 ns.

Vectors: every code of every field at least once, the guard cases (enable low, KEY 00 / 10 / 11), the priority cases
of section 7, and all four read-back pages. Each output is sampled 5 ns before the next vector and compared with
verify_logic.reference(): 3.3 V outputs (en_s2d, en_d2s, dig_out) against vdd3 / 2, the others against vdd5 / 2.
Supplies vdd3 = 3.3 V, vdd5 = 5.0 V (or as given), typical models, 27 C.

Usage: spice_spot.py [out_dir] [vdd3 vdd5 corner temp]. Exit 1 on any wrong output.
"""
import os, random, re, shutil, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import verify_logic as V   # noqa: E402

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "results"))
VDD3, VDD5 = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (3.3, 5.0)
CORNER, TEMP = (sys.argv[4], float(sys.argv[5])) if len(sys.argv) > 5 else ("typical", 27.0)
M = "/foss/pdks/gf180mcuD/libs.tech/ngspice"
CELLS = "/foss/pdks/gf180mcuD/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice"
T = 200e-9


def word(sig=0, bin_=0, bout=0, brb=0, iref=0, vcm=0, vref=0, mon=0, key=1, pg=0, spare=0):
    return (sig | bin_ << 3 | bout << 5 | brb << 7 | iref << 9 | spare << 11 | vcm << 13 | vref << 15 | mon << 17 |
            key << 20 | pg << 22)


def vectors():
    v = [(0, word()), (1, word(key=0)), (1, word(key=2, sig=4)), (1, word(key=3, vcm=1))]      # not valid
    for c in range(8):                                                     # every SIG code, fields cycling
        v.append((1, word(sig=c, bin_=c % 4, bout=(c + 1) % 4, brb=(c + 2) % 4, iref=(c + 3) % 4,
                          vcm=c % 4, vref=(c + 1) % 4, mon=(c + 2) % 4)))
    for c in range(4):                                                     # every bias code per channel
        v.append((1, word(bin_=c, bout=(c + 2) % 4, brb=(c + 3) % 4)))
    v += [(1, word(vcm=2, vref=2, mon=1)),                                 # priority: VCM over VREF, input over MON
          (1, word(vcm=0, vref=2, mon=2)), (1, word(vcm=0, vref=0, mon=1)), (1, word(vcm=1, vref=1, mon=2)),
          (1, word(vcm=3, vref=3, mon=3)), (1, word(bin_=3, iref=1)),     # external current over IREF
          (1, word(brb=3, iref=2)), (1, word(iref=1)), (1, word(iref=2, bin_=1, bout=1, brb=1)), (1, word(iref=3))]
    rnd = random.Random(16)
    for pg in (1, 2, 3, 0):                                                # read-back pages, random words
        for _ in range(3):
            w = rnd.getrandbits(22) | pg << 22
            v.append((rnd.choice((0, 1, 1)), w))
    return v


def main():
    os.makedirs(OUT, exist_ok=True)
    sp = V.netlist()
    ports, subckts, top = V.parse(sp)
    inputs = ["enable"] + [f"dig_in[{k}]" for k in range(24)]
    outs = [p for p in ports if p not in inputs + ["vdd3", "vdd5", "vss"]]
    vec = vectors()
    body = re.sub(r"^\.end\s*$", "", sp, flags=re.M)
    flat = lambda s: re.sub(r"(dig_(?:in|out))\[(\d+)\]", r"\1_\2", s)   # ngspice: no brackets in v()
    body = flat(body)
    src = [f"Vdd3 vdd3 0 {VDD3}", f"Vdd5 vdd5 0 {VDD5}", "Vss vss 0 0"]
    for i, name in enumerate(inputs):
        pts = []
        for k, (en, w) in enumerate(vec):
            bit = en if i == 0 else (w >> (i - 1)) & 1
            t0 = k * T
            pts.append(f"{t0 + (1e-9 if k else 0):.4g} {bit * VDD3}")
            pts.append(f"{t0 + T - 1e-9:.4g} {bit * VDD3}")
        src.append(f"V{i} {flat(name)} 0 pwl({' '.join(pts)})")
    probes = " ".join(f"v({flat(o)})" for o in outs)
    deck = (f"* s16_sm_decoder spot check\n.include {M}/design.ngspice\n.lib {M}/sm141064.ngspice {CORNER}\n"
            f".include {CELLS}\n.temp {TEMP}\n{body}\n" + "\n".join(src) +
            f"\n.control\nset noaskquit\ntran 0.5n {len(vec) * T:.4g}\nlinearize\nwrdata {OUT}/spot.txt {probes}\n"
            ".endc\n.end\n")
    f = os.path.join(OUT, "spot.spice"); open(f, "w").write(deck)
    shutil.copy(f"{M}/.spiceinit", OUT)
    open(os.path.join(OUT, ".spiceinit"), "a").write("\nset nosavecurrents\n")
    p = subprocess.run(["ngspice", "-b", f], cwd=OUT, capture_output=True, text=True, timeout=3600)
    open(os.path.join(OUT, "spot.log"), "w").write(p.stdout + p.stderr)
    a = np.loadtxt(os.path.join(OUT, "spot.txt"))
    t = a[:, 0]
    wrong, rows = [], []
    for k, (en, w) in enumerate(vec):
        ts = (k + 1) * T - 5e-9
        j = int(np.searchsorted(t, ts))
        ones = ~np.zeros(1, dtype=np.uint64); zero = np.zeros(1, dtype=np.uint64)
        b = [ones if (w >> i) & 1 else zero for i in range(24)]
        ref = V.reference(b, ones if en else zero)
        nbad = 0
        for m, o in enumerate(outs):
            val = a[j, 2 * m + 1]
            thr = VDD3 / 2 if (o.startswith("dig_out") or o in ("en_s2d", "en_d2s")) else VDD5 / 2
            got = val > thr; exp = bool(ref[o][0])
            if got != exp:
                wrong.append((k, o, val, exp)); nbad += 1
        rows.append(f"| {k} | {en} | 0x{w:06X} | {nbad} |")
    lines = ["# s16_sm_decoder: transistor-level spot check", "",
             f"ngspice, {CORNER}, {TEMP:g} C, vdd3 {VDD3} V, vdd5 {VDD5} V; {len(vec)} vectors x {len(outs)} outputs "
             f"= {len(vec) * len(outs)} samples, each 5 ns before the next vector (200 ns per vector).", "",
             f"**Result: {'PASS' if not wrong else 'FAIL'}**, {len(wrong)} wrong output samples.", "",
             "| # | enable | dig_in | wrong outputs |", "| --- | --- | --- | --- |"] + rows
    if wrong:
        lines += ["", "| vector | output | V | expected |", "| --- | --- | --- | --- |"]
        lines += [f"| {k} | `{o}` | {val:.3f} | {int(e)} |" for k, o, val, e in wrong[:100]]
    tag = f"{CORNER}_{TEMP:g}C_{VDD3}_{VDD5}"
    open(os.path.join(OUT, f"spice_spot_{tag}.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[:5]))
    for k, o, val, e in wrong[:20]:
        print(f"  vector {k}: {o} = {val:.3f} V, expected {int(e)}")
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
