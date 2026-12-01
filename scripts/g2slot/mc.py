"""Mismatch Monte Carlo (sw_stat_mismatch = 1, one seed per run), typical corner, 27 C, given ring voltage.
target 'oa' / 'bg': the three distribution outputs (absolute spread and leg-to-leg spread);
target 'rb': vcm, vref of pad_ref_rb fed by the OA chain."""
import sys, os, json, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from simlib import run_deck
import dist_sweep, rb_sweep

def mc_deck(d, seed):
    return d.replace("design.ngspice\n", f"design.ngspice\n.param sw_stat_mismatch=1\n.option seed={seed}\n", 1)

if __name__ == "__main__":
    target, n, vdd = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rows = []
    for seed in range(1, n + 1):
        if target in ("oa", "bg"):
            vals, _ = run_deck(mc_deck(dist_sweep.deck("typical", 27, vdd, ref=target), seed))
            r = {k: vals.get(k) for k in ("i0", "i1", "i2")}
        else:
            vals, _ = run_deck(mc_deck(rb_sweep.deck("typical", 27, vdd, "oa"), seed))
            r = {k: vals.get(k) for k in ("vcm", "vref", "iref")}
        r["seed"] = seed
        rows.append(r)
    def stats(x):
        return st.mean(x), st.pstdev(x), min(x), max(x)
    if target in ("oa", "bg"):
        i1 = [r["i1"] for r in rows]
        m, s, lo, hi = stats(i1)
        print(f"{target} I(S2D leg) mean {m*1e6:.3f} uA sigma {s/m*100:.2f} % min {lo*1e6:.3f} max {hi*1e6:.3f} (n={n})")
        for a, b in (("i1", "i2"), ("i0", "i1")):
            d = [(r[a] - r[b]) / r[b] for r in rows]
            print(f"  leg {a} vs {b}: mean {st.mean(d)*100:+.3f} % sigma {st.pstdev(d)*100:.3f} % extremes {min(d)*100:+.2f} / {max(d)*100:+.2f} %")
    else:
        for k in ("vcm", "vref"):
            m, s, lo, hi = stats([r[k] for r in rows])
            print(f"rb {k}: mean {m:.4f} V sigma {s*1e3:.2f} mV min {lo:.4f} max {hi:.4f} (n={n})")
    if len(sys.argv) > 4:
        json.dump(rows, open(sys.argv[4], "w"), indent=1)
