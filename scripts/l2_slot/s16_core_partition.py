#!/usr/bin/env python3
"""s16_core against the drawn schematic sheets (session l2-slot, repartition task phase 1, 2026-12-03).

Netlists the drawn sheets of a `migration` checkout with g2-slot's own helper (scripts/g2slot/xs.py: xschem, the
sheets' rc) and compares them device by device with the current s16_core (scripts/l2_slot/s16_core_ref.py, the LVS
reference that the layout matches) and with the layout primitives that hold each device (LAYOUT below, checked
against the primitives' own netlists in scripts/l2_slot/.cache). Writes the tables of S16_CORE_PARTITION.md
(section 2 to 5) to stdout as Markdown.

    git worktree add --detach /tmp/mig origin/migration
    python3 scripts/l2_slot/prims.py fetch
    python3 scripts/l2_slot/s16_core_partition.py /tmp/mig > tables.md
"""
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s16_core_ref as REF  # noqa: E402
import prims  # noqa: E402

# slot_16 sheet (XOA, XD, XR, XBG) and pad_ref_rb sheet (Xt, Xc, Xr, Xb): sheet port -> s16_core net
PORTMAP = {
    "oa_core_pd": {"vdd": "vdd", "vss": "vss", "vpg": "vpg_oa", "vpc": "vpc_oa", "en": "oa5", "en_b": "oa5_b"},
    "bias_dist_pd": {"vdd": "vdd", "vss": "vss", "vpg_oa": "vpg_oa", "vpc_oa": "vpc_oa", "vpg_bg": "vpg_bg",
                     "vpc_bg": "vpc_bg", "iout0": "iout0", "iout1": "iout1", "iout2": "iout2", "ivcm": "ivcm",
                     "en0_b": "en5_b", "en1_b": "en5_b", "en2_b": "en5_b", "selbg": "selbg", "selbg_b": "selbg_b"},
    "bg_core_pd": {"vdd": "vdd", "vss": "vss", "vpg": "vpg_bg", "vpc": "vpc_bg", "en": "bg5", "en_b": "bg5_b"},
}
RB = {"vdd": "vdd", "vss": "vss", "iref": "iout0", "ivcm": "ivcm", "vcm": "vcm_rb", "vref": "vref_rb", "en": "en5",
      "en_b": "en5_b"}
# slot_16 sheet net -> s16_core net (where the names differ)
SLOTNET = {"irb": "iout0", "s16_an_0_iref": "iout1", "s16_an_1_iref": "iout2", "bs5": "selbg", "bs5_b": "selbg_b",
           "vdd_5v0": "vdd", "vss_5v0": "vss"}
# sheet instance -> s16_core device name, where they differ
RENAME = {("vcm_rb", "SPD"): "SPDC", ("vref_s2d_rb", "SPD"): "SPDR"}
# s16_core device -> (layout instance in s16_core.py, primitive cell, device name in the primitive's netlist)
LAYOUT = {
    "NI": ("R1", "nmirror_rb_slot", "M0"), "NBP": ("R1", "nmirror_rb_slot", "M1"), "SF": ("R1", "nmirror_rb_slot", "M2"),
    "DNRB": ("R1", "nmirror_rb_slot", "M3"),
    "BD": ("R2", "nmirror_bd_slot", "M0"), "BM": ("R2", "nmirror_bd_slot", "M1"), "DNBD": ("R2", "nmirror_bd_slot", "M2"),
    "BP": ("R5", "pmos_rb_tails", "MBP_0"), "BT": ("R5", "pmos_rb_tails", "MBT_1"),
    "PBNC": ("R5", "pmos_rb_tails", "MPBNC_2"), "DTL": ("R5", "pmos_rb_tails", "MTD0, MTD1"),
    "BA": ("R6", "pmos_rb_tubs", "MBA"), "BB": ("R6", "pmos_rb_tubs", "MBB"),
    "BNC": ("R3", "nfold_rb_slot", "M0"), "DFLD": ("R3", "nfold_rb_slot", "M1"), "F": ("R3", "nfold_rb_slot", "M2"),
    "CB": ("R7", "capb_cb", "XC0"),
    "TGN": ("R4", "nsw_rb_slot", "M0"), "TDN": ("R4", "nsw_rb_slot", "M1"), "SPDC": ("R4", "nsw_rb_slot", "M2"),
    "SPDR": ("R4", "nsw_rb_slot", "M3"), "TGP": ("R8", "l2s_tgp", "MTGP"),
    "P0": ("A", "pmos_oa_mirror", "MP0_*"), "P2": ("A", "pmos_oa_mirror", "MP2_*"), "P8": ("A", "pmos_oa_mirror", "MP8_*"),
    "PO0": ("A", "pmos_oa_mirror", "MPO0_*"), "PO1": ("A", "pmos_oa_mirror", "MPO1_*"),
    "PO2": ("A", "pmos_oa_mirror", "MPO2_*"), "DOAE": ("A", "pmos_oa_mirror", "MDE*"),
    "DOAP0": ("A", "pmos_oa_mirror", "MDP0_*"),
    "MS1A": ("M", "l2s_su_oa", "MMS1A"), "MS1B": ("M", "l2s_su_oa", "MMS1B"),
    "DTRI": ("B", "oa_triode_slot", "M0"), "MCS": ("B", "oa_triode_slot", "M1"), "MCL": ("B", "oa_triode_slot", "M2"),
    "TSN": ("G", "l2s_tsn", "M*"),
    "M10": ("C", "oa_npair_slot", "M0"), "M11": ("C", "oa_npair_slot", "M1"), "DNPR": ("C", "oa_npair_slot", "M2"),
    "MC10": ("D", "oa_nsmall_slot", "M0"), "SKS": ("D", "oa_nsmall_slot", "M1"), "MS2": ("D", "oa_nsmall_slot", "M2"),
    "MS3": ("D", "oa_nsmall_slot", "M3"),
    "POC0": ("E", "pmos_oa_cascodes", "MPOC0"), "POC1": ("E", "pmos_oa_cascodes", "MPOC1"),
    "POC2": ("E", "pmos_oa_cascodes", "MPOC2"), "P8C": ("E", "pmos_oa_cascodes", "MP8C"),
    "P0C": ("E", "pmos_oa_cascodes", "MP0C"), "P2C": ("E", "pmos_oa_cascodes", "MP2C"),
    "PS0": ("F", "pmos_slot_switches", "MPS0"), "PS1": ("F", "pmos_slot_switches", "MPS1"),
    "PS2": ("F", "pmos_slot_switches", "MPS2"), "SVPG": ("F", "pmos_slot_switches", "MSVPG"),
    "SPG": ("F", "pmos_slot_switches", "MSPG"), "TSP": ("F", "pmos_slot_switches", "MTSP"),
    "SPU": ("F", "pmos_slot_switches", "MSPU"),
}
# sheet devices that are not in s16_core: where they are now
ELSEWHERE = {
    ("bias_dist_pd", "PB0"): "s16_bg `pmos_bg_mirror` (J), common centroid with bg_core_pd PA / PB",
    ("bias_dist_pd", "PB1"): "s16_bg `pmos_bg_mirror` (J)", ("bias_dist_pd", "PB2"): "s16_bg `pmos_bg_mirror` (J)",
    ("bias_dist_pd", "PBV"): "s16_bg `pmos_bg_mirror` (J)",
    ("bias_dist_pd", "PBC0"): "s16_bg `pmos_bg_leg_cascodes` (H)", ("bias_dist_pd", "PBC1"): "s16_bg `pmos_bg_leg_cascodes` (H)",
    ("bias_dist_pd", "PBC2"): "s16_bg `pmos_bg_leg_cascodes` (H)",
    ("bias_dist_pd", "PBCV"): "s16_bg `pmos_bg_cascodes` (I), with bg_core_pd PBC / PAC",
    ("vcm_rb", "RVCM"): "s16_bg `l2s_rvcm` (RV), 26 stripes + 4 dummy stripes",
    ("bypass_rb", "CBM"): "slot_16 `capb_vcm` at (315.13, 148.23), outside the art box",
    ("bypass_rb", "CBR"): "slot_16 `capb_vref` at (269.93, 136.23), outside the art box",
    ("bias_tree_rb", "MDTN6"): "not drawn (the layout's DNRB stands for MDTN7 only)",
    ("bias_tree_rb", "MDTN7"): "drawn as DNRB (`nmirror_rb_slot` M3: W 2.4 L 6, gate ni)",
    ("bias_tree_rb", "MDPBN"): "drawn as DTL (`pmos_rb_tails` MTD0 + MTD1: 2 x W 4 L 4, gate vbp)",
    ("vcm_rb", "MDT"): "not drawn",
    ("vcm_rb", "MDM"): "drawn as DNBD (`nmirror_bd_slot` M2: one W 3 L 6, gate bd), not 2 x W 2",
}
MACROS = [("oa_core_pd", "oa_core_pd"), ("bias_dist_pd", "bias_dist_pd"), ("bias_tree_rb", "pad_ref_rb"),
          ("vcm_rb", "pad_ref_rb"), ("vref_s2d_rb", "pad_ref_rb"), ("bypass_rb", "pad_ref_rb"), ("bg_core_pd", "bg_core_pd")]


def sheets(mig):
    sys.path.insert(0, os.path.join(mig, "scripts", "g2slot"))
    import xs
    xs.ROOT = mig
    xs.RC = f"{mig}/macros/slot_16/schematic/xschem/xschemrc"
    out = {}
    for cell, folder in MACROS:
        net = xs.xschem_netlist(f"{mig}/macros/{folder}/schematic/xschem/{cell}.sch")
        out[cell] = xs.read_spice(net)[cell]
    top = xs.read_spice(xs.xschem_netlist(f"{mig}/macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch"))["pad_ref_rb"]
    return out, top


def wln(p):
    g = lambda *k: next((p[x] for x in k if x in p), None)  # noqa: E731
    w, l, nf, m = g("w", "c_width", "r_width"), g("l", "c_length", "r_length"), g("nf"), g("m")
    f = lambda v: "" if v is None else (f"{v * 1e6:g}" if isinstance(v, float) and v < 1e-3 else f"{v:g}")  # noqa: E731
    s = f"{f(w)} / {f(l)}"
    if nf not in (None, 1, 1.0):
        s += f" / {f(nf)}"
    if m not in (None, 1, 1.0):
        s += f" x{f(m)}"
    return s


def main():
    mig = sys.argv[1]
    sh, prtop = sheets(mig)
    core = {d[0]: dict(nodes=list(d[1:5]), model=d[5], w=d[6], l=d[7], nf=d[8]) for d in REF.DEV}
    core.update({c[0]: dict(nodes=[c[1], c[2]], model=c[3], w=c[4], l=c[5], nf=1) for c in REF.CAPS})
    # pad_ref_rb sub-sheets: their ports -> s16_core nets through Xt / Xc / Xr / Xb
    subports = {}
    for iname, inst in prtop["insts"].items():
        if inst["cell"] in ("bias_tree_rb", "vcm_rb", "vref_s2d_rb", "bypass_rb"):
            subports[inst["cell"]] = {p: RB.get(n, n) for p, n in zip(sh[inst["cell"]]["ports"], inst["nodes"])}
    # every primitive device named in LAYOUT exists in that primitive's netlist
    for dev, (_, cell, local) in LAYOUT.items():
        txt = open(prims.path(cell, "net")).read() if os.path.exists(prims.path(cell, "net")) else ""
        if not txt:
            p = os.path.join(prims.ROOT, "macros", "s16_core", "layout", "klayout", "prims", cell + ".cdl")
            txt = open(p).read() if os.path.exists(p) else ""
        for nm in local.split(", "):
            pat = re.escape(nm).replace(r"\*", r"\S*")
            assert re.search(rf"^{pat}\s", txt, re.M), (dev, cell, nm)
    used = set()
    L = []
    for cell, folder in MACROS:
        pm = PORTMAP.get(cell) or subports[cell]
        s = sh[cell]
        ports = ", ".join(f"`{p}` = `{pm.get(p, p)}`" if pm.get(p, p) != p else f"`{p}`" for p in s["ports"])
        L += [f"### {cell} (`macros/{folder}/schematic/xschem/{cell}.sch`, {len(s['insts'])} instances)", "",
              f"Ports (sheet = s16_core net): {ports}.", "",
              "| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | "
              "W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        imap = collections.OrderedDict()   # internal sheet net -> s16_core net (first match)
        rows = []
        for iname, inst in s["insts"].items():
            base = re.sub(r"\[\d+\]$", "", iname.lstrip("Xx"))
            base_rv = re.sub(r"_\d+$", "", base) if base.startswith("RVCM") else base
            nodes = [pm.get(n, n) for n in inst["nodes"]]
            cname = RENAME.get((cell, base), base)
            c = core.get(cname)
            if cell == "bg_core_pd" and base != "SPG":
                continue
            if c is None:
                where = ELSEWHERE.get((cell, base_rv)) or ELSEWHERE.get((cell, re.sub(r"\d+$", "", base_rv)), "missing")
                rows.append((iname, inst["cell"], wln(inst["params"]), " ".join(nodes), "-", "", "", where, "not in s16_core"))
                continue
            used.add(cname)
            cn = c["nodes"]
            ok = True
            for a, b in zip(nodes, cn):
                if a in pm.values() or a in ("vdd", "vss"):
                    ok &= a == b
                else:
                    ok &= imap.setdefault(a, b) == b
            pp = inst["params"]
            sw, sl, snf = pp.get("w") or pp.get("c_width"), pp.get("l") or pp.get("c_length"), pp.get("nf", 1)
            same_size = abs(sw * 1e6 - c["w"]) < 1e-6 and abs(sl * 1e6 - c["l"]) < 1e-6
            st = []
            if not same_size:
                st.append("size differs")
            if not ok:
                st.append("nets differ")
            if snf is not None and int(round(snf)) != int(c["nf"]):
                st.append(f"nf {int(round(snf))} -> {c['nf']}")
            if cname != base:
                st.append(f"renamed {base} -> {cname}")
            inst_, prim, local = LAYOUT.get(cname, ("?", "?", "?"))
            rows.append((iname, inst["cell"], wln(inst["params"]), " ".join(nodes), cname,
                         f"{c['w']:g} / {c['l']:g}" + (f" / {c['nf']}" if c["nf"] != 1 else ""), " ".join(cn),
                         f"{inst_}: `{prim}` ({local})", "; ".join(st) or "same"))
        rv = [r for r in rows if r[0].startswith("XRVCM_")]
        if rv:     # one row for the resistor string
            k = rows.index(rv[0])
            rows = [r for r in rows if r not in rv]
            rows.insert(k, (f"XRVCM_0..{len(rv) - 1}", rv[0][1], rv[0][2] + f" each, {len(rv)} in series",
                            f"ivcm ... vss (taps `rvcm_9`, `gh` named on the sheet)", "-", "", "", rv[0][7], rv[0][8]))
        for r in rows:
            L.append("| " + " | ".join(str(x) for x in r) + " |")
        diff = [f"`{a}` -> `{b}`" for a, b in imap.items() if a != b]
        if diff:
            L += ["", "Internal nets, sheet -> s16_core: " + ", ".join(diff) + "."]
        L.append("")
    extra = [d for d in core if d not in used]
    L += ["### s16_core devices in no sheet", "",
          "| s16_core device | model | W / L / nf | d g s b | layout: instance, primitive | what it is |",
          "| --- | --- | --- | --- | --- | --- |"]
    WHAT = {"DOAE": "row-end dummies of the OA mirror array (6 x 4 / 4, all vdd)",
            "DOAP0": "second finger of P0's pair slot (P0 has one unit): off device vpg_oa - vdd, gate vdd",
            "DNPR": "end dummies of the M10 / M11 row, on vres (gate vnc)",
            "DTRI": "end dummies of the MCS / MCL triode row, all on vbr",
            "DNRB": "end dummies of the NI / NBP / SF row, gate ni (stands for the sheet's MDTN7)",
            "DNBD": "end dummies of the BD / BM row, gate bd (stands for the sheet's MDM[0:1])",
            "DFLD": "end dummies of the F / BNC row, on vdd, gate vbnc",
            "DTL": "end dummies of the BP / BT / PBNC row, gate vbp (stands for the sheet's MDPBN)",
            "SPG": "bg_core_pd's SPG (the sheet has it; it sits in s16_core's switch cell)"}
    for d in extra:
        c = core[d]
        inst_, prim, local = LAYOUT.get(d, ("?", "?", "?"))
        L.append(f"| {d} | {c['model']} | {c['w']:g} / {c['l']:g}" + (f" / {c['nf']}" if c["nf"] != 1 else "") +
                 f" | {' '.join(c['nodes'])} | {inst_}: `{prim}` ({local}) | {WHAT.get(d, '')} |")
    # primitives and the macros their devices belong to
    owner = {}
    for cell, _ in MACROS:
        for iname in sh[cell]["insts"]:
            base = re.sub(r"\[\d+\]$", "", iname.lstrip("Xx"))
            owner[RENAME.get((cell, base), base)] = cell if cell != "bg_core_pd" or base == "SPG" else owner.get(base)
    byprim = collections.OrderedDict()
    for d, (inst_, prim, _) in LAYOUT.items():
        byprim.setdefault((inst_, prim), []).append(f"{d} ({owner.get(d) or 'dummy'})")
    L += ["", "### Layout primitives of s16_core and the sheets their devices come from", "",
          "| instance | primitive | devices (sheet) | sheets mixed |", "| --- | --- | --- | --- |"]
    for (inst_, prim), devs in byprim.items():
        ms = sorted({re.search(r"\((\w+)\)", x).group(1) for x in devs} - {"dummy"})
        L.append(f"| {inst_} | `{prim}` | {', '.join(devs)} | {len(ms)}: {', '.join(ms)} |")
    print("\n".join(L))


if __name__ == "__main__":
    main()
