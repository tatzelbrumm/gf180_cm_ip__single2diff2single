#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Output pad split, proposal check (docs/migration/l2-output-pad/PARTITION_75UM.md): the source netlist of migration
(g2-output-pad's sheets) regrouped into a pad part and a slot part for the cuts

  G    pad part: the gutted pad (OP, ON, replicas RP1 / RN1, CDM block), Miller capacitors CMA / CMB with their 2 kOhm
       stages, output-gate clamps SA / SB, a local inverter en_bdp = not en_hvd and a weak pull-down on en_hvd;
       crossing: a b dabp dabn vfb(ana) en_hvd (6)
  GAB  as G plus the class-AB control ABP NCA ABN, the replica halves RP2 RN2 and their clamps SABP SABN;
       crossing: a b vabp vabn vcn2 vfb(ana) en_hvd (7)
  GABS as GAB plus a PMOS pass switch XPS (8 / 0.7 um, gate en_bdp) between the crossing net a and the OP gates ag
  G7   cut G without added devices: en_bd crosses instead of the local inverter, no pull-down on en_hvd;
       crossing: en_hvd en_bd vfb(ana) dabp a dabn b (7)

The slot part runs on its own supply node vdd_s (the slot's vdd_5v0 = DVDD behind the slot's power gate, < 1 Ohm) and
vdd3_s (the slot's vdd_3v3 for the level shifter's input inverters). Each crossing net is a pi line (series R, C/2 to
DVSS at each end) with coupling C between neighbours in the proposed pin order. Typical models, 27 C.

Sections: 1 equivalence (enabled), 2 lines, 3 slot unpowered, 4 short-circuit current, 5 headroom.

  python3 scripts/l2_output_pad/sim_split_cut.py [--sec 1,2,3,4,5] [--cut source,G,GAB,GABS] [--rows]
      ->  stdout (docs/migration/l2-output-pad/results/split_cut_tt.txt)
"""
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "macros", "gf180mcu_IOPadDiff2Single", "scripts"))
import d2s_sim as S  # noqa: E402
import numpy as np  # noqa: E402
import subprocess  # noqa: E402

_run0 = subprocess.run


def _run_long(*a, **k):
    """d2s_sim.run allows ngspice 180 s; the saturating headroom sweep of the split netlists needs longer"""
    if k.get("timeout"):
        k["timeout"] = 1800
    return _run0(*a, **k)


subprocess.run = _run_long

SRC0 = S.SRC
CUTS = {
    # pin order on the core edge, pad x = 26, 31, ... 56 um (slot y = 162.355 - pad x); the order sets the neighbour coupling
    "G": ["en_hvd", "ana", "dabp", "a", "dabn", "b"],
    "GAB": ["en_hvd", "ana", "vabp", "a", "vcn2", "b", "vabn"],
    # GAB with a PMOS pass switch XPS in the pad between the crossing net a and the output gates ag (open when
    # disabled): the slot's PMOS drain on a (XPCR) can no longer pull the clamped gates down when the slot is unpowered
    "GABS": ["en_hvd", "ana", "vabp", "a", "vcn2", "b", "vabn"],
    # cut G with en_bd crossing instead of the local inverter and pull-down: no added devices
    "G7": ["en_hvd", "en_bd", "ana", "dabp", "a", "dabn", "b"],
}
PAD_EXTRA = {"G": [], "G7": [], "GABS": ["XABP", "XNCA", "XABN", "XRP2", "XRN2", "XSABP", "XSABN"], "GAB": ["XABP", "XNCA", "XABN", "XRP2", "XRN2", "XSABP", "XSABN"]}


def amp_body():
    t = open(os.path.join(SRC0, "d2s_mpdda_pd.spice")).read()
    m = re.search(r"\.subckt d2s_mpdda_pd (.*?)\n(\+.*?)\n(.*?)\.ends d2s_mpdda_pd", t, re.S)
    return m.group(2), m.group(3)


def make(cut, rl=0.0, cl=0.0, cc=0.0):
    """a source folder with the split netlist of cut, top cell gf180mcu_IOPadDiff2Single (same pins as the source:
    the d2s_sys wrapper), parameters rgate / rload (slot vdd_5v0 gate, load of the dead domain) and rgate3 / rload3"""
    d = tempfile.mkdtemp(prefix=f"split_{cut}_")
    for f in os.listdir(SRC0):
        shutil.copy(os.path.join(SRC0, f), d)
    par, body = amp_body()
    drop = {"XSA", "XSB"} | set(PAD_EXTRA[cut])
    lines = [ln for ln in body.splitlines() if not (ln.split() and ln.split()[0] in drop)]
    # slot amplifier: d2s_mpdda_pd without the devices that move into the pad; vddo / vsso unused
    amp = (".subckt d2s_amp_slot vdd vss vinp vinn vref vfb a b dabp dabn vbp vbn vbpc vbnc vabp vabn vcn2 en_hv en_b "
           "en_hvd en_bd\n" + par + "\n" + "\n".join(lines) + "\n.ends d2s_amp_slot\n")
    open(os.path.join(d, "d2s_mpdda_pd.spice"), "a").write("\n" + amp)
    top = open(os.path.join(d, "gf180mcu_IOPadDiff2Single.spice")).read()
    m = re.search(r"\.subckt gf180mcu_IOPadDiff2Single .*?\.ends gf180mcu_IOPadDiff2Single\n", top, re.S)
    src_top = m.group(0)
    keep = top[:m.start()] + top[m.end():]
    x = CUTS[cut]
    gab = cut in ("GAB", "GABS")
    # slot part: level shifter, pull-down on en_3v3, bias tree, en_delay, amplifier remainder
    ls = [ln for ln in src_top.splitlines() if re.match(r"X(I1|I2|M\d+|IEP|IEN|PDE\d) ", ln)]
    ls = [re.sub(r"\bDVDD\b", "vdd", re.sub(r"\bDVSS\b", "vss", re.sub(r"^(XI\d) VDD DVSS", r"\1 vdd3 vss", ln)))
          for ln in ls]
    slot_nodes = {n: (n + "_s") for n in x}
    sn = lambda n: slot_nodes.get(n, n)  # noqa: E731
    slot = [".subckt d2s_slot vdd vss vdd3 vinp vinn vref iref en_3v3 en_3v3_b " + " ".join(sn(n) for n in x)] + ls + [
        "Xt vdd vss iref vbp vbn vbpc vbnc %s %s %s en_hv en_b bias_tree_pd" % (sn("vabp"), sn("vabn"), sn("vcn2")),
        "XED en_b vbp %s %s vdd vss en_delay" % (sn("en_hvd"), sn("en_bd")),
        "Xd vdd vss vinp vinn vref %s %s %s %s %s vbp vbn vbpc vbnc %s %s %s en_hv en_b %s %s d2s_amp_slot" % (
            sn("ana"), sn("a"), sn("b"), sn("dabp"), sn("dabn"), sn("vabp"), sn("vabn"), sn("vcn2"), sn("en_hvd"),
            sn("en_bd")),
        ".ends d2s_slot"]
    pad = [".subckt d2s_padpart DVDD DVSS VDD VSS pad " + " ".join(x),
           "Xpad pad ana b b dabn b b b b a a a dabp a a a a DVDD DVSS VDD VSS gf180_cm_io__asig_out",
           "XSPA pa DVDD DVSS pad d2s_sp2k", "XSPB pb DVDD DVSS pad d2s_sp2k",
           "XCMA a pa cap_nmos_06v0_b c_width=20u c_length=20u", "XCMB pb b cap_nmos_06v0_b c_width=20u c_length=20u",
           "XSA a en_hvd DVDD DVDD pfet_06v0 w=2u l=0.7u nf=1"]
    if cut == "G7":
        pad += ["XSB b en_bd DVSS DVSS nfet_06v0 w=2u l=0.7u nf=1"]
    else:
        pad += ["XSB b en_bdp DVSS DVSS nfet_06v0 w=2u l=0.7u nf=1",
                "* local inverter (en_bdp = not en_hvd) and weak pull-down on en_hvd (as XPDE1 / XPDE2): slot dead = clamped",
                "XPIP en_bdp en_hvd DVDD DVDD pfet_06v0 w=2u l=0.7u nf=1",
                "XPIN en_bdp en_hvd DVSS DVSS nfet_06v0 w=1u l=0.7u nf=1",
                "XPDH1 en_hvd en_hvd pdh DVSS nfet_06v0 w=0.5u l=50u nf=1",
                "XPDH2 pdh en_hvd DVSS DVSS nfet_06v0 w=0.5u l=50u nf=1"]
    if gab:
        pad += ["XABP b vabp a a pfet_06v0 w=8u l=1u nf=1", "XNCA a vcn2 nda DVSS nfet_06v0 w=8u l=1u nf=1",
                "XABN nda vabn b DVSS nfet_06v0 w=4u l=1u nf=1",
                "XRP2 vabp vabp dabp dabp pfet_06v0 w=6.5u l=1u nf=1",
                "XRN2 vabn vabn dabn DVSS nfet_06v0 w=3.25u l=1u nf=1",
                "XSABP vabp en_hvd DVDD DVDD pfet_06v0 w=1u l=0.7u nf=1",
                "XSABN vabn en_bdp DVSS DVSS nfet_06v0 w=1u l=0.7u nf=1"]
    if cut == "GABS":
        hdr, rest = pad[0], pad[1:]
        rest = [re.sub(r"(?<=\s)a(?=\s)", "ag", ln + " ").rstrip() for ln in rest]
        pad = [hdr] + rest + ["XPS a en_bdp ag DVDD pfet_06v0 w=8u l=0.7u nf=1"]
    pad.append(".ends d2s_padpart")

    def sys_cell(name, pins, loopfix):
        s = [f".subckt {name} {pins} rgate=1 rload=1e12 rgate3=1 rload3=1e12",
             "RG5 DVDD vdd_s {rgate}", "RL5 vdd_s DVSS {rload}", "RG3 VDD vdd3_s {rgate3}", "RL3 vdd3_s DVSS {rload3}",
             "Xs vdd_s DVSS vdd3_s vinp vinn vref iref en_3v3 en_3v3_b " + " ".join(
                 ("vfb" if (loopfix and n == "ana") else sn(n)) for n in x) + " d2s_slot",
             "Xp DVDD DVSS VDD VSS pad " + " ".join(x) + " d2s_padpart"]
        for n in x:
            if loopfix and n == "ana":
                continue
            if rl > 0:
                s += [f"RLN_{n} {sn(n)} {n} {rl}", f"CLA_{n} {sn(n)} DVSS {cl / 2}", f"CLB_{n} {n} DVSS {cl / 2}"]
            else:
                s += [f"RLN_{n} {sn(n)} {n} 1m"]
        if cc > 0:
            for k in range(len(x) - 1):
                p, q = x[k], x[k + 1]
                if loopfix and "ana" in (p, q):
                    continue
                s.append(f"CCX{k} {p} {q} {cc}")
        s.append(f".ends {name}")
        return s

    pins = "DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b"
    out = keep + "\n".join(slot + pad + sys_cell("gf180mcu_IOPadDiff2Single", pins, False)
                           + sys_cell("d2s_loopfix", pins.replace("pad vinp", "pad vfb vinp"), True)) + "\n"
    open(os.path.join(d, "gf180mcu_IOPadDiff2Single.spice"), "w").write(out)
    return d


def op_deck(vdd, case, pfx, vpad=None, rload="1e12", vd=0.0):
    """case 'on': slot powered, enabled; 'dead': slot vdd_5v0 / vdd_3v3 gated off, its outputs undriven"""
    on = case == "on"
    p = "" if pfx == "x1.xpad" else (f" rgate={'1' if on else '1e12'} rload={rload} rgate3={'1' if on else '1e12'}"
                                     f" rload3={rload}")
    s = S.head("typical", "typical", 27) + f"""
VDVDD DVDD 0 {vdd}
VVDD VDD 0 3.3
VEN en 0 {3.3 if on else 0}
VENB enb 0 0
VREF vref 0 {1.0 if on else 0}
VD vd 0 {vd}
EINP vinp vref vd 0 0.5
EINN vinn vref vd 0 -0.5
{"VSLOT vslot 0 3.3" if on else "VSLOT vslot 0 0"}
BREF vslot iref i = {5e-6 if on else 0} * tanh(max(v(vslot)-v(iref),0)/0.1)
RIREF iref 0 1e9
X1 DVDD 0 VDD 0 pad vinp vinn vref iref en enb gf180mcu_IOPadDiff2Single{p}
"""
    s += f"VPAD vp 0 {vpad}\nRP vp pad 1k\n" if vpad is not None else "RL pad vref 1k\n"
    return s


def iq(pfx):
    return " + ".join(f"@m.{pfx}.{f}.m0[id]" for f in S.PFING)


def measure(cut, vdd, case, vpad=None, rload="1e12"):
    pfx = "x1.xpad" if cut == "source" else "x1.xp.xpad"
    probes = "v(pad) v(x1.a) v(x1.b)" + ("" if cut == "source" else " v(x1.vdd_s) v(x1.en_hvd) i(VDVDD)")
    if cut == "GABS":
        probes += " v(x1.xp.ag)"
    if cut == "source":
        probes += " v(x1.en_hvd) i(VDVDD)"
    deck = op_deck(vdd, case, pfx, vpad, rload) + f"""
.control
op
let iqp = {iq(pfx)}
let ipad = {'i(VPAD)' if vpad is not None else '0'}
print iqp ipad {probes} > op.txt
.endc
.end
"""
    d, out = S.run(deck, f"sc_{cut}")
    r = {}
    try:
        for line in open(os.path.join(d, "op.txt")):
            mm = re.match(r"\s*(\S+)\s*=\s*(\S+)", line)
            if mm:
                r[mm.group(1)] = float(mm.group(2))
        r["vg"] = r.get("v(x1.xp.ag)", r.get("v(x1.a)"))      # the OP gates (behind XPS in GABS)
    except Exception as e:  # noqa: BLE001
        r["error"] = str(e) + out[-600:]
    return r


def gain(vdd):
    """closed-loop gain and offset: vd swept -1 ... +1 V, pad - vref fitted (the deck of d2s_sim.dc without its probes)"""
    deck = S.head("typical", "typical", 27) + S.bench(vdd, 1.0, "ideal") + """
RL pad vref 1k
.control
dc VD -1 1 0.02
let vo = v(pad)-v(vref)
wrdata g.txt vo
.endc
.end
"""
    d, out = S.run(deck, "gain")
    try:
        a = np.loadtxt(os.path.join(d, "g.txt"))
        k, c = np.polyfit(a[:, 0], a[:, 1], 1)
        return {"gain": k, "offset": c}
    except Exception as e:  # noqa: BLE001
        return {"error": str(e) + out[-600:]}


def headroom(vdd=3.0):
    """vd swept -2.5 ... +2.5 V, load 1 kOhm to vref = 1.0 V: pad range and the vd range where the slope stays within
    10 % of 0.5"""
    deck = S.head("typical", "typical", 27) + S.bench(vdd, 1.0, "ideal") + """
RL pad vref 1k
.control
dc VD -2.5 2.5 0.05
wrdata h.txt v(pad)
.endc
.end
"""
    d, out = S.run(deck, "head")
    a = np.loadtxt(os.path.join(d, "h.txt"))
    vd, vp = a[:, 0], a[:, 1]
    sl = np.gradient(vp, vd)
    ok = np.where(np.abs(sl - 0.5) < 0.05)[0]
    return float(vd[ok[0]]), float(vd[ok[-1]]), float(vp.min()), float(vp.max())


def short_circuit(vdd):
    """source netlist (the output stage and its drive are the same in every cut), enabled, vd = 0: the pad forced by
    an ideal source from 0 to DVDD; current out of the pad (sourced) at 0 V and into it (sunk) at DVDD"""
    deck = S.head("typical", "typical", 27) + S.bench(vdd, 1.0, "ideal") + f"""
VPAD pad 0 0
.control
dc VPAD 0 {vdd} 0.05
let ip = i(VPAD)
wrdata sc.txt ip
.endc
.end
"""
    d, out = S.run(deck, "isc")
    a = np.loadtxt(os.path.join(d, "sc.txt"))
    v, i = a[:, 0], a[:, 1]
    return float(i[0]), float(i[-1]), float(np.max(np.abs(i)))


SEC = {1, 2, 3, 4, 5}
CUT = set()
ROWS = False


def hdr(*lines):
    if not ROWS:
        for ln in lines:
            print(ln)


def main():
    global SEC, CUT, ROWS
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--sec", default="1,2,3,4,5", help="sections to run, e.g. 2")
    ap.add_argument("--cut", default="", help="only these netlists (source,G,GAB,GABS) in sections 1-3, 5")
    ap.add_argument("--rows", action="store_true", help="table rows only (to join parallel runs)")
    a = ap.parse_args()
    SEC = {int(s) for s in a.sec.split(",")}
    CUT = set(a.cut.split(",")) - {""}
    ROWS = a.rows
    hdr("# Output pad split: cuts G7 (proposed, no added devices), G, G+AB (GAB) and G+AB with the pass switch (GABS) "
        "on the source netlist (typical, 27 C)",
        "", "Made by `python3 scripts/l2_output_pad/sim_split_cut.py` (docs/migration/l2-output-pad/PARTITION_75UM.md).")
    variants = [("source", None)] + [(c, make(c)) for c in CUTS]
    variants = [v for v in variants if not CUT or v[0] in CUT]
    if 1 in SEC:
        hdr("", "## 1. Equivalence, slot powered and enabled (vd = 0, load 1 kOhm to vref = 1.0 V)", "",
            "| netlist | DVDD (V) | gain | offset (mV) | I_Q out (uA) | I(DVDD) (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for tag, src in variants:
            S.SRC = src or SRC0
            S.fixture_loop = (lambda: "") if src else _fixture0
            for v in (3.0, 5.5):
                r = gain(v)
                o = measure(tag, v, "on")
                r.update(S.loop(vdd=v))
                r.update(S.acl(vdd=v))
                print(f"| {tag} | {v} | {r.get('gain', float('nan')):.4f} | {r.get('offset', float('nan')) * 1e3:.2f}"
                      f" | {o.get('iqp', float('nan')) * 1e6:.1f} | {-o.get('i(vdvdd)', float('nan')) * 1e6:.1f}"
                      f" | {r.get('T0_db', float('nan')):.1f} | {r.get('fc', float('nan')) / 1e6:.2f}"
                      f" | {r.get('pm', float('nan')):.1f} | {r.get('bw', float('nan')) / 1e6:.2f} |", flush=True)
    if 2 in SEC:
        hdr("", "## 2. Lines between slot part and pad part (pi line per crossing net: series R, C/2 to DVSS at each end; "
            "coupling C between neighbours in the pin order)", "",
            "| cut | line | DVDD (V) | gain | I_Q out (uA) | T0 (dB) | fc (MHz) | PM (deg) | BW (MHz) | peaking (dB) |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for c in CUTS:
            if CUT and c not in CUT:
                continue
            for lab, rl, cl, cc in (("250 um: 100 Ohm, 50 fF, 10 fF", 100, 50e-15, 10e-15),
                                    ("1 mm: 400 Ohm, 200 fF, 40 fF", 400, 200e-15, 40e-15),
                                    ("2 mm: 800 Ohm, 400 fF, 80 fF", 800, 400e-15, 80e-15)):
                S.SRC = make(c, rl, cl, cc)
                S.fixture_loop = lambda: ""
                for v in (3.0, 5.5):
                    r = gain(v)
                    o = measure(c, v, "on")
                    r.update(S.loop(vdd=v))
                    r.update(S.acl(vdd=v))
                    print(f"| {c} | {lab} | {v} | {r.get('gain', float('nan')):.4f} | {o.get('iqp', float('nan')) * 1e6:.1f}"
                          f" | {r.get('T0_db', float('nan')):.1f} | {r.get('fc', float('nan')) / 1e6:.2f}"
                          f" | {r.get('pm', float('nan')):.1f} | {r.get('bw', float('nan')) / 1e6:.2f}"
                          f" | {r.get('peak_db', float('nan')):.2f} |", flush=True)
    if 3 in SEC:
        hdr("", "## 3. Slot part unpowered (slot vdd_5v0 and vdd_3v3 gated off, ring up, VDD 3.3 V), pad forced through 1 kOhm", "",
            "The slot's dead vdd_5v0 is loaded by rload to ground (10 kOhm / 1 kOhm: the rest of the slot's analog as a "
              "resistor; its real load is not known). source = today's pad with en_3v3 = 0, vinp = vinn = vref = 0, "
              "iref = 0. V(OP gates) = a (GABS: ag, behind the pass switch). Back-power = current from the pad nets into "
              "the dead vdd_5v0 = V(slot vdd_5v0) / rload. (With nothing on the dead node, 1 TOhm, it floats and the "
              "operating point is not unique: not tabulated.)", "",
            "| netlist | rload | DVDD (V) | V source (V) | I into pad (uA) | V(OP gates) | V(b) | V(en_hvd) | V(slot vdd_5v0) | back-power (uA) | I(DVDD) (uA) | I_Q out (uA) |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for tag, src in variants:
            S.SRC = src or SRC0
            for rload in (("10k", "1k") if src else ("-",)):
                for v in (3.0, 5.5):
                    for vp in (0.0, 1.0, v):
                        o = measure(tag, v, "dead", vpad=vp, rload=rload if src else "1e12")
                        if "error" in o:
                            print(f"| {tag} | {rload} | {v} | {vp} | ERROR {o['error'][:200]} |")
                            continue
                        vs = o.get("v(x1.vdd_s)")
                        bp = "-" if vs is None else f"{vs / (1e4 if rload == '10k' else 1e3) * 1e6:.1f}"
                        print(f"| {tag} | {rload} | {v} | {vp:.1f} | {-o['ipad'] * 1e6:.2f} | {o['vg']:.3f} | {o['v(x1.b)']:.3f}"
                              f" | {o['v(x1.en_hvd)']:.3f} | {'-' if vs is None else f'{vs:.3f}'} | {bp} | {-o['i(vdvdd)'] * 1e6:.2f}"
                              f" | {o['iqp'] * 1e6:.3f} |", flush=True)
    if 4 in SEC:
        S.SRC = SRC0
        hdr("", "## 4. Output current into a shorted pad (source netlist = every cut: the output stage and its gate drive "
            "are the same; enabled, vd = 0, pad forced by an ideal source from 0 to DVDD)", "",
            "| DVDD (V) | sourced at pad = 0 V (mA) | sunk at pad = DVDD (mA) | largest abs(I) (mA) |", "| --- | --- | --- | --- |")
        for v in (3.0, 3.3, 5.5):
            i0, i1, imax = short_circuit(v)
            print(f"| {v} | {i0 * 1e3:.2f} | {-i1 * 1e3:.2f} | {imax * 1e3:.2f} |", flush=True)
    if 5 in SEC:
        hdr("", "## 5. Headroom at DVDD = 3.0 V (vd -2.5 ... +2.5 V, load 1 kOhm to vref = 1.0 V)", "",
            "| netlist | linear vd range (V, slope 0.5 +- 10 %) | pad range (V) |", "| --- | --- | --- |")
        for tag, src in variants:
            S.SRC = src or SRC0
            a, b, lo, hi = headroom(3.0)
            print(f"| {tag} | {a:+.2f} .. {b:+.2f} | {lo:.3f} .. {hi:.3f} |", flush=True)
    S.SRC = SRC0


_fixture0 = S.fixture_loop
if __name__ == "__main__":
    main()
