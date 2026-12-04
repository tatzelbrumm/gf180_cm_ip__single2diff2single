#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Draws the ESD testbench sheets of task V row 8 (one-time drawing aid; once written, the .sch files are the source
and may be edited by hand; do not rerun this over hand edits).

For each delivered pad (gf180mcu_IOPadSingle2Diff, gf180mcu_IOPadDiff2Single) it writes, into
macros/<pad>/verification/cace/templates_esd/:
  <pad>_tb_esd_hbm.sch   HBM (100 pF, 1.5 kOhm, 7.5 uH) into the pad; tester ground on the DVSS or the DVDD ring node
  <pad>_tb_esd_cdm.sch   field-induced CDM: the chip charged against the field plate, the pad discharged through the
                          pogo (R_cdm, L_cdm); chip reference = the DVSS ring node
  esd_clamp_dvss.sym     symbol of the pad library's power-pad rail clamp (scripts/esd/gf180mcu_ocd_io__dvss_folded.spice)
Common to both: the DUT, the rail clamp of a gf180mcu_ocd_io power pad behind the ring resistances r_ring_dvdd /
r_ring_dvss, the slot-side pins loaded with c_core || r_core to DVSS, VDD tied to VSS by 1 MOhm; for the output pad
(no Rsub of its own) VSS is tied to DVSS by r_sub. Every value is a CACE condition (see <pad>_esd.yaml).

usage: python3 -I scripts/esd/make_esd_sheets.py        (from the repository root)
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HDR = "v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nE {}\n"

# pin offsets of the symbols used (read from their .sym files)
TWO = {"P": (0, -30), "M": (0, 30)}                   # devices/res.sym, capa.sym (p, m), ind.sym (p, m)
CLAMP = {"DVDD": (-20, -80), "VDD": (20, -80), "DVSS": (-20, 80), "VSS": (20, 80)}
PADS = {
    "gf180mcu_IOPadSingle2Diff": {
        "pins": {"DVDD": (40, -180), "DVSS": (40, 180), "VDD": (-40, -180), "VSS": (-40, 180), "pad": (-180, 0),
                 "outn": (180, -120), "outp": (180, -80), "vref": (180, -40), "vbp": (180, 0), "vcm": (180, 40),
                 "x": (180, 80), "y": (180, 120)},
        "core": ["outn", "outp", "vref", "vbp", "vcm", "x", "y"], "pad_side": -1, "rsub": True},
    "gf180mcu_IOPadDiff2Single": {
        "pins": {"DVDD": (-40, -180), "DVSS": (-40, 180), "VDD": (40, -180), "VSS": (40, 180), "pad": (180, 0),
                 "en_hvd": (-180, -120), "vfb": (-180, -80), "vabp": (-180, -40), "a": (-180, 0), "vcn2": (-180, 40),
                 "b": (-180, 80), "vabn": (-180, 120)},
        "core": ["en_hvd", "vfb", "vabp", "a", "vcn2", "b", "vabn"], "pad_side": 1, "rsub": True},
}


def rot_off(off, rot, flip):
    x, y = off
    if flip:
        x = -x
    for _ in range(rot % 4):
        x, y = -y, x
    return x, y


class Sheet:
    def __init__(self):
        self.lines, self.n = [], {}

    def name(self, pfx):
        self.n[pfx] = self.n.get(pfx, 0) + 1
        return f"{pfx}{self.n[pfx]}"

    def inst(self, sym, x, y, rot, flip, props):
        self.lines.append(f"C {{{sym}}} {x} {y} {rot} {flip} {{{props}}}")

    def wire(self, pts, lab=""):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            self.lines.append(f"N {x1} {y1} {x2} {y2} {{lab={lab}}}")

    def lab(self, x, y, net, flip=0, kind="lab_pin"):
        self.inst(f"devices/{kind}.sym", x, y, 0, flip, f"name={self.name('l')} sig_type=std_logic lab={net}")

    def text(self, x, y, s, size=0.3):
        self.lines.append(f"T {{{s}}} {x} {y} 0 0 {size} {size} {{}}")

    def two(self, sym, x, y, rot, props):
        """two-terminal device; returns (pin1, pin2) positions"""
        self.inst(sym, x, y, rot, 0, props)
        a, b = (rot_off(o, rot, 0) for o in ((0, -30), (0, 30)))
        return (x + a[0], y + a[1]), (x + b[0], y + b[1])

    def write(self, path):
        open(path, "w").write(HDR + "\n".join(self.lines) + "\n")


def common(s, pad, cfg, kind):
    """DUT, rails, clamp, slot-side loads; returns geometry needed by the stress network"""
    side = cfg["pad_side"]                     # -1: pad pin on the left (input pad), +1: on the right (output pad)
    X0, Y0 = 900, -600
    P = {k: (X0 + v[0], Y0 + v[1]) for k, v in cfg["pins"].items()}
    s.inst(f"{pad}.sym", X0, Y0, 0, 0, "name=xdut")
    # rails: DVDD / DVSS run away from the pad, through the ring resistance, to the clamp
    xr = X0 - side * 400                       # ring resistor column
    xc = X0 - side * 700                       # clamp column
    dvdd, dvss = P["DVDD"], P["DVSS"]
    yt, yb = -860, -380
    s.wire([dvdd, (dvdd[0], yt), (xr + side * 30, yt)], "dvdd")
    a, b = s.two("devices/res.sym", xr, yt, 1, "name=Rring_dvdd value=CACE\\{r_ring_dvdd\\} footprint=1206 device=resistor m=1")
    s.wire([(xr - side * 30, yt), (xc - 20, yt), (xc - 20, -700)], "rdvdd")
    s.lab((dvdd[0] + xr + side * 30) // 2 // 10 * 10, yt, "dvdd", 0, "lab_wire")
    s.lab((xr - side * 30 + xc - 20) // 2 // 10 * 10, yt, "rdvdd", 0, "lab_wire")
    s.wire([dvss, (dvss[0], yb), (xr + side * 30, yb)], "dvss")
    s.two("devices/res.sym", xr, yb, 1, "name=Rring_dvss value=CACE\\{r_ring_dvss\\} footprint=1206 device=resistor m=1")
    s.wire([(xr - side * 30, yb), (xc - 20, yb), (xc - 20, -540)], "rdvss")
    s.lab((dvss[0] + xr + side * 30) // 2 // 10 * 10, yb, "dvss", 0, "lab_wire")
    s.lab((xr - side * 30 + xc - 20) // 2 // 10 * 10, yb, "rdvss", 0, "lab_wire")
    s.inst("esd_clamp_dvss.sym", xc, -620, 0, 0, "name=xclamp")
    xk = xc - 20 + side * 120
    s.two("devices/capa.sym", xk, -620, 0, "name=Cring m=1 value=CACE\\{c_ring\\} footprint=1206 device=\"ceramic capacitor\"")
    s.wire([(xk, -650), (xk, yt)], "rdvdd")
    s.wire([(xk, -590), (xk, yb)], "rdvss")
    s.text(xk + 10, -700, "ring decoupling", 0.2)
    s.wire([(xc + 20, -700), (xc + 20, -740)], "vdd")
    s.lab(xc + 20, -740, "vdd", 1)
    s.wire([(xc + 20, -540), (xc + 20, -500)], "vss")
    s.lab(xc + 20, -500, "vss", 1)
    s.text(xc - 120, -800, "rail clamp of a gf180mcu_ocd_io power pad", 0.25)
    # VDD, VSS of the DUT
    vdd, vss = P["VDD"], P["VSS"]
    s.wire([vdd, (vdd[0], vdd[1] - 40)], "vdd")
    s.lab(vdd[0], vdd[1] - 40, "vdd", 1)
    if cfg["rsub"]:
        # VSS to DVSS through r_sub, the shared substrate (the input pad's sheet has its own 1 Ohm Rsub as well;
        # the extracted pads have none)
        s.wire([vss, (vss[0], vss[1] + 40)], "vss")
        s.lab(vss[0], vss[1] + 40, "vss", 1)
        s.two("devices/res.sym", vss[0], vss[1] + 70, 0, "name=Rsub value=CACE\\{r_sub\\} footprint=1206 device=resistor m=1")
        s.wire([(vss[0], vss[1] + 100), (dvss[0], vss[1] + 100), (dvss[0], yb)], "dvss")
    else:
        s.wire([vss, (vss[0], vss[1] + 60)], "vss")
        s.lab(vss[0], vss[1] + 60, "vss", 1)
    # slot-side pins: label stubs at the DUT, loads c_core || r_core to the dvss bus in one row
    for net in cfg["core"]:
        px, py = P[net]
        s.wire([(px, py), (px - side * 40, py)], net)
        s.lab(px - side * 40, py, net, 0 if side > 0 else 1)
    yr, ybus = -180, -150
    xs, pitch, dcr = (420, 180, 80) if side < 0 else (480, 150, 75)
    for i, net in enumerate(cfg["core"]):
        cx = xs + pitch * i
        s.two("devices/capa.sym", cx, yr, 0, f"name=Cc_{net} m=1 value=CACE\\{{c_core\\}} footprint=1206 device=\"ceramic capacitor\"")
        s.two("devices/res.sym", cx + dcr, yr, 0, f"name=Rc_{net} value=CACE\\{{r_core\\}} footprint=1206 device=resistor m=1")
        s.wire([(cx, yr - 30), (cx + dcr, yr - 30)], net)
        s.lab(cx, yr - 30, net, 0)
    xend = xs + pitch * (len(cfg["core"]) - 1) + dcr
    s.wire([(xs - 40, ybus), (xend + 20, ybus)], "dvss")
    s.lab(xs - 40, ybus, "dvss", 0)
    # VDD to VSS, 1 MOhm (VDD carries no device of either pad)
    xv = xend + 100 if side < 0 else xs - 160
    s.two("devices/res.sym", xv, yr, 0, "name=Rvdd value=1meg footprint=1206 device=resistor m=1")
    s.lab(xv, yr - 30, "vdd", 0)
    s.lab(xv, yr + 30, "vss", 1)
    s.text(xs - 40, -270, "slot-side pins: c_core || r_core to DVSS (the slot is not simulated)", 0.25)
    return P, xr, xc, yt, yb, side


def hbm(pad, cfg, out):
    s = Sheet()
    P, xr, xc, yt, yb, side = common(s, pad, cfg, "hbm")
    pad_p = P["pad"]
    yg = -40                                    # tester ground bus
    # HBM network on the pad side: pad -- R_hbm -- L_hbm -- C_hbm (charged to vstress) -- ground
    xR, xL, xC = pad_p[0] + side * 200, pad_p[0] + side * 360, pad_p[0] + side * 480
    s.two("devices/res.sym", xR, pad_p[1], 1, "name=Rhbm value=CACE\\{r_hbm\\} footprint=1206 device=resistor m=1")
    s.two("devices/ind.sym", xL, pad_p[1], 1, "name=Lhbm m=1 value=CACE\\{l_hbm\\} footprint=1206 device=inductor")
    s.wire([pad_p, (xR - side * 30, pad_p[1])], "pad")
    s.lab((pad_p[0] + xR - side * 30) // 2 // 10 * 10, pad_p[1], "pad", 0, "lab_wire")
    s.wire([(xR + side * 30, pad_p[1]), (xL - side * 30, pad_p[1])], "hl")
    s.wire([(xL + side * 30, pad_p[1]), (xC, pad_p[1]), (xC, yg - 60)], "hv")
    s.two("devices/capa.sym", xC, yg - 30, 0, "name=Chbm m=1 value=\"CACE\\{c_hbm\\} ic=CACE\\{vstress\\}\" footprint=1206 device=\"ceramic capacitor\"")
    s.lab(xC, pad_p[1], "hv", 0 if side < 0 else 1, "lab_wire")
    # tester ground: through r_gnd_dvss to the DVSS ring node, through r_gnd_dvdd to the DVDD ring node
    xg1, xg2 = xc - 20 - side * 200, xc - 20 - side * 420
    for xg, node, ycon, val in ((xg1, "rdvss", yb, "r_gnd_dvss"), (xg2, "rdvdd", yt, "r_gnd_dvdd")):
        s.two("devices/res.sym", xg, yg - 30, 0, f"name=R{val[2:]} value=CACE\\{{{val}\\}} footprint=1206 device=resistor m=1")
        s.wire([(xg, yg - 60), (xg, ycon), (xc - 20, ycon)], node)
    # tester ground on the VSS ring (pad-to-VSS stress)
    xg3 = xg2 - side * 220
    s.two("devices/res.sym", xg3, yg - 30, 0, "name=Rgnd_vss value=CACE\\{r_gnd_vss\\} footprint=1206 device=resistor m=1")
    s.wire([(xg3, yg - 60), (xg3, yg - 100)], "vss")
    s.lab(xg3, yg - 100, "vss", 1)
    xmin, xmax = min(xC, xg1, xg2, xg3, xc) - 40, max(xC, xg1, xg2, xg3, xc) + 40
    s.wire([(xmin, yg), (xmax, yg)], "0")
    s.inst("devices/gnd.sym", xC, yg, 0, 0, "name=l0g lab=0")
    code(s, "hbm")
    notes(s, pad, "HBM", "pad zapped from C_hbm (charged to vstress) through L_hbm and R_hbm; tester ground on the DVSS "
          "ring node (r_gnd_dvss small) or on the DVDD ring node (r_gnd_dvdd small); every node starts at 0 V (uic).")
    s.write(out)


def cdm(pad, cfg, out):
    s = Sheet()
    P, xr, xc, yt, yb, side = common(s, pad, cfg, "cdm")
    pad_p = P["pad"]
    yp = -40                                    # field plate / pogo ground bus (node 'plate')
    xR, xL, xT = pad_p[0] + side * 200, pad_p[0] + side * 360, pad_p[0] + side * 480
    s.two("devices/res.sym", xR, pad_p[1], 1, "name=Rcdm value=CACE\\{r_cdm\\} footprint=1206 device=resistor m=1")
    s.two("devices/ind.sym", xL, pad_p[1], 1, "name=Lcdm m=1 value=CACE\\{l_cdm\\} footprint=1206 device=inductor")
    s.wire([pad_p, (xR - side * 30, pad_p[1])], "pad")
    s.lab((pad_p[0] + xR - side * 30) // 2 // 10 * 10, pad_p[1], "pad", 0, "lab_wire")
    s.wire([(xR + side * 30, pad_p[1]), (xL - side * 30, pad_p[1])], "pl")
    s.wire([(xL + side * 30, pad_p[1]), (xT, pad_p[1]), (xT, yp)], "plate")
    s.lab(xT, pad_p[1], "plate", 0 if side < 0 else 1, "lab_wire")
    # body capacitances of the charged chip to the plate, each charged to vcdm (chip frame: the plate starts at -vcdm)
    caps = [("rdvss", "c_b_dvss", yb), ("rdvdd", "c_b_dvdd", yt)]
    xb1, xb2 = xc - 20 - side * 200, xc - 20 - side * 420
    for xb, (node, val, ycon) in zip((xb1, xb2), caps):
        s.two("devices/capa.sym", xb, yp - 30, 0, f"name=Cb_{node[1:]} m=1 value=\"CACE\\{{{val}\\}} ic=CACE\\{{vcdm\\}}\" footprint=1206 device=\"ceramic capacitor\"")
        s.wire([(xb, yp - 60), (xb, ycon), (xc - 20, ycon)], node)
    for k, (node, val) in enumerate((("vss", "c_b_vss"), ("vdd", "c_b_vdd"))):
        xb = xT + side * (120 + 200 * k)
        s.two("devices/capa.sym", xb, yp - 30, 0, f"name=Cb_{node} m=1 value=\"CACE\\{{{val}\\}} ic=CACE\\{{vcdm\\}}\" footprint=1206 device=\"ceramic capacitor\"")
        s.lab(xb, yp - 60, node, 1)
    xs = [xT, xb1, xb2, xT + side * 120, xT + side * 320]
    s.wire([(min(xs) - 40, yp), (max(xs) + 40, yp)], "plate")
    # chip reference: the DVSS ring node to ngspice ground through 1 mOhm (as the HBM tester ground)
    xg = xb1 - side * 80
    s.wire([(xb1, yb), (xg, yb)], "rdvss")
    s.two("devices/res.sym", xg, yb + 30, 0, "name=Rref value=1m footprint=1206 device=resistor m=1")
    s.inst("devices/gnd.sym", xg, yb + 60, 0, 0, "name=l0g lab=0")
    code(s, "cdm")
    notes(s, pad, "CDM (field-induced)", "chip frame: every chip node starts at 0 V, the field plate at -vcdm (.ic); the body "
          "capacitances c_b_* hold the charge; the pad touches the grounded pogo (R_cdm, L_cdm) at t = 0.")
    s.write(out)


MODEL = """.include $::180MCU_MODELS/design.ngspice
.lib $::180MCU_MODELS/sm141064.ngspice CACE\\{corner_mos\\}
.lib $::180MCU_MODELS/sm141064.ngspice CACE\\{corner_res=res_typical\\}
.include CACE\\{root\\}/../../../scripts/esd/moscap_linear.spice
.lib $::180MCU_MODELS/sm141064.ngspice diode_typical
.include CACE\\{root\\}/../../../scripts/esd/gf180mcu_ocd_io__dvss_folded.spice"""

CTRL = {
    "hbm": ("tran 0.1n 300n 0 0.5n uic", "lhbm"),
    "cdm": ("tran 1p 3n 0 2p uic", "lcdm"),
}


def code(s, kind):
    tran, ind = CTRL[kind]
    ic = "\n.ic v(plate)=CACE[-1*CACE\\{vcdm\\}]" if kind == "cdm" else ""
    dut = "CACE\\{root\\}/cace/netlist_esd/CACE\\{view\\}/CACE\\{DUT_name\\}.spice"
    ng = f""".include {dut}
.temp CACE\\{{temp\\}}{ic}
.options wnflag=1 savecurrents method=gear reltol=1e-3 abstol=1e-9 vntol=1e-5 gmin=1e-12 itl4=50
.control
save all
{tran}
shell python3 -I CACE\\{{root\\}}/../../../scripts/esd/esd_probes.py {dut} CACE\\{{DUT_name\\}} CACE\\{{simpath\\}}/CACE\\{{filename\\}}_CACE\\{{N\\}}_eval.cir CACE\\{{simpath\\}}/CACE\\{{filename\\}}_CACE\\{{N\\}}_devices.csv
source CACE\\{{simpath\\}}/CACE\\{{filename\\}}_CACE\\{{N\\}}_eval.cir
let vpk = vecmax(abs(v(pad) - v(dvss)))
let ipk = vecmax(abs(i({ind})))
let vrail = vecmax(abs(v(dvdd) - v(dvss)))
let tend = vecmax(time)
echo $&tend $&vpk $&ipk $&vrail $&vox_core $&vox_esd $&vox_cap $&vds_esd $&jd_esd $&jd_dio > CACE\\{{simpath\\}}/CACE\\{{filename\\}}_CACE\\{{N\\}}.data
.endc"""
    s.inst("devices/code_shown.sym", 60, 60, 0, 0, f"name=MODEL\nonly_toplevel=true\nformat=\"tcleval( @value )\"\nvalue=\"\n{MODEL}\n\"")
    s.inst("devices/code_shown.sym", 1000, 60, 0, 0, f"name=NGSPICE\nonly_toplevel=true\nvalue=\"\n{ng}\n\"")


def notes(s, pad, what, how):
    s.text(60, -1240, f"Template: ESD {what} - {pad}", 0.45)
    s.text(60, -1190, how, 0.25)
    s.text(60, -1160, "Device stresses: scripts/esd/esd_probes.py on the simulated DUT netlist (schematic or rcx), "
           "sourced after the transient; per-device table <simpath>/*_devices.csv.", 0.25)
    s.inst("devices/title.sym", 160, 420, 0, 0, "name=l0t author=\"Christoph Maier\"")


CLAMP_SYM = """v {xschem version=3.4.8RC file_version=1.3}
G {}
K {type=primitive
format="@name @pinlist gf180mcu_ocd_io__dvss_folded"
template="name=xclamp"
}
V {}
S {}
E {}
L 4 -60 -60 60 -60 {}
L 4 60 -60 60 60 {}
L 4 60 60 -60 60 {}
L 4 -60 60 -60 -60 {}
L 4 -20 -80 -20 -60 {}
L 4 20 -80 20 -60 {}
L 4 -20 60 -20 80 {}
L 4 20 60 20 80 {}
B 5 -22.5 -82.5 -17.5 -77.5 {name=DVDD dir=inout}
B 5 -22.5 77.5 -17.5 82.5 {name=DVSS dir=inout}
B 5 17.5 -82.5 22.5 -77.5 {name=VDD dir=inout}
B 5 17.5 77.5 22.5 82.5 {name=VSS dir=inout}
T {DVDD} -18 -56 0 0 0.15 0.15 {}
T {VDD} 22 -56 0 0 0.15 0.15 {}
T {DVSS} -18 44 0 0 0.15 0.15 {}
T {VSS} 22 44 0 0 0.15 0.15 {}
T {rail clamp} -40 -10 0 0 0.2 0.2 {}
T {@name} 64 -20 0 0 0.2 0.2 {}
"""


def main():
    for pad, cfg in PADS.items():
        d = os.path.join(ROOT, "macros", pad, "verification", "cace", "templates_esd")
        os.makedirs(d, exist_ok=True)
        hbm(pad, cfg, os.path.join(d, f"{pad}_tb_esd_hbm.sch"))
        cdm(pad, cfg, os.path.join(d, f"{pad}_tb_esd_cdm.sch"))
        open(os.path.join(d, "esd_clamp_dvss.sym"), "w").write(CLAMP_SYM)
        print("wrote", d)


if __name__ == "__main__":
    main()
