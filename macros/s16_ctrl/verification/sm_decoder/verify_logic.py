#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Exhaustive logic check of s16_sm_decoder.sch against S16_SWITCH_MATRIX_MODES.md (revision 2).

1. xschem netlists macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch (the drawn sheet, not the generator's data).
2. The top-level instances are evaluated as logic:
   - std_* cells: the function of the wrapped Avalon cell, read from the PDK liberty file
     (gf180mcu_as_sc_mcu7t3v3__tt_025C_3v30.lib);
   - s16_ls5: out = in, out_b = NOT in. Its transistor netlist is exercised by spice_spot.py.
3. All 2^25 combinations of enable and dig_in[23:0] are evaluated, 64 vectors per uint64 word.
4. Every output port is compared with REFERENCE below, written from the document's tables independently of the gates.

Usage: verify_logic.py [out_dir]     (default: ./results). Exit 1 on any mismatch.
"""
import os, re, subprocess, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
SCH = os.path.join(ROOT, "macros", "s16_ctrl", "schematic", "xschem")
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "results"))
LIB = "/foss/pdks/gf180mcuD/libs.ref/gf180mcu_as_sc_mcu7t3v3/lib/gf180mcu_as_sc_mcu7t3v3__tt_025C_3v30.lib"
PATTERN = 0xBAD
os.makedirs(OUT, exist_ok=True)


def netlist():
    work = os.path.join(OUT, "netlist"); os.makedirs(work, exist_ok=True)
    env = dict(os.environ, PWD=SCH)
    subprocess.run(["xschem", "--rcfile", os.path.join(SCH, "xschemrc"), "-n", "-s", "-q", "-x", "--no_x", "-o", work,
                    "-N", "s16_sm_decoder.spice", "s16_sm_decoder.sch"], cwd=SCH, env=env, capture_output=True)
    sp = open(os.path.join(work, "s16_sm_decoder.spice")).read()
    assert "IS MISSING" not in sp.upper(), "xschem: symbol IS MISSING"
    assert not re.search(r"\bnet\d+\b", sp), "unnamed net in the netlist"
    return sp


def parse(sp):
    lines = sp.replace("\n+", " ").split("\n")
    subckts, top, cur = {}, [], None
    ports = re.search(r"^\*\*\.subckt s16_sm_decoder(.*?)\n\*\.", sp, re.S | re.M).group(1)
    ports = [p for p in re.sub(r"\n\*\+", " ", ports).replace(",", " ").split()]
    for l in lines:
        t = l.split()
        if not t:
            continue
        if t[0] == ".subckt":
            subckts[t[1]] = t[2:]; cur = t[1]
        elif t[0] == ".ends":
            cur = None
        elif cur is None and t[0][0] in "Xx":
            top.append((t[0], t[-1], t[1:-1]))
    return ports, subckts, top


def liberty_functions():
    s = open(LIB).read(); f = {}
    for cell in ("inv_2", "nand2_2", "nor2_2", "mux4_2", "tieh_4", "tiel_4"):
        body = re.search(r'cell\s*\(\s*"?gf180mcu_as_sc_mcu7t3v3__' + cell + r'"?\s*\)(.*?)\n\s*cell\s*\(', s, re.S).group(1)
        outs = re.findall(r'pin\s*\(\s*"?(\w+)"?\s*\)\s*\{[^{}]*?function\s*:\s*"([^"]*)"', body, re.S)
        f["std_" + cell] = {o: e for o, e in outs}
    return f


def compile_expr(e):
    """liberty boolean expression -> python expression over the dict v (packed uint64 arrays)."""
    if e in ("1", "0"):
        return "ONES" if e == "1" else "ZERO"
    e = re.sub(r"\b([A-Z][A-Z0-9]*)\b", r"v['\1']", e)
    return e.replace("!", "~")


def reference(b, en):
    """S16_SWITCH_MATRIX_MODES.md rev. 2, from its tables: b[k] = dig_in[k] bit plane, en = enable."""
    ONES = ~np.zeros_like(en)

    def code(hi, lo, c):
        x = b[hi] if c & 2 else ~b[hi]
        y = b[lo] if c & 1 else ~b[lo]
        return x & y

    def sig(c):
        return (b[2] if c & 4 else ~b[2]) & (b[1] if c & 2 else ~b[1]) & (b[0] if c & 1 else ~b[0])
    valid = en & b[20] & ~b[21]                                          # section 2: KEY = 01
    r = {}
    r["ld"] = valid & (sig(0) | sig(4)); r["lx"] = valid & (sig(1) | sig(5))           # section 3 table
    r["sb"] = valid & (sig(2) | sig(4) | sig(5)); r["bd"] = valid & sig(3)
    r["en_s2d"] = valid & ~(sig(3) | sig(7)); r["en_d2s"] = valid & ~(sig(2) | sig(7))
    F = {"s2d": (4, 3), "d2s": (6, 5), "irb": (8, 7)}                   # section 4
    for p, (hi, lo) in F.items():
        for c, s in enumerate(("oa", "bg", "hb", "ext")):
            r[f"{p}_{s}"] = valid & code(hi, lo, c)
    ext_req = code(4, 3, 3) | code(6, 5, 3) | code(8, 7, 3)
    r["ext_in"] = r["en_rxe"] = valid & ext_req
    r["en_rxh0"] = valid & (code(4, 3, 2) | code(6, 5, 2)); r["en_rxh1"] = valid & code(8, 7, 2)
    r["iref_oa"] = valid & code(10, 9, 1) & ~ext_req                    # section 5 + priority (section 7)
    r["iref_bg"] = valid & code(10, 9, 2) & ~ext_req
    r["en_oa"] = (valid & (code(4, 3, 0) | code(6, 5, 0) | code(8, 7, 0))) | r["iref_oa"]
    r["en_bg"] = valid             # owner 13 Dec ~07:55: "bandgap on whenever the replica runs" (was: any channel = BG
    #                                or IREF = BG); g2-slot's sheet 5957df7b removed XC4 / XC5 / XC6
    vcm = [code(14, 13, c) for c in range(4)]; vref = [code(16, 15, c) for c in range(4)]   # section 6
    mon = [code(18, 17, c) for c in range(4)]
    r["vcm_rep"], r["vcm_hb"], r["vcm_ext"] = (valid & vcm[0], valid & vcm[1], valid & vcm[2])
    r["vcm_off"] = ~valid | vcm[3]                                       # confirmed 13 Dec: off while not valid
    conflict = vcm[2] & vref[2]                                          # priority: VCM wins, VREF acts as 00
    r["vref_rep"] = valid & (vref[0] | conflict); r["vref_hb"] = valid & vref[1]
    r["vref_ext"] = valid & vref[2] & ~vcm[2]; r["vref_off"] = ~valid | vref[3]
    bus2_in = vcm[2] | vref[2]                                           # priority: an external input wins over MON
    r["mon_vcm"] = valid & mon[1] & ~bus2_in; r["mon_vref"] = valid & mon[2] & ~bus2_in
    r["en_rb"] = valid                                                   # added by the decoder (S16_SM_DECODER.md)
    r["bch_s2d_b"] = ~r["en_s2d"]; r["bch_d2s_b"] = ~r["en_d2s"]
    for x in ("ld", "lx", "sb", "bd", "vcm_rep", "vcm_hb", "vcm_ext", "vref_rep", "vref_hb", "vref_ext", "mon_vcm",
              "mon_vref", "iref_oa", "iref_bg", "ext_in", "en_oa", "en_bg", "en_rb") + tuple(
              f"{p}_{s}" for p in F for s in ("oa", "bg", "hb", "ext")):
        r[x + "_b"] = ~r[x]
    # read-back (section 2): page 0 = the decoded state; bus-2 user 00 none, 01 vcm ext, 10 vref ext, 11 monitor
    mon_on = r["mon_vcm"] | r["mon_vref"]
    user_lo = r["vcm_ext"] | mon_on; user_hi = r["vref_ext"] | mon_on
    dropped = valid & (conflict | (bus2_in & (mon[1] | mon[2])) | (ext_req & (code(10, 9, 1) | code(10, 9, 2))))
    page0 = [valid, r["en_s2d"], r["en_d2s"], r["en_oa"], r["en_bg"], r["en_rxh0"], r["en_rxh1"], r["en_rxe"],
             user_lo, user_hi, r["iref_oa"] | r["iref_bg"], dropped]
    pg = [code(23, 22, c) for c in range(4)]
    for k in range(12):
        pat = ONES if PATTERN >> k & 1 else ~ONES
        r[f"dig_out[{k}]"] = (pg[0] & page0[k]) | (pg[1] & b[k]) | (pg[2] & b[k + 12]) | (pg[3] & pat)
    return r


def main():
    t0 = time.time()
    sp = netlist()
    ports, subckts, top = parse(sp)
    fn = liberty_functions()
    fn["s16_ls5"] = {"out": "in", "out_b": "!in"}
    inputs = ["enable"] + [f"dig_in[{k}]" for k in range(24)]
    outs = [p for p in ports if p not in inputs + ["vdd3", "vdd5", "vss"]]
    # instance list: (name, {pin: net}, {outpin: expr})
    insts = []
    for name, sub, nets in top:
        pins = dict(zip(subckts[sub], nets))
        insts.append((name, sub, pins))
    # supply pins: std cells VDD -> vdd3, VSS -> vss; s16_ls5 vdd3 / vdd5 / vss on the same-named nets
    SUP = {"VDD": "vdd3", "VSS": "vss", "vdd3": "vdd3", "vdd5": "vdd5", "vss": "vss"}
    badsup = [(name, p, n) for name, sub, pins in insts for p, n in pins.items() if p in SUP and n != SUP[p]]
    assert not badsup, f"supply pins on the wrong net: {badsup[:10]}"
    driven = {}
    for name, sub, pins in insts:
        for o in fn[sub]:
            assert pins[o] not in driven, f"net {pins[o]} driven twice"
            driven[pins[o]] = (name, sub, pins)
    # topological order
    order, done = [], set(inputs) | {"vdd3", "vdd5", "vss"}
    pending = list(insts)
    while pending:
        nxt = []
        for it in pending:
            name, sub, pins = it
            ins = [n for p, n in pins.items() if p not in fn[sub] and p not in ("VDD", "VSS", "vdd3", "vdd5", "vss")]
            if all(n in done for n in ins):
                order.append(it); done |= {pins[o] for o in fn[sub]}
            else:
                nxt.append(it)
        assert len(nxt) < len(pending), f"combinational loop or undriven input among {[i[0] for i in nxt]}"
        pending = nxt
    undriven = [o for o in outs if o not in done]
    assert not undriven, f"output ports not driven: {undriven}"
    code = {}
    for name, sub, pins in order:
        for o, e in fn[sub].items():
            ex = e if sub == "s16_ls5" else compile_expr(e)
            if sub == "s16_ls5":
                ex = ex.replace("!in", "~v['in']").replace("in", "v['in']") if ex != "!in" else "~v['in']"
                ex = "v['in']" if e == "in" else "~v['in']"
            code.setdefault(name, []).append((pins[o], compile(ex, name, "eval"), pins))
    NW_TOTAL = (1 << 25) // 64; CH = 1 << 15
    lane = np.arange(64, dtype=np.uint64)
    low = [np.uint64(int(sum(1 << j for j in range(64) if (j >> i) & 1))) for i in range(6)]
    mism = {o: 0 for o in outs}; first = {}
    ones_count = {o: 0 for o in outs}
    for w0 in range(0, NW_TOTAL, CH):
        w = np.arange(w0, w0 + CH, dtype=np.uint64)
        val = {}
        for i, name in enumerate(inputs):
            if i < 6:
                val[name] = np.full(CH, low[i], dtype=np.uint64)
            else:
                val[name] = np.where((w >> np.uint64(i - 6)) & np.uint64(1), ~np.uint64(0), np.uint64(0)).astype(np.uint64)
        ONES = np.full(CH, ~np.uint64(0)); ZERO = np.zeros(CH, dtype=np.uint64)
        for name, sub, pins in order:
            v = {p: val[n] for p, n in pins.items() if n in val}
            for net, c, _ in code[name]:
                val[net] = eval(c, {"v": v, "ONES": ONES, "ZERO": ZERO})
        b = [val[f"dig_in[{k}]"] for k in range(24)]
        ref = reference(b, val["enable"])
        for o in outs:
            x = val[o] ^ ref[o]
            m = int(np.bitwise_count(x).sum())
            ones_count[o] += int(np.bitwise_count(ref[o]).sum())
            if m:
                mism[o] += m
                if o not in first:
                    wi = int(np.nonzero(x)[0][0]); bit = int(np.log2(int(x[wi]) & -int(x[wi])))
                    first[o] = (w0 + wi) * 64 + bit
    bad = {o: m for o, m in mism.items() if m}
    total = 1 << 25
    lines = ["# s16_sm_decoder: exhaustive logic check", "",
             f"Netlist: xschem of `s16_sm_decoder.sch`, {len(top)} top-level instances; cell functions from "
             f"`{os.path.basename(LIB)}`; s16_ls5 as out = in, out_b = NOT in.", "",
             f"Vectors: all {total} combinations of `enable` and `dig_in[23:0]` (2^25). Outputs compared: {len(outs)}.",
             "", f"**Result: {'PASS' if not bad else 'FAIL'}**, {sum(bad.values())} mismatching output bits.", "",
             f"Run time: {time.time() - t0:.0f} s.", "", "| Output | vectors where the reference is 1 | mismatches |",
             "| --- | --- | --- |"]
    for o in outs:
        lines.append(f"| `{o}` | {ones_count[o]} | {mism[o]}" + (f" (first: vector {first[o]})" if o in first else "") + " |")
    open(os.path.join(OUT, "verify_logic.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[:9]))
    for o, m in bad.items():
        v = first[o]; bits = {nm: (v >> i) & 1 for i, nm in enumerate(inputs)}
        print(f"MISMATCH {o}: {m}; first vector {v}: enable={bits['enable']} dig_in=0x"
              f"{sum(bits[f'dig_in[{k}]'] << k for k in range(24)):06X}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
