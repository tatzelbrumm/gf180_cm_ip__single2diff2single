# Gate-line MOS primitives in gf180mcuD [gf180mcuD]

Values behind the rules of `SKILL.md` for the 6 V NMOS (`nfet_06v0`, under Dualgate). Rule names as in the PDK's
KLayout deck. All values in um. Source of the numbers: `scripts/primitives/nmos/mos_array.py` (`R`).

## Layers

COMP 22/0, Poly2 30/0, Nplus 32/0, Pplus 31/0, Contact 33/0, Metal1 34/0, Via1 35/0, Metal2 36/0, Dualgate 55/0,
PR_bndry 0/0; labels Metal1 34/10, Metal2 36/10.

## Values per rule

| rule | gf180mcuD value | from |
| --- | --- | --- |
| R1 island to island | 0.36 | DF.3a_MV (COMP space, MV) |
| R1 S/D terminal (contact row to COMP edge, across the line) | 0.48 = contact 0.22 + 0.19 to gate, 0.07 COMP enclosure; >= DF.6_MV 0.40 | CO.1, CO.7 0.15, CO.4 0.07 |
| R1 gate pad | 0.36 poly (contact 0.22 + 2 x 0.07), 0.40 from the outer island | CO.3, PL.5a_MV 0.30 |
| R2 vias in a row | n x 0.26 + (n - 1) x 0.26 + 2 x 0.06: 0.38 / 0.90 / 1.42 / 1.94 for 1 / 2 / 3 / 4 | V1.1, V1.2a, V1.3 |
| R2 pad of an island of width W | W - 0.02 (Metal1 0.06 around contacts 0.07 inside COMP) -> 1 um: 2 vias, 1.5: 3, 2: 4 | CO.6 |
| R3 bus | Metal2 0.38 (one via row), space 0.28 | M2.1, M2.2a |
| R3 first bus from COMP (`tb`) | 0.22 in shared channels (0.15 only without a facing line) | M1.2a 0.23, see pitfall 2 |
| R3 strap | Metal1 0.38, at the east, 0.60 from the line ends | — |
| R7 end dummy | 1.0 wide, same L | — |
| R8 ring / tap strip | P+ COMP 0.38, one contact row; strip 0.40 from the islands (Nplus 0.23 + Pplus 0.16) | NP.5a, PP.3, PP.5 |
| R8 latch-up | LU.3: NCOMP within 15 um of a Psub tap (MV; in the deck only as DF.14_MV); LU.7 guideline: tap contact area / gate area > 3 % | design manual 14.3.1 |
| implants | Nplus 0.23 around the islands (gate overlap NP.5a); Pplus 0.16 beyond tap COMP, also at the open end of a ring bar (PP.5di) | NP.5a, PP.5di |
| poly | endcap 0.22 (PL.4_MV); field poly to COMP 0.30 (PL.5a/b_MV) | |

## Pitfalls hit (in order), with the fix

1. **Corner spacing is Euclidean.** A 2-via landing 0.145 / 0.16 um diagonally off a pad gave M1.2a 0.215 um,
   although each axis alone looked like a separate case. The clash test measures corners as the DRC does and includes
   the islands' contact pads, not only the stubs.
2. **Landing of the facing line next to a pad.** With COMP to first bus 0.15, a via landing (0.38 high) of the other
   line sits 0.16 um from this line's contact pad: legal only when it is the same net and bridged. `tb` 0.22 makes
   every such landing legal (0.23).
3. **Same-net near miss** (landing 0.16 um from a same-net pad): a Metal1 bridge merges them (no notch).
4. **Ringless cells**: LVS extracts the bulk as `SUB` and DF.14_MV fires stand-alone. Check them inside a fixture
   (one-row P+ ring tied to the cell's vss pins); report the bare DRC separately (only DF.14_MV may fire).
5. **Open ring side**: the cut ring bars need Pplus 0.16 beyond their COMP (PP.5di): bars stop 0.16 inside the
   outline.
6. **Shell**: unquoted heredocs run backtick names in commit messages and docs; always `<<'EOF'`.
7. **Long runs rewrite tracked files**: commit only after `run_nmos.py` has finished; restore regenerated files of
   unchanged cells (XOR 0) with `git checkout`.
8. **Finger W is electrical**: narrower fingers of the output pad's BN diode raised the output stage's I_Q by 15 %
   (l2-output-pad); keep the sheet's finger W unless the change is back-annotated and simulated.

9. **Full-width via strips cannot dodge.** Once a stub spans its whole contact line, two stubs of facing lines that
   cross in a shared channel have no room to move, and the first-come stub kept its strip while the other fell to one
   via. Fixes: order the shared buses for the least crossing overlap (`bus_order`), and split each crossing overlap
   between the two stubs (`split`). Point-symmetric line pairs ask for contradictory bus orders; some crossing stays.
10. **Bus trimming and the test fixture.** With buses trimmed to their landings, a ringless cell's `vss` pin is no
    longer at the edge: the fixture runs its Metal2 tie to the bus's own end (`x0` / `x1`, or `y0` / `y1` for a cell
    turned 90 degrees, kept in the pin table).
11. **LU.7 after a pattern change.** Two lines whose sources face the ring leave no `vss` channel for a tap strip
    (`nsink_d2s_pad`: 2.7 %); a ring with two contact rows on that cell gave 5.6 %. Check LU.7 after every change of
    line count or orientation.

## Numbers of the reworked cells (2026-12-09)

See `docs/migration/l1-nmos-arrays/SUMMARY.md` (sizes before / after, vias per stub, checks) and
`docs/migration/l1-nmos-arrays/BACKANNOTATION.md` (sheet actions).
