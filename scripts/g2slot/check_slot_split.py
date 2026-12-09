"""Identity check of the input-pad split at slot level (coordinator 2026-12-03 04:35): the project top before the split
(old slot_16 + the unsplit input pad) and after it (new slot_16 with s2d_slot + the pad part) must be the same circuit,
device by device and net by net.

Method of g2-input-pad's check_split.py (macros/gf180mcu_IOPadSingle2Diff/scripts/check_split.py, imported, not edited):
both tops are flattened to primitive devices with its flatten() (the pad cell gf180_cm_io__asig_in and every glue /
standard cell without a netlist here are leaves); the input pad's devices are mapped by its ref_path() (Xa.Xs.XA1 ->
Xpad.XA1, Xa.Xs.<dev> -> Xslot.<dev>, ...), with Xpad -> XP0 and Xslot -> XS.XS2D at the top; every other device keeps
its path. Per device the model, the sizes (check_xschem.norm_params) and the nets are compared, the nets through one
net map that must be a bijection with the top's ports mapped to themselves.
0 V sources that only join two nets (slot pin names) are merged into one net before the comparison, on both sides
(they become instances of a leaf cell JOIN in temporary copies, because the parser drops V elements).

ONE DECLARED DIFFERENCE (the coordinator's net plan): s2d_slot runs on the slot's vdd_5v0 / vss_5v0; before the split
these devices sat in the pad on the ring DVDD / DVSS (vdd5v0 / vss5v0 at the top). For the devices under XS.XS2D the
check maps vdd_5v0 -> vdd5v0 and vss_5v0 -> vss5v0 and counts them (reported, not hidden).
LATER ADDITIONS (not part of the split): l2s_rbus's dummy stripes XRR0 / 1 / 6 / 7 in slot_16 (2026-12-03 05:45); they are
listed, checked to have every terminal on vss_5v0, and not compared.
The sheets follow from their sources: scripts/g2slot/check_sheets.py (slot_16, the top) and g2-input-pad's
check_split.py --sheet (s2d_sys.sch with s2d_slot and the pad part).
Usage: python3 scripts/g2slot/check_slot_split.py <old_top.spice> <old_slot_16.spice> [<new_top.spice> <new_slot_16.spice>]
(new side default: the current netlists. Since the output pad split (2026-12-03) the state right after this split is
results/split_d2s/*_before_d2s_split.spice; the output split itself is proven by check_slot_split_d2s.py.)"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
PADS = f"{ROOT}/macros/gf180mcu_IOPadSingle2Diff"
sys.path.insert(0, f"{PADS}/scripts")
import check_split as CS        # noqa: E402  (g2-input-pad's, unchanged)
import check_xschem as C        # noqa: E402
import gen_xschem as G          # noqa: E402

TOP = "gf180_cm_ip__single2diff2single"
BLOCKS = [f"{ROOT}/macros/{m}/netlist/source/{m}.spice" for m in ("oa_core_pd", "bg_core_pd", "bias_dist_pd", "pad_ref_rb", "s16_ctrl")]
PAD_SRC = f"{PADS}/netlist/source"
SUPPLY_MOVE = {"vdd_5v0": "vdd5v0", "vss_5v0": "vss5v0"}
# devices added to slot_16 after the split, not part of it (reported and counted, not compared): l2s_rbus's layout dummy
# stripes (owner decision 4, coordinator 2026-12-03 05:45), every terminal on vss_5v0
ADDED_AFTER = {f"XS.XRR{i}" for i in (0, 1, 6, 7)}


def parse(files):
    """the parser drops V elements; a 0 V source that joins two nets becomes an instance of the leaf cell JOIN in a
    temporary copy (the netlists themselves are not changed), so that it survives flattening and is merged below"""
    import tempfile
    d = tempfile.mkdtemp(prefix="slot_split_")
    out = []
    for i, f in enumerate(files):
        t = open(f).read()
        t = re.sub(r"^V(\S+) (\S+) (\S+) 0\s*$", r"XVJ\1 \2 \3 JOIN", t, flags=re.M)
        q = os.path.join(d, f"{i}_{os.path.basename(f)}")
        open(q, "w").write(t)
        out.append(q)
    return G.parse(out, "/")


def merge_joins(devs, ports):
    """drop 0 V sources and merge the two nets each joins (union-find); a port name wins as the representative"""
    parent = {}
    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    keep = []
    for path, model, nets, p in devs:
        if str(model).upper() == "JOIN":
            a, b = find(nets[0].lower()), find(nets[1].lower())
            if a != b:
                if b in ports:
                    a, b = b, a
                parent[b] = a
            continue
        keep.append((path, model, nets, p))
    return [(path, model, [find(n.lower()) for n in nets], p) for path, model, nets, p in keep], {}


def mapped(path):
    if path.startswith("XP0."):
        r = CS.ref_path(path[4:])
        if r is None:
            return None
        return r.replace("Xpad.", "XP0.", 1).replace("Xslot.", "XS.XS2D.", 1)
    return path


def main(old_top, old_slot, new_top=None, new_slot=None):
    pad_common = [f"{PAD_SRC}/{f}" for f in CS.COMMON]
    old = parse([old_top, old_slot] + BLOCKS + pad_common + [f"{PAD_SRC}/unsplit/gf180mcu_IOPadSingle2Diff.spice"])
    new = parse([new_top or f"{ROOT}/netlist/source/{TOP}.spice", new_slot or f"{ROOT}/macros/slot_16/netlist/source/slot_16.spice"] + BLOCKS
                + pad_common + [f"{PAD_SRC}/gf180mcu_IOPadSingle2Diff.spice", f"{PAD_SRC}/s2d_slot.spice"])
    ports = [p.lower() for p in old[TOP]["pins"]]
    if [p.lower() for p in new[TOP]["pins"]] != ports:
        print("FAIL: top ports differ"); return 1
    ro, _ = merge_joins(CS.flatten(old, TOP), set(ports))
    rn, _ = merge_joins(CS.flatten(new, TOP), set(ports))
    moved = 0
    cand = {}
    for path, model, nets, p in rn:
        if path.startswith("XS.XS2D."):
            nn = [SUPPLY_MOVE.get(n, n) for n in nets]
            moved += nn != nets
            nets = nn
        cand[path] = (path, model, nets, p)
    R = {}
    errs = []
    for d in ro:
        k = mapped(d[0])
        if k is None:
            errs.append(f"old device without a mapping: {d[0]}")
        R[k] = d
    for k in sorted(set(R) - set(cand) - {None}):
        errs.append(f"{R[k][0]} -> {k}: missing after the split")
    added = sorted(set(cand) & ADDED_AFTER)
    for k in added:
        if set(n for n in cand[k][2]) != {"vss_5v0"}:
            errs.append(f"{k}: declared dummy, but not every terminal on vss_5v0: {cand[k][2]}")
    for k in sorted(set(cand) - set(R) - ADDED_AFTER):
        errs.append(f"{k}: only after the split")
    nmap, back = {}, {}
    for k in sorted(set(R) & set(cand) - ADDED_AFTER):
        r, c = R[k], cand[k]
        if str(r[1]).lower() != str(c[1]).lower():
            errs.append(f"{k}: model {r[1]} / {c[1]}")
        pr, pc = C.norm_params(r), C.norm_params(c)
        for key in sorted(set(pr) | set(pc)):
            a, b = pr.get(key), pc.get(key)
            if isinstance(a, float) and isinstance(b, float):
                if abs(a - b) > 1e-9 * max(abs(a), abs(b), 1e-18):
                    errs.append(f"{k}: {key} {a} / {b}")
            elif a != b:
                errs.append(f"{k}: {key} {a} / {b}")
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
          f"declared supply move applied to {moved} devices of XS.XS2D (vdd_5v0 / vss_5v0 -> ring vdd5v0 / vss5v0); "
          f"declared later additions (dummies, not compared): {added or 'none'}")
    print(f"internal nets renamed by the split (old -> new): {renamed}")
    for e in errs[:40]:
        print("    " + e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
