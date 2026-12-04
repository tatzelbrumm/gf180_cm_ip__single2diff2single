#!/usr/bin/env python3
"""lvs_verdict.py <comp.out> <layout spice (Magic ext2spice, hierarchical)> <reference spice> <top cell>: verdict of a netgen LVS (session h-harness).

PASS needs "Final result: Circuits match uniquely." and no property error except this one netgen artifact:
for salicide-block (_dss) transistors the PDK setup permutes source/drain and ties d_sab / s_sab to pins 1 / 3
(`property ... associate`), but after netgen merges parallel devices that Magic listed with opposite terminal order,
the tie is lost and netgen reports d_sab / s_sab exchanged (circuit1 s = circuit2 d and circuit1 d = circuit2 s).
Such reports are accepted only if the orientation check passes: in the flat layout and the flattened reference, per
(model, W, L), the same number of _dss devices have their long salicide block (the larger of d_sab / s_sab) on a
supply net and the same number have the short one on a supply net. Both netlists are flattened here, from the
hierarchical extraction (Magic's flat output, ext2spice hierarchy off, drops d_sab / s_sab of some parallel devices).
Every other property error fails.
Prints LVS_VERDICT PASS|FAIL with the reasons; exit 0 = PASS.
"""
import collections, re, sys

SUPPLY = re.compile(r"^(p\d_)?(dvdd|dvss|vdd|vss|vsubs|vddd|vdd_?[35]v[03]|vss_?[35]v[03]|vss3v3|vdd5v0|vss5v0)$", re.I)


def val(x):
    m = re.match(r"^([-+0-9.eE]+)([a-zA-Z]*)$", x)
    sc = {"": 1, "u": 1e-6, "n": 1e-9, "p": 1e-12, "m": 1e-3}.get(m.group(2).lower(), 1)
    return float(m.group(1)) * sc


def parse(path):
    text = re.sub(r"\n\+", " ", open(path).read())
    subs, cur, top = {}, None, []
    for l in text.splitlines():
        t = l.split()
        if not t or t[0].startswith("*"):
            continue
        if t[0].lower() == ".subckt":
            cur = t[1]; subs[cur] = ([x for x in t[2:] if "=" not in x], []); continue
        if t[0].lower() == ".ends":
            cur = None; continue
        if t[0][0] in "XxMm":
            (subs[cur][1] if cur else top).append(t)
    return subs, top


def devices(subs, cell, netmap, prefix, out, depth=0):
    ports, body = subs[cell]
    for t in body:
        pos = [x for x in t[1:] if "=" not in x]
        model, nets = pos[-1], pos[:-1]
        props = dict(x.split("=", 1) for x in t[1:] if "=" in x)
        nets = [netmap.get(n, prefix + n) for n in nets]
        if re.match(r"[np]fet_\d\dv\d_dss$", model):
            out.append((model, val(props.get("W", props.get("w", "0"))), val(props.get("L", props.get("l", "0"))),
                        nets[0], nets[2], val(props.get("d_sab", "0")), val(props.get("s_sab", "0"))))
        elif model in subs and depth < 50:
            sub_ports = subs[model][0]
            devices(subs, model, dict(zip(sub_ports, nets)), prefix + t[0] + "/", out, depth + 1)


def classes(devs):
    c = collections.Counter()
    for m, w, l, d, s, dsab, ssab in devs:
        long_net, short_net = (d, s) if dsab >= ssab else (s, d)
        last = lambda n: n.split("/")[-1]
        c[(m, round(w * 1e9), round(l * 1e9), bool(SUPPLY.match(last(long_net))), bool(SUPPLY.match(last(short_net))))] += 1
    return c


def main():
    comp, lay, ref, top = sys.argv[1:5]
    txt = open(comp).read()
    reasons, ok = [], True
    if "Final result: Circuits match uniquely." not in txt:
        ok = False; reasons.append("final result is not 'Circuits match uniquely'")
    perr = re.findall(r"^ (\S+) circuit1: (\S+)\s+circuit2: (\S+)", txt, re.M)
    n_blocks = len(re.findall(r"with property errors|Property errors were found", txt))
    other = [p for p in perr if p[0] not in ("s_sab", "d_sab")]
    if other:
        ok = False; reasons.append(f"property errors on {sorted(set(p[0] for p in other))}")
    swap_only = True
    for blk in re.findall(r"(?:^ s_sab circuit1: (\S+)\s+circuit2: (\S+).*\n d_sab circuit1: (\S+)\s+circuit2: (\S+))", txt, re.M):
        s1, s2, d1, d2 = map(float, blk)
        if not (abs(s1 - d2) < 1e-12 and abs(d1 - s2) < 1e-12):
            swap_only = False
    sab = [p for p in perr if p[0] in ("s_sab", "d_sab")]
    if sab:
        ls, rs = parse(lay), parse(ref)
        ld, rd = [], []
        if top in ls[0]:
            devices(ls[0], top, {}, "", ld)
        else:
            for t in ls[1]:
                pos = [x for x in t[1:] if "=" not in x]; props = dict(x.split("=", 1) for x in t[1:] if "=" in x)
                if re.match(r"[np]fet_\d\dv\d_dss$", pos[-1]):
                    ld.append((pos[-1], val(props.get("w", "0")), val(props.get("l", "0")), pos[0], pos[2],
                               val(props.get("d_sab", "0")), val(props.get("s_sab", "0"))))
        devices(rs[0], top, {p: p for p in rs[0][top][0]}, "", rd)
        cl, cr = classes(ld), classes(rd)
        orient = cl == cr and len(ld) > 0
        reasons.append(f"{len(sab) // 2} d_sab/s_sab exchange report(s) in {n_blocks} block(s); exchanged exactly: "
                       f"{swap_only}; orientation check ({len(ld)} layout / {len(rd)} reference _dss devices): "
                       f"{'PASS' if orient else 'FAIL'}")
        if not (swap_only and orient):
            ok = False
            for k in sorted(set(cl) | set(cr)):
                if cl[k] != cr[k]:
                    reasons.append(f"  class {k}: layout {cl[k]} reference {cr[k]}")
    elif n_blocks:
        ok = False; reasons.append(f"{n_blocks} property-error block(s) without parsable values")
    print("LVS_VERDICT", "PASS" if ok else "FAIL", "|", "; ".join(reasons) or "no property errors")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
