"""Specs of the per-block testbenches (block_tb.py): pins, stand-ins, cases and checks, per
docs/migration/g2-slot/BLOCK_TB_PLAN.md (approved, 7352f3dc). Check kinds: S spec, I IHP original, P proposed limit,
R regression window (not a spec; its source run is named)."""
import subprocess, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))

def GIT_REF():
    try:
        return subprocess.run(["git", "-C", ROOT, "describe", "--always", "--dirty", "--abbrev=8"], capture_output=True,
                              text=True).stdout.strip()
    except Exception:
        return "?"


def K(cond, **over):
    c, t, s = cond
    s = dict(s); s.update(over)
    return (c, t, tuple(sorted(s.items())))


def g(R, cond, case, k, **over):
    return R[K(cond, **over)][case][k]


def vdd_of(cond):
    return cond[2].get("vdd", cond[2].get("vdd5"))


def t_settle(rows, tr, frac=0.9):
    """time after the ramp end (tr) at which the waveform first reaches frac of its final value (mean of the last 10 %)"""
    n = len(rows)
    fin = sum(r[1] for r in rows[int(0.9 * n):]) / max(1, n - int(0.9 * n))
    sg = 1 if fin >= 0 else -1          # signed: a reverse current during the ramp does not count as settled
    for t, v in rows:
        if sg * v >= frac * abs(fin) and t > 0:
            return t - tr
    return None

TYP33 = lambda cond: cond[0] == "typical" and cond[1] == 27 and vdd_of(cond) == 3.3
AT55 = lambda cond: vdd_of(cond) == 5.5
TYP_T = lambda cond: cond[0] == "typical" and vdd_of(cond) == 3.3 and cond[1] == 125
OA_SRC = "results/dist_corners_oa.txt @ cd9e1fb1 (legs 4.099 .. 6.035 uA, typical 27 C 3.3 V 4.879 uA, 20 units each)"
BG_SRC = "results/tracking.txt @ cd9e1fb1 (I x R_unit 0.7538 .. 0.8021 V) and dist_corners_bg.txt @ cd9e1fb1"
SU_SRC = "results/startup_psrr.txt @ 02a1852d (90 % within -0.41 .. +0.58 us of the ramp end)"

SUP5 = {"vdd5": "dc {vdd} pwl(0 {vdd0} {tr} {vdd})"}
P_SUP = {"vdd": 3.3, "vdd0": "{vdd}", "tr": "1u"}

BLOCKS = {}

# ---------------------------------------------------------------- oa_core_pd
BLOCKS["oa_core_pd"] = dict(
    dir="oa_core_pd", symdir="oa_core_pd", sym="oa_core_pd.sym",
    title="Oguey-Aebischer core alone: unit current, supply, start-up, disable.",
    notes=["DUT x1 = oa_core_pd. vdd from Vvdd5 (dc, or a 1 us ramp in the start-up case); en / en_b at vdd_5v0 levels "
           "(from s16_ctrl's oa5 / oa5_b in the slot).",
           "Stand-in [N1] (code block STANDIN): the readout, a copy of P0 (4 / 4 um) and of its cascode P0C (1 / 1 um) on "
           "the core's gate lines vpg / vpc, into an ammeter Vrd at 2.0 V: the unit current a distribution leg copies 20 x.",
           "Cases: on (op), off (op, en = 0), startup (vdd and en ramp 0 -> vdd in 1 us). Limits and kinds: results/oa_core_pd_tb_*.md."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"en": ("V", "Ven", "dc {en_v} pwl(0 {en0} {tr} {en_v})"), "en_b": ("V", "Venb", "dc {enb_v}")},
    right={"vpg": ("lab", None, "vpg"), "vpc": ("lab", None, "vpc")},
    standin="""* [N1] readout of the unit current: a copy of P0 and of its cascode P0C (the bias_dist_pd leg's unit), into 2.0 V
XRP0 rp0 vpg vdd5 vdd5 pfet_06v0 W=4u L=4u nf=1
XRP0C rd vpc rp0 vdd5 pfet_06v0 W=1u L=1u nf=1
Vrd rd 0 2.0""",
    standins=["[N1] readout: copies of P0 (pfet 4 / 4 um) and P0C (1 / 1 um) on vpg / vpc into an ammeter at 2.0 V (the unit "
              "current a bias_dist_pd leg copies 20 x)"],
    params=dict(P_SUP, en_v="{vdd}", en0="{en_v}", enb_v=0),
    cases=[dict(name="on", analysis="op", let=dict(iunit="i(Vrd)", idut="-i(Vvdd5) - i(Vrd)", vpg="v(vpg)", vpc="v(vpc)")),
           dict(name="off", analysis="op", params=dict(en_v=0, enb_v="{vdd}"),
                let=dict(idut="-i(Vvdd5) - i(Vrd)", vgap="v(vdd5) - v(vpg)")),
           dict(name="startup", analysis="tran 10n 8u 0 20n", params=dict(vdd0=0, en0=0), wrdata={"su.txt": "i(Vrd)"})],
    checks=[
        dict(id="OA-R1", kind="R", what="unit current, typical 27 C 3.3 V (4.879 uA / 20 = 0.2440 uA) +- 5 %", unit="uA", scale=1e6,
             limit=(0.2318, 0.2562), when=TYP33, fn=lambda R, c: g(R, c, "on", "iunit"), src=OA_SRC),
        dict(id="OA-R2", kind="R", what="unit current, every run (0.205 .. 0.302 uA, 5 % margin)", unit="uA", scale=1e6,
             limit=(0.195, 0.317), fn=lambda R, c: g(R, c, "on", "iunit"), src=OA_SRC),
        dict(id="OA-R3", kind="R", what="unit current, supply 3.0 -> 5.5 V (per corner / temperature)", unit="%", scale=100,
             limit=(-2.5, 2.5), when=AT55,
             fn=lambda R, c: g(R, c, "on", "iunit") / g(R, c, "on", "iunit", vdd=3.0) - 1, src=OA_SRC + "; +0.3 .. +1.4 % there"),
        dict(id="OA-R4", kind="R", what="start-up: 90 % of the final unit current, after the 1 us ramp ends", unit="us", scale=1e6,
             limit=(None, 2.0), fn=lambda R, c: t_settle(g(R, c, "startup", "_su.txt"), 1e-6), src=SU_SRC),
        dict(id="OA-P1", kind="P", what="disabled: supply current of the core", unit="nA", scale=1e9, limit=(None, 10),
             fn=lambda R, c: g(R, c, "off", "idut"), src="INTERFACE.md section 3 (disabled = 0); number proposed"),
        dict(id="OA-P2", kind="P", what="disabled: vdd - vpg (SVPG holds the mirror off)", unit="mV", scale=1e3, limit=(None, 50),
             fn=lambda R, c: g(R, c, "off", "vgap"), src="sheet note (SVPG pulls vpg to vdd); number proposed"),
    ])

# ---------------------------------------------------------------- bg_core_pd
RUNIT = """XRU1 rd ru1 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRU2 ru1 ru2 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRU3 ru2 ru3 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRU4 ru3 0 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u"""
BLOCKS["bg_core_pd"] = dict(
    dir="bg_core_pd", symdir="bg_core_pd", sym="bg_core_pd.sym",
    title="Bandgap core alone: unit current x the pads' unit resistor (tracking), temperature, supply, start-up, disable.",
    notes=["DUT x1 = bg_core_pd. vdd from Vvdd5 (dc, or a 1 us ramp in the start-up case); en / en_b at vdd_5v0 levels.",
           "Stand-in [N1] (STANDIN): the readout, a copy of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) on vpg / vpc, into a "
           "copy of the pads' unit resistor R_unit (4 x 36.3 um stripes of ppolyf_u_1k_6p0): v(rd) = I x R_unit.",
           "Cases: on (op), off (op), startup (1 us ramp)."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"en": ("V", "Ven", "dc {en_v} pwl(0 {en0} {tr} {en_v})"), "en_b": ("V", "Venb", "dc {enb_v}")},
    right={"vpg": ("lab", None, "vpg"), "vpc": ("lab", None, "vpc")},
    standin="""* [N1] readout: a copy of PB and its cascode PBC (a bias_dist_pd BG leg, 1 : 1) into the pads' unit resistor
XRPB rpb vpg vdd5 vdd5 pfet_06v0 W=24u L=4u nf=4
XRPBC rd vpc rpb vdd5 pfet_06v0 W=12u L=1u nf=2
* R_unit: the pads' unit resistor, 4 stripes of ppolyf_u_1k_6p0 1 x 36.3 um in series
""" + RUNIT,
    standins=["[N1] readout: copies of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) on vpg / vpc into R_unit, the pads' unit "
              "resistor (4 x 36.3 um stripes of ppolyf_u_1k_6p0): v(rd) = I x R_unit"],
    params=dict(P_SUP, en_v="{vdd}", en0="{en_v}", enb_v=0),
    cases=[dict(name="on", analysis="op", let=dict(vir="v(rd)", idut="-i(Vvdd5)", vcas="v(vpg) - v(vpc)")),
           dict(name="off", analysis="op", params=dict(en_v=0, enb_v="{vdd}"), let=dict(idut="-i(Vvdd5)")),
           dict(name="startup", analysis="tran 10n 8u 0 20n", params=dict(vdd0=0, en0=0), wrdata={"su.txt": "v(rd)"})],
    checks=[
        dict(id="BG-R1", kind="R", what="I x R_unit, every run (0.754 .. 0.802 V)", unit="V", limit=(0.73, 0.83),
             fn=lambda R, c: g(R, c, "on", "vir"), src=BG_SRC),
        dict(id="BG-R2", kind="R", what="I x R_unit over temperature (-40 / 125 C vs 27 C), per corner and supply "
             "(source -1.56 .. +0.82 %)", unit="%", scale=100, limit=(-2.0, 1.5), when=lambda c: c[1] != 27,
             fn=lambda R, c: g(R, c[:1] + (c[1],) + c[2:], "on", "vir") / R[(c[0], 27, tuple(sorted(c[2].items())))]["on"]["vir"] - 1,
             src=BG_SRC + "; window from its V_bg column over all corners (-1.56 .. +0.82 %); the plan's 1.5 % came from the typical corner only"),
        dict(id="BG-R3", kind="R", what="I x R_unit, supply 3.0 -> 5.5 V", unit="%", scale=100, limit=(-5.0, 5.0), when=AT55,
             fn=lambda R, c: g(R, c, "on", "vir") / g(R, c, "on", "vir", vdd=3.0) - 1, src=BG_SRC + "; +3.6 .. +3.8 % there"),
        dict(id="BG-R4", kind="R", what="start-up: 90 % of the final I x R_unit after the 1 us ramp ends", unit="us", scale=1e6,
             limit=(None, 2.0), fn=lambda R, c: t_settle(g(R, c, "startup", "_su.txt"), 1e-6), src=SU_SRC),
        dict(id="BG-P1", kind="P", what="disabled: supply current of the core", unit="nA", scale=1e9, limit=(None, 10),
             fn=lambda R, c: g(R, c, "off", "idut"), src="INTERFACE.md section 3 (disabled = 0); number proposed"),
    ])

# ---------------------------------------------------------------- bias_dist_pd
def _bits(k):
    return [(k >> i) & 1 for i in range(3)]

DIST_TRUTH = [dict(name=f"tt_{sel}_{k}", analysis="op",
                   params=dict(selv=("{vdd}" if sel == "bg" else 0), selbv=(0 if sel == "bg" else "{vdd}"),
                               ioa=(0 if sel == "bg" else "{iu}"), rsv=("1k" if sel == "bg" else "1T"),
                               **{f"e{j}": ("{vdd}" if b else 0) for j, b in enumerate(_bits(k))}),
                   let=dict(i0="i(Vo0)", i1="i(Vo1)", i2="i(Vo2)", iv="i(Vov)"))
              for sel in ("oa", "bg") for k in range(8)]
BLOCKS["bias_dist_pd"] = dict(
    dir="bias_dist_pd", symdir="bias_dist_pd", sym="bias_dist_pd.sym",
    title="Distribution alone: leg currents, selection truth table, compliance, supply.",
    notes=["DUT x1 = bias_dist_pd. Outputs iout0..2 and ivcm into ammeters Vo0..2 / Vov at vo (1.0 V; 0.7 / 1.4 V in the "
           "compliance cases: the pads' NMOS diode range, INTERFACE.md).",
           "Stand-ins (STANDIN): [N1] the OA core's gate lines from diode-connected copies of P0 / P0C fed by the unit current "
           "ioa (0.244 uA), with SVPG as a resistor rsv to vdd (1 TOhm on, 1 kOhm when the OA core is off: selbg = 1);",
           "[N2] the bandgap core's gate lines from copies of PB / PBC fed by 5 uA (ibg), vpc_bg = vpg_bg - 0.38 V (Vcas; "
           "the core's own vpg - vpc, bg_core_pd_tb). The bandgap runs whenever the slot is enabled.",
           "Cases: on_oa / on_bg (op), compliance (vo 0.7 / 1.4 V), truth table (16 op: selbg x en0_b..en2_b)."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"vpg_oa": ("lab", None, "vpg_oa"), "vpc_oa": ("lab", None, "vpc_oa"), "vpg_bg": ("lab", None, "vpg_bg"),
          "vpc_bg": ("lab", None, "vpc_bg"), "en0_b": ("V", "Ve0", "dc {e0}"), "en1_b": ("V", "Ve1", "dc {e1}"),
          "en2_b": ("V", "Ve2", "dc {e2}"), "selbg": ("V", "Vsel", "dc {selv}"), "selbg_b": ("V", "Vselb", "dc {selbv}")},
    right={"iout0": ("VA", "Vo0", "dc {vo}"), "iout1": ("VA", "Vo1", "dc {vo}"), "iout2": ("VA", "Vo2", "dc {vo}"),
           "ivcm": ("VA", "Vov", "dc {vo}")},
    standin="""* [N1] OA core stand-in: diode-connected copies of P0 (4 / 4) and P0C (1 / 1) fed by the unit current ioa;
*      SVPG (the core's pull-up when off) as rsv: 1 TOhm while the OA core runs, 1 kOhm when it is off (selbg = 1)
XSP0 vpg_oa vpg_oa vdd5 vdd5 pfet_06v0 W=4u L=4u nf=1
XSP0C vpc_oa vpc_oa vpg_oa vdd5 pfet_06v0 W=1u L=1u nf=1
IOA vpc_oa 0 {ioa}
RSV vpg_oa vdd5 {rsv}
* [N2] bandgap core stand-in: copies of PB (24 / 4 nf 4) and PBC (12 / 1 nf 2), vpg_bg fed by ibg; vpc_bg = vpg_bg - vcas
XSPB spb vpg_bg vdd5 vdd5 pfet_06v0 W=24u L=4u nf=4
XSPBC vpg_bg vpc_bg spb vdd5 pfet_06v0 W=12u L=1u nf=2
IBG vpg_bg 0 {ibg}
VCAS vpg_bg vpc_bg {vcas}""",
    standins=["[N1] OA core: diode-connected copies of P0 (4 / 4 um) and P0C (1 / 1 um) fed by the unit current 0.244 uA, "
              "SVPG as a resistor to vdd (1 TOhm on / 1 kOhm off)",
              "[N2] bandgap core: copies of PB (24 / 4 um nf 4) and PBC (12 / 1 um nf 2) fed by 5 uA, vpc_bg = vpg_bg - 0.38 V"],
    params=dict(P_SUP, iu="0.244u", ioa="{iu}", rsv="1T", ibg="5u", vcas=0.38, vo=1.0, selv=0, selbv="{vdd}", e0=0, e1=0, e2=0),
    cases=[dict(name="on_oa", analysis="op", let=dict(i0="i(Vo0)", i1="i(Vo1)", i2="i(Vo2)", iv="i(Vov)")),
           dict(name="on_bg", analysis="op", params=dict(selv="{vdd}", selbv=0, ioa=0, rsv="1k"),
                let=dict(i0="i(Vo0)", i1="i(Vo1)", i2="i(Vo2)", iv="i(Vov)")),
           dict(name="oa_lo", analysis="op", params=dict(vo=0.7), let=dict(i1="i(Vo1)", iv="i(Vov)")),
           dict(name="oa_hi", analysis="op", params=dict(vo=1.4), let=dict(i1="i(Vo1)", iv="i(Vov)")),
           dict(name="bg_lo", analysis="op", params=dict(vo=0.7, selv="{vdd}", selbv=0, ioa=0, rsv="1k"), let=dict(i1="i(Vo1)")),
           dict(name="bg_hi", analysis="op", params=dict(vo=1.4, selv="{vdd}", selbv=0, ioa=0, rsv="1k"), let=dict(i1="i(Vo1)")),
           ] + DIST_TRUTH,
    checks=[
        dict(id="DI-I1", kind="I", what="truth table: a leg with enk_b = 1 is off (16 states x 3 legs)", unit="nA", scale=1e9,
             limit=(None, 1.0),
             fn=lambda R, c: [g(R, c, f"tt_{s}_{k}", f"i{j}") for s in ("oa", "bg") for k in range(8) for j in range(3) if _bits(k)[j]],
             src="IHP macros/bias_dist_pd/testbenches/spice/tb_truth.spice (function); 1 nA proposed"),
        dict(id="DI-I2", kind="I", what="truth table: a leg with enk_b = 0 carries its full current (vs all on), +-1 %", unit="%", scale=100,
             limit=(-1.0, 1.0),
             fn=lambda R, c: [g(R, c, f"tt_{s}_{k}", f"i{j}") / g(R, c, f"tt_{s}_0", f"i{j}") - 1
                              for s in ("oa", "bg") for k in range(8) for j in range(3) if not _bits(k)[j]],
             src="IHP tb_truth.spice (function); 1 % proposed"),
        dict(id="DI-S1", kind="S", what="ivcm from the bandgap leg in every state (both selections, all enables): >= 4 uA", unit="uA",
             scale=1e6, limit=(4.0, None),
             fn=lambda R, c: [g(R, c, f"tt_{s}_{k}", "iv") for s in ("oa", "bg") for k in range(8)],
             src="SUMMARY section 0 item 2 (the bandgap makes vcm whenever the slot is enabled)"),
        dict(id="DI-P1", kind="P", what="OA legs: iout / (20 x unit) - 1", unit="%", scale=100, limit=(-3, 3),
             fn=lambda R, c: [g(R, c, "on_oa", f"i{j}") / (20 * 0.244e-6) - 1 for j in range(3)], src="proposed (PO = 20 x P0)"),
        dict(id="DI-P2", kind="P", what="BG legs: iout / 5 uA - 1 (PB0..2 = PB)", unit="%", scale=100, limit=(-3, 3),
             fn=lambda R, c: [g(R, c, "on_bg", f"i{j}") / 5e-6 - 1 for j in range(3)], src="proposed (1 : 1 copy)"),
        dict(id="DI-P3", kind="P", what="compliance: i(1.4 V) / i(0.7 V) - 1, OA and BG legs and ivcm", unit="%", scale=100,
             limit=(-1, 1),
             fn=lambda R, c: [g(R, c, "oa_hi", "i1") / g(R, c, "oa_lo", "i1") - 1, g(R, c, "bg_hi", "i1") / g(R, c, "bg_lo", "i1") - 1,
                              g(R, c, "oa_hi", "iv") / g(R, c, "oa_lo", "iv") - 1],
             src="INTERFACE.md (iref pin 0.7 .. 1.4 V); 1 % proposed"),
        dict(id="DI-P4", kind="P", what="leg to leg (systematic): max / min - 1 of iout0..2", unit="%", scale=100, limit=(None, 0.5),
             fn=lambda R, c: [max(v) / min(v) - 1 for v in ([g(R, c, s, f"i{j}") for j in range(3)] for s in ("on_oa", "on_bg"))],
             src="proposed"),
        dict(id="DI-R1", kind="R", what="supply 3.0 -> 5.5 V, OA and BG legs (with ideal stand-in inputs)", unit="%", scale=100,
             limit=(-2, 2), when=AT55,
             fn=lambda R, c: [g(R, c, s, "i1") / g(R, c, s, "i1", vdd=3.0) - 1 for s in ("on_oa", "on_bg")],
             src=OA_SRC + " (+0.3 .. +1.4 % with the core)"),
    ])

# ---------------------------------------------------------------- replica bias
IVCM_STANDIN = """* [N-ivcm] the bandgap leg: a current that follows 1 / R of the resistor stripe. An ideal vbgi across a copy of the
*   pads' unit resistor R_unit (vbgi = the bandgap's typical I x R_unit at this supply: 0.7644 V at 3.0 V + 11.16 mV/V,
*   bg_core_pd_tb / tracking.txt @ cd9e1fb1); its current, scaled by kv, flows into ivcm (CCCS FIV)
VBGI rsa 0 {vbgi}
XRS1 rsa rs1 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRS2 rs1 rs2 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRS3 rs2 rs3 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
XRS4 rs3 0 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.3u
FIV ivcm 0 VBGI {kv}"""
IVCM_NAME = ("[N-ivcm] bandgap leg: the bandgap's typical I x R_unit at the run's supply (0.7644 V at 3.0 V + 11.16 mV/V; "
             "bg_core_pd_tb, tracking.txt @ cd9e1fb1) across a copy of R_unit (4 x 36.3 um stripes of ppolyf_u_1k_6p0), its current "
             "mirrored into ivcm by a CCCS (keeps the 1 / R tracking vcm relies on)")
VCM_WIN = lambda c: (1.03, 1.15) if vdd_of(c) <= 3.0 else (1.03, 1.25)
LIM_SRC = "coordinator, docs/migration/coordinator/LIMIT_CHANGES.md; deck pad_ref_rb (vcm_3v0 / 3v3 / 5v0)"


def win_check(id_, what, case, key, wins, src, kind="S", unit="V"):
    """value within a condition-dependent window: reported as distance to the nearer edge (>= 0 passes)"""
    return dict(id=id_, kind=kind, what=what + " (reported: margin to the nearer window edge)", unit=unit, limit=(0, None),
                fn=lambda R, c: min(g(R, c, case, key) - wins(c)[0], wins(c)[1] - g(R, c, case, key)), src=src)

TREE = "bias_tree_rb_tb, its first all-corner run @ 11839d6e (sheet = the block as committed there)"
BLOCKS["bias_tree_rb"] = dict(
    dir="pad_ref_rb", symdir="pad_ref_rb", sym="bias_tree_rb.sym",
    title="Replica bias tree alone: ni / vbp / vbnc from iref, disable.",
    notes=["DUT x1 = bias_tree_rb. iref = 5 uA from an ideal source (the distribution leg); outputs ni, vbp, vbnc are gate "
           "lines, loaded by 1 pF. No neighbour stand-in.", "Cases: on (op), off (op: en = 0, iref = 0, as the slot does)."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"iref": ("I", "Iref", "dc {iref}"), "en": ("V", "Ven", "dc {en_v}"), "en_b": ("V", "Venb", "dc {enb_v}")},
    right={"ni": ("C", "Cni", "1p"), "vbp": ("C", "Cvbp", "1p"), "vbnc": ("C", "Cvbnc", "1p")},
    standin="", standins=["none (iref is an ideal 5 uA source)"],
    params=dict(P_SUP, iref="5u", en_v="{vdd}", enb_v=0),
    cases=[dict(name="on", analysis="op", let=dict(ni="v(ni)", vsg="v(vdd5) - v(vbp)", vbnc="v(vbnc)", idut="-i(Vvdd5)")),
           dict(name="off", analysis="op", params=dict(iref=0, en_v=0, enb_v="{vdd}"),
                let=dict(ni="v(ni)", vsg="v(vdd5) - v(vbp)", vbnc="v(vbnc)", idut="-i(Vvdd5)"))],
    checks=[
        dict(id="TR-R1", kind="R", what="ni (0.795 .. 1.170 V in the source run)", unit="V", limit=(0.75, 1.23),
             fn=lambda R, c: g(R, c, "on", "ni"), src=TREE),
        dict(id="TR-R2", kind="R", what="vdd - vbp (0.982 .. 1.383 V)", unit="V", limit=(0.93, 1.45),
             fn=lambda R, c: g(R, c, "on", "vsg"), src=TREE),
        dict(id="TR-R3", kind="R", what="vbnc (1.299 .. 1.811 V)", unit="V", limit=(1.23, 1.90),
             fn=lambda R, c: g(R, c, "on", "vbnc"), src=TREE),
        dict(id="TR-R4", kind="R", what="supply current, enabled (4.03 .. 4.33 uA)", unit="uA", scale=1e6, limit=(3.8, 4.6),
             fn=lambda R, c: g(R, c, "on", "idut"), src=TREE),
        dict(id="TR-P1", kind="P", what="disabled: ni (TDN pulls it to vss)", unit="mV", scale=1e3, limit=(None, 10),
             fn=lambda R, c: g(R, c, "off", "ni"), src="proposed"),
        dict(id="TR-P2", kind="P", what="disabled: supply current", unit="nA", scale=1e9, limit=(None, 10),
             fn=lambda R, c: g(R, c, "off", "idut"), src="INTERFACE.md section 3 (disabled = 0); number proposed"),
        dict(id="TR-P3", kind="P", what="disabled: vdd - vbp and vbnc (information: the tree has no pull on them; vcm / vref "
             "have their own pull-downs, VCM-S2 / VRF-S3)", unit="V", limit=(None, None),
             fn=lambda R, c: [g(R, c, "off", "vsg"), g(R, c, "off", "vbnc")],
             src="information; the plan's proposed 10 mV rail check on vbp / vbnc is dropped (no pull in the design)"),
    ])

BLOCKS["vcm_rb"] = dict(
    dir="pad_ref_rb", symdir="pad_ref_rb", sym="vcm_rb.sym",
    title="vcm generator alone: vcm = ivcm x RVCM buffered; window, follower error, load, disable.",
    notes=["DUT x1 = vcm_rb. Load on vcm: an ideal current iload (0, +-0.1 uA).",
           "Stand-ins (STANDIN): [N-vbp] the tree's vbp from a diode-connected copy of BP (8 / 4 um) fed by 2 uA (the tree's "
           "NBP current at iref = 5 uA); [N-ivcm] the bandgap leg as a current following 1 / R (the bandgap's typical I x R_unit across a copy of R_unit).",
           "Cases: on, load +0.1 / -0.1 uA, off (en_b = 1, ivcm and the tree off)."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"vbp": ("lab", None, "vbp"), "ivcm": ("lab", None, "ivcm"), "en_b": ("V", "Venb", "dc {enb_v}")},
    right={"vcm": ("I", "Iload", "dc {iload}")},
    standin="""* [N-vbp] the tree's vbp: a diode-connected copy of BP (8 / 4) fed by ibp (2 uA, NBP = 2 / 5 of NI at iref 5 uA)
XSBP vbp vbp vdd5 vdd5 pfet_06v0 W=8u L=4u nf=1
IBP vbp 0 {ibp}
""" + IVCM_STANDIN,
    standins=["[N-vbp] tree: a diode-connected copy of BP (8 / 4 um) fed by 2 uA", IVCM_NAME],
    params=dict(P_SUP, ibp="2u", vbgi="{0.7644+0.01116*(vdd-3.0)}", kv=1, iload=0, enb_v=0),
    cases=[dict(name="on", analysis="op", let=dict(vcm="v(vcm)", verr="v(vcm) - v(ivcm)", idut="-i(Vvdd5)")),
           dict(name="ldp", analysis="op", params=dict(iload="0.1u"), let=dict(vcm="v(vcm)")),
           dict(name="ldn", analysis="op", params=dict(iload="-0.1u"), let=dict(vcm="v(vcm)")),
           dict(name="off", analysis="op", params=dict(enb_v="{vdd}", kv=0, ibp=0), let=dict(vcm="v(vcm)"))],
    checks=[
        win_check("VCM-S1", "vcm with the tracking ivcm (1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V above)", "on", "vcm", VCM_WIN, LIM_SRC),
        dict(id="VCM-P1", kind="P", what="follower error vcm - v(ivcm)", unit="mV", scale=1e3, limit=(-5, 5),
             fn=lambda R, c: g(R, c, "on", "verr"), src="proposed"),
        dict(id="VCM-P2", kind="P", what="load +-0.1 uA (an upper bound of the switch and pad leakage on vcm): vcm change",
             unit="mV", scale=1e3, limit=(-5, 5),
             fn=lambda R, c: [g(R, c, "ldp", "vcm") - g(R, c, "on", "vcm"), g(R, c, "ldn", "vcm") - g(R, c, "on", "vcm")],
             src="proposed; changed from the plan's +-10 uA: vcm drives gates only and the follower is not built for a DC load"),
        dict(id="VCM-P3", kind="P", what="output resistance of the follower, from the +-0.1 uA load (information)", unit="kOhm",
             scale=1e-3, limit=(None, None),
             fn=lambda R, c: (g(R, c, "ldn", "vcm") - g(R, c, "ldp", "vcm")) / 0.2e-6, src="information"),
        dict(id="VCM-S2", kind="S", what="disabled: vcm", unit="mV", scale=1e3, limit=(None, 1),
             fn=lambda R, c: g(R, c, "off", "vcm"), src="deck pad_ref_rb, pd_params (Vcm <= 0.001 V)"),
    ])

VREF_WIN = lambda c: {-40: (0.10, 1.15), 27: (0.13, 1.2), 125: (0.37, 1.28)}[c[1]]
BLOCKS["vref_s2d_rb"] = dict(
    dir="pad_ref_rb", symdir="pad_ref_rb", sym="vref_s2d_rb.sym",
    title="vref generator alone: vref windows of the deck, the input pad's 0.45 V, disable.",
    notes=["DUT x1 = vref_s2d_rb, vref loaded by 1 pF.",
           "Stand-ins (STANDIN): [N-ni] a diode-connected copy of NI (6 / 6 um nf 5) fed by iref = 5 uA; [N-vbnc] a "
           "diode-connected copy of BNC (1 / 15 um) fed by 2 uA (PBNC = BP's current).", "Cases: on, off (en_b = 1, tree off)."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"ni": ("lab", None, "ni"), "vbnc": ("lab", None, "vbnc"), "en_b": ("V", "Venb", "dc {enb_v}")},
    right={"vref": ("C", "Cvref", "1p")},
    standin="""* [N-ni] the tree's ni: a diode-connected copy of NI (6 / 6 nf 5) fed by iref
XSNI ni ni 0 0 nfet_06v0 W=6u L=6u nf=5
INI vdd5 ni {iref}
* [N-vbnc] the tree's vbnc: a diode-connected copy of BNC (1 / 15) fed by PBNC's 2 uA
XSBNC vbnc vbnc 0 0 nfet_06v0 W=1u L=15u nf=1
IBNC vdd5 vbnc {ibnc}""",
    standins=["[N-ni] a diode-connected copy of NI (6 / 6 um nf 5) fed by 5 uA", "[N-vbnc] a diode-connected copy of BNC (1 / 15 um) fed by 2 uA"],
    params=dict(P_SUP, iref="5u", ibnc="2u", enb_v=0),
    cases=[dict(name="on", analysis="op", let=dict(vref="v(vref)", idut="-i(Vvdd5)")),
           dict(name="off", analysis="op", params=dict(enb_v="{vdd}", iref=0, ibnc=0), let=dict(vref="v(vref)"))],
    checks=[
        win_check("VRF-S1", "vref in the deck's window (cold 0.10 .. 1.15, room 0.13 .. 1.2, hot 0.37 .. 1.28 V)", "on", "vref",
                  VREF_WIN, "deck pad_ref_rb (vref_cold / room / hot)"),
        dict(id="VRF-S2", kind="S", what="vref >= 0.45 V (the input pad's need)", unit="V", limit=(0.45, None),
             fn=lambda R, c: g(R, c, "on", "vref"), src="INTERFACE.md (accepted by g2-input-pad)"),
        dict(id="VRF-S3", kind="S", what="disabled: vref", unit="mV", scale=1e3, limit=(None, 1),
             fn=lambda R, c: g(R, c, "off", "vref"), src="deck pad_ref_rb, pd_params (Vref <= 0.001 V)"),
    ])

import math as _m
C_VCM = 24e-6 * 24e-6 * (0.001293 + 0.000863 * _m.tanh(1.052632 * 1.1 + 0.736842))
C_VREF = 36e-6 * 36e-6 * (0.001293 + 0.000863 * _m.tanh(1.052632 * 0.6 + 0.736842))
BLOCKS["bypass_rb"] = dict(
    dir="pad_ref_rb", symdir="pad_ref_rb", sym="bypass_rb.sym",
    title="Bypass capacitors alone: small-signal C at vcm (1.1 V) and vref (0.6 V).",
    notes=[f"DUT x1 = bypass_rb. Vvcm / Vvref hold the bias (1.1 / 0.6 V) and carry the 1 V AC stimulus in turn; C = |Im I| / (2 pi f) "
           f"at 1 MHz. Design (PDK model, typical): {C_VCM*1e12:.3f} pF at vcm, {C_VREF*1e12:.3f} pF at vref.", "No stand-in."],
    sup={"vcm": "vcm", "vref": "vref", "vss": "GND"},
    supsrc={"vcm": "dc {vcmv} ac {acm}", "vref": "dc {vrefv} ac {acr}"},
    left={}, right={}, standin="", standins=["none"],
    params=dict(vdd=0, vcmv=1.1, vrefv=0.6, acm=1, acr=0),
    supplies=[{"vdd": 0}],
    cases=[dict(name="cm", analysis="ac lin 1 1meg 1meg", let=dict(c="abs(imag(i(Vvcm))) / (2 * 3.14159265 * 1e6)")),
           dict(name="cr", analysis="ac lin 1 1meg 1meg", params=dict(acm=0, acr=1),
                let=dict(c="abs(imag(i(Vvref))) / (2 * 3.14159265 * 1e6)"))],
    checks=[
        dict(id="BYP-P1", kind="P", what=f"C at vcm / design ({C_VCM*1e12:.3f} pF) - 1", unit="%", scale=100, limit=(-20, 20),
             fn=lambda R, c: g(R, c, "cm", "c") / C_VCM - 1, src="proposed (design value from the PDK model, typical)"),
        dict(id="BYP-P2", kind="P", what=f"C at vref / design ({C_VREF*1e12:.3f} pF) - 1", unit="%", scale=100, limit=(-20, 20),
             fn=lambda R, c: g(R, c, "cr", "c") / C_VREF - 1, src="proposed"),
    ])

BLOCKS["pad_ref_rb"] = dict(
    dir="pad_ref_rb", symdir="pad_ref_rb", sym="pad_ref_rb.sym",
    title="Replica bias (tree + vcm + vref + bypass): the deck's vcm / vref / Ib rows, power-down.",
    notes=["DUT x1 = pad_ref_rb. iref = 5 uA ideal (distribution leg); vcm / vref loaded by 1 pF.",
           "Stand-in (STANDIN): [N-ivcm] the bandgap leg as a current following 1 / R. Ib = I(vdd) of the block alone; the "
           "deck's model also contains the bandgap core and the vcm leg; the owner's 35 / 46 uA limit applies there (LIMIT_CHANGES 95f8bf7a).", "Cases: on, off (en = 0, iref = ivcm = 0)."],
    sup={"vdd": "vdd5", "vss": "GND"}, supsrc=SUP5,
    left={"iref": ("I", "Iref", "dc {iref}"), "ivcm": ("lab", None, "ivcm"), "en": ("V", "Ven", "dc {en_v}"),
          "en_b": ("V", "Venb", "dc {enb_v}")},
    right={"vcm": ("C", "Cvcm", "1p"), "vref": ("C", "Cvref", "1p")},
    standin=IVCM_STANDIN, standins=[IVCM_NAME],
    params=dict(P_SUP, iref="5u", vbgi="{0.7644+0.01116*(vdd-3.0)}", kv=1, en_v="{vdd}", enb_v=0),
    cases=[dict(name="on", analysis="op", let=dict(vcm="v(vcm)", vref="v(vref)", ib="-i(Vvdd5)")),
           dict(name="off", analysis="op", params=dict(iref=0, kv=0, en_v=0, enb_v="{vdd}"),
                let=dict(vcm="v(vcm)", vref="v(vref)", ib="-i(Vvdd5)"))],
    checks=[
        win_check("PRB-S1", "vcm (1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V above)", "on", "vcm", VCM_WIN, LIM_SRC),
        win_check("PRB-S2", "vref in the deck's window (cold / room / hot)", "on", "vref", VREF_WIN, "deck pad_ref_rb"),
        dict(id="PRB-S3", kind="S", what="vref >= 0.45 V", unit="V", limit=(0.45, None), fn=lambda R, c: g(R, c, "on", "vref"),
             src="INTERFACE.md"),
        dict(id="PRB-R1", kind="R", what="Ib of the block alone (10.68 .. 11.56 uA in the source run)", unit="uA", scale=1e6,
             limit=(9.6, 12.7), fn=lambda R, c: g(R, c, "on", "ib"),
             src="pad_ref_rb_tb all-corner run @ 454f3bd9. The owner's Ib limit (<= 35 uA typical, <= 46 uA over corners; "
                 "LIMIT_CHANGES.md, migration 95f8bf7a) applies to the deck's measurement with the bandgap core and the vcm leg"),
        dict(id="PRB-S6", kind="S", what="power-down: vcm, vref", unit="mV", scale=1e3, limit=(None, 1),
             fn=lambda R, c: [g(R, c, "off", "vcm"), g(R, c, "off", "vref")], src="deck pad_ref_rb, pd_params"),
        dict(id="PRB-S7", kind="S", what="power-down: Ib", unit="uA", scale=1e6, limit=(None, 0.1),
             fn=lambda R, c: g(R, c, "off", "ib"), src="deck pad_ref_rb, pd_params (Ib <= 0.1 uA)"),
    ])

# ---------------------------------------------------------------- control
def decode(en, d):
    """the decoder equations of s16_ctrl.spice (header): d = [d0..d6]"""
    valid = d[3] and not d[4]
    s, m, f, x, b = (d[0] and valid), (d[1] and valid), (d[2] and valid), (d[5] and valid), (d[6] and valid)
    return dict(en=en, ld=en and not f and not s, lx=en and not f and s, sb=en and m and not f, bd=en and f,
                rc=en and not x, oa=en and not b, bs=b)

T_STATE = 100e-9
MODE_IN = ["enable"] + [f"d{i}" for i in range(7)]
MODE_OUT = ["en", "ld", "lx", "sb", "bd", "rc", "oa", "bs"]


def mode_samples(R, cond):
    rows = g(R, cond, "truth", "_tt.txt")
    v3 = cond[2]["v3"]
    out = []
    j = 0
    for k in range(256):
        t = (k + 0.8) * T_STATE
        while j < len(rows) - 1 and rows[j][0] < t:
            j += 1
        r = rows[j]
        ins = [(k >> i) & 1 for i in range(8)]
        exp = decode(ins[0], ins[1:])
        out.append((k, ins, {n: r[1 + i] for i, n in enumerate(MODE_OUT)}, exp, -r[1 + len(MODE_OUT)], v3))
    return out


def mode_wrong(R, c):
    return sum(1 for k, ins, got, exp, i3, v3 in mode_samples(R, c) for n in MODE_OUT if (got[n] > v3 / 2) != bool(exp[n]))


def mode_err(R, c):
    return max(abs(got[n] - (v3 if exp[n] else 0)) for k, ins, got, exp, i3, v3 in mode_samples(R, c) for n in MODE_OUT)


SUP3 = {"vdd3": "dc {v3}"}
BLOCKS["s16_mode"] = dict(
    dir="s16_ctrl", symdir="s16_ctrl", sym="s16_mode.sym",
    title="Mode decoder alone: all 256 input combinations, output levels, static current.",
    notes=["DUT x1 = s16_mode on vdd3. The eight inputs count through 0..255 (enable = bit 0, d0..d6 = bits 1..7), "
           "100 ns per state; outputs are sampled 80 ns into each state and compared with the decoder equations of s16_ctrl.spice.",
           "Static current: a second case replaces the inputs by behavioural sources decoding a DC sweep 0..255 (true operating points).",
           "No stand-in (ideal logic sources)."],
    sup={"vdd3": "vdd3", "vss": "GND"}, supsrc=SUP3,
    left={p: ("V", f"V{p}", f"pulse(0 {{v3}} {2**i * 100}n 1n 1n {2**i * 100 - 2}n {2**(i+1) * 100}n)") for i, p in enumerate(MODE_IN)},
    right={p: ("lab", None, p) for p in MODE_OUT},
    standin="", standins=["none (ideal logic sources)"],
    params=dict(v3=3.3), supplies=[{"v3": v} for v in (3.0, 3.3, 3.6)],
    cases=[dict(name="truth", analysis="tran 1n 25.6u 0 5n",
                wrdata={"tt.txt": " ".join(f"v({n})" for n in MODE_OUT) + " i(Vvdd3)"}),
           # static current: the inputs as behavioural sources decoding a DC sweep 0..255 (one true operating point per state)
           dict(name="static", analysis="dc Vkk 0 255 1", wrdata={"st.txt": "i(Vvdd3)"},
                subst=[(rf"^V{p} {p} GND .*$", f"B{p} {p} GND V = {{v3}} * (floor(v(kk) / {2**i} + 1e-6) - 2 * floor(v(kk) / {2**(i+1)} + 1e-6))"
                        + ("\nVkk kk 0 0" if i == 0 else "")) for i, p in enumerate(MODE_IN)])],
    checks=[
        dict(id="MOD-S1", kind="S", what="outputs in the wrong logic state (256 states x 8 outputs)", unit="", limit=(None, 0),
             fn=mode_wrong, src="mode definition, s16_ctrl.spice header / CONTROL_PINLIST.md (IHP slot 7 modes)"),
        dict(id="MOD-S2", kind="S", what="output level error (high vs vdd3, low vs 0)", unit="V", limit=(None, 0.1),
             fn=mode_err, src="deck en_ctrl (Verr <= 0.1 V)"),
        dict(id="MOD-S3", kind="S", what="static I(vdd3), worst of the 256 states (DC operating points)", unit="nA", scale=1e9,
             limit=(None, 240), fn=lambda R, c: max(-r[1] for r in g(R, c, "static", "_st.txt")), src="deck en_ctrl (I_vdd3 <= 240 nA)"),
    ])

SUP35 = {"vdd3": "dc {v3} pwl(0 {v30} {tr} {v3})", "vdd5": "dc {vdd} pwl(0 {vdd0} {tr5} {vdd})"}
P35 = dict(v3=3.3, v30="{v3}", tr="1u", vdd=5.0, vdd0="{vdd}", tr5="1u")
SUPS35 = [{"v3": 3.0, "vdd": 3.0}, {"v3": 3.3, "vdd": 3.3}, {"v3": 3.3, "vdd": 5.0}, {"v3": 3.6, "vdd": 5.5}, {"v3": 3.0, "vdd": 5.5}]


def ls_threshold(R, c):
    rows = g(R, c, "sweep", "_sw.txt")
    v5, v3 = c[2]["vdd"], c[2]["v3"]
    for (a, va), (b, vb) in zip(rows, rows[1:]):
        if (va - v5 / 2) * (vb - v5 / 2) <= 0 and va != vb:
            return (a + (b - a) * (v5 / 2 - va) / (vb - va)) / v3
    return None

BLOCKS["s16_ls5"] = dict(
    dir="s16_ctrl", symdir="s16_ctrl", sym="s16_ls5.sym",
    title="3.3 -> 5 V shifter alone (std_inv_2 + level_shift_5v wired inverted + hv_inv_1): levels, threshold, power-up, static current.",
    notes=["DUT x1 = s16_ls5. Vin drives in at vdd3 levels; out / out_b are on vdd5.",
           "Cases: lo / hi (op), sweep (dc, in 0 -> 3.0 V), powerup (vdd3 = 0, vdd5 ramped in 10 us, in = 0).",
           "Caveat (SUMMARY section 8): the drawn level_shift_5v's power-up state is set by its layout parasitics; this checks the schematic."],
    sup={"vdd3": "vdd3", "vdd5": "vdd5", "vss": "GND"}, supsrc=SUP35,
    left={"in": ("V", "Vin", "dc {vin}")}, right={"out": ("lab", None, "out"), "out_b": ("lab", None, "out_b")},
    standin="", standins=["none (ideal logic source)"],
    params=dict(P35, vin=0), supplies=SUPS35,
    cases=[dict(name="lo", analysis="op", let=dict(out="v(out)", outb="v(out_b)", i5="-i(Vvdd5)", i3="-i(Vvdd3)")),
           dict(name="hi", analysis="op", params=dict(vin="{v3}"), let=dict(out="v(out)", outb="v(out_b)", i5="-i(Vvdd5)", i3="-i(Vvdd3)")),
           dict(name="sweep", analysis="dc Vin 0 3.0 0.005", wrdata={"sw.txt": "v(out)"}),
           dict(name="powerup", analysis="tran 10n 14u 0 50n", params=dict(v3=0, vdd0=0, tr5="10u"),
                meas=["meas tran pout avg v(out) from=12u to=14u", "meas tran poutb avg v(out_b) from=12u to=14u"],
                meas_keys=["pout", "poutb"])],
    checks=[
        dict(id="LS-S1", kind="S", what="output levels, in = 0 and in = vdd3 (error vs the rail)", unit="V", limit=(None, 0.1),
             fn=lambda R, c: [g(R, c, "lo", "out"), c[2]["vdd"] - g(R, c, "lo", "outb"), c[2]["vdd"] - g(R, c, "hi", "out"),
                              g(R, c, "hi", "outb")], src="deck en_ctrl (Verr <= 0.1 V)"),
        dict(id="LS-P1", kind="P", what="input threshold / vdd3", unit="", limit=(0.2, 0.8), fn=ls_threshold,
             src="proposed; 0.2 .. 0.8 accepted by the coordinator (the driver is s16_mode's CMOS output); was 0.3 .. 0.7"),
        dict(id="LS-S2", kind="S", what="power-up with vdd3 off: out low and out_b high (error vs the rail)", unit="V",
             limit=(None, 0.1), fn=lambda R, c: [g(R, c, "powerup", "pout"), c[2]["vdd"] - g(R, c, "powerup", "poutb")],
             src="owner decision 2026-12-02 (power-up means off); schematic only"),
        dict(id="LS-P2", kind="P", what="static I(vdd5), both states", unit="nA", scale=1e9, limit=(None, 45),
             fn=lambda R, c: [g(R, c, "lo", "i5"), g(R, c, "hi", "i5")], src="deck en_ctrl I_vdd5 364 nA / 8 shifters (split proposed)"),
    ])

# s16_ctrl: modes, switch matrix, logic outputs, static currents, delays, enable rule
SW_NETS = ["outp", "outn", "vinp", "vinn", "bus0", "bus1", "vcm_rb", "vref_rb", "vcm_pad", "vref_pad"]
SW = [("outp", "vinp", "ld"), ("outn", "vinn", "ld"), ("outp", "vinn", "lx"), ("outn", "vinp", "lx"), ("outp", "bus0", "sb"),
      ("outn", "bus1", "sb"), ("bus0", "vinp", "bd"), ("bus1", "vinn", "bd"), ("vcm_rb", "vcm_pad", "rc"), ("vref_rb", "vref_pad", "rc")]
# small offsets around each net's working voltage (1.1 V signal nets, 1.15 V vcm, 0.6 V vref), so that every switch is
# measured near one operating point and the least-squares solve over the loops of the matrix stays consistent
PAT = {"A": [1.14, 1.12, 1.10, 1.08, 1.06, 1.13, 1.17, 0.62, 1.13, 0.58],
       # leakage: three levels give every switch >= 1 V (the matrix has odd loops: outp-bus0-vinp)
       "L": [2.5, 2.5, 0.5, 0.5, 1.5, 1.5, 2.5, 2.5, 0.5, 0.5]}
MODES = {"default": (1, {}), "key_only": (1, {3}), "bad_key": (1, {0, 3, 4}), "swap": (1, {0, 3}), "mon": (1, {1, 3}),
         "feed": (1, {0, 1, 2, 3}), "ext": (1, {3, 5}), "bg_select": (1, {3, 6}), "disabled": (0, set())}
CTRL_LOGIC = ["en_3v3", "en_3v3_b", "en5", "en5_b", "oa5", "oa5_b", "bg5", "bg5_b", "bs5", "bs5_b"]


def _mode_case(m, p):
    en, bits = MODES[m]
    par = {"en": "{v3}" if en else 0, **{f"b{i}": ("{v3}" if i in bits else 0) for i in range(7)},
           **{f"v_{n}": PAT[p][j] for j, n in enumerate(SW_NETS)}}
    let = {f"i_{n}": f"i(V{n})" for n in SW_NETS}
    let.update({n: f"v({n})" for n in CTRL_LOGIC})
    let.update(i3="-i(Vvdd3)", i5="-i(Vvdd5)")
    return dict(name=f"{m}_{p}", analysis="op", params=par, let=let)


def switch_g(R, c, m):
    """solve only for the switches the mode table closes (a forest in every mode: exact); return their conductances and
    the largest net current the solution leaves unexplained (an unexpectedly closed switch leaves microamps)"""
    import numpy as np
    en, bits = MODES[m]
    exp = decode(en, [int(i in bits) for i in range(7)])
    on = [k for k, (_, _, s_) in enumerate(SW) if exp[s_]]
    V = dict(zip(SW_NETS, PAT["A"]))
    y = np.array([g(R, c, f"{m}_A", f"i_{n}") for n in SW_NETS])
    if not on:
        return [], float(np.max(np.abs(y)))
    A = np.array([[(V[SW[k][1]] - V[SW[k][0]]) if SW[k][0] == n else (V[SW[k][0]] - V[SW[k][1]]) if SW[k][1] == n else 0
                   for k in on] for n in SW_NETS])
    gk, *_ = np.linalg.lstsq(A, y, rcond=None)
    return list(gk), float(np.max(np.abs(y - A @ gk)))


def ctrl_logic_err(R, c, m):
    en, bits = MODES[m]
    d = decode(en, [int(i in bits) for i in range(7)])
    v3, v5 = c[2]["v3"], c[2]["vdd"]
    exp = {"en_3v3": v3 * en, "en_3v3_b": v3 * (1 - en), "en5": v5 * en, "en5_b": v5 * (1 - en), "oa5": v5 * d["oa"],
           "oa5_b": v5 * (1 - d["oa"]), "bg5": v5 * en, "bg5_b": v5 * (1 - en), "bs5": v5 * d["bs"], "bs5_b": v5 * (1 - d["bs"])}
    return max(abs(g(R, c, f"{m}_A", n) - exp[n]) for n in CTRL_LOGIC)


def edge(rows, col, level, rising, after=0):
    for a, b in zip(rows, rows[1:]):
        if a[0] < after:
            continue
        if (a[col] - level) * (b[col] - level) <= 0 and a[col] != b[col] and ((b[col] > a[col]) == rising):
            return a[0] + (b[0] - a[0]) * (level - a[col]) / (b[col] - a[col])
    return None


def ctrl_delay(R, c, rising):
    rows = g(R, c, "delay", "_dl.txt")
    v3 = c[2]["v3"]
    t0 = edge(rows, 1, v3 / 2, rising, 0.4e-6 if rising else 1.9e-6)
    t1 = edge(rows, 2, v3 / 2, rising, t0)
    return t1 - t0

BLOCKS["s16_ctrl"] = dict(
    dir="s16_ctrl", symdir="s16_ctrl", sym="s16_ctrl.sym",
    title="Control alone: modes and switch matrix, logic outputs, static currents, enable delays, enable rule.",
    notes=["DUT x1 = s16_ctrl. Each switch net is held by an ideal source a few 10 mV apart around its working voltage; per mode "
           "the conductances of the switches the mode table closes are solved from the source currents (black box, so the "
           "same check runs on an extracted netlist), and the unexplained current shows any switch closed by mistake.",
           "Cases: 9 modes (op, nets near their working voltage), leak (disabled, >= 1 V across every switch), v3off / v5off (enable rule), delay (tran).",
           "No stand-in (ideal sources)."],
    sup={"vdd3": "vdd3", "vdd5": "vdd5", "vss": "GND"}, supsrc=SUP35,
    left={"enable": ("V", "Venable", "dc {en} pwl(0 {en0} {te1} {en0} {te2} {en} {te3} {en} {te4} {en0})"), **{f"d{i}": ("V", f"Vd{i}", f"dc {{b{i}}}") for i in range(7)}},
    right={**{n: ("lab", None, n) for n in CTRL_LOGIC}, **{n: ("VA", f"V{n}", f"dc {{v_{n}}}") for n in SW_NETS}},
    standin="", standins=["none (ideal sources; the switch nets are held by sources at two voltage patterns)"],
    params=dict(P35, en="{v3}", en0="{en}", te1=1, te2=2, te3=3, te4=4, **{f"b{i}": 0 for i in range(7)}, **{f"v_{n}": PAT["A"][j] for j, n in enumerate(SW_NETS)}),
    supplies=SUPS35,
    cases=[_mode_case(m, "A") for m in MODES] + [
        dict(_mode_case("disabled", "L"), name="leak"),
        dict(name="v3off", analysis="op", params=dict(v3=0, en=0), let=dict(e="v(en_3v3)", eb="v(en_3v3_b)")),
        dict(name="v5off", analysis="op", params=dict(vdd=0), let=dict(e="v(en_3v3)", eb="v(en_3v3_b)")),
        dict(name="delay", analysis="tran 0.2n 3u 0 1n",
             params=dict(en0=0, te1="0.5u", te2="0.501u", te3="2u", te4="2.001u"),
             wrdata={"dl.txt": "v(enable) v(en_3v3)"})],
    checks=[
        dict(id="CT-S1", kind="S", what="per mode, net current not explained by the switches the mode table closes "
             "(an unexpectedly closed switch leaves microamps)", unit="nA", scale=1e9, limit=(None, 100),
             fn=lambda R, c: [switch_g(R, c, m)[1] for m in MODES], src="mode table (s16_ctrl.spice header; slot_modes.py modes)"),
        dict(id="CT-P1", kind="P", what="on-resistance of the closed switches (near 1.1 / 1.15 / 0.6 V)", unit="kOhm", scale=1e-3,
             limit=(None, 10), fn=lambda R, c: [1 / gk for m in MODES for gk in switch_g(R, c, m)[0]],
             src="proposed; 10 kOhm accepted by the coordinator (loads are gates and the 50 kOhm bus resistors); was 5 kOhm"),
        dict(id="CT-P2", kind="P", what="all switches open (disabled), >= 1 V across each: largest net current", unit="nA",
             scale=1e9, limit=(None, 1), fn=lambda R, c: max(abs(g(R, c, "leak", f"i_{n}")) for n in SW_NETS), src="proposed"),
        dict(id="CT-S2", kind="S", what="logic outputs (en_3v3 .. bs5_b) vs expected rail, every mode", unit="V", limit=(None, 0.1),
             fn=lambda R, c: [ctrl_logic_err(R, c, m) for m in MODES], src="deck en_ctrl (Verr <= 0.1 V)"),
        dict(id="CT-S3", kind="S", what="static I(vdd3), every mode", unit="nA", scale=1e9, limit=(None, 240),
             fn=lambda R, c: [g(R, c, f"{m}_A", "i3") for m in MODES], src="deck en_ctrl (I_vdd3 <= 240 nA)"),
        dict(id="CT-S4", kind="S", what="static I(vdd5), every mode", unit="nA", scale=1e9, limit=(None, 364),
             fn=lambda R, c: [g(R, c, f"{m}_A", "i5") for m in MODES], src="deck en_ctrl (I_vdd5 <= 364 nA)"),
        dict(id="CT-S5", kind="S", what="enable -> en_3v3 rising delay", unit="ns", scale=1e9, limit=(None, 40),
             fn=lambda R, c: ctrl_delay(R, c, True), src="deck en_ctrl (td_on <= 40 ns)"),
        dict(id="CT-S6", kind="S", what="enable -> en_3v3 falling delay", unit="ns", scale=1e9, limit=(None, 410),
             fn=lambda R, c: ctrl_delay(R, c, False), src="deck en_ctrl (disable <= 410 ns)"),
        dict(id="CT-S7", kind="S", what="enable rule: en_3v3 with vdd3 off or vdd5 off", unit="V", limit=(None, 0.1),
             fn=lambda R, c: [g(R, c, "v3off", "e"), g(R, c, "v5off", "e")], src="INTERFACE.md section 2 (enable rule)"),
    ])
