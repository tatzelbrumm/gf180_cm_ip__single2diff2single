"""Power-up glitch with the slot's vdd_3v3 off: harness enable high, vdd_5v0 ramped 0 -> V in t_ramp (1 us, 100 us);
peak voltage on every bus and pad net and peak vdd_5v0 current during and after the ramp (slot_16, gate-level control,
behavioural pads on an always-up ring). Coordinator's request (ls_up_fs power-up glitch, 2026-12-02)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import slot_modes
from simlib import run_deck
# en0 / en0b: the S2D enables, slot-internal since the input pad split (2026-12-03): read as xs.en_3v3 / xs.en_3v3_b
NETS = ["bus0", "bus1", "vcm_n", "vref_n", "vcm_s", "vref_s", "en0", "en0b", "outp", "outn", "vinp", "vinn"]
NODE = {"en0": "xs.en_3v3", "en0b": "xs.en_3v3_b", "vinp": "xs.d2s_vinp", "vinn": "xs.d2s_vinn"}   # vinp / vinn: slot-internal since the output pad split

def deck(v, tramp, corner, temp=27):
    d = slot_modes.deck("v3_off_en1", v, corner, temp, tstop=tramp + 40e-6)
    d = d.replace(f"V5 v5 0 PWL(0 0 5u {v})", f"V5 v5 0 PWL(0 0 {tramp} {v})")
    d = d.replace("Ven enable 0 PWL(0 0 5u 0 10u 3.3)", "Ven enable 0 3.3")
    meas = "".join(f"meas tran pk_{n} max v({NODE.get(n, n)})\necho MEAS pk_{n} $&pk_{n}\n" for n in NETS)
    meas += "meas tran pk_i5 min i(v5)\necho MEAS pk_i5 $&pk_i5\n"
    return d.replace(".control\n", ".control\n", 1).replace("meas tran en3 avg", meas + "meas tran en3 avg", 1)

if __name__ == "__main__":
    rows = []
    import os, itertools
    from concurrent.futures import ThreadPoolExecutor   # G2_JOBS: decks in parallel (default 1)
    combos = list(itertools.product(("typical", "fs", "sf", "ff", "ss"), (3.3, 5.5), (1e-6, 100e-6)))
    with ThreadPoolExecutor(int(os.environ.get("G2_JOBS", "1"))) as ex:
        results = list(ex.map(lambda c: run_deck(deck(c[1], c[2], c[0])), combos))
    for (corner, v, tr), (vals, _) in zip(combos, results):
                pk = {n: vals.get(f"pk_{n}", float("nan")) for n in NETS}
                worst = max(pk, key=lambda n: pk[n])
                # end state (average over the last 20 % of the run): what the shifters settled to
                end = {k: vals.get(k, float("nan")) for k in ("vcm", "bus0", "bus1", "outp", "vinp", "i5")}
                r = dict(corner=corner, vdd5=v, tramp=tr, worst_net=worst, worst_v=pk[worst], i5_peak=-vals.get("pk_i5", float("nan")),
                         **pk, **{f"end_{k}": x for k, x in end.items()})
                rows.append(r)
                print(f"{corner:8s} {v} V ramp {tr*1e6:5.0f} us: worst {worst} {pk[worst]:.3f} V; en_3v3 {pk['en0']:.3f} V; "
                      f"bus0 {pk['bus0']:.3f} vcm {pk['vcm_s']:.3f} V; peak I5 {r['i5_peak']*1e6:.2f} uA; "
                      f"end: vcm {end['vcm']:.3f} bus0 {end['bus0']:.4f} outp {end['outp']:.3f} I5 {-end['i5']*1e9:.1f} nA", flush=True)
    if len(sys.argv) > 1:
        json.dump(rows, open(sys.argv[1], "w"), indent=1)
