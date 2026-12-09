"""Criterion 3 of the common rules, slot side: what a pad net does to the slot when it is driven outside the rails
or when the slot is unpowered with the ring up. Each of the pad nets and the four analog_bus pins (bus0, bus1, vcm_n = analog_bus2, vref_n = analog_bus3) in turn is forced through 1 kOhm to -0.5 V,
0 V or 5.5 V (the behavioural pads are removed); slot powered (ring 5.0 V, enable 1) or unpowered (slot 0 V).
Reported: current into the slot pin, and the slot's supply currents."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import slot_modes
from simlib import header, run_deck

# output pad split (2026-12-03, option (c)): vinp / vinn / ir1 / en1 / en1b are slot-internal; the output pad's core-edge
# nets en_hvd1 vfb1 vabp1 a1 vcn21 b1 vabn1 take their rows
NETS = ["outp", "outn", "vcm_s", "vref_s", "vbp0", "x0", "y0", "en_hvd1", "vfb1", "vabp1", "a1", "vcn21", "b1", "vabn1",
        "bus0", "bus1", "vcm_n", "vref_n"]

def deck(net, vforce, powered, tstop=60e-6):
    d = slot_modes.deck("default" if powered else "both_off", 5.0, "typical", 27, tstop)
    # remove the behavioural pads and the pad-side signal source
    d = "\n".join(l for l in d.split("\n") if not l.startswith(("XP0 ", "XP1 ", "Bpad ", "Rload ")))
    d = d.replace(".option rshunt", f"Vfrc frc 0 {vforce}\nRfrc frc {net} 1k\n.option rshunt", 1)
    d = d.replace("meas tran en3 avg", "meas tran ifrc avg i(vfrc) from={0} to={1}\necho MEAS ifrc $&ifrc\nmeas tran en3 avg".format(tstop*0.8, tstop), 1)
    return d

if __name__ == "__main__":
    rows = []
    for powered in (1, 0):
        for net in NETS:
            for vf in ((-0.5, 3.3, 5.5) if net.startswith(('bus', 'vcm_n', 'vref_n')) else (-0.5, 5.5)):
                vals, out = run_deck(deck(net, vf, powered))
                i = -vals.get("ifrc", float("nan"))
                r = dict(net=net, vforce=vf, powered=powered, i_into_slot=i, i5=-vals.get("i5", float("nan")), i3=-vals.get("i3", float("nan")))
                rows.append(r)
                print(f"{'on ' if powered else 'off'} {net:7s} {vf:+.1f} V: into slot {i*1e3:+8.4f} mA  I5 {r['i5']*1e6:+9.2f} uA  I3 {r['i3']*1e6:+8.2f} uA", flush=True)
    if len(sys.argv) > 1:
        json.dump(rows, open(sys.argv[1], "w"), indent=1)
