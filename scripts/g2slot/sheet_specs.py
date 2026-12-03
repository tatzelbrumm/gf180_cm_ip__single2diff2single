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
# RVCM serpentine of vcm_rb: columns RX, 9 / 9 / 8 stripes, pitch 80; bulk trunks beside each column down to vss
RX = (300, 460, 620)
def _chain():
    inst, wires = [], []
    x0, x1, x2 = RX
    inst += [(f"RVCM_{i}", x0, -860 + 80 * i, 2, 0) for i in range(9)]
    inst += [(f"RVCM_{9 + j}", x1, -220 - 80 * j, 0, 0) for j in range(9)]
    inst += [(f"RVCM_{18 + i}", x2, -860 + 80 * i, 2, 0) for i in range(8)]
    wires += [(x0, -830 + 80 * i, x0, -810 + 80 * i) for i in range(8)]
    wires += [(x0, -190, x0, -150), (x0, -150, x1, -150), (x1, -150, x1, -190)]
    wires += [(x1, -250 - 80 * j, x1, -270 - 80 * j) for j in range(8)]
    wires += [(x1, -890, x1, -910), (x1, -910, x2, -910), (x2, -910, x2, -890)]
    wires += [(x2, -830 + 80 * i, x2, -810 + 80 * i) for i in range(7)]
    wires += [(x2, -270, x2, -80, "vss"), (x0 + 20, -860, x0 + 20, -80, "vss"), (x1 - 20, -860, x1 - 20, -80, "vss"),
              (x2 + 20, -860, x2 + 20, -80, "vss")]
    labels = [("rvcm_9", (x0 + x1) // 2, -150, 0), ("rvcm_18", (x1 + x2) // 2, -910, 0)]
    return dict(inst=inst, wires=wires, labels=labels)
RCHAIN = _chain()

def _dist():
    """bias_dist_pd drawn from scratch (IHP's bias_dist_pd is another circuit): per leg an OA column (PO / POC) and a
    bandgap column (PB / PBC) under the vdd rail, merged at d_k into the series switch PS_k; gate buses above the rows."""
    inst, w, lab = [], [], []
    XR = 2100                                    # right port column
    xs_ = [400 + 480 * k for k in range(3)]
    gate_bus = {"vpg_oa": -960, "vpg_bg": -940, "vpc_oa": -800, "vpcl": -820}
    last = {}
    def mos(n, x, y):
        inst.append((n, x, y, 0, 0))
    def pcol(x, top, bot, gtop, gbot):
        """PMOS pair at (x,-880) / (x,-760): S to vdd, D-S joined, bulks on a trunk at x+40 to vdd, gates to buses"""
        mos(top, x, -880); mos(bot, x, -760)
        w.extend([(x + 20, -1000, x + 20, -910, "vdd"), (x + 20, -850, x + 20, -790),
                  (x + 20, -880, x + 40, -880, "vdd"), (x + 20, -760, x + 40, -760, "vdd"), (x + 40, -1000, x + 40, -760, "vdd")])
        for g, y in ((gtop, -880), (gbot, -760)):
            if g in gate_bus:
                w.append((x - 20, gate_bus[g], x - 20, y, g)); last[g] = max(last.get(g, 0), x - 20)
            else:
                lab.append((g, x - 40, y, 0)); w.append((x - 40, y, x - 20, y, g))
    for k, x in enumerate(xs_):
        xb = x + 200
        pcol(x, f"PO{k}", f"POC{k}", "vpg_oa", "vpc_oa")
        pcol(xb, f"PB{k}", f"PBC{k}", "vpg_bg", "vpcl")
        w.extend([(x + 20, -730, x + 20, -700), (xb + 20, -730, xb + 20, -700), (x + 20, -700, xb + 20, -700)])
        lab.append((f"d{k}", x + 120, -700, 0))
        mos(f"PS{k}", x, -640)
        yo = -480 - 40 * k
        w.extend([(x + 20, -700, x + 20, -670), (x + 20, -640, x + 40, -640, "vdd"), (x + 40, -760, x + 40, -640, "vdd"),
                  (x + 20, -610, x + 20, yo, f"iout{k}"), (x + 20, yo, XR, yo, f"iout{k}"), (x - 40, -640, x - 20, -640, f"en{k}_b")])
        lab.append((f"en{k}_b", x - 40, -640, 0))
    xv = 400 + 480 * 3
    pcol(xv, "PBV", "PBCV", "vpg_bg", "vpc_bg")
    w.extend([(xv + 20, -730, xv + 20, -440, "ivcm"), (xv + 20, -440, XR, -440, "ivcm")])
    for g, y in gate_bus.items():
        x0 = 60 if g != "vpcl" else 300
        w.append((x0, y, last[g], y, g))
    lab.append(("vpcl", 300, -820, 0))
    w.append((60, -1000, xv + 60, -1000, "vdd"))
    # bandgap cascode select (vpcl = vpc_bg when selbg, else pulled to vdd): pins labelled
    inst.extend([("TSN", 200, -300, 0, 0), ("TSP", 200, -180, 0, 0), ("SPU", 360, -180, 0, 0)])
    w.append((60, -100, 400, -100, "vss"))
    pins = [("vdd", "iopin", 60, -1000, 0, 1), ("vss", "iopin", 60, -100, 0, 1), ("vpg_oa", "ipin", 60, -960, 0, 0),
            ("vpc_oa", "ipin", 60, -800, 0, 0), ("vpg_bg", "ipin", 60, -940, 0, 0), ("vpc_bg", "ipin", 60, -420, 0, 0),
            ("iout0", "opin", XR, -480, 0, 0), ("iout1", "opin", XR, -520, 0, 0), ("iout2", "opin", XR, -560, 0, 0),
            ("ivcm", "opin", XR, -440, 0, 0), ("en0_b", "ipin", 60, -380, 0, 0), ("en1_b", "ipin", 60, -360, 0, 0),
            ("en2_b", "ipin", 60, -340, 0, 0), ("selbg", "ipin", 60, -320, 0, 0), ("selbg_b", "ipin", 60, -300, 0, 0)]
    boxes = ["P 10 5 320 -1040 2000 -1040 2000 -590 320 -590 320 -1040 {dash=6}",
             "T {[L] legs 0..2: OA mirror PO / POC (gates vpg_oa / vpc_oa) or bandgap PB / PBC (vpg_bg / vpcl), merged at d_k, switch PS_k} 325 -1063.5 0 0 0.3 0.3 {layer=10}",
             "T {[V] vcm leg PBV / PBCV (bandgap only)} 1600 -1100 0 0 0.3 0.3 {layer=10}",
             "P 10 5 120 -400 460 -400 460 -110 120 -110 120 -400 {dash=6}",
             "T {[S] select: vpcl = vpc_bg (selbg) or vdd} 125 -423.5 0 0 0.3 0.3 {layer=10}"]
    return dict(inst=inst, wires=w, labels=lab, pins=pins, texts=boxes)
DIST = _dist()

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
    "vcm_rb": dict(
        template=T.format("vcm_rb", "vcm_rb"),
        src=f"{R}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice",
        out=f"{R}/macros/pad_ref_rb/schematic/xschem/vcm_rb.sch",
        inst={**{n: None for n in ("TR", "MR", "SH1", "SH2", "CY", "SY", "SU", "SL1", "SL2", "CB",
                                   "MDU[1:0]", "MDAU[1:0]", "MDAL[1:0]")}},
        bus={"MDT[1:0]": "MDT1", "MDM[1:0]": "MDM1"},
        bus_members={"MDT[1:0]": ("MDT1", "MDT0"), "MDM[1:0]": ("MDM1", "MDM0")},
        del_wires=[(400, -580, 400, -200), (400, -200, 400, -80), (660, -320, 660, -200), (660, -200, 720, -200)],
        nets={"en_3v3_b": "en_b"},
        add_pins=[("ivcm", "ipin", 100, -920, 0, 0)],
        add_inst=[("CB", 1470, -170, 0, 0)] + RCHAIN["inst"],
        add_wires=[(1470, -140, 1470, -80, "vss"),
                   (100, -920, RX[0], -920, "ivcm"), (RX[0], -920, RX[0], -890, "ivcm"),
                   (RX[0], -920, 1060, -920, "ivcm"), (1060, -920, 1060, -690, "ivcm"), (1060, -690, 1090, -690, "ivcm")]
                  + RCHAIN["wires"],
        add_labels=RCHAIN["labels"],
        drop_labels=("m", "xp"),
        drop_raw=[r"^T \{(?!\[)", r"^P 10 5 (500 -1190|525 -380|640 -845|125 -640|300 -250) ", r"^T \{\[[123]\]"],
        texts=["P 10 5 220 -950 700 -950 700 -110 220 -110 220 -950 {dash=6}",
               "T {[1] RVCM: 26 x ppolyf_u_1k_6p0 1 / 7.9 um in series, ivcm to vss} 225 -973.5 0 0 0.35 0.35 {layer=10}"]
             + note(["vcm_rb (gf180mcuD): the pads' vcm. ivcm (a 5 uA leg of bias_dist_pd) flows through RVCM (26 x ppolyf_u_1k_6p0",
                     "1 x 7.9 um in series, 209 um, bulks on vss), so the target ivcm * R tracks the pads' unit resistors; the OTA BT / BA / BB /",
                     "BD / BM (unity-gain follower, CB compensation) copies it onto vcm. SPD pulls vcm to vss when disabled.",
                     "The IHP replica stage (TR, MR, SH, CY, SY, SU, SL) is replaced by RVCM [1]; the OTA [4] is the IHP one.",
                     PORTED.format("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice")], y=-1420),
    ),
    "pad_ref_rb": dict(
        template=T.format("pad_ref_rb", "pad_ref_rb"),
        src=f"{R}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice",
        out=f"{R}/macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch",
        nets={"vddh": "vdd", "vssh": "vss", "en_3v3": "en", "en_3v3_b": "en_b"},
        add_pins=[("ivcm", "ipin", 100, -470, 0, 0)],
        del_wires=[(680, -440, 900, -440)],
        add_wires=[(870, -440, 900, -440, "ivcm")],
        add_labels=[("ivcm", 870, -440, 0)],
        drop_raw=[r"^T \{(?!\[)"],
        texts=note(["pad_ref_rb (gf180mcuD): replica bias of the pads, all on vdd_5v0: bias_tree_rb takes iref (5 uA) and makes ni / vbp / vbnc;",
                    "vcm_rb makes vcm from ivcm (a second 5 uA leg) through RVCM; vref_s2d_rb makes vref; bypass_rb holds both.",
                    PORTED.format("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice")], y=-700),
    ),
    "bias_dist_pd": dict(
        template=None,
        src=f"{R}/macros/bias_dist_pd/netlist/source/bias_dist_pd.spice",
        out=f"{R}/macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch",
        add_pins=DIST["pins"], add_inst=DIST["inst"], add_wires=DIST["wires"], add_labels=DIST["labels"],
        texts=DIST["texts"] + note(["bias_dist_pd (gf180mcuD): the slot's reference legs. Each leg k is a copy of the Oguey-Aebischer core's output",
                                    "(PO / POC, 20 x / 5 x the core's unit) or of the bandgap core's (PB / PBC); the core that is off has its gates at",
                                    "vdd, so only the selected column conducts. PS_k (gate en_k_b) connects the leg to iout_k. The bandgap cascode gate",
                                    "vpcl is vpc_bg (selbg high) or vdd (SPU). PBV / PBCV: the vcm leg, always from the bandgap core.",
                                    "Drawn after the style of the IHP sheets (no IHP counterpart: IHP's bias_dist_pd is a different circuit)."], y=-1260),
    ),
    "bg_core_pd": dict(
        template=T.format("bg_core_pd", "bg_core_pd"),
        src=f"{R}/macros/bg_core_pd/netlist/source/bg_core_pd.spice",
        out=f"{R}/macros/bg_core_pd/schematic/xschem/bg_core_pd.sch",
        inst={"MS1_0": "MS1A", "MS1_1": "MS1B", **{f"MS1_{i}": None for i in range(2, 8)},
              **{f"MDUM{i}": None for i in range(4)}, "RDUM[1:0]": None, "PO": None, "POC": None, "SVPG": "SPG"},
        vec={"R1B[9:0]": dict(prefix="R1B", rot=2), "R0[17:0]": dict(prefix="R0", rot=2), "R1A[10:0]": dict(prefix="R1A", rot=2)},
        relabel={"l_r1b_p": "eb,r1b[1:28]", "l_r1b_m": "r1b[1:28],vss", "l_r0_p": "eb,r0[1:2]", "l_r0_m": "r0[1:2],e2",
                 "l_r1a_p": "ea,r1a[1:31]", "l_r1a_m": "r1a[1:31],vss", "l9": "cb", "l10": "vpg"},
        # self-biased cascode (IHP: PB / PBC diodes): PB drain = cb, PBC drain = vpg (with MS3), RC vpg -> vpc, NB drain = vpc
        del_wires=[(460, -860, 500, -860), (460, -740, 500, -740), (460, -720, 460, -470)],
        add_vec=[dict(prefix="RC", rot=2, x=1390, y=-860, m="vpg,rc[1:8]", p="rc[1:8],vpc")],
        nets={"en_3v3": "en", "en_3v3_b": "en_b", "iout": None, "co": None},
        add_pins=[("vpg", "opin", 1470, -660, 0, 0), ("vpc", "opin", 1470, -620, 0, 0)],
        add_wires=[(1620, -960, 1620, -880, "en_b"), (1680, -1010, 1700, -1010, "vdd"), (1700, -1010, 1700, -880, "vdd"),
                   (1680, -830, 1680, -800, "ks")],
        add_labels=[("ms1m", 1680, -920, 1), ("ks", 1680, -800, 1), ("vpc", 700, -740, 1), ("vpg", 700, -860, 1)],
        drop_raw=[r"^T \{(?!\[)", r"^P 10 5 1560 -1070", r"^T \{\[S1\]", r"^P 10 5 1810 -1070", r"^T \{\[D\]", r"^T \{\[R\]"],
        texts=["P 10 5 1560 -1070 1770 -1070 1770 -760 1560 -760 1560 -1070 {dash=6}",
               "T {[S1] start-up MS1 (MS1A, MS1B)} 1565 -1110 0 0 0.3 0.3 {layer=10}",
               "T {[R] RC: cascode bias} 1335 -1090 0 0 0.3 0.3 {layer=10}"]
             + note(["bg_core_pd (gf180mcuD, 6 V devices): bandgap-type reference core, pnp_05p00x05p00 Q1 (m 1) / Q2 (m 8), ppolyf_u_1k_6p0",
                    "strings R1A (32 x 7.9 um), R1B (29), R0 (3) drawn as vector instances (the labels name the chain nodes), RC (9, vpg to vpc):",
                    "self-biased cascode. vpg / vpc out to bias_dist_pd (the IHP output leg PO / POC moved there). en / en_b from s16_ctrl;",
                    "start-up MS1 = 2 x pfet_06v0 0.36 / 30 um in series (MS1A / MS1B). " +
                    PORTED.format("macros/bg_core_pd/netlist/source/bg_core_pd.spice")], y=-1240),
    ),
}
