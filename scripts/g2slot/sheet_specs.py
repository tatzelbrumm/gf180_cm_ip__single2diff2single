"""Per-sheet edits for port_sheets.py: which IHP template sheet, which instances map / go, net renames, added pins,
instances and wires. Coordinates are xschem units of the template sheet."""
import os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
T = "macros/{0}/schematic/xschem/{1}.sch"
def note(lines, x=60, y=-1220, size=0.3):
    """text records, one per line, 26 units apart"""
    lines = [l for t in lines for l in t.split("\n")]
    return [f"T {{{t}}} {x} {y + 26 * i} 0 0 {size} {size} {{}}" for i, t in enumerate(lines)]
PORTED = ("Ported from the hand-drawn IHP sheet (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, claude/c4-replica-bias)\n"
          "by scripts/g2slot/port_sheets.py: same placement and wiring, gf180 devices and sizes from {0}.")
SPECS = {
    "oa_core_pd": dict(
        template=T.format("oa_core_pd", "oa_core_pd"),
        src=f"{R}/macros/oa_core_pd/netlist/source/oa_core_pd.spice",
        out=f"{R}/macros/oa_core_pd/schematic/xschem/oa_core_pd.sch",
        inst={"MS1_0": "MS1A", "MS1_1": "MS1B", **{f"MS1_{i}": None for i in range(2, 8)},
              "MDUM0": None, "MDUM1": None, "MDUM2": None, "PO": None, "POC": None},
        nets={"en_3v3": "en", "en_3v3_b": "en_b", "co": None, "iout": None},
        add_pins=[("vpg", "opin", 1000, -660, 0, 0), ("vpc", "opin", 1000, -620, 0, 0)],
        # start-up chain: two 0.5/50 um devices instead of IHP's eight; trunks shortened to them
        add_wires=[(1100, -960, 1100, -880, "en_b"), (1160, -1010, 1180, -1010, "vdd"), (1180, -1010, 1180, -880, "vdd"),
                   (1160, -830, 1160, -800, "ks")],
        add_labels=[("ms1", 1160, -920, 1), ("ks", 1160, -800, 1)],
        drop_raw=[r"^P 10 5 880 -1070", r"^\[R\]|^T \{\[R\]", r"^T \{(oa_core_pd:|iout:|Disabled:|Source:|\[E\] enable \(en_3v3|Since 2026|MS1 \(0.5u|8 x 0.5u)",
                  r"^P 10 5 1290 -1070", r"^T \{\[D\]|^T \{D = S", r"^T \{\[S1\]", r"^P 10 5 1040 -1070"],
        texts=note(["oa_core_pd (gf180mcuD, 6 V devices): Oguey-Aebischer reference core, about 5 uA; vpg / vpc are the gate lines of its",
                    "PMOS mirror and cascode, which bias_dist_pd copies into the reference legs (the IHP output leg PO / POC moved there).",
                    "en / en_b: enable from s16_ctrl (vdd_5v0 levels). Disabled: MS1A / MS1B off, SKS pulls ks to vss, SVPG pulls vpg to vdd: core off.",
                    PORTED.format("macros/oa_core_pd/netlist/source/oa_core_pd.spice") + " No dummies."])
              + ["T {MS1 = 2 x 0.5 / 50 um in series [S1]} 126 -870 0 0 0.2 0.2 {}",
                 "T {[S1] start-up MS1 (MS1A, MS1B)} 1045 -1110 0 0 0.3 0.3 {layer=10}",
                 "T {2 x pfet_06v0 0.5 / 50 um, vdd to ks, gates en_b} 1045 -1088 0 0 0.2 0.2 {layer=10}",
                 "P 10 5 1040 -1070 1250 -1070 1250 -760 1040 -760 1040 -1070 {dash=6}"],
    ),
    "vref_s2d_rb": dict(
        template=T.format("vref_s2d_rb", "vref_s2d_rb"),
        src=f"{R}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice",
        out=f"{R}/macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch",
        inst={"F1": "F", "F2": None, "F3": None, "F4": None, "MDC[3:0]": None, "MDCX[2:0]": None},
        nets={"en_3v3_b": "en_b"},
        drop_raw=[r"^T \{(?!\[)", r"^P 10 5 585 -320", r"^T \{\[DM\]"],
        texts=note(["vref_s2d_rb (gf180mcuD): the S2D pad's vref = vbnc - Vgs(F), F a source follower (nfet_06v0 40/2 um, nf 4) on vdd,",
                    "loaded by SF (gate ni, a copy of the tree's NMOS current); SPD pulls vref to vss when disabled (en_b high).",
                    PORTED.format("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice") + " F drawn once (IHP: 4 x F1..F4), no dummies."], y=-860),
    ),
    "bypass_rb": dict(
        template=None,
        src=f"{R}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice",
        out=f"{R}/macros/pad_ref_rb/schematic/xschem/bypass_rb.sch",
        add_pins=[("vss", "iopin", 100, -100, 0, 1), ("vcm", "iopin", 100, -400, 0, 1), ("vref", "iopin", 100, -460, 0, 1)],
        add_inst=[("CBM", 300, -220, 0, 0), ("CBR", 500, -220, 0, 0)],
        add_wires=[(100, -400, 300, -400, "vcm"), (300, -400, 300, -250, "vcm"), (100, -460, 500, -460, "vref"),
                   (500, -460, 500, -250, "vref"), (100, -100, 600, -100, "vss"), (300, -190, 300, -100, "vss"),
                   (500, -190, 500, -100, "vss")],
        texts=note(["bypass_rb (gf180mcuD): bypass capacitors of the replica outputs, cap_nmos_06v0_b (gate on the node, body on vss):",
                    "CBM 24 x 24 um on vcm, CBR 36 x 36 um on vref. Drawn after the IHP sheet bypass_rb (there NMOS used as capacitors)."], y=-600),
    ),
    "bias_tree_rb": dict(
        template=T.format("pad_ref_rb", "bias_tree_rb"),
        src=f"{R}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice",
        out=f"{R}/macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch",
        nets={"en_3v3": "en", "en_3v3_b": "en_b"},
        drop_raw=[r"^T \{(?!\[)"],
        texts=note(["bias_tree_rb (gf180mcuD): input of the replica bias. iref (the slot's 5 uA leg) through the gate TGN / TGP into NI",
                    "(diode); NBP / BP make vbp for vcm_rb, PBNC / BNC make vbnc for vref_s2d_rb. Disabled (en low): the gate opens,",
                    "TDN pulls ni to vss. MDPBN, MDTN6 / MDTN7: layout dummies of the netlist (D = S = rail).",
                    PORTED.format("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice")], y=-1160),
    ),
}
