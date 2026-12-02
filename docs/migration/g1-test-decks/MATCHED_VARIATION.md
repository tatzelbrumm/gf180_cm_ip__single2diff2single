# Matched-variation exploration (task item 5): conclusion

Deck `macros/slot_16/verification/acceptance/matched/matched_slot.yaml` (branch `claude/g1-test-decks`), run on the
behavioural model `models/matched_slot_behav.spice`:
`python3 scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/matched/matched_slot.yaml --model behav`,
then `python3 scripts/acceptance/matched_report.py`. Tables per corner set: `MATCHED_VARIATION_behav.md` (this folder);
every run: `macros/slot_16/verification/acceptance/matched/results/behav/parameters/*.md`. Not an acceptance gate.

Rerun 2026-12-02 after the template fixes (loads in farads, ngspice default abstol / gmin): counts unchanged.

**What the numbers can and cannot say.** The pads here are controlled sources with three ASSUMED dependencies on
k = I x R_unit / 0.7603 V (bandwidth ~ k, linear input range ~ k with +-0.6 V at k = 1 for the input pad and +-1.2 V
for the output pad, output headroom DVDD - 0.9 V - 0.25 V sqrt(I/5 uA)). They show the mechanism of the design
principle; the counts below are not predictions for the design. The same deck runs on the real netlists
(`--model netlists`, file to be written when they exist). Verified = read from the files named above; the
interpretation is inferred.

| Corner set | runs | overall limit failed | I x R_unit seen by the pads | what fails |
| --- | ---: | ---: | --- | --- |
| matched (reference = unit-resistor current, same corner), 3.0 ... 5.5 V | 180 | 45 | 0.760 V, 0.0 % spread | round-trip error at 125 C (all supplies; vref 0.61 V puts the IHP window 0 ... 1 V outside the input pad's +-0.6 V) and at 3.0 V / -40 C / res ff (headroom) |
| constant ideal 5 uA | 180 | 80 | 0.567 ... 0.980 V | as matched, plus every res-ff corner (k = 0.8: linear range +-0.48 V) |
| matched, 3.0 V only | 45 | 15 | 0.760 V | 125 C (window) and -40 C / res ff (headroom: supply minus top output 1.170 V, at the assumed clip) |
| broken: reference resistor ss, pads ff | 18 | 18 | 0.440 ... 0.584 V | every run: round-trip error 84 ... 253 mV (linear range collapses) |
| broken: reference resistor ff, pads ss | 18 | 6 | 0.991 ... 1.313 V | only the 3.0 V headroom and 125 C window runs; k > 1 widens the range |
| broken: temperatures differ (typical) | 8 | 4 | 0.661 ... 0.875 V | reference cold / pads hot: 84 mV |
| broken: replica supply differs from the ring | 4 | 0 | 0.760 V | none (the behavioural replica has no supply dependence: not informative) |
| mismatch (20 iterations, collated) | 20 | 0 | 0.760 V | none (behavioural models carry no mismatch: not informative) |

Conclusions (inferred from the table):

1. With the reference matched to the pads' resistor, I x R_unit is constant to 0.0 % over 180 joint corners while
   the reference current itself spreads 3.88 ... 6.70 uA (56 %). Everything that depends on I x R (here bandwidth
   and linear range) holds; everything that depends on I alone (ring currents, output-stage quiescent current
   155 ... 268 uA) spreads with the reference and has to fit its limit on its own (it does: 150 ... 300 uA).
2. Breaking the matching in the bad direction (reference slow resistor, pads fast) costs the round trip in every
   run; the good direction (reference fast, pads slow) costs nothing beyond the matched case. A constant ideal
   5 uA sits between the two and fails all res-ff corners: matching buys roughly the res-ff half of the process.
3. 3.0 V is where the margin ends: with the assumed headroom the input pad's top output sits at the clip at -40 C
   / res ff (supply minus top output 1.170 V, Err_rt 6.85 mV against 6.5 mV). The real netlists must report the
   devices closest to leaving saturation there; the deck reports only the black-box headroom `Hdrm_s2d`.
4. The 125 C failures in the matched set come from the IHP window definition (pad_in 0 ... 1 V fixed) combined
   with the replica's hot vref (0.61 V): the window is not centred on vref. Either the input pad's linear range
   must reach 0.61 V below vref, or the round-trip window should be defined around vref. To be decided with the
   real input pad's range (open item for the owner).
5. Not shown by behavioural models: supply dependence of the replica and the reference, mismatch. Both need the
   real netlists.
