"""slot_16 with behavioural pads: every mode and power state (task acceptance 3). Typical corner unless given.
Writes one line per case: control states, pad currents, vcm / vref, the round trip, supply currents."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck
TMAX = "0.2u"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
AS = "/foss/pdks/gf180mcuD/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice"
def _inline_linear_caps(path, cpa=2.0e-15, pat="cap_nmos_06v0_b"):
    """The slot-level decks only: cap_nmos_06v0_b instances become linear capacitors of 2.0 fF/um2 x W x L (the model's
    value between 0.5 and 1.5 V); the nonlinear model stops the transient at enable edges (timestep too small)."""
    out = []
    for l in open(path):
        m = re.match(rf"^(X\w+) (\S+) (\S+) {pat} c_width=([0-9.]+)u c_length=([0-9.]+)u", l)
        out.append(f"C{m.group(1)[1:]} {m.group(2)} {m.group(3)} {cpa*float(m.group(4))*float(m.group(5))}\n" if m else l)
    return "".join(out)

INC = (f".include {AS}\n.include {ROOT}/macros/slot_16/netlist/standins/glue_cells.spice\n"
       f".include {ROOT}/macros/slot_16/netlist/standins/pads_behavioural.spice\n"
       + "".join(f".include {ROOT}/macros/{m}/netlist/source/{m}.spice\n" for m in
                 ["oa_core_pd", "bg_core_pd", "bias_dist_pd", "s16_ctrl", "bypass_cap", "slot_16"])
       # slot_16's s2d_slot and the input pad part's units (input pad split, 2026-12-03)
       # s2d_slot's load caps (cap_nmos_06v0): linear 2.1 fF/um2, the stand-in of tb_sheets.py (the moscap model stops
       # the transient)
       + "".join(f".include {ROOT}/macros/gf180mcu_IOPadSingle2Diff/netlist/source/{f}.spice\n" for f in
                 ["s2d_units", "s2d_pd"])
       + _inline_linear_caps(f"{ROOT}/macros/gf180mcu_IOPadSingle2Diff/netlist/source/s2d_slot.spice", 2.1e-15,
                             "cap_nmos_06v0")
       + _inline_linear_caps(f"{ROOT}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice")
       # output pad split (option (c), 2026-12-03): slot_16's d2s_slot and the REAL pad part (gf180mcu_IOPadDiff2Single,
       # with the gutted pad cell gf180_cm_io__asig_out as devices); its Miller caps cap_nmos_06v0_b as linear 2.0 fF/um2
       # like the slot's own; std_inv_2 (XI1 / XI2) comes from glue_cells.spice
       + "".join(f".include {ROOT}/macros/gf180mcu_IOPadDiff2Single/netlist/source/{f}.spice\n" for f in
                 ["units", "bias_tree_pd", "d2s_slot"])
       + _inline_linear_caps(f"{ROOT}/macros/gf180mcu_IOPadDiff2Single/netlist/source/gf180mcu_IOPadDiff2Single.spice")
       + f".include {ROOT}/macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice\n")

# name: (enable, {dig_in bits}, v3 on, v5 on, ext drive on bus2/3)
CASES = {
    "default":        (1, {}, 1, 1, 0),
    "key_only":       (1, {3: 1}, 1, 1, 0),
    "bad_key":        (1, {0: 1, 3: 1, 4: 1}, 1, 1, 0),
    "swap":           (1, {3: 1, 0: 1}, 1, 1, 0),
    "mon":            (1, {3: 1, 1: 1}, 1, 1, 0),
    "feed":           (1, {3: 1, 2: 1, 0: 1, 1: 1}, 1, 1, 0),
    "ext":            (1, {3: 1, 5: 1}, 1, 1, 1),
    "bg_select":      (1, {3: 1, 6: 1}, 1, 1, 0),
    "disabled":       (0, {}, 1, 1, 0),
    "v3_off_en1":     (1, {}, 0, 1, 0),
    "v5_off_en1":     (1, {}, 1, 0, 0),
    "both_off":       (0, {}, 0, 0, 0),
    # vdd_3v3 removed at 60 us while the slot runs (v3 = "drop"): a latching shifter keeps its last state
    "v3_drop_def":    (1, {}, "drop", 1, 0),
    "v3_drop_mon":    (1, {3: 1, 1: 1}, "drop", 1, 0),
}

def _inc():
    """G2_CTRL=<file>: an alternative s16_ctrl netlist (e.g. the B-source version) with the harness switch stand-ins."""
    alt = os.environ.get("G2_CTRL")
    if not alt:
        return INC
    return (INC.replace(f"{ROOT}/macros/s16_ctrl/netlist/source/s16_ctrl.spice", alt)
               .replace(f"{ROOT}/macros/slot_16/netlist/standins/glue_cells.spice",
                        f"{ROOT}/macros/slot_16/netlist/standins/analog_switch_small.spice\n.include {ROOT}/macros/glue/hv_inv_1/netlist/schematic/hv_inv_1_magic.spice"))

def deck(case, ring=3.3, corner="typical", temp=27, tstop=120e-6):
    en, bits, v3, v5, ext = CASES[case]
    d = [bits.get(k, 0) for k in range(7)]
    # no KLU (2026-12-03): with the real output pad part (d2s_slot + pad part) KLU crawls after the output stage's
    # enable delay (about 30 us: 37 us not done in 250 s); the default sparse solver runs it in 4 s with the same values
    # (as in tb_sheets' power-up deck). crit3 / ramp_glitch / devv build their decks here too.
    L = [header(corner, temp=temp).replace(".option savecurrents=0 klu", ".option savecurrents=0"), _inc()]
    L.append(f"Vring ring 0 {ring}\nVddd vddd 0 3.3\n")
    v3pwl = "PWL(0 0 5u 3.3 60u 3.3 62u 0)" if v3 == "drop" else f"PWL(0 0 5u {3.3*v3})"
    L.append(f"V3 v3 0 {v3pwl}\nV5 v5 0 PWL(0 0 5u {ring*v5})\n")
    L.append(f"Ven enable 0 PWL(0 0 5u 0 10u {3.3*en})\n" + "".join(f"Vd{k} d{k} 0 {3.3*d[k]}\n" for k in range(7)))
    # input pad signal: pad = vref + 0.1 V (follows the slot's vref; ideal source in the testbench)
    L.append("Bpad padin 0 V = { v(vref_s) + 0.1 }\n")
    # buses: monitor loads 1 MOhm; feed sources on bus0/1 = vcm +- 0.2 V through 1 kOhm only in feed
    feed = case == "feed"
    L.append("Rb0 bus0 0 100Meg\nRb1 bus1 0 100Meg\n")  # a meter on the bus pins (>= 10 MOhm needed with the 50 kOhm bus resistors)
    if feed:
        L.append("Bf0 f0 0 V = { v(vcm_s) + 0.2 }\nBf1 f1 0 V = { v(vcm_s) - 0.2 }\nRf0 f0 bus0 1k\nRf1 f1 bus1 1k\n")
    if ext:
        L.append("Ve2 e2 0 PWL(0 0 20u 0 25u 1.25)\nVe3 e3 0 PWL(0 0 20u 0 25u 0.55)\nRe2 e2 vcm_n 10k\nRe3 e3 vref_n 10k\n")
    L.append("XS v3 0 v5 0 enable d0 d1 d2 d3 d4 d5 d6 bus0 bus1 vcm_n vref_n "
             "outp outn vcm_s vref_s vbp0 x0 y0 en_hvd1 vfb1 vabp1 a1 vcn21 b1 vabn1 "
             + " ".join(f"do{k}" for k in range(12)) + " slot_16\n")
    # vcm_s / vref1 / vref_s: the pads' vcm and vref nets; vcm_n / vref_n: the analog_bus2 / 3 pins (50 kOhm in the slot)
    # input pad split (2026-12-03): iref / en_3v3 / en_3v3_b of the S2D pad are slot-internal (s2d_slot); the pad part
    # (s2d_beh) joins the slot through outn outp vref vbp vcm x y. en3 / en3b are read inside the slot (xs.en_3v3),
    # iref0 is not reachable without a probe in slot_16 and is no longer reported.

    L.append("XP0 ring 0 vddd 0 padin outn outp vref_s vbp0 vcm_s x0 y0 s2d_beh\n")
    # output pad split (2026-12-03): the real pad part; vinp / vinn / vref / iref / en_3v3 of the D2S are slot-internal
    # (xs.d2s_vinp / xs.d2s_vinn / vcm / xs.d2s_iref / xs.en_3v3)
    L.append("XP1 ring 0 vddd 0 padout en_hvd1 vfb1 vabp1 a1 vcn21 b1 vabn1 gf180mcu_IOPadDiff2Single\nRload padout 0 1k\n")
    meas = [("en3", "v(xs.en_3v3)"), ("en3b", "v(xs.en_3v3_b)"), ("vcm", "v(vcm_s)"),
            ("vref", "v(vref_s)"), ("outp", "v(outp)"), ("outn", "v(outn)"), ("vinp", "v(xs.d2s_vinp)"), ("vinn", "v(xs.d2s_vinn)"),
            ("padout", "v(padout)"), ("bus0", "v(bus0)"), ("bus1", "v(bus1)"), ("i5", "i(v5)"), ("i3", "i(v3)")]
    L.append(".option rshunt=1e12\n" + f".control\ntran 0.5u {tstop} 0 {TMAX}\n" + "".join(
        f"meas tran {n} avg {e} from={tstop*0.8} to={tstop}\necho MEAS {n} $&{n}\n" for n, e in meas) + ".endc\n.end\n")
    return "".join(L)

if __name__ == "__main__":
    ring = float(sys.argv[1]) if len(sys.argv) > 1 else 3.3
    corner = sys.argv[2] if len(sys.argv) > 2 else "typical"
    rows = []
    only = [c for c in os.environ.get("G2_CASES", "").split(",") if c]
    cases = [c for c in CASES if not only or c in only]
    from concurrent.futures import ThreadPoolExecutor   # G2_JOBS: decks in parallel (default 1)
    with ThreadPoolExecutor(int(os.environ.get("G2_JOBS", "1"))) as ex:
        results = list(ex.map(lambda c: run_deck(deck(c, ring, corner)), cases))
    for case, (vals, out) in zip(cases, results):
        if "en3" not in vals:
            print(case, "FAILED", out[-1500:]); continue
        r = dict(case=case, ring=ring, corner=corner, **vals)
        rows.append(r)
        rt = r["padout"] - r["vcm"]
        print(f"{case:12s} en3={r['en3']:.2f} en3b={r['en3b']:.2f} "
              f"vcm={r['vcm']:.3f} vref={r['vref']:.3f} outp-outn={r['outp']-r['outn']:+.3f} vinp-vinn={r['vinp']-r['vinn']:+.3f} "
              f"pad_out-vcm={rt:+.3f} bus0={r['bus0']:.3f} bus1={r['bus1']:.3f} I5={-r['i5']*1e6:7.2f}uA I3={-r['i3']*1e6:7.2f}uA", flush=True)
    if len(sys.argv) > 3:
        json.dump(rows, open(sys.argv[3], "w"), indent=1)
