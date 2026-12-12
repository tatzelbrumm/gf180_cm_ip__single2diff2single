#!/usr/bin/env python3
"""Per-sheet list of the dashed primitive frames to draw on the sheets under slot_16.sch (session l2-slot, owner
2026-12-03: primitives annotated as dashed frames in the IHP style, one frame around all instances of one primitive;
the primitives are those of phase 2 with the recommended options of S16_CORE_PARTITION.md section 4: decision 1 a,
decision 2 split, decision 3 split).

For each frame: the primitive cell, its sheet instances, the layout dummies it adds, the rectangle around its
instances (symbol extents + margin, xschem units) and whether that rectangle stays clear of the other instances of
the sheet; where it does not, the instances are not adjacent on the sheet and the frame would enclose others (listed;
the devices are not moved without the owner). Writes Markdown to stdout and, with an output directory, a preview of
each sheet with the frames drawn in the IHP style (P layer 10, dash=6, label above the top-left corner), exported by
xschem from a temporary copy (the sheets are not changed).

    python3 scripts/l2_slot/frame_list.py <sheets checkout> [<preview dir> [<rectangle list dir>]] > frames.md
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import prim_sheet_map as PM  # noqa: E402

# sheet -> [(primitive cell, [instance base names], layout dummies text, library / status)]
FRAMES = {
    # coordinator 2026-12-03 01:25 (owner: rearranged by the stretto stage; rule 0): l2-slot places the devices of
    # pmos_slot_switches, oa_nsmall_slot, bg_nsmall_slot and P0C / P2C as single transistors at the stretto stage;
    # the planned l1-pmos-arrays cells pmos_dist_switches, pmos_oa_core_misc and pmos_bg_startup are dropped.
    "oa_core_pd": [
        ("pmos_oa_core_mirror", ["P0", "P2", "P8", "DMPL", "DMPR", "DP0"], "DMPL, DMPR (ends), DP0 (P0's partner)", "accepted, l1-pmos-arrays (second contact row)"),
        ("l2s_p_w8l1nf2", ["P8C"], "", "single transistor, l2-slot (stretto stage; decision 2, coordinator 717ddc1a)"),
        ("l2s_p_w1l1", ["P0C"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_p_w2l1", ["P2C"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_su_oa", ["MS1A", "MS1B"], "", "existing, l2-slot (relaid: side by side, gates abutted)"),
        ("l2s_p_w1l1", ["SVPG"], "", "single transistor, l2-slot (stretto stage)"),
        ("oa_npair_slot", ["M10", "M11", "DN"], "DN", "accepted, l1-nmos-arrays"),
        ("oa_triode_slot", ["MCS", "MCL", "DT"], "DT", "accepted, l1-nmos-arrays"),
        ("l2s_n_w10l1", ["MC10"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_n_w10l1", ["MS2"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_n_w1l1", ["SKS"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_n_w0p5l2", ["MS3"], "", "single transistor, l2-slot (stretto stage)")],
    "bias_dist_pd": [
        ("pmos_dist_oa_mirror", ["PO0", "PO1", "PO2", "DPOL", "DPOR"], "DPOL, DPOR", "accepted, l1-pmos-arrays (second contact row)"),
        ("pmos_oa_cascodes", ["POC0", "POC1", "POC2"], "", "accepted, l1-pmos-arrays (POC0..2; P8C out, decision 2)"),
        ("pmos_dist_bg_mirror", ["PB0", "PB1", "PB2", "PBV", "DPBL", "DPBR"], "DPBL, DPBR", "accepted, l1-pmos-arrays (second contact row) (decision 1 a)"),
        ("pmos_dist_bg_cascodes", ["PBC0", "PBC1", "PBC2"], "", "accepted, l1-pmos-arrays (PBC0..2, gate vpcl)"),
        ("l2s_p_w12l1nf2", ["PBCV"], "", "single transistor, l2-slot (stretto stage; coordinator 01:48)"),
        ("l2s_p_w4l1", ["PS0"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_p_w4l1", ["PS1"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_p_w4l1", ["PS2"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_p_w1l1", ["TSP"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_p_w1l1", ["SPU"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_tsn", ["TSN"], "", "existing, l2-slot (relaid as a simple transistor)")],
    "bg_core_pd": [
        ("pmos_bg_mirror", ["PA", "PB", "DPL", "DPR"], "DPL, DPR", "accepted, l1-pmos-arrays (PA / PB, decision 1 a)"),
        ("pmos_bg_cascodes", ["PBC", "PAC"], "", "accepted, l1-pmos-arrays (PBC / PAC, decision 1 a)"),
        ("bg_npair_slot", ["NA", "NB", "DNP"], "DNP", "accepted, l1-nmos-arrays"),
        ("l2s_n_w10l1", ["MS2"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_n_w1l1", ["SKS"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_n_w0p5l2", ["MS3"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_su_bg", ["MS1A", "MS1B"], "", "existing, l2-slot (s16_bg)"),
        ("l2s_p_w1l1", ["SPG"], "", "single transistor, l2-slot (stretto stage)"),
        ("pnp8", ["Q1", "Q2"], "", "existing, passives (PNP, not a MOSFET)"),
        ("bg_res", ["RC", "R1A", "R1B", "R0", "DR0", "DR1", "DR2", "DR3"], "DR0..DR3", "existing, passives (resistors)")],
    "bias_tree_rb": [
        ("nmirror_tree_rb", ["NI", "NBP", "MDTN6", "MDTN7"], "MDTN6, MDTN7", "accepted, l1-nmos-arrays; nmirror_rb_slot retired"),
        ("pmos_tree_mirror", ["BP", "PBNC", "MDPBN"], "MDPBN", "accepted, l1-pmos-arrays (decision 3)"),
        ("l2s_n_w1l1", ["TGN"], "", "single transistor, l2-slot (stretto stage); nsw_tree_rb not built (coordinator 02:09)"),
        ("l2s_n_w1l1", ["TDN"], "", "single transistor, l2-slot (stretto stage); nsw_tree_rb not built (coordinator 02:09)"),
        ("l2s_n_w1l15", ["BNC"], "", "single transistor, l2-slot (stretto stage)"),
        ("l2s_tgp", ["TGP"], "", "existing, l2-slot")],
    "vcm_rb": [
        ("pmos_vcm_tail", ["MDT", "BT"], "MDT[1:0]", "accepted, l1-pmos-arrays (decision 3)"),
        ("pmos_rb_tubs", ["BA", "BB"], "", "accepted, l1-pmos-arrays"),
        ("nmirror_bd_slot", ["BD", "BM", "MDM"], "MDM[1:0]", "accepted, l1-nmos-arrays (MDM one device W 3 nf 2, as the sheet since fd5d2c48)"),
        ("l2s_n_w1l1", ["SPD"], "", "single transistor, l2-slot (stretto stage); nsw_vcm_rb not built (coordinator 02:09)"),
        ("capb_cb", ["CB"], "", "existing, passives (MOS capacitor)"),
        ("l2s_rvcm", [f"RVCM_{k}" for k in range(26)] + ["DRV0", "DRV1", "DRV2", "DRV3"], "DRV0..DRV3", "existing, l2-slot (resistor)")],
    "vref_s2d_rb": [
        ("nfold_rb_slot", ["F"], "", "accepted, l1-nmos-arrays (F only; no DFLD, no BNC)"),
        ("l2s_n_w2l6nf2", ["SF"], "", "single transistor, l2-slot, next to NI (decision 3; coordinator 02:09)"),
        ("l2s_n_w1l1", ["SPD"], "", "single transistor, l2-slot (stretto stage); nfold_vref_rb not built (coordinator 02:09)")],
    "bypass_rb": [
        ("capb_vcm", ["CBM"], "", "existing, passives (MOS capacitor)"),
        ("capb_vref", ["CBR"], "", "existing, passives (MOS capacitor)")],
    "slot_16": [
        ("l2s_pd", ["PDV", "PDR"], "", "existing, l2-slot"),
        ("l2s_do", [f"DO{k}" for k in range(12)], "", "existing, l2-slot"),
        ("l2s_rbus", ["RR0", "RR1", "RB0", "RB1", "RB2", "RB3", "RR6", "RR7"], "RR0, RR1, RR6, RR7", "existing, l2-slot (resistors; dummies on the sheet since g2-slot 6d458b1e)")],
}
SKIP_SYM = re.compile(r"(lab_pin|lab_wire|ipin|opin|iopin|title|noconn|launcher|code|devices/.*pin)")
MARGIN = 14



def is_dummy(name, text):
    """Is sheet instance `name` one of the dummies named in a FRAMES entry's text ("DN", "DR0..DR3", "MDT[1:0]")?"""
    base = re.sub(r"\[.*\]$", "", name)
    if base in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", re.sub(r"\[.*?\]|\(.*?\)", "", text)):
        return True
    for pre, a, b in re.findall(r"([A-Z]+)(\d+)\.\.[A-Z]+(\d+)", text):
        m = re.fullmatch(rf"{pre}(\d+)", base)
        if m and int(a) <= int(m.group(1)) <= int(b):
            return True
    return False


def pinned(cell):
    """The commit the phase 3 blocks pin the cell to (p3prims.LOCK), for the cell column."""
    import p3prims
    return f"; blocks pin {p3prims.LOCK[cell][0]}" if cell in p3prims.LOCK else ""

def main():
    mig = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else None
    fdir = sys.argv[3] if len(sys.argv) > 3 else None     # rectangle list: <sheet>.frames (xschem lines) + frames.json
    allf = []
    sys.path.insert(0, os.path.join(mig, "scripts", "g2slot"))
    import xs
    xs.ROOT = mig
    xs.RC = f"{mig}/macros/slot_16/schematic/xschem/xschemrc"
    L = ["| sheet | frame (primitive cell) | instances | sheet dummies among them | rectangle x1 y1 x2 y2 | "
         "adjacent? | cell |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for sheet, rel in PM.SHEETS:
        if sheet not in FRAMES:
            continue
        sch = os.path.join(mig, rel)
        els = [e for e in xs.read_sch(sch) if e["kind"] == "C" and not SKIP_SYM.search(e["sym"])]
        boxes = {}
        for e in els:
            name = e["props"].get("name", "?").strip('"')
            base = re.sub(r"\[.*\]$", "", name)
            base = re.sub(r"^X", "", base) if base.startswith("X") and base[1:2].isupper() else base
            boxes.setdefault(base, []).append((name, PM.sym_box(xs, e["sym"], e["x"], e["y"], e["rot"], e["flip"])))
        extra = []
        for cell, insts, dummies, lib in FRAMES[sheet]:
            got = [(n, b) for i in insts for (n, b) in boxes.get(i, [])]
            missing = [i for i in insts if i not in boxes]
            if not got:
                L.append(f"| {sheet} | `{cell}` | {', '.join(insts)} (not found: {', '.join(missing)}) | {dummies} | - | - | {lib} |")
                continue
            mine = {n for n, _ in got}
            others = [(n, bx) for lst in boxes.values() for (n, bx) in lst if n not in mine]

            def rect(cl):
                return (min(bx[0] for _, bx in cl) - MARGIN, min(bx[1] for _, bx in cl) - MARGIN,
                        max(bx[2] for _, bx in cl) + MARGIN, max(bx[3] for _, bx in cl) + MARGIN)

            def foreign(r):
                return sorted(n for n, bx in others if bx[0] < r[2] and bx[2] > r[0] and bx[1] < r[3] and bx[3] > r[1])

            # owner 2026-12-03 (question 6): a cell whose instances are scattered gets several small frames with the
            # same label. Greedy: merge the two clusters whose joint rectangle is smallest and holds no other
            # instance, until no such pair is left.
            cls = [[g] for g in got]
            while True:
                best = None
                for i in range(len(cls)):
                    for j in range(i + 1, len(cls)):
                        r = rect(cls[i] + cls[j])
                        if not foreign(r):
                            area = (r[2] - r[0]) * (r[3] - r[1])
                            if best is None or area < best[0]:
                                best = (area, i, j)
                if best is None:
                    break
                _, i, j = best
                cls[i] = cls[i] + cls[j]
                del cls[j]
            cls.sort(key=lambda c: (rect(c)[0], rect(c)[1]))
            nfr = len(cls)
            for k, cl in enumerate(cls, 1):
                x1, y1, x2, y2 = rect(cl)
                fo = foreign((x1, y1, x2, y2))
                tag = cell if nfr == 1 else f"{cell} ({k}/{nfr})"
                adj = ("yes" if nfr == 1 else f"split, frame {k} of {nfr}") if not fo else \
                    "**no**: the rectangle also holds " + ", ".join(fo)
                names = ", ".join(n for n, _ in cl)
                dm = ", ".join(n for n, _ in cl if is_dummy(n, dummies))
                if k == 1 and missing:
                    names += f" (not on the sheet: {', '.join(missing)})"
                L.append(f"| {sheet} | `{tag}` | {names} | {dm} | {x1:g} {y1:g} {x2:g} {y2:g} | "
                         f"{adj} | {lib}{pinned(cell)} |")
                extra.append(f"P 10 5 {x1:g} {y1:g} {x2:g} {y1:g} {x2:g} {y2:g} {x1:g} {y2:g} {x1:g} {y1:g} {{dash=6}}")
                extra.append(f"T {{[P] {tag}}} {x1 + 5:g} {y1 - 22:g} 0 0 0.25 0.25 {{layer=10}}")
        if fdir and extra:
            os.makedirs(fdir, exist_ok=True)
            with open(os.path.join(fdir, f"{sheet}.frames"), "w") as f:
                f.write(f"* frames for {rel} (owner: IHP style, layer 10, dash=6, '[P] cell (k/n)'); append to the sheet\n")
                f.write("\n".join(extra) + "\n")
            allf.extend(dict(sheet=sheet, file=rel, label=extra[i + 1].split("{")[1].split("}")[0],
                             polygon=extra[i], text=extra[i + 1]) for i in range(0, len(extra), 2))
        if outdir and extra:
            os.makedirs(outdir, exist_ok=True)
            PM.render(xs, mig, sch, extra, os.path.join(outdir, f"{sheet}_frames.svg"),
                      os.path.join(outdir, f"{sheet}_frames.png"), suffix="_frames_preview")
    print("\n".join(L))
    if fdir:
        import json
        with open(os.path.join(fdir, "frames.json"), "w") as f:
            import subprocess
            rev = subprocess.run(["git", "-C", mig, "rev-parse", "--short=8", "HEAD"], capture_output=True,
                                 text=True).stdout.strip()
            json.dump(dict(sheets_commit=rev, frames=allf), f, indent=1)


if __name__ == "__main__":
    main()
