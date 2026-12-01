# Output pad: what must stay in the pad, what could move to the slot (decision basis, g2-output-pad)

Status 2026-12-01, sizes of `docs/migration/g2-output-pad/DEVICES.md` (commit 75c3dfb and later, branch
`claude/g2-output-pad`). Areas: **measured** = layout of an l1 session on `migration` (pmos_unit_array4 at tail L 6,
deg_r4, nsink_d2s_pad, ncasc_d2s_pad); **estimate** = finger footprint x 2 (DEVICES.md, section "Area"). Effects
marked **[S]** are simulated, **[I]** inferred (not simulated). Nothing here is applied: the owner decides; the design
continues on the present split (everything in the pad).

## 1. Blocks, their area and whether they can leave the pad

| block | area (um2) | must stay? | why |
|---|---:|---|---|
| class-AB control ABP / ABN / FPL / FNL, cascodes NCA / NCL, RP2 / RN2 | ~310 (est.) | **stay** | drives the high-impedance gates `a` / `b` of the output block; RP2 / RN2 close the translinear loop with the replica legs RP1 / RN1 in the pad |
| disable switches SA, SB, SABP, SABN | ~40 (est.) | **stay** | pull the output gates to the rails (the output fingers are the pad's ESD clamps when off) |
| Miller capacitors CMA / CMB + the two 2 kOhm stages | ~1300 (est.) | **stay** (see 2.3) | between pad and `a` / `b`; part of the output loop |
| cascoded PMOS mirror PL / PR / PCL / PCR | ~1140 (est.) | could move with the front end | its output PCR drives `a` |
| fold sinks SX / SY | 1379 (meas.) | could move with the front end | |
| fold cascodes CX / CY | 656 (meas.) | could move with the front end | CY drives `b` |
| 4 units: pairs + tails | ~4400 (meas. 5105 at L 6, L 4 inferred) | could move with the front end | |
| 4 units: resistors | 1417 (meas.) | could move with the front end | |
| bias tree (incl. vcn2 stack) | ~1860 (est.) | could move | |
| enable (complement inverter, pull-down) | ~370 (est.) | could move with the tree | |
| **total** | **~12900** | | free zone about 7960 um2 (ROOM_AND_LAYERS.md) |

## 2. Options

### 2.1 Bias tree to the slot side (next to the pad)

- In the pad: ~11000 um2 (still 1.4 x the zone). Saved ~1860 (tree) + ~370 (enable) = **~2200 um2**.
- Nets across the pad's core edge: `iref` is replaced by **vbp, vbn, vbpc, vbnc, vabp, vabn, vcn2** (+6 core-side
  pins); with the enable cells outside also `en_hv`, `en_b` instead of `en_3v3`, `en_3v3_b` (+0).
- Effects [I]: bias lines are gate-only (no DC current), so long routes cost no accuracy; vbp / vbpc / vabp are
  referred to DVDD: an IR drop between the tree's and the pad's DVDD shifts the tail and mirror currents (2 dV / Vov: about 7 %
  per 10 mV at Vov 0.3 V; tolerable only if both tap the same ring within millivolts). First criteria
  unchanged (the tree sees only the ring). Stability unchanged. Disabled state: unchanged if `en_b` keeps reaching
  the pad's NMOS switches.

### 2.2 Front end and tree to the slot side (pad keeps only the output-stage control)

- In the pad: class-AB control + switches + Miller caps + enable ≈ **2000 um2**: fits, with room left.
- Saved ~10900 um2. Nets across the core edge: **a, b, vfb (= ana), vabp, vabn, vcn2, en_hv, en_b** instead of
  vinp, vinn, vref, iref, en_3v3, en_3v3_b (8 instead of 6). `a` and `b` are the two high-impedance signal nodes of
  the amplifier (the dominant-pole node, compensated by the Miller capacitors).
- Effects [I]: route capacitance on `a` / `b` (0.1 to 0.2 fF/um, a few hundred um: tens of fF) is small against the
  Miller capacitors (0.8 pF) and the output gates; coupling into `a` / `b` from neighbouring digital routes is the
  risk (shield the two lines, or run them on Metal2 between DVDD / DVSS lines). `vfb` leaves the pad as a protected
  sense line (behind the 100 Ohm + diodes), no DC current. First criteria: the slot side then sees `ana`, clamped by
  the pad's diodes to the rails +- a diode drop when the pad is driven outside the rails [I]. Not simulated with route
  parasitics.

### 2.3 Miller capacitors to the slot (not recommended)

- Saved ~1300 um2; nets `pa`, `pb` (or `a`, `b`) cross the edge (+2..4 pins). The 2 kOhm stages would then carry
  the pad's ESD-protected node into the slot, and the compensation loop would run through two long routes. Prefer
  shrinking them: 20 x 20 -> 17 x 17 um saves ~360 um2 [S: f_c 1.45 -> 1.8 MHz, PM at 100 pF 77 -> 72 deg, at
  1 nF 38 -> 32 deg, tt 3.3 V, earlier sizing].

## 3. Area after the layout options already in motion

| | in the pad (um2) |
|---|---:|
| present split, tails L 4, measured arrays | ~12900 |
| free zone now (D0..D3) | ~7960 |
| free if the resistor-and-diode block moves and frees about 70 x 95 um (g1-pad-devices) | ~6650 contiguous; total free then about 7960 + ~1600 (the block's present footprint with its 2 um margin) ≈ 9600 [I] |
| shortfall, present split, block moved | ~3300 |
| shortfall with 2.1 (tree out) | ~1100 |
| shortfall with 2.1 and Miller caps 17 x 17 | ~750 |
| 2.2 (front end out) | fits (~2000 of ~9600) |

The units alone (~5800 um2 measured) take about 60 % of the zone even after the block moves. Unless the units shrink
further (shorter resistor segments are not possible at 150 kOhm and 1 um width; narrower tails cost headroom at 3.0
V), the pad can hold this driver only with part of it outside: 2.1 plus smaller Miller caps comes closest to the
present split; 2.2 is the clean cut.
