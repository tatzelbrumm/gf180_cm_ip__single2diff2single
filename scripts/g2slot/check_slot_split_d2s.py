"""Identity check of the OUTPUT pad split at slot level (coordinator's go 2026-12-03 13:40, option (c)): the project top
before (slot_16 without XD2S + the unsplit output pad) and after (slot_16 with XD2S = d2s_slot + the pad part) must be
the same circuit, device by device and net by net, apart from what is declared below.

Method of g2-output-pad's check_split.py (macros/gf180mcu_IOPadDiff2Single/scripts/check_split.py, imported, not
edited): its read() / flatten() (parameters evaluated, undefined cells such as the pad cells and the glue / standard
cells are leaves) and its MAP of the unsplit pad's devices to the split (Xpad.* / Xslot.*), with Xpad -> XP1 and
Xslot -> XS.XD2S at the top. Every other device keeps its path. Per device the model, the sizes and the nets are compared,
the nets through one net map that must be a bijection with the top's ports mapped to themselves. 0 V sources that only
join two nets (slot pin names) are merged first, on both sides.

DECLARED (reported with counts, not hidden):
  - its five ADDED pad-part devices (XPIP XPIN XPDH1 XPDH2 XPS) exist only after the split;
  - its two identifications: XP1.ag == the slot net a (s16_an_1_a); XP1.en_bdp == XS.XD2S.en_bd;
  - the supply move of d2s_slot: vdd_5v0 / vss_5v0 / vdd_3v3 of the slot for the ring vdd5v0 / vss5v0 and the pad's
    always-on VDD (vddd) / VSS (vss3v3) before the split;
  - the input pad side and the rest of the slot are unchanged (compared as is);
  - l2s_rbus's dummies XS.XRR0/1/6/7 exist on both sides (added before this split) and are compared as is.
Usage: python3 -I scripts/g2slot/check_slot_split_d2s.py <old_top.spice> <old_slot_16.spice>"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
D2S = f"{ROOT}/macros/gf180mcu_IOPadDiff2Single"
sys.path.insert(0, f"{D2S}/scripts")
import check_split as CO          # noqa: E402  (g2-output-pad's, unchanged)
S2D = f"{ROOT}/macros/gf180mcu_IOPadSingle2Diff"
sys.path.insert(0, f"{S2D}/scripts")
import importlib.util             # noqa: E402
_spec = importlib.util.spec_from_file_location("check_split_s2d", f"{S2D}/scripts/check_split.py")
CI = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(CI)   # g2-input-pad's, for its file list only

TOP = "gf180_cm_ip__single2diff2single"
BLOCKS = [f"{ROOT}/macros/{m}/netlist/source/{m}.spice" for m in ("oa_core_pd", "bg_core_pd", "bias_dist_pd", "pad_ref_rb", "s16_ctrl")]
S2D_FILES = [f"{S2D}/netlist/source/{f}" for f in CI.COMMON] + [f"{S2D}/netlist/source/gf180mcu_IOPadSingle2Diff.spice",
                                                                   f"{S2D}/netlist/source/s2d_slot.spice"]
SRC = f"{D2S}/netlist/source"
OLD_D2S = [f"{SRC}/units.spice", f"{SRC}/bias_tree_pd.spice", f"{SRC}/d2s_mpdda_pd.spice", f"{SRC}/unsplit/gf180mcu_IOPadDiff2Single.spice"]
NEW_D2S = [f"{SRC}/units.spice", f"{SRC}/bias_tree_pd.spice", f"{SRC}/gf180mcu_IOPadDiff2Single.spice", f"{SRC}/d2s_slot.spice"]
SUPPLY_MOVE = {"vdd_5v0": "vdd5v0", "vss_5v0": "vss5v0", "vdd_3v3": "vddd"}


def mapped(path):
    if path.startswith("XP1."):
        r = CO.mapped(path[4:])
        return None if r is None else r.replace("Xpad.", "XP1.", 1).replace("Xslot.", "XS.XD2S.", 1)
    return path


def merged(devs, ports):
    """0 V sources (model '0', name V*) join two nets: union-find, a port name wins"""
    parent = {}
    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    keep = []
    for path, model, nets, sz in devs:
        if model == "0" and path.split(".")[-1][:1] in "Vv" and len(nets) == 2:
            a, b = find(nets[0].lower()), find(nets[1].lower())
            if a != b:
                if b in ports:
                    a, b = b, a
                parent[b] = a
            continue
        keep.append((path, model, nets, sz))
    return [(p, m, [find(n.lower()) for n in nets], sz) for p, m, nets, sz in keep]


def main(old_top, old_slot):
    old = CO.read([old_top, old_slot] + BLOCKS + S2D_FILES + OLD_D2S)
    new = CO.read([f"{ROOT}/netlist/source/{TOP}.spice", f"{ROOT}/macros/slot_16/netlist/source/slot_16.spice"]
                  + BLOCKS + S2D_FILES + NEW_D2S)
    ports = [p.lower() for p in old[TOP][0]]
    if [p.lower() for p in new[TOP][0]] != ports:
        print("FAIL: top ports differ"); return 1
    ro = merged(CO.flatten(old, TOP), set(ports))
    rn = merged(CO.flatten(new, TOP), set(ports))
    ident = {f"xp1.{k[5:].lower()}": v.lower().replace("xslot.", "xs.xd2s.") for k, v in CO.IDENT.items()}
    ident = {k: ("s16_an_1_a" if v == "a" else v) for k, v in ident.items()}
    added = {a.replace("Xpad.", "XP1.", 1) for a in CO.ADDED}
    moved, cand = {}, {}
    for path, model, nets, sz in rn:
        nets = [ident.get(n, n) for n in nets]
        if path.startswith("XS.XD2S."):
            nn = [SUPPLY_MOVE.get(n, n) for n in nets]
            for a, b in zip(nets, nn):
                if a != b:
                    moved[(a, b)] = moved.get((a, b), 0) + 1
            nets = nn
        cand[path] = (path, model, nets, sz)
    errs, R = [], {}
    for d in ro:
        k = mapped(d[0])
        if k is None:
            errs.append(f"old device without a mapping: {d[0]}"); continue
        R[k] = d
    for k in sorted(set(R) - set(cand)):
        errs.append(f"{R[k][0]} -> {k}: missing after the split")
    extra = sorted(set(cand) - set(R))
    for k in extra:
        if k not in added:
            errs.append(f"{k}: only after the split (not declared)")
    if set(extra) != added:
        errs.append(f"declared ADDED devices {sorted(added)}, found only-after {extra}")
    nmap, back = {}, {}
    for k in sorted(set(R) & set(cand)):
        r, c = R[k], cand[k]
        if str(r[1]).lower() != str(c[1]).lower():
            errs.append(f"{k}: model {r[1]} / {c[1]}")
        sr, sc = CO.canon_size(r[1], r[3]), CO.canon_size(c[1], c[3])
        if sr != sc:
            errs.append(f"{k}: sizes {sr} / {sc}")
        if len(r[2]) != len(c[2]):
            errs.append(f"{k}: {len(r[2])} / {len(c[2])} terminals"); continue
        for a, b in zip(r[2], c[2]):
            if nmap.setdefault(a, b) != b:
                errs.append(f"{k}: net {a} maps to {nmap[a]} and {b}")
            if back.setdefault(b, a) != a:
                errs.append(f"{k}: net {b} after the split comes from {back[b]} and {a}")
    for p in ports:
        if nmap.get(p, p) != p:
            errs.append(f"port {p} maps to {nmap[p]}")
    renamed = sorted((a, b) for a, b in nmap.items() if a != b)
    print(f"{'PASS' if not errs else 'FAIL'}: {len(R)} devices, {len(nmap)} nets, {len(errs)} mismatch(es); "
          f"declared: ADDED {sorted(added)}; identifications {sorted(ident.items())}; supply move on XS.XD2S "
          f"{sorted((f'{a}->{b}', n) for (a, b), n in moved.items())}")
    print(f"nets renamed by the split (old -> new): {renamed}")
    for e in errs[:40]:
        print("    " + e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
