# Coordinator status: gf180mcuD migration of single2diff2single

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `migration`. Updated at each decision point of
`docs/launch/COORDINATOR_TASK.md` section 4.

## 2026-12-01 15:00 UTC: sessions started

Eleven sessions started from `migration` at `fa86b72` with the prompt of `COORDINATOR_TASK.md` section 2:

| Session | Branch | Model / effort | Session id |
| --- | --- | --- | --- |
| `g1-klayout-flow` | `claude/g1-klayout-flow` | Opus 5.5 / xhigh | `session_01XU3KH9r6QXSVYCCsPUsmK9` |
| `g1-pad-devices` | `claude/g1-pad-devices` | Opus 5.5 / xhigh | `session_01XU3KH5fDwG165z1ik4FxNH` |
| `g1-test-decks` | `claude/g1-test-decks` | Opus 5.5 / medium | `session_01XU3KH5VcVZn4fAksGFB2A4` |
| `g1-devices` | `claude/g1-devices` | Sonnet 5.5 / high | `session_01XU3KH9ZW1p2Q8NXuC4sYjQ` |
| `g2-input-pad` | `claude/g2-input-pad` | Opus 5.5 / high | `session_01XU3KH9tDeSTYVyEJmYgyyg` |
| `g2-output-pad` | `claude/g2-output-pad` | Opus 5.5 / high | `session_01XU3KH5Q76xzib2yN8ogsoQ` |
| `g2-slot` | `claude/g2-slot` | Opus 5.5 / high | `session_01XU3KH6pTLucUWETDmtd5F9` |
| `l1-pmos-arrays` | `claude/l1-pmos-arrays` | Opus 5.5 / xhigh | `session_01XU3KH8BuTYfMmpjvHrBBQD` |
| `l1-nmos-arrays` | `claude/l1-nmos-arrays` | Opus 5.5 / xhigh | `session_01XU3KH7CEmfZthdVDdKb9nL` |
| `l1-passives` | `claude/l1-passives` | Opus 5.5 / xhigh | `session_01XU3KH7CNTL6zGpgZqFcbwB` |
| `l1-logic-macros` | `claude/l1-logic-macros` | Opus 5.5 / xhigh | `session_01XU3KH6qFhyAEUE5BXxRsEe` |

Started later: `h-harness` (Opus 5.5 / high, `session_01XU3KH93H4vzCmnYLeojCq2`) at 17:32 UTC, when the gutted pads with their harness views were on `migration`; `l2-output-pad` (`session_01XU3KH8goWzmPrLvQxZr794`) and `l2-input-pad` (`session_01XU3KH9Y3CqVN3kg7ddedhE`), Opus 5.5 / xhigh, at 17:48 UTC, when both pads' device tables and primitives were on `migration` (`38f0272`). `l2-slot` (`session_01XU3KH7nU4Eg7tuD35SU8t5`, Opus 5.5 / xhigh) at 18:01 UTC, from `g2-slot` DEVICES.md v3 and the slot primitives on `migration` (`e77327e`). All fifteen sessions of the plan are now started.


Owner changes to the launch files right after the start (on `migration`, sessions informed by message):

- `1bed62f`: slot references, distribution and replica bias laid out under the `papst_text` art of
  `tatzelbrumm/gf180_cm_slot16` `final/gds/slot_16.gds` (box (232.0, 187.7) to (687.25, 225.05) um, 455.25 x 37.35 um).
- `d9d9435`, `6563145`: low interconnect layers are a guideline for the bottom-up layout sessions, not a fixed rule.
- `70f1a1b`, `18a380e`: every slot circuit that fits goes under `papst_text`, no Metal4/Metal5, if possible no Metal3; metal-stack capacitors excepted and outside the box. Metal4 under `papst_text` is a shield over the circuits, drawn by `l2-slot`, tied to their ground
  (which ground: coordinator's assumption, `l2-slot` states its choice).

## 2026-12-01 15:28 UTC: decisions

- **Container repair:** every session's setup hit apt 503; `scripts/env/repair_setup.sh` (`d20e6fe`) restores
  KLayout 0.30.12, Tcl/Tk, Magic 8.3.706, netgen 1.5.332, CACE 2.11.0. All sessions told to run it; checks made
  with substitutes (Python DRC/LVS re-implementations, relaxed Magic tech) do not count as acceptance.
- **Slot area under `papst_text`** (proposal of `g2-slot`, `docs/migration/g2-slot/DEVICES.md` v1 on
  `claude/g2-slot` @ `bf90c70`, an estimate, not a layout): Oguey-Aebischer core 2.8k, distribution 5.2k, replica
  cores 3.2k, bandgap about 4.4k um2, together about 15.6k of 17k um2: under the art. Replica bypass capacitors
  (about 4.4k um2, MOS) and the control with its switches (about 8k um2) do not fit and go outside the box, on low
  metals: around `aloisius_art` (x 0 to 70 and 207 to 232 um) or right of the box. Accepted by the coordinator
  (the owner's rule says "where they fit").
- **Open for the owner:** `g2-slot` dropped IHP's spare 4th distribution output (area); to be revisited with the
  test-mode decision.

## 2026-12-01 17:06 UTC: usage limit

All sessions stopped at about 15:41 UTC on the account's 5-hour usage limit ("resets 5pm (UTC)"); ten sessions
used it up in about 40 minutes (about 13 USD of list price each). Resumed at 17:05 by message: `g1-klayout-flow`
only to wrap up (its milestone is merged), the other eight to continue, `g1-test-decks` with the owner's new item 5
(matched-variation exploration deck, `docs/launch/G1_test_decks_TASK.md`, `160eb85`). `g1-devices` reports its
task complete (branch `claude/g1-devices` @ `770d714`, ngspice only), acceptance pending. Expect the next stop at
about 17:45 and the next reset about 22:00 UTC.

State of the branches at 17:05 (commits ahead of `migration`): `g1-devices` 5, `g1-pad-devices` 4 (subcircuits,
replica legs, Magic/netgen LVS), `g1-test-decks` 5 (incl. slot round trip), `g2-input-pad` 2, `g2-output-pad` 5,
`g2-slot` 4 (DEVICES.md v1), `l1-nmos-arrays` 2 (PRIMITIVES.md), `l1-passives` 1 (degeneration arrays),
`l1-pmos-arrays` 1 (unit arrays, DRC/LVS), `l1-logic-macros` 0, `g1-klayout-flow` 1 (NMOS example).

## 2026-12-01 17:12 UTC: area risk in the pads

Accepted and merged since 17:06: `g1-devices`, `g1-pad-devices` items 1 to 4, `g1-klayout-flow` wrap-up,
`l1-pmos-arrays` (`pmos_unit_array6/4`), `l1-passives` (`deg_r6/4`). `migration` at `36de556`.

**Risk:** the pad circuits do not fit the pads' fragmented free zone as drawn. `pmos_unit_array6` 52.3 x 116.8 um
(6111 um2, `deg_r6` inside its channel), `pmos_unit_array4` 38.4 x 132.8 um (5105 um2); free zones D0 70 x 54.75,
D1 70 x 35, D2 / D3 17.75 x 47.25 um, 7960 um2 gross; `g2-input-pad` estimates 9000 to 11000 um2 of layout.
Actions: tails of the shared unit cell L 4 um in both pads (`COMMON_RULES.md`, `36de556`); input pad takes its next
cuts (load capacitors 10 x 10 um, sinks L 4 um) unless a limit breaks; `g1-pad-devices` prepares a variant with
the resistor-and-diode block moved to free one contiguous region; the array sessions produce compact outlines for
a 70 x about 95 um region and a split D0 / D1 variant. If a pad still does not fit, the 3 December 12:00 decision
point applies (that pad ships gutted, protected, without amplifier).

## 2026-12-01 17:25 UTC: decision basis for the owner (pad area)

Output pad (`docs/migration/g2-output-pad/AREA_OPTIONS.md` on `claude/g2-output-pad` @ `5336c22`, estimates):
about 12900 um2 needed against 7960 um2 free (about 9600 with the resistor-and-diode block moved, inferred).
Must stay in the pad: class-AB control, its resistors and cascodes (about 310 um2), disable switches (about 40),
Miller capacitors with 2 kOhm stages (about 1300). Options and remaining shortfall with the block moved:
present split about 3300 um2 short; bias tree and enable into the slot (6 more core-side pins: vbp vbn vbpc vbnc
vabp vabn vcn2 replace iref) about 1100 short; plus Miller capacitors 17 x 17 um (phase margin 72 degrees at 100
pF, 32 at 1 nF) about 750 short; whole front end into the slot (8 nets: a, b, vfb, vabp, vabn, vcn2, en_hv,
en_b; a and b are high-impedance dominant-pole nodes) fits. Input pad (DEVICES.md v4 @ `57651a3`): about 3780
um2 of drawn area; next steps bias tree into the slot (4 pins), then load capacitors; the six-unit array fits
the moved-block zone only if the block is redrawn narrow or dropped. Owner's decisions requested.

## 2026-12-01 17:58 UTC: integration confirms, neither pad amplifier fits its pad

Measured from the primitives on `migration` (not estimates): output pad 13910 um2 before routing
(`docs/migration/l2-output-pad/FLOORPLAN.md`, `scripts/l2_output_pad/area_budget.py` on `claude/l2-output-pad`),
input pad 12805 um2 (`docs/migration/l2-input-pad/fit_check.txt`, `FLOORPLAN.md` on `claude/l2-input-pad`), against
7960 um2 free in the default gutted pad and 8043 um2 in the moved-block variant. Cutting the bias tree, enable and
load capacitors out still leaves the input pad at about 9150 um2 and its six-unit array fits no free rectangle.

Working assumptions of the integration sessions (the owner decides; the pad parts are needed in every option and
are built first):
- Output pad: split at the fold nodes. In the pad (about 4900 um2): fold cascodes, PMOS mirror, class-AB control,
  disable switches, Miller capacitors with 2 kOhm stages, enable. In the slot, outside the art box, a block
  `d2s_frontend` (about 9000 um2): the four units with resistors, fold sinks, bias tree. Core-side nets of the pad:
  x, y, vfb, vabp, vabn, vbnc, vbpc, vcn2, en_3v3, en_3v3_b (10 instead of 6); a / b (high impedance) stay in the pad.
- Input pad: the pad keeps the resistor-and-diode block, the clamp gate ties and a new core-side pin `ana`; the
  whole amplifier becomes a block `s2d_core` (about 10000 to 11000 um2) in the slot outside the art box.
Fallback if the owner rejects moving circuits out of the pads: at 3 December 12:00 UTC a pad that has no clean
layout ships gutted with its gates tied off (`COORDINATOR_TASK.md` section 4).

## 2026-12-01 18:08 UTC: slot floorplan split

`g2-slot`, from the drawn cells on `migration`: the slot's bare cells fill about 16000 of the 17004 um2 under
`papst_text` (94 % before routing). Accepted (common rules: "where they fit", the bandgap first): under the art the
Oguey-Aebischer core with its distribution legs, the replica tree / OTA / vref follower and the replica switches
(about 9900 um2 of cells, 58 % fill); outside the box on low metals the whole bandgap (about 6150 um2) with `rvcm`
and the bypass capacitors (proposed x 0 to 70 um, left of `aloisius_art`), the control row and the long start-up
device cell. `l2-slot` makes the whole-slot floorplan, reserving room for the possible slot-side pad blocks.

## 2026-12-01 22:03 UTC: paused at the owner's word; side quest

All migration sessions stopped on the usage limit between 18:16 and 19:10 UTC and stay idle. On the owner's word
(22:00) they are not resumed until he decides after the side quest; the coordinator's hourly check-in is disabled.
Side quest started: `padframe-fillers` (`session_01XU3KH6t685VSjQV4ALLhtT`, Opus 5.5, branch
`claude/padframe-fillers`, task `docs/launch/PADFRAME_FILLER_TASK.md`): whether the harness pad-frame scripts can
absorb filler cells beside custom pads to make them wide enough for a class-AB buffer, and whether that moves slot
15's pad structures into the frame; report on how difficult it is.

## 2026-12-01 22:20 UTC: decision, wide pads

The owner delegated the decision ("You know the details better than I do"). Decided: the pads are widened into the
filler run beside them (parameter per pad and side, as few fillers as needed); the amplifiers stay whole in the
pads; pin lists unchanged; the slot-side split is dropped. Written into `docs/launch/COMMON_RULES.md` section 2
("Wide pads"). Needs the harness maintainer's acceptance of the pad-frame change (prepared on a branch of the
owner's fork); fallback unchanged.

## 2026-12-01 22:42 UTC: wide pads accepted, stage 2 resumed

Symmetric wide gutted pads (4 fill10 stripes per side, 155 x 350 um) accepted by rerun and merged (`017469b`).
Harness branches on the owner's fork: `wide-custom-pads` @ `5405869` (generic, on upstream `main` `fd1c3ba`, for the
harness maintainer) and `wide-custom-pads-cm` @ `dc0a6f0` (on `custom_padframe`); the owner's later points (two
counts per pad, no overlap, ring breaks, abutment check, n = 4, lighter rails cell, make_wide_pad.py keeping the
pad's GDS) follow as new commits. Resumed: `l2-output-pad`, `l2-input-pad` (whole amplifiers in the wide pads, the
slot split dropped), `h-harness` (test build on `wide-custom-pads-cm`). Still paused: the schematic, primitive,
logic and slot sessions (called only when needed), `l2-slot`.

**2026-12-02 03:40 UTC.** Owner confirmed the wide `5LM_METAL_RAIL` drawing (ring at full 155 um width, ring width
unchanged); written into `docs/launch/L2_integration_TASK.md`. g2-output-pad: enable tests on a linear-cap model
(`cap_nmos_06v0_b` stalls the disabled-state transient): t_on, ring current, glitch_max pass; glitch_min -331..-450 mV
fails against -400 mV (ss all, typical -40 C at 5.0/5.5 V). Cause: the NMOS output fingers sink before vabn/vcn2 settle.
Coordinator told the session to fix it with a delayed SA/SB clamp release, then rerun.

**2026-12-02 03:45 UTC.** l2-input-pad (`claude/l2-input-pad`): module layouts moved to
`macros/gf180mcu_IOPadSingle2Diff/layout/klayout/`. Compaction: low side needs 4 stripes (sink array 34.8 um wide);
the session proposed an asymmetric 4,3 pad (145 um). Coordinator refused: symmetric only, so 4,4 stays; asked for the
sink width that 3,3 would need. Modified rail cells get the suffix `_w4_4` (PDK names would clash at chip level).

**2026-12-02 03:50 UTC.** g2-output-pad (`claude/g2-output-pad`): enable glitch fixed with a new delay block
`en_delay` (sheet `macros/gf180mcu_IOPadDiff2Single/schematic/xschem/en_delay.sch`, ~250 um2, no static current); the
output clamps release ~0.3 us after the bias. Full enable set passes: glitch_min -255..-2 mV (limit -400), t_on
1.04..1.40 us (limit 5). Typical gain 0.5000, I_Q 198..236 uA, PM 76..77 deg. Deck parts p2..p4 still running.
Acceptance rerun and merge after the deck.

**2026-12-02 04:10 UTC.** l2-input-pad (`claude/l2-input-pad`): delivered pad 155 um (absorb 4,4) on
`gf180_cm_io__asig_in_wr4_4` with the tap ring at the wide edges; DRC 0, LVS match (97 devices / 40 nets). Compaction
cannot go below 4 stripes per side: 3,3 needs a sink <= 25 um wide (l1-nmos-arrays) and two-row tails/cascodes
(owner decision, not started). The asymmetric 145 um attempt is kept, unfinished. Typical deck rerunning with the
fixed 0.5 pF load (g1 template fix). g2-input-pad asked to recheck its typical numbers against that fix.
l2-slot resumed (was paused for the quota): layout move, BACKANNOTATION.md, extraction, bandgap, art merge.

**2026-12-02 05:00 UTC.** h-harness (`claude/h-harness`): harness views of the real input pad in
`macros/gf180mcu_IOPadSingle2Diff/harness/gf180_cm_io/`; frame LVS matches, one net per bus (tested on fork branch
`slot16-wide-gutted-pads`). Found on fork branch `wide-custom-pads-cm`: the `parse_config.py` wide-pad change was
missing (only its doc line had landed) and `custom_pads/tools/pad_edge_check.py` checked only x 0..75. Coordinator
fixed both on `wide-custom-pads-cm` (new commits, ~04:50 UTC; `CHANGED_BUILD_FILES.md` row added). l2-input-pad
removes 16 stray PR boundary shapes from the pad top cell. h-harness reruns on `wide-custom-pads-cm`.

**2026-12-02 05:25 UTC.** l2-slot (`claude/l2-slot`, 04:45): bypass caps placed (rings tied to the shield in metal);
s16_bg extracted; joint corners (120 runs) on extracted s16_core + s16_bg: iout 4.10..6.00 uA (OA, 3.0 V) /
4.14..6.04 (5.5 V), bandgap selected 3.89..7.17 uA; vcm_rb 1.088..1.150 V (window 1.03..1.15 at 3.0 V, 1.03..1.25
above: inside); vref_rb 0.461..0.852 V; slot I(vdd) 31.9..60.1 uA; extracted vs reference <= 0.002 uA / 0.21 mV.
Control row blocked on the gate-level s16_mode decoder: g2-slot resumed for it (glue cells, `ls_up_fs` shifter).
Fork `wide-custom-pads-cm`: `pad_abutment_check_custom.tcl` wide-pad support restored (h-harness finding).
h-harness rerun on the fixed fork: real input pad edge check ok, pad-frame LVS match, one net per bus.

**2026-12-02 05:15 UTC.** g2-slot (`claude/g2-slot`): control block gate-level (22 glue gates, no B-sources);
the 10 analog switches replaced by xgates, each pair driven by its own fail-safe `ls_up_fs` (8 shifters, ~25 000 um2
outside the art): with vdd_3v3 off the slot is fully off (vdd_5v0 < 10 nA, buses isolated). Modes equal to the
behavioural version within 2 mV / 5 nA. Netlist `macros/s16_ctrl/netlist/source/s16_ctrl.spice`, pins
`docs/migration/g2-slot/CONTROL_PINLIST.md`. `ls_up_fs` not yet merged: coordinator rerun found a power-up glitch
(100 us vdd_5v0 ramp, output up to 2.2 V at fs corners); l1-logic-macros fixing. Replica-bias current over corners
24..46 uA: proposal for the owner in LIMIT_CHANGES.

**2026-12-02 05:58 UTC.** g2-input-pad (`claude/g2-input-pad`): deck with fixed templates on the back-annotated
netlist: 86 of 92 rows pass; the 6 fails are the input window / INL at the deck's fixed vcm 1.2 V (open owner item);
CM phase margin 70.9..79.2 deg now passes. Enable/tran from the linear-cap model (simulator limit). On the extracted
netlist the enable test stalls / gives a non-physical -16.9 V: given to l2-input-pad. Fault 2 deck row (kA into the
pad diode from an ideal source): note for g1-test-decks. `ls_up_fs` merged (05:58); g2-slot control rerun running.

## Decision point 2 Dec 06:00 UTC — exists / missing (branch `migration`)

| Part | Schematic (xschem, back-annotated) | Simulation / deck | Layout | Harness |
| --- | --- | --- | --- | --- |
| Input pad `gf180mcu_IOPadSingle2Diff` | exists (`claude/g2-input-pad`, not yet merged) | 86/92 rows pass; 6 = vcm item (owner) | **exists**, 155 um (4,4), DRC 0, LVS match | views + edge/abutment/frame LVS pass (`claude/h-harness`) |
| Output pad `gf180mcu_IOPadDiff2Single` | exists incl. `en_delay` (`claude/g2-output-pad`) | all groups pass except drive (running) | **missing**: `claude/l2-output-pad` in LVS | dummy only |
| Slot block under the art `s16_core` | exists (slot sheets) | typical + 120 corners on extracted | **exists**, DRC/LVS clean | — |
| Bandgap `s16_bg`, bypass caps, bus resistors, straps | exists | corners on extracted | **exists** | — |
| Slot control `s16_ctrl` (gate-level, 8 `ls_up_fs`, 10 xgates) | **exists** (merged 06:10) | en_ctrl passes except 2 static-current rows (owner) | **missing**: control row being laid out | — |
| Slot top `slot_16.gds` with the art | — | — | exists without control row; check_box PASS | re-pin to real pads: scratch, after output pad |
| Harness fork `wide-custom-pads(-cm)` | — | — | — | parse_config, edge and abutment checks fixed for wide pads |
| Full harness run 7 (real pads) | — | — | — | **missing**: after the output pad |

**2026-12-02 06:15 UTC.** l2-output-pad (`claude/l2-output-pad`): layout routed (46 nets), DRC clean (coverage only),
Magic/netgen LVS match (110 devices / 50 nets), ESD contact check pass; extracted typical gain 0.5000, BW 1.88 MHz.
I_Q +15 % on the layout (BN drawn as 4 x 1.5 um fingers): l1-nmos-arrays redraws BN as one 6 um finger. Pad cell
form (wide 155 um, ring, one top cell) being finalized as for the input pad. Disabled-pad overstress of the pad
library's own output devices (6.15 V) in LIMIT_CHANGES for the owner.

**2026-12-02 12:35 UTC.** Owner: no IHP-style emergency level shifters in the glue logic; use the infrastructure's
(`level_shift_5v`, PDK `lvlshift_up`), characterized. Rule in COMMON_RULES section 2. l1-logic-macros imports and
characterizes `lvlshift_up`; g2-slot redesigns s16_ctrl with `level_shift_5v` and reports the 3.3 V-off behaviour;
then l2-slot relays out the control row. The output pad already uses `level_shift_5v`.

**2026-12-02 15:35 UTC. Change of course (owner).** Wide pads and harness changes abandoned; state saved on
`claude/archive-wide-pads-20261202` (= migration at "COMMON_RULES/STATUS: no IHP-style emergency level shifters").
h-harness run 7 stopped. New target: standard 75 um gutted pads, what fits goes into the pad, the rest into the slot.
Next: partition proposal per pad (l2-input-pad, l2-output-pad), then schematic/slot sessions.

**2026-12-02 15:20 UTC.** Owner asked to move the wide pads' circuits into the slot, pads standard. Findings:
g1-pad-devices (`claude/g1-pad-devices`, `docs/migration/g1-pad-devices/ASIG5P0_ANALYSIS.md`): stock `asig_5p0` has
HBM diodes only (pin->DVDD, DVSS->pin, 600 um2 each), ~2 pF at the pin, 10 mA DC; the slot must add CDM protection
(comp018green_esd_cdm meets the library rule). l2-slot (`claude/l2-slot`, `docs/migration/l2-slot/PADS_INTO_SLOT.md`):
as drawn the output amplifier lands ~850 um from its pin; feasible with a compact re-layout of both amplifiers and the
output stage (paddrv, now inside the gutted pad) plus s16_ctrl compaction; pad nets < 50 um. Level shifters: plain
level_shift_5v not reliably off at power-up (2/20 schematic, 6/20 extracted); keeper per bit or sequencing rule.
Waiting for the owner: (1) go-ahead stock pads + compact re-layout, (2) CDM up-diode, (3) keeper vs rule,
(4) output short-circuit current vs the pad's 10 mA.

## Decision point 2 Dec 18:00 UTC

| Part | State |
| --- | --- |
| Wide pads (155 um) | done (DRC/LVS/equiv clean), archived on `claude/archive-wide-pads-20261202`; unusable without Tim's acceptance of `absorb=` |
| Pad strategy after 15:30 | studied, not drawn: 75 um gutted + rest in slot; stock asig_5p0 + compact re-layout; whole pad blocks at the slot's west edge if the art blocks move or are omitted |
| Slot control level shifters | level_shift_5v not safe without a keeper (power-up / 3.3 V-off cross-conduction up to 4.1 mA); keeper or ls_up_fs: owner |
| s16_bg | owner request in progress (l2-slot, l1-pmos-arrays, l1-nmos-arrays): common-gate transistors side by side with abutted gates |
| Harness run 7 | aborted (wide-pad flow abandoned) |
| Owner decisions open | pad strategy; level shifter; vcm; replica Ib; control currents; output offset sigma; disabled-pad overstress |

**2026-12-02 19:15 UTC.** Owner: readable xschem sheets for the slot (g2-slot), input pad (g2-input-pad), output pad
(g2-output-pad), plus the project top schematic `schematic/xschem/gf180_cm_ip__single2diff2single.sch` and
testbenches in `testbenches/xschem/` (g2-slot, after its block sheets). Top-cell name conflict (CLAUDE.md section 1:
`gf180_cm_ip__single2diff2single` vs harness `slot_16`): resolved by the owner by copying to the hand-over repository.
l2-slot and l1-pmos-arrays on hold for the owner's review of the l1 arrays.

**2026-12-02 23:20 UTC.** Harness run 8 (h-harness): fork `absorb-fill10-example` (cd187f2 = Tim's 1 Dec main +
`absorb=`), real pads and slot 16 (migration 457c21d), up to gds-final; drc-final and lvs-top not run.

| Result | State |
| --- | --- |
| gds-prefill, gds-final | rc 0; slot_16 and both pads flattened XOR 0 vs package |
| Pad core pins to slot_16 | **all 13 open**: Tim's `gen_padframe.tcl` labels only the bond pad of a custom pad (run 7: all 13 connected) |
| `setup_custom.sh` | drops LEF ORIGIN (pads 40 um off); rerun without pad LEFs is the result, pass 1 archived |
| Fork branches (pushed from bundles, no force) | `chipalooza_artifacts_run8` 817b700, `custom_padframe_run8_tree` 7d1b48a, `chipalooza_logs` adffb42..cadc70d |
| Tag | owner: `chipalooza_logs_run8_final_20261202T2310` on cadc70d |

Full table: `sudelbuecher/logs/migration/h-harness/outputs/RUN8_RESULTS.md` on `sudel_buecher`.

## Decision point 3 Dec 12:00 UTC — exists / missing (branch `migration` @ 9582a0be, written 11:40)

| Part | Schematic (drawn sheets) | Deck | Layout | Harness view / package |
| --- | --- | --- | --- | --- |
| Input pad, pad part `gf180mcu_IOPadSingle2Diff` (75 x 350 um, cdm_right) | exists; R1..R4 bodies fixed (owner 5d7b49dd) | on the drawn sheets 77 / 6 / 0 (Fails: INL, input range rows); on extracted pad + s2d_slot 76 / 7 / 0 (+ input offset MC -20.54 mV vs +-20 mV) | **exists**: DRC 0 (density / fill only), LVS match | views exist (h-harness 541b1ee): box 0 0 75 350, LVS match |
| Input amplifier `s2d_slot` (112 x 133 um, in the slot) | exists | in the decks above | **exists**: DRC 0, LVS match, LU ok | inside slot_16 |
| Output pad `gf180mcu_IOPadDiff2Single` | exists | extracted: gain 0.5000, BW 1.78 MHz, fail-safe and stress as 2 Dec | **exists, 155 um wide** (absorb 4): DRC coverage only, LVS match | views exist, but the harness takes only 75 um pads (owner rule 2 Dec 15:30): **owner decision open** |
| Slot `slot_16` (1274.27 x 412.71, top cell slot_16) | exists (g2-slot, 12 sheets, 0 mismatches) | slot_modes 14 / 14, crit3 72 / 72, ramp_glitch 20 / 20 end off; devv rerun pending (blind spot fixed) | **exists**: re-routed on s2d_slot, DRC 0, LVS match (39 ports), LU ok | in the package, CHECK_SLOT16 ok (art absent, not checked) |
| Hand-off package `handoff/gf180_cm_slot16/` | — | — | slot_16 + both pad views | **exists** (h-harness 541b1ee); test build not run yet; OPERATING_LIMITS.md still the 1 Dec text |

**Decision per pad (COORDINATOR_TASK section 4):** both pads have an integrated layout that passes DRC and LVS, so
neither falls back to the gutted pad. The output pad's width is not a DRC / LVS question but a harness one: it waits for
the owner (split like the input pad, or ask Tim to accept the 155 um pad). If still open at 18:00, the coordinator
reports the consequences again; no fallback is called for it.

Owner decisions this morning: R1..R4 bodies to DVDD (fixed by the owner, deck rerun on the drawn sheets, body-tie
models removed); **no keepers** on the s16_ls5 level shifters (11:35): the power sequencing rule (enable 0, slot
vdd_3v3 before vdd_5v0 on; enable 0, vdd_5v0 before vdd_3v3 off) is an operating limit for the harness owner.
Open for the owner: frame crossings on the slot sheets (cosmetic; decided later: the [P] frames win), input offset limit (+-20 mV vs sd about 7 mV; decided ~11:40 UTC: tolerated for now, known deviation),
output pad width. l1-logic-macros' lvlshift_up characterization (2 Dec 13:15) was never accepted: rerun running.

**2026-12-03 11:45 UTC. Owner: "for now, split the output pad".** Same scheme as the input pad: pad part on the
standard 75 x 350 um gutted `asig_out` (name `gf180mcu_IOPadDiff2Single` kept), the rest a slot block `d2s_slot`,
wrapper `d2s_sys` for the decks; the 155 um layout stays until the split is merged. Order: l2-output-pad updates its
partition proposal (`PARTITION_75UM.md`, due 13:30) and l2-slot reports the slot position (due 13:30); after the
coordinator's acceptance g2-output-pad draws the sheets (equivalence to the unsplit pad), then l2-output-pad lays out
pad part and `d2s_slot`, l2-slot places and routes, g1-test-decks runs the `d2s_sys` deck, h-harness regenerates views.
Deadline for the layout: 4 Dec 12:00 UTC.

**2026-12-03 11:50 UTC. Blocking finding (h-harness test build, confirmed by the coordinator).** Tim's frame and
`slot16_wrapper.gds` (harness `main`) carry one Metal3 strip per analog pin inside the slot's west edge: slot x 0.24 to
4.24, y 272.695 to 317.015 (`s16_an[0]`) and y 102.695 to 147.015 (`s16_an[1]`). In the chip each strip shorts the
slot Metal3 it touches: today 7 shapes on the 7 input-pad nets (all become one net) and 12 shapes on the output pad
pin nets, all in l2-slot's cells `slot_16` / `p3_pinw1`. Fix in the slot only (the frame is Tim's): no Metal3 / Via2
in the strips plus spacing, pad nets in on Metal2. l2-slot fixes and adds the check; h-harness reruns the test build;
the d2s_slot pins follow the same rule. Evidence: `sudel_buecher`,
`sudelbuecher/logs/migration/h-harness/outputs/testbuild_912d235b/`.

**2026-12-03 13:15 UTC. Output pad split option: working assumption (c).** The owner was asked at about 12:20 to
choose between cut G7 (7 nets, no added devices; fail-safe only with the rule "slot vdd_5v0 on whenever the ring is
up") and option (c) G+AB + pass switch XPS (7 nets, 5 added devices XPIP XPIN XPDH1 XPDH2 XPS; fail-safe without a
rule; pull-down 1.0 / 3.7 uA while enabled). No answer yet; per COORDINATOR_TASK section 3 work continues on the
coordinator's recommendation (c), reversible: if the owner chooses G7, the five devices come out of the pad part and
en_bd replaces vcn2 / vabp / vabn on the crossing (proposal `docs/migration/l2-output-pad/PARTITION_75UM.md` @ 6596c001).
Pins at pad x 26..56 (slot y 136.355..106.355), d2s_slot box 155 x 135 at slot (4.2, 2), nothing in the slot moves.

**2026-12-03 13:42 UTC. Owner: "Rule, for now."** Output pad split = cut G7 (`docs/migration/l2-output-pad/PARTITION_75UM.md`
rev 2, its proposed default): 7 crossing nets `en_hvd en_bd vfb dabp a dabn b` at pad x 26..56 (slot y 136.355..106.355),
no added devices, strict 1:1 equivalence with the unsplit pad; only `d2s_psw3` is divided (SA to the pad). Pad part:
output stage (OP ON RP1 RN1), CMA/CMB with the 2 kOhm stages, SA, SB. New operating rule (LIMIT_CHANGES): slot 16's
`vdd_5v0` is on whenever the pad ring is up. Option (c) (accepted 3a9bd7de, merged 7b459279) is superseded and stays in
the history for a later switch.

**2026-12-03 14:05 UTC. Consequence of the rule (g2-slot).** With `vdd_5v0` on whenever the ring is up, `vdd_3v3` must
stay on too: `vdd_3v3` off with `vdd_5v0` on leaves the `level_shift_5v` latches floating (up to 4.1 mA at -40 C,
l1-logic-macros). So "slot 16 off" = `enable` 0 with both slot supplies on. Uncovered: the window at chip power-up between
`vdd_5v0` and `vdd_3v3`. Open [O], for h-harness to check against the harness files: 0x51 bit 2 on at reset no later than
bit 1; `enable` 0 at reset; firmware never turns bit 2 off while bit 1 is on.

**2026-12-03 ~14:10 UTC. Owner: back to option (c).** h-harness (claude/h-harness a8f33090), verified by the coordinator
in the harness fork at ba94c12: `verilog/rtl/housekeeping.v` 375-396 reset `proj_sel`, `proj_5v0_ena`, `proj_3v3_ena`
to 0 on porb; `verilog/rtl/user_project_control_base.v` 93 / 134-135 apply the 0x51 power bits only to the slot
selected in 0x50. So slot 16's supplies are off after every power-on reset and whenever another slot is selected; the
13:42 rule cannot be met and cut G7 is not fail-safe. Output pad split = option (c), cut G+AB + XPS (sheets accepted
3a9bd7de, merged 7b459279), XPDH1 / XPDH2 at 0.5 / 30 um (g2-output-pad 3165a258). The vdd_5v0 rule and the 14:05
consequence above are void. The sequencing rule stays; firmware requirements from the RTL [O]: power-up as two 0x51
writes (bit 2, then bit 1); clear bit 1, then bit 2, before changing 0x50. g2-output-pad reverts its G7 commits
26c2adcb / d4d46a8d with new commits.

**2026-12-03 ~16:40 UTC. Owner: "In case of doubt, slot_16.gds in https://github.com/tatzelbrumm/gf180_cm_slot16 is
mandatory. Resolve the name discrepancy as you see fit."** Resolved in CLAUDE.md section 1: `slot_16` (file `slot_16.gds`,
top cell `slot_16`) is the tapeout deliverable, authoritative in `tatzelbrumm/gf180_cm_slot16` `final/gds/` (the owner
pushes there; agents do not); `gf180_cm_ip__single2diff2single` stays the repository name and the schematic / testbench
top (Makefile `TOP`, submission.yaml), not a layout deliverable.

## Decision point 3 Dec 18:00 UTC — exists / missing (branch `migration` @ 90c87aea, written 17:20)

Deliverable (CLAUDE.md section 1): `slot_16.gds`, top cell `slot_16`, plus the two pad views, in
`handoff/gf180_cm_slot16/` (h-harness 3a78851c, accepted). The owner pushes it to `tatzelbrumm/gf180_cm_slot16`.

| Part | Schematic | Deck / benches | Layout | In the package |
| --- | --- | --- | --- | --- |
| Input pad part `gf180mcu_IOPadSingle2Diff` (75 x 350) | exists | extracted pad + s2d_slot 76 / 7 / 0 (known: INL, input range, offset MC) | exists: DRC 0 (fill / density only), LVS match | yes; view LVS match, no property errors |
| `s2d_slot` (in the slot) | exists | in the decks above | exists: DRC 0, LVS match | inside slot_16 |
| Output pad part `gf180mcu_IOPadDiff2Single` (75 x 350, option (c), XPS 40u nf 5) | exists | d2s_sys 98 / 1 / 0 (known: offset) | exists: DRC pad DCF.1a / PL.8 only, LVS match | yes; view LVS match, no property errors |
| `d2s_slot` (155 x 135, in the slot) | exists | in d2s_sys | exists: DRC fill / density only, LVS match | inside slot_16 |
| Slot `slot_16` (1274.27 x 412.71) | exists (g2-slot, sheets 0 mismatches, split proofs PASS) | slot_modes 14 / 14, crit3 76, devv 644 devices worst 5.50 V | exists: KLayout DRC 0, LVS match (41 ports), Magic DRC 0, LU ok; md5 e6867f65 | yes, byte copy |

Harness test build, run 11 (h-harness; Tim's `main` fd1c3ba, scratch clone, nothing pushed; evidence `sudel_buecher`
`sudelbuecher/logs/migration/h-harness/outputs/run11_fd1c3ba/`):
- both pads at standard 75 um positions (pitch 170 um), no absorb; gds-prefill / gds-final rc 0;
- slot_16 and both pads XOR 0 in the final chip GDS; 14 / 14 pad pins reach slot metal; no shared nets; frame strips clear;
- extract-top rc 0 (scratch workaround: Magic `locking disable`);
- pad rails: DVDD / DVSS / VDD / VSS of both pads are four separate Metal5 polygons continuous into the neighbours;
  the extracted pad subcircuits lack a DVDD port: extraction effect of `setup_custom.sh`'s flattened views with LEF pins
  as labels, GDS untouched;
- bond pads: extracted nets `s16_an[0]` / `s16_an[1]` at the right pads;
- lvs-top: Tim's scripts at fd1c3ba do not run (defect list below). With the fork's LVS fixes (scratch only): "netlists do
  not match"; our two pads not comparable (no reference instance, defect 6), slot_16 abstract by design, housekeeping
  match. Our pads' insides are covered by the view LVS and the l2 sessions' LVS, not by the chip LVS;
- lvs-padframe (fork LVS fixes, scratch only): "netlists do not match", 244 / 284 vs 187 / 250, the same picture as
  lvs-top (our pads layout-only, Split200 reference-only, PDK pad pins from the PDK netlist instead of Tim's);
- drc-final: Tim's script looks for top cell `gf180mcu_ocd_chipalooza_final` (defect 8, rc 0 again); rerun by hand with
  the top cell `gf180mcu_ocd_chipalooza` (scratch only), overnight, about 4.5 h.

Observations from run 11 in Tim's fd1c3ba (file / line in `RUN11_RESULTS_LVS.md`). Wording corrected 19:20 UTC: Tim's
full-chip and pad-ring LVS scripts are unchanged since his IHP translation b8d5ede (his own committed
`validate/comp_gf180mcu_ocd_chipalooza.out` of 11 Oct also ends "Netlists do not match"); the LVS he maintains is
`run_lvs_chipalooza_frame.sh` (PDK pad netlist, SRAM spice; frame LVS clean per 20cfe39). So most items are unfinished
top-level LVS, not bugs in a finished flow; not a list to send Tim. Checked by the coordinator in fd1c3ba: 1, 2, 3, 4, 5,
8, and 6 (19:20): `scripts/parse_config.py` (`make config`) handles only pad types `gf180mcu_ocd_io__in*`, `__asig_5p0`,
`__bi_*` in the SIGNALS branch (else "Bad pad type", placeholder kept, lines 241-242), and writes `.PAD(signal_name)` at
line 201 before `signal_name` is set for that pad (line 203), so a custom pad gets the previous pad's name. Reference
verilog only; the GDS is unaffected. It applies to any custom pad, Tim's placeholders `gf180_cm_io__asig_in` / `_out` too. Worth raising with Tim: only the
`config.txt` lines below and how custom pads enter the top-level LVS (item 6, once verified).
1. `netlist/schematic/gf180mcu_ocd_io.spice` read by the LVS scripts, never in the repository;
2. SRAM read from `libs.ref/gf180mcu_ocd_ip_sram/cdl/`, which the PDK (open_pdks e7a6777) does not ship;
3. padframe verilog with IHP pin names iovdd / iovss (448 errors);
4. flatten of the IHP cell `gf180mcu_SecondaryProtection`: netgen aborts;
5. the LVS scripts end `exit 0` after netgen failures;
6. custom pad instances in `verilog/gl/gf180mcu_padframe.v` 1024-1043: placeholders `PAD_16_*_SIGNALS` unexpanded,
   `.PAD()` shifted by one pad (reference only; the layout is right);
7. `gf180mcu_ocd_Split200` x2 in the reference (IHP leftover).
8. `validate/run_klayout_drc_final.sh`: top cell `${PROJECT}` = `gf180mcu_ocd_chipalooza_final` not in the filled GDS (named
   `gf180mcu_ocd_chipalooza`): KLayout stops, rc 0.
Also needed in Tim's `config.txt` lines 169 / 170: `gf180mcu_IOPadSingle2Diff` / `gf180mcu_IOPadDiff2Single` for
`s16_an[0]` / `s16_an[1]` (today the placeholders `gf180_cm_io__asig_in` / `_out`).

Critical path to the review (~4 Dec 18:20 UTC): the package is complete. Remaining: owner push to gf180_cm_slot16;
lvs-padframe and drc-final results (overnight). The fallback cut-off (4 Dec 08:00, old 155 um snapshot) is no longer
needed.

Known deviations (owner-accepted): input and output offset MC beyond +-20 mV; input INL up to 4.31 mV (3.0 V, -40 C) and
the input range; power sequencing rule (enable 0, vdd_3v3 before vdd_5v0 on, reverse off).

Open for the owner:
- [O] firmware: 0x51 written in two steps (bit 2, then bit 1); off in reverse before changing 0x50 (OPERATING_LIMITS 1.1);
- after a vdd_3v3 drop with vdd_5v0 on, d2s_slot's latch keeps the output pad enabled (I5 124.8 uA, pad at vcm);
  excluded by the sequencing rule;
- [P] vdd_3v3 disabled current, 5 V control current, disabled-pad overvoltage;
- Magic CO.4 (PDK diode PCell) / CO.1 (pmos_d2s_loads), pre-existing, KLayout DRC clean;
- after the review: merge l2-output-pad 7d37b47f (deterministic GDS, XOR 0); s2d_en keeper XKP1 / XKP2 junction areas
  (simulation only); custom pad LEF rail pins (extraction in Tim's flow only).

**2026-12-03 ~19:50 UTC. `tatzelbrumm/gf180_cm_slot16` `main` updated** (owner: push, fast-forward): `0033b25..3c0aabb`, content =
`handoff/gf180_cm_slot16/` of `migration` @ 4a8d07b9 (slot_16.gds md5 e6867f65, pads `gf180mcu_IOPadSingle2Diff` /
`gf180mcu_IOPadDiff2Single` 75 x 350 um, placeholder pads removed, LICENSE unchanged). Harness run artifacts on the fork:
`chipalooza_artifacts_run10` e7c44a4, `chipalooza_artifacts_run11` 782e564; runs 7 / 8 supplements, run 9 and the early
test builds follow. Run 11 drc-final was killed by a container restart (19:35) and is rerunning.

**2026-12-04 03:05 UTC. Run 11 drc-final done** (h-harness; scratch only, top-cell name corrected, 19 deck groups after four
container restarts, all groups rc 0; fork `chipalooza_artifacts_run11` 8b3aabb, `RUN11_RESULTS_DRC.md`): 7690 items in 29 rules,
7297 design-rule items, almost all in other slots' cells (AH_*, ES_*), 228 in Tim's padframe; fill / density 393 (DPF.1,
DCF.4, DPF.4), none in slot 16 or our pads; density checks clean. **Inside slot 16 and our pads: one real finding, M1.2a**
(Metal1 space 0.125 um, min 0.23): slot_16 Metal1 at slot x 0.15..0.55, y 280.85..288.25 against the input pad's core-edge
Metal1 rail (`3LM_METAL_RAIL`, ends at slot x 0.025). Confirmed by the coordinator in slot_16.gds e6867f65 and the pad GDS;
the output pad's span is clean. Visible only in the assembled chip. Fix in the slot (l2-slot, due 10:00): Metal1 keepout
x < 0.255 along both pad spans, plus a check. Then package rebuild, interface DRC, push to gf180_cm_slot16.

**2026-12-04 04:00 UTC. M1.2a fixed; `tatzelbrumm/gf180_cm_slot16` `main` updated to `21c15da`** (fast-forward from `3c0aabb`).
- l2-slot b9d36ede: the pads' core-edge rails are fixed Metal1 keepout in the router; new rail check; GDS written without
  timestamps. Accepted (clean rebuild reproduces md5 05e0f3ab, all checks pass), merged d3be946f, record 8d6ae8eb.
- h-harness e300d2f2: package with slot 05e0f3ab, pad files byte-identical, view LVS pass. Interface DRC (slot and both
  pads as placed in run 11, PDK deck, all decks): **0 design-rule items** (old slot: the 6 M1.2a items). Accepted,
  merged 75fb1ed7, record faee9111.
- gf180_cm_slot16 main 21c15da: `final/gds/slot_16.gds` md5 05e0f3ab, README, PROVENANCE.json; pads and LICENSE unchanged.
- No new full harness run: the slot change is local to the west lane (x 0.15..12.45, y 159..321 um), and the interface
  DRC covers the slot / pad edge that run 11 flagged.
- Ready for the owner's review (about 4 Dec 18:20 UTC). Open items as in the 3 Dec 18:00 section.

## Decision point 4 Dec 12:00 UTC — exists / missing (branch `migration` @ c6708f0d, written 11:20)

Deliverable (CLAUDE.md section 1): **`tatzelbrumm/gf180_cm_slot16` `main` @ 21c15da**, with these files:
- `final/gds/slot_16.gds`: top cell `slot_16`, md5 05e0f3ab;
- `pads/gf180mcu_IOPadSingle2Diff/` and `pads/gf180mcu_IOPadDiff2Single/`: gds.gz, lef, spice;
- `pads/pads.txt`, `README.md`, `PROVENANCE.json`, `LICENSE`.

Same content as `handoff/gf180_cm_slot16/` on `migration` (h-harness e300d2f2, accepted, record faee9111).

| Part | Schematic | Deck / benches | Layout | In the deliverable |
| --- | --- | --- | --- | --- |
| Input pad part `gf180mcu_IOPadSingle2Diff` (75 x 350) | exists | extracted pad + s2d_slot 76 / 7 / 0 (known: INL, input range, offset MC) | exists: DRC 0 (fill / density only), LVS match | yes; view LVS match, no property errors |
| `s2d_slot` (in the slot) | exists | in the decks above | exists: DRC 0, LVS match | inside slot_16 |
| Output pad part `gf180mcu_IOPadDiff2Single` (75 x 350, option (c), XPS 40u nf 5) | exists | d2s_sys 98 / 1 / 0 (known: offset) | exists: DRC pad DCF.1a / PL.8 only, LVS match | yes; view LVS match, no property errors |
| `d2s_slot` (155 x 135, in the slot) | exists | in d2s_sys | exists: DRC fill / density only, LVS match | inside slot_16 |
| Slot `slot_16` (1274.27 x 412.71) | exists (g2-slot, sheets 0 mismatches, split proofs PASS) | slot_modes 14 / 14, crit3 76, devv 644 devices worst 5.50 V | exists: KLayout DRC 0, LVS match (41 ports), Magic DRC 0, LU ok, pad-rail spacing check; md5 05e0f3ab | yes, byte copy |

Chip-level evidence:
- Harness run 11 (Tim's `main` fd1c3ba, scratch clone, with the previous slot e6867f65): both pads placed at standard positions; slot and pads XOR 0 in the chip; 14 / 14 pad pins reach slot metal; no shared nets.
- Run 11 drc-final found one real item in our area (M1.2a, slot Metal1 against the input pad's rail). It is fixed in 05e0f3ab.
- Interface DRC (slot + both pads as placed in run 11, PDK deck, all decks): 0 design-rule items. The old slot gives the 6 M1.2a items (negative test).
- The 05e0f3ab slot was not put through a full harness run. It changes only the west lane (x 0.15..12.45, y 159..321 um).
- Top-level LVS in Tim's flow does not run as committed (observations in the 3 Dec 18:00 section). Our pads' insides are covered by the view LVS and the l2 sessions' LVS.

Run artifacts: all runs (testbuilds, runs 7-11) on the fork `tatzelbrumm/gf180mcu_ocd_chipalooza`, branches `chipalooza_artifacts_*`.

Critical path to the review (~4 Dec 18:20 UTC): nothing open. All 16 sessions are idle; no unmerged milestone except
l2-output-pad 7d37b47f (deterministic GDS, held until after the review) and padframe-fillers (side quest, not for migration).

Known deviations (owner-accepted): input and output offset MC beyond +-20 mV; input INL up to 4.31 mV (3.0 V, -40 C) and
the input range; power sequencing rule (enable 0, vdd_3v3 before vdd_5v0 on, reverse off).

Open for the owner (unchanged):
- [O] firmware: 0x51 written in two steps (bit 2, then bit 1); off in reverse before changing 0x50 (OPERATING_LIMITS 1.1);
- after a vdd_3v3 drop with vdd_5v0 on, d2s_slot's latch keeps the output pad enabled (I5 124.8 uA, pad at vcm);
  excluded by the sequencing rule;
- [P] vdd_3v3 disabled current, 5 V control current, disabled-pad overvoltage;
- Magic CO.4 (PDK diode PCell) / CO.1 (pmos_d2s_loads), pre-existing, KLayout DRC clean;
- s2d_en keeper XKP1 / XKP2 junction areas (simulation only);
- custom pad LEF rail pins (extraction in Tim's flow only);
- Tim's `config.txt` lines 169 / 170: the placeholders `gf180_cm_io__asig_in` / `_out` should become
  `gf180mcu_IOPadSingle2Diff` / `gf180mcu_IOPadDiff2Single`.

After the review: merge l2-output-pad 7d37b47f; act on the owner's review findings. The coordinator's two-hourly check-in
is disabled at its first firing after 12:00 if nothing is open by then.

## 4 Dec 15:40 UTC — gap closure started

Owner, 4 Dec: bring `docs/OPERATING_LIMITS.md` up to date; make the pad curves and schematic renders; "close the
verification gaps. All of them. With CACE testbench schematics." Brief: `docs/launch/V_gaps_TASK.md` (nine rows,
sessions l2-input-pad, l2-output-pad, l2-slot, g2-slot, g1-test-decks, g1-pad-devices, h-harness; d-docs for the
documents). Still open for the owner: the enable-control limit (1.16 uA against 240 nA, 2 uA proposed).

**4 Dec ~15:58 UTC, owner: "approve the 2 uA limit for the enable control ... for now".** `vdd_3v3` static current
with the slot disabled: 240 nA while vdd_3v3 <= vdd_5v0, 2 uA while vdd_3v3 > vdd_5v0 (measured 1.16 uA, ff 125 C).
Provisional. Recorded in `docs/SPEC.md`, `LIMIT_CHANGES.md`, `docs/OPERATING_LIMITS.md`; g2-slot sets the deck limit
with row 6, d-docs changes the data sheet row from fail to pass under the provisional limit.

**4 Dec ~16:25 UTC, owner:** "don't add the taps for now" (LU.7*, n-wells 50 / 58 in d2s_slot at 2.94 % against the
> 3 % guideline; report `macros/slot_16/verification/lu7/README.md`). Recorded as an owner-accepted guideline shortfall,
for now. Delivered package unchanged. Owner also asked for 2-, 3- and 5-page digests beside the 11-page data sheet
(d-docs, same build, numbers checked against DIGEST.md).

**4 Dec ~16:20 UTC, owner:** "accept the 300 pF peaking as a known deviation for now" (output pad, 300 pF open load,
4.041 dB against 4 dB at ss MOS / ff R / 125 C / 3.0 V on the delivered extraction; `LIMIT_CHANGES.md`).

**4 Dec ~16:30 UTC, owner:** "create a documentation branch in the gf180_cm_slot16 repo, and put in what's already
there, to give Tim and Belal a sneak preview". Done: `tatzelbrumm/gf180_cm_slot16` branch `chipalooza3-documentation`
@ 9a691b4 = `main` 25f1f51 + `docs/` (d-docs 93d73472, PDFs from 6a325556, preview README). The coordinator updates it
with each accepted documentation build; `main` stays the package only.

**Correction, 4 Dec 16:50 UTC:** the 1.16 uA `vdd_3v3` current behind the owner's provisional 2 uA limit is en_ctrl case 2
(slot enabled, bandgap selected, ff 125 C, vdd_3v3 3.6 V > vdd_5v0 3.0 V), not the disabled slot as the 2 Dec row and
later texts said (found by g2-slot, row 6; checked in `en_ctrl/templates/src/tb_dc.tb`). The limit itself is unchanged.
Whole slot, disabled, same corner: 66 nA (g2-slot e37ccae3).

**4 Dec 18:05 UTC, task V rows:**

| Row | Gap | State |
| --- | --- | --- |
| 1-2 | input pad extracted, settling / enable | accepted (eec6e79d); output CM error on the whole-slot extraction 41.5-89 mV against +-30 mV, owner's decision pending; follow-ups 696af646 / 84b31bf3 / d4c9313f not yet merged |
| 3 | output pad delivered circuit | accepted (3c8f6457) |
| 4-5 | LU.7, extracted slot_16 | accepted (5116ec1a, 799ce305) |
| 6 | slot references and currents | accepted (30d66df9) |
| 7 | round trip | running (g1-test-decks) |
| 8 | ESD of the delivered pads | accepted (a92a9cc5, merge 8ea78513): HBM typical within ratings; worst clamp corner 6.0-6.7 V oxide (fail against 6 V DC); CDM finding 11.8 V on the input pair, output pad CDM not shown |
| 9 | harness run, top-level LVS | region LVS PASS; run 12 report pending (h-harness) |

**4 Dec ~18:20 UTC, owner:** "accept for now, on the To-do list if design review passes" (input pad output CM error,
41.5..89.0 mV against +-30 mV on the extracted slot; vdd_5v0 IR drop). Known deviation in `LIMIT_CHANGES.md`; the
route widening is item 1 of `TODO.md`. The INL at ss MOS / ff R / -40 C / 3.0 V (2.12 / 2.23 mV) was already inside the
owner's 3 Dec 12:15 known input-window limit (addendum 12:35), so no new decision was needed for it.

**4 Dec 20:30 UTC: task V closed.** All nine gap rows are accepted and merged; the documentation set (d-docs 1d80ccf6)
states the results and what remains. Open for the owner: the round-trip input window (SPEC's fixed 0..1.0 V / proposed
0..1.515 V against the slot's vref 0.47..0.78 V; every round-trip fail is this window) and a power-up transient for the
slot reference's zero-current state. Proposal pending: remove the UTF-8 BOM from `schematic/xschem/xschemrc` and
`testbenches/xschem/xschemrc` (xschem stops on it). After the review: `TODO.md`.

**4 Dec, evening, owner:** design review passed; "quite a lot of rework" until the wafer.space submission deadline
16 Dec 2026; Tim Edwards wants to freeze the design around 13 Dec. `TODO.md` items are now due; the review's rework
list is pending from the owner.

**4 Dec, evening, owner:** "At this time, further simulations don't make sense, as the design changes." The round-trip
window question and the slot-reference start-up transient are deferred until the reworked design exists; no new
simulation runs are started. Byte order mark removed from both xschemrc files (owner's go).

**8 Dec, owner:** "Release l2s_su_bg." Accepted by a clean rerun (KLayout DRC/LVS, negative test, Magic DRC, netgen,
XOR against the committed GDS) and merged into `migration` (a5f9c000), 34.42 x 6.92 um. Not yet in the slot or the
package; l2-slot places it in the task R floorplan.

**8 Dec 17:20 UTC, owner:** "For the pad layouts: pad layouts plus strips in the slot. Assume that all other slot
content will get moved out of the way as necessary. Go." Task R is running.
- Delivery form: pad cell unchanged plus a strip cell in the slot.
- Confirmed l1 changes: `L2_REJOIN_STRETTO_TASK.md`, section "Decisions" (2ee0ed12).
- All seven sessions have their go.

**8 Dec 18:25 UTC: task R state**
- Merged into `migration`:
  - every confirmed l1 change;
  - the output strip `d2s_slot`, 240 x 75 um (0a6e1678, builder fix e3e58f48).
- Not merged:
  - `claude/l2-slot` @ ff9ae96d holds the back-annotation (five dummy W, XF nf 1; check_sheets 0 mismatches) and the
    rebuilt blocks;
  - it also replaces `macros/slot_16/layout/slot_16.gds` with an interim, strip-less re-placement. The owner holds
    the global placement, so the branch waits.
  - It is merged after the reference stretto, once the slot state is the owner's choice.
- Running:
  - l2-slot: stretto on the reference blocks, compact, no aspect-ratio constraint;
  - l2-input-pad: input strip, L 195 um.

**8 Dec 18:40 UTC: reference stretto finished on `claude/l2-slot` (head c25a6bc1). The coordinator has not yet
rerun the later passes or merged them.**

| Block | Delivered (um2) | Now (um2) | Change |
| --- | --- | --- | --- |
| bg_core_pd | 6937 | 5524 | -20 % |
| oa_core_pd | 4002 | 3478 | -13 % |
| bias_dist_pd | 6029 | 5081 | -16 % |
| pad_ref_rb | 13479 | 11847 | -12 % |
| **Four reference blocks** | **30446** | **25930** | **-14.8 %** |
| s16_ctrl (logic-macros P1 + P2) | 9781 | 6891 | -30 % |

- bias_dist_pd needs l1-pmos-arrays 1bdf9f4d (P9 cells), which is not on `migration` yet; it must be merged together
  with the l2-slot branch.
- The input strip is WIP at `claude/l2-input-pad` d89745b3: 195 x 75 um, 2 terminals unrouted, no checks yet.
- Global placement on hold (owner).

**9 Dec, owner to l1-nmos-arrays directly:** accepting the NMOS step-1 work was "completely premature". The owner wants
a rework of nearly all NMOS primitives:
- wider source / drain connections for 3–4 vias;
- finger-row cells rotated 90 degrees, with poly connected by abutment;
- nen / nmisc gates abutted;
- duplicate Metal2 lines removed;
- oa_nsmall_slot broken up.

"without the rework, l2 layout, verification, and schematic backannotation steps make no sense."
- The NMOS cells merged on `migration` (a2e2233c) are therefore provisional.
- The l2 strips and blocks built on them, and their back-annotation, wait for the rework.
- l1-nmos-arrays reports per cell. The coordinator accepts nothing further on NMOS until the owner has reviewed it.
