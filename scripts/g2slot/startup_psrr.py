"""Start-up and supply rejection of the two references with the distribution (iout = S2D leg into an NMOS diode).
Start-up: vdd and enable ramp 0 -> V in 1 us; t90 = time after the ramp end at which iout first reaches 90 % of its
settled value. Supply rejection: vdd = V + 0.1 V sin(2 pi f t); peak-to-peak of iout over the last 4 periods,
reported as (delta I / I) / delta V in %/V at 1 kHz, 100 kHz, 1 MHz. Typical unless stated."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from simlib import header, run_deck, MOS_CORNERS, TEMPS
import dist_sweep

def startup(ref, c, t, v):
    d = dist_sweep.deck(c, t, v, ref=ref, tstop=60e-6)
    d = d.replace(f"PWL(0 0 5u {v})", f"PWL(0 0 1u {v})")
    d = d.replace("echo MEAS idd $&idd", "echo MEAS idd $&idd\nlet i90 = 0.9*i1\nmeas tran t90 when i(vam1)=$&i90 cross=1\necho MEAS t90 $&t90")
    vals, _ = run_deck(d)
    return vals.get("i1"), vals.get("t90", float("nan")) - 1e-6

def psrr(ref, v, f):
    per = 1.0 / f
    tstop = 60e-6 + 6 * per
    d = dist_sweep.deck("typical", 27, v, ref=ref, tstop=tstop)
    d = d.replace(f"Vdd vdd 0 PWL(0 0 5u {v})", f"Vdd vdd 0 SIN({v} 0.1 {f} 60u)")
    d = d.replace("tran 0.2u", f"tran {min(per/50, 0.2e-6):.3g}")
    d = d.replace("echo MEAS idd $&idd", f"meas tran imax max i(vam1) from={tstop-4*per} to={tstop}\nmeas tran imin min i(vam1) from={tstop-4*per} to={tstop}\necho MEAS imax $&imax\necho MEAS imin $&imin")
    vals, _ = run_deck(d)
    i0 = (vals["imax"] + vals["imin"]) / 2
    return (vals["imax"] - vals["imin"]) / i0 / 0.2 * 100

if __name__ == "__main__":
    lines = []
    for ref in ("oa", "bg"):
        ts = []
        for c in MOS_CORNERS:
            for t in TEMPS:
                for v in (3.0, 5.5):
                    i, t90 = startup(ref, c, t, v)
                    ts.append(t90)
                    lines.append(f"{ref} startup {c:8s} {t:4d} C {v} V: iout {i*1e6:.3f} uA, t90 after ramp {t90*1e6:.2f} us")
        lines.append(f"{ref} START-UP t90 after a 1 us ramp: {min(ts)*1e6:.2f} .. {max(ts)*1e6:.2f} us over 5 MOS corners x 3 T x 3.0 / 5.5 V")
        for v in (3.3, 5.0):
            r = [psrr(ref, v, f) for f in (1e3, 1e5, 1e6)]
            lines.append(f"{ref} SUPPLY at {v} V (typical, 27 C): {r[0]:.3f} / {r[1]:.3f} / {r[2]:.3f} %/V at 1 kHz / 100 kHz / 1 MHz")
        print("\n".join(lines[-3:]), flush=True)
    open(sys.argv[1], "w").write("\n".join(lines) + "\n")
