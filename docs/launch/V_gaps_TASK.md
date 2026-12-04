# Task V: close the verification gaps of slot 16 as delivered

Started 4 Dec 2026 by the coordinator. Owner, 4 Dec: "close the verification gaps. All of them. With CACE testbench
schematics." Read `docs/launch/COMMON_RULES.md`, then `CLAUDE.md`, then your row below.

The gap list is the one in the data sheet: `docs/chipalooza3_as_delivered/DIGEST.md`, section "Limitations", on
branch `claude/d-docs`. Add the gaps from the d-docs reports to it: round trip, resistor-tied slot corners, and the
extracted references taken from an earlier `s16_core`.

## What "delivered" means

- The slot is `final/gds/slot_16.gds` in `tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3`, md5 `05e0f3ab…`. The same
  bytes are in `handoff/gf180_cm_slot16/final/gds/` on `migration`.
- The pads are `pads/gf180mcu_IOPadSingle2Diff/` and `pads/gf180mcu_IOPadDiff2Single/` in the same commit.
- Extract from these files. Do not extract from a macro GDS that may differ from them. State the md5 of the GDS you
  extracted.
- The schematic view is the `migration` schematic that LVS-matches these files.

## Owner, 4 Dec ~16:10 UTC: representative subsets

"Hold off on the full deck, choose representative subsets (a few dozen, not 6000+)." Each deck runs a representative
subset of a few dozen cases per view, the same subset on schematic and rcx: typical, the worst corners the schematic
results show, the mixed MOS x resistor corners (ss / ff R, ff / ss R), sf / fs once where sensitive. The deck README and
the report list the cases with the reason for each. This replaces the "Corners" rule below.

## Rules for every check

| Rule | Detail |
| --- | --- |
| Form | A CACE deck, `<cell>.yaml` in `macros/<cell>/verification/cace/`, with xschem testbench schematics in `templates/`. No ad-hoc Python benches for the result. |
| Views | Schematic, and extracted (`rcx`) where the row says so. The same deck runs both. |
| Corners | `corner_mos` typical ff ss sf fs **times** `corner_r` typical ff ss, both varied independently. Temperature −40 / 27 / 125 °C. Supplies as in `docs/SPEC.md` for that parameter; where SPEC has none, vdd 3.0 / 3.3 / 3.6 V and vdd_5v0 3.0 / 5.0 / 5.5 V as the circuit needs. If a run is too long, say so with the case count and runtime, and propose a reduced set. Do not cut it silently. |
| Limits | From `docs/SPEC.md`. Where SPEC has no limit, report the value without one and say so. Do not invent limits. |
| Results | Commit `results/<deck>/` (summary and the CACE output tables) and a `SUMMARY.md` row: deck, view, cases, pass / fail / not run, worst case with its conditions. |
| Failures | Report a failure as a failure. Do not change design files, layouts or the hand-off package to make a check pass. A fix is a separate proposal to the coordinator. |
| Git | Push only to your own branch `claude/<session>`. No model identifiers in files or commits. |
| Report | To the coordinator: commit, rerun command, results table, what is open. Report when your extracted netlist exists, because others need it. |

## Who closes what

| # | Gap | Session | Views | Needs |
| --- | --- | --- | --- | --- |
| 1 | Input pad: extracted run with the current definitions. INL over u = ±0.35 V, vcm 1.12 V, input range, and the rest of the pad deck. | `l2-input-pad` | schematic + rcx | — |
| 2 | Input pad, delivered (split) circuit: settling time and enable time. | `l2-input-pad` | schematic + rcx | — |
| 3 | Output pad, delivered circuit (split, its real Miller capacitors): transient, THD, slew; the rest of the pad deck extracted. | `l2-output-pad` | schematic + rcx | — |
| 4 | LU.7: 2.9 % in n-wells 50 and 58 against "LU ok". State the rule text (Design Manual section), what the 3 % means, and whether this is a violation. Fix only by proposal. | `l2-slot` | layout | — |
| 5 | Extracted netlist of the delivered `slot_16`, for rows 6–8. | `l2-slot` | rcx | — |
| 6 | Slot references, vcm and vref at full joint corners (not resistor-tied). Whole-slot supply currents per mode at all corners and supplies, including the enable-control static current. Extracted references from the delivered layout, not from the earlier `s16_core`. | `g2-slot` | schematic + rcx | row 5 |
| 7 | Round trip, input pad → slot → output pad, delivered circuit: gain, offset, INL, bandwidth at the joint corners. | `g1-test-decks` | schematic + rcx | rows 1, 3, 5 netlists |
| 8 | ESD of the delivered pads: HBM and CDM transient with the pad library's protection devices. State what the models can and cannot show (snapback). | `g1-pad-devices` | schematic + rcx pads | rows 1, 3 netlists |
| 9 | No full harness run of the delivered slot; top-level LVS. Run the harness with the delivered package. Try top-level LVS; if Tim's flow cannot run it, show where it stops and what a fix needs. | `h-harness` | chip | — |

`d-docs`, in parallel: bring `docs/OPERATING_LIMITS.md` up to date with the accepted state on `migration`. Then the pad
typical curves and the schematic renders. Then rebuild both PDFs with each accepted gap result.

## Acceptance

The coordinator reruns each deck from a clean checkout of the reported commit and merges into `migration` with a
merge commit. A gap is closed when its deck has run on the views in its row, and the data sheet states the result.
Passing is not required for that.
