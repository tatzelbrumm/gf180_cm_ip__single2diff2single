<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# LU.7 in the delivered slot_16 (task V row 4)

**Layout:** the delivered `slot_16.gds` (`tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3`, md5 `05e0f3ab…`). Per-well
table: `lu_check_delivered.md` (`scripts/l2_slot/lu_check.py --per-well`).

## The rule

GF180MCU Design Manual, section **14.3.1 Core Latch-up Rules and Guidelines**, under "Common Guidelines", type
**Guideline** (LV and MV columns: "–"):

> **LU.7\*** Maximize the number of contacts in the substrate and well taps.
> Total equivalent contact area to the channel area generating substrate current (Poly2 intersecting COMP) should be
> more than 3%. This is a guideline only.

The asterisk marks the guidelines (LU.7\* to LU.10\*). LU.1 to LU.5 are rules. The KLayout DRC deck of the PDK does not
code LU.7.

## What the 3 % means

LU.7 relates the tap contacts to the gates: the total area of the contacts on tap diffusion (`CONTACT` on the n-well
or substrate tap, 0.22 x 0.22 um each) over the gate area (`Poly2 AND COMP`) of the transistors whose channels inject
substrate or well current. It should be more than 3 %. More contacts mean a lower well / substrate resistance, which
keeps the parasitic bipolars off.

The manual does not say over which region to take the sum. `lu_check.py` takes it per n-well, the strictest reading:
n-tap contacts inside the well over the PMOS gate area in that well. For the substrate it takes p-tap contacts over the
NMOS gate area.

## Result

| scope | tap contact area / gate area |
| --- | --- |
| n-well 50 (slot x 122.2..156.9, y 21.8..42.0) | 214 contacts, 10.36 um2 / 352.0 um2 PMOS gate = **2.94 %** |
| n-well 58 (slot x 122.2..156.9, y 96.0..116.3) | 214 contacts, 10.36 um2 / 352.0 um2 = **2.94 %** |
| next lowest n-well (33) | 3.18 % |
| all 20 n-wells inside d2s_slot | 94.48 / 1817.5 um2 = 5.20 % |
| all 106 n-wells of the slot | 391.22 / 5515.9 um2 = 7.09 % |
| substrate (NMOS) | 10.6 % |

Both wells lie inside `d2s_slot` (l2-output-pad's cell, LOCK `16c69ca0`). Each holds 24 PMOS gate stripes of
L = 4 um, the amplifier units at the cell's east edge. Their LU.4 rule distance is 9.53 um (MV limit 15 um): met.
Five more tap contacts per well would give 3.00 %. The shortfall is 0.06 percentage points.

## Is it a violation?

- **Not of a design rule.** LU.7 is a guideline ("This is a guideline only"), not a rule, and no deck checks it. Per
  cell (5.2 %) and per slot (7.1 %) the guideline is met.
- **It is a shortfall against the guideline read per well, and against this project's own practice.** On 3 Dec the
  owner had second contact rows added wherever a cell showed LU.7 below 3 % (l1-pmos-arrays: pmos_dist_oa_mirror
  2.2 %, pmos_dist_bg_mirror 2.9 %; bias_dist_pd rebuilt the same way). By that practice, n-wells 50 and 58 call for
  the same fix.
- **Correction of the record:** l2-slot's check summaries since d2s_slot was placed (5140a7ee, then 0759671b and
  b9d36ede) said "LU ok". That was wrong for LU.7. The table always showed "2.9 % (< 3 %)" for these two wells, but
  the summary counted only the "(ok)" marks. The LU.3 / LU.4 rules are met everywhere.

## Proposal (to the coordinator; nothing changed)

1. **Fix in d2s_slot (l2-output-pad):** more contacts on the n-taps of the two unit wells. At least 5 per well for
   3.0 %. A second contact row along the tap (about +200 contacts, about 5.7 %) would match the margin the
   l1-pmos-arrays fix chose. If the cell's outline and pins stay as they are, l2-slot re-places it with no reroute
   and reruns the full check: about 30 min.
2. **Or accept it as it is,** recorded as a guideline shortfall of 0.06 points in two wells, with LU.4 met.
3. **Done (coordinator, 4 Dec):** `lu_check.py` prints a closing **Verdict** line that counts rule findings (LU.3 /
   LU.4 over 15 um, regions without a tap) and LU.7 guideline shortfalls separately. On the delivered GDS: "0 over
   the limit; 0 without a tap. LU.7*: 2 below 3 %: n-well 50 2.94 %; n-well 58 2.94 %" (`lu_check_delivered.md`).
   Item 1 waits for the owner's decision.
