"""Draws the logic / block-level sheets of slot 16 (s16_ls5, s16_mode, s16_ctrl, slot_16) from their netlists, in the
style of the IHP sheets: instances in columns (signal flow left to right), ports on the left (inputs) and right
(outputs), signal nets between neighbouring columns as real wires (driver -> own vertical channel -> sinks), long nets and
supplies as short labelled stubs. After writing, the sheet is netlisted back with xschem; every net that comes out wrong
is turned into labels and the sheet is written again, until it matches its source device by device (xs.compare).
Placement tables: LAYOUT below. Usage: draw_logic.py [cell ...]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs
from port_sheets import sym_for, dev_props, PRIM
from sheet_specs import note
SUPPLIES = {"vdd3", "vdd5", "vss", "vdd_3v3", "vss_3v3", "vdd_5v0", "vss_5v0", "VDD", "VSS", "vdd5v0", "vss5v0", "vddd", "vss3v3"}
OUTPINS = {"Y", "X", "out", "out_b", "ZERO", "ONE"}

def _syminfo_dirs(sym):
    s = open(xs.find_sym(sym)).read()
    return {a.get("name"): a.get("dir", "") for a in
            (dict(re.findall(r'(\w+)=(\S+?)[\s}]', m.group(1) + " ")) for m in re.finditer(r'^B 5 [^{]*\{([^}]*)\}', s, re.M))}

def draw(cell, src_path, out, cols, ports_left, ports_right, texts=(), force_labels=(), xpitch=420, ypitch=None, x0=360, io=()):
    """cols: list of columns, each a list of (instance name, dy) or instance names; ports_*: port names top to bottom."""
    src = xs.read_spice(src_path)[cell]
    els, pinpos, drivers = [], {}, {}
    # ---- instances
    for ci, col in enumerate(cols):
        y = -900 + 30 * ci          # staggered columns: no output line is collinear with an input line of the next column
        for item in col:
            name, dy = (item, 0) if isinstance(item, str) else item
            key = next(k for k in src["insts"] if k == name or k.lstrip("Xx") == name.lstrip("Xx"))
            inst = src["insts"][key]; y += dy
            if inst["cell"] == "vsource":
                e = dict(kind="C", sym="devices/vsource.sym", x=x0 + xpitch * ci, y=y, rot=0, flip=0,
                         props={"name": key, "value": "0", "savecurrent": "false"})
                order = ["p", "m"]
            else:
                sym = sym_for(inst["cell"])
                pr = dev_props(key[1:] if inst["cell"] in PRIM and key[0] in "Xx" else key, inst, sym)
                info = xs.sym_info(sym)
                order = [n for n, _, _ in info["pins"]]
                for k_, pn in enumerate(info["extra"]):
                    pr[pn] = inst["nodes"][len(order) + k_]
                e = dict(kind="C", sym=sym, x=x0 + xpitch * ci, y=y, rot=0, flip=0, props=pr)
            els.append(e)
            dirs = _syminfo_dirs(e["sym"]) if inst["cell"] != "vsource" else {}
            for pn, net in zip(order, inst["nodes"]):
                p = xs.pin_xy(e, pn)
                isout = pn in OUTPINS or dirs.get(pn) == "out"
                pinpos.setdefault(net, []).append((p, isout, ci, e))
                if isout:
                    drivers.setdefault(net, (p, ci))
            h = max(abs(dy_) for _, _, dy_ in xs.sym_info(e["sym"])["pins"]) if inst["cell"] != "vsource" else 30
            y += (ypitch or 2 * h + 60)
    # ---- ports
    ymin = -900
    for side, names in (("L", ports_left), ("R", ports_right)):
        for i, p in enumerate(names):
            x = 60 if side == "L" else x0 + xpitch * len(cols) + 40
            y = ymin + 20 * i if side == "L" else ymin + 20 * i
            kind = "iopin" if (p in SUPPLIES or p in io) else ("ipin" if side == "L" else "opin")
            els.append(dict(kind="C", sym=f"devices/{kind}.sym", x=x, y=y, rot=0, flip=1 if (side == "L" and kind == "iopin") else 0,
                            props={"name": f"p_{p}", "lab": p}))
            pinpos.setdefault(p, []).append(((x, y), side == "L", -1 if side == "L" else len(cols), None))
            if side == "L":
                drivers.setdefault(p, ((x, y), -1))
    # ports in source order
    pins = {e["props"]["lab"]: e for e in els if e["sym"].endswith(("ipin.sym", "opin.sym", "iopin.sym"))}
    els = [pins[p] for p in src["ports"] if p in pins] + [e for e in els if e not in pins.values()]
    labelled = set(force_labels)
    for attempt in range(8):
        for e in els:
            e.pop("_nsup", None)
        wires, labs = _route(pinpos, drivers, labelled, len(cols), x0, xpitch)
        for e in els:
            e.pop("_nsup", None)
        ys = [w[k] for w in wires for k in ("y1", "y2")] + [e["y"] for e in els + labs]
        hmax = max(max(abs(dy) for _, _, dy in xs.sym_info(e["sym"])["pins"]) for e in els if e["kind"] == "C")
        top, bot = min(ys) - hmax - 60, max(ys) + hmax + 80
        tx = [re.sub(r"(\} \S+) (-?\d+)( 0 0 )", lambda m: f"{m.group(1)} {int(top) - 26 * (len(texts) - i)}{m.group(3)}", t, count=1)
              for i, t in enumerate(texts)]
        full = els + wires + labs + [dict(kind="raw", text=t) for t in tx]
        full.append(dict(kind="C", sym="devices/title.sym", x=160, y=int(bot), rot=0, flip=0,
                         props={"name": "l0", "author": '"g2-slot (style of the IHP sheets)"'}))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        xs.write_sch(out, full)
        bad = xs.compare(out, src_path, cell)
        if not bad:
            return attempt, labelled
        # nets on mismatching devices -> labels
        newl = set()
        for b in bad:
            m = re.match(r"(\S+): nodes sheet (\[.*\]) source (\[.*\])", b)
            if m:
                for a, b_ in zip(eval(m.group(3)), eval(m.group(2))):
                    if a != b_:
                        newl.add(a)
                        if not b_.startswith("net"):
                            newl.add(b_)
        newl -= SUPPLIES
        if not newl - labelled:
            raise RuntimeError(f"{cell}: cannot fix {bad[:6]}")
        labelled |= newl
    raise RuntimeError(f"{cell}: no convergence")

def _route(pinpos, drivers, labelled, ncols, x0, xpitch):
    wires, labs = [], []
    chan_used = {}
    k = 0
    def stub(p, net, left):
        nonlocal k
        k += 1
        x, y = p; x2 = x - 20 if left else x + 20
        wires.append(dict(kind="N", x1=x, y1=y, x2=x2, y2=y, props={"lab": net}))
        labs.append(dict(kind="C", sym="devices/lab_pin.sym", x=x2, y=y, rot=0, flip=0 if left else 1,
                         props={"name": f"l{k}", "sig_type": "std_logic", "lab": net}))
    for net, plist in pinpos.items():
        drv = drivers.get(net)
        sinks = [q for q in plist if not drv or q[0] != drv[0]]
        wired = False
        if net not in SUPPLIES and net not in labelled and drv and sinks:
            dcol = drv[1]
            if all(s[2] == dcol + 1 for s in sinks) and all(s[0][0] > drv[0][0] for s in sinks):
                n = chan_used.get(dcol, 0); chan_used[dcol] = n + 1
                xc = (drv[0][0] + 40 + 10 * n) if dcol >= 0 else (x0 - 140 + 10 * n)
                if all(s[0][0] > xc + 30 for s in sinks):
                    ys = [drv[0][1]] + [s[0][1] for s in sinks]
                    wires.append(dict(kind="N", x1=drv[0][0], y1=drv[0][1], x2=xc, y2=drv[0][1], props={"lab": net}))
                    k += 1   # name the wired net on its driver segment (lab_wire: text above the wire)
                    labs.append(dict(kind="C", sym="devices/lab_wire.sym", x=(drv[0][0] + xc) // 2, y=drv[0][1], rot=0, flip=0,
                                     props={"name": f"lw{k}", "sig_type": "std_logic", "lab": net}))
                    if min(ys) != max(ys):
                        wires.append(dict(kind="N", x1=xc, y1=min(ys), x2=xc, y2=max(ys), props={"lab": net}))
                    for s in sinks:
                        wires.append(dict(kind="N", x1=xc, y1=s[0][1], x2=s[0][0], y2=s[0][1], props={"lab": net}))
                    wired = True
        if not wired:
            for (p, isout, ci, e) in plist:
                if e is None:
                    continue   # ports name their net
                # stub away from the body: left for pins left of the instance origin, right otherwise; vertical supplies
                xmax = max(abs(dx_) for _, dx_, _ in xs.sym_info(e["sym"])["pins"]) if e["kind"] == "C" else 0
                on_side = abs(abs(p[0] - e["x"]) - xmax) < 1e-6      # pin on the symbol's left / right edge
                if net in SUPPLIES and not on_side and abs(p[1] - e["y"]) > abs(p[0] - e["x"]) * 0:
                    k_ = len(labs) + 1; up = p[1] < e["y"]
                    nth = e.setdefault("_nsup", {}).setdefault(up, 0); e["_nsup"][up] += 1
                    L_ = 20 + 20 * nth          # neighbouring supply pins: staggered stubs, labels do not overlap
                    wires.append(dict(kind="N", x1=p[0], y1=p[1], x2=p[0], y2=p[1] + (-L_ if up else L_), props={"lab": net}))
                    labs.append(dict(kind="C", sym="devices/lab_pin.sym", x=p[0], y=p[1] + (-L_ if up else L_), rot=0, flip=1,
                                     props={"name": f"ls{k_}", "sig_type": "std_logic", "lab": net}))
                else:
                    stub(p, net, p[0] < e["x"])
    return wires, labs

# ---------------- layouts ----------------
S_CTRL = f"{xs.ROOT}/macros/s16_ctrl/netlist/source/s16_ctrl.spice"
S_SLOT = f"{xs.ROOT}/macros/slot_16/netlist/source/slot_16.spice"
S_TOP = f"{xs.ROOT}/netlist/source/gf180_cm_ip__single2diff2single.spice"
OUT = f"{xs.ROOT}/macros/slot_16/schematic/xschem"
OUTC = f"{xs.ROOT}/macros/s16_ctrl/schematic/xschem"   # the control sheets live with their netlist and symbol
KEEPER = ("level_shift_5v (harness cell, R. T. Edwards) wired inverted: in_p = NOT bit, in_n = bit, so the latch's power-up state means 'bit off'.\n"
          "OPEN OWNER DECISION: with vdd_3v3 off the latch node floats (held 'on' after 3.3 V loss; mid-supply or 'on' after some power-ups;\n"
          "up to 4 mA at -40 C; SUMMARY section 8). Proposed: a weak keeper (4 x pfet_06v0 0.5/50 um in series from vdd5 to the latch's\n"
          "S1_N node, 50 .. 578 nA per on-bit; not drawn) or ls_up_fs. Decision pending.")
LAYOUT = {
    "s16_ls5": dict(src=S_CTRL, out=f"{OUTC}/s16_ls5.sch", cols=[["XI"], ["XL"], ["XO"]],
                    left=["vdd3", "vdd5", "vss", "in"], right=["out", "out_b"],
                    texts=note(["s16_ls5 (gf180mcuD): one 3.3 V -> vdd_5v0 enable bit with true and complementary outputs.", KEEPER], y=-1160)),
    "s16_mode": dict(src=S_CTRL, out=f"{OUTC}/s16_mode.sch",
                     cols=[["XI3", "XIE"], ["XNV", "XIE2"], ["XAS", "XAM", "XAF", "XAX", "XAB"], ["XIS", "XIM", "XIX", "XIB"],
                           ["XT1", "XT2", "XT3"], ["XOLD", "XOLX", "XOSB", "XOBD", "XORC", "XOOA"]],
                     left=["vdd3", "vss", "enable", "d0", "d1", "d2", "d3", "d4", "d5", "d6"],
                     right=["en", "ld", "lx", "sb", "bd", "rc", "oa", "bs"],
                     texts=note(["s16_mode (gf180mcuD): mode decoder of slot 16, glue gates on vdd_3v3. valid = d3 AND NOT d4; "
                                 "s / m / f / x / b = d0 / d1 / d2 / d5 / d6 AND valid;",
                                 "ld = en AND NOT f AND NOT s; lx = en AND NOT f AND s; sb = en AND m AND NOT f; bd = en AND f; "
                                 "rc = en AND NOT x; oa = en AND NOT b; bs = b.",
                                 "en = enable through two inverters (0 whenever vdd_3v3 is off)."], y=-1040)),
    "s16_ctrl": dict(src=S_CTRL, out=f"{OUTC}/s16_ctrl.sch", xpitch=520, ypitch=220,
                     cols=[["XM"], ["XLE", "XLO", "XLS", "XLLD", "XLLX", "XLSB", "XLBD", "XLRC"],
                           ["Vbg5", "Vbg5b", "XH1", "XT1", "XT2", "XT3", "XT4", "XT5"], ["XH2", "XT6", "XT7", "XT8", "XT9", "XT10"]],
                     left=["vdd3", "vdd5", "vss", "enable", "d0", "d1", "d2", "d3", "d4", "d5", "d6"],
                     right=["en_3v3", "en_3v3_b", "en5", "en5_b", "oa5", "oa5_b", "bg5", "bg5_b", "bs5", "bs5_b",
                            "outp", "outn", "vinp", "vinn", "bus0", "bus1", "vcm_rb", "vref_rb", "vcm_pad", "vref_pad"],
                     io=("outp", "outn", "vinp", "vinn", "bus0", "bus1", "vcm_rb", "vref_rb", "vcm_pad", "vref_pad"),
                     labels=("outp", "outn", "vinp", "vinn", "bus0", "bus1", "vcm_rb", "vref_rb", "vcm_pad", "vref_pad"),
                     texts=note(["s16_ctrl (gf180mcuD): enable, mode decode (s16_mode, vdd_3v3) and switch matrix (xgate, vdd_5v0) of slot 16.",
                                 "Every 3.3 V -> 5 V crossing is one s16_ls5 (level_shift_5v + hv_inv_1); en_3v3 / en_3v3_b from hv_inv_1 on vdd_3v3.",
                                 "Switches: ld (S2D -> D2S straight), lx (crossed), sb (S2D outputs -> buses), bd (buses -> D2S inputs), rc (replica -> pads).",
                                 KEEPER], y=-1160)),
    "slot_16": dict(src=S_SLOT, out=f"{OUT}/slot_16.sch", xpitch=560, ypitch=None,
                    cols=[["XC"], ["XOA", ("XBG", 140)], ["XD"], ["XR", ("XPDV", 80), "XPDR"], ["XS2D", ("XD2S", 120)],
                          ["Vsv0", "Vsr0", "XRR0", "XRR1", "XRB0", "XRB1", "XRB2", "XRB3", "XRR6", "XRR7"],
                          [f"XDO{i}" for i in range(12)]],
                    left=["vdd_3v3", "vss_3v3", "vdd_5v0", "vss_5v0", "enable"] + [f"dig_in{i}" for i in range(7)]
                         + [f"analog_bus{i}" for i in range(4)],
                    right=["s16_an_0_outp", "s16_an_0_outn", "s16_an_0_vcm", "s16_an_0_vref", "s16_an_0_vbp", "s16_an_0_x",
                           "s16_an_0_y", "s16_an_1_en_hvd", "s16_an_1_vfb", "s16_an_1_vabp", "s16_an_1_a",
                           "s16_an_1_vcn2", "s16_an_1_b", "s16_an_1_vabn"] + [f"dig_out{i}" for i in range(12)],
                    io=tuple([f"analog_bus{i}" for i in range(4)] + ["s16_an_0_outp", "s16_an_0_outn", "s16_an_0_vcm", "s16_an_0_vref",
                             "s16_an_0_vbp", "s16_an_0_x", "s16_an_0_y", "s16_an_1_vfb", "s16_an_1_vabp", "s16_an_1_a",
                             "s16_an_1_vcn2", "s16_an_1_b", "s16_an_1_vabn"]),
                    texts=note(["slot_16 (gf180mcuD): slot 16 of the Chipalooza harness (wrapper pins as in macros/slot_16/netlist/source/slot_16.spice).",
                                "s16_ctrl decodes enable / dig_in and drives the 5 V enables; oa_core_pd and bg_core_pd are the two references,",
                                "bias_dist_pd copies the selected one into the pads' iref legs and the replica legs; pad_ref_rb makes vcm / vref for both pads.",
                                "Pad parts (s16_an_0: S2D, s16_an_1: D2S) sit outside the slot; the 0 V sources join slot nets to the pad pin names.",
                                "s2d_slot (XS2D): the slot part of the split input pad (amplifier core, bias tree, enable; g2-input-pad), on vdd_5v0;",
                                "its iref is the bias_dist_pd leg that fed the pad (s2d_iref); vbp / x / y and outp / outn are core-edge nets to the pad part.",
                                "d2s_slot (XD2S): the slot part of the split output pad (option (c); level shifter on vdd_3v3, bias tree, en_delay, amplifier",
                                "without the class-AB control; g2-output-pad), on vdd_5v0 / vdd_3v3; inputs d2s_vinp / d2s_vinn (switch matrix), vcm, d2s_iref",
                                "(iout2), en_3v3; core-edge nets to the pad part: s16_an_1_en_hvd vfb vabp a vcn2 b vabn.",
                                "RB0..3: 50 kOhm (ppolyf_u_1k_6p0 1 / 50 um) between the shared analog buses and the slot; RR0 RR1 RR6 RR7: l2s_rbus's layout",
                                "dummy stripes (same W / L, every terminal on vss_5v0; owner decision 4). dig_out0..11 held low (XDO).",
                                "Same block structure as the IHP slot_7 sheet (s7_ctrl, cores, bias_dist_pd, pad_ref_rb, dig_out hold-low)."], y=-1160)),
    "gf180_cm_ip__single2diff2single": dict(
        src=S_TOP, out=f"{xs.ROOT}/schematic/xschem/gf180_cm_ip__single2diff2single.sch", xpitch=900,
        cols=[["XS"], ["XP0", ("XP1", 120)]],
        # the split input pad's core-edge pins are on the right of its symbol: labels, not wires across the pad body
        labels=("s16_an_0_outp", "s16_an_0_outn", "s16_an_0_vcm", "s16_an_0_vref", "s16_an_0_vbp", "s16_an_0_x", "s16_an_0_y",
                "s16_an_1_en_hvd", "s16_an_1_vfb", "s16_an_1_vabp", "s16_an_1_a", "s16_an_1_vcn2", "s16_an_1_b", "s16_an_1_vabn"),
        left=["vdd5v0", "vss5v0", "vddd", "vss3v3", "vdd_3v3", "vss_3v3", "vdd_5v0", "vss_5v0", "enable"]
             + [f"dig_in{i}" for i in range(7)] + [f"analog_bus{i}" for i in range(4)],
        right=["s16_an_0", "s16_an_1"] + [f"dig_out{i}" for i in range(12)],
        io=tuple([f"analog_bus{i}" for i in range(4)] + ["s16_an_0", "s16_an_1"]),
        texts=note(["gf180_cm_ip__single2diff2single (gf180mcuD): project top. Slot 16 (slot_16) and its two analog pads, connected as in the chip:",
                    "s16_an[0] = gf180mcu_IOPadSingle2Diff (S2D input pad part), s16_an[1] = gf180mcu_IOPadDiff2Single (D2S output pad part);",
                    "both pads are split: their slot parts s2d_slot / d2s_slot are XS2D / XD2S inside slot_16.",
                    "Pad supplies (INTERFACE.md): DVDD / DVSS = vdd5v0 / vss5v0 (ring, not switched); VDD / VSS = vddd (always-on 3.3 V) / vss3v3.",
                    "Slot supplies vdd_3v3 / vdd_5v0 are the slot's switched supplies. Source netlist: netlist/source/gf180_cm_ip__single2diff2single.spice.",
                    "Template: the IHP top sheet sg13cmos5l_cm_ip__single2diff2single.sch (pads beside the core, ports in a column on the left)."], y=-1160)),
}

if __name__ == "__main__":
    for c in sys.argv[1:] or list(LAYOUT):
        L = LAYOUT[c]
        att, lab = draw(c, L["src"], L["out"], L["cols"], L["left"], L["right"], texts=L.get("texts", ()),
                        xpitch=L.get("xpitch", 420), io=L.get("io", ()), force_labels=L.get("labels", ()), ypitch=L.get("ypitch"))
        print(f"{c}: MISMATCHES 0 after {att + 1} pass(es); nets on labels instead of wires: {sorted(lab)}")
