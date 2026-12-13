# slot_16 power-down cases (schematic view)

Owner's question, relayed by the coordinator: can slot 16 be powered down although it connects to the pads? The harness
switches the slot's `vdd_5v0` and `vdd_3v3` (power_stage / power_stage3v3, register 0x51 bits 1 and 2), and the pad ring `DVDD` and
the pads' `VDD` stay on. One deck, no design change.

- Deck: `scripts/g2slot/pd_cases.py` (one template, 112 transients, 4.5 min on 4 cores). Results: `cases.csv`, one row per point. The decks
  and logs are written to `runs/`; they are not committed and can be regenerated.
- DUT: `macros/slot_16/verification/cace/netlist/schematic/slot_16.spice` (md5 `c1672091`, netlisted at `03497088`), which includes the decoder
  with `en_bg = valid` (`5957df7b`). The pads, the std cells and the linear MOS caps are included as in the slot_16 CACE deck
  (`templates/pad_parts.spice`, `templates/caps_lin.spice`).
- **Supply-off model.** Each slot rail is fed through a switch (`harness_sw`, on-resistance 1 Ohm) from its own source.
  - "0V": the switch is closed and the source is at 0 V. This gives the current into the dead rail.
  - "float": the switch is open, modelled as 100 MOhm to ground. The rail voltage then shows any back-powering.
  - The off-leakage of the real harness switch is not modelled; 100 MOhm stands in for it.
- **Fixed conditions.**
  - `Vddd` (the pads' `VDD`) is 3.3 V.
  - The harness stays powered, so `enable` and `dig_in` are driven from 3.3 V. The code word is OA: only d20 (the key) is set.
  - `analog_bus0..3` each have 100 MOhm to ground as an observer.
  - `ibias0/1` are 0 A.
  - `vbias` is 1.0 V through 1 Ohm, as in the slot_16 CACE deck. Case 1 also runs with `vbias` open.
- **Pads.** The input pad (`s16_an[0]`) and the output pad (`s16_an[1]`) are each driven through 1 kOhm.
- **Pad enables.**
  - The output pad's enable is `en_hvd`: high means on.
  - The input pad's enable is its tail gate `vbp`. The pad is off when `vbp` is at DVDD, so the table gives `DVDD - vbp` (0 means off).
  - The slot-internal `en_s2d` / `en_d2s` are in the 3.3 V domain.
- **Signs.** A current is positive when it flows into the slot or into the pad.
- **Limits.**
  - `docs/SPEC.md`: pad leakage, off, ±100 nA. Static current: `vdd_3v3` 240 nA; `vdd_5v0` 364 nA (PROPOSED). Both static-current limits are defined with both rails on.
  - `docs/OPERATING_LIMITS.md` section 3: slot unpowered, ring up, output pad driven through 1 kOhm, gives "pad current 0.00 uA, no back-powering of the slot".
  - For back-powering I use 0.1 V on a floating rail as the pass mark. That number is mine; the documents do not give one.

## Case 1: both slot rails off

Conditions:
- Ring 3.0, 5.0 and 5.5 V.
- Both pads driven through 1 kOhm at 0 V, 1 V or the ring voltage.
- Supply models "0V" and "float"; `vbias` 1 V or open.
- Corners tt 27 C and ff 125 C.
- 72 points in all.

| Quantity | Worst value | Point (model, ring, drive, vbias, corner) | Limit | Result |
| --- | --- | --- | --- | --- |
| Input-pad current | 10.2 nA | any model, 5.5 V, ring, any, ff 125 C | ±100 nA (SPEC) | pass |
| Output-pad current | 19.5 nA | float, 5.5 V, ring, 1 V, ff 125 C | ±100 nA (SPEC); 0.00 uA [R] at tt 27 C | pass |
| Ring current `DVDD` | 6.8 nA | 5.5 V, 0 V, ff 125 C | none | reported |
| Pads' `VDD` (3.3 V) current | 3.3 pA | any | none | reported |
| **Current into dead `vdd_5v0`, vbias 1 V ("0V")** | **48.6 mA from `vbias`** (17.2 mA at tt 27 C), independent of ring and drive | 0V, any, any, 1 V, ff 125 C | no back-powering (OPERATING_LIMITS) | **FAIL** |
| Current into dead `vdd_5v0`, vbias open ("0V") | 0.6 nA | 0V, 5.5 V, 0 V, open, ff 125 C | same | pass |
| Current into dead `vdd_3v3` | < 1 fA | any | same | pass |
| **Back-powered `vdd_5v0`, vbias 1 V ("float")** | **0.628 V**; I(vbias) 317 nA | float, 5.5 V, 1 V, 1 V, ff 125 C | ≤ 0.1 V (mine) | **FAIL** |
| Back-powered `vdd_5v0`, vbias open ("float") | 7.5 mV | float, 5.5 V, ring, open, ff 125 C | ≤ 0.1 V (mine) | pass |
| Back-powered `vdd_3v3` ("float") | 0.10 mV | float, 5.5 V, ring, 1 V, ff 125 C | ≤ 0.1 V (mine) | pass |
| `en_hvd` (output pad enable) | 3.75 mV | 0V, 3.0 V, 0 V, 1 V, ff 125 C | stays off | pass |
| Input pad `DVDD - vbp` | 5.5 V: `vbp` sits on the dead rail, so the tail is biased on, but it has no current path (the input-pad current above) | any | stays off | pass on current; see note 2 |
| `en_s2d` / `en_d2s` | < 0.4 mV | any | stays off | pass |
| `analog_bus0..3`, vbias 1 V | 0.91 V (bus 0/1/2), 0.24 V (bus 3) on 100 MOhm, about 9 nA out | float, 5.5 V, 1 V, 1 V, ff 125 C | none | reported (from `vbias`) |
| `analog_bus0..3`, vbias open | ≤ 11 mV | float, 5.5 V, 1 V, open, ff 125 C | none | reported |

Notes:
1. **The pads do not back-power the slot. `vbias` does.**
   - Path: the switch matrix's `XVC2` / `XVR2` are xgates with `vbias` on their input. The p+ source of each PMOS sits in the n-well on `vdd_5v0`.
   - With `vdd_5v0` at 0 V and `vbias` at 1 V, that junction is forward biased.
   - The 48.6 mA comes from an ideal 1 V source with 2 Ohm in the path, so it is an upper bound. The real current depends on how the harness drives `vbias` when slot 16 is off; this deck does not know that.
   - With the rail floating, `vbias` lifts `vdd_5v0` to 0.63 V and drives the buses to 0.9 V.
2. The input pad has no off state of its own while the slot is dead: `vbp` follows the dead rail. No current flows because the tail drains (`x`, `y`) end on the slot's switched-off NMOS. The input-pad current is 10 nA or less and the ring current 6.8 nA or less.

## Case 2: `vdd_3v3` off, `vdd_5v0` on

Conditions:
- `vdd_5v0` 5.5 V (ramped in 5 us) and ring 5.5 V.
- `enable` 0 or 1.
- Input pad at 1 V through 1 kOhm; output pad through 1 kOhm to 0 V.
- Values averaged over 50..60 us.
- Corners tt 27, ff -40, ff 125, ss 125 and sf -40 C; models "0V" and "float"; 20 points.

| Quantity | Worst value | Corner | Limit | Result |
| --- | --- | --- | --- | --- |
| **I(`vdd_5v0`)**, steady state (decoder's level shifters with dead inputs) | **559 nA** (enable 0 and 1 alike, both models). Other corners: tt 27 C 41 nA ("0V") / 104 nA ("float"); ss 125 C 139 / 147 nA; ff -40 C 35 / 195 nA; sf -40 C 17 / 18 nA | ff 125 C | 364 nA PROPOSED, defined for both rails on. For comparison, the disabled slot with both rails on draws 91 nA at ff 125 C, 5.5 V (slot_16 CACE results) | **over the proposed value** (6x the both-on value) |
| `vdd_3v3`, floating | rises to 0.123 V, 1.2 nA through the 100 MOhm | tt 27 C | ≤ 0.1 V (mine) | marginal (slight back-powering from `vdd_5v0`) |
| `enable` 1 vs 0 | no difference: without `vdd_3v3` the slot cannot be enabled | all | - | as intended |
| `en_hvd` | 25 nV | ff 125 C | stays off | pass |
| Input pad `DVDD - vbp` | 0.663 V (`vbp` pulled up to `vdd_5v0`, tail off) | sf -40 C | stays off | pass |
| `en_d2s` (dead 3.3 V domain) | 0.17 V | sf -40 C | stays off | pass |
| `analog_bus0..3` | 15.7 mV on 100 MOhm (157 pA leaking out) | ff 125 C | none | reported |
| Ring current / pad currents | 18.7 nA / in 5.2 nA, out -1.3 nA | ff 125 C | ±100 nA pad (SPEC) | pass |

## Case 3: `vdd_5v0` ramped while `vdd_3v3` is off, then `vdd_3v3` up

Sequence:
- `vdd_5v0` ramps 0 to 5.5 V in 1 us or 100 us, starting at 10 us. `vdd_3v3` stays open ("float").
- 20 us after `vdd_5v0` is up, the `vdd_3v3` switch closes and `vdd_3v3` ramps to 3.3 V in 5 us.
- "End" values are averaged over the last 10 us, 50..60 us after `vdd_3v3` is up.
- Same five corners, enable 0 and 1, 20 points.

| Quantity | Worst value | Corner, ramp | Limit | Result |
| --- | --- | --- | --- | --- |
| Peak I(`vdd_5v0`) while `vdd_3v3` is off | 110 uA (1 us ramp); 2.6 uA (100 us ramp) | ff -40 C, 1 us; sf -40 C, 100 us | none | reported (charging current) |
| I(`vdd_5v0`) 10..20 us after the ramp, `vdd_3v3` still off | 1.07 uA, still settling toward the case 2 values | ff -40 C, 1 us | none | reported |
| Peak `en_hvd` before `vdd_3v3` is up | 44 mV (0.7 uV once `vdd_5v0` has settled) | ss 125 C, 1 us | no glitch | pass |
| Input pad `DVDD - vbp`, from 5 us after `vdd_5v0` is up until `vdd_3v3` is up | 0.784 V (tail off). During the ramp `vbp` follows `vdd_5v0` up from 0 V, which is the case 1 state with no current path | sf -40 C, 100 us | no glitch | pass |
| `en_s2d` / `en_d2s` peak before `vdd_3v3` is up | 0.43 V / 0.19 V | ss 125 C, 1 us | below the logic threshold | pass |
| I(`vdd_3v3`) before its switch closes | 20 pA | ff 125 C | none | reported |
| End, enable 0: I(`vdd_5v0`) | 0.48 uA; 0.37 uA at 400 us and still falling (one long run) | ff 125 C, 1 us | 364 nA PROPOSED | over at 60 us; still settling |
| End, enable 0: I(`vdd_3v3`) | 0.52 uA (3.3 V) | ff 125 C | 240 nA (SPEC) | **FAIL**: this is the open finding 2, the decoder's static current (656 nA at 3.6 V in the slot_16 CACE deck); not caused by the power sequence |
| End, enable 1 | the slot starts normally in OA mode: `en_hvd` 5.47 V; I(`vdd_5v0`) 164..222 uA; I(`vdd_3v3`) 0.7..2.2 uA | all | on-current 146.9..273.4 uA (slot_16 CACE) | pass |

## Answer in short

- **Pads.** Slot 16 can be powered down with the pads connected. Pad leakage stays at or below 20 nA, the pad enables stay off, and the pads do not back-power the slot.
- **`vbias` is the exception.** If the harness keeps `vbias` up while slot 16 is off, it forward-biases the PMOS junctions of the matrix xgates `XVC2` / `XVR2`:
  - with the rail held at 0 V, up to 49 mA flows from an ideal 1 V source;
  - with the rail floating, `vbias` lifts `vdd_5v0` to 0.63 V.
- **`vdd_3v3` off, `vdd_5v0` on.** This state is safe: the slot cannot be enabled and the pad enables stay off. It costs up to 559 nA on `vdd_5v0` at ff 125 C, against 91 nA with both rails on.
- **Power-up order.** 5 V first, then 3.3 V: no enable glitch.

## Owner decisions (13 Dec 2026)

- `vbias`: no design change. Firmware rule: open slot 16's `vbias` switch (harness register 0x52 bit 2) before the slot's
  `vdd_5v0` is switched off. The harness opens it by itself after reset and when another slot is selected.
- 559 nA on `vdd_5v0` with `vdd_3v3` off: accepted. The documented order (3.3 V on first, off last) never holds this state.

## Reproduce

Runs on any Linux machine with these tools; nothing from our cloud setup is needed:

| Tool | Version used here |
| --- | --- |
| Python 3 (standard library only) | 3.12 |
| xschem | 3.4.8RC |
| ngspice | 47 |
| gf180mcuD PDK (open_pdks, installed with ciel), including `libs.ref/gf180mcu_as_sc_mcu7t3v3` | `e7a6777d157a9d94c7ac757457b9e4309e9e9000` |

`PDK_ROOT` must point at the directory that holds `gf180mcuD/` (the IIC-OSIC-TOOLS container sets it to `/foss/pdks`).
All other paths come from the checkout. About 5 minutes on 4 cores. The slot netlist is generated, not committed, so
step 1 makes it.

```bash
git clone https://github.com/tatzelbrumm/gf180_cm_ip__single2diff2single
cd gf180_cm_ip__single2diff2single
git checkout claude/coordinator-powerdown
export PDK_ROOT=/path/to/pdks      # the directory that holds gf180mcuD/
source .designinit
# 1. netlist the slot schematic (the same netlist CACE writes, apart from comment lines)
mkdir -p macros/slot_16/verification/cace/netlist/schematic
(cd macros/slot_16/schematic/xschem && xschem --rcfile xschemrc -n -s -q -x --no_x --tcl 'set top_is_subckt 1' \
   -o ../../verification/cace/netlist/schematic slot_16.sch)
# 2. run the 112 points of cases 1 to 3; writes cases.csv here and decks / logs to runs/
python3 scripts/g2slot/pd_cases.py --jobs 4
git diff --stat macros/slot_16/verification/power_down/cases.csv
```

Step 1: xschem 3.4.8 ends with a non-zero exit code here (10) although the netlist is complete, so do not chain the
steps with `&&` or `set -e`. Check the netlist instead; its lines without the `**` path comments must give
`d985e1104786e47d62273a6dcf17bbfc`:

```bash
grep -v '^\*\*' macros/slot_16/verification/cace/netlist/schematic/slot_16.spice | md5sum
```

One case only: `python3 scripts/g2slot/pd_cases.py --only case1` (or `case2`, `case3`). Each point's ngspice deck is
`macros/slot_16/verification/power_down/runs/<point>.spice`, so a single point can be rerun with `ngspice -b` on it.

**Checked by a clean rerun** (coordinator, 13 Dec 2026, fresh checkout of e52bb2ad): all 112 points reproduce. Largest
differences against the committed `cases.csv`: I(`vdd_5v0`) 0.3 nA, I(`vbias`) 31 nA of 48.6 mA, floating `vdd_5v0`
10 mV, peak I(`vdd_5v0`) 1.6 uA of 110 uA, peak `en_hvd` 1.6 mV of 44 mV (transient time steps). The floating `analog_bus3`
in one case-1 point differs by 0.24 V; that node sits on 100 MOhm only and is not a result.
A second rerun from a fresh GitHub clone, with a clean environment (`env -i`, empty `HOME`, `PDK_ROOT` on another path),
reproduced case 2 (20 points): I(`vdd_5v0`) within 0.3 nA of 559 nA.
